from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession


async def test_database_roundtrip(db_session: AsyncSession) -> None:
    """Proves the asyncpg + test-database wiring end-to-end (the fixture chain
    is what real model tests will build on)."""
    result = await db_session.execute(text("SELECT 1"))
    assert result.scalar_one() == 1
