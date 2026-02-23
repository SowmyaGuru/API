# crud.py — All database operations in one place

from sqlalchemy.orm import Session
import models, schemas

# CREATE — add a new book
def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)  # Get the auto-generated id back
    return db_book

# READ — get all books with pagination (LIMIT + OFFSET!)
def get_books(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Book).offset(skip).limit(limit).all()

# READ — get a single book by id
def get_book(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()

# READ — get books by genre
def get_books_by_genre(db: Session, genre: str):
    return db.query(models.Book).filter(models.Book.genre == genre).all()

# UPDATE — change book details
def update_book(db: Session, book_id: int, updates: schemas.BookUpdate):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not db_book:
        return None
    for field, value in updates.model_dump(exclude_unset=True).items():
        setattr(db_book, field, value)  # Only update fields that were sent
    db.commit()
    db.refresh(db_book)
    return db_book

# DELETE — remove a book
def delete_book(db: Session, book_id: int):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not db_book:
        return False
    db.delete(db_book)
    db.commit()
    return True