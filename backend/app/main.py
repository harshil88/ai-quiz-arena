from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db import engine
from app.errors import AppError, app_error_handler
from app.routers import players


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    yield
    await engine.dispose()


app = FastAPI(title="AI Quiz Arena", lifespan=lifespan)

app.add_exception_handler(AppError, app_error_handler)

app.include_router(players.router)
