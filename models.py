from sqlalchemy import Column, Integer, String
from database import Base

class TBCars(Base):
    __tablename__ = "tbcars"

    id = Column(Integer, primary_key=True, index=True)
    carname = Column(String, index=True)
    carbrand = Column(String)
    carmodel = Column(String)
    carprice = Column(String)
