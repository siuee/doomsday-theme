#!/usr/bin/env python3
"""Import live-wallpaper stills and replace letter-D home preview assets."""
from __future__ import annotations

import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "media" / "source"
A = SRC / "live-wallpaper-frame-a.jpg"
B = SRC / "live-wallpaper-frame-b.jpg"


def fit(im: Image.Image, size: tuple[int, int]) -> Image.Image:
    tw, th = size
    scale = max(tw / im.width, th / im.height)
    nw, nh = int(im.width * scale + 0.5), int(im.height * scale + 0.5)
    im2 = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return im2.crop((left, top, left + tw, top + th))


def main() -> None:
    if not A.exists() or not B.exists():
        raise SystemExit(f"Missing source frames under {SRC}")
    a = Image.open(A).convert("RGB")
    b = Image.open(B).convert("RGB")
    wall = fit(a, (535, 1200))
    home = fit(b, (540, 1200))  # second wallpaper frame (home uses same live wallpaper)
    wall.save(ROOT / "docs" / "wallpaper.png", "PNG", optimize=True)
    home.save(ROOT / "docs" / "home.png", "PNG", optimize=True)
    # Keep originals in screenshots folder for reference
    shutil.copy2(A, ROOT / "media" / "screenshots" / "live-wallpaper-frame-a.jpg")
    shutil.copy2(B, ROOT / "media" / "screenshots" / "live-wallpaper-frame-b.jpg")
    print("Imported wallpaper frames into docs/wallpaper.png and docs/home.png")


if __name__ == "__main__":
    main()
