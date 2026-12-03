# Slices

- [ ] 1. Join the lobby: enter a unique game tag, see who's in the lobby. (User: id, game_tag)
- [ ] 2. Host + dice roll: one host, dice roll assigns turns, last player gets no turn. (is_host, turn_number, transaction)
- [ ] 3. Pick a topic + fake LLM: the current player enters one topic, 10 fake questions are saved and validated. (Topic, Question, CHECKs)
- [ ] 4. Real LLM in the background: 202 + task_id, Redis queue + worker, generation note, SSE progress, retry / retry with a different topic.
- [ ] 5. Play one round: Begin sets start_time, answers submitted against the server clock. (Submit, 201/400/409/403, 2s grace)
- [ ] 6. Live round leaderboard: points computed (correct + speed bonus), pushed over SSE, cached in Redis.
- [ ] 7. All rounds + end screens: next turn, the next round waits for everyone, grand total, correct answers + my mistakes.
- [ ] 8. Meme + cleanup: winner/loser meme job, Redis note + SSE, download then delete, wipe all game data.
