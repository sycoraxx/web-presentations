# web-presentations

Slide decks built with [reveal.js](https://revealjs.com/) and [KaTeX](https://katex.org/), served with GitHub Pages at <https://sycoraxx.github.io/web-presentations/>.
Both libraries and the fonts are vendored under each deck's `lib/` folder, so a deck also works offline: open its `index.html` in a browser.

| Deck | Live | PDF | Folder |
|---|---|---|---|
| Event-Informed Masking for Audio-JEPA (thesis progress review, Dec 2026) | [open](https://sycoraxx.github.io/web-presentations/thesis-update/) | [pdf](thesis-update/thesis-update.pdf) | [`thesis-update/`](thesis-update/) |

Keys during a talk: `S` speaker notes and timer, `F` full screen, `Esc` slide overview.
Figures taken from papers are credited on the slide where they appear.

## PDFs
Every deck has a PDF next to it (`<deck>/<deck>.pdf`, one page per slide). A pre-commit hook rebuilds it with headless Chromium
whenever a commit touches the deck, so the PDF in the repo always matches the slides. On a new machine run `tools/setup.sh` once;
to rebuild by hand: `.venv/bin/python tools/make_pdf.py <deck>`.
