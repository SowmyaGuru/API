# main.py — FastAPI app with all routes

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas, crud
from database import engine, get_db

# Create all tables in PostgreSQL automatically
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="📚 Book Library API")


@app.get("/")
def root():
    return {"message": "Welcome to the Book Library API!"}


# GET all books — with pagination using skip & limit
@app.get("/books", response_model=List[schemas.BookResponse])
def get_books(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    # /books?skip=0&limit=5  → first 5 books
    # /books?skip=5&limit=5  → next 5 books (page 2)
    return crud.get_books(db, skip=skip, limit=limit)


# GET a single book by ID
@app.get("/books/{book_id}", response_model=schemas.BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


# GET books by genre
@app.get("/books/genre/{genre}", response_model=List[schemas.BookResponse])
def get_by_genre(genre: str, db: Session = Depends(get_db)):
    return crud.get_books_by_genre(db, genre)


# POST — add a new book
@app.post("/books", response_model=schemas.BookResponse, status_code=201)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book)


# PUT — update an existing book
@app.put("/books/{book_id}", response_model=schemas.BookResponse)
def update_book(book_id: int, updates: schemas.BookUpdate, db: Session = Depends(get_db)):
    book = crud.update_book(db, book_id, updates)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


# DELETE — remove a book
@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    success = crud.delete_book(db, book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted successfully"}