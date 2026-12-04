from dataclasses import dataclass


@dataclass(frozen=True)
class DiceRoll:
    score: int | None
    bonus_score: int | None
    is_current: bool


def total_score(roll: DiceRoll) -> int:
    return (roll.score or 0) + (roll.bonus_score or 0)
