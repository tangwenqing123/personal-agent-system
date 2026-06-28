"""Selection (Topic) API endpoints"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from pydantic import BaseModel
from enum import Enum

from app.models.database import get_db
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)


class TopicType(str, Enum):
    article = "article"
    video = "video"
    image = "image"


class TopicStatus(str, Enum):
    draft = "draft"
    approved = "approved"
    in_progress = "in_progress"
    completed = "completed"


class SelectionCreate(BaseModel):
    title: str
    type: TopicType = TopicType.article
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


class SelectionListResponse(BaseModel):
    items: list
    total: int


@router.post("/create", response_model=SelectionResponse)
async def create_selection(
    selection: SelectionCreate,
    db: Session = Depends(get_db)
):
    """Create a new selection"""
    logger.info(f"Selection created: {selection.title}")
    return {
        "id": 1,
        "title": selection.title,
        "type": selection.type.value,
        "source": selection.source,
        "status": "draft",
        "priority": selection.priority,
    }


@router.get("", response_model=SelectionListResponse)
async def list_selections(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: Optional[str] = None,
    type: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get selections list"""
    return {"items": [], "total": 0}


@router.put("/{selection_id}/approve")
async def approve_selection(
    selection_id: int,
    approved: bool,
    comment: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Approve a selection"""
    logger.info(f"Selection {selection_id} approved: {approved}")
    return {"success": True}


@router.put("/{selection_id}/status")
async def update_selection_status(
    selection_id: int,
    status: TopicStatus,
    db: Session = Depends(get_db)
):
    """Update selection status"""
    logger.info(f"Selection {selection_id} status: {status}")
    return {"success": True}
