from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_session
from app.handlers import players as handlers

router = APIRouter()

Session = Annotated[AsyncSession, Depends(get_session)]


class AddPlayerBody(BaseModel):
    game_tag: str


@router.get("/players", status_code=200)
async def list_players(session: Session) -> list[dict]:
    return await handlers.list_players(session)


@router.post("/players", status_code=200)
async def add_player(body: AddPlayerBody, session: Session) -> dict:
    return await handlers.add_player(session, body.game_tag)
