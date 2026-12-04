from collections.abc import AsyncIterator

import pytest
from httpx import AsyncClient
from redis.asyncio import Redis
from sqlalchemy import text
from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import AsyncConnection, AsyncEngine, async_sessionmaker, create_async_engine

from app.config import DATABASE_URL
from app.main import app
from app.repos.db import Base, with_asyncpg_driver
from app.repos.dice_rolls import DiceRollRepo, open_dice_roll_repo
from app.repos.lobby_events import LobbyEvents, open_lobby_events
from app.repos.players import PlayerRepo, open_player_repo
from app.repos.redis_client import REDIS_URL
from tests.integration.streaming_transport import StreamingASGITransport

TEST_DATABASE = "quiz_test"
TEST_REDIS_DB = 1


def quiz_test_url() -> str:
    url = make_url(with_asyncpg_driver(DATABASE_URL)).set(database=TEST_DATABASE)
    return url.render_as_string(hide_password=False)


def test_redis_url() -> str:
    return f"{REDIS_URL.rsplit('/', 1)[0]}/{TEST_REDIS_DB}"


async def empty_tables(connection: AsyncConnection) -> None:
    tables = ", ".join(f'"{table.name}"' for table in Base.metadata.sorted_tables)
    await connection.execute(text(f"TRUNCATE {tables} RESTART IDENTITY"))


@pytest.fixture
async def test_engine() -> AsyncIterator[AsyncEngine]:
    engine = create_async_engine(quiz_test_url())
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
        await empty_tables(connection)
    yield engine
    await engine.dispose()


@pytest.fixture
async def test_redis() -> AsyncIterator[Redis]:
    redis = Redis.from_url(test_redis_url(), decode_responses=True)
    await redis.flushdb()
    yield redis
    await redis.aclose()


@pytest.fixture
async def client(test_engine: AsyncEngine, test_redis: Redis) -> AsyncIterator[AsyncClient]:
    sessions = async_sessionmaker(test_engine, expire_on_commit=False)

    async def open_test_player_repo() -> AsyncIterator[PlayerRepo]:
        async with sessions() as session:
            yield PlayerRepo(session)

    app.dependency_overrides[open_player_repo] = open_test_player_repo
    app.dependency_overrides[open_dice_roll_repo] = lambda: DiceRollRepo(test_redis)
    app.dependency_overrides[open_lobby_events] = lambda: LobbyEvents(test_redis)
    async with AsyncClient(transport=StreamingASGITransport(app), base_url="http://test") as client:
        yield client
    app.dependency_overrides.clear()
