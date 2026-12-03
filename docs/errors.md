# Errors

## TAG_EMPTY
```yaml
status: 400
body: {error: TAG_EMPTY, message: "Your tag can't be empty"}
```

## TAG_TOO_LONG
```yaml
status: 400
body: {error: TAG_TOO_LONG, message: "Keep your tag under 30 characters"}
```

## TAG_TAKEN
```yaml
status: 409
body: {error: TAG_TAKEN, message: "That tag is already taken"}
```

## LOBBY_FULL
```yaml
status: 403
body: {error: LOBBY_FULL, message: "The lobby is full (5/5). Try again when the next game starts."}
```
