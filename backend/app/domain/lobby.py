from app.domain.errors import LobbyFull, TagEmpty, TagTaken, TagTooLong, TagTooShort
from app.domain.player import Player

MIN_TAG_LENGTH = 2
MAX_TAG_LENGTH = 30
MAX_LOBBY_SIZE = 6


def trim_game_tag(game_tag: str) -> str:
    return game_tag.strip()


def validate_game_tag(game_tag: str) -> None:
    trimmed = trim_game_tag(game_tag)
    if trimmed == "":
        raise TagEmpty()
    if len(trimmed) < MIN_TAG_LENGTH:
        raise TagTooShort()
    if not player_length_valid(game_tag):
        raise TagTooLong()


def player_length_valid(game_tag: str) -> bool:
    return tag_length(game_tag) <= MAX_TAG_LENGTH


def tag_length(game_tag: str) -> int:
    return len(game_tag)


def ensure_can_join(game_tag: str, players: list[Player]) -> None:
    if is_tag_taken(game_tag, players):
        raise TagTaken()
    if not has_open_seat(players):
        raise LobbyFull()


def has_open_seat(players: list[Player]) -> bool:
    return seats_filled(players) < MAX_LOBBY_SIZE


def seats_filled(players: list[Player]) -> int:
    return len(players)


def newcomer_is_host(players: list[Player]) -> bool:
    return len(players) == 0


def is_valid_tag(game_tag: str, players: list[Player]) -> bool:
    return not is_tag_taken(game_tag, players)


def is_tag_taken(game_tag: str, players: list[Player]) -> bool:
    return any(player.game_tag.lower() == game_tag.lower() for player in players)
