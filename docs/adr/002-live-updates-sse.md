# ADR 002: Live updates over SSE

**Status:** Accepted · 2026-12-04

**Decision:** Server-Sent Events (SSE) carry live updates from the server to
every open browser. Players still act through normal HTTP requests (join,
start, roll). Before the game starts, a player whose connection has been gone
for 30 seconds is treated as having left the lobby.

**Why:** Traffic is one-way: a few actions in, updates out to everyone. SSE is
plain HTTP, the browser reconnects by itself, and updates arrive at once
(dice rolls are watched live). A 30-second grace period keeps a player's seat
through a refresh (L1-S11) and a 10-second connection drop (L1-H7), and still
removes a closed tab.

**Rules:**
- Clients send actions over HTTP; updates come back only over SSE
- On every (re)connect the browser loads a full snapshot, then applies events
- Lobby, before start: connection gone for 30 seconds → player leaves
  (tag freed, L1-S13; next-earliest player becomes host if the host left, L1-S12)
- After start: a lost connection does not remove the player; the idle roller
  is auto-rolled after 30 seconds (L1-S22, L1-H8)

**Rejected:**
- Polling: up to a polling interval of lag, and most requests return nothing new
- WebSockets: two-way connection not needed; actions already go over HTTP

**Open (decide before coding):**
- SSE endpoint path, event names and payloads (change itself vs. "lobby changed")
- Identity: how the server knows which player a connection belongs to
- Where presence lives (Redis keys with expiry vs. backend memory)
- Whether there is also an explicit Leave button
