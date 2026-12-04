"""Separate step: create all tables once.

Run from backend/:  .venv/bin/python -m app.repos.create_tables
"""

import asyncio

from app.repos import models  # noqa: F401  (registers every table on Base)
from app.repos.db import Base, engine


async def main() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await engine.dispose()
    print("Tables created (existing ones left as they are).")


if __name__ == "__main__":
    asyncio.run(main())
