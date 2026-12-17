# Installing Sabz N Bib Lucky Card Draw on Android and iPhone

The game is an installable web app. Once it is on a web address (HTTPS), anyone can install it
from their phone's browser. It gets its own home-screen icon, opens full-screen without browser bars,
and keeps working offline.

## It's already online
**Game address:** https://bibhod.github.io/sabz-n-bib-lucky-card-draw/
(source: github.com/bibhod/sabz-n-bib-lucky-card-draw, published with GitHub Pages)
Open that address on your phone and jump to step 2 (Android) or step 3 (iPhone).

**To add it to Netlify too:** log in at app.netlify.com → **Add new project → Import an existing project →
GitHub** → pick **sabz-n-bib-lucky-card-draw** → leave the build settings empty → **Deploy**.
Netlify then re-publishes the game by itself every time the GitHub copy changes.

## 1. Put it online (one time)
A phone can't install the game straight from your computer or from an emailed file; it has to open it
from a web address first.

**Easiest way (about 2 minutes, free):** on your computer go to **app.netlify.com/drop**, sign up or log in,
then drag the **app** folder onto the page. Netlify gives you an address ending in **.netlify.app**.
Open that address on your phone and follow step 2 or 3 below.

Or upload the **whole app folder** (index.html, manifest.webmanifest, sw.js and the icons folder) to any
free static host that gives you an HTTPS address, for example Netlify Drop (drag the folder onto the page),
GitHub Pages or Cloudflare Pages. You only need these files:

```
index.html
manifest.webmanifest
sw.js
icons/icon-192.png
icons/icon-512.png
icons/apple-touch-icon.png
```

(main.py, MECHANICS.md, mechanics.json, INSTALL.md, parts/ and __pycache__/ are not needed online.)

## 2. Install on Android (Chrome, Edge, Samsung Internet)
1. Open the game's web address.
2. Tap the gold **INSTALL** button in the bar at the top, or use the browser menu **⋮ → Install app**
   (Samsung Internet: **≡ → Add page to → Home screen**; Firefox: **⋮ → Install**).
3. The coin-and-spade icon appears on the home screen and in the app drawer.

## 3. Install on iPhone or iPad (Safari; Chrome and Edge on iOS 16.4+ work too)
1. Open the game's web address.
2. Tap **Share** (the square with the up arrow).
3. Choose **Add to Home Screen**, then **Add**.

## Updating the game later
After changing index.html, open sw.js and change `VERSION` (it is `lucky-draw-v4` now, so the next one would be `lucky-draw-v5`), then upload
again. Installed copies pick up the new version the next time they're opened online.

## What was checked
- The browser engine used by Android Chrome reports **no installability errors**: the manifest is valid,
  icons are 192 and 512 px (plus a "maskable" icon for Android's round and squircle icon shapes), display is
  standalone and the service worker controls the page and caches every file for offline play.
- The iPhone home-screen icon (180 px), full-screen tags and safe-area spacing for the notch are in place.
- Not checked: installing on a physical Android phone or iPhone. That needs the game on a public HTTPS
  address first.

## Google Play / Apple App Store
Store listings are a separate step that needs your own developer accounts (Google Play: one-off fee;
Apple: yearly fee plus a Mac and app review). The usual route is to wrap this same web app:
for Google Play a "Trusted Web Activity" (for example with Bubblewrap or PWABuilder), and for the
App Store a small native wrapper (for example with Capacitor or PWABuilder). Simulated-gambling games
must be rated 17+ (Apple) / Mature (Google) and say clearly that there is no real money, which this game does.
