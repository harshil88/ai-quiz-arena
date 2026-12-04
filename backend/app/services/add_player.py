from app.domain.errors import TagTaken
from app.domain.lobby import ensure_can_join, validate_game_tag
from app.domain.player import Player
from app.repos.lobby_events import LobbyEvents
from app.repos.players import DuplicateGameTag, PlayerRepo


class AddPlayer:
    def __init__(self, players: PlayerRepo, events: LobbyEvents) -> None:
        self._players = players
        self._events = events

    async def __call__(self, game_tag: str) -> Player:
        validate_game_tag(game_tag)
        player = await self._join(game_tag)
        await self._events.announce_change()
        return player

    async def _join(self, game_tag: str) -> Player:
        try:
            async with self._players.locked():
                ensure_can_join(game_tag, await self._players.get_all_players())
                return await self._players.add_player(game_tag)
        except DuplicateGameTag:
            raise TagTaken() from None
