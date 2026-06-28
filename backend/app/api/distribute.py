"""Distribution API endpoints"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional
from pydantic import BaseModel
from enum import Enum

from app.models.database import get_db
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)


class Platform(str, Enum):
    wechat = "wechat"
    zhihu = "zhihu"
    weibo = "weibo"
    bilibili = "bilibili"


class DistributeRequest(BaseModel):
    platforms: list[Platform]
    schedule_time: Optional[str] = None


class DistributeTaskResponse(BaseModel):
    platform: str
    status: str
    task_id: str


class DistributeResponse(BaseModel):
    tasks: list[DistributeTaskResponse]


@router.post("/{content_type}/{content_id}", response_model=DistributeResponse)
async def distribute_content(
    content_type: str,
    content_id: int,
    request: DistributeRequest,
    db: Session = Depends(get_db)
):
    """Distribute content to platforms"""
    logger.info(f"Distributing {content_type} {content_id} to {request.platforms}")
    tasks = [
        {"platform": p.value, "status": "pending", "task_id": f"task_{i}"}
        for i, p in enumerate(request.platforms)
    ]
    return {"tasks": tasks}


@router.get("/status/{task_id}")
async def get_distribute_status(
    task_id: str,
    db: Session = Depends(get_db)
):
    """Get distribution status"""
    return {
        "task_id": task_id,
        "platform": "wechat",
        "status": "success",
        "external_id": "xxx",
    }


@router.get("/history")
async def get_distribute_history(
    content_type: Optional[str] = None,
    platform: Optional[str] = None,
    page: int = 1,
    db: Session = Depends(get_db)
):
    """Get distribution history"""
    return {"items": [], "total": 0}
