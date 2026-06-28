"""Learning API endpoints"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from pydantic import BaseModel

from app.models.database import get_db
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)


class LearningPathResponse(BaseModel):
    book_id: int
    book_title: str
    total_elements: int


class TodayLearningResponse(BaseModel):
    review_items: list = []
    new_items: list = []


class LearningStatsResponse(BaseModel):
    total_learned: int = 0
    total_mastered: int = 0
    total_reviewing: int = 0
    streak_days: int = 0


@router.get("/path/{book_id}", response_model=LearningPathResponse)
async def get_learning_path(book_id: int, db: Session = Depends(get_db)):
    """Get learning path for a book"""
    return {
        "book_id": book_id,
        "book_title": "Sample Book",
        "total_elements": 0,
    }


@router.get("/today", response_model=TodayLearningResponse)
async def get_today_learning(db: Session = Depends(get_db)):
    """Get today's learning items"""
    return {"review_items": [], "new_items": []}


@router.get("/stats", response_model=LearningStatsResponse)
async def get_learning_stats(db: Session = Depends(get_db)):
    """Get learning statistics"""
    return {
        "total_learned": 0,
        "total_mastered": 0,
        "total_reviewing": 0,
        "streak_days": 0,
    }


@router.post("/review")
async def submit_review(
    element_type: str,
    element_id: int,
    result: str,
    db: Session = Depends(get_db)
):
    """Submit learning review"""
    logger.info(f"Review submitted: {element_type}_{element_id} = {result}")
    return {"success": True}
