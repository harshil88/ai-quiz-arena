# Slice 1 — test checklist (temporary)

Run one test: `cd backend && .venv/bin/pytest -k <test_name>`

## Table (tests/test_user_table.py)
- [x] 1. `test_db_assigns_user_id_automatically` — the `user` table exists and gives each row a new id.
- [x] 2. `test_db_refuses_a_null_tag` — `game_tag` can't be NULL.
- [x] 3. `test_db_refuses_a_tag_longer_than_30_characters` — `game_tag` holds at most 30 characters.
- [x] 4. `test_db_refuses_a_duplicate_tag` — the same tag can't be stored twice.
- [x] 5. `test_db_refuses_a_duplicate_tag_in_another_letter_case` — `Dark_Sniper` counts as the same tag as `dark_sniper`.

## list_players (tests/test_players_api.py)
- [x] 6. `test_list_players_is_an_empty_list_when_nobody_has_joined` — GET /players returns 200 and `[]`.
- [x] 7. `test_list_players_lists_everyone_who_joined` — GET /players lists every joined player as `{user_id, game_tag, is_host}`.

## add_player
- [x] 8. `test_add_player_returns_200_with_id_tag_and_is_host` — POST /players returns 200 with `id` (string), `game_tag` and `is_host` (0 or 1).
- [x] 9. `test_add_player_keeps_the_letter_case_typed` — the tag comes back in the case it was typed.
- [x] 10. `test_add_player_accepts_emoji_and_symbols` — emoji and symbols are allowed.

## Validate
- [x] 11. `test_add_player_accepts_a_30_character_tag` — 30 characters is allowed.
- [x] 12. `test_add_player_refuses_a_31_character_tag` — 31 characters gives 400 TAG_TOO_LONG.
- [x] 13. `test_add_player_refuses_an_empty_tag` — `""` gives 400 TAG_EMPTY.

## Unique tag
- [x] 14. `test_add_player_refuses_a_tag_already_taken` — the same tag twice gives 409 TAG_TAKEN.
- [x] 15. `test_add_player_refuses_a_taken_tag_in_another_letter_case` — another letter case gives 409.
- [x] 16. `test_add_player_same_tag_at_the_same_instant_lets_exactly_one_in` — two joins with the same tag at once give one 200 and one 409.

## Lobby size
- [x] 17. `test_add_player_accepts_the_fifth_player` — the 5th player gets in.
- [x] 18. `test_add_player_refuses_the_sixth_player_with_lobby_full` — the 6th player gets 403 LOBBY_FULL.

## is_host (tests/test_user_table.py)
- [x] 19. `test_db_sets_is_host_to_0_by_default` — a new row gets `is_host` 0.
- [x] 20. `test_db_refuses_a_null_is_host` — `is_host` can't be NULL.
- [x] 21. `test_db_refuses_an_is_host_other_than_0_or_1` — `is_host` only holds 0 or 1.
