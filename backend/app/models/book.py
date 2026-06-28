"""Book model"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Enum as SQLEnum
from sqlalchemy.sql import func
import enum

from app.models.database import Base


class BookStatus(str, enum.Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class VectorStatus(str, enum.Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"


class Book(Base):
    """Book model"""
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    author = Column(String(255))
    isbn = Column(String(50))
    cover_url = Column(String(500))
    summary = Column(Text)
    file_url = Column(String(500))
    total_chapters = Column(Integer, default=0)
    status = Column(SQLEnum(BookStatus), default=BookStatus.PENDING)
    vector_status = Column(SQLEnum(VectorStatus), default=VectorStatus.PENDING)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
