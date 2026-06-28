"""Pydantic schemas for API request/response models"""

from typing import Optional, List, Any, Dict
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


# Enums
class BookStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ElementType(str, Enum):
    TERMINOLOGY = "terminology"
    SCHEMA = "schema"
    MENTAL_MODEL = "mental_model"
    FRAMEWORK = "framework"


# Book Schemas
class BookCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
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
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class BookDetailResponse(BookResponse):
    total_terminologies: int = 0
    total_schemas: int = 0
    total_mental_models: int = 0
    total_frameworks: int = 0


# Terminology Schemas
class TerminologyResponse(BaseModel):
    id: int
    book_id: int
    term: str
    definition: str
    first_defined_chapter: Optional[str]
    occurrence_count: int
    related_terms: List[str] = []

    class Config:
        from_attributes = True


# Schema Schemas
class SchemaResponse(BaseModel):
    id: int
    book_id: int
    name: str
    description: Optional[str]
    code_pattern: Optional[str]
    occurrence_locations: List[str] = []
    recurrence_count: int

    class Config:
        from_attributes = True


# Mental Model Schemas
class MentalModelResponse(BaseModel):
    id: int
    book_id: int
    name: str
    input_description: Optional[str]
    processing_steps: str
    output_description: Optional[str]
    side_effects: Optional[str]
    boundary_conditions: Optional[str]
    chapter_reference: Optional[str]

    class Config:
        from_attributes = True


# Framework Schemas
class FrameworkResponse(BaseModel):
    id: int
    book_id: int
    name: str
    scope: str
    content: str
    location: Optional[str]
    chapter_reference: Optional[str]

    class Config:
        from_attributes = True


# Search Schemas
class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1)
    top_k: int = Field(default=5, ge=1, le=20)


class SearchResult(BaseModel):
    id: int
    distance: float
    book_id: int
    chapter_number: str
    chunk_text: str


class SearchResponse(BaseModel):
    results: List[SearchResult]


# Learning Schemas
class LearningPathResponse(BaseModel):
    book_id: int
    book_title: str
    elements: List[Dict[str, Any]] = []
    total_elements: int = 0


class TodayLearningResponse(BaseModel):
    review_items: List[Dict[str, Any]] = []
    new_items: List[Dict[str, Any]] = []


class LearningStatsResponse(BaseModel):
    total_learned: int = 0
    total_mastered: int = 0
    total_reviewing: int = 0
    streak_days: int = 0
    this_week: Dict[str, Any] = {}


class ReviewRequest(BaseModel):
    element_type: ElementType
    element_id: int
    result: str  # correct, incorrect, skip


# Hot Topics Schemas
class HotTopicResponse(BaseModel):
    id: int
    topic: str
    heat_score: int
    category: Optional[str]
    trend: str = "up"
    source: str

    class Config:
        from_attributes = True


class HotTopicListResponse(BaseModel):
    items: List[HotTopicResponse]
    total: int
    page: int
    page_size: int


class TrackTopicRequest(BaseModel):
    topic: str = Field(..., min_length=1)
    source: str = Field(..., min_length=1)


# Selection Schemas
class SelectionCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=500)
    type: str = "article"
    source: str = "manual"
    related_book_id: Optional[int] = None
    related_topic_id: Optional[int] = None
    priority: int = 0


class SelectionResponse(BaseModel):
    id: int
    title: str
    type: str
    source: str
    status: str
    priority: int
    related_book_title: Optional[str] = None
    related_topic_title: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ApprovalRequest(BaseModel):
    approved: bool
    comment: Optional[str] = None


class StatusUpdateRequest(BaseModel):
    status: str


# Content Schemas
class ArticleCreate(BaseModel):
    topic_id: int
    outline: List[str] = []
    style: str = "technical"


class ArticleResponse(BaseModel):
    id: int
    title: str
    content: str
    outline: List[str] = []
    word_count: int
    status: str

    class Config:
        from_attributes = True


class ImageCreate(BaseModel):
    prompt: str
    style: str = "technical_diagram"
    size: str = "1024x1024"


class VideoCreate(BaseModel):
    topic_id: int
    duration: int = 300
    style: str = "educational"


class ContentUpdateRequest(BaseModel):
    title: str
    content: str


# Distribution Schemas
class DistributeRequest(BaseModel):
    platforms: List[str]
    schedule_time: Optional[str] = None


class DistributeTaskResponse(BaseModel):
    platform: str
    status: str
    task_id: str


class DistributeResponse(BaseModel):
    tasks: List[DistributeTaskResponse]


class DistributeStatusResponse(BaseModel):
    task_id: str
    platform: str
    status: str
    external_id: Optional[str]
    published_at: Optional[datetime]


# Feedback Schemas
class OverviewData(BaseModel):
    total_articles: int = 0
    total_views: int = 0
    total_likes: int = 0
    total_comments: int = 0
    total_shares: int = 0


class TrendData(BaseModel):
    date: str
    views: int = 0
    likes: int = 0
    comments: int = 0


class AnalyticsResponse(BaseModel):
    overview: OverviewData
    trend: List[TrendData] = []


class PlatformData(BaseModel):
    platform: str
    views: int = 0
    likes: int = 0
    comments: int = 0


class PerformanceResponse(BaseModel):
    content_id: int
    views: int = 0
    likes: int = 0
    comments: int = 0
    shares: int = 0
    platforms: List[PlatformData] = []


class LearningBookData(BaseModel):
    book_id: int
    book_title: str
    learned_elements: int = 0
    mastered_elements: int = 0
    completion_rate: float = 0.0


class LearningFeedbackResponse(BaseModel):
    books: List[LearningBookData] = []
    total_mastery: float = 0.0


# Common Response
class SuccessResponse(BaseModel):
    success: bool = True
    message: str = "操作成功"


class ErrorResponse(BaseModel):
    success: bool = False
    error: Dict[str, str] = {}


class PaginatedResponse(BaseModel):
    items: List[Any]
    total: int
    page: int
    page_size: int
