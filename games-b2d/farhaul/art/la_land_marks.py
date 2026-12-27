"""Small painted things that lie on the ground: six for each land. They are drawn into the ground, and never move."""
from kit import Page
from la_land_bits import *

A = 2.8


def tuft(n=5, h=20, spread=62, seed=1):
    r = random.Random(seed)
    return "".join(path(leaf((i - (n - 1) / 2) * 3, 0, h * r.uniform(.7, 1.1), 3.2, (i - (n - 1) / 2) / max(1, (n - 1) / 2) * spread * .6), T0 if i % 2 else T1, A) for i in range(n))


def stones(seed):
    return at(-9, 0, boulder(seed, 22, 13, ink=A, cracks=False)) + at(9, 3, boulder(seed + 1, 16, 10, ink=A, cracks=False)) + oval(1, 8, 3.4, 2.4, T1, 2.6)


def flowers(petals=5, c="#fff", mid="#c8a0a0"):
    o = ""
    for x, y, s in ((-12, 0, 1), (8, -7, .86), (10, 9, .74)):
        o += at(x, y, "".join(oval(math.cos(k / petals * math.tau) * 5.6, math.sin(k / petals * math.tau) * 5, 4.6, 4, c, 2.6) for k in range(petals)) + "".join(oval(math.cos(k / petals * math.tau) * 5, math.sin(k / petals * math.tau) * 4.4, 3.6, 3, c) for k in range(petals)) + oval(0, 0, 3, 2.6, mid), 0, s)
    return o


def shards(seed, n=4, w=9, h=26):
    r = random.Random(seed)
    return "".join(crystal((i - (n - 1) / 2) * w * .9, r.uniform(-2, 4), w * r.uniform(.8, 1.1), h * r.uniform(.5, 1.1), (i - (n - 1) / 2) * 17, ink=A) for i in range(n))


def star(r1, r2, n, c=T0, w=A, y=.75):
    return path(poly([(math.cos(i / n * math.pi - 1.57) * (r1 if i % 2 == 0 else r2), math.sin(i / n * math.pi - 1.57) * (r1 if i % 2 == 0 else r2) * y) for i in range(n * 2)]), c, w)


NUT = path(poly([(math.cos(i * 1.047) * 10, math.sin(i * 1.047) * 8) for i in range(6)]), T0, A) + oval(0, 0, 4, 3.2, INK)
GEAR = f'<g transform="scale(1,.75)">{gear(0, 0, 17, 8, T0, 4, .34)}</g>'
SHELL = path("M0,10 C-16,8 -18,-8 -10,-12 C-4,-16 4,-16 10,-12 C18,-8 16,8 0,10 Z", T0, A) + line("M0,8 V-13 M-3,8 L-10,-9 M3,8 L10,-9", T2, 2.4)
MARKS = [
    [("b", tuft()), ("c", flowers()), ("b", tuft(7, 27, 76, 3)), ("rock", stones(3)), ("a", "".join(at(x, 2, cap(0, -8, w, w * .7, ink=A)[1] + path(f"M-3,-8 V2 H3 V-8 Z", "#fff", 2.6)) for x, w in ((-8, 18), (8, 13)))), ("dots", path(leaf(-14, 4, 26, 8, 70), T0, A) + line(rib(-14, 4, 26, 70), T2, 2) + path(leaf(4, 12, 18, 6, 30), T1, A))],
    [("", line("M-18,4 L-6,0 L2,8 L14,2 M-6,0 L-4,-10 M2,8 L6,14", "#c9402a", 7) + line("M-18,4 L-6,0 L2,8 L14,2 M-6,0 L-4,-10 M2,8 L6,14", "#ffb84a", 3)), ("rock", stones(5)), ("other", oval(0, 2, 20, 9, T1, 0) + oval(-2, 0, 14, 6, T0) + oval(12, 7, 3, 2, T0)), ("rock", boulder(9, 26, 18, ink=A) + line("M-6,-6 L2,-2 L6,-9", "#ff9a4a", 2.4)), ("shade", line("M-18,6 L0,-2 L18,2 M0,-2 L6,-14 M-8,2 L-12,-8", INK, 6.4) + line("M-18,6 L0,-2 L18,2 M0,-2 L6,-14 M-8,2 L-12,-8", T1, 2.6)), ("", oval(-6, 0, 5, 4, "#ff8a3a", 2.4) + oval(8, 5, 4, 3, "#ffb84a", 2.4) + oval(6, -8, 3, 2.4, "#ff8a3a", 2.2))],
    [("cap", path("M-20,6 C-20,-6 -8,-10 0,-6 C8,-14 22,-4 20,6 C8,11 -10,11 -20,6 Z", T0, 0) + path("M-20,6 C-10,2 8,8 20,4 C16,11 -14,12 -20,6 Z", "#c8d8f0")), ("a", shards(4, 3, 9, 22)), ("foam", line("M-14,0 H14 M-8,-8 L8,8 M8,-8 L-8,8", T0, 2.6)), ("shade", tuft(4, 17, 40, 5)), ("rock", stones(8)), ("cap", oval(-10, 0, 7, 4.6, "#b8cce8") + oval(8, 6, 7, 4.6, "#b8cce8") + oval(-10, -1, 5, 3, "#a4bce0") + oval(8, 5, 5, 3, "#a4bce0"))],
    [("rock", stones(12)), ("b", oval(0, -6, 12, 11, T0, A) + line("M0,-16 V4 M-7,-13 C-10,-6 -9,0 -6,4 M7,-13 C10,-6 9,0 6,4", T2, 2.4)), ("c", tuft(6, 22, 70, 7)), ("", at(0, 0, line("M-12,4 L12,-4", INK, 9) + "".join(oval(x, y, 5, 4, "#fff4dc", 2.6) for x, y in ((-14, 2), (-12, 8), (14, -8), (15, -1))) + line("M-12,4 L12,-4", "#fff4dc", 4.4))), ("", SHELL.replace(T0, "#ffd8c0").replace(T2, "#d0887c")), ("dots", line("M-22,0 q8,-6 16,0 t16,0 t14,-2 M-10,9 q7,-5 14,0 t14,-1", T0, 3))],
    [("a", "".join(oval(x, y, s, s * .8, T0, 2.4) for x, y, s in ((-12, 0, 5), (0, -6, 3.6), (6, 6, 6), (14, -3, 3)))), ("b", "".join(at(x, 3, path("M-2.4,0 V-12 H2.4 V0 Z", "#d8d0ff", 2.4) + cap(0, -10, w, w * .8, ink=A)[1]) for x, w in ((-9, 16), (6, 20)))), ("b", tuft(6, 24, 80, 9)), ("a", f'<ellipse cx="0" cy="0" rx="14" ry="9" fill="none" stroke="{T0}" stroke-width="3"/><ellipse cx="0" cy="0" rx="6" ry="3.6" fill="none" stroke="{T0}" stroke-width="2.6"/>'), ("rock", stones(14)), ("c", line("M0,8 C-14,6 -14,-10 0,-10 C10,-10 10,2 2,2 C-4,2 -4,-4 0,-4", T0, 3))],
    [("c", "".join(path(poly([(x + math.cos(i * 1.047 + .52) * 8, y + math.sin(i * 1.047 + .52) * 6.6) for i in range(6)]), T0 if k % 2 else T1, A) for k, (x, y) in enumerate(((-8, 0), (7, 0), (0, 11), (0, -11))))), ("a", line("M-10,8 C-12,-10 6,-12 4,-2 C3,3 -3,1 -2,-3 M8,9 C8,0 18,-2 16,5", INK, 8) + line("M-10,8 C-12,-10 6,-12 4,-2 C3,3 -3,1 -2,-3 M8,9 C8,0 18,-2 16,5", T0, 4)), ("c", path("M-14,2 C-14,-8 14,-10 16,0 C16,8 -12,10 -14,2 Z", T0, A) + oval(-4, -3, 4, 2, "#fff")), ("a", "".join(oval(x, y, s, s * .7, T1, 2.6) + oval(x, y, s * .5, s * .3, INK) for x, y, s in ((-10, 0, 7), (6, -5, 5), (10, 7, 6)))), ("rock", oval(-6, 0, 11, 8, T0, A) + oval(10, 4, 7, 5, T1, A) + oval(-9, -3, 3, 2, "#fff")), ("b", line("M-20,4 C-10,-8 0,10 8,-2 C12,-8 18,-4 22,-8", T1, 4) + oval(8, -2, 3.4, 3, T0))],
    [("a", shards(21)), ("b", shards(22, 3, 11, 20)), ("foam", star(15, 3, 4, T0, 0, .9)), ("rock", path("M-18,4 L-8,-8 L6,-10 L18,0 L8,9 L-8,10 Z", T1, A) + path("M-18,4 L-8,-8 L-2,2 L-8,10 Z", T0) + path("M6,-10 L18,0 L-2,2 Z", T3)), ("c", line("M-14,4 L-4,-6 M0,8 L10,-6 M12,7 L16,1", T0, 4)), ("a", at(-6, 0, star(9, 4, 3, T0)) + at(9, 4, star(7, 3, 3, T1)))],
    [("rock", NUT + at(18, 6, NUT, 20, .6)), ("c", GEAR), ("shade", line("M-22,6 C-10,-12 0,12 8,0 C14,-8 20,-4 24,-8", INK, 7) + line("M-22,6 C-10,-12 0,12 8,0 C14,-8 20,-4 24,-8", T1, 3)), ("shade", path(box(-19, -10, 38, 20, 3), T1, A) + line("M-12,-5 H12 M-12,0 H12 M-12,5 H12", INK, 2.6)), ("rock", path("M-16,-6 L12,-10 L17,5 L-12,10 Z", T0, A) + oval(-10, 0, 2, 2, INK) + oval(11, -3, 2, 2, INK)), ("foam", oval(0, 0, 17, 8, T1, 0, 'opacity=".5"') + oval(-5, -2, 6, 2, T0, 0, 'opacity=".8"'))],
    [("a", SHELL), ("c", star(16, 7, 5) + oval(-3, 0, 1.6, 1.8, INK) + oval(4, 0, 1.6, 1.8, INK)), ("a", line("M0,8 V-4 L-9,-14 M0,-2 L9,-15 M-4,-8 L-3,-17", INK, 9) + line("M0,8 V-4 L-9,-14 M0,-2 L9,-15 M-4,-8 L-3,-17", T0, 4.4)), ("rock", stones(17)), ("b", tuft(5, 24, 50, 11)), ("foam", "".join(f'<ellipse cx="{x}" cy="{y}" rx="{s}" ry="{s * .8}" fill="none" stroke="{T0}" stroke-width="2.4"/>' for x, y, s in ((-8, 0, 6), (6, -5, 4), (9, 6, 7))))],
    [("b", tuft(6, 22, 66, 13)), ("a", flowers(6)), ("", at(0, 0, path("M-18,6 C-12,-6 6,-14 20,-12 C14,0 0,8 -12,8 Z", "#ffffff", A) + line("M-20,9 L14,-9", "#a8b4d8", 2.4))), ("foam", path("M-20,6 C-22,-3 -12,-7 -7,-3 C-4,-12 10,-11 10,-3 C18,-7 24,3 17,7 Z", T0, 0, more='opacity=".85"')), ("rock", stones(19)), ("c", flowers(5))],
    [("rock", NUT + at(17, 5, NUT, 14, .7)), ("c", GEAR), ("b", line("M-14,6 l5,-10 l5,10 l5,-10 l5,10 l5,-10 l5,10", INK, 7) + line("M-14,6 l5,-10 l5,10 l5,-10 l5,10 l5,-10 l5,10", T0, 3)), ("a", cel("M-12,-6 H12 V8 C8,12 -8,12 -12,8 Z", T0, T1, A, -3, 0) + oval(0, -6, 12, 4.4, T2, A)), ("shade", f'<ellipse cx="0" cy="2" rx="20" ry="13" fill="{T2}" stroke="{INK}" stroke-width="{A}"/><ellipse cx="0" cy="0" rx="10" ry="6" fill="{INK}"/>' + line("M-14,-6 l4,3 M0,-11 v4 M14,-6 l-4,3 M-17,5 l5,-1 M17,5 l-5,-1", INK, 2.6)), ("rock", path("M-18,-4 L4,-11 L18,0 L10,10 L-14,9 Z", T1, A) + bolts([(-10, 0), (8, 0)], 1.8))],
    [("b", tuft(5, 30, 40, 15)), ("foam", "".join(oval(x, y, s, s * .85, T0, 2.4, 'fill-opacity=".45"') for x, y, s in ((-9, 0, 7), (5, -5, 5), (9, 6, 4)))), ("b", path("M0,0 L15,-7 C10,-13 -12,-13 -16,-3 C-18,7 12,12 17,2 Z", T0, A) + at(-4, -2, star(6, 3, 5, "#ffd8f0", 2))), ("other", path(leaf(-12, 5, 26, 8, 62), T0, A) + path(leaf(6, 12, 17, 6, 20), T1, A)), ("shade", line("M-22,6 C-10,-8 -4,8 6,-2 C10,-8 18,0 24,-6 M6,-2 C8,6 14,8 16,12", INK, 8) + line("M-22,6 C-10,-8 -4,8 6,-2 C10,-8 18,0 24,-6 M6,-2 C8,6 14,8 16,12", T1, 3.4)), ("rock", stones(23))],
]


def make(out):
    p = Page(out, "marks", "-40 -40 80 80", .6)
    for land, six in enumerate(MARKS):
        for i, (_, body) in enumerate(six):
            # A soft line, so that the ground stays behind what walks on it.
            p.add(f"m{land}_{i}", body.replace(INK, "#66527c"))
    p.save()


def table():
    return "/// The colours of the small things on the ground: six for each land.\nconst LA_MARK_TINT: [u32; 72] = [" + ", ".join(str(10 if t == "dots" else TINTS.index(t)) for six in MARKS for t, _ in six) + "]\n"
