# AI Quiz Arena
 
A real-time multiplayer quiz game where friends take turns picking topics and AI writes the questions.
 
## Why this project exists
 
This is a hands-on project for **mastering agentic development**: building production-grade software with AI coding agents (Claude Code) without giving up ownership of the system.
 
The split of responsibilities is deliberate:
 
| Who | Owns |
|---|---|
| **Me (the developer)** | Architecture: DB schema, API design, layers, interfaces, tech choices, and code review |
| **Product specs** | Behaviour: what users see and do, written as numbered Given/When/Then specs |
| **AI agent** | Implementation: writes tests from the specs, then code that passes them, inside my design |
 
The goal isn't just a working game. It's to understand every flow of data end to end, even in AI-generated code, and to get very good at clean architecture.
 
### How I work
 
1. **Spec first:** each level has a product spec in [`prd/`](prd/) with numbered behaviour specs (e.g. `L1-S03`) and failure handlings (e.g. `L1-H2`).
2. **Plan:** every spec is mapped to a unit, integration or end-to-end test.
3. **Red:** tests are written first and must fail for the right reason.
4. **Green:** the smallest code that passes. Approved tests are frozen, so the AI can never edit a test to make it pass.
5. **Own it:** after each level, I walk through the data flow of every feature, hop by hop.
 
**Code rules:** clean architecture (routes → services → repositories), business rules only in services, and dependencies injected rather than hard-wired.
 
## The game (current PRD)
 
Friends join one live game and take turns picking a topic. AI writes a 10-question quiz for each turn, and everyone plays it with a real-time leaderboard. Only one game runs at a time, and nothing is kept after it ends.
 
**Players:** up to 6, including a host who also plays. Every player except the one who comes last in the dice roll picks exactly one topic.
 
### Core flow
 
1. **Lobby:** anyone who opens the app joins the one game by picking a game tag (no room code). The first player becomes host and starts the game.
2. **Dice roll:** each player rolls two dice. The highest total picks a topic first; a double six earns a bonus roll; tied players re-roll. The player who comes last gets no topic turn.
3. **Topic turn:** the current player enters a topic. A background worker asks the AI for 10 questions and streams progress to everyone ("Generating question 3 of 10…"). If generation fails, the picker can retry or choose a different topic.
4. **Round start:** one shared timer starts for everyone.
5. **Play:** each player answers at their own pace. Players who finish early wait on the round leaderboard, which updates live.
6. **Round end:** when everyone has finished (or the timer runs out), everyone sees the leaderboard, the correct answers and their own mistakes.
7. **Next turn:** repeat until every player with a turn has had one.
8. **Game end:** the grand-total winner and loser are declared, and each gets an AI-made meme. Then everything is deleted.
 
### Game rules
 
- **Questions:** 10 per round, multiple choice, exactly 4 options and exactly 1 correct. AI output is untrusted: anything that breaks this shape is rejected.
- **Timer:** one timer per round covering all 10 questions. The server clock decides; the on-screen countdown is display only, with a short grace period for slow networks.
- **Scoring:** points for each correct answer plus a speed bonus. Each round has its own leaderboard, and the grand total adds up every round. Answer time is measured by the server, never sent by the client.
- **Secrecy:** correct answers are never sent to players until the round ends.
- **Fairness:** dice results are decided by the server. Players can't choose or influence their own roll.
 
### Out of scope
 
Reviewing or editing AI questions, choosing the number of questions, difficulty levels, true/false or free-text questions, room codes or multiple games, replaying a game, and keeping any data after a game ends.
 
## Progress
 
| Level | Scope | Spec | Status |
|---|---|---|---|
| 1 | Lobby & dice roll | [`prd/level-1.md`](prd/level-1.md) | 🚧 In progress |
 
Later levels are revealed one at a time as each one is finished.
 
## Tech stack
 
- **API:** FastAPI (Python)
- **Database:** PostgreSQL
- **Cache, state and queue:** Redis
- **Real-time:** Server-Sent Events
- **AI:** LLM API for question generation and memes
- **Built with:** Claude Code
 
