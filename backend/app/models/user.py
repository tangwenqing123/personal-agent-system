"""User model"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.models.database import Base


class User(Base):
    """User model"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), default="user")  # admin, editor, user
    created_at = Column(DateTime, server_default=func.now())
