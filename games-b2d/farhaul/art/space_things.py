"""Stones, treasures, shots, and all who fly by: the taxi, the trader, the customs robot, the singing stone and others."""
from space_kit import *
from space_raider import SKIN, SKIN2, STEEL, STEEL2, GOLD, GOLD2, RED, RED2, engine, grump


def rock(seed, r, n=11, wild=.14):
    d = random.Random(seed)
    pts = [(r * (1 + d.uniform(-wild, wild)) * math.cos(i / n * math.tau), r * .9 * (1 + d.uniform(-wild, wild)) * math.sin(i / n * math.tau)) for i in range(n)]
    out = poly(pts)
    holes = ""
    for _ in range(5):
        a, f, k = d.uniform(0, math.tau), d.uniform(.1, .62), d.uniform(.1, .2)
        x, y = r * f * math.cos(a), r * f * math.sin(a)
        holes += oval(round(x, 1), round(y, 1), round(r * k, 1), round(r * k * .82, 1), "#8f8aa3") + oval(round(x + r * .02, 1), round(y + r * .035, 1), round(r * k * .86, 1), round(r * k * .66, 1), "#aba6bd")
    cracks = "".join(line(f"M{x:.0f},{y:.0f} l{d.uniform(-14, 14):.0f},{d.uniform(6, 18):.0f} l{d.uniform(-14, 14):.0f},{d.uniform(2, 14):.0f}", "#8f8aa3", 3.5) for x, y in [(d.uniform(-.5, .5) * r, d.uniform(-.6, .3) * r) for _ in range(3)])
    light = line("M" + " L".join(f"{x * .86:.1f},{y * .86:.1f}" for x, y in pts[6:9]), "#ffffff", 6, 'opacity=".9"')
    return cel(out, "#dcd8e8", "#8f88a6", 7, -r * .12, -r * .12, None, holes + cracks + light)


def crystal(k=1.0):
    return at(0, 0, path("M-16,10 L-22,-14 L-12,-26 L-4,-12 L0,10 Z M4,10 L0,-24 L10,-42 L20,-22 L16,10 Z M14,10 L22,-10 L30,-14 L30,2 L24,12 Z", "#ffffff", 5) + path("M10,-42 L20,-22 L16,10 L10,10 Z M-12,-26 L-4,-12 L0,10 L-8,10 Z M30,-14 L30,2 L24,12 L20,10 Z", "#a9b4d0") + path("M-16,10 L-22,-14 L-12,-26 L-4,-12 L0,10 Z M4,10 L0,-24 L10,-42 L20,-22 L16,10 Z M14,10 L22,-10 L30,-14 L30,2 L24,12 Z", "none", 5), 0, k)


def window(x, y, r=9):
    return oval(x, y, r, r, "#9be8ff", 4) + oval(round(x - r * .3, 1), round(y - r * .35, 1), round(r * .3, 1), round(r * .3, 1), "#fff")


def small(p):
    for k, seed in enumerate((4, 9, 17, 26)):
        p.add(f"rock{k}", rock(seed, 74), "0,0")
    p.add("crystal", crystal(1.25), "0,8")
    p.add("face_sing", eye(-20, -12, 13, (2, 2), None, 5) + eye(20, -12, 13, (2, 2), None, 5) + line("M-34,-34 C-26,-40 -16,-38 -12,-34 M12,-34 C16,-38 26,-40 34,-34", INK, 5) + path("M-13,14 C-14,4 14,4 13,14 C14,34 -14,34 -13,14 Z", "#5e1a34", 5) + path("M-8,24 C-6,18 6,18 8,24 C6,30 -6,30 -8,24 Z", "#ff8fa3"), "0,0")
    # Treasures and what one can catch.
    p.add("chest", cel(box(-34, -10, 68, 36, 5), "#c98e60", "#7a4a34", 6, -4, -5) + cel("M-36,-8 C-38,-36 -22,-40 0,-40 C22,-40 38,-36 36,-8 Z", "#d99a5c", "#94582f", 6, -4, -5) + path("M-22,-38 V26 H-12 V-39 Z M12,-39 V26 H22 V-38 Z", GOLD, 4) + path(box(-9, -16, 18, 20, 4), GOLD, 5) + oval(0, -7, 3, 4, INK), "0,0")
    p.add("chest_open", cel("M-34,-14 C-40,-50 -20,-56 0,-56 C20,-56 40,-50 34,-14 Z", "#94582f", "#5e3a24", 6, -4, -5) + path("M-28,-10 C-20,-28 -8,-20 0,-28 C10,-20 20,-26 28,-10 Z", GOLD, 5) + "".join(oval(x, y, 7, 6, "#ffe08a", 3) for x, y in ((-16, -14), (0, -18), (15, -14))) + cel(box(-34, -10, 68, 36, 5), "#c98e60", "#7a4a34", 6, -4, -5) + path("M-22,-10 V26 H-12 V-10 Z M12,-10 V26 H22 V-10 Z", GOLD, 4), "0,0")
    p.add("parcel", cel(box(-26, -22, 52, 44, 4), "#e8b45c", "#a86a2c", 6, -4, -4) + path("M-5,-22 H5 V22 H-5 Z M-26,-5 H26 V5 H-26 Z", RED, 3) + path("M0,-22 C-20,-44 -28,-24 0,-22 C28,-24 20,-44 0,-22 Z", RED, 4) + path(box(8, 8, 14, 9, 1), "#fff", 2.5), "0,0")
    p.add("scrap", path("M-14,-8 L-2,-16 L12,-10 L16,2 L6,14 L-10,12 Z", "#9fb0c9", 5) + path("M-2,-16 L12,-10 L16,2 L4,-2 Z", "#d6dfee", 3) + oval(-3, 3, 4, 4, INK), "0,0")
    p.add("wrench", at(0, 0, path("M-6,-4 C-18,-6 -24,-18 -18,-26 L-10,-18 L-2,-24 L-6,-34 C6,-34 12,-22 8,-12 L20,20 C24,30 12,36 7,27 Z", "#6fd98a", 5.5), 0, .9), "0,0")
    p.add("bubble", path(ring(0, 0, 40), "#bff3ff", 0, more='opacity=".35"') + path(ring(0, 0, 40), "none", 4, "#ffffff", 'opacity=".9"') + shine("M-28,-10 C-26,-22 -16,-30 -6,-31", 6) + oval(18, 18, 4, 4, "#fff") + grump(0, 8, .8, "pot") + line("M20,14 L30,-12", INK, 5) + path("M30,-14 L46,-10 L42,2 L27,-4 Z", "#fff", 3.5), "0,0")
    spikes = "".join(at(0, 0, cel(box(24, -6, 16, 12, 3), STEEL, STEEL2, 4, -1, -3), a) for a in range(0, 360, 45))
    p.add("mine", spikes + cel(ring(0, 0, 30), "#4a4270", "#2a2446", 6, -5, -5, "#9c8cff") + eye(-10, -5, 8, (1, 1), ("#4a4270", .3), 3.5) + eye(10, -5, 8, (0, 1), ("#4a4270", -.3), 3.5) + path("M-10,12 C-4,7 4,7 10,12", "none", 5) + shine("M-20,-12 C-17,-18 -12,-21 -8,-22", 4), "0,0")
    p.add("egg", cel("M-14,4 C-14,-12 -6,-20 0,-20 C6,-20 14,-12 14,4 C14,14 8,18 0,18 C-8,18 -14,14 -14,4 Z", "#fff6e0", "#d9b98a", 4.5, -3, -3) + oval(-4, 4, 2.5, 3, "#e0703f") + oval(6, -4, 2.5, 3, "#e0703f") + oval(3, 9, 2, 2.4, "#e0703f"), "0,0")
    # Shots. All look to the right.
    p.add("s_pea", path("M-26,0 C-14,-8 -2,-9 4,-9 C12,-9 16,-4 16,0 C16,4 12,9 4,9 C-2,9 -14,8 -26,0 Z", "#ffe08a") + oval(4, 0, 9, 6, "#ffffff"), "0,0")
    p.add("s_rocket", path("M-18,0 L-30,-9 L-24,0 L-30,9 Z", "#ff9a4a", 3) + cel("M-18,-7 H6 C14,-7 20,-3 22,0 C20,3 14,7 6,7 H-18 Z", "#ff6b6b", "#9c2f4f", 4, -1, -3) + path("M-18,-7 L-24,-13 L-10,-7 Z M-18,7 L-24,13 L-10,7 Z", "#fff", 3), "0,0")
    p.add("s_soap", path(ring(0, 0, 20), "#c8f4ff", 0, more='opacity=".5"') + path(ring(0, 0, 20), "none", 4, "#ffffff") + shine("M-13,-5 C-12,-11 -8,-14 -3,-15", 4) + oval(8, 8, 3, 3, "#ffb0d9"), "0,0")
    p.add("s_drop", path("M-22,0 C-10,-4 -4,-12 6,-12 C14,-12 18,-6 18,0 C18,6 14,12 6,12 C-4,12 -10,4 -22,0 Z", "#ff8a3d", 4) + oval(6, -2, 6, 5, "#ffe08a"), "0,0")
    p.add("s_toast", cel("M-16,20 V-10 C-26,-14 -22,-28 -10,-26 H12 C24,-28 28,-14 18,-10 V20 Z", "#f0c078", "#b8743a", 5, -3, -3) + path("M-9,13 V-10 C-13,-16 -6,-19 -2,-18 H6 C12,-18 14,-14 11,-9 V13 Z", "#ffe2ac") + eye(-3, -4, 4, (1, 0), None, 2.5) + eye(8, -4, 4, (1, 0), None, 2.5), "0,0")
    p.add("s_coal", cel(poly([(-16, -6), (-4, -16), (12, -12), (17, 2), (8, 15), (-10, 13)]), "#ff7a3d", "#8a2a2e", 5, -4, -4) + path("M-4,-6 L6,-8 L8,2 L-2,5 Z", "#ffe08a"), "0,0")
    p.add("s_ice", cel(box(-15, -15, 30, 30, 7), "#d8f8ff", "#6fb8e0", 5, -4, -4) + shine("M-8,-7 H2", 3.5), "0,0")
    p.add("s_note", path("M-4,-20 L16,-25 V8 a9,8 0 1,1 -7,-8 V-12 L3,-9 V14 a9,8 0 1,1 -7,-8 Z", "#9c6aff", 4.5), "0,0")
    p.add("s_dumpling", cel(ring(0, 0, 18, 16), "#fff0d0", "#d9a86a", 5, -4, -4) + "".join(line(f"M{x},-10 L{x * .4},-3", "#d9a86a", 3) for x in (-9, 0, 9)), "0,0")
    p.add("s_ball", glow(0, 0, 44, "#c9b8ff", .9) + path(star(0, 0, 30, 15, 6), "#e8dcff", 4.5) + oval(0, 0, 11, 11, "#ffffff"), "0,0")
    # What flies when something breaks.
    p.add("boom", path(star(0, 0, 60, 34, 9), "#ffffff", 7), "0,0")
    p.add("puff", path(blob(6, 40, 8, .12), "#ffffff") + path("M-30,14 C-12,30 24,28 36,2 C40,24 20,40 0,40 C-18,40 -30,28 -30,14 Z", "#d3cce4", 0, more='opacity=".8"'), "0,0")
    p.add("spark", path(star(0, 0, 26, 6, 4), "#ffffff"), "0,0")
    p.add("shard", path("M-14,-3 L6,-10 L15,2 L-4,9 Z", "#ffffff", 4), "0,0")
    p.add("flame2", path("M0,-14 C-20,-16 -44,-8 -74,0 C-44,8 -20,16 0,14 C8,8 8,-8 0,-14 Z", "#3f8fff") + path("M0,-9 C-14,-10 -32,-5 -50,0 C-32,5 -14,10 0,9 C5,5 5,-5 0,-9 Z", "#7fe0ff") + path("M0,-5 C-8,-5 -18,-3 -28,0 C-18,3 -8,5 0,5 C3,3 3,-3 0,-5 Z", "#ffffff"), "0,0")
    p.add("flame", path("M0,-14 C-20,-16 -44,-8 -74,0 C-44,8 -20,16 0,14 C8,8 8,-8 0,-14 Z", "#ff7a2d") + path("M0,-9 C-14,-10 -32,-5 -50,0 C-32,5 -14,10 0,9 C5,5 5,-5 0,-9 Z", "#ffc83b") + path("M0,-5 C-8,-5 -18,-3 -28,0 C-18,3 -8,5 0,5 C3,3 3,-3 0,-5 Z", "#fff6d0"), "0,0")


def crafts(p):
    """Those who fly by. They look to the right."""
    taxi = "M-70,-6 C-70,-26 -58,-32 -40,-34 C-26,-52 16,-54 32,-34 C60,-32 76,-22 78,0 C78,14 70,20 56,20 H-54 C-66,20 -70,10 -70,-6 Z"
    p.add("taxi", engine(-78, -2, .9) + cel(taxi, GOLD, GOLD2, 7, -5, -6, "#fff3b0") + "".join(path(box(x, 4 if k % 2 else -4, 9, 8), INK) for k, x in enumerate(range(-58, 60, 9))) + path("M-30,-32 C-20,-44 10,-46 24,-32 L20,-16 H-28 Z", "#9be8ff", 5) + line("M-2,-41 V-16", INK, 5) + oval(8, -22, 9, 9, "#8fd96f", 4) + oval(11, -24, 3, 3.6, INK) + cel(box(-14, -58, 28, 12, 3), "#ffffff", "#c9c3e0", 4) + path(star(0, -52, 5, 2, 5), RED) + lamp(74, 4, 6, "#fff3b0", 4), "0,0")
    p.add("trader", engine(-104, 6, 1.2) + cel("M-96,-20 H84 C104,-18 112,0 108,16 C100,36 80,42 40,42 H-60 C-86,42 -100,20 -96,-20 Z", "#8a5fc4", "#4f2f86", 7.5, -6, -7, "#e0c8ff") + "".join(path(f"M{-88 + k * 24},-52 h24 v26 c0,14 -24,14 -24,0 Z", "#ff8fa3" if k % 2 == 0 else "#fff6e6", 5) for k in range(6)) + path(box(-94, -62, 156, 14, 5), "#c98e60", 5.5) + "".join(oval(x, 4, 11, 11, c, 4) for x, c in ((-66, "#6fd98a"), (-38, "#ffc83b"), (-10, "#ff8a5c"))) + window(74, 2, 14) + oval(76, 4, 7, 7, "#8fd96f", 3) + line("M20,-62 V-92", INK, 7) + path("M20,-92 L56,-84 L20,-74 Z", GOLD, 5) + shine("M-80,26 H20", 4, .4), "0,0")
    p.add("customs", cel(ring(0, 0, 50, 46), "#e6ebf7", "#8a93b0", 7.5, -7, -7, "#fff") + path("M-46,-14 C-20,-24 20,-24 48,-14 V10 C20,20 -20,20 -46,10 Z", "#2a2446", 6) + oval(-12, -2, 10, 10, "#74f2d6") + oval(20, -2, 10, 10, "#74f2d6") + oval(-9, -4, 3.5, 3.5, "#fff") + oval(23, -4, 3.5, 3.5, "#fff") + cel("M-34,-38 C-32,-62 34,-62 38,-38 Z", "#3f63c9", "#26388a", 6, -4, -4) + path("M-42,-38 H52 C58,-38 58,-30 50,-30 H-42 Z", "#26388a", 5) + path(star(2, -49, 8, 4, 5), GOLD, 3) + path(box(-14, 24, 32, 10, 3), RED, 4) + line("M-50,6 L-74,20 M50,6 L74,20", INK, 11) + line("M-50,6 L-74,20 M50,6 L74,20", STEEL, 4.5) + cel(ring(-78, 22, 10), GOLD, GOLD2, 5, -2, -2) + path(box(66, 6, 22, 28, 3), "#fff6e6", 4.5) + line("M71,14 H83 M71,21 H83 M71,28 H78", INK, 2.5), "0,0")
    p.add("lostship", engine(-62, 0, 1) + cel("M-58,-26 H20 C54,-24 70,-10 72,2 C70,16 54,28 20,28 H-58 C-66,14 -66,-12 -58,-26 Z", "#7fd0e8", "#3f7fa8", 7, -5, -6, "#e0fbff") + path("M14,-20 C40,-18 52,-8 54,2 L14,4 Z", "#eafcff", 5) + oval(26, -6, 8, 8, "#ffe0b8", 4) + path("M-30,-26 L-44,-50 H-20 L-8,-26 Z", RED, 6) + path("M-34,-4 h22 v18 h-22 Z", "#c98e60", 4) + line("M-34,-4 l22,18 m0,-18 l-22,18", INK, 3), "0,0")
    p.add("picnic", engine(-96, 10, 1.1) + cel("M-88,-10 C-88,-40 -60,-52 -20,-52 H40 C74,-50 92,-28 92,4 C92,32 70,44 40,44 H-54 C-80,44 -88,20 -88,-10 Z", "#8fd96f", "#3d7a3a", 7.5, -6, -7, "#e8ffd8") + path("M-88,2 H92 V16 H-88 Z", "#fff6e6", 5) + window(-54, -20, 15) + window(-12, -20, 15) + window(30, -20, 15) + "".join(oval(x, -16, 8, 8, c, 3.5) + oval(x + 2, -18, 2, 2.4, INK) for x, c in ((-54, "#ffb0d9"), (-12, "#ffd24a"), (30, "#ff8a5c"))) + path("M56,-40 C76,-36 82,-16 82,-4 H60 Z", "#9be8ff", 5) + cel(box(-40, -78, 26, 26, 4), "#e0703f", "#8f3a2c", 5) + oval(-27, -82, 15, 7, "#8b93ad", 5), "0,0")
    p.add("barge", engine(-150, -14, 1.4) + engine(-150, 26, 1.4) + cel("M-140,-34 H120 L152,-6 V26 L128,46 H-140 Z", "#d99a5c", "#94582f", 8, -6, -7, "#ffe0b0") + "".join(cel(box(x, -72, 50, 42, 4), c, d, 6, -4, -5) + line(f"M{x + 12},-68 V-36 M{x + 25},-68 V-36 M{x + 38},-68 V-36", d, 4) for x, c, d in ((-128, "#e0703f", "#8f3a2c"), (-74, "#5b8def", "#30509c"), (-20, "#6fd98a", "#2f8a63"), (34, "#ffc83b", "#b8702a"))) + path("M92,-32 V-66 H124 L132,-30 Z", "#9be8ff", 6) + hazard("M-138,24 H130 V38 H-138 Z", -138, 24, 130, 38, 22, w=4.5) + lamp(146, 6, 7, "#fff3b0", 4), "0,0")
    p.add("giantduck", cel("M-150,30 C-190,-20 -150,-70 -110,-58 C-70,-46 -30,-50 0,-60 C-30,-150 90,-190 126,-110 C136,-88 130,-66 116,-46 C150,0 130,90 40,104 C-50,116 -130,90 -150,30 Z", "#ffd83b", "#e09a2a", 10, -12, -14, "#fff6b0") + path("M118,-112 C150,-122 178,-112 190,-98 C176,-86 146,-78 122,-86 Z", "#ff8a3d", 8) + line("M130,-98 C150,-102 170,-100 186,-98", INK, 5) + eye(78, -112, 17, (5, 1), None, 6) + path("M-70,10 C-30,-30 40,-20 60,20 C40,64 -40,70 -70,10 Z", "#f5c02e", 7) + line("M-40,24 C-10,40 20,38 40,22", "#c9821e", 6) + shine("M-128,-30 C-120,-40 -108,-42 -98,-40", 9), "0,0")
    p.add("buoy", path("M-16,-4 L-9,-58 H9 L16,-4 Z", RED, 6) + path("M-13,-24 L-11,-40 H11 L13,-24 Z", "#fff", 4) + cel(ring(0, 6, 30, 16), GOLD, GOLD2, 6, -4, -3) + lamp(0, -66, 9, "#fff3b0", 5), "0,0")
    # A wreck in two pieces.
    p.add("wreck0", cel("M-140,-46 H-10 L6,-22 L-14,-4 L10,18 L-8,48 H-126 C-150,30 -152,-28 -140,-46 Z", "#8b93ad", "#4a4f6d", 8, -7, -7, "#c9d0e2", "".join(line(f"M{x},-60 V60", "#6a7090", 5) for x in (-112, -80, -46))) + path("M-10,-44 L6,-22 L-14,-4 L10,18 L-8,46 L-24,46 V-44 Z", "#2a2446", 5) + "".join(oval(x, -14, 10, 10, "#2a2446", 5) for x in (-104, -66)) + engine(-150, 0, 1.3) + path("M-70,20 h34 v16 h-34 Z", "#d98c5f", 4.5), "0,0")
    p.add("wreck1", cel("M-6,-44 H60 C112,-40 146,-16 150,2 C144,24 110,46 58,48 H-10 L6,20 L-10,0 L10,-20 Z", "#8b93ad", "#4a4f6d", 8, -7, -7, "#c9d0e2") + path("M66,-30 C98,-26 118,-12 122,0 L70,2 Z", "#3f5f8a", 6) + line("M84,-24 L92,-10 L82,-2 M100,-18 L98,-6", "#dff6ff", 3) + path("M-6,-44 H14 L24,-20 L6,0 L22,22 L8,48 H-10 L6,20 L-10,0 L10,-20 Z", "#2a2446", 5) + path("M20,48 L34,82 H50 L46,48 Z", "#6a7090", 6), "0,0")
    p.add("comet", cel(poly([(-46, -30), (-16, -52), (24, -46), (52, -16), (48, 24), (16, 50), (-28, 44), (-54, 10)]), "#dff8ff", "#6fb0e0", 7.5, -8, -9, "#fff") + path("M-30,-20 L-4,-34 L6,-10 L-18,2 Z M14,8 L36,0 L34,24 L12,30 Z", "#ffffff", 0, more='opacity=".7"') + line("M6,-10 L20,-24 M-18,2 L-32,20 M12,30 L2,40", "#9cd0f0", 4) + eye(-2, 4, 8, (2, 0), None, 4) + eye(24, -6, 7, (2, 0), None, 4) + path("M4,20 C10,26 20,24 26,16", "none", 4.5), "0,0")


def giants(p):
    # The sleeping giant: a stone as large as a hill, with a face and an arm.
    body = blob(12, 230, 13, .08, 1.1, .95)
    p.add("giant", cel(body, "#8f9a86", "#4f5a5c", 13, -18, -20, "#d6e0c0", "".join(oval(x, y, rx, ry, "#77826f") for x, y, rx, ry in ((-150, -90, 34, 24), (110, -130, 40, 26), (150, 90, 44, 30), (-120, 120, 46, 28), (10, -170, 30, 18))) + "".join(path(blob(s, r, 8, .2, 1.2, .8, x, y), "#7fb86a") + "".join(oval(x + a, y + b, 4, 3, "#c4e88f") for a, b in ((-10, -4), (8, 6), (14, -8))) for s, r, x, y in ((1, 60, -60, -180), (2, 44, 120, -170), (3, 40, -200, 20)))) + line("M-84,-60 C-64,-80 -30,-78 -14,-58 M44,-58 C62,-78 96,-80 114,-60", "#4f5a5c", 15), "0,0")
    p.add("giant_shut", line("M-82,-14 C-66,6 -34,6 -18,-14 M42,-14 C58,6 92,6 108,-14", INK, 11) + "".join(line(f"M{x},{2 - abs(d) * .3} l{d},14", INK, 6) for x, d in ((-72, -8), (-50, 0), (-28, 8), (52, -8), (75, 0), (98, 8))) + cel(ring(12, 34, 34, 28), "#a8b39c", "#5f6a66", 9, -7, -7) + path("M-24,96 C-10,86 34,86 48,96 C42,116 -18,116 -24,96 Z", "#3a3338", 7), "0,0")
    p.add("giant_awake", eye(-50, -14, 33, (4, 4), ("#8f9a86", .1), 9) + eye(75, -14, 33, (-4, 4), ("#8f9a86", -.1), 9) + cel(ring(12, 34, 34, 28), "#a8b39c", "#5f6a66", 9, -7, -7) + path("M-40,92 C-10,76 40,76 66,92 C60,146 -30,146 -40,92 Z", "#3a1f2c", 9) + path("M-14,126 C0,110 30,110 42,126 C30,138 0,138 -14,126 Z", "#d2527f"), "0,0")
    p.add("giant_hand", cel("M-70,24 C-84,-12 -64,-40 -34,-34 C-26,-56 4,-56 10,-36 C26,-52 50,-44 48,-22 C70,-26 82,-4 70,14 C60,40 -40,50 -70,24 Z", "#9aa58f", "#566162", 10, -8, -9, "#d6e0c0") + line("M-32,-30 C-26,-14 -26,-8 -30,2 M12,-32 C14,-16 12,-8 8,0 M48,-20 C46,-8 42,-2 38,4", "#566162", 7), "0,0")
    # Gates: one piece of the ring, a lock for each lamp, and the whirl inside.
    seg = "M-88,-46 C-40,-66 40,-66 88,-46 L76,22 C36,6 -36,6 -76,22 Z"
    p.add("gate", cel(seg, "#8a86b8", "#4a4678", 9, -6, -9, "#e0dcff", path("M-60,-34 C-24,-46 24,-46 60,-34 L56,-16 C22,-28 -22,-28 -56,-16 Z", "#5d5894") + line("M-44,-28 l8,7 l8,-9 l9,7 l9,-8 l9,8 l9,-7 l9,9 l8,-7", "#a8f4ff", 4)) + rivets([(-70, -26), (70, -26), (-64, 4), (64, 4)], 5), "0,0")
    p.add("gate_lamp", cel("M-26,24 L-34,-6 L-18,-34 H18 L34,-6 L26,24 Z", "#6a6698", "#3a3668", 7, -4, -5) + oval(0, -6, 18, 18, "#2a2446", 5), "0,0")
    arms = ""
    for k in range(5):
        a = k / 5 * math.tau
        pts, back = [], []
        for i in range(15):
            f = i / 14
            r = 18 + 230 * f
            t = a + f * 2.7
            w = (.05 + .5 * f * (1 - f) + .1 * f)
            pts.append((r * math.cos(t - w * .5), r * math.sin(t - w * .5)))
            back.append((r * math.cos(t + w * .5), r * math.sin(t + w * .5)))
        arms += path(poly(pts + back[::-1]), "#ffffff", 0, more=f'opacity="{.85 if k % 2 else .6}"')
    p.add("whirl", arms, "0,0")


def make(out):
    p = Page(out, "things", "-100 -100 200 200", 0.62)
    small(p)
    p.save()
    p = Page(out, "crafts", "-200 -210 400 420", 0.55)
    crafts(p)
    p.save()
    p = Page(out, "giants", "-290 -270 580 540", 0.5)
    giants(p)
    p.save()
