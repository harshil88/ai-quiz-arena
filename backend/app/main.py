from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import players
from app.api.errors import domain_error_handler
from app.domain.errors import DomainError
from app.repos.db import engine


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    yield
    await engine.dispose()


app = FastAPI(title="AI Quiz Arena", lifespan=lifespan)

app.add_exception_handler(DomainError, domain_error_handler)

app.include_router(players.router)
