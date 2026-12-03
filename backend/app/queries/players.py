from sqlalchemy import func, select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import User

LOBBY_SIZE = 5


class TagTaken(Exception):
    pass


class LobbyFull(Exception):
    pass


async def get_all_players(session: AsyncSession) -> list[User]:
    result = await session.scalars(select(User).order_by(User.id))
    return list(result)


async def add_player(session: AsyncSession, game_tag: str) -> User:
    async with session.begin():
        # Only one add_player at a time, so two joins can't both pass the checks below.
        await session.execute(text('LOCK TABLE "user" IN SHARE ROW EXCLUSIVE MODE'))

        taken = await session.scalar(
            select(select(User.id).where(func.lower(User.game_tag) == func.lower(game_tag)).exists())
        )
        if taken:
            raise TagTaken()

        count = await session.scalar(select(func.count()).select_from(User))
        if count is not None and count >= LOBBY_SIZE:
            raise LobbyFull()

        user = User(game_tag=game_tag)
        session.add(user)
        try:
            await session.flush()
        except IntegrityError as exc:
            raise TagTaken() from exc
    return user
