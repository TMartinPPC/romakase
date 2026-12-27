#!/usr/bin/env python3
"""Make the textures of the ground: data/snow.png and data/puff.png. All of them come from numbers, not from photos."""
import os

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(5)
N = 256


def soft(size, seed):
    """Noise that repeats at its edges, with spots of `size` pixels."""
    r = np.random.default_rng(seed).normal(size=(N, N))
    f = np.fft.fftfreq(N)
    k = np.exp(-(f[:, None] ** 2 + f[None, :] ** 2) * (size * 2.6) ** 2)
    a = np.fft.ifft2(np.fft.fft2(r) * k).real
    return (a - a.mean()) / a.std()


def ripples():
    """Small waves that the wind makes."""
    y, x = np.mgrid[0:N, 0:N] / N * 2 * np.pi
    bend = soft(26, 3) * 0.9
    w = np.sin(y * 9 + bend * 1.6 + np.sin(x) * 0.8)
    return w * (0.5 + 0.5 * np.tanh(soft(34, 4)))


snow = 0.93 + 0.022 * soft(14, 1) + 0.018 * soft(3, 2) + 0.022 * ripples()
grain = rng.random((N, N))
snow += np.where(grain > 0.992, 0.09, 0) + (grain - 0.5) * 0.028
snow = np.clip(snow, 0, 1)
rgb = np.stack([snow * 0.985, snow * 0.993, np.clip(snow * 1.012, 0, 1)], -1)
Image.fromarray((rgb * 255).astype(np.uint8)).save(f"{HERE}/../data/snow.png", optimize=True)

# A ball of powder with soft, uneven edges.
M = 64
y, x = (np.mgrid[0:M, 0:M] + 0.5) / M * 2 - 1
r = np.hypot(x, y) + 0.16 * soft(9, 7)[:M, :M]
a = np.clip(1 - r, 0, 1) ** 1.3
out = np.zeros((M, M, 4), np.uint8)
out[..., :3] = 255
out[..., 3] = np.clip(a * 1.25 * np.clip((1 - np.hypot(x, y)) * 6, 0, 1) * 255, 0, 255)
Image.fromarray(out).save(f"{HERE}/../data/puff.png", optimize=True)

# A soft spot for shadows: dark in its middle for a long way, and soft at its edge.
y, x = (np.mgrid[0:M, 0:M] + 0.5) / M * 2 - 1
k = np.clip((1 - np.hypot(x, y)) / 0.75, 0, 1)
out[..., 3] = k * k * (3 - 2 * k) * 255
Image.fromarray(out).save(f"{HERE}/../data/blob.png", optimize=True)
