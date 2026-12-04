from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from redis.asyncio import Redis
from redis.asyncio.client import PubSub

from app.repos.redis_client import redis_client

LOBBY_CHANNEL = "lobby"


class LobbyEvents:
    def __init__(self, redis: Redis) -> None:
        self._redis = redis

    async def announce_change(self) -> None:
        await self._redis.publish(LOBBY_CHANNEL, "changed")

    @asynccontextmanager
    async def listen(self) -> AsyncIterator[AsyncIterator[None]]:
        async with self._redis.pubsub() as pubsub:
            await pubsub.subscribe(LOBBY_CHANNEL)
            yield changes(pubsub)


async def changes(pubsub: PubSub) -> AsyncIterator[None]:
    async for message in pubsub.listen():
        if message["type"] == "message":
            yield


def open_lobby_events() -> LobbyEvents:
    return LobbyEvents(redis_client)
