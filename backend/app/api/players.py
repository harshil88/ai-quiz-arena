from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.api.dependencies import get_add_player, get_list_players
from app.domain.player import Player
from app.services.add_player import AddPlayer
from app.services.list_players import ListPlayers

router = APIRouter()


class AddPlayerBody(BaseModel):
    game_tag: str


@router.get("/players", status_code=200)
async def list_players(list_players: Annotated[ListPlayers, Depends(get_list_players)]) -> list[dict]:
    return [listed_player(player) for player in await list_players()]


@router.post("/players", status_code=200)
async def add_player(body: AddPlayerBody, add_player: Annotated[AddPlayer, Depends(get_add_player)]) -> dict:
    return added_player(await add_player(body.game_tag))


def listed_player(player: Player) -> dict:
    return {"user_id": player.id, "game_tag": player.game_tag, "is_host": int(player.is_host)}


def added_player(player: Player) -> dict:
    return {"id": str(player.id), "game_tag": player.game_tag, "is_host": int(player.is_host)}
