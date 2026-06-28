"""Knowledge Elements API endpoints"""

from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.models.database import get_db
from app.models.knowledge import (
    Terminology, Schema, MentalModel,
    InterpretationFramework, ChapterVector
)
from app.schemas import (
    TerminologyResponse, SchemaResponse,
    MentalModelResponse, FrameworkResponse,
    SearchRequest, SearchResponse, SearchResult
)
from app.services.vector_service import vector_service
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)


# Terminologies
@router.get("/{book_id}/terminologies")
async def get_terminologies(
    book_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get book terminologies"""
    query = db.query(Terminology).filter(Terminology.book_id == book_id)

    if keyword:
        query = query.filter(Terminology.term.contains(keyword))

    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return {"items": items, "total": total}


# Schemas
@router.get("/{book_id}/schemas")
async def get_schemas(
    book_id: int,
    db: Session = Depends(get_db)
):
    """Get book schemas"""
    items = db.query(Schema).filter(Schema.book_id == book_id).all()
    return {"items": items, "total": len(items)}


# Mental Models
@router.get("/{book_id}/mental-models")
async def get_mental_models(
    book_id: int,
    db: Session = Depends(get_db)
):
    """Get book mental models"""
    items = db.query(MentalModel).filter(MentalModel.book_id == book_id).all()
    return {"items": items, "total": len(items)}


# Frameworks
@router.get("/{book_id}/frameworks")
async def get_frameworks(
    book_id: int,
    db: Session = Depends(get_db)
):
    """Get book interpretation frameworks"""
    items = db.query(InterpretationFramework).filter(
        InterpretationFramework.book_id == book_id
    ).all()
    return {"items": items, "total": len(items)}


# Vector Search
@router.get("/{book_id}/search", response_model=SearchResponse)
async def search_in_book(
    book_id: int,
    request: SearchRequest,
    db: Session = Depends(get_db)
):
    """Search within book using vector similarity"""
    # TODO: Generate embedding for query
    # For now, return empty results
    logger.info(f"Search in book {book_id}: {request.query}")

    # Placeholder - in production, use OpenAI to generate embedding
    # query_embedding = generate_embedding(request.query)
    # results = vector_service.search(
    #     query_embedding=query_embedding,
    #     top_k=request.top_k,
    #     book_id=book_id
    # )

    return {"results": []}


# Process Status
@router.get("/{book_id}/process/status")
async def get_process_status(
    book_id: int,
    db: Session = Depends(get_db)
):
    """Get book processing status"""
    from app.models.book import Book

    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    # Count knowledge elements
    term_count = db.query(Terminology).filter(Terminology.book_id == book_id).count()
    schema_count = db.query(Schema).filter(Schema.book_id == book_id).count()
    model_count = db.query(MentalModel).filter(MentalModel.book_id == book_id).count()
    framework_count = db.query(InterpretationFramework).filter(
        InterpretationFramework.book_id == book_id
    ).count()

    return {
        "status": book.status,
        "progress": {
            "terminology": min(100, term_count * 10) if term_count < 10 else 100,
            "schema": min(100, schema_count * 10) if schema_count < 10 else 100,
            "mental_model": min(100, model_count * 10) if model_count < 10 else 100,
            "framework": min(100, framework_count * 10) if framework_count < 10 else 100,
            "vector": 100 if book.vector_status == "completed" else 0
        },
        "total_terminologies": term_count,
        "total_schemas": schema_count,
        "total_mental_models": model_count,
        "total_frameworks": framework_count
    }


# Trigger Process
@router.get("/{book_id}/process")
async def trigger_process(
    book_id: int,
    db: Session = Depends(get_db)
):
    """Trigger knowledge extraction process for a book"""
    from app.models.book import Book
    from app.agents.knowledge_extractor import knowledge_extractor

    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    if book.status == "processing":
        raise HTTPException(status_code=400, detail="Book is already being processed")

    # Update status
    book.status = "processing"
    db.commit()

    # TODO: Run extraction in background with Celery
    # For now, just return task info
    logger.info(f"Triggered knowledge extraction for book {book_id}")

    return {
        "task_id": f"task_{book_id}",
        "status": "processing",
        "message": "Knowledge extraction started"
    }
