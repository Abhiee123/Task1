from sqlalchemy import Column, Integer, String, Float, Boolean
from app.db.database import Base #ORM base class


class Pet(Base):
    __tablename__ = "pets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    type = Column(String(50), nullable=False)
    age = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    available = Column(Boolean, default=True)
