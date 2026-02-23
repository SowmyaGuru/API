# schemas.py — Pydantic models for request/response validation

from pydantic import BaseModel
from typing import Optional

# Used when CREATING a book (no id yet)
class BookCreate(BaseModel):
    title:   str
    author:  str
    genre:   Optional[str] = None
    rating:  Optional[float] = None
    is_read: bool = False

# Used when UPDATING a book (all fields optional)
class BookUpdate(BaseModel):
    title:   Optional[str] = None
    author:  Optional[str] = None
    genre:   Optional[str] = None
    rating:  Optional[float] = None
    is_read: Optional[bool] = None

# Used in RESPONSES (includes the id from the database)
class BookResponse(BaseModel):
    id:      int
    title:   str
    author:  str
    genre:   Optional[str]
    rating:  Optional[float]
    is_read: bool

    class Config:
        from_attributes = True  # Allows ORM model → Pydantic conversion