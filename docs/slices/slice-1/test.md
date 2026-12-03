# Slice 1 — Join the lobby: edge cases

## Decided
- `game_tag` missing or null → rejected
- `game_tag` of 30 chars → accepted; 31 chars → rejected
- `alex` when `Alex` already exists → rejected (case-insensitive duplicate)
- `game_tag` with leading or trailing spaces → not stored with them
- `game_tag` with emoji / symbols → accepted

## Open (expected result not decided yet)
- `" alex "` → rejected, or trimmed to `alex` and accepted?
- `""` or `"   "` → allowed?
- `Alex` entered → shown in the lobby as `Alex` or `alex`?
- Emoji like 👨‍👩‍👧 (one symbol, several characters underneath) → how much of the 30 does it use?
- Two players submit the same tag at the same moment → what does each one get?
- Someone tries to join after the game has started → allowed?
