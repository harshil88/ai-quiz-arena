# Tracker

- **Started:** 2026-12-04, morning
- **Counted per working day:** 4 hours

| Day | Date | Hours | Total |
|---|---|---|---|
| 1 | 2026-12-04 | 4 | 4 |

## Day 1 · 2026-12-04

**Tests (unit, `backend/tests/unit/test_lobby.py`): 12 passing, 1 placeholder**
- L1-S01: `first_player_becomes_host`, `lobby_shows_one_of_six_seats` (lobby size now 6, "6/6" message)
- L1-S02: `second_player_is_not_host`
- L1-S03: `is_valid_tag`
- L1-S04: `valid_game_tag` (3 cases; new error `TAG_TOO_SHORT`)
- L1-S05: `30_chars_game_tag`, `exceed_game_tag`
- L1-S06: `trimmed_space`
- L1-S07: `emoji_tag_counts_correctly`
- L1-S08: `lobby_full`
- Placeholder still failing: L1-S01 `host_cannot_start_alone`

**Tests (integration, `backend/tests/integration/test_lobby_events.py`): 1 passing**
- L1-S10: `everyone_sees_joins_live` (real quiz_test Postgres and Redis db 1, in-process streaming transport)

**Domain rules added (`backend/app/domain/lobby.py`)**
- `newcomer_is_host`, `seats_filled`, `has_open_seat`, `is_valid_tag`, `player_length_valid`, `tag_length`, `trim_game_tag`

**Method**
- Test blueprints (Given / When / Then) saved in `CLAUDE.md`
- Test pyramid: unit = domain only; integration = real Postgres and Redis, only dice, clock and LLM faked

**Design**
- Schema: `turn_count` on USER (int, unique, nullable)
- Schema: DICE_ROLL in Redis, key `dice_roll:{user_id}` (score, bonus_score, is_current)
- ERD artifact in DBML, updated with both
- ADR 002: live updates over SSE, 30-second grace period before a player counts as left

**Endpoints**
- `GET /events` (SSE): player list with total_score, is_current, is_online; resent on every lobby change through Redis pub/sub
- Removed `GET /players` (the player list now comes from `/events`)
