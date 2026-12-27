"""Helpers for the monsters: shapes, eyes, teeth, and the list of parts that the code moves.

A monster is drawn in one piece, about 120 units high, with its feet at 0, 0, and it looks to the right. Each part has a pivot
at its joint. The same numbers go to data/fo_rig.txt, so that the code puts the parts together and moves them.
"""
import math
from pathlib import Path

from kit import INK, at, box, cel, line, oval, path, ring

ROLE = {n: i for i, n in enumerate(
    "fix leg arm head jaw tail wing sway turn grow glow spin float breath low high eye mouth orbit roll turnq part slide slideq pile mask".split())}
FOES = []
SHARED = []
DARK = "#3a1030"
TONGUE = "#ff6f91"
BONE = ("#fff1cf", "#d9b98a", "#ffffff")
STONE = ("#a9b2c4", "#6d7690", "#e8f0ff")
STEEL = ("#b8c4d6", "#77839c", "#f2f8ff")
RUST = ("#d98a52", "#94503a", "#ffd0a0")
YELLOW = ("#ffc83b", "#d98a1e", "#fff0a8")


class Foe:
    """One monster: `size` is the number of units in the game for one unit of the drawing."""

    def __init__(s, kind, name, size, top, skin, scale=0.62, view=(-170, -230, 340, 280)):
        s.kind, s.name, s.size, s.top, s.skin, s.scale, s.view = kind, name, size, top, skin, scale, view
        s.images, s.bits, s.index = [], [], {}
        # `back`: so many parts at the start of the list are drawn last, over all others.
        s.back = 0
        FOES.append(s)

    def image(s, name, body, x, y):
        s.images.append((f"{s.name}_{name}", body, (x, y)))

    def part(s, name, body, x, y, role="fix", a=0.0, b=0.0, up=None, **more):
        """A new picture with its joint at x, y, and one place for it."""
        s.image(name, body, x, y)
        return s.put(name, role, x, y, a, b, up, **more)

    def put(s, image, role="fix", x=0.0, y=0.0, a=0.0, b=0.0, up=None, sx=1.0, sy=1.0, c=0xFFFFFF, c2=0xFFFFFF, id=None, keep=False):
        n = len(s.bits)
        # `keep`: one sees this part also when the monster hides.
        c2 = 1 if keep else c2
        s.index[id or image] = n
        full = image if image.startswith("fo_") else f"{s.name}_{image}"
        s.bits.append((full, ROLE[role], 99 if up is None else s.index[up], x, y, a, b, sx, sy, c, c2))
        return n

    def glow(s, x, y, r, color, a, up=None, keep=False):
        """Soft light: `a` is how bright it is in rest, and p makes it brighter."""
        k = r / 64
        s.put("fo_light", "glow", x, y, a, 0.0, up, k, k, c=color, keep=keep)

    def eye(s, x, y, r, up=None, pupil=0, tilt=0.0, white=0xFFF8E4, lid=None):
        """An eye that looks, blinks and gets angry. `tilt` turns the lid: a positive number is grumpy."""
        s.put(f"fo_pup{pupil}", "eye", x, y, r, tilt, up, c=white, c2=int((lid or s.skin)[1:], 16))


def num(c):
    return int(c[1:], 16)


# ---------------------------------------------------------------------------------------------- shapes

def smooth(points, closed=True, k=0.5):
    """A soft line through the points. A point with a third number is a corner."""
    p = [(q[0], q[1]) for q in points]
    sharp = [len(q) > 2 for q in points]
    n = len(p)
    out = f"M{p[0][0]:.1f},{p[0][1]:.1f}"
    last = n if closed else n - 1
    for i in range(last):
        a, b = p[i], p[(i + 1) % n]
        z = p[i - 1] if closed or i > 0 else a
        c = p[(i + 2) % n] if closed or i + 2 < n else b
        t1 = (0, 0) if sharp[i] else ((b[0] - z[0]) * k / 3 * 1.0, (b[1] - z[1]) * k / 3 * 1.0)
        t2 = (0, 0) if sharp[(i + 1) % n] else ((c[0] - a[0]) * k / 3, (c[1] - a[1]) * k / 3)
        out += f" C{a[0] + t1[0]:.1f},{a[1] + t1[1]:.1f} {b[0] - t2[0]:.1f},{b[1] - t2[1]:.1f} {b[0]:.1f},{b[1]:.1f}"
    return out + (" Z" if closed else "")


def star(x, y, r, r2, n, turn=0.0, ry=1.0, k=0.0):
    """A shape with n points. With k it is a soft one, such as fur."""
    pts = []
    for i in range(n * 2):
        a = turn + math.pi * i / n
        q = r if i % 2 == 0 else r2
        pts.append((x + math.cos(a) * q, y + math.sin(a) * q * ry))
    if k:
        return smooth(pts, True, k)
    return "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z"


def poly(*pts):
    return "M" + " L".join(f"{a},{b}" for a, b in pts) + " Z"


def shape(d, colors, w=7, inside="", dx=-8, dy=-6):
    """A part with an outline and three tones: base, shade and rim."""
    return cel(d, colors[0], colors[1], w, dx, dy, colors[2], inside)


def shine(x, y, rx, ry, turn=0, o=0.6, color="#fff"):
    return f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{color}" opacity="{o}" transform="translate({x},{y}) rotate({turn})"/>'


def dots(color, *list_, o=1.0):
    """Spots: x, y, rx, and ry if it is not round."""
    return "".join(f'<ellipse cx="{q[0]}" cy="{q[1]}" rx="{q[2]}" ry="{q[3] if len(q) > 3 else q[2]}" fill="{color}" opacity="{o}"/>' for q in list_)


def rivets(color, *list_, r=3.6):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="2.4"/>' for x, y in list_)


def fangs(*list_, color="#fff6dc", w=3.5):
    """Teeth: x, y, width and length. A negative length points up."""
    return "".join(path(f"M{x - b / 2:.1f},{y} L{x:.1f},{y + l} L{x + b / 2:.1f},{y} Z", color, w) for x, y, b, l in list_)


def horn(x, y, long, wide, turn=0, bend=20, colors=BONE, rings=3, w=6, flip=1):
    """A bent horn that starts at x, y and points up."""
    d = f"M{-wide / 2},0 C{-wide / 2 - 2},{-long * .45} {bend * .3 - wide * .3},{-long * .8} {bend},{-long} C{bend * .75 + wide * .25},{-long * .6} {wide / 2 + 3},{-long * .35} {wide / 2},0 Z"
    lines = "".join(line(f"M{-wide / 2 + 1 + i * 1.6},{-long * (.16 + .2 * i)} Q{i * 2},{-long * (.10 + .2 * i)} {wide / 2 + i * .5},{-long * (.2 + .19 * i)}", colors[1], 3) for i in range(rings))
    return at(x, y, shape(d, colors, w, lines, -wide * .16, -2), turn, flip, 1)


def tube(d, colors, wide, w=7):
    """A long thing such as a leg, a tail or a pipe, along a line."""
    return line(d, INK, wide + w * 1.7) + line(d, colors[1], wide) + f'<g transform="translate({-wide * .13:.1f},{-wide * .13:.1f})">{line(d, colors[0], wide * .62)}</g>'


def mouth_hole(d, tongue="", teeth="", w=6):
    from kit import new_id
    c = new_id()
    return f'<clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})"><path d="{d}" fill="{DARK}"/>{tongue}{teeth}</g>' + path(d, "none", w)


def tongue(x, y, rx, ry):
    return oval(x, y, rx, ry, TONGUE) + oval(x - rx * .2, y - ry * .2, rx * .5, ry * .35, "#ff9fb4")


# ---------------------------------------------------------------------------------------------- the files

def eye_svg(x, y, r, tilt, white, skin, pupil):
    k = r / 20
    lid = "" if tilt == 0 else at(x, y, path("M-20,-4 A20,20 0 0,1 20,-4 Z", skin, 5), tilt * 57.3, k)
    return (at(x, y, oval(0, 0, 20, 20, f"#{white:06x}", 6.5), 0, k) + at(x + r * .22, y + r * .05, pupil, 0, k) + lid)


def preview(foe, x, y, scale):
    """The whole monster in rest, to look at."""
    pic = {n: b for n, b, _ in foe.images}
    piv = {n: p for n, _, p in foe.images}
    from foe_shared import PUPILS
    out = ""
    for full, role, up, px, py, a, b, sx, sy, c, c2 in (foe.bits[:foe.back - 1:-1] + foe.bits[:foe.back] if foe.back else foe.bits):
        if role == ROLE["eye"]:
            out += eye_svg(px, py, a, b, c, f"#{c2:06x}", PUPILS[int(full[6:])])
        elif full in pic and role not in (ROLE["glow"], ROLE["high"], ROLE["pile"]):
            q = piv[full]
            op = ' opacity=".35"' if role == ROLE["grow"] else ""
            out += f'<g transform="translate({px},{py}) scale({sx},{sy}) translate({-q[0]},{-q[1]})"{op}>{pic[full]}</g>'
    return at(x, y, out, 0, scale)


def save(out, rig, low=0, high=47):
    """Write the pictures and the joints of the kinds from `low` to `high`. The shared pictures are with the first ones."""
    from kit import part
    names = []
    own = [f for f in FOES if low <= f.kind <= high]
    for f in own + (SHARED if low == 0 else []):
        # A part can be drawn away from its place, so the picture has room on all sides. The sheet cuts the empty room away.
        v = (-320, -360, 660, 600) if 48 <= getattr(f, "kind", 99) <= 60 else (-240, -260, 480, 380)
        body = "".join(part(n, b, f"{p[0]},{p[1]}") for n, b, p in f.images)
        (Path(out) / f"{f.name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{v[0]} {v[1]} {v[2]} {v[3]}" data-scale="{round(f.size * 1.06, 3) if getattr(f, "kind", 99) < 48 else f.scale}">{body}</svg>')
    for f in sorted(own, key=lambda q: q.kind):
        names.append(f"foe {f.kind} {f.size} {f.top[0]} {f.top[1]} {num(f.skin)} {int(f.back)}")
        for b in f.bits:
            names.append(" ".join(f"{q:g}" if isinstance(q, float) else str(q) for q in b))
    Path(rig).write_text("\n".join(names) + "\n")
