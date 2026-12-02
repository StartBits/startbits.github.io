# startbits.github.io

The website of StartBits, served by GitHub Pages at <https://startbits.com/>.

- Plain HTML and CSS. There is no build step, no npm and no workflow: Pages serves `main` as it is.
- English lives in `/en/`, Japanese in `/ja/`. The top page sends visitors to the language they picked last time, otherwise to Japanese when their browser's first language is Japanese, otherwise to English.
- Shared files are in `/assets/`.

To look at it locally, serve the repository root, for example with `python -m http.server`, and open <http://localhost:8000/>.
