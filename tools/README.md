# tools

Scripts for the files that are generated rather than written by hand. Nothing runs on GitHub: run them locally and commit what they write. Pages still serves this folder like any other, but no page links here and `robots.txt` keeps crawlers out.

## fonts/

`subset.py` cuts the fonts down to the characters the pages use and writes WOFF2 files to `assets/fonts/`. Run it again when a page gains characters the fonts don't have yet (for example, a new news line in Japanese).

The source fonts come from [google/fonts](https://github.com/google/fonts) at commit `38f49ace70adb7c6cfa5953562eba3fd59a01cb7`:

| Source | Served as |
| --- | --- |
| `ofl/outfit/Outfit[wght].ttf` | `outfit.woff2` |
| `ofl/zenkakugothicnew/ZenKakuGothicNew-Regular.ttf` | `zen-kaku-gothic-new-400.woff2` |
| `ofl/zenkakugothicnew/ZenKakuGothicNew-Bold.ttf` | `zen-kaku-gothic-new-700.woff2` |
| `ofl/ibmplexmono/IBMPlexMono-Regular.ttf` | `startbits-mono-400.woff2` |

`subset.py` checks each source against its SHA-256. All four are under the SIL Open Font License 1.1; the licenses sit beside the fonts in `assets/fonts/`. IBM Plex reserves the name "Plex", so the cut-down copy is renamed StartBits Mono.

## images/

`build.py` screenshots `icons.html` and `og.html` with headless Edge and writes `favicon.ico`, `apple-touch-icon.png` and `assets/og.png`. `favicon.svg` (the root) and `apple-touch-icon.svg` (here) are the sources.
