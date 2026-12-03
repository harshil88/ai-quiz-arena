# Slice 2 — Host + dice roll: edge cases

## Decided
- The first player to join becomes the host.
- The lobby holds at most 5 players.
- Each player rolls two dice; their score is the total (2–12).
- Rolling 12 (double six) gives another roll; it's added to the total, and keeps going while it's 12.
- The highest total picks a topic first; the last player doesn't pick a topic.
- On a tie, only the tied players roll again; the higher re-roll goes ahead.
- Still tied after a re-roll → those players roll again until it's broken.

## Open (expected result not decided yet)
- A double six during a tie re-roll → does it give a bonus roll too?
- Three players tie and two of them tie again on the re-roll → do only those two roll again?
- A player never rolls (leaves or goes idle) → skipped, kicked out, or auto-rolled?
- The server or the client rolls the dice → who decides the numbers?
- Two rolls arrive for the same player at once → is the second one ignored?
