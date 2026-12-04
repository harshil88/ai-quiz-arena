from dataclasses import dataclass


@dataclass(frozen=True)
class Player:
    id: int
    game_tag: str
    is_host: bool
