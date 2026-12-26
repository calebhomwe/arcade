"""Neutral wood grain (mid grey = no change), overlaid on the theme colours. python3 tools/grain.py"""
import numpy as np
from PIL import Image
N = 1024; rng = np.random.default_rng(11)
def noise(sx, sy):
    a = rng.random((sy, sx))
    im = Image.fromarray((a * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)
    return np.asarray(im, np.float32) / 255 - .5
y, x = np.mgrid[0:N, 0:N] / N
warp = noise(4, 6) * .09 + noise(12, 9) * .025
rings = np.sin((x + warp) * 150 + noise(24, 3) * 7)
fine = noise(420, 14) * .9 + noise(900, 70) * .55
broad = noise(30, 3) * .8 + noise(6, 5) * .45
g = rings * .055 + np.clip(rings, .7, 1) * .10 - .03 + fine * .20 + broad * .26
g -= g.mean()
Image.fromarray(np.clip(128 + g * 135, 60, 196).astype(np.uint8), 'L').save('assets/board/grain.webp', quality=80, method=6)
