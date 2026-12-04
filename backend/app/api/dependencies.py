from typing import Annotated

from fastapi import Depends

from app.repos.dice_rolls import DiceRollRepo, open_dice_roll_repo
from app.repos.lobby_events import LobbyEvents, open_lobby_events
from app.repos.players import PlayerRepo, open_player_repo
from app.services.add_player import AddPlayer
from app.services.watch_lobby import WatchLobby

Players = Annotated[PlayerRepo, Depends(open_player_repo)]
DiceRolls = Annotated[DiceRollRepo, Depends(open_dice_roll_repo)]
Events = Annotated[LobbyEvents, Depends(open_lobby_events)]


def get_add_player(players: Players, events: Events) -> AddPlayer:
    return AddPlayer(players, events)


def get_watch_lobby(players: Players, dice_rolls: DiceRolls, events: Events) -> WatchLobby:
    return WatchLobby(players, dice_rolls, events)
