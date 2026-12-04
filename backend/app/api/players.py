from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.dependencies import get_add_player
from app.domain.player import Player
from app.services.add_player import AddPlayer

router = APIRouter()


class AddPlayerBody(BaseModel):
    game_tag: str


@router.post("/players", status_code=200)
async def add_player(body: AddPlayerBody, add_player: Annotated[AddPlayer, Depends(get_add_player)]) -> dict:
    return added_player(await add_player(body.game_tag))


def added_player(player: Player) -> dict:
    return {"id": str(player.id), "game_tag": player.game_tag, "is_host": int(player.is_host)}
