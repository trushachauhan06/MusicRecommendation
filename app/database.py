from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from app.config import settings

# Create asynchronous engine
engine = create_async_engine(settings.DATABASE_URL, echo=False)

# Create session factory
async_session = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Declarative base class for models
class Base(DeclarativeBase):
    pass

# Dependency to get db session in async contexts
async def get_db():
    async with async_session() as session:
        yield session
        await session.commit()
