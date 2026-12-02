"""Draw favicon.ico, apple-touch-icon.png and assets/og.png from the HTML pages beside this script.

Usage (from the repository root, on Windows with Microsoft Edge):
    python -m pip install pillow
    python tools/images/build.py

favicon.svg is written by hand; the PNG and ICO files are screenshots of it, so redraw them after changing it.
The OGP image uses the site's own Outfit, so run tools/fonts/subset.py first if the fonts changed.
"""

import pathlib
import subprocess
import tempfile

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = ROOT / "tools" / "images"
EDGE = pathlib.Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


def screenshot(page: pathlib.Path, out: pathlib.Path, width: int, height: int, profile: str) -> None:
    subprocess.run(
        [
            str(EDGE), "--headless=new", "--disable-gpu", "--no-first-run",
            f"--user-data-dir={profile}", "--hide-scrollbars", "--force-device-scale-factor=1",
            "--default-background-color=00000000", "--allow-file-access-from-files",
            f"--window-size={width},{height}", "--virtual-time-budget=2000",
            f"--screenshot={out}", page.as_uri(),
        ],
        check=True,
        capture_output=True,
    )


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = pathlib.Path(tmp)
        icons_png = tmp_path / "icons.png"
        og_png = tmp_path / "og.png"
        screenshot(HERE / "icons.html", icons_png, 400, 300, str(tmp_path / "edge"))
        screenshot(HERE / "og.html", og_png, 1200, 630, str(tmp_path / "edge"))

        icons = Image.open(icons_png).convert("RGBA")
        # Positions match the <img> elements in icons.html.
        s16 = icons.crop((0, 0, 16, 16))
        s32 = icons.crop((20, 0, 52, 32))
        s48 = icons.crop((60, 0, 108, 48))
        s48.save(ROOT / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=[s16, s32])
        icons.crop((0, 60, 180, 240)).convert("RGB").save(ROOT / "apple-touch-icon.png", optimize=True)
        Image.open(og_png).convert("RGB").save(ROOT / "assets" / "og.png", optimize=True)

    for name in ("favicon.ico", "apple-touch-icon.png", "assets/og.png"):
        print(f"{name}: {(ROOT / name).stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
