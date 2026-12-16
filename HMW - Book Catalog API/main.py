from contextlib import asynccontextmanager
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import Base, SessionLocal, engine, get_db
from models import Book, seed_books
from schema import BookListResponse, BookModel


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_books(db)
    finally:
        db.close()
    yield


app = FastAPI(title="Book Catalog API", lifespan=lifespan)


@app.get("/books", response_model=BookListResponse)
def get_books(
    available: Optional[bool] = Query(default=None),
    db: Session = Depends(get_db),
):
    stmt = select(Book)

    if available is not None:
        stmt = stmt.where(Book.is_available == available)

    books = db.scalars(stmt).all()
    return BookListResponse(books=books)


@app.get("/books/{book_id}", response_model=BookModel)
def get_book(
    book_id: int,
    db: Session = Depends(get_db),
):
    stmt = select(Book).where(Book.id == book_id)
    book = db.scalar(stmt)

    if book is None:
        raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found")

    return book
