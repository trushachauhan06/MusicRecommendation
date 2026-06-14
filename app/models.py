from datetime import datetime
from typing import List
from sqlalchemy import ForeignKey, String, Float, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # Relationships
    emotion_logs: Mapped[List["EmotionLog"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )

class EmotionLog(Base):
    __tablename__ = "emotion_logs"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    detected_emotion: Mapped[str] = mapped_column(String(50), nullable=False)
    confidence: Mapped[float] = mapped_column(Float, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # Relationships
    user: Mapped["User"] = relationship(back_populates="emotion_logs")
    recommendations: Mapped[List["SongRecommendation"]] = relationship(
        back_populates="emotion_log", cascade="all, delete-orphan"
    )

class SongRecommendation(Base):
    __tablename__ = "song_recommendations"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    emotion_log_id: Mapped[int] = mapped_column(
        ForeignKey("emotion_logs.id", ondelete="CASCADE"), nullable=False
    )
    track_name: Mapped[str] = mapped_column(String(255), nullable=False)
    artist: Mapped[str] = mapped_column(String(255), nullable=False)
    genre: Mapped[str] = mapped_column(String(100), nullable=True)
    spotify_url: Mapped[str] = mapped_column(String(255), nullable=True)
    match_score: Mapped[float] = mapped_column(Float, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # Relationships
    emotion_log: Mapped["EmotionLog"] = relationship(back_populates="recommendations")
