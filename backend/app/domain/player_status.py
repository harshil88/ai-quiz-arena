from dataclasses import dataclass

from app.domain.dice_roll import DiceRoll, total_score
from app.domain.player import Player


@dataclass(frozen=True)
class PlayerStatus:
    user_id: int
    total_score: int
    is_current: bool
    is_online: bool


def player_status(player: Player, roll: DiceRoll, is_online: bool) -> PlayerStatus:
    return PlayerStatus(
        user_id=player.id,
        total_score=total_score(roll),
        is_current=roll.is_current,
        is_online=is_online,
    )
