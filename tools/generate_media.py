#!/usr/bin/env python3
"""Generate Doomsday Theme branding media from verified app screenshots."""
from __future__ import annotations

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "media"
SOCIAL = MEDIA / "social"
PROMO = MEDIA / "promo"
WEBIMG = ROOT / "website" / "assets" / "img"
SHOTS = MEDIA / "screenshots"

OBSIDIAN = (8, 13, 10)
DEEP = (16, 38, 25)
DOOM = (27, 101, 59)
EMERALD = (57, 217, 138)
SILVER = (181, 192, 185)
FOG = (116, 131, 122)
TEXT = (236, 245, 239)


def try_font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\calibrib.ttf" if bold else r"C:\Windows\Fonts\calibri.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def gradient_bg(width: int, height: int) -> Image.Image:
    img = Image.new("RGB", (width, height), OBSIDIAN)
    draw = ImageDraw.Draw(img)
    for y in range(height):
        t = y / max(height - 1, 1)
        r = int(OBSIDIAN[0] * (1 - t) + DEEP[0] * t)
        g = int(OBSIDIAN[1] * (1 - t) + DEEP[1] * t)
        b = int(OBSIDIAN[2] * (1 - t) + DOOM[2] * 0.35 * t)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse(
        [width * 0.15, height * 0.05, width * 0.85, height * 0.75],
        fill=(27, 101, 59, 55),
    )
    glow = glow.filter(ImageFilter.GaussianBlur(80))
    return Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")


def phone_frame(shot: Image.Image, target_h: int = 980) -> Image.Image:
    ratio = target_h / shot.height
    w = int(shot.width * ratio)
    h = target_h
    shot = shot.resize((w, h), Image.Resampling.LANCZOS)
    bezel = 28
    frame_w = w + bezel * 2
    frame_h = h + bezel * 2 + 20
    frame = Image.new("RGBA", (frame_w, frame_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(frame)
    draw.rounded_rectangle(
        [0, 0, frame_w - 1, frame_h - 1],
        radius=48,
        fill=(20, 28, 24, 255),
        outline=(181, 192, 185, 180),
        width=2,
    )
    draw.rounded_rectangle(
        [8, 8, frame_w - 9, frame_h - 9],
        radius=42,
        fill=(5, 8, 6, 255),
    )
    frame.paste(shot, (bezel, bezel), shot if shot.mode == "RGBA" else None)
    draw.rounded_rectangle(
        [frame_w // 2 - 48, 14, frame_w // 2 + 48, 26],
        radius=6,
        fill=(8, 13, 10, 230),
    )
    return frame


def main() -> None:
    for path in (MEDIA, SOCIAL, PROMO, WEBIMG, SHOTS):
        path.mkdir(parents=True, exist_ok=True)

    # Both frames are live-wallpaper stills. Home screen uses the same wallpaper
    # (not a letter-D graphic). docs/home.png is a second animated-frame still.
    wall = Image.open(ROOT / "docs" / "wallpaper.png").convert("RGBA")
    home = Image.open(ROOT / "docs" / "home.png").convert("RGBA")
    icon = Image.open(ROOT / "res" / "drawable-nodpi" / "ic_launcher.png").convert("RGBA")

    # GitHub social preview 1280x640
    sp = gradient_bg(1280, 640).convert("RGBA")
    phone = phone_frame(wall, 520)
    phone2 = phone_frame(home, 520)
    sp.paste(phone, (620, 70), phone)
    sp.paste(phone2, (860, 110), phone2)
    d = ImageDraw.Draw(sp)
    d.text((64, 140), "DOOMSDAY THEME", font=try_font(54, True), fill=TEXT)
    d.text(
        (64, 220),
        "Cinematic Doctor Doom-inspired\nlive wallpaper for Android",
        font=try_font(26, False),
        fill=EMERALD,
    )
    d.text(
        (64, 320),
        "Dark-green atmosphere · Animated ring\nFog, embers, lightning & flying cloak",
        font=try_font(20, False),
        fill=SILVER,
    )
    d.rounded_rectangle([64, 420, 430, 468], radius=8, outline=FOG, width=1)
    d.text(
        (78, 432),
        "Unofficial fan project · Not Marvel/Disney",
        font=try_font(18, True),
        fill=FOG,
    )
    mark = icon.resize((72, 72), Image.Resampling.LANCZOS)
    sp.paste(mark, (64, 520), mark)
    d.text((150, 540), "Open-source APK · Android 8.1+", font=try_font(20, False), fill=SILVER)
    sp.convert("RGB").save(SOCIAL / "github-social-preview.png", "PNG", optimize=True)
    sp.convert("RGB").save(WEBIMG / "og-image.png", "PNG", optimize=True)
    og = sp.convert("RGB").resize((1200, 630), Image.Resampling.LANCZOS)
    og.save(SOCIAL / "open-graph-1200x630.png", "PNG", optimize=True)
    og.save(WEBIMG / "og-1200x630.png", "PNG", optimize=True)

    # README / website hero
    hero = gradient_bg(1600, 600).convert("RGBA")
    p1 = phone_frame(wall, 500)
    p2 = phone_frame(home, 500)
    hero.paste(p1, (820, 50), p1)
    hero.paste(p2, (1120, 80), p2)
    hd = ImageDraw.Draw(hero)
    hd.text((72, 150), "DOOMSDAY THEME", font=try_font(64, True), fill=TEXT)
    hd.text(
        (72, 240),
        "Cinematic dark-green live wallpaper\nand Pixel customization for Android",
        font=try_font(30, False),
        fill=EMERALD,
    )
    hd.text(
        (72, 340),
        "Same live wallpaper on home & lock · APK alone",
        font=try_font(22, False),
        fill=SILVER,
    )
    hd.rounded_rectangle([72, 400, 430, 452], radius=10, outline=EMERALD, width=2)
    hd.text((92, 414), "Unofficial · Open source · No root", font=try_font(20, True), fill=EMERALD)
    hero.convert("RGB").save(MEDIA / "readme-hero.png", "PNG", optimize=True)
    hero.convert("RGB").save(WEBIMG / "hero-banner.png", "PNG", optimize=True)

    # Logo / favicon
    logo = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    ld = ImageDraw.Draw(logo)
    ld.rounded_rectangle(
        [32, 32, 480, 480],
        radius=96,
        fill=OBSIDIAN + (255,),
        outline=EMERALD + (220,),
        width=6,
    )
    ic = icon.resize((360, 360), Image.Resampling.LANCZOS)
    logo.paste(ic, (76, 76), ic)
    logo.save(MEDIA / "logo.png", "PNG")
    logo.resize((192, 192)).save(WEBIMG / "logo-192.png", "PNG")
    logo.resize((512, 512)).save(WEBIMG / "logo-512.png", "PNG")
    logo.resize((64, 64)).save(WEBIMG / "favicon.png", "PNG")

    # Screenshots with SEO filenames
    wall.save(SHOTS / "doctor-doom-live-wallpaper-android.png")
    home.save(SHOTS / "doomsday-theme-pixel-home-screen.png")
    wall.save(WEBIMG / "wallpaper-preview.png")
    home.save(WEBIMG / "home-preview.png")

    side = Image.new("RGB", (1100, 1200), OBSIDIAN)
    side.paste(wall.resize((520, 1166), Image.Resampling.LANCZOS), (20, 20))
    side.paste(home.resize((520, 1166), Image.Resampling.LANCZOS), (560, 20))
    side.save(SHOTS / "wallpaper-and-home-side-by-side.png", "PNG", optimize=True)
    side.resize((900, 982), Image.Resampling.LANCZOS).save(
        WEBIMG / "gallery-side-by-side.png", "PNG", optimize=True
    )

    # Promo sizes
    sq = gradient_bg(1080, 1080).convert("RGBA")
    ph = phone_frame(wall, 780)
    sq.paste(ph, ((1080 - ph.width) // 2, 80), ph)
    sd = ImageDraw.Draw(sq)
    sd.text((80, 900), "DOOMSDAY THEME", font=try_font(48, True), fill=TEXT)
    sd.text(
        (80, 970),
        "Android live wallpaper · Unofficial fan project",
        font=try_font(24, False),
        fill=SILVER,
    )
    sq.convert("RGB").save(PROMO / "square-1080.png", "PNG", optimize=True)

    vert = gradient_bg(1080, 1920).convert("RGBA")
    pv = phone_frame(wall, 1100)
    vert.paste(pv, ((1080 - pv.width) // 2, 220), pv)
    vd = ImageDraw.Draw(vert)
    vd.text((80, 140), "DOOMSDAY THEME", font=try_font(52, True), fill=TEXT)
    vd.text(
        (80, 1600),
        "Cinematic Doctor Doom-inspired\nAndroid live wallpaper",
        font=try_font(36, False),
        fill=EMERALD,
    )
    vd.text((80, 1740), "github.com/siuee/doomsday-theme", font=try_font(26, False), fill=SILVER)
    vert.convert("RGB").save(PROMO / "vertical-1080x1920.png", "PNG", optimize=True)

    land = gradient_bg(1920, 1080).convert("RGBA")
    pl = phone_frame(wall, 860)
    pl2 = phone_frame(home, 860)
    land.paste(pl, (980, 100), pl)
    land.paste(pl2, (1380, 160), pl2)
    ldraw = ImageDraw.Draw(land)
    ldraw.text((90, 280), "DOOMSDAY THEME", font=try_font(72, True), fill=TEXT)
    ldraw.text(
        (90, 400),
        "Cinematic dark-green live wallpaper\nfor Android",
        font=try_font(36, False),
        fill=EMERALD,
    )
    ldraw.text(
        (90, 560),
        "APK download · Optional Pixel D-O-O-M setup",
        font=try_font(28, False),
        fill=SILVER,
    )
    ldraw.text(
        (90, 900),
        "Preview composed from verified app screenshots",
        font=try_font(22, False),
        fill=FOG,
    )
    land.convert("RGB").save(PROMO / "landscape-1920x1080.png", "PNG", optimize=True)
    land.convert("RGB").save(WEBIMG / "video-poster.png", "PNG", optimize=True)

    strip = Image.new("RGB", (1280, 720), OBSIDIAN)
    frames = [wall, home, wall]
    labels = ["Live wallpaper", "Home / lock (same wallpaper)", "Atmosphere"]
    for i, (fr, lab) in enumerate(zip(frames, labels)):
        x = 40 + i * 410
        strip.paste(fr.resize((360, 640), Image.Resampling.LANCZOS), (x, 40))
        ImageDraw.Draw(strip).text((x, 690), lab, font=try_font(18, True), fill=SILVER)
    ImageDraw.Draw(strip).text(
        (40, 10),
        "Doomsday Theme — live wallpaper stills (animated on device; not a screen recording)",
        font=try_font(20, True),
        fill=FOG,
    )
    strip.save(MEDIA / "demo-screenshot-preview.png", "PNG", optimize=True)
    strip.save(WEBIMG / "demo-preview-strip.png", "PNG", optimize=True)

    print("Generated:")
    for path in sorted(MEDIA.rglob("*")) + sorted(WEBIMG.glob("*")):
        if path.is_file():
            print(f"  {path.relative_to(ROOT)} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
