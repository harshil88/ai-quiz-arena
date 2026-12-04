from redis.asyncio import Redis

from app.domain.dice_roll import DiceRoll
from app.repos.redis_client import redis_client


class DiceRollRepo:
    def __init__(self, redis: Redis) -> None:
        self._redis = redis

    async def get_dice_rolls(self, user_ids: list[int]) -> list[DiceRoll]:
        async with self._redis.pipeline(transaction=False) as pipe:
            for user_id in user_ids:
                pipe.hgetall(dice_roll_key(user_id))
            rows = await pipe.execute()
        return [to_dice_roll(row) for row in rows]


def dice_roll_key(user_id: int) -> str:
    return f"dice_roll:{user_id}"


def to_dice_roll(row: dict[str, str]) -> DiceRoll:
    return DiceRoll(
        score=optional_int(row.get("score")),
        bonus_score=optional_int(row.get("bonus_score")),
        is_current=row.get("is_current") == "1",
    )


def optional_int(value: str | None) -> int | None:
    return None if value is None else int(value)


def open_dice_roll_repo() -> DiceRollRepo:
    return DiceRollRepo(redis_client)
