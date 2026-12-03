AI Quiz Arena · Level 1: Lobby & Dice Roll

Source screens: AI Quiz Arena Screens, the Lobby boards and the Dice roll page
Product reference: AI Quiz Arena — PRD

Level brief

Friends open the app, pick a game tag and land in the one shared lobby. The first person in becomes the host. Everyone sees the lobby fill up live. When the host starts the game, every player rolls two dice, one at a time, while the others watch. The results set the topic order, and the lowest roller gets no topic.

This level ends on the Turn order screen. Topics, AI question generation, rounds, scoring and memes are out of scope. Those screens exist on the canvas but belong to later levels.

Product decisions for this level

These settle the places where the PRD and the screens disagree. They are final for Level 1.

Topic	Decision
Lobby size	Max 6 players, host included (as the PRD says). Screens showing "of 5" or "5/5" should read "of 6" and "6/6".
Min to start	2 players (the host + 1).
Dice	Two dice per roll (the screens win over the PRD's single die). The score is the total, 2–12.
Double six	Earns one bonus roll, added to the total (max 24). A double six on the bonus roll does not roll again.
Ties	Only the tied players re-roll. Re-rolls only break the tie: the original totals stay on screen. Still tied → roll again. A double six on a tie re-roll gives no bonus.
Rolling order	Players roll in the order they joined the lobby.
Topic order	Highest total picks first. The single lowest player gets no topic. Rounds this game = players − 1.
Game tag	2–30 characters after trimming spaces at the start and end. Letters, numbers, spaces, emoji, _ and - are all fine. Tags are unique ignoring case ("Priya" blocks "priya").
Host	The first player to join. If the host leaves before starting, the next-earliest player becomes host.
Identity	Refreshing or reopening the app on the same device keeps your seat. A different device counts as a new player.
Idle roller	If it's your turn and you haven't rolled within 30 seconds, the game rolls for you. You're marked "Auto-rolled".
Flows
F1 Join the lobby with a tag
F2 Become host / wait as player
F3 Lobby updates live as people join and leave
F4 Host starts the game
F5 Roll dice on your turn (incl. double six)
F6 Watch others roll
F7 Break ties
F8 See the final turn order
Screens
Canvas board	Data shown	Actions
Lobby · Empty	Tag input with x/30 counter, 0 of 6 seats, "Join first to become the host"	Type tag, Join
Lobby · Join	Tag input, players already in (host marked), open seats, "n of 6"	Type tag, Join
Lobby · Joining	Same, Join button in progress state	none (waiting)
Lobby · Tag taken	Inline error "That tag is already taken"	Edit tag, Join
Lobby · Full	"The lobby is full (6/6)", list of players	none
Lobby · Joined as player	"You're in as <tag>", players list with "You"	none (waits for host)
Lobby · Host, alone	"You're the host", Start disabled, "You need at least 1 more player"	none
Lobby · Host, ready	Players list, Start enabled	Start game
Dice · Your turn	Two blank dice, "Tap Roll when you're ready", turn-order list	Roll
Dice · Rolling	Dice animating, "<tag> is rolling…"	none
Dice · Double six	"Double six! <tag> rolls again", "12 so far"	Roll (roller only)
Dice · Waiting for roll	"Waiting for <tag> to roll", totals so far	none
Dice · Result	"<tag> rolled 9", "4 + 5 · Next up: <tag>"	none
Dice · Tie re-roll	"Tie at 7", who re-rolls	Roll (tied player on their turn)
Dice · Turn order	Ranked list with totals and notes, "N rounds this game", "<tag> picks the first topic"	none

Missing from the canvas (to be drawn): Game in progress (opened the app after the game started), Lobby · invalid tag (too short / only spaces), Dice · Auto-rolled label, Lost connection / reconnecting banner.

Behaviour specs
Joining (F1)

L1-S01 · First player becomes host Given the lobby is empty When "neon_fox" joins Then "neon_fox" sees "You're the host" and 1 of 6 seats filled And the Start button is disabled with "You need at least 1 more player to start"

L1-S02 · Second player joins as player Given "neon_fox" is host and alone When "Priya" joins Then Priya sees "You're in as Priya" and "Waiting for the host to start the game" And both players see 2 of 6, with neon_fox marked Host

L1-S03 · Tag taken, any case Given "Priya" is in the lobby When someone tries to join as "priya" Then they see "That tag is already taken" and are not added And the lobby still shows one Priya

L1-S04 · Tag too short or blank Given the lobby has open seats When someone tries to join as " " or "a" Then they see an error under the tag field and are not added

L1-S05 · Tag too long Given the tag field When someone types a 31st character Then the counter shows the limit and Join is not accepted with more than 30 characters

L1-S06 · Spaces are trimmed When someone joins as " tacoCat " Then everyone sees "tacoCat" with no extra spaces

L1-S07 · Emoji tag counts correctly When someone joins as "🦊 fox" Then the counter shows 5/30 and the tag shows exactly as typed

L1-S08 · Lobby full Given 6 players are in the lobby When a 7th person opens the app Then they see "The lobby is full (6/6)" with no way to join

L1-S09 · Game already in progress Given the host has started the game When a new person opens the app Then they see that a game is in progress and cannot join

Live lobby (F2, F3)

L1-S10 · Everyone sees joins live Given neon_fox and Priya are in the lobby When tacoCat joins Then neon_fox and Priya see tacoCat appear without refreshing

L1-S11 · Refresh keeps your seat Given Priya is in the lobby When Priya refreshes the page on the same device Then Priya is still in the lobby as "Priya", and no duplicate seat appears

L1-S12 · Host leaves before start Given neon_fox (host), Priya and tacoCat are in the lobby, joined in that order When neon_fox leaves Then Priya becomes host and sees "You're the host" And everyone sees 2 of 6

L1-S13 · Leaving frees the tag Given Priya left the lobby When someone new joins as "Priya" Then they join successfully

Starting (F4)

L1-S14 · Only the host can start Given Priya is a player, not host Then Priya sees no Start button, and nothing Priya does starts the game

L1-S15 · Start moves everyone to dice Given neon_fox (host) and 3 others are in the lobby When neon_fox taps Start game Then all 4 players move to the Dice roll screen at the same time And the turn-order list shows them in join order

Rolling (F5, F6)

L1-S16 · Only the current roller can roll Given it is Dark Knight's turn Then Dark Knight sees a Roll button And every other player sees "Waiting for Dark Knight to roll" and no Roll button

L1-S17 · Everyone sees the same result When Dark Knight rolls 4 + 5 Then every player sees "Dark Knight rolled 9" and "Next up: <next player>"

L1-S18 · Rolls happen in join order Given players joined as Dark Knight, Priya, tacoCat, neon_fox Then they roll in exactly that order, one at a time

L1-S19 · Double six gives one bonus roll Given it is Dark Knight's turn When Dark Knight rolls 6 + 6 Then everyone sees "Double six! Dark Knight rolls again" and "12 so far" And when Dark Knight rolls 3 + 4, the total is 19

L1-S20 · No chain of bonuses Given Dark Knight is on a bonus roll When Dark Knight rolls 6 + 6 again Then the total is 24 and the turn passes to the next player

L1-S21 · A roll can't be repeated Given Priya has rolled 7 Then Priya has no way to roll again (outside a tie-break), and her 7 stays

L1-S22 · Idle roller is auto-rolled Given it is tacoCat's turn When 30 seconds pass with no roll Then the game rolls for tacoCat, everyone sees the result marked "Auto-rolled", and the next player's turn starts

Ties (F7)

L1-S23 · Tied players re-roll Given Priya and tacoCat both rolled 7 When all first rolls are done Then everyone sees "Tie at 7 · Priya and tacoCat roll again" And only Priya and tacoCat get Roll buttons, in join order

L1-S24 · Higher re-roll goes ahead Given Priya re-rolls 8 and tacoCat re-rolls 5 Then Priya ranks above tacoCat And both still show 7 as their total, with notes "Won the tie re-roll" / "Lost the tie re-roll"

L1-S25 · Still tied, roll again Given Priya and tacoCat both re-roll 6 Then they both roll again until one is higher

L1-S26 · Three-way tie Given three players all rolled 5 Then all three re-roll and are ranked by their re-roll among themselves

Turn order (F8)

L1-S27 · Final order and rounds Given 4 players finished rolling with totals 19, 10, 7 (won tie), 7 (lost tie) Then everyone sees them ranked 1st, 2nd, 3rd, Last And the last player shows "No topic" And the screen says "3 rounds this game" and "<1st player> picks the first topic"

L1-S28 · Two-player game Given only 2 players Then the turn order shows 1 round, and the lower roller gets no topic

Handlings

The system must behave correctly in each situation below.

#	Situation	Expected behaviour
H1	Two people tap Join with the same tag at the same instant	Exactly one gets in; the other sees "That tag is already taken".
H2	Two people take the last seat at the same instant	Exactly one gets in; the other sees "The lobby is full". Never 7 players.
H3	Player double-taps Join	One seat, not two.
H4	Host double-taps Start	The game starts once; dice turn order is not shuffled or duplicated.
H5	Roller double-taps Roll	One roll counted.
H6	Someone joins while the host taps Start	Either they're in the game with a dice turn, or they see "game in progress". Never in between.
H7	A player's connection drops for 10 seconds in the lobby or during dice	When they're back, their screen catches up to the current state without a refresh.
H8	The roller disconnects on their turn	The game doesn't freeze: the 30-second auto-roll kicks in.
H9	A player tries to send their own dice result (e.g. 12)	Ignored. The result shown to everyone is never chosen by a player.
H10	Two players change the same lobby at once (one leaves while another joins)	The seat count and list are correct for everyone afterwards.
H11	Server restarts mid-lobby	The lobby and its players are still there afterwards.
H12	Someone types a tag with HTML or script-like text (<b>hi</b>)	It shows as plain text, exactly as typed.
Definition of done
All specs L1-S01 to L1-S28 pass.
All handlings H1 to H12 behave as described.
Tested with at least 4 real browser windows playing at once, including one refresh and one closed tab.