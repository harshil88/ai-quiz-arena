# Bold Paper

Bold Paper is the look of AI Quiz Arena, a live multiplayer quiz for friends. It uses cream paper, thick ink outlines, hard offset shadows and one loud yellow. Every screen should feel like a printed party-game card: playful, high contrast, and easy to read on a phone at arm's length.

Source: the Bold Paper Lobby and Question mockups (phone, 390 × 844).

## Content

- Short, plain sentences. Buttons say what they do: "Join lobby", not "Submit".
- Use the player's words: game tag, lobby, round, topic, question.
- After a player answers, show "Answer submitted". Never hint right or wrong before the round ends.
- Counts read as "Question 3 of 10", "Round 2 of 5", "5 players". Time reads as "12s".
- No emoji anywhere.

## Color

Light theme only. There is no dark theme.

| Token | Hex | Use |
|---|---|---|
| `paper` | `#FFF6E5` | Page background on every screen |
| `card` | `#FFFFFF` | Cards, inputs, list rows, unselected options (always with an ink border) |
| `ink` | `#161616` | All text, every border, hard shadows, dark chips |
| `ink-muted` | `#4A4A4A` | Helper text, captions, meta lines |
| `on-ink` | `#FFFFFF` | Text on ink chips and on the selected option's letter badge |
| `accent` | `#FFC93C` | Yellow: primary buttons, selected answer, timer, time bar, initials |
| `accent-blue` | `#2F4BFF` | The "You" chip and links |
| `accent-blue-hover` | `#1A2FCC` | Link hover |

Contrast: ink on paper 16.9:1, ink on yellow 11.8:1, ink-muted on paper 8.3:1, white on blue 5.9:1.

Meaning:
- Yellow means action, selection or time.
- Blue means "you".
- An ink chip holds a count or a round label.

## Typography

Two Google Fonts families:

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Inter:wght@400;500;600&display=swap">
```

| Role | Family | Stack |
|---|---|---|
| `display` | Bricolage Grotesque | `"Bricolage Grotesque", system-ui, sans-serif` |
| `sans` | Inter | `Inter, system-ui, sans-serif` |

| Style | Family | Size / line height | Weight | Letter spacing | Used for |
|---|---|---|---|---|---|
| `display` | display | 46px / 1 | 800 | -0.02em | Screen title ("AI Quiz Arena") |
| `title` | display | 34px / 1.05 | 800 | -0.02em | Topic name on the question screen |
| `question` | display | 24px / 1.25 | 800 | 0 | Question text |
| `heading` | display | 22px / 1.2 | 800 | 0 | Section headings ("In the lobby") |
| `timer` | display | 20px / 1.2 | 800 | 0 | Seconds left |
| `button` | display | 18px / 1.2 | 800 | 0 | Primary button label |
| `option` | sans | 17px / 1.4 | 500 | 0 | Answer option text |
| `body` | sans | 16px / 1.4 | 500 | 0 | Player tags, input text |
| `label` | sans | 14px / 1.3 | 600 | 0 | Form labels, "Question 3 of 10" |
| `caption` | sans | 14px / 1.3 | 400 | 0 | Helper text, status lines |
| `chip` | sans | 13px / 1.3 | 600 | 0 | Chips ("Lobby", "5 players", "Round 2 of 5") |
| `badge` | sans | 12px / 1.3 | 600 | 0 | The "You" chip |

## Spacing

| Token | Value | Use |
|---|---|---|
| `space-xs` | 8px | Gap between player rows |
| `space-sm` | 12px | Gap between answer options and inside sections |
| `space-md` | 20px | Card padding |
| `space-lg` | 24px | Screen side padding; gap between blocks on the question screen |
| `space-xl` | 28px | Gap between blocks on the lobby screen |
| `space-top` | 56px | Top padding of a screen |

## Shape

| Token | Value | Use |
|---|---|---|
| `radius-xs` | 8px | Letter badges, initial squares |
| `radius-sm` | 10px | Buttons, text inputs |
| `radius-md` | 12px | Answer options, player rows, timer |
| `radius-lg` | 16px | Cards |
| `radius-pill` | 999px | Chips |
| `border-width` | 2px | Every outline |
| `shadow-raised` | `4px 4px 0 #161616` | Cards, the selected answer |
| `shadow-button` | `3px 3px 0 #161616` | Primary button, timer |

## Visual rules

- Every surface that sits on paper gets a 2px ink border.
- Hard shadows go only on raised things: cards, the primary button, the selected answer and the timer. Plain list rows and unselected options stay flat.
- No gradients, blur shadows or tinted overlays. Colour is always a flat fill.
- A selected answer is never shown by colour alone. It gets a yellow fill, a shadow and an ink letter badge, and the letters A–D are always visible.
- Touch targets are at least 44px tall (button 50px, option 58px, player row 52px).
- Phone screen: 390px wide, `space-lg` side padding, `space-top` top padding, `space-xl` bottom-to-top rhythm on the lobby.

## Iconography

Inline stroke SVG on a 24px grid, stroke width 2.5, round caps and joins, coloured with `currentColor`. Today the only icon is the clock on the timer. No emoji, no icon fonts.

## Patterns

| Pattern | Spec |
|---|---|
| Primary button | `accent` fill, `ink` 2px border, `radius-sm`, `shadow-button`, height 50px, `button` text |
| Text input | `card` fill, `ink` 2px border, `radius-sm`, height 48px, 14px side padding, `body` text, `label` above, `caption` helper below |
| Card | `card` fill, `ink` 2px border, `radius-lg`, `shadow-raised`, `space-md` padding |
| Chip | `radius-pill`, `chip` text. Ink fill + `on-ink` text for counts and rounds; `accent` fill + ink border for a screen label; `accent-blue` fill + white text for "You" |
| Answer option | `card` fill, `ink` 2px border, `radius-md`, min height 58px, 36px letter badge with `radius-xs` and an ink border, `option` text. Selected: `accent` fill, `shadow-raised`, ink badge with `on-ink` letter |
| Player row | `card` fill, `ink` 2px border, `radius-md`, height 52px, 32px `accent` initial square with `radius-xs`, `body` text |
| Timer | `accent` fill, `ink` 2px border, `radius-md`, `shadow-button`, height 44px, clock icon + `timer` text |
| Time bar | 14px tall, `card` track, `ink` 2px border, `radius-pill`, `accent` fill with an ink right edge |
| Button loader | Inside a waiting primary button, before the label: 18px `ink` chomper eating `ink` dots (5px, 10px apart), one bite every 0.4s. The button keeps its size and gets `aria-busy="true"`. Reduced motion: stops with the mouth open |

## Not designed yet

- Colours for correct and wrong answers (end screens)
- Error message style (tag taken, invalid input)
- Leaderboard and dice roll
- Loading anywhere other than inside a button
