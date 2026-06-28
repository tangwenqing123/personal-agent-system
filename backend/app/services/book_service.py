"""Book Service - Business logic for book operations"""

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.models.book import Book, BookStatus, VectorStatus
from app.models.knowledge import (
    Terminology, Schema, MentalModel,
    InterpretationFramework, ChapterVector
)
from app.models.additional import Article, LearningRecord, TopicSelection
from app.utils.logger import get_logger

logger = get_logger(__name__)


class BookService:
    """Book service for business logic"""

    @staticmethod
    def create_book(db: Session, data: Dict[str, Any]) -> Book:
        """Create a new book"""
        book = Book(
            title=data.get("title"),
            author=data.get("author"),
            isbn=data.get("isbn"),
            cover_url=data.get("cover_url"),
            summary=data.get("summary"),
            file_url=data.get("file_url"),
            status=BookStatus.PENDING,
            vector_status=VectorStatus.PENDING,
        )
        db.add(book)
        db.commit()
        db.refresh(book)
        logger.info(f"Created book: {book.id} - {book.title}")
        return book

    @staticmethod
    def get_book_with_stats(db: Session, book_id: int) -> Optional[Dict[str, Any]]:
        """Get book with knowledge element counts"""
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            return None

        # Count knowledge elements
        term_count = db.query(Terminology).filter(Terminology.book_id == book_id).count()
        schema_count = db.query(Schema).filter(Schema.book_id == book_id).count()
        model_count = db.query(MentalModel).filter(MentalModel.book_id == book_id).count()
        framework_count = db.query(InterpretationFramework).filter(
            InterpretationFramework.book_id == book_id
        ).count()

        # Count related data
        article_count = db.query(Article).join(TopicSelection).filter(
            TopicSelection.related_book_id == book_id
        ).count()

        learning_count = db.query(LearningRecord).filter(
            LearningRecord.book_id == book_id
        ).count()

        return {
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "isbn": book.isbn,
            "cover_url": book.cover_url,
            "summary": book.summary,
            "total_chapters": book.total_chapters,
            "status": book.status.value,
            "vector_status": book.vector_status.value,
            "created_at": book.created_at,
            "updated_at": book.updated_at,
            "stats": {
                "terminologies": term_count,
                "schemas": schema_count,
                "mental_models": model_count,
                "frameworks": framework_count,
                "articles": article_count,
                "learning_records": learning_count,
                "total_elements": term_count + schema_count + model_count + framework_count,
            }
        }

    @staticmethod
    def update_book_status(db: Session, book_id: int, status: BookStatus) -> Optional[Book]:
        """Update book status"""
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            return None

        book.status = status
        db.commit()
        db.refresh(book)
        logger.info(f"Updated book {book_id} status to {status.value}")
        return book

    @staticmethod
    def update_vector_status(db: Session, book_id: int, status: VectorStatus) -> Optional[Book]:
        """Update book vector status"""
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            return None

        book.vector_status = status
        db.commit()
        db.refresh(book)
        logger.info(f"Updated book {book_id} vector status to {status.value}")
        return book

    @staticmethod
    def get_processing_progress(db: Session, book_id: int) -> Dict[str, Any]:
        """Get processing progress for a book"""
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            return {"error": "Book not found"}

        # Count elements
        term_count = db.query(Terminology).filter(Terminology.book_id == book_id).count()
        schema_count = db.query(Schema).filter(Schema.book_id == book_id).count()
        model_count = db.query(MentalModel).filter(MentalModel.book_id == book_id).count()
        framework_count = db.query(InterpretationFramework).filter(
            InterpretationFramework.book_id == book_id
        ).count()

        total = term_count + schema_count + model_count + framework_count
        progress = min(100, int(total / 10 * 100)) if total > 0 else 0

        return {
            "status": book.status.value,
            "vector_status": book.vector_status.value,
            "progress": progress,
            "elements": {
                "terminology": term_count,
                "schema": schema_count,
                "mental_model": model_count,
                "framework": framework_count,
            },
            "total_elements": total,
        }

    @staticmethod
    def search_knowledge_elements(
        db: Session,
        book_id: int,
        element_type: str,
        keyword: str
    ) -> List[Any]:
        """Search knowledge elements within a book"""
        if element_type == "terminology":
            return db.query(Terminology).filter(
                Terminology.book_id == book_id,
                Terminology.term.contains(keyword)
            ).all()
        elif element_type == "schema":
            return db.query(Schema).filter(
                Schema.book_id == book_id,
                Schema.name.contains(keyword)
            ).all()
        elif element_type == "mental_model":
            return db.query(MentalModel).filter(
                MentalModel.book_id == book_id,
                MentalModel.name.contains(keyword)
            ).all()
        elif element_type == "framework":
            return db.query(InterpretationFramework).filter(
                InterpretationFramework.book_id == book_id,
                InterpretationFramework.name.contains(keyword)
            ).all()
        return []


book_service = BookService()
