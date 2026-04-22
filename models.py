"""
models.py — Model Layer (ORM Definition)
==========================================
Modul ini mendefinisikan class-class ORM yang memetakan (mapping)
tabel pada database SQLite `carsweb.db` ke objek Python.

Saat ini terdapat satu model:
- TBCars : Memetakan tabel `tbcars` untuk menyimpan data kendaraan

Referensi:
- SQLAlchemy Declarative Mapping: https://docs.sqlalchemy.org/en/20/orm/mapping_styles.html
"""

from sqlalchemy import Column, Integer, String
from database import Base


class TBCars(Base):
    """
    Model ORM untuk tabel `tbcars` di database `carsweb.db`.
    
    Tabel ini menyimpan data kendaraan/mobil dengan atribut berikut:
    
    Attributes:
        id (int)        : Primary key, auto-increment. Identifier unik setiap record.
        carname (str)   : Nama atau alias mobil (contoh: "Red Car").
        carbrand (str)  : Merek/pabrikan mobil (contoh: "Honda", "Ferrari").
        carmodel (str)  : Tipe/model kendaraan (contoh: "720S", "Civic").
        carprice (str)  : Harga kendaraan (disimpan sebagai string).
    """
    __tablename__ = "tbcars"  # Nama tabel di database SQLite

    id = Column(Integer, primary_key=True, index=True)
    carname = Column(String, index=True)    # Di-index untuk performa pencarian
    carbrand = Column(String)
    carmodel = Column(String)
    carprice = Column(String)
