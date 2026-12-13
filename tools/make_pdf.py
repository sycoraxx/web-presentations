"""Export reveal.js decks to PDF with headless Chromium (reveal's ?print-pdf mode, math rendered).

Usage: .venv/bin/python tools/make_pdf.py [deck_dir ...]
With no arguments, every folder that holds an index.html with reveal.js is exported.
Each deck is written to <deck_dir>/<deck_name>.pdf (one 1280x720 page per slide, no speaker notes).
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def decks(args):
    if args:
        return [Path(a).resolve() for a in args]
    return sorted(p.parent for p in ROOT.glob("*/index.html") if "reveal" in p.read_text(errors="ignore"))


def export(page, deck):
    page.goto((deck / "index.html").as_uri() + "?print-pdf")
    page.wait_for_function("window.Reveal && Reveal.isReady()")
    page.wait_for_function("document.querySelectorAll('.katex').length > 0 || !document.body.innerHTML.includes('$$')")
    page.wait_for_timeout(1000)  # fonts and images
    out = deck / f"{deck.name}.pdf"
    page.pdf(path=str(out), width="1280px", height="720px", print_background=True,
             margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
    return out


def main(args):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        for deck in decks(args):
            print("pdf:", export(page, deck).relative_to(ROOT))
        browser.close()


if __name__ == "__main__":
    main(sys.argv[1:])
