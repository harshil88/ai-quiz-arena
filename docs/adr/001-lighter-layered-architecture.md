# ADR 001: Lighter layered architecture

**Status:** Accepted · 2026-12-03

**Decision:** Four folders: api → services → repos, plus a pure domain module
for business rules. No separate interfaces/adapters layer.

**Why:** Small app (≤6 players, one game). Full clean architecture adds
ceremony without benefit at this size. Keeping rules in a pure domain module
still makes them testable without fakes.

**Rules:**
- domain imports nothing from api, services or repos
- services get repos, clock and dice injected
- no SQL outside repos, no business rules outside domain/services

**Rejected:** Full 4-layer clean architecture (too heavy for now; revisit if
the app grows into multiple games or services).
