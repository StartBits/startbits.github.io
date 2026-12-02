"""Cut the site's fonts down to the characters its pages use, and write them as WOFF2.

Usage (from the repository root):
    python -m pip install fonttools brotli
    python tools/fonts/subset.py <folder with the source fonts>

The source fonts, where they come from and their checksums are listed in tools/fonts/README.md.
Run this again whenever a page gains characters the fonts don't have yet.
"""

import hashlib
import pathlib
import string
import sys

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "fonts"

# (source file, output file, sha256 of the source, rename) — rename is (old, new) for fonts
# whose license reserves their name: a cut-down font is a modified version and may not use it.
FONTS = [
    ("Outfit[wght].ttf", "outfit.woff2",
     "fc7287273e66929776e2ba54f144fe699080bec29f61bf649d70d871468aeade", None),
    ("ZenKakuGothicNew-Regular.ttf", "zen-kaku-gothic-new-400.woff2",
     "b840cd07a67d89cacca44249ae49aa99ee7640eb5ce623be8d8983d6aabac801", None),
    ("ZenKakuGothicNew-Bold.ttf", "zen-kaku-gothic-new-700.woff2",
     "0081cedabc4921982fcd061f845a005664ac7fb642af2dd34b4007bc63ccd235", None),
    ("IBMPlexMono-Regular.ttf", "startbits-mono-400.woff2",
     "6a3412f058c7d8dfd9170c41e85ade48e5156ecb89356110ca57a0a27734af46",
     ("IBM Plex Mono", "StartBits Mono")),
]


def page_characters() -> str:
    """Every character in the site's HTML, plus printable ASCII so small edits rarely need a rerun."""
    chars = set(string.printable) - set("\t\n\r\x0b\x0c")
    for page in ROOT.rglob("*.html"):
        if "tools" in page.relative_to(ROOT).parts:
            continue
        chars |= set(page.read_text(encoding="utf-8"))
    return "".join(sorted(c for c in chars if c.isprintable()))


def rename(font: TTFont, old: str, new: str) -> None:
    old_compact, new_compact = old.replace(" ", ""), new.replace(" ", "")
    for record in font["name"].names:
        if record.nameID == 0:  # keep the copyright notice as it is
            continue
        text = record.toUnicode()
        changed = text.replace(old, new).replace(old_compact, new_compact)
        if changed != text:
            record.string = changed


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    source = pathlib.Path(sys.argv[1])
    text = page_characters()
    OUT.mkdir(parents=True, exist_ok=True)

    for src_name, out_name, sha256, renaming in FONTS:
        src = source / src_name
        digest = hashlib.sha256(src.read_bytes()).hexdigest()
        if digest != sha256:
            sys.exit(f"{src_name}: checksum {digest} does not match the one in subset.py")

        options = subset.Options()
        options.flavor = "woff2"
        options.name_IDs = ["*"]       # keep every name, including the license
        options.name_languages = ["*"]
        options.layout_features = ["*"]
        options.notdef_outline = True

        font = subset.load_font(str(src), options)
        subsetter = subset.Subsetter(options)
        subsetter.populate(text=text)
        subsetter.subset(font)
        if renaming:
            rename(font, *renaming)
        out = OUT / out_name
        subset.save_font(font, str(out), options)
        print(f"{out_name}: {out.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
