# AI Quiz Arena

## Guardrails

- No comments. Make code self-documenting through clear names and small functions. Add a comment only when it's necessary, for example to explain a non-obvious *why* (a lock, a side-effect import) that the code can't say by itself.

## Methodology

### Roles

- The developer owns all architecture: DB schema, tables, API routes, payload shapes, layers, interfaces, and tech choices.
- Claude implements within that design. When something isn't decided yet, STOP and ask. Give 2–3 options with one-line trade-offs, then wait. Never pick silently.
- `prd/level<n>.md` is the source of truth for behaviour. If a spec looks wrong or unclear, ask. Don't reinterpret it.

### Spec-driven, tests first

1. One failing test at a time, starting from the schema. No up-front ew.plan of all tests.
2. Red: the developer writes the test as a blueprint (format below). Claude turns it into the exact pytest code, adding nothing the blueprint doesn't say. Run it and confirm it fails for the right reason. Wait for revi
3. Green: write the smallest code that makes it pass.
4. Once a test is approved, it is FROZEN. Never edit, skip, xfail, loosen or delete it to make it pass. If a frozen test looks wrong, stop and explain why.

### Test blueprints

The developer writes every test like this:

```
test_L1_S01_host_cannot_start_alone
  Given  players = [neon_fox (host)]
  When   neon_fox tries to start
  Then   refused: "You need at least 1 more player to start"
```

- The first line is the exact test name.
- Given is the starting state, When is the one action, Then (plus any And lines) is what gets asserted.
- Claude writes the pytest syntax for it. If the blueprint needs a function, error or name that doesn't exist yet, ask what it should be called. Don't invent one.

### Test rules

- Every test name includes its spec ID, e.g. `test_L1_S03_tag_taken_ignores_case`. Handlings use H-IDs, e.g. `test_L1_H2_last_seat_race`.
- Pyramid:
  - Unit: `domain/` only. Plain values in, answer out, no fakes (tag rules, dice scoring, double six, tie-break, turn order).
  - Integration: everything else (api, services, repos), through HTTP against real PostgreSQL and Redis test instances (persistence, concurrency, H1–H12 races). Only dice, clock and LLM are faked, injected through the service's dependencies. Never fake Postgres or Redis.
  - E2E: a few critical journeys only.
- Tests must be deterministic. No real LLM calls, no sleeps, no real randomness or wall-clock time inside assertions. If the code doesn't yet let a test control dice values or time, ask how to make it controllable. Don't design it.
- Concurrency handlings (H1–H6, H10) need tests that actually fire simultaneous requests.

### Integration tests

- Live in `backend/tests/integration/`, separate from `backend/tests/unit/`.
- Call the FastAPI app in-process with httpx (no running server). Routes, services and repos are the real ones.
- Database: `quiz_test`, derived from `DATABASE_URL` by swapping the database name. Never the dev `quiz` database.
- Every test starts clean: tables emptied (and the Redis test database cleared) before each test. No rolled-back transactions, so race tests get real separate connections.
- Given is set up through the API (e.g. `POST /players` for "neon_fox has joined"), never by inserting rows directly.
- When is one HTTP request, or several fired at once for races. Then checks status, response body and a follow-up `GET`.

### Code rules

- Layers follow `docs/adr/001-lighter-layered-architecture.md`: `app/api` → `app/services` → `app/repos`, plus a pure `app/domain` for business rules. No interfaces/adapters layer.
- `domain` imports nothing from api, services or repos, and does no I/O.
- No SQL outside `repos`. No business rules outside `domain`/`services`.
- Services get repos, clock and dice injected (FastAPI `Depends` / constructor injection), never constructed inside services.

### Ownership

After each green phase, give a data-flow walkthrough per flow (F1–F8): the request in → route → service → repo/Redis → what changes in the DB/Redis → what every connected client sees. Name the file and function at each hop.
