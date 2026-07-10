from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.config import get_settings

settings = get_settings()

# Built at import time from DATABASE_URL — CI and the test suite rely on this
# (tests override get_db with their own engine; see tests/conftest.py).
engine = create_async_engine(settings.database_url, future=True)

async_session_factory = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields an AsyncSession and ensures it is closed."""
    async with async_session_factory() as session:
        yield session
