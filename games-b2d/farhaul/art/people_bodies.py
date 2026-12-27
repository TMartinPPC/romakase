"""The bodies of the people in the halls, the passengers, the small robots and the pets. The point 0, 0 is between the feet."""
from inside_kit import *


def boots(c, w=16):
    return "".join(sh(f"M{x - 11},0 V-16 H{x + 9} V-9 Q{x + 17},-8 {x + 17},0 Z", c, 4) for x in (-w, w - 4))


def torso(c, w=34, h=84, low=40, inside="", o=5):
    """A coat that gets wider at its end."""
    return sh(f"M{-w * .62:.0f},{-h} Q0,{-h - 8} {w * .62:.0f},{-h} C{w * 1.0:.0f},{-h + 10} {low},{-40} {low},-10 Q0,2 {-low},-10 C{-low},-40 {-w * 1.0:.0f},{-h + 10} {-w * .62:.0f},{-h} Z", c, o, -6, -5, True, inside)


def btn(xs, ys, c=YELLOW, r=3):
    return "".join(oval(x, y, r, r, c, 2) for x in xs for y in ys)


def bodies(p):
    # 0 Olla: a captain's coat
    p.add("body0", boots("#2b2f4a", 20) + torso("#3f63c9", 48, 88, 46, path("M-8,-96 L-14,0 H14 L8,-96 Z", "#fff") + path("M-50,-34 H50 V-24 H-50 Z", "#263a80")) + btn((-20, 20), (-68, -52, -16)) + path(box(-9, -37, 18, 16, 3), YELLOW, 3.4) + path("M-14,-90 L0,-74 L14,-90 L10,-66 H-10 Z", RED, 3.6))
    # 1 Tink: overalls and a belt with tools
    p.add("body1", line("M34,-16 C58,-10 62,-34 50,-44", INK, 14) + line("M34,-16 C58,-10 62,-34 50,-44", "#6fd98a", 7) + boots("#7d4c34", 15) + torso("#6fd98a", 32, 74, 32, path("M-22,-54 H22 L36,0 H-36 Z", ORANGE) + line("M-16,-80 L-14,-50 M16,-80 L14,-50", ORANGE, 8)) + path(box(-11, -50, 22, 16, 3), dk(ORANGE, .2), 3) + path("M-33,-28 H33 L34,-20 H-34 Z", WOOD2, 3.4) + line("M-22,-22 v12 M-14,-22 v9", STEEL3, 4.5) + btn((-15, 15), (-53,)))
    # 2 Fern: a white coat over leaves
    p.add("body2", line("M-8,0 V-20 M8,0 V-20", INK, 11) + line("M-8,0 V-20 M8,0 V-20", "#4f9e54", 5) + "".join(leaf(x, 0, 16, 6, "#6fc46a", t, 3.4) for x, t in ((-12, -74), (14, 74))) + torso("#ffffff", 28, 108, 30, path("M-7,-116 L-9,0 H9 L7,-116 Z", "#8fd96f") + line("M-26,-50 H-12 M12,-50 H26", "#b9c4dd", 3)) + line("M-12,-106 C-16,-80 6,-80 2,-66", INK, 4) + oval(2, -62, 6, 6, STEEL3, 3) + cross(18, -66, 6, RED))
    # 3 the Keeper: a barrel with stripes
    p.add("body3", blk(-26, -14, 22, 14, STEEL2, 4, 4) + blk(4, -14, 22, 14, STEEL2, 4, 4) + sh("M-32,-84 H32 L38,-14 H-38 Z", "#efe6d2", 5, -6, -5, True, path("M-40,-64 L40,-76 V-58 L-40,-46 Z M-40,-30 L40,-42 V-24 L-40,-12 Z", RED)) + blk(-12, -56, 24, 18, "#1b2744", 4, 3.6) + wave(-8, -46, 16, 7, "#ffd24a", 2, 2.4))
    # 4 Pim: a coat that has only pockets
    pk = "".join(path(box(x, y, 20, 16, 3), c, 3) + line(f"M{x},{y + 5} h20", INK, 2.4) for x, y, c in ((-38, -72, "#e0a63f"), (18, -72, "#c9743f"), (-44, -48, "#c9743f"), (-16, -56, "#f0c060"), (24, -48, "#f0c060"), (-44, -26, "#f0c060"), (-14, -32, "#c9743f"), (24, -26, "#e0a63f")))
    p.add("body4", boots("#4a3f5c", 16) + torso("#d9962f", 42, 82, 46, pk) + line("M0,-84 V-6", INK, 3.4) + "".join(line(f"M{x},{y} v-8", c, 4) for x, y, c in ((-30, -72, RED), (30, -72, GREEN), (-36, -48, "#5ce1ff"), (34, -48, PINK))))
    # 5 Grub: a round body with an apron
    p.add("body5", "".join(sh(f"M{x - 9},0 q0,-14 9,-14 q9,0 9,14 Z", RED, 4) for x in (-30, -10, 10, 30)) + sh("M-46,-10 C-54,-40 -50,-80 0,-84 C50,-80 54,-40 46,-10 C30,-2 -30,-2 -46,-10 Z", "#ff9a5c", 5, -7, -6, True, line("M-52,-30 Q0,-16 52,-30 M-52,-54 Q0,-42 52,-54", dk("#ff9a5c", .3), 4)) + path("M-26,-74 H26 L32,-14 Q0,-6 -32,-14 Z", "#ffffff", 4) + path(box(-14, -44, 28, 18, 4), "#e6ddec", 3) + oval(-14, -58, 4, 3, RED) + oval(8, -24, 5, 3.4, ORANGE))
    # 6 Baron Clank: armour and a cloak
    p.add("body6", sh("M-34,-90 C-60,-60 -64,-20 -58,0 H58 C64,-20 60,-60 34,-90 Z", "#a8263a", 5, -7, -5) + boots(IRON, 20) + sh("M-34,-86 H34 L40,-46 L30,-12 H-30 L-40,-46 Z", "#8f98b5", 5, -6, -5) + line("M-38,-50 H38 M0,-84 V-14", INK, 3.6) + bolts([(-24, -76), (24, -76), (-26, -40), (26, -40), (-20, -20), (20, -20)], 3) + gear(0, -58, 14, YELLOW, 8, 3.6) + sh("M-60,-88 q20,-16 34,2 l-6,14 h-26 Z", STEEL, 4.5) + sh("M60,-88 q-20,-16 -34,2 l6,14 h26 Z", STEEL, 4.5))
    # 8 Bo: a vest with things that burst
    p.add("body8", boots("#3a2430", 22) + torso("#b98561", 48, 86, 46, path("M-60,-100 H-10 L-16,0 H-60 Z M60,-100 H10 L16,0 H60 Z", "#7f9a4f") + path("M-10,-70 H10 L12,-10 H-12 Z", "#f0d3ae")) + "".join(blk(x, -58, 9, 26, RED, 3, 3) + line(f"M{x + 4.5},-58 q2,-8 6,-9", INK, 2.6) for x in (-40, -28, 20, 32)) + path("M-46,-26 H46 V-16 H-46 Z", WOOD2, 3.6) + path(box(-9, -30, 18, 16, 3), YELLOW, 3.4))
    # 9 the Lost Traveller: a large backpack
    p.add("body9", sh("M-50,-94 Q-60,-20 -40,-12 H20 V-100 H-40 Z", "#7a5aa8", 5) + path(box(-46, -48, 22, 24, 4), "#9c7bea", 3.4) + path(box(-54, -112, 60, 18, 9), TEAL, 4.5) + line("M-40,-112 v18 M-10,-112 v18", INK, 3) + boots("#7d4c34", 13) + torso("#ffb0d9", 28, 74, 28, path("M-30,-40 H30 V0 H-30 Z", "#c9a36b")) + line("M-16,-76 L-20,-30 M16,-76 L20,-30", INK, 8) + line("M-16,-76 L-20,-30 M16,-76 L20,-30", "#7a5aa8", 3.6))
    # 10 Mallow: wings like a cloak
    p.add("body10", sh("M-10,-80 C-60,-90 -78,-30 -52,-6 C-34,-4 -20,-20 -8,-30 Z M10,-80 C60,-90 78,-30 52,-6 C34,-4 20,-20 8,-30 Z", "#c9b4f0", 5) + oval(-46, -46, 11, 12, "#7a5aa8", 3.4) + oval(-46, -46, 4, 5, "#ffe08a") + oval(46, -46, 11, 12, "#7a5aa8", 3.4) + oval(46, -46, 4, 5, "#ffe08a") + "".join(line(f"M{x},0 V-12", INK, 7) for x in (-9, 9)) + torso("#f7f2ff", 24, 74, 24, line("M-26,-30 q26,10 52,0 M-26,-48 q26,10 52,0", "#d9c8f5", 4)))
    # 12 Dott: very small, on a box
    p.add("body12", crate(-34, -34, 68, 34, "#c98e60") + at(0, -34, boots("#7d4c34", 10) + torso("#ffb02e", 28, 48, 30, line("M-34,-22 H34", "#fff2a8", 6))))
    # 13 Aunt Weld: a leather apron
    p.add("body13", boots("#4a3f5c", 24) + torso("#c9a0a0", 52, 88, 52, path("M-60,-100 H60 V-54 H-60 Z", "#5b7fd0")) + path("M-30,-84 H30 L42,-10 Q0,0 -42,-10 Z", "#a8623a", 4.5) + path(box(-20, -44, 40, 20, 4), "#8a4a2c", 3.4) + line("M-10,-44 v-14 M2,-44 v-18 M12,-44 v-10", STEEL3, 5) + star(-18, -68, 7, YELLOW, 2.6))
    # 14 the Harbour Twins: one wide sweater for two
    p.add("body14", boots("#2b2f4a", 34) + boots("#2b2f4a", 12) + sh("M-50,-78 Q0,-92 50,-78 C68,-50 66,-22 60,-10 Q0,0 -60,-10 C-66,-22 -68,-50 -50,-78 Z", "#ffffff", 5, -6, -5, True, "".join(path(f"M-70,{y} H70 V{y + 10} H-70 Z", "#3f63c9") for y in (-74, -52, -30))))
    # 15 Slick: a long coat with watches in it
    p.add("body15", boots("#1a1a2e", 14) + torso("#4a3f7a", 34, 98, 44, path("M-6,-110 L-20,0 H20 L6,-110 Z", "#fff") + path("M-6,-100 h12 l4,40 l-10,16 l-10,-16 Z", RED)) + line("M-12,-98 L-24,-50 L-16,-8 M12,-98 L24,-50 L16,-8", INK, 4) + "".join(oval(x, y, 5, 5, YELLOW, 2.6) for x, y in ((-30, -40), (30, -52), (32, -30), (-32, -22))))
    # 16 Old Brrr: nine coats
    p.add("body16", boots("#8a5f48", 18) + "".join(torso(c, w, h, lo, "", 4.5) for c, w, h, lo in ((RED, 50, 84, 58), ("#5b8def", 46, 80, 50), (YELLOW, 42, 78, 42), ("#8a5f48", 36, 76, 34))) + btn((0,), (-60, -44, -28), "#f3e6d8", 4))
    # 17 Ivy
    p.add("body17", boots("#7d4c34", 12) + torso("#4fc79a", 28, 86, 38, line("M-30,-20 C-14,-34 -6,-20 6,-34 S24,-40 34,-50", "#2f8a5f", 4)) + "".join(leaf(x, y, 14, 6, "#8fd96f", t, 3) for x, y, t in ((-18, -26, -40), (2, -30, 30), (20, -40, -20), (-26, -56, 60), (24, -66, -60))) + path("M-26,-44 H26 L24,-34 H-24 Z", YELLOW, 3.4))
    # 18 Io: a cloak that touches the ground
    p.add("body18", sh("M-22,-84 Q0,-92 22,-84 C44,-50 50,-20 54,0 Q36,-8 26,0 Q12,-8 0,0 Q-12,-8 -26,0 Q-36,-8 -54,0 C-50,-20 -44,-50 -22,-84 Z", "#4a3f8c", 5, -7, -5) + line("M0,-84 V-6", "#2f2866", 4) + "".join(star(x, y, 5, YELLOW, 0) for x, y in ((-26, -30), (22, -44), (-12, -60), (30, -18), (12, -22))) + oval(0, -76, 7, 7, YELLOW, 3.6))
    # 19 the Echo Digger
    p.add("body19", boots("#5a4a50", 18) + torso("#6f7f9c", 40, 78, 42, path("M-50,-36 H50 V0 H-50 Z", "#4a5570")) + path("M-40,-40 H40 V-30 H-40 Z", COPPER, 3.6) + "".join(path(f"M{x},-30 l5,-16 l7,4 l2,12 Z", "#74f2ff", 3) for x in (-34, -18, 12)) + line("M-24,-76 L18,-34", INK, 8) + line("M-24,-76 L18,-34", COPPER, 3.6))
    # an arm in white, which the code paints, and a hand
    p.add("arm", line("M0,0 C4,14 2,26 0,36", INK, 20) + line("M0,0 C4,14 2,26 0,36", "#ffffff", 11) + line("M3,4 C6,14 5,24 3,32", "#c9c9d4", 4), "0,0")
    p.add("hand", oval(0, 0, 9.5, 9, "#ffffff", 4) + line("M4,-3 q3,4 0,7", "#c9c9d4", 2.6), "0,0")
    # what some of them hold
    p.add("h_wrench", line("M0,6 V-38", INK, 12) + line("M0,6 V-38", STEEL3, 6) + path("M-12,-38 a13,13 0 1,1 24,0 l-6,-9 h-12 Z", STEEL3, 4), "0,0")
    p.add("h_ladle", line("M0,8 V-34", INK, 8) + line("M0,8 V-34", STEEL3, 3.6) + sh("M-12,-46 H12 Q12,-32 0,-32 Q-12,-32 -12,-46 Z", STEEL3, 4), "0,0")
    p.add("h_lantern", line("M0,10 V-60", INK, 9) + line("M0,10 V-60", WOOD, 4) + line("M0,-58 h16 v6", INK, 5) + blk(6, -52, 20, 24, YELLOW, 5, 4) + tint(10, -47, 12, 14, "#fff8d0", .9), "0,0")
    p.add("h_cup", mug_(0, 4), "0,0")
    p.add("h_horn", path("M-4,-6 L26,-20 V16 L-4,4 Z", RED, 4.5) + blk(-14, -7, 12, 12, STEEL3, 3, 3.6) + oval(27, -2, 5, 18, "#ffb0a0", 3.6), "0,0")
    p.add("h_can", sh("M-14,-6 H12 L14,16 H-16 Z", BRASS, 4) + line("M13,8 L30,-8", INK, 8) + line("M13,8 L30,-8", BRASS, 3.4) + line("M-10,-6 q8,-14 18,0", INK, 4), "0,0")
    p.add("h_pick", line("M0,10 V-54", INK, 9) + line("M0,10 V-54", WOOD, 4) + path("M-30,-40 C-14,-62 14,-62 30,-40 C14,-50 -14,-50 -30,-40 Z", STEEL3, 4), "0,0")
    p.add("h_torch", line("M0,8 V-20", INK, 11) + line("M0,8 V-20", STEEL, 5) + line("M0,-20 L16,-32", INK, 9) + line("M0,-20 L16,-32", BRASS, 4), "0,0")


def mug_(x, y):
    return line(f"M{x + 8},{y - 12} q10,0 8,7 q0,5 -9,4", INK, 4) + blk(x - 9, y - 18, 18, 18, "#ff8fb8", 3, 4)


def eyes(pts, r=6, k=.5):
    return "".join(oval(x, y, r, r * 1.1, "#fff", 3) + oval(x + r * .25, y + r * .1, r * k, r * k * 1.15, INK) + oval(x + r * .05, y - r * .25, r * .18, r * .18, "#fff") for x, y in pts)


def smile(x, y, w):
    return line(f"M{x - w},{y} q{w},{w * .9:.1f} {w * 2},0", INK, 2.8)


def guests(p):
    """Travellers who walk around in the halls. They look to the right."""
    case = lambda x, y, c: line(f"M{x - 7},{y - 24} v-7 h14 v7", INK, 4) + blk(x - 17, y - 25, 34, 25, c, 4, 4) + line(f"M{x - 17},{y - 14} h34", dk(c, .4), 2.6)
    p.add("pass0", boots("#3a2430", 11) + sh("M-28,-10 C-36,-70 -20,-96 4,-96 C28,-96 38,-70 30,-10 Z", "#74c9ff", 5) + eyes(((6, -72), (22, -72)), 8) + smile(15, -54, 7) + path("M-30,-40 Q0,-26 32,-40 L32,-30 Q0,-16 -31,-30 Z", RED, 4) + line("M2,-96 q-6,-14 6,-20", INK, 4) + oval(9, -118, 5, 5, YELLOW, 3.4) + case(40, 0, ORANGE))
    p.add("pass1", sh("M-46,0 C-60,-12 -40,-24 -20,-20 H20 C34,-20 34,-56 26,-62 C38,-74 54,-60 48,-44 C44,-20 50,0 36,0 Z", "#ffb0d9", 5) + sh("M-34,-18 C-46,-60 14,-68 16,-22 C10,-8 -28,-8 -34,-18 Z", TEAL, 5) + line("M-8,-20 C-26,-24 -20,-46 -8,-42 C4,-38 -2,-26 -10,-30", INK, 4) + line("M32,-62 V-80 M42,-62 L48,-78", INK, 5) + eyes(((32, -84), (49, -82)), 7) + smile(42, -46, 5) + path("M-26,-60 h28 v-8 h-28 Z M-20,-68 v-16 h16 v16 Z", "#7a5aa8", 4))
    p.add("pass2", line("M-9,0 V-34 M9,0 V-34 M-9,0 h10 M9,0 h10", INK, 6) + line("M-9,-2 V-34 M9,-2 V-34", ORANGE, 2.4) + sh("M-30,-40 C-34,-72 -12,-80 4,-80 L6,-112 C8,-130 36,-128 36,-110 C36,-96 26,-94 24,-84 C36,-70 32,-34 4,-30 C-14,-28 -28,-30 -30,-40 Z", "#ffd76a", 5) + eyes(((22, -112),), 7) + path("M34,-112 L54,-104 L33,-100 Z", ORANGE, 4) + sh("M8,-126 q8,-16 20,-2 Z", RED, 3.6) + sh("M-22,-56 C-24,-40 0,-36 10,-46 C4,-60 -10,-66 -22,-56 Z", "#f0b03f", 4))
    p.add("pass3", sh("M-26,0 V-8 H-18 V-40 H18 V-8 H26 V0 Z", "#efe6d2", 4.5) + sh("M-48,-42 C-46,-92 46,-92 48,-42 C24,-32 -24,-32 -48,-42 Z", "#d9483f", 5) + "".join(oval(x, y, r, r * .8, "#fff", 3) for x, y, r in ((-22, -60, 8), (6, -72, 9), (28, -54, 6))) + eyes(((2, -26), (14, -26)), 5) + smile(8, -16, 4))
    p.add("pass4", blk(-20, -10, 40, 10, IRON, 5, 4) + sh("M-26,-58 H26 V-10 H-26 Z", "#9fe8c8", 4.5) + path(box(-20, -52, 40, 24, 5), "#1b2744", 4) + oval(-8, -40, 5, 6, "#74f2d6") + oval(10, -40, 5, 6, "#74f2d6") + line("M0,-58 V-70", INK, 4) + oval(0, -73, 5, 5, RED, 3.4) + blk(-34, -46, 8, 22, STEEL3, 3, 3.4) + blk(26, -46, 8, 22, STEEL3, 3, 3.4) + "".join(blk(-24 + i * 3, -90 + i * -0 - i * 0, 0, 0, RED) for i in range(0)))
    p.add("pass5", "".join(line(f"M{x},-20 q{d},14 {d * 1.6:.0f},20", INK, 6) for x, d in ((-14, -10), (-4, -4), (6, 4), (16, 10))) + sh("M-34,-24 C-36,-66 36,-66 34,-24 C20,-12 -20,-12 -34,-24 Z", "#c98cff", 5) + eyes(((-6, -44), (14, -44)), 7.5) + smile(6, -28, 5) + path("M-22,-60 C-10,-84 20,-84 28,-58 Z", TEAL, 4.5) + path("M-28,-56 Q2,-68 34,-56 L32,-50 Q2,-60 -27,-50 Z", dk(TEAL, .2), 3.6))
    p.add("pass6", boots("#5a3f3a", 10) + torso("#7f9a4f", 30, 70, 32) + sh("M-30,-70 C-36,-116 36,-116 32,-70 C20,-58 -20,-58 -30,-70 Z", "#f0c0a0", 5) + sh("M-34,-88 C-34,-128 34,-128 34,-90 C14,-100 -14,-100 -34,-88 Z", "#5a4a78", 5) + eyes(((4, -82), (20, -82)), 6) + smile(13, -70, 5) + path("M-22,-48 H24 V-38 H-22 Z", YELLOW, 3.4) + case(-36, 0, "#5b8def"))
    p.add("pass7", "".join(at(x, 0, sh(f"M-13,0 C-17,-{h} 17,-{h} 13,0 Z", c, 4.2) + eyes(((-1, -h * .5), (8, -h * .5)), 4.4) + line(f"M0,{-h * .74:.0f} V{-h * .74 - 9:.0f}", INK, 3) + oval(0, -h * .74 - 11, 3.4, 3.4, YELLOW, 2.4)) for x, h, c in ((-30, 40, "#ff8fb8"), (0, 54, "#6fd98a"), (30, 34, "#ffb02e"))))
    # robots: one sweeps, one carries
    p.add("bot0", sh("M-26,-6 L-20,-34 H20 L26,-6 Z", YELLOW, 4.5) + path("M-30,-8 H30 L34,0 H-34 Z", IRON, 4) + sh("M-14,-34 C-14,-52 14,-52 14,-34 Z", "#74d9ff", 4) + oval(5, -41, 4, 5, INK) + line("M-20,-24 L-34,-46", INK, 5) + line("".join(f"M{x},0 v5 " for x in range(-28, 34, 8)), "#efe6d2", 3))
    p.add("bot1", oval(-16, -8, 8, 8, IRON, 4) + oval(16, -8, 8, 8, IRON, 4) + blk(-28, -28, 56, 16, STEEL, 5, 4.5) + case(-6, -28, RED) + at(0, -53, blk(-20, -16, 28, 16, "#5b8def", 3, 4)) + line("M28,-20 V-60", INK, 6) + sh("M18,-60 h24 v-18 h-24 Z", STEEL3, 4) + oval(32, -69, 5, 5, "#74f2d6", 2.6))


def pets(p):
    """Twenty small friends. They look to the right, and the eyes come from the code."""
    foot = lambda xs, c: "".join(oval(x, -4, 7, 5, c, 3.4) for x in xs)
    P = [
        foot((-10, 10), "#e0609a") + sh("M-30,-24 l-5,-10 l10,0 l0,-11 l10,6 l5,-11 l8,9 l9,-7 l3,11 l11,-1 l-4,10 l9,6 l-8,7 l4,10 l-11,0 l-5,9 l-9,-5 l-8,6 l-5,-8 l-11,2 l0,-11 l-9,-4 Z", "#ff9bc8", 4),
        "".join(line(f"M{x},-22 q{d},10 0,20", INK, 6.5) + line(f"M{x},-22 q{d},10 0,20", "#8fe0ff", 2.8) for x, d in ((-14, -8), (-4, 6), (6, -6), (15, 8))) + sh("M-26,-22 C-28,-60 28,-60 26,-22 C14,-14 -14,-14 -26,-22 Z", "#8fe0ff", 4) + oval(-10, -44, 6, 4, "#fff", 0, 'opacity=".7"'),
        sh("M-30,0 C-36,-10 -20,-12 0,-12 H14 C18,-30 34,-30 34,-16 C34,-4 28,0 20,0 Z", "#ffd76a", 4) + oval(-6, -24, 21, 20, "#8c7bff", 4) + path(ring(-6, -24, 28, 7), "none", 8) + path(ring(-6, -24, 28, 7), "none", 3.4, "#ffb0d9") + line("M20,-26 L18,-40 M28,-26 L34,-38", INK, 4),
        foot((-10, 10), "#d9593f") + sh("M-34,-14 C-24,-10 -22,-24 -18,-32 C-10,-54 26,-56 28,-34 C30,-18 24,-6 4,-6 C-10,-4 -22,-4 -34,-14 Z", "#ff7a5c", 4) + sh("M-10,-28 C-28,-50 -34,-34 -30,-24 C-24,-26 -16,-22 -10,-20 Z", "#ffb02e", 3.6) + path("M4,-48 l4,-12 l6,10 Z M16,-48 l7,-10 l2,12 Z", "#ffe08a", 3.2) + oval(4, -14, 11, 7, "#ffd9a0"),
        foot((-16, 12), "#4f9e54") + sh("M12,-16 C16,-38 38,-36 36,-20 C34,-8 24,-6 12,-8 Z", "#8fd96f", 4) + sh("M-30,-8 C-32,-46 22,-46 20,-8 Z", "#4f8f5a", 4.4) + "".join(oval(x, y, 5, 4, "#8fd96f", 0) for x, y in ((-16, -20), (-2, -28), (8, -16))) + leaf(-6, -34, 16, 6, "#6fc46a", -20) + star(2, -40, 7, "#ffb0d9", 2.6, .55),
        foot((-8, 10), ORANGE) + sh("M-24,-8 C-28,-62 28,-62 26,-8 C14,0 -12,0 -24,-8 Z", "#5b7fd0", 4) + path("M-8,-6 C-14,-46 26,-48 23,-8 C12,-2 0,-2 -8,-6 Z", "#ffffff", 0) + path("M20,-32 L34,-27 L20,-23 Z", ORANGE, 3) + sh("M-22,-34 C-36,-24 -34,-14 -28,-12 C-22,-18 -20,-24 -22,-34 Z", "#4a68b8", 3.6),
        foot((-12, 8), "#d9964a") + sh("M-18,-10 C-50,-14 -44,-44 -30,-46 C-32,-32 -22,-26 -14,-24 Z", "#ffe6c0", 4) + sh("M-20,-8 C-24,-30 -8,-32 0,-32 L-2,-58 L12,-44 L22,-44 L36,-58 L34,-32 C38,-14 26,-6 6,-6 Z", "#f0b060", 4) + path("M8,-16 q12,8 22,-2 q-4,12 -14,11 Z", "#fff", 0) + oval(33, -24, 3.4, 2.8, INK),
        line("M8,-44 C10,-58 20,-60 26,-58 M-2,-44 C-4,-58 -12,-62 -18,-60", INK, 4) + sh("M-6,-24 C-40,-52 -44,-20 -30,-10 C-20,-4 -10,-8 -4,-16 Z", "#fff2a8", 4) + sh("M-14,-20 C-16,-50 28,-50 26,-22 C24,-4 -10,-4 -14,-20 Z", "#ffe07a", 4) + oval(-6, -8, 8, 6, "#fff8d0", 3),
        foot((-10, 10), "#3a2a2a") + sh("M-6,-44 C-30,-66 -36,-44 -20,-34 Z M8,-46 C0,-70 24,-68 18,-46 Z", "#dff4ff", 3.4) + sh("M-28,-22 C-28,-50 28,-50 28,-22 C28,-2 -28,-2 -28,-22 Z", YELLOW, 4, -4, -4, True, path("M-18,-60 h9 V0 h-9 Z M-2,-60 h9 V-34 h-9 Z", "#3a2a2a")) + oval(22, -20, 5, 4, "#3a2a2a"),
        foot((-10, 12), "#6f5fc0") + "".join(path(f"M{x},{y} l{dx},{dy} l13,9 Z", c, 3.4) for x, y, dx, dy, c in ((-26, -16, -12, -16, "#b9a8ff"), (-22, -28, -6, -22, "#8ce8ff"), (-10, -36, 2, -24, "#d9ccff"), (2, -40, 12, -18, "#8ce8ff"))) + sh("M-28,-10 C-28,-40 6,-44 18,-32 C24,-26 38,-20 38,-14 C30,-4 -20,-2 -28,-10 Z", "#9c8cff", 4) + oval(37, -16, 4, 3.6, INK),
        "".join(oval(x, -6, 6, 6, IRON, 3.4) for x in (-12, 12)) + line("M-28,-12 C-44,-10 -40,-28 -48,-30", INK, 4) + sh("M-28,-8 C-28,-38 8,-40 22,-26 L38,-14 C32,-6 -20,-4 -28,-8 Z", STEEL3, 4) + oval(0, -36, 10, 10, STEEL3, 3.6) + oval(0, -36, 5, 5, "#ffb0b0") + line("M-14,-34 V-46 M-20,-46 h12 M-20,-50 a4,4 0 1,1 .1,0", BRASS, 3.4) + oval(38, -14, 4, 4, RED, 3),
        "".join(line(f"M{x},-8 l{d},8", INK, 5) for x, d in ((-18, -7), (-10, -3), (10, 3), (18, 7))) + sh("M-30,-34 C-44,-44 -40,-60 -28,-58 L-28,-48 L-20,-54 C-16,-44 -20,-36 -26,-32 Z M30,-34 C44,-44 40,-60 28,-58 L28,-48 L20,-54 C16,-44 20,-36 26,-32 Z", RED, 3.6) + sh("M-28,-18 C-28,-40 28,-40 28,-18 C20,-4 -20,-4 -28,-18 Z", "#ff6f5c", 4) + line("M-8,-36 V-44 M8,-36 V-44", INK, 4),
        "".join(line(f"M{x},-12 V-1", INK, 6) for x in (-14, -5, 6, 14)) + sh("M-32,-18 C-42,-32 -26,-42 -18,-38 C-14,-54 10,-52 12,-40 C26,-42 30,-26 20,-18 C14,-6 -26,-6 -32,-18 Z", "#ffffff", 4) + sh("M12,-20 C10,-42 38,-42 36,-22 C34,-10 16,-10 12,-20 Z", "#8fa0cf", 4) + path("M14,-34 l-8,-6 l2,10 Z", "#8fa0cf", 3),
        "".join(blk(x, -12, 8, 12, IRON, 2, 3) for x in (-22, -8, 8)) + line("M-28,-28 l-10,-12", INK, 5) + blk(-28, -34, 44, 24, "#c9493f", 5, 4) + path("M-26,-28 h40 v7 h-40 Z", CREAM, 2.4) + blk(8, -52, 28, 24, STEEL3, 6, 4) + path("M12,-52 l-4,-12 l12,8 Z M32,-52 l4,-12 l-12,8 Z", STEEL, 3) + oval(37, -38, 4, 4, INK),
        foot((-20, 18), "#4fae5c") + sh("M-30,-10 C-34,-34 -22,-38 -18,-42 C-18,-58 2,-58 2,-44 H8 C8,-58 28,-58 28,-42 C32,-36 36,-28 32,-10 C16,-2 -16,-2 -30,-10 Z", "#6fd98a", 4) + path("M-22,-20 Q4,-8 28,-20", "none", 3.2) + oval(4, -8, 16, 5, "#d9f5c0"),
        foot((-14, 10), "#ff8fb8") + "".join(line(f"M8,-30 l{dx},{dy}", INK, 8) + line(f"M8,-30 l{dx},{dy}", RED, 3.4) for dx, dy in ((-20, -20), (-26, -8), (26, -20), (32, -8))) + sh("M-40,-12 C-24,-14 -18,-22 -10,-28 C-6,-46 30,-46 30,-24 C30,-8 14,-4 0,-6 C-16,-4 -30,-4 -40,-12 Z", "#ffc4dc", 4),
        "".join(line(f"M{x},-4 v4 h6", INK, 4) for x in (-8, 6)) + sh("M-24,-20 L-26,-56 L-12,-48 H12 L26,-56 L24,-20 C20,-2 -20,-2 -24,-20 Z", "#b98561", 4) + oval(-9, -34, 11, 11, "#ffe6c0") + oval(11, -34, 11, 11, "#ffe6c0") + path("M-3,-28 h8 l-4,8 Z", ORANGE, 2.8) + line("M-10,-12 l4,3 l4,-3 M4,-12 l4,3 l4,-3", dk("#b98561", .4), 2.6),
        pot(0, 0, 34, 20, COPPER, 4) + sh("M-16,-22 C-20,-62 20,-62 16,-22 Z", "#5fae7a", 4, -4, -4, True, line("M-7,-60 V-20 M7,-60 V-20", "#3f8a5c", 3)) + line("M-16,-36 q-12,0 -10,-12 M16,-32 q12,0 10,-14", INK, 11) + line("M-16,-36 q-12,0 -10,-12 M16,-32 q12,0 10,-14", "#5fae7a", 5) + star(4, -56, 10, "#ff8fb8", 3.2, .55),
        sh("M-24,-4 C-30,-60 28,-62 26,-6 C20,-12 14,-10 10,-2 C4,-10 -2,-10 -6,-2 C-12,-10 -18,-10 -24,-4 Z", "#dfe6ff", 4),
        foot((-14, 8), "#ffd24a") + line("M-24,-12 C-46,-14 -40,-40 -34,-44", INK, 9) + line("M-24,-12 C-46,-14 -40,-40 -34,-44", "#ffd24a", 4) + star(-34, -48, 10, "#fff2a8", 3.2) + sh("M-26,-8 C-28,-28 -10,-32 -4,-32 L-6,-56 L8,-44 H20 L34,-56 L32,-30 C36,-12 20,-6 0,-6 Z", "#ffe07a", 4) + star(13, -40, 6, "#fff", 0) + oval(30, -24, 2.6, 2.2, INK),
    ]
    for i, b in enumerate(P):
        p.add(f"pet{i}", b, "0,0")


def make(out):
    p = Page(out, "bodies", "-120 -170 240 190", 0.55)
    bodies(p)
    guests(p)
    p.save()
    p = Page(out, "pets", "-70 -90 140 110", 0.7)
    pets(p)
    p.save()
