from fastapi import FastAPI, Request, Form, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from sqlalchemy import or_
import models
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Mount static files
import os
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

appType = "Monolith FastAPI"

@app.get("/", response_class=HTMLResponse)
def read_root(request: Request, db: Session = Depends(get_db)):
    rows = db.query(models.TBCars).all()
    return templates.TemplateResponse(request=request, name="index.html", context={"request": request, "appType": appType, "rows": rows})

@app.get("/createcar", response_class=HTMLResponse)
def createcar(request: Request):
    return templates.TemplateResponse(request=request, name="createcar.html", context={"request": request, "appType": appType})

@app.post("/createcarsave")
def createcarsave(
    carName: str = Form(...),
    carBrand: str = Form(...),
    carModel: str = Form(...),
    carPrice: str = Form(...),
    db: Session = Depends(get_db)
):
    new_car = models.TBCars(carname=carName, carbrand=carBrand, carmodel=carModel, carprice=carPrice)
    db.add(new_car)
    db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.get("/updatecar/{car_id}", response_class=HTMLResponse)
def updatecar(request: Request, car_id: int, db: Session = Depends(get_db)):
    car = db.query(models.TBCars).filter(models.TBCars.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return templates.TemplateResponse(request=request, name="updatecar.html", context={"request": request, "appType": appType, "car": car})

@app.post("/updatecarsave")
def updatecarsave(
    car_id: int = Form(...),
    carName: str = Form(...),
    carBrand: str = Form(...),
    carModel: str = Form(...),
    carPrice: str = Form(...),
    db: Session = Depends(get_db)
):
    car = db.query(models.TBCars).filter(models.TBCars.id == car_id).first()
    if car:
        car.carname = carName
        car.carbrand = carBrand
        car.carmodel = carModel
        car.carprice = carPrice
        db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.post("/deletecar/{car_id}")
def deletecar(car_id: int, db: Session = Depends(get_db)):
    car = db.query(models.TBCars).filter(models.TBCars.id == car_id).first()
    if car:
        db.delete(car)
        db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.get("/searchcar", response_class=HTMLResponse)
def searchcar(request: Request, q: str = "", db: Session = Depends(get_db)):
    if q:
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
        
    return templates.TemplateResponse(request=request, name="searchcar.html", context={
        "request": request, 
        "appType": appType, 
        "rows": rows, 
        "searched": searched,
        "query": q
    })
