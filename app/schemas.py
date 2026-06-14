from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr, ConfigDict

# Token schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# User schemas
class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# Song Recommendation schemas
class SongRecommendationBase(BaseModel):
    track_name: str
    artist: str
    genre: Optional[str] = None
    spotify_url: Optional[str] = None
    match_score: float

class SongRecommendationCreate(SongRecommendationBase):
    pass

class SongRecommendationOut(SongRecommendationBase):
    id: int
    emotion_log_id: int
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)

# Emotion Log schemas
class EmotionLogBase(BaseModel):
    detected_emotion: str
    confidence: float

class EmotionLogCreate(EmotionLogBase):
    pass

class EmotionLogOut(EmotionLogBase):
    id: int
    user_id: int
    timestamp: datetime
    recommendations: List[SongRecommendationOut] = []

    model_config = ConfigDict(from_attributes=True)
