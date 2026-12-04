import pytest

from app.domain import lobby
from app.domain.errors import DomainError, TagEmpty, TagTooShort
from app.domain.player import Player


def test_L1_S01_first_player_becomes_host() -> None:
    players: list[Player] = []

    answer = lobby.newcomer_is_host(players)

    assert answer is True


def test_L1_S01_lobby_shows_one_of_six_seats() -> None:
    players = [Player(id=1, game_tag="neon_fox", is_host=True)]

    assert lobby.seats_filled(players) == 1
    assert lobby.MAX_LOBBY_SIZE == 6


def test_L1_S01_host_cannot_start_alone() -> None:
    pytest.fail("not written yet")


def test_L1_S02_second_player_is_not_host() -> None:
    players = [Player(id=1, game_tag="neon_fox", is_host=True)]

    answer = lobby.newcomer_is_host(players)

    assert answer is False


def test_L1_S03_is_valid_tag() -> None:
    players = [Player(id=1, game_tag="neon_fox", is_host=True)]

    answer = lobby.is_valid_tag("neon_fox", players)

    assert answer is False


@pytest.mark.parametrize(
    ("game_tag", "error"),
    [("", TagEmpty), ("a", TagTooShort), ("    ", TagEmpty)],
)
def test_L1_S04_valid_game_tag(game_tag: str, error: type[DomainError]) -> None:
    with pytest.raises(error):
        lobby.validate_game_tag(game_tag)


def test_L1_S05_30_chars_game_tag() -> None:
    game_tag = "x" * 30

    answer = lobby.player_length_valid(game_tag)

    assert answer is True


def test_L1_S05_exceed_game_tag() -> None:
    game_tag = "x" * 31

    answer = lobby.player_length_valid(game_tag)

    assert answer is False


def test_L1_S06_trimmed_space() -> None:
    game_tag = " tacoCat "

    answer = lobby.trim_game_tag(game_tag)

    assert answer == "tacoCat"


def test_L1_S07_emoji_tag_counts_correctly() -> None:
    game_tag = "🦊 fox"

    answer = lobby.tag_length(game_tag)

    assert answer == 5


def test_L1_S08_lobby_full() -> None:
    players = [Player(id=n, game_tag=f"player_{n}", is_host=n == 1) for n in range(1, 7)]

    answer = lobby.has_open_seat(players)

    assert answer is False
