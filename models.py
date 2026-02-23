# models.py — SQLAlchemy database table definition

from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base

class Book(Base):
    __tablename__ = "books"  # This becomes the PostgreSQL table name

    id       = Column(Integer, primary_key=True, index=True)
    title    = Column(String, nullable=False)
    author   = Column(String, nullable=False)
    genre    = Column(String, nullable=True)
    rating   = Column(Float, nullable=True)   # e.g. 4.5 out of 5
    is_read  = Column(Boolean, default=False)   # have you read it?