"""Launcher for Sabz N Bib Lucky Card Draw.

The whole game lives in index.html (one self-contained file you can also
double-click). This helper just opens it:

  python main.py                        open the game in your default browser
  python main.py --screenshot out.png   save a picture of the game (headless, no focus) and exit
  python main.py --self-test out.json   play scripted rounds, save the results and exit
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import webbrowser
from pathlib import Path

HERE = Path(__file__).resolve().parent
GAME = HERE / "index.html"


def find_browser():
    """Find a Chromium-based browser (Edge or Chrome) for headless runs."""
    candidates = []
    for base in (os.environ.get("PROGRAMFILES(X86)"), os.environ.get("PROGRAMFILES"), os.environ.get("LOCALAPPDATA")):
        if base:
            candidates += [
                Path(base) / "Microsoft/Edge/Application/msedge.exe",
                Path(base) / "Google/Chrome/Application/chrome.exe",
                Path(base) / "Chromium/Application/chrome.exe",
            ]
    candidates += [
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
        Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
    ]
    for c in candidates:
        if c.is_file():
            return str(c)
    for name in ("msedge", "microsoft-edge", "google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    return None


def run_headless(extra_args, url, timeout=90):
    browser = find_browser()
    if not browser:
        sys.exit("No Edge or Chrome browser found for headless mode.")
    profile = tempfile.mkdtemp(prefix="lucky-card-")  # separate profile: never touches the person's open browser
    args = [
        browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
        "--hide-scrollbars", "--mute-audio", f"--user-data-dir={profile}",
        "--window-size=1280,1000", *extra_args, url,
    ]
    try:
        return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def screenshot(out):
    out = Path(out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    # ~4 s of page time: well over 120 frames of the bulb chase and neon glow
    run_headless([f"--screenshot={out}", "--virtual-time-budget=4000"], GAME.as_uri())
    if not out.is_file() or out.stat().st_size == 0:
        sys.exit("Screenshot was not saved.")
    print(f"saved {out}")


def self_test(out):
    out = Path(out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    proc = run_headless(["--dump-dom", "--virtual-time-budget=20000"], GAME.as_uri() + "?selftest")
    m = re.search(r'<pre id="self-test-result"[^>]*>(.*?)</pre>', proc.stdout, re.S)
    if m:
        result = json.loads(html.unescape(m.group(1)))
    else:
        result = {"version": 1, "steps": [
            {"step": "move", "passed": False, "detail": "the page did not report a self-test result"},
            {"step": "act", "passed": False, "detail": "the page did not report a self-test result"},
            {"step": "hud", "passed": False, "detail": "the page did not report a self-test result"},
        ]}
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    passed = all(s.get("passed") for s in result["steps"])
    print(("PASSED" if passed else "FAILED") + f" - saved {out}")
    return 0 if passed else 1


def main(argv):
    if "--screenshot" in argv:
        i = argv.index("--screenshot")
        if i + 1 >= len(argv):
            sys.exit("usage: main.py --screenshot <file.png>")
        screenshot(argv[i + 1])
        return 0
    if "--self-test" in argv:
        i = argv.index("--self-test")
        if i + 1 >= len(argv):
            sys.exit("usage: main.py --self-test <file.json>")
        return self_test(argv[i + 1])
    webbrowser.open(GAME.as_uri())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
