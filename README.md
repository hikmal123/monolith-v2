# 🚗 CAR DATA CRUDS — Monolith V2

Aplikasi web manajemen data mobil dengan fitur **CRUDS** (Create, Read, Update, Delete, Search) yang dibangun menggunakan arsitektur **Monolith MVC** (Model-View-Controller).

> **Tugas PBL0302** — Migrasi dari Flask + Peewee ke FastAPI + SQLAlchemy.

---

## 📋 Daftar Isi

- [Technology Stack](#-technology-stack)
- [Arsitektur MVC](#-arsitektur-mvc)
- [Struktur File & Folder](#-struktur-file--folder)
- [Database Schema](#-database-schema)
- [API Endpoints](#-api-endpoints)
- [Setup Project](#-setup-project)
- [Cara Menjalankan Aplikasi](#-cara-menjalankan-aplikasi)
- [Cara Testing Aplikasi](#-cara-testing-aplikasi)

---

## 🛠 Technology Stack

| Kategori       | Teknologi                                                       |
| -------------- | --------------------------------------------------------------- |
| **Framework**  | [FastAPI](https://fastapi.tiangolo.com/) (Python)               |
| **Server**     | [Uvicorn](https://www.uvicorn.org/) (ASGI Server)               |
| **ORM**        | [SQLAlchemy](https://www.sqlalchemy.org/) (Object Relational Mapper) |
| **Database**   | [SQLite](https://www.sqlite.org/) (`carsweb.db`)                |
| **Templating** | [Jinja2](https://jinja.palletsprojects.com/) (Server-side rendering) |
| **Form Parse** | `python-multipart` (untuk memproses HTML form POST)             |
| **Styling**    | Vanilla CSS + [Google Fonts (Inter)](https://fonts.google.com/) |

### Library / Dependencies

```
fastapi          — Web framework async modern untuk Python
uvicorn          — ASGI server untuk menjalankan aplikasi FastAPI
sqlalchemy       — ORM untuk mapping object Python ↔ tabel database
jinja2           — Template engine untuk rendering HTML di server
python-multipart — Parser untuk data form HTML (multipart/form-data)
```

---

## 🏗 Arsitektur MVC

Aplikasi ini menerapkan pola **Model-View-Controller** sesuai materi Monolith:

```
┌─────────────────────────────────────────────────┐
│                    Browser                      │
│              (HTTP Request/Response)            │
└──────────────────────┬──────────────────────────┘
                       │
         ┌─────────────▼─────────────┐
         │    CONTROLLER (main.py)   │
         │  - Route/Endpoint handler │
         │  - Business logic         │
         │  - Form data processing   │
         └─────┬───────────┬─────────┘
               │           │
    ┌──────────▼──┐  ┌─────▼──────────────┐
    │ MODEL       │  │ VIEW               │
    │ database.py │  │ templates/*.html   │
    │ models.py   │  │ static/style.css   │
    │ carsweb.db  │  │ (Jinja2 rendering) │
    └─────────────┘  └────────────────────┘
```

| Layer          | File                        | Tanggung Jawab                                         |
| -------------- | --------------------------- | ------------------------------------------------------ |
| **Model**      | `database.py`, `models.py`  | Koneksi DB, definisi tabel ORM, session management      |
| **View**       | `templates/`, `static/`     | Tampilan UI (HTML + CSS), rendered oleh Jinja2          |
| **Controller** | `main.py`                   | Routing, logic CRUDS, penghubung Model ↔ View          |

---

## 📂 Struktur File & Folder

```
monolith V2/
│
├── main.py              # Controller — Entry point aplikasi, seluruh route/endpoint
├── database.py          # Model — Konfigurasi koneksi SQLAlchemy ke SQLite
├── models.py            # Model — Definisi class ORM (TBCars)
├── carsweb.db           # Database SQLite (file existing)
│
├── templates/           # View — Kumpulan template HTML (Jinja2)
│   ├── layout.html      #   Base template (navbar, head, structure)
│   ├── index.html       #   Halaman utama — Read (daftar seluruh mobil)
│   ├── createcar.html   #   Form tambah data mobil — Create
│   ├── updatecar.html   #   Form edit data mobil — Update
│   └── searchcar.html   #   Form & hasil pencarian — Search
│
├── static/              # View — Asset statis
│   └── style.css        #   Stylesheet utama (CSS Variables, Dark Mode)
│
├── issue.md             # Dokumentasi perencanaan proyek (GitHub Issue)
├── README.md            # Dokumentasi aplikasi (file ini)
└── .git/                # Git version control
```

---

## 🗄 Database Schema

Database menggunakan SQLite dengan file `carsweb.db`. Terdapat satu tabel utama:

### Tabel: `tbcars`

| Kolom       | Tipe    | Constraint      | Deskripsi                     |
| ----------- | ------- | --------------- | ----------------------------- |
| `id`        | INTEGER | PRIMARY KEY, AI | ID unik auto-increment        |
| `carname`   | TEXT    | NOT NULL        | Nama/alias mobil              |
| `carbrand`  | TEXT    | NOT NULL        | Merek pabrikan (Honda, dll.)  |
| `carmodel`  | TEXT    | NOT NULL        | Tipe/model kendaraan          |
| `carprice`  | TEXT    | NOT NULL        | Harga kendaraan               |

**Contoh data:**

| id | carname   | carbrand | carmodel | carprice |
| -- | --------- | -------- | -------- | -------- |
| 1  | Red Car   | Ferarri  | S20      | 350      |
| 2  | Black Car | McLaren  | 720S     | 450      |
| 3  | Pink Car  | Honda    | H222     | 500      |

---

## 🔌 API Endpoints

| Method | Endpoint              | Fungsi CRUDS | Deskripsi                              |
| ------ | --------------------- | ------------ | -------------------------------------- |
| GET    | `/`                   | **Read**     | Menampilkan daftar seluruh data mobil  |
| GET    | `/createcar`          | **Create**   | Menampilkan form tambah data           |
| POST   | `/createcarsave`      | **Create**   | Menyimpan data mobil baru ke database  |
| GET    | `/updatecar/{car_id}` | **Update**   | Menampilkan form edit (pre-filled)     |
| POST   | `/updatecarsave`      | **Update**   | Menyimpan perubahan data ke database   |
| POST   | `/deletecar/{car_id}` | **Delete**   | Menghapus data mobil berdasarkan ID    |
| GET    | `/searchcar?q=...`    | **Search**   | Mencari data berdasarkan keyword       |

---

## ⚙ Setup Project

### Prasyarat

- **Python 3.10+** terinstal di sistem
- **pip** (Python package manager)

### 1. Clone Repository

```bash
git clone https://github.com/hikmal123/monolith-v2.git
cd monolith-v2
```

### 2. Buat Virtual Environment (Opsional tapi Disarankan)

```bash
python -m venv venv

# Aktivasi (Windows PowerShell):
venv\Scripts\Activate.ps1

# Aktivasi (Windows CMD):
venv\Scripts\activate.bat

# Aktivasi (Linux/Mac):
source venv/bin/activate
```

### 3. Instal Dependencies

```bash
pip install fastapi uvicorn sqlalchemy jinja2 python-multipart
```

---

## 🚀 Cara Menjalankan Aplikasi

Dari dalam direktori proyek, jalankan perintah:

```bash
uvicorn main:app --reload --port 5010
```

| Parameter    | Keterangan                                                    |
| ------------ | ------------------------------------------------------------- |
| `main:app`   | Menunjuk ke objek `app` di file `main.py`                     |
| `--reload`   | Auto-restart saat ada perubahan kode (mode development)       |
| `--port 5010`| Jalankan server di port 5010                                  |

Setelah server berjalan, buka browser dan akses:

- **Halaman Utama**: [http://localhost:5010](http://localhost:5010)
- **API Docs (Auto-generated)**: [http://localhost:5010/docs](http://localhost:5010/docs)

---

## 🧪 Cara Testing Aplikasi

### Testing Manual via Browser

1. **Read** — Buka `http://localhost:5010/` → pastikan tabel data mobil tampil.
2. **Create** — Klik "Add New Car" → isi form → klik "Save Data" → data baru muncul di tabel.
3. **Update** — Klik tombol "Edit" pada baris data → ubah field → klik "Update Data" → perubahan tersimpan.
4. **Delete** — Klik tombol "Delete" → konfirmasi → data terhapus dari tabel.
5. **Search** — Buka halaman Search → ketik keyword (nama/merek/model) → hasil pencarian tampil.

### Testing via FastAPI Swagger UI

FastAPI menyediakan dokumentasi API interaktif secara otomatis:

1. Buka `http://localhost:5010/docs`
2. Klik endpoint yang ingin diuji
3. Klik "Try it out" → isi parameter → klik "Execute"

### Checklist Testing (PBL0302)

- [ ] Aplikasi berjalan tanpa error via `uvicorn main:app --reload`
- [ ] Fitur **Create**: Data baru berhasil masuk ke database
- [ ] Fitur **Read**: Seluruh data tampil di halaman utama
- [ ] Fitur **Update**: Data lama tampil di form edit, perubahan tersimpan
- [ ] Fitur **Delete**: Data terhapus setelah konfirmasi
- [ ] Fitur **Search**: Pencarian berdasarkan nama/merek/model mengembalikan hasil yang relevan
