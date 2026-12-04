from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.player import Player
from app.repos.db import SessionLocal
from app.repos.models import User


class DuplicateGameTag(Exception):
    pass


class PlayerRepo:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    @asynccontextmanager
    async def locked(self) -> AsyncIterator[None]:
        async with self._session.begin():
            # Only one join at a time, so two joins can't both pass the lobby checks.
            await self._session.execute(text('LOCK TABLE "user" IN SHARE ROW EXCLUSIVE MODE'))
            yield

    @asynccontextmanager
    async def transaction(self) -> AsyncIterator[None]:
        async with self._session.begin():
            yield

    async def get_all_players(self) -> list[Player]:
        users = await self._session.scalars(select(User).order_by(User.id))
        return [to_player(user) for user in users]

    async def add_player(self, game_tag: str) -> Player:
        user = User(game_tag=game_tag)
        self._session.add(user)
        try:
            await self._session.flush()
        except IntegrityError as exc:
            raise DuplicateGameTag() from exc
        return to_player(user)


def to_player(user: User) -> Player:
    return Player(id=user.id, game_tag=user.game_tag, is_host=user.is_host == 1)


async def open_player_repo() -> AsyncIterator[PlayerRepo]:
    async with SessionLocal() as session:
        yield PlayerRepo(session)
