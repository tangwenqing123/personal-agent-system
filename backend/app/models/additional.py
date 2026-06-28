"""Additional Models - Learning, Topic, Content, Distribution, Feedback"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON, Enum as SQLEnum
from sqlalchemy.sql import func
import enum

from app.models.database import Base


# Learning Records
class LearningStatus(str, enum.Enum):
    NEW = "new"
    LEARNING = "learning"
    MASTERED = "mastered"
    REVIEWING = "reviewing"


class LearningRecord(Base):
    """Learning Record model - 学习记录"""
    __tablename__ = "learning_records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    book_id = Column(Integer, ForeignKey("books.id", ondelete="SET NULL"), index=True)
    element_type = Column(String(20), nullable=False)  # terminology, schema, mental_model, framework
    element_id = Column(Integer, nullable=False)
    status = Column(SQLEnum(LearningStatus), default=LearningStatus.NEW)
    review_count = Column(Integer, default=0)
    next_review_date = Column(DateTime)
    last_reviewed_at = Column(DateTime)
    created_at = Column(DateTime, server_default=func.now())


# Hot Topics
class HotTopicStatus(str, enum.Enum):
    ACTIVE = "active"
    COOLING = "cooling"
    ARCHIVED = "archived"


class HotTopic(Base):
    """Hot Topic model - 热点话题"""
    __tablename__ = "hot_topics"

    id = Column(Integer, primary_key=True, index=True)
    topic = Column(String(255), nullable=False, index=True)
    source = Column(String(100))
    heat_score = Column(Integer, default=0)
    related_terms = Column(JSON, default=list)
    status = Column(SQLEnum(HotTopicStatus), default=HotTopicStatus.ACTIVE)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())


# Topic Selection
class TopicType(str, enum.Enum):
    ARTICLE = "article"
    VIDEO = "video"
    IMAGE = "image"
    MULTI = "multi"


class TopicSource(str, enum.Enum):
    KNOWLEDGE_BASE = "knowledge_base"
    HOT_TOPIC = "hot_topic"
    MANUAL = "manual"


class SelectionStatus(str, enum.Enum):
    DRAFT = "draft"
    APPROVED = "approved"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    PUBLISHED = "published"


class TopicSelection(Base):
    """Topic Selection model - 选题"""
    __tablename__ = "topic_selections"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    type = Column(SQLEnum(TopicType), default=TopicType.ARTICLE)
    source = Column(SQLEnum(TopicSource), default=TopicSource.MANUAL)
    related_book_id = Column(Integer, ForeignKey("books.id", ondelete="SET NULL"))
    related_topic_id = Column(Integer, ForeignKey("hot_topics.id", ondelete="SET NULL"))
    status = Column(SQLEnum(SelectionStatus), default=SelectionStatus.DRAFT)
    priority = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())


# Article Content
class ArticleStatus(str, enum.Enum):
    DRAFT = "draft"
    REVIEWING = "reviewing"
    APPROVED = "approved"
    PUBLISHED = "published"


class Article(Base):
    """Article model - 文章"""
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("topic_selections.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(500))
    content = Column(Text)
    outline = Column(JSON, default=list)
    status = Column(SQLEnum(ArticleStatus), default=ArticleStatus.DRAFT)
    word_count = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())


# Distribution
class DistributionStatus(str, enum.Enum):
    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"


class DistributionPlatform(str, enum.Enum):
    WECHAT = "wechat"
    ZHIHU = "zhihu"
    WEIBO = "weibo"
    BILIBILI = "bilibili"


class DistributionLog(Base):
    """Distribution Log model - 分发记录"""
    __tablename__ = "distribution_logs"

    id = Column(Integer, primary_key=True, index=True)
    content_type = Column(String(20), nullable=False)  # article, image, video
    content_id = Column(Integer, nullable=False)
    platform = Column(SQLEnum(DistributionPlatform), nullable=False)
    status = Column(SQLEnum(DistributionStatus), default=DistributionStatus.PENDING)
    external_id = Column(String(255))
    error_message = Column(Text)
    distributed_at = Column(DateTime)
    created_at = Column(DateTime, server_default=func.now())


# Feedback Data
class FeedbackData(Base):
    """Feedback Data model - 数据反馈"""
    __tablename__ = "feedback_data"

    id = Column(Integer, primary_key=True, index=True)
    content_type = Column(String(20), nullable=False)
    content_id = Column(Integer, nullable=False)
    views = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    collected_at = Column(DateTime)
    created_at = Column(DateTime, server_default=func.now())
