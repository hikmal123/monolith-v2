"""
database.py — Database Layer (Model)
=====================================
Modul ini bertanggung jawab untuk konfigurasi koneksi ke database SQLite
menggunakan SQLAlchemy ORM.

Komponen utama:
- engine        : Objek koneksi ke file database `carsweb.db`
- SessionLocal  : Factory untuk membuat session database
- Base          : Base class untuk semua model ORM (declarative base)
- get_db()      : Dependency injection untuk FastAPI route handlers

Referensi:
- SQLAlchemy Docs: https://docs.sqlalchemy.org/en/20/
- FastAPI + SQLAlchemy: https://fastapi.tiangolo.com/tutorial/sql-databases/
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# URL koneksi ke database SQLite
# Format: sqlite:///<relative_path_ke_file_db>
# `./carsweb.db` berarti file database berada di direktori yang sama dengan main.py
SQLALCHEMY_DATABASE_URL = "sqlite:///./carsweb.db"

# Membuat engine SQLAlchemy
# - `check_same_thread=False` diperlukan khusus untuk SQLite agar
#   bisa diakses dari thread berbeda (FastAPI berjalan secara async/multi-thread)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal: factory untuk membuat instance Session
# - autocommit=False : perubahan harus di-commit secara manual (db.commit())
# - autoflush=False  : tidak auto-flush perubahan ke DB sebelum query
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class untuk semua model ORM (declarative base pattern)
# Setiap model class (seperti TBCars) harus meng-extend Base ini
Base = declarative_base()


def get_db():
    """
    Dependency function untuk FastAPI.
    
    Membuat session database baru untuk setiap request, lalu menutupnya
    setelah request selesai diproses. Digunakan dengan `Depends(get_db)`
    pada parameter route handler.
    
    Yields:
        Session: Instance SQLAlchemy session yang siap digunakan
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
