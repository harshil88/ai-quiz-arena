# Schema

## USER

### id
```yaml
data-type : int
key: PK
game-tag : str
auto_increment : true
nullable : false
```

### game_tag
```yaml
data-type : str
max-length : 30
key : UK (case_insensitive)
nullable : false
```

### is_host
```yaml
data-type : int[0 , 1]
default-value : 0
nullable : false
```

### turn_count
```yaml
data-type : int
key : UK
nullable : true
```

## DICE_ROLL (Redis)

```yaml
store : redis
type : hash
key : dice_roll:{user_id}
lifetime : temporary
```

### user_id
```yaml
data-type : int
key : PK, FK -> USER.id
nullable : false
```

### score
```yaml
data-type : int
nullable : true
```

### bonus_score
```yaml
data-type : int
nullable : true
```

### is_current
```yaml
data-type : int[0 , 1]
default-value : 0
nullable : false
```
