from collections.abc import AsyncIterable
from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.sse import EventSourceResponse

from app.api.dependencies import get_watch_lobby
from app.domain.player_status import PlayerStatus
from app.services.watch_lobby import WatchLobby

router = APIRouter()


@router.get("/events", response_class=EventSourceResponse)
async def stream_events(watch_lobby: Annotated[WatchLobby, Depends(get_watch_lobby)]) -> AsyncIterable[list[dict]]:
    async for statuses in watch_lobby():
        yield [status_body(status) for status in statuses]


def status_body(status: PlayerStatus) -> dict:
    return {
        "user_id": str(status.user_id),
        "total_score": status.total_score,
        "is_current": int(status.is_current),
        "is_online": int(status.is_online),
    }
