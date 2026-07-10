"""Shared fixtures for the backend test suite.

Tests run against a dedicated test database (``myapp_test``, created by
docker/initdb on first `docker compose up`) so they never touch dev data. The
app's ``get_db`` dependency is overridden so requests use a session bound to a
test engine created inside the same event loop as the HTTP client.

pytest-asyncio (auto mode) runs each test in its own event loop, and asyncpg
pins connections to the loop they were created in. So the engine is
function-scoped: a fresh engine is built inside each test's loop. The schema is
created once per session in a throwaway loop that is fully disposed before any
per-test loop starts.

One suite at a time: the test database is shared, so never run two pytest
invocations (or two `git push` pre-push hooks) concurrently.
"""

import asyncio
from collections.abc import AsyncGenerator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.db.base import Base
from app.db.session import get_db
from app.main import create_app

TEST_ASYNC_DATABASE_URL = "postgresql+asyncpg://myapp:myapp@localhost:5432/myapp_test"


@pytest.fixture(scope="session", autouse=True)
def _schema() -> None:
    """Build the schema once per session in a throwaway event loop.

    Runs and fully disposes its own engine before any per-test loop starts, so
    no asyncpg connection is ever shared across loops. (With no models yet this
    is a no-op create_all, but it proves the DB wiring end-to-end.)
    """

    async def _create() -> None:
        eng = create_async_engine(TEST_ASYNC_DATABASE_URL, future=True)
        async with eng.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        await eng.dispose()

    asyncio.run(_create())


@pytest_asyncio.fixture
async def db_engine() -> AsyncGenerator[AsyncEngine, None]:
    """A fresh engine per test, created inside the test's own event loop."""
    engine = create_async_engine(TEST_ASYNC_DATABASE_URL, future=True)
    yield engine
    await engine.dispose()


@pytest_asyncio.fixture
async def db_session(db_engine: AsyncEngine) -> AsyncGenerator[AsyncSession, None]:
    factory = async_sessionmaker(bind=db_engine, class_=AsyncSession, expire_on_commit=False)
    async with factory() as session:
        yield session


@pytest_asyncio.fixture
async def client(db_engine: AsyncEngine) -> AsyncGenerator[AsyncClient, None]:
    """HTTP client against a fresh app instance, with get_db bound to the
    test engine."""
    app = create_app()
    factory = async_sessionmaker(bind=db_engine, class_=AsyncSession, expire_on_commit=False)

    async def _override_get_db() -> AsyncGenerator[AsyncSession, None]:
        async with factory() as session:
            yield session

    app.dependency_overrides[get_db] = _override_get_db
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as http:
        yield http
