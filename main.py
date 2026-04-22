"""
main.py — Controller Layer (FastAPI Application)
==================================================
File ini merupakan entry point aplikasi CAR DATA CRUDS.
Berfungsi sebagai Controller dalam arsitektur MVC:
- Menerima HTTP request dari browser (client)
- Memproses logika bisnis (CRUDS operations)
- Mengembalikan response berupa halaman HTML (via Jinja2 templates)

Fitur CRUDS yang tersedia:
- Create : Menambahkan data mobil baru
- Read   : Menampilkan seluruh data mobil
- Update : Mengubah data mobil yang sudah ada
- Delete : Menghapus data mobil
- Search : Mencari data mobil berdasarkan keyword

Cara menjalankan:
    uvicorn main:app --reload --port 5010

Referensi:
- FastAPI Docs     : https://fastapi.tiangolo.com/
- Jinja2 Templates : https://fastapi.tiangolo.com/advanced/templates/
"""

from fastapi import FastAPI, Request, Form, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from sqlalchemy import or_
import os

import models
from database import engine, get_db

# Membuat semua tabel di database berdasarkan definisi model ORM
# Jika tabel sudah ada, perintah ini akan dilewati (tidak akan error)
models.Base.metadata.create_all(bind=engine)

# ============================================================
# Inisialisasi Aplikasi FastAPI
# ============================================================
app = FastAPI(
    title="CAR DATA CRUDS",
    description="Sistem Manajemen Data Mobil — Monolith MVC dengan FastAPI",
    version="2.0.0"
)

# Mount folder `static/` agar file CSS, JS, dan gambar dapat diakses via URL
# Contoh akses: http://localhost:5010/static/style.css
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Inisialisasi Jinja2 template engine
# Semua file HTML template berada di folder `templates/`
templates = Jinja2Templates(directory="templates")

# Variabel global untuk menandakan tipe aplikasi (ditampilkan di navbar)
appType = "Monolith FastAPI"


# ============================================================
# READ — Menampilkan seluruh data mobil (Halaman Utama)
# ============================================================
@app.get("/", response_class=HTMLResponse)
def read_root(request: Request, db: Session = Depends(get_db)):
    """
    Endpoint halaman utama.
    Mengambil seluruh data dari tabel `tbcars` dan menampilkannya
    dalam bentuk tabel HTML di template `index.html`.
    """
    rows = db.query(models.TBCars).all()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request, "appType": appType, "rows": rows}
    )


# ============================================================
# CREATE — Menambahkan data mobil baru
# ============================================================
@app.get("/createcar", response_class=HTMLResponse)
def createcar(request: Request):
    """
    Menampilkan form untuk menambahkan data mobil baru.
    """
    return templates.TemplateResponse(
        request=request,
        name="createcar.html",
        context={"request": request, "appType": appType}
    )


@app.post("/createcarsave")
def createcarsave(
    carName: str = Form(...),
    carBrand: str = Form(...),
    carModel: str = Form(...),
    carPrice: str = Form(...),
    db: Session = Depends(get_db)
):
    """
    Memproses data dari form Create dan menyimpannya ke database.
    
    Setelah berhasil menyimpan, user akan di-redirect ke halaman utama.
    Status code 303 (See Other) digunakan agar browser melakukan GET request
    setelah POST (mencegah duplicate submission saat refresh).
    
    Args:
        carName  : Nama/alias mobil dari form input
        carBrand : Merek pabrikan dari form input
        carModel : Tipe/model kendaraan dari form input
        carPrice : Harga kendaraan dari form input
        db       : Session database (dependency injection)
    """
    new_car = models.TBCars(
        carname=carName,
        carbrand=carBrand,
        carmodel=carModel,
        carprice=carPrice
    )
    db.add(new_car)
    db.commit()
    return RedirectResponse(url="/", status_code=303)


# ============================================================
# UPDATE — Mengubah data mobil yang sudah ada
# ============================================================
@app.get("/updatecar/{car_id}", response_class=HTMLResponse)
def updatecar(request: Request, car_id: int, db: Session = Depends(get_db)):
    """
    Menampilkan form Update dengan data mobil yang sudah terisi (pre-filled).
    
    Args:
        car_id : ID mobil yang akan diedit (dari URL path)
    
    Raises:
        HTTPException(404) : Jika mobil dengan ID tersebut tidak ditemukan
    """
    car = db.query(models.TBCars).filter(models.TBCars.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return templates.TemplateResponse(
        request=request,
        name="updatecar.html",
        context={"request": request, "appType": appType, "car": car}
    )


@app.post("/updatecarsave")
def updatecarsave(
    car_id: int = Form(...),
    carName: str = Form(...),
    carBrand: str = Form(...),
    carModel: str = Form(...),
    carPrice: str = Form(...),
    db: Session = Depends(get_db)
):
    """
    Memproses data dari form Update dan menyimpan perubahan ke database.
    
    Menggunakan hidden field `car_id` untuk mengidentifikasi record
    yang akan diperbarui, sehingga lebih presisi dibanding pencarian
    berdasarkan nama (yang bisa duplikat).
    
    Args:
        car_id   : ID mobil yang diedit (dari hidden input di form)
        carName  : Nama baru dari form input
        carBrand : Merek baru dari form input
        carModel : Model baru dari form input
        carPrice : Harga baru dari form input
        db       : Session database (dependency injection)
    """
    car = db.query(models.TBCars).filter(models.TBCars.id == car_id).first()
    if car:
        car.carname = carName
        car.carbrand = carBrand
        car.carmodel = carModel
        car.carprice = carPrice
        db.commit()
    return RedirectResponse(url="/", status_code=303)


# ============================================================
# DELETE — Menghapus data mobil
# ============================================================
@app.post("/deletecar/{car_id}")
def deletecar(car_id: int, db: Session = Depends(get_db)):
    """
    Menghapus data mobil berdasarkan ID.
    
    Endpoint ini dipanggil via form POST dari tombol Delete di tabel.
    Konfirmasi penghapusan dilakukan di sisi client (JavaScript confirm dialog).
    
    Args:
        car_id : ID mobil yang akan dihapus (dari URL path)
        db     : Session database (dependency injection)
    """
    car = db.query(models.TBCars).filter(models.TBCars.id == car_id).first()
    if car:
        db.delete(car)
        db.commit()
    return RedirectResponse(url="/", status_code=303)


# ============================================================
# SEARCH — Mencari data mobil berdasarkan keyword
# ============================================================
@app.get("/searchcar", response_class=HTMLResponse)
def searchcar(request: Request, q: str = "", db: Session = Depends(get_db)):
    """
    Mencari data mobil berdasarkan keyword.
    
    Pencarian dilakukan menggunakan operator `LIKE` (contains) pada
    tiga kolom sekaligus: carname, carbrand, dan carmodel.
    Jika query kosong, seluruh data ditampilkan.
    
    Args:
        q  : Query string pencarian (dari parameter URL `?q=...`)
        db : Session database (dependency injection)
    """
    if q:
        # Filter menggunakan OR — cocokkan keyword di nama, merek, atau model
        rows = db.query(models.TBCars).filter(
            or_(
                models.TBCars.carname.contains(q),
                models.TBCars.carbrand.contains(q),
                models.TBCars.carmodel.contains(q)
            )
        ).all()
        searched = True
    else:
        rows = db.query(models.TBCars).all()
        searched = False

    return templates.TemplateResponse(
        request=request,
        name="searchcar.html",
        context={
            "request": request,
            "appType": appType,
            "rows": rows,
            "searched": searched,
            "query": q
        }
    )
