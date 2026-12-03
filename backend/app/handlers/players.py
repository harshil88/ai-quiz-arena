from sqlalchemy.ext.asyncio import AsyncSession

from app.errors import AppError
from app.queries import players as queries

MAX_TAG_LENGTH = 30


async def list_players(session: AsyncSession) -> list[dict]:
    users = await queries.get_all_players(session)
    return [{"user_id": user.id, "game_tag": user.game_tag, "is_host": user.is_host} for user in users]


async def add_player(session: AsyncSession, game_tag: str) -> dict:
    if game_tag == "":
        raise AppError("TAG_EMPTY")
    if len(game_tag) > MAX_TAG_LENGTH:
        raise AppError("TAG_TOO_LONG")

    try:
        user = await queries.add_player(session, game_tag)
    except queries.TagTaken:
        raise AppError("TAG_TAKEN") from None
    except queries.LobbyFull:
        raise AppError("LOBBY_FULL") from None

    return {"id": str(user.id), "game_tag": user.game_tag, "is_host": user.is_host}
