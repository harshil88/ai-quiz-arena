# AI Quiz Arena

## Guardrails

- No comments. Make code self-documenting through clear names and small functions. Add a comment only when it's necessary, for example to explain a non-obvious *why* (a lock, a side-effect import) that the code can't say by itself.

## Methodology

### Roles

- The developer owns all architecture: DB schema, tables, API routes, payload shapes, layers, interfaces, and tech choices.
- Claude implements within that design. When something isn't decided yet, STOP and ask. Give 2–3 options with one-line trade-offs, then wait. Never pick silently.
- `prd/level<n>.md` is the source of truth for behaviour. If a spec looks wrong or unclear, ask. Don't reinterpret it.

### Spec-driven, tests first

1. One failing test at a time, starting from the schema. No up-front plan of all tests.
2. Red: write that one test. Run it and confirm it fails for the right reason. Wait for review.
3. Green: write the smallest code that makes it pass.
4. Once a test is approved, it is FROZEN. Never edit, skip, xfail, loosen or delete it to make it pass. If a frozen test looks wrong, stop and explain why.

### Test rules

- Every test name includes its spec ID, e.g. `test_L1_S03_tag_taken_ignores_case`. Handlings use H-IDs, e.g. `test_L1_H2_last_seat_race`.
- Pyramid:
  - Unit: business rules in isolation, using fakes (tag rules, dice scoring, double six, tie-break, turn order).
  - Integration: real PostgreSQL and Redis test instances (persistence, concurrency, H1–H12 races).
  - E2E: a few critical journeys only.
- Tests must be deterministic. No real LLM calls, no sleeps, no real randomness or wall-clock time inside assertions. If the code doesn't yet let a test control dice values or time, ask how to make it controllable. Don't design it.
- Concurrency handlings (H1–H6, H10) need tests that actually fire simultaneous requests.

### Code rules

- Clean architecture: routes handle HTTP only, services hold business rules, repositories hold data access. Business rules never live in routes, repos or external clients.
- Dependencies are passed in (FastAPI `Depends` / constructor injection), never constructed inside services.

### Ownership

After each green phase, give a data-flow walkthrough per flow (F1–F8): the request in → route → service → repo/Redis → what changes in the DB/Redis → what every connected client sees. Name the file and function at each hop.
