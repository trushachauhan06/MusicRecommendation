from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from app.models import User, EmotionLog, SongRecommendation
from app.schemas import UserCreate, EmotionLogCreate, SongRecommendationCreate
from app.auth import get_password_hash

# User CRUD
async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    result = await db.execute(select(User).where(User.email == email))
    return result.scalars().first()

async def create_user(db: AsyncSession, user_in: UserCreate) -> User:
    hashed_password = get_password_hash(user_in.password)
    db_user = User(
        email=user_in.email,
        hashed_password=hashed_password,
    )
    db.add(db_user)
    await db.flush()  # to populate id
    return db_user

# Emotion Log CRUD
async def create_emotion_log(db: AsyncSession, user_id: int, log_in: EmotionLogCreate) -> EmotionLog:
    db_log = EmotionLog(
        user_id=user_id,
        detected_emotion=log_in.detected_emotion,
        confidence=log_in.confidence,
    )
    db.add(db_log)
    await db.flush()
    return db_log

# Song Recommendation CRUD
async def create_song_recommendation(
    db: AsyncSession, emotion_log_id: int, rec_in: SongRecommendationCreate
) -> SongRecommendation:
    db_rec = SongRecommendation(
        emotion_log_id=emotion_log_id,
        track_name=rec_in.track_name,
        artist=rec_in.artist,
        genre=rec_in.genre,
        spotify_url=rec_in.spotify_url,
        match_score=rec_in.match_score,
    )
    db.add(db_rec)
    await db.flush()
    return db_rec

# History retrieval
async def get_user_recommendation_history(db: AsyncSession, user_id: int):
    # Eagerly load recommendations for each emotion log
    result = await db.execute(
        select(EmotionLog)
        .where(EmotionLog.user_id == user_id)
        .options(selectinload(EmotionLog.recommendations))
        .order_by(EmotionLog.timestamp.desc())
    )
    return result.scalars().all()

