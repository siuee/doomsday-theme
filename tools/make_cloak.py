"""Builds the cloak layer assets: cmask.jpg (cloak alpha) and plate.jpg (background with cloak removed)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

im = Image.open('assets/doom.jpg').convert('RGB')
W, H = im.size
A = np.asarray(im, np.float32) / 255
lum = A @ np.array([.299, .587, .114], np.float32)

POLY = [(668, 1100), (600, 1210), (520, 1310), (440, 1385), (360, 1445), (280, 1495), (200, 1540),
        (110, 1590), (40, 1620), (0, 1640), (0, 1745), (70, 1768), (200, 1795), (350, 1815),
        (500, 1820), (620, 1820), (690, 1805), (702, 1500), (692, 1300), (668, 1100)]
m = Image.new('L', (W, H), 0)
ImageDraw.Draw(m).polygon(POLY, fill=255)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(5)), np.float32) / 255

# keep only the dark cloth: the lit background / rim is brighter than the cloth
lb = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5)), np.float32) / 255
cloth = 1 - np.clip((lb - 0.085) / 0.07, 0, 1)
mask = m * (0.35 + 0.65 * cloth)
# fully solid deep inside the polygon (cloth folds can be lit), refined only near the polygon edge
inner = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(41)).filter(ImageFilter.GaussianBlur(12)), np.float32) / 255
mask = np.clip(np.maximum(mask, inner), 0, 1)
Image.fromarray((mask * 255).astype(np.uint8)).save('assets/cmask.jpg', quality=95)

# ---- plate: fill the cloak area with diffused surroundings ----
dil = np.asarray(Image.fromarray((np.clip(mask * 4, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(6)), np.float32) / 255
valid = (1 - dil)[..., None]
cur = A.copy()
known = valid.copy()

def box(a, r):
    k = 2 * r + 1
    p = np.pad(a, ((r + 1, r), (r + 1, r), (0, 0)), mode='edge')
    c = p.cumsum(0).cumsum(1)
    return (c[k:, k:] - c[:-k - 1 + 1, k:][:H] - c[k:, :-k - 1 + 1][:, :W] + c[:H, :W]) / (k * k)

fill = np.zeros_like(A); wsum = np.zeros((H, W, 1), np.float32)
est = None
for r in (96, 48, 24, 12, 6):
    num = box(A * known, r); den = box(known, r)
    e = num / np.maximum(den, 1e-4)
    use = (den > 0.02).astype(np.float32)
    if est is None: est = e
    else:
        est = est * (1 - use) + e * use
# when nothing is known nearby, fall back to dark
est = np.clip(est, 0, 1) * 0.9
# slightly gradient to feel like floor shadow toward the bottom
plate = A * (1 - dil[..., None]) + est * dil[..., None]
plate = np.clip(plate, 0, 1)
rng = np.random.default_rng(3)
grain = rng.normal(0, 0.012, (H, W, 1)).astype(np.float32)
plate = np.clip(plate + grain * dil[..., None], 0, 1)
Image.fromarray((plate * 255).astype(np.uint8)).save('assets/plate.jpg', quality=95)

# diagnostics
crop = (0, 900, 1000, 1900)
ov = A.copy(); ov[..., 0] = np.clip(ov[..., 0] + mask * 0.6, 0, 1)
Image.fromarray((np.clip(ov * 2.4, 0, 1) * 255).astype(np.uint8)).crop(crop).save('../cloak_mask_check.png')
Image.fromarray((np.clip(plate * 2.4, 0, 1) * 255).astype(np.uint8)).crop(crop).save('../cloak_plate_check.png')
print('ok')
