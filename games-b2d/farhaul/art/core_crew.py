"""The four haulers and the robot Button, in parts. They look to the right, and the point between the feet is 0, 0."""
from kit import INK, Page, at, box, cel, line, oval, path, ring

RIM = "#fff3d6"
# suit, shade, second colour, its shade
SUITS = {
    "juno": ("#ff8a3d", "#c4502c", "#fff0d8", "#d3b79c"),
    "moss": ("#4fb477", "#2a7a62", "#ffe08a", "#cf9d45"),
    "pip": ("#5b8def", "#3556b5", "#f4f0ff", "#b4b0d9"),
    "bolt": ("#e0557f", "#9c2f62", "#d8f4ff", "#93b7d6"),
}


def eye(x, y, rx, ry, look=(3, 1)):
    return (oval(x, y, rx, ry, "#fff", 5) + oval(x + look[0], y + look[1], rx * .5, ry * .56, INK)
            + oval(x + look[0] - rx * .16, y + look[1] - ry * .24, rx * .2, rx * .2, "#fff"))


def cheek(x, y, c="#ff8f86"):
    return oval(x, y, 9, 6, c, 0, 'opacity=".55"')


def head_juno():
    hair = "#4a2b3f", "#2c1830"
    curls = "M-50,-34 C-72,-40 -74,-70 -54,-78 C-58,-104 -28,-118 -12,-106 C2,-122 36,-116 40,-98 C62,-94 64,-66 50,-56 C40,-74 20,-78 0,-74 C-20,-72 -34,-62 -36,-46 C-34,-34 -40,-28 -50,-34 Z"
    back = cel("M-52,-22 C-76,-34 -74,-74 -54,-82 C-54,-108 -22,-116 0,-108 C30,-118 58,-96 54,-70 C62,-40 48,-14 24,-10 C-4,0 -36,-4 -52,-22 Z", *hair, 7, -7, -5, "#7a4a63")
    face = cel("M-40,-40 C-42,-72 -14,-82 10,-80 C40,-78 54,-58 50,-34 C46,-8 26,2 4,2 C-22,2 -38,-12 -40,-40 Z", "#b8754a", "#8a4f38", 7, -7, -5, "#f0b080")
    f = (eye(4, -36, 11, 14) + eye(36, -36, 9, 13) + line("M-8,-58 C-2,-63 8,-63 14,-59 M30,-60 C36,-63 42,-62 46,-58", INK, 5) + path("M10,-14 C20,-8 32,-9 40,-16 C36,-2 18,2 10,-14 Z", "#fff", 5)
         + cheek(-6, -20) + "".join(oval(x, y, 2, 2, "#7a4028") for x, y in ((-2, -21), (6, -19), (40, -22), (34, -18))) + line("M22,-28 C26,-26 27,-23 24,-21", "#7a4028", 4))
    goggles = (line("M-52,-76 C-20,-94 24,-94 52,-74", "#6b4636", 11) + oval(8, -88, 17, 14, "#ffc83b", 6) + oval(8, -88, 10, 8, "#7fe3ff", 4) + oval(40, -82, 14, 13, "#ffc83b", 6) + oval(40, -82, 8, 7, "#7fe3ff", 4) + oval(4, -91, 3, 2, "#fff"))
    front = back + face + path(curls, hair[0], 7) + line("M-30,-96 C-22,-102 -14,-100 -10,-94 M-56,-66 C-60,-58 -58,-50 -52,-46", "#7a4a63", 4.5) + f + goggles
    behind = back + line("M-30,-90 C-20,-80 -26,-66 -36,-60 M10,-96 C22,-84 14,-66 4,-60 M34,-70 C42,-58 34,-40 22,-36 M-24,-38 C-14,-30 -4,-32 2,-40", "#7a4a63", 5)
    return front, behind


def head_moss():
    c = "#8fd96f", "#4f9a4f", 7, -7, -5, "#dcffb0"
    skull = "M-52,-34 C-56,-66 -34,-84 2,-84 C40,-84 60,-66 58,-36 C56,-8 32,2 4,2 C-26,2 -48,-8 -52,-34 Z"
    domes = cel(ring(-20, -84, 25, 24), *c) + cel(ring(32, -84, 24, 24), *c)
    front = (domes + cel(skull, *c) + path("M-39,-78 C-20,-70 10,-70 28,-78", "none", 0) + path("M-42,-74 L52,-74 L46,-62 L-36,-62 Z", "#8fd96f")
             + eye(-16, -86, 16, 17, (5, 2)) + eye(34, -86, 15, 17, (4, 2)) + line("M-34,-34 C-14,-14 30,-14 50,-36", INK, 6) + line("M-38,-38 L-32,-30 M54,-40 L48,-32", INK, 5)
             + oval(18, -44, 2.6, 3.4, INK) + oval(28, -44, 2.6, 3.4, INK) + cheek(-30, -44, "#ffb05c") + cheek(48, -46, "#ffb05c")
             + "".join(oval(x, y, r, r * .8, "#5fae52") for x, y, r in ((-6, -58, 5), (-38, -18, 6), (-24, -8, 4), (44, -14, 5), (6, -62, 3))) + path("M8,-20 C16,-16 26,-16 32,-20 C32,-8 12,-6 8,-20 Z", "#ff7f8f", 4.5))
    behind = domes + cel(skull, *c) + "".join(oval(x, y, r, r * .8, "#5fae52") for x, y, r in ((-20, -50, 9), (14, -62, 7), (24, -30, 11), (-8, -24, 6), (-34, -26, 5)))
    return front, behind


def head_pip():
    skin = "#ffd2a6", "#e09a78", 7, -7, -5, "#fff0d6"
    cap = "#8a5a3c", "#5f3823", 7, -7, -5, "#d99a68"
    face = cel("M-40,-40 C-42,-72 -14,-82 10,-80 C40,-78 54,-58 50,-34 C46,-8 26,2 4,2 C-22,2 -38,-12 -40,-40 Z", *skin)
    f = (eye(6, -38, 11, 13) + eye(37, -38, 9, 12) + line("M-4,-56 C2,-60 10,-59 15,-56 M32,-57 C37,-60 42,-59 46,-55", "#a8562f", 6) + path("M8,-18 C18,-14 34,-14 42,-20 C40,-2 14,2 8,-18 Z", "#8a2f3f", 5) + path("M14,-16 H22 V-10 H14 Z M28,-16 H36 L35,-10 H28 Z", "#fff", 2)
         + cheek(-6, -20) + oval(25, -28, 5, 4, "#f0a884", 4))
    hat = cel("M-50,-52 C-60,-98 -26,-116 6,-116 C42,-116 64,-94 56,-60 C30,-70 -20,-70 -50,-52 Z", *cap)
    flaps = cel("M-52,-62 C-62,-40 -60,-16 -46,-4 C-34,-10 -30,-30 -34,-56 Z", *cap)
    fur = path("M-54,-56 C-24,-74 30,-76 60,-62 C62,-54 60,-50 56,-48 C30,-60 -22,-58 -46,-42 C-54,-44 -58,-50 -54,-56 Z", "#fff0d8", 6)
    front = face + f + hat + flaps + fur + oval(8, -92, 10, 10, "#ffc83b", 5) + path("M8,-99 L10,-94 L15,-94 L11,-90 L13,-85 L8,-88 L3,-85 L5,-90 L1,-94 L6,-94 Z", "#fff3c0")
    behind = cel("M-50,-30 C-62,-98 -26,-116 6,-116 C42,-116 66,-94 56,-30 C50,-6 -40,-6 -50,-30 Z", *cap) + line("M4,-112 V-14", "#5f3823", 5) + path("M-50,-34 C-20,-20 30,-20 56,-34 L54,-22 C28,-8 -20,-8 -48,-22 Z", "#fff0d8", 6)
    return front, behind


def head_bolt():
    fur = "#ffa0b8", "#cf5f8c", 7, -7, -5, "#ffe0ea"
    ears = (cel("M-44,-60 L-56,-122 C-36,-116 -18,-104 -8,-84 Z", *fur) + path("M-42,-74 L-46,-104 C-36,-100 -28,-92 -22,-84 Z", "#7a2f5b") + cel("M26,-82 C34,-104 48,-116 66,-122 L58,-60 Z", *fur) + path("M40,-82 C46,-94 52,-100 58,-104 L54,-72 Z", "#7a2f5b"))
    skull = cel("M-48,-38 C-52,-74 -22,-88 8,-88 C42,-88 62,-70 58,-38 C54,-8 32,2 4,2 C-24,2 -46,-10 -48,-38 Z", *fur)
    f = (path("M0,-26 C-4,-6 14,2 28,0 C46,0 56,-12 50,-28 C40,-34 10,-36 0,-26 Z", "#fff3ec") + eye(2, -44, 12, 14) + eye(40, -44, 10, 14) + path("M18,-28 H34 C34,-20 28,-18 26,-17 C24,-18 18,-20 18,-28 Z", "#7a2f5b", 4) + line("M26,-17 V-12 M12,-12 C18,-6 24,-8 26,-12 C30,-8 36,-6 42,-12", INK, 4.5)
         + line("M-10,-22 L-34,-26 M-10,-15 L-32,-12 M54,-22 L74,-28 M54,-15 L74,-14", INK, 3.5) + path("M0,-84 L8,-64 L14,-84 Z M-18,-80 L-8,-66 L-6,-84 Z M24,-84 L24,-66 L34,-80 Z", "#cf5f8c") + cheek(-14, -30, "#ff6f8f"))
    front = ears + skull + f
    behind = ears + skull + path("M0,-88 L8,-50 L14,-88 Z M-24,-82 L-12,-54 L-8,-86 Z M28,-86 L26,-54 L42,-78 Z", "#cf5f8c")
    return front, behind


# The eyes of each one: x, y, how wide, how high. And the colour of the lids.
EYES = {"juno": ("#a5653f", (4, -36, 11, 14), (36, -36, 9, 13)), "moss": ("#6fc05c", (-16, -86, 16, 17), (34, -86, 15, 17)),
        "pip": ("#f2b98c", (6, -38, 11, 13), (37, -38, 9, 12)), "bolt": ("#f083a4", (2, -44, 12, 14), (40, -44, 10, 14))}


def suit(p, n, c, s, c2, s2):
    torso = "M-36,4 C-46,-22 -46,-52 -30,-64 C-12,-72 16,-72 32,-64 C48,-52 48,-22 38,4 C16,12 -14,12 -36,4 Z"
    plate = "M-20,-60 C-6,-66 22,-66 34,-58 C42,-44 42,-30 34,-20 C18,-14 -4,-14 -16,-20 C-26,-34 -26,-48 -20,-60 Z"
    belt = path("M-40,-12 C-14,-4 18,-4 42,-12 L39,3 C14,11 -14,11 -37,3 Z", "#4a3a4f", 6)
    p.add(f"{n}_body", cel(torso, c, s, 8, -8, -5, RIM)
          + cel(plate, c2, s2, 6, -6, -4, "#fff", path("M-24,-34 L44,-46 L44,-37 L-24,-25 Z", c))
          + oval(24, -50, 9, 9, "#7fe3ff", 5) + oval(22, -52, 3.4, 3.4, "#fff") + "".join(oval(x, y, 2.6, 2.6, INK) for x, y in ((-14, -54), (-12, -24), (32, -26))) + belt
          + path(box(-6, -14, 22, 19, 4), "#ffc83b", 5) + path(box(-32, -11, 17, 17, 4), s2, 5) + path(box(24, -11, 15, 16, 4), s2, 5)
          + path("M-26,-68 C-12,-60 18,-60 32,-67 L29,-54 C14,-49 -10,-49 -23,-55 Z", "#8f9bb8", 6))
    p.add(f"{n}_body2", cel(torso, c, s, 8, -8, -5, RIM) + belt)
    # The backpack with the air tanks, for the side and for the back.
    p.add(f"{n}_pack", cel(box(-26, -66, 32, 62, 10), "#8f9bb8", "#5a6484", 7, -5, -4, "#dfe8ff") + path(box(-24, -50, 30, 10, 0), c) + cel(box(-34, -58, 18, 44, 8), c2, s2, 6, -4, -3, "#fff") + line("M-25,-60 V-70", INK, 7) + line("M-25,-60 V-69", "#ffc83b", 3))
    p.add(f"{n}_pack2", cel(box(-32, -70, 64, 64, 12), "#8f9bb8", "#5a6484", 8, -7, -5, "#dfe8ff") + cel(box(-26, -62, 22, 46, 9), c2, s2, 6, -4, -3, "#fff") + cel(box(4, -62, 22, 46, 9), c2, s2, 6, -4, -3, "#fff")
          + path("M-26,-44 H-4 V-35 H-26 Z M4,-44 H26 V-35 H4 Z", c) + oval(0, -12, 6, 6, "#ff6b6b", 4))
    p.add(f"{n}_leg", cel("M-15,-6 C-16,6 -16,18 -17,28 L15,28 C14,16 14,4 13,-6 Z", c, s, 7, -5, 0) + path(box(-13, 4, 25, 13, 5), c2, 5)
          + cel("M-19,24 C-20,34 -20,42 -20,46 H24 C26,36 20,29 14,28 L13,22 H-17 Z", "#6b7391", "#434a68", 7, -4, -3, "#c8d4f4") + line("M-19,45 H24", "#2f3450", 6))
    # The arm hangs from the shoulder, and the shoulder plate lies over it.
    p.add(f"{n}_arm", cel("M-11,-4 C-14,12 -13,26 -10,38 L10,38 C13,24 13,10 11,-4 Z", c, s, 7, -4, 0) + path(box(-13, 22, 26, 9, 4), c2, 5) + cel("M-13,34 C-17,46 -12,58 1,58 C14,58 17,46 12,34 Z", "#6b7391", "#434a68", 7, -4, -3, "#c8d4f4") + line("M4,46 C8,46 11,43 11,39", INK, 4))
    p.add(f"{n}_pad", cel("M-24,8 C-28,-16 -12,-28 4,-26 C20,-26 28,-10 24,10 C8,2 -8,2 -24,8 Z", c2, s2, 7, -6, -4, "#fff", path("M-30,-2 C-10,-10 12,-10 30,-1 L30,7 C10,-2 -10,-2 -30,7 Z", c)) + oval(-12, -10, 2.6, 2.6, INK) + oval(12, -10, 2.6, 2.6, INK))
    p.add(f"{n}_glove", cel("M-13,-10 C-4,-16 12,-14 15,-4 C18,8 10,16 -2,15 C-14,14 -18,0 -13,-10 Z", "#6b7391", "#434a68", 6.5, -4, -3, "#c8d4f4") + line("M4,-2 C8,-1 12,-2 14,-4 M4,5 C8,6 11,5 14,3", INK, 3.5))


def make(out):
    p = Page(out, "crew", "-240 -260 480 420", 0.62)
    for n, draw in (("juno", head_juno), ("moss", head_moss), ("pip", head_pip), ("bolt", head_bolt)):
        front, behind = draw()
        p.add(f"{n}_head", front)
        p.add(f"{n}_head2", behind)
        lid, *two = EYES[n]
        p.add(f"{n}_lids", "".join(oval(x, y, w, h, lid, 5) + line(f"M{x - w + 1},{y + 3} C{x - w * .4},{y + h * .7} {x + w * .4},{y + h * .7} {x + w - 1},{y + 3}", INK, 4.5) for x, y, w, h in two))
        c, s, c2, s2 = SUITS[n]
        suit(p, n, c, s, c2, s2)
        # The ring of the helmet and its small lamp.
        p.add(f"{n}_ring", cel("M-48,-2 C-30,-14 38,-14 56,-2 C58,10 50,18 40,20 C14,28 -14,28 -34,20 C-46,16 -52,8 -48,-2 Z", c2, s2, 7, -5, -4, "#fff", path("M-60,8 H70 V13 H-60 Z", c)) + cel(box(-62, -76, 18, 42, 7), "#8f9bb8", "#5a6484", 6, -4, -3, "#dfe8ff") + oval(-53, -62, 4.5, 5.4, "#ff6b6b", 3))
    glass = ring(4, -52, 76, 72)
    p.add("glass", f'<path d="{glass}" fill="#bff0ff" fill-opacity=".16"/>' + path(glass, "none", 9) + path(glass, "none", 3.6, "#d8f6ff")
          + '<path d="M-52,-62 C-48,-92 -30,-110 -6,-116" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".85"/><path d="M-56,-42 L-56,-38" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".7"/><path d="M52,-16 C62,-30 68,-46 66,-64" fill="none" stroke="#9fe0ff" stroke-width="7" stroke-linecap="round" opacity=".5"/>')
    # The drill: the grip is at 0, 0.
    p.add("drill", cel(box(-16, -17, 52, 32, 10), "#ffc83b", "#c07a1e", 7, -5, -4, "#fff3b0", path("M0,-20 L12,-20 L-4,18 L-16,18 Z M24,-20 L36,-20 L20,18 L8,18 Z", INK)) + path(box(-12, 10, 15, 19, 5), "#4a3a4f", 6) + path(box(34, -13, 12, 24, 4), "#8f9bb8", 6)
          + cel("M46,-15 L92,-2 L46,13 Z", "#c9d4ee", "#7f8bb0", 7, -2, -4, "#fff") + line("M56,-12 L58,10 M68,-9 L70,6 M79,-5 L80,3", "#5a6484", 5))
    p.save()

    r = Page(out, "button", "-120 -140 240 240", 0.8)
    shell = "M-42,-4 C-44,-34 -22,-48 0,-48 C24,-48 46,-34 44,-4 C42,26 24,40 0,40 C-24,40 -42,26 -42,-4 Z"
    r.add("bot_body", line("M0,-46 V-66", INK, 9) + line("M0,-46 V-64", "#8f9bb8", 4) + oval(0, -70, 9, 9, "#ff6b6b", 5) + oval(-2, -73, 3, 3, "#fff")
          + cel(shell, "#5ce1ff", "#2a8fc9", 8, -8, -6, "#e0fbff") + path("M-40,10 C-20,20 22,20 42,10 C36,32 22,40 0,40 C-22,40 -36,32 -40,10 Z", "#f4f0ff", 6) + oval(-30, -24, 3, 3, INK) + oval(34, -20, 3, 3, INK) + path(box(-10, 20, 20, 9, 4), "#ffc83b", 4))
    r.add("bot_face", path("M-24,-22 C-22,-36 34,-36 36,-20 C38,-4 30,4 6,4 C-18,4 -26,-6 -24,-22 Z", "#1f2a52", 6))
    r.add("bot_eye", oval(0, 0, 6.5, 9, "#8dfcff") + oval(-1.6, -3, 2, 2.6, "#fff"))
    r.add("bot_happy", line("M-7,3 C-4,-6 4,-6 7,3", "#8dfcff", 5))
    r.add("bot_arm", line("M0,0 C-6,8 -4,16 2,20", INK, 11) + line("M0,0 C-6,8 -4,16 2,20", "#8f9bb8", 5) + path("M-6,18 C-10,28 -2,32 2,28 C6,34 14,28 10,18 Z", "#ffc83b", 5))
    r.add("bot_jet", path("M-16,0 H16 L11,12 H-11 Z", "#5a6484", 6))
    r.save()
