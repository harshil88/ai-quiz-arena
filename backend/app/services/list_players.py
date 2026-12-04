from app.domain.player import Player
from app.repos.players import PlayerRepo


class ListPlayers:
    def __init__(self, players: PlayerRepo) -> None:
        self._players = players

    async def __call__(self) -> list[Player]:
        return await self._players.get_all_players()
