# Sabz N Bib Lucky Card Draw

A play-money card gamble game: pick Red/Black (pays 2x) or a suit (pays 4x) and draw from a freshly shuffled 52-card deck.

**For entertainment only. No real money. Play money has no cash value.**

## Install on your phone
- **Android (Chrome):** open the game's web address and tap the gold **INSTALL** button at the top (or menu ⋮ → *Install app*).
- **iPhone (Safari):** open the game's web address, tap **Share**, then **Add to Home Screen** → **Add**.

The installed game gets its own icon, opens full-screen and works offline.

## What's in this repository
| File | What it is |
|---|---|
| `index.html` | The whole game (HTML, CSS and JavaScript in one file) |
| `manifest.webmanifest`, `sw.js`, `icons/` | Make it installable on phones and playable offline |
| `INSTALL.md` | Step-by-step install guide for Android and iPhone |
| `MECHANICS.md`, `mechanics.json` | The game's numbers: payouts, odds, limits and timings |
| `main.py` | Opens the game on a computer (`python main.py`), or runs its self-test (`python main.py --self-test out.json`) |
