"""Celery configuration and tasks"""

from celery import Celery
from celery.schedules import crontab

from app.utils.config import settings
from app.utils.logger import get_logger

# Initialize Celery
celery_app = Celery(
    "mindforge",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

# Celery configuration
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Shanghai",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=3600,  # 1 hour max
    task_soft_time_limit=3000,  # 50 minutes soft limit
    worker_prefetch_multiplier=4,
    worker_max_tasks_per_child=100,
)

# Auto-discover tasks
celery_app.autodiscover_tasks(["app.workers"])


logger = get_logger(__name__)


@celery_app.task(bind=True, name="process_book")
def process_book_task(self, book_id: int):
    """Background task to process a book and extract knowledge elements"""
    from sqlalchemy.orm import Session
    from app.models.database import SessionLocal
    from app.models.book import Book, BookStatus, VectorStatus
    from app.models.knowledge import Terminology, Schema, MentalModel, InterpretationFramework
    from app.agents.knowledge_extractor import knowledge_extractor

    db: Session = SessionLocal()
    try:
        logger.info(f"Starting book processing task for book {book_id}")

        # Get book
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            logger.error(f"Book {book_id} not found")
            return {"error": "Book not found"}

        # Update status
        book.status = BookStatus.PROCESSING
        db.commit()

        # TODO: In production, read actual book content from file_url
        # For now, use sample text
        sample_text = f"""
        深度学习是机器学习的一个分支，它是一种以人工神经网络为架构，
        对数据进行表征学习的算法。神经网络由大量的神经元组成，
        每个神经元接收输入，进行加权求和，然后通过激活函数产生输出。

        梯度下降是深度学习中最重要的优化算法之一。它通过计算损失函数
        关于参数的梯度，来更新参数以最小化损失函数。常用的梯度下降
        变体包括SGD、Adam、RMSprop等。

        反向传播算法是训练神经网络的核心。它通过链式法则计算损失函数
        关于每个参数的梯度，然后使用梯度下降更新参数。

        卷积神经网络(CNN)是一种专门用于处理网格结构数据（如图像）的
        神经网络。CNN的核心操作是卷积，它通过滑动窗口在输入上提取特征。

        循环神经网络(RNN)是一种用于处理序列数据的神经网络。RNN的特点
        是能够保持隐藏状态，从而捕获序列中的上下文信息。长短期记忆网络(LSTM)
        和门控循环单元(GRU)是RNN的改进版本，解决了梯度消失问题。
        """

        # Extract knowledge elements
        result = knowledge_extractor.extract_all(sample_text)

        # Save to database
        # Terminologies
        for term in result.terminologies:
            db_term = Terminology(
                book_id=book_id,
                term=term.term,
                definition=term.definition,
                first_defined_chapter=term.first_defined_chapter,
                related_terms=term.related_terms,
                occurrence_count=len(term.related_terms) + 1,
            )
            db.add(db_term)

        # Schemas
        for schema in result.schemas:
            db_schema = Schema(
                book_id=book_id,
                name=schema.name,
                description=schema.description,
                code_pattern=schema.code_pattern,
                occurrence_locations=[schema.location],
                recurrence_count=1,
            )
            db.add(db_schema)

        # Mental Models
        for model in result.mental_models:
            db_model = MentalModel(
                book_id=book_id,
                name=model.name,
                input_description=model.input_description,
                processing_steps=model.processing_steps,
                output_description=model.output_description,
                side_effects=model.side_effects,
                boundary_conditions=model.boundary_conditions,
                chapter_reference=model.chapter_reference,
            )
            db.add(db_model)

        # Frameworks
        for framework in result.frameworks:
            db_framework = InterpretationFramework(
                book_id=book_id,
                name=framework.name,
                scope=framework.scope,
                content=framework.content,
                location=framework.location,
                chapter_reference=framework.chapter_reference,
            )
            db.add(db_framework)

        db.commit()

        # Update status to completed
        book.status = BookStatus.COMPLETED
        book.vector_status = VectorStatus.COMPLETED
        db.commit()

        logger.info(f"Book {book_id} processed successfully")
        return {
            "success": True,
            "book_id": book_id,
            "terminologies": len(result.terminologies),
            "schemas": len(result.schemas),
            "mental_models": len(result.mental_models),
            "frameworks": len(result.frameworks),
        }

    except Exception as e:
        logger.error(f"Error processing book {book_id}: {e}")
        book = db.query(Book).filter(Book.id == book_id).first()
        if book:
            book.status = BookStatus.FAILED
            db.commit()
        raise

    finally:
        db.close()


@celery_app.task(name="fetch_hot_topics")
def fetch_hot_topics_task():
    """Background task to fetch hot topics from external sources"""
    # TODO: Implement actual hot topic fetching
    logger.info("Fetching hot topics...")
    return {"success": True, "count": 0}


@celery_app.task(name="collect_feedback_data")
def collect_feedback_data_task():
    """Background task to collect feedback data from distribution platforms"""
    # TODO: Implement actual feedback collection
    logger.info("Collecting feedback data...")
    return {"success": True}


# Celery beat schedule for periodic tasks
celery_app.conf.beat_schedule = {
    "fetch-hot-topics-hourly": {
        "task": "fetch_hot_topics",
        "schedule": crontab(minute=0, hour="*/1"),
    },
    "collect-feedback-daily": {
        "task": "collect_feedback_data",
        "schedule": crontab(hour=2, minute=0),
    },
}
