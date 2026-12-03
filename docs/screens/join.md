## Player list

```mermaid
stateDiagram-v2
    [*] --> LOADING : screen opens / list_players
    LOADING --> LIST_SHOWN : reply [success = 200] / players = body
    LOADING --> LIST_FAILED : reply [else] error = body
    LIST_FAILED --> LOADING : retry tapped / list_players
    LIST_SHOWN --> LOADING : joined / list_players
    note right of LIST_SHOWN : Host chip on the player with is_host = 1, You chip on me
```

## Join form

```mermaid
stateDiagram-v2
    [*] --> EDITING : screen opens
    EDITING --> JOINING : join clicked [tag not empty] / add_player(tag)
    JOINING --> JOINED : reply [status = 200] / me = body, send joined
    JOINING --> JOINING_FAILED : reply [else] / error = body
    JOINING_FAILED --> JOINING : join clicked [tag not empty] / add_player(tag)

    state JOINED {
        state host_check <<choice>>
        [*] --> host_check
        host_check --> HOST : [me.is_host = 1]
        host_check --> GUEST : [else]
        GUEST : joined card, waiting for the host to start
        HOST : joined card, Start game button
    }

    note right of JOINING : button shows loader, input locked
    note right of JOINING_FAILED : error shown under the input, tag kept
```
