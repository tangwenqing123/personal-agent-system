"""Hot Topics API endpoints"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from pydantic import BaseModel

from app.models.database import get_db
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)


class HotTopicResponse(BaseModel):
    id: int
    topic: str
    heat_score: int
    category: Optional[str] = None
    trend: str = "up"
    source: str


class HotTopicListResponse(BaseModel):
    items: list
    total: int


@router.get("/hot", response_model=HotTopicListResponse)
async def get_hot_topics(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    category: Optional[str] = None,
    days: int = Query(7, ge=1),
    db: Session = Depends(get_db)
):
    """Get hot topics list"""
    return {"items": [], "total": 0}


@router.post("/track")
async def track_topic(
    topic: str,
    source: str,
    db: Session = Depends(get_db)
):
    """Track a new topic"""
    logger.info(f"Tracking topic: {topic} from {source}")
    return {"success": True, "id": 1}
