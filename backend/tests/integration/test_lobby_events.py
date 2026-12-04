import asyncio
import json
from collections.abc import AsyncIterator

from httpx import AsyncClient, Response

UPDATE_TIMEOUT_SECONDS = 5


async def test_L1_S10_everyone_sees_joins_live(client: AsyncClient) -> None:
    neon_fox = await join(client, "neon_fox")
    priya = await join(client, "Priya")

    async with client.stream("GET", "/events") as stream:
        lobby = lobby_updates(stream)
        # The first event means the stream is subscribed, so the joins below can't be missed.
        await next_update(lobby)

        taco_cat = await join(client, "tacoCat")
        assert user_ids(await next_update(lobby)) == [neon_fox, priya, taco_cat]

        dark_sniper = await join(client, "dark_sniper")
        assert user_ids(await next_update(lobby)) == [neon_fox, priya, taco_cat, dark_sniper]


async def join(client: AsyncClient, game_tag: str) -> str:
    response = await client.post("/players", json={"game_tag": game_tag})
    response.raise_for_status()
    return response.json()["id"]


async def lobby_updates(stream: Response) -> AsyncIterator[list[dict]]:
    async for line in stream.aiter_lines():
        if line.startswith("data: "):
            yield json.loads(line.removeprefix("data: "))


async def next_update(updates: AsyncIterator[list[dict]]) -> list[dict]:
    async with asyncio.timeout(UPDATE_TIMEOUT_SECONDS):
        return await anext(updates)


def user_ids(players: list[dict]) -> list[str]:
    return [player["user_id"] for player in players]
