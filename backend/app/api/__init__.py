"""API router aggregation"""

from fastapi import APIRouter

from app.api import (
    books,
    knowledge,
    learning,
    topics,
    selection,
    content,
    distribute,
    feedback,
    auth,
)

router = APIRouter()

# Include all sub-routers
router.include_router(auth.router, prefix="/auth", tags=["Auth"])
router.include_router(books.router, prefix="/books", tags=["Books"])
router.include_router(knowledge.router, prefix="/books", tags=["Knowledge"])
router.include_router(learning.router, prefix="/learning", tags=["Learning"])
router.include_router(topics.router, prefix="/topics", tags=["Topics"])
router.include_router(selection.router, prefix="/selection", tags=["Selection"])
router.include_router(content.router, prefix="/content", tags=["Content"])
router.include_router(distribute.router, prefix="/distribute", tags=["Distribute"])
router.include_router(feedback.router, prefix="/feedback", tags=["Feedback"])
