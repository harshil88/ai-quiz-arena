from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from app.config import DATABASE_URL


def with_asyncpg_driver(url: str) -> str:
    return make_url(url).set(drivername="postgresql+asyncpg").render_as_string(hide_password=False)


class Base(DeclarativeBase):
    pass


engine = create_async_engine(with_asyncpg_driver(DATABASE_URL))
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)
