# Endpoints

Error codes: see `errors.md`. Notations (`@...`): see `notations.md`. Queries: see `queries.md`.

## add_player
```yaml
name : add_player
method : POST
path : /players
path_params : none
query_params : none
body : {game_tag : str}
responses
  200 -> {"id" : str , "game_tag" : str , is_host : 1}
errors:
  400: [TAG_EMPTY, TAG_TOO_LONG]
  409: [TAG_TAKEN]
  403: [LOBBY_FULL]
queries : [add_player]
```

## stream_events
```yaml
name : stream_events
method : GET
path : /events
path_params : none
query_params : none
body : none
responses
  200 -> text/event-stream, one event on connect and one on every lobby change
         data: [{user_id : str, total_score : int, is_current : 0|1, is_online : 0|1}]
         ": ping" comment every 15 s while nothing changes
errors: none
queries : [get_all_players, get_dice_rolls]
```
