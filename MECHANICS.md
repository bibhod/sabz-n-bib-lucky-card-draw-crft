# Sabz N Bib Lucky Card Draw – mechanics sheet

All values come from the person's written spec ("request") unless marked **estimated**.
The game is one self-contained file: `index.html` (HTML, CSS and vanilla JavaScript; no libraries, fonts or images).
The machine-readable copy is `mechanics.json`.

## Credits and betting
| Value | Number | Source |
|---|---|---|
| Starting balance | 1,000 credits | request |
| Default bet | 10 | estimated |
| +/- bet step | 10 (rounds to the next multiple of 10) | estimated |
| Minimum bet | 1 | request |
| Maximum bet | current balance (clamped) | request |
| Quick bet buttons | 10, 50, 100, MAX (= balance) | request |
| GAMBLE disabled | when no pick, bet invalid, balance 0, mid-flip or on a break | request |
| Collect / Reset | asks for confirmation (second tap within 3 s), then 1,000 credits and clears stats, history and session timer | request (two-tap form estimated; clearing history chosen) |
| Out of credits | overlay with a "RESET TO 1,000" button, shown after the LOSE banner | request |

## Gamble modes
| Mode | Win chance | Multiplier (stake × mult returned) | Net on win | Source |
|---|---|---|---|---|
| Red / Black | 50% | 2x (`RED_BLACK_MULT`) | +1 × bet | request |
| Pick a Suit ♣ ♦ ♠ ♥ | 25% | 4x (`SUIT_MULT`) | +3 × bet | request |
| Loss | – | 0 | −1 × bet | request |

House edge: 0% on both (0.5 × 2 = 1, 0.25 × 4 = 1).

## Card draw
- Each round a fresh 52-card deck is Fisher-Yates shuffled with `crypto.getRandomValues` (rejection sampling, no modulo bias) and the top card is drawn, so rounds are independent. Request.
- The stake is deducted and the outcome saved before the flip animation, so refreshing mid-flip can't change it.

## Timings
| Value | Number | Source |
|---|---|---|
| Card flip | 650 ms (plus 455 ms flip-back when a card is already face up) | estimated |
| Coin-count roll-up | 1,100 ms, tick sound every 70 ms (440 ms with reduced motion) | estimated |
| Win lights flashing | 2.6 s | estimated |
| Take a break pause | 60 s, all controls disabled, survives refresh | request |
| Marquee bulb chase | 180 ms per step (900 ms with reduced motion) | estimated |

## History and stats
- History: last 20 rounds (round #, mode, pick, card e.g. "Q♥", bet, WIN/LOSS, net e.g. +100 / -50). Request.
- Coloured dots: last 10 cards, red/black, oldest left → newest right. Request (order estimated).
- Stats: rounds, wins, losses, win rate (1 decimal), biggest win (largest payout credited), net P/L. Request ("biggest win" = payout is estimated).
- Saved to `localStorage` key `luckyCardGamble.v1` (all reads/writes in try/catch): balance, bet, pick, last win, history, stats, session start, mute, break end. Request.

## Displays
- LED seven-segment displays drawn with SVG: Balance (7 digits, red), Bet (6, gold), Last Win (7, green), session timer mm:ss, Rounds (4). Request (digit counts/colours estimated).
- Persistent footer: "For entertainment only. No real money. Play money has no cash value." Request.
- Title: "SABZ N BIB" (silver) / "LUCKY CARD DRAW" (gold) on two lines in a chunky outlined sans (Arial Black). Person's later request.
- Look: "Cosmic Jackpot" theme in the style of the person's reference picture: purple star field, gold-framed cabinet and plaques, lightning, floating coins, candy-gloss buttons. All drawn with CSS and inline SVG; no images or brand art.
- The help-line panel was removed at the person's request.

## Controls
- Touch / mouse: RED, BLACK, ♣, ♦, ♠, ♥ pick (selected one glows); − / + and 10 / 50 / 100 / MAX for bet; GAMBLE; COLLECT; SOUND mute; TAKE A BREAK. All ≥ 44 px tall.
- Keyboard (extra, estimated): R / B colour, C / D / S / H suit, Space or Enter gamble, + / − bet, M mute.

## Sound (Web Audio API, synthesised)
Click blip, flip swoosh, win jingle, lose buzz, coin ticks. Audio starts only after the first tap. Mute is saved.

## Reduced motion
`prefers-reduced-motion` stops flashing/pulsing, slows the bulb chase, skips flying coins and shortens the count-up.

## Animation (visual only, no effect on odds)
Rotating light rays behind the card, pulsing glow ring (pops on each reveal), idle card float and shine sweep, moving shine on the title (SABZ pink, BIB cyan), shine sweep on GAMBLE, confetti burst plus flying coins on a win (bigger burst for a suit win). All switched off by `prefers-reduced-motion`. LED displays: 6 digits, bold segments (shows 999999 if a value is too big to fit).

## Phones (Android + iPhone)
- One screen, no scrolling: the whole machine is shrunk to fit the visible height. One scale (--s) shrinks everything except the card evenly; the card (--cs) keeps its size and only shrinks when the rest would drop below 55%. Order: rest to 55%, card to 60%, rest to 42%, card to 50%. Measured with no scrolling at 1280×1000, 1366×700, 412×780, 390×664 and 360×600. 375×553 (smallest iPhone in Safari, with the install bar showing) still scrolls about 44 px.
- SESSION time, ROUNDS, session stats and the last-20 history live in the ☰ STATS menu (top-right corner of the machine); Esc, ✕ or tapping outside closes it.
- Phones use the same design as desktop, shrunk; the older phone-only sizes are kept only for browsers without CSS zoom.
- Safe-area padding for notches, no iOS text auto-zoom, no double-tap zoom on buttons, no long-press menu on buttons, smooth (non-fixed) background on phones.
- Installable web app: manifest.webmanifest, sw.js (offline cache, bump VERSION after changes) and icons/ (192, 512, maskable 512, Apple 180). Android gets an INSTALL button; iPhone/iPad gets "Share → Add to Home Screen" steps. Install needs the folder hosted on HTTPS (see INSTALL.md). Verified with the browser engine's installability check (no errors) on a temporary local server; not tried on a physical phone.
- Vibration on win (60-50-90 ms) and lose (140 ms) on Android; follows the mute button. Sound recovers after iPhone audio interruptions.

## Preview
Open `index.html?demo` to play one ♥ round on load without saving anything.

## Self-test
Open `index.html?selftest`: checks deck fairness over 40,000 draws, drives the bet buttons (incl. minimum 1) and picks, plays a Red round and a ♥ round through GAMBLE (checking controls lock mid-flip), checks the HUD, then resets. Result JSON is shown on the page, logged to the console and stored in `window.SELF_TEST_RESULT`.
