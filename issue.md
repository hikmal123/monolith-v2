# Project Plan: CAR DATA CRUDS (PBL0302)

## Project Overview
Proyek ini bertujuan untuk membangun sistem manajemen data mobil (CAR DATA CRUDS) berbasis web yang mengadopsi pola arsitektur Monolith (MVC - Model-View-Controller). Sebelumnya menggunakan Flask, pengembangan kali ini akan bermigrasi ke framework **FastAPI**. Sistem ini akan berinteraksi dengan database SQLite existing (`carsweb.db`) dan mendukung fitur inti **CRUDS** (Create, Read, Update, Delete, dan Search).

## Environment Setup
Langkah-langkah untuk menyiapkan environment pengembangan:
1. Pembuatan Virtual Environment:
   ```bash
   python -m venv venv
   # Aktivasi (Windows):
   venv\Scripts\activate
   # Aktivasi (Linux/Mac):
   source venv/bin/activate
   ```
2. Instalasi Dependencies:
   ```bash
   pip install fastapi uvicorn sqlalchemy jinja2 python-multipart
   ```
   *Catatan*: `python-multipart` diperlukan oleh FastAPI untuk memproses form data (HTML Forms).

## Database Schema Mapping
Aplikasi akan terhubung ke `carsweb.db`. Kita akan menggunakan SQLAlchemy untuk mendefinisikan Model yang memetakan tabel pada database existing.

**Contoh Definisi Model (SQLAlchemy):**
- **Tabel Sasaran**: `cars` (atau sesuai nama tabel di database existing)
- **Atribut yang dipetakan (contoh)**:
  - `id` (Integer, Primary Key, Auto Increment)
  - `merk` / `make` (String)
  - `model` (String)
  - `tahun` / `year` (Integer)
  - *Tambahkan atribut lain menyesuaikan skema asli pada `carsweb.db`*

## Implementation Steps

### 1. Database Layer (Model)
- Buat file `database.py` untuk inisialisasi koneksi SQLAlchemy ke `sqlite:///carsweb.db`.
- Buat declarative base dan session maker.
- Buat file `models.py` yang mendefinisikan class Model `Car` (merepresentasikan tabel mobil).

### 2. View Layer (Jinja2 Templates)
- Buat folder `templates/`.
- Rancang UI Form dan Tabel dalam file HTML (misalnya: `index.html` untuk Read & Search, `create.html` untuk Create, `edit.html` untuk Update).
- Pastikan form menggunakan method POST/GET yang sesuai dan terhubung dengan endpoint FastAPI.

### 3. Controller Layer (FastAPI Routes)
Buat file `main.py` yang mengatur inisialisasi aplikasi FastAPI dan rute (endpoints):
- `GET /` : Menampilkan daftar semua mobil (Read) dan form pencarian (Search).
- `GET /search` : Mencari data mobil berdasarkan keyword tertentu.
- `GET /create` & `POST /create` : Endpoint untuk menampilkan form tambah data dan memproses data baru.
- `GET /update/{car_id}` & `POST /update/{car_id}` : Endpoint untuk menampilkan form edit dan menyimpan pembaruan.
- `POST /delete/{car_id}` : Endpoint untuk menghapus data.

## Testing Checklist
Sebelum menandai issue ini sebagai "Done", pastikan checklist berikut terpenuhi:
- [ ] Mampu menjalankan aplikasi via Uvicorn (`uvicorn main:app --reload`).
- [ ] Fitur **Create**: Form tambah data berhasil memasukkan record ke database.
- [ ] Fitur **Read**: Daftar mobil dapat dirender dengan benar menggunakan Jinja2.
- [ ] Fitur **Update**: Mampu menarik data lama ke dalam form edit dan menyimpan perubahan baru ke database.
- [ ] Fitur **Delete**: Mampu menghapus data dari database melalui aksi dari UI.
- [ ] Fitur **Search**: Mampu melakukan pencarian data (misalnya berdasarkan merk/model) melalui search bar dan mengembalikan hasil yang relevan sesuai instruksi tugas.
