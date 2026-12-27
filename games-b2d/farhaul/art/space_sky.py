"""Paint the sky of each of the six suns with noise, as a picture for data/sp_skyN.jpg. Run it by hand: python art/space_sky.py"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

SIZE = 960
OUT = Path(__file__).resolve().parent.parent / "data"


def rgb(h):
    return np.array([(h >> 16) & 255, (h >> 8) & 255, h & 255], float) / 255


def smooth(a, b, x):
    k = np.clip((x - a) / (b - a), 0, 1)
    return k * k * (3 - 2 * k)


def grid(r, n):
    return r.random((n + 3, n + 3))


def sample(g, u, v, n):
    """Smooth noise at any place: u and v go from 0 to 1."""
    x, y = np.clip(u, -0.2, 1.2) * n * .7 + n * .14, np.clip(v, -0.2, 1.2) * n * .7 + n * .14
    i, j = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - i, y - j
    fx, fy = fx * fx * fx * (fx * (fx * 6 - 15) + 10), fy * fy * fy * (fy * (fy * 6 - 15) + 10)
    i, j = np.clip(i, 0, n + 1), np.clip(j, 0, n + 1)
    return (g[j, i] * (1 - fx) + g[j, i + 1] * fx) * (1 - fy) + (g[j + 1, i] * (1 - fx) + g[j + 1, i + 1] * fx) * fy


def clouds(seed, u, v, first, parts, gain=.52):
    r = np.random.default_rng(seed)
    out, k, total = 0, 1.0, 0
    n = first
    for _ in range(parts):
        out = out + sample(grid(r, n), u, v, n) * k
        total += k
        k *= gain
        n *= 2
    return out / total


def paint(i, sky, one, two, light, seed, bank=.5, wild=.35, bright=1.0):
    v, u = np.mgrid[0:SIZE, 0:SIZE] / SIZE
    wx, wy = clouds(seed, u, v, 3, 4) - .5, clouds(seed + 1, u, v, 3, 4) - .5
    ax, ay = u + wx * wild, v + wy * wild
    a = clouds(seed + 2, ax, ay, 4, 6)
    b = clouds(seed + 3, u + wy * wild * 1.3, v - wx * wild * 1.3, 4, 6)
    dust = clouds(seed + 4, ax * 1.1, ay * 1.1, 7, 5)
    band = np.exp(-((v - .5 - (u - .5) * .55 - wx * .5) / (.22 + bank * .2)) ** 2)
    # Painted steps: the clouds have edges of light, as in a cartoon.
    def steps(x, n):
        q = x * n
        f = np.floor(q)
        return (f + smooth(.0, .42, q - f)) / n
    ka = steps(smooth(.40, .74, a * .82 + band * .24), 5)
    kb = steps(smooth(.42, .76, b * .84 + band * .20), 5)
    kd = smooth(.50, .70, dust) * smooth(.2, .8, ka + kb)
    base = sky[None, None] * (0.72 + .5 * band[..., None])
    pic = base + one[None, None] * ka[..., None] * .82 * bright + two[None, None] * kb[..., None] * .62 * bright
    core = smooth(.62, 1.0, ka * .75 + kb * .5) * band
    pic = pic + light[None, None] * core[..., None] * .34 * bright
    pic = pic * (1 - kd[..., None] * .52) + sky[None, None] * kd[..., None] * .3
    # A thin light at the edge of the clouds.
    gy, gx = np.gradient(ka)
    edge = np.clip((-gx * .6 - gy) * 34, 0, 1)
    pic = pic + (one * .6 + light * .4)[None, None] * edge[..., None] * .13 * bright
    # The sky stays dark, so that ships and stones stand out.
    pic = np.clip(pic, 0, None)
    top = np.maximum(pic.max(axis=2, keepdims=True), 1e-4)
    gray = pic.mean(axis=2, keepdims=True)
    pic = np.clip(gray + (pic - gray) * 1.25, 0, None) * (.64 / (1 + top * .62))
    r = np.random.default_rng(seed + 9)
    # Very small, far stars.
    for _ in range(2600):
        x, y = r.integers(1, SIZE - 1, 2)
        k = r.random() ** 3 * .55
        pic[y, x] += k
        if k > .3:
            pic[y, x - 1] += k * .35; pic[y, x + 1] += k * .35; pic[y - 1, x] += k * .35; pic[y + 1, x] += k * .35
    pic = pic + (r.random((SIZE, SIZE, 1)) - .5) / 180
    Image.fromarray((np.clip(pic, 0, 1) * 255).astype(np.uint8)).save(OUT / f"sp_sky{i}.jpg", quality=86, subsampling=0)


SUNS = [
    (0x0E1030, 0x3F2E86, 0x1F6E8E, 0xFFD69B, 11, .5, .35, 1.0),
    (0x1C0B1E, 0x8E2446, 0x96501F, 0xFFB070, 27, .6, .45, .95),
    (0x081633, 0x1F56B4, 0x3FB4C4, 0xC8F0FF, 35, .4, .5, .9),
    (0x071A1A, 0x1F7A50, 0x5A8A26, 0xD8FF9A, 48, .9, .3, .95),
    (0x10142B, 0x4A60AE, 0x9184D4, 0xFFFFFF, 52, .45, .6, .8),
    (0x05050F, 0x34246A, 0x551F4E, 0xB99CFF, 66, .3, .7, .75),
]
if __name__ == "__main__":
    for i, s in enumerate(SUNS):
        if len(sys.argv) > 1 and str(i) not in sys.argv[1:]:
            continue
        paint(i, rgb(s[0]), rgb(s[1]), rgb(s[2]), rgb(s[3]), *s[4:])
