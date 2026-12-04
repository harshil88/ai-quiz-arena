from collections.abc import AsyncIterator

from app.domain.player_status import PlayerStatus, player_status
from app.repos.dice_rolls import DiceRollRepo
from app.repos.lobby_events import LobbyEvents
from app.repos.players import PlayerRepo


class WatchLobby:
    def __init__(self, players: PlayerRepo, dice_rolls: DiceRollRepo, events: LobbyEvents) -> None:
        self._players = players
        self._dice_rolls = dice_rolls
        self._events = events

    async def __call__(self) -> AsyncIterator[list[PlayerStatus]]:
        # Subscribe before the first snapshot, so a change made in between isn't missed.
        async with self._events.listen() as changes:
            yield await self._snapshot()
            async for _ in changes:
                yield await self._snapshot()

    async def _snapshot(self) -> list[PlayerStatus]:
        # A short transaction per read, so an open stream doesn't hold a DB connection.
        async with self._players.transaction():
            players = await self._players.get_all_players()
        rolls = await self._dice_rolls.get_dice_rolls([player.id for player in players])
        return [player_status(player, roll, is_online=True) for player, roll in zip(players, rolls, strict=True)]
