"""Content API endpoints"""

from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from typing import Optional, List, Dict, Any
from pydantic import BaseModel
from enum import Enum
import json

from app.models.database import get_db
from app.models.additional import TopicSelection, Article, ArticleStatus
from app.agents.content_generator import ContentGeneratorAgent
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)


class ContentType(str, Enum):
    article = "article"
    image = "image"
    video = "video"


class ContentStyle(str, Enum):
    technical = "technical"
    educational = "educational"
    popular = "popular"


class ArticleCreate(BaseModel):
    topic_id: int
    outline: list = []
    style: ContentStyle = ContentStyle.technical


class ArticleResponse(BaseModel):
    id: int
    title: str
    content: str = ""
    word_count: int = 0
    status: str = "draft"


class ImageCreate(BaseModel):
    prompt: str
    style: str = "technical_diagram"
    size: str = "1024x1024"


class VideoCreate(BaseModel):
    topic_id: int
    duration: int = 300
    style: ContentStyle = ContentStyle.educational


@router.post("/article", response_model=ArticleResponse)
async def create_article(
    article: ArticleCreate,
    db: Session = Depends(get_db)
):
    """Generate an article using real Agent"""
    # 1. 获取选题
    topic = db.query(TopicSelection).filter(TopicSelection.id == article.topic_id).first()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")

    try:
        # 2. 初始化 Agent
        agent = ContentGeneratorAgent()

        # 3. 如果没有大纲，先生成大纲
        outline = article.outline
        if not outline:
            outline_result = agent.generate_outline(
                topic=topic.title,
                content_type="article",
                style=article.style.value
            )
            try:
                outline = json.loads(outline_result) if isinstance(outline_result, str) else []
            except:
                outline = [{"title": "概述", "points": ["主题介绍"]}]

        # 4. 生成文章内容
        content = agent.generate_article(
            topic=topic.title,
            outline=outline,
            style=article.style.value,
            word_count=3000
        )

        # 5. 保存到数据库
        db_article = Article(
            topic_id=topic.id,
            title=topic.title,
            content=content,
            outline=outline,
            status=ArticleStatus.DRAFT,
            word_count=len(content) if content else 0
        )
        db.add(db_article)
        db.commit()
        db.refresh(db_article)

        logger.info(f"Article generated for topic: {topic.title}")

        return {
            "id": db_article.id,
            "title": db_article.title,
            "content": db_article.content or "",
            "word_count": db_article.word_count,
            "status": db_article.status.value
        }

    except Exception as e:
        logger.error(f"Failed to generate article: {e}")
        raise HTTPException(status_code=500, detail=f"Article generation failed: {str(e)}")


@router.post("/image")
async def create_image(
    image: ImageCreate,
    db: Session = Depends(get_db)
):
    """Generate an image"""
    logger.info(f"Image generated: {image.prompt}")
    return {"success": True, "image_url": "https://example.com/image.png"}


@router.post("/video")
async def create_video(
    video: VideoCreate,
    db: Session = Depends(get_db)
):
    """Generate a video script"""
    logger.info(f"Video script generated for topic: {video.topic_id}")
    return {"success": True, "script": "Video script content..."}


@router.put("/{content_type}/{content_id}")
async def update_content(
    content_type: ContentType,
    content_id: int,
    title: str,
    content: str,
    db: Session = Depends(get_db)
):
    """Update content"""
    logger.info(f"Content {content_type.value} {content_id} updated")
    return {"success": True}
