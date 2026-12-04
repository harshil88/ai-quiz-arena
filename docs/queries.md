# Queries

## get_all_players
```yaml
does: get all players in the lobby
tables: [USER]
reads_or_writes: read
transaction: no
returns: list of {id, game_tag , is_host}
```

## add_player
```yaml
does: add a player to the lobby
tables: [USER]
reads_or_writes: write
transaction: yes
returns: {id, game_tag , is_host}
```

## get_dice_rolls
```yaml
does: get the live dice roll of each given player
tables: [DICE_ROLL (Redis)]
reads_or_writes: read
transaction: no
returns: list of {score, bonus_score, is_current}, missing roll -> {null, null, 0}
```
