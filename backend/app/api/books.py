"""Books API endpoints"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.models.database import get_db
from app.models.book import Book
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)


# Pydantic Models
class BookCreate(BaseModel):
    title: str
    author: Optional[str] = None
    isbn: Optional[str] = None
    cover_url: Optional[str] = None
    summary: Optional[str] = None
    file_url: Optional[str] = None


class BookResponse(BaseModel):
    id: int
    title: str
    author: Optional[str]
    isbn: Optional[str]
    cover_url: Optional[str]
    summary: Optional[str]
    total_chapters: Optional[int] = 0
    status: str
    vector_status: str

    class Config:
        from_attributes = True


class BookDetailResponse(BookResponse):
    total_terminologies: int = 0
    total_schemas: int = 0
    total_mental_models: int = 0
    total_frameworks: int = 0


class BookListResponse(BaseModel):
    items: List[BookResponse]
    total: int
    page: int
    page_size: int


# API Endpoints
@router.post("", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def create_book(book: BookCreate, db: Session = Depends(get_db)):
    """Create a new book"""
    db_book = Book(
        title=book.title,
        author=book.author,
        isbn=book.isbn,
        cover_url=book.cover_url,
        summary=book.summary,
        file_url=book.file_url,
        status="pending",
        vector_status="pending",
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    logger.info(f"Book created: {db_book.id} - {db_book.title}")
    return db_book


@router.get("", response_model=BookListResponse)
async def list_books(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: Optional[str] = None,
    keyword: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get books list"""
    query = db.query(Book)

    if status:
        query = query.filter(Book.status == status)
    if keyword:
        query = query.filter(Book.title.contains(keyword))

    total = query.count()
    books = query.offset((page - 1) * page_size).limit(page_size).all()

    return {
        "items": books,
        "total": total,
        "page": page,
        "page_size": page_size,
    }


@router.get("/{book_id}", response_model=BookDetailResponse)
async def get_book(book_id: int, db: Session = Depends(get_db)):
    """Get book detail"""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found",
        )

    return book


@router.put("/{book_id}", response_model=BookResponse)
async def update_book(
    book_id: int,
    book: BookCreate,
    db: Session = Depends(get_db)
):
    """Update book"""
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found",
        )

    for key, value in book.model_dump(exclude_unset=True).items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)

    logger.info(f"Book updated: {db_book.id}")
    return db_book


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int, db: Session = Depends(get_db)):
    """Delete book"""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found",
        )

    db.delete(book)
    db.commit()

    logger.info(f"Book deleted: {book_id}")
