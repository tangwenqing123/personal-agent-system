"""Knowledge Element Models - Terminology, Schema, MentalModel, Framework"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.sql import func
import enum

from app.models.database import Base


class KnowledgeElementType(str, enum.Enum):
    TERMINOLOGY = "terminology"
    SCHEMA = "schema"
    MENTAL_MODEL = "mental_model"
    FRAMEWORK = "framework"


class Terminology(Base):
    """Terminology model - 术语表"""
    __tablename__ = "terminologies"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True)
    term = Column(String(255), nullable=False, index=True)
    definition = Column(Text, nullable=False)
    first_defined_chapter = Column(String(50))
    occurrence_count = Column(Integer, default=1)
    related_terms = Column(JSON, default=list)


class Schema(Base):
    """Schema model - 图式"""
    __tablename__ = "schemas"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text)
    code_pattern = Column(Text)
    occurrence_locations = Column(JSON, default=list)
    recurrence_count = Column(Integer, default=2)


class MentalModel(Base):
    """Mental Model model - 心智模型"""
    __tablename__ = "mental_models"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(255), nullable=False, index=True)
    input_description = Column(Text)
    processing_steps = Column(Text, nullable=False)
    output_description = Column(Text)
    side_effects = Column(Text)
    boundary_conditions = Column(Text)
    chapter_reference = Column(String(50))


class InterpretationFramework(Base):
    """Interpretation Framework model - 解释框架"""
    __tablename__ = "interpretation_frameworks"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(255), nullable=False, index=True)
    scope = Column(String(20), default="entire_book")  # entire_book, chapter, section
    content = Column(Text, nullable=False)
    location = Column(String(20))  # preface, introduction, summary, conclusion
    chapter_reference = Column(String(50))


class ChapterVector(Base):
    """Chapter Vector model - 章节向量"""
    __tablename__ = "chapter_vectors"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True)
    chapter_number = Column(String(20))
    chapter_title = Column(String(255))
    vector_id = Column(Integer)  # Milvus vector ID
    milvus_collection = Column(String(100))
    chunk_count = Column(Integer, default=1)
