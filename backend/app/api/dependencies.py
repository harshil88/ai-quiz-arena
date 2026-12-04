from typing import Annotated

from fastapi import Depends

from app.repos.players import PlayerRepo, open_player_repo
from app.services.add_player import AddPlayer
from app.services.list_players import ListPlayers

Players = Annotated[PlayerRepo, Depends(open_player_repo)]


def get_list_players(players: Players) -> ListPlayers:
    return ListPlayers(players)


def get_add_player(players: Players) -> AddPlayer:
    return AddPlayer(players)
