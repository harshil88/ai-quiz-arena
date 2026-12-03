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
