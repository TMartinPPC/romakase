"""The old city: Dust Drone, Lamp Post, Gate Guard, Hollow Choir."""
from foe_kit import *

BRASS = ("#e0a850", "#9c6434", "#fff0b8")
TEAL = ("#4f9c94", "#2c625f", "#b0f0e0")


def drone():
    f = Foe(28, "drone", 0.62, (0, -92), BRASS[0], view=(-150, -140, 310, 170))
    brush = path(star(0, 0, 25, 18, 8, 0, .62, .5), "#ffe9b8", 5) + oval(0, 0, 10, 6, "#c8705a", 3.5)
    f.part("brush2", at(48, -6, brush), 48, -6, "spin", 0, 0, c=0xC8C0C0)
    f.part("brush1", at(-52, -6, brush), -52, -6, "spin", 0, 0, c=0xC8C0C0)
    f.part("bag", shape("M-58,-44 C-74,-84 -40,-104 -22,-96 C-6,-88 -8,-60 -20,-48 Z", ("#b8705c", "#7a4244", "#ffc0a0"), 6.5, line("M-52,-62 C-42,-56 -28,-56 -18,-62 M-52,-78 C-42,-72 -30,-72 -20,-78", "#7a4244", 4)), -40, -48, "breath", .1)
    f.part("body", shape("M-76,-22 C-78,-48 -44,-56 0,-56 C46,-56 78,-46 78,-22 C74,-6 40,-2 0,-2 C-42,-2 -74,-6 -76,-22 Z", BRASS, 7.5, path("M-80,-18 C-40,-8 40,-8 80,-18 L80,4 L-80,4 Z", TEAL[0]) + line("M-76,-20 C-40,-10 40,-10 76,-20", INK, 5) + shine(-36, -46, 18, 5, -6)) + rivets("#fff0b8", (-56, -34), (-30, -40), (62, -34)), 0, -20, "float", 2, 6)
    f.part("dome", shape("M-6,-54 C-8,-84 56,-84 56,-52 C40,-46 10,-46 -6,-54 Z", STEEL, 6.5), 26, -54, "head", .08, 1.5, "body")
    f.eye(26, -58, 17, "dome", 3, .22, 0xFFF0C8)
    f.part("aerial", line("M4,-70 C-2,-86 -8,-92 -6,-104", INK, 8) + line("M4,-70 C-2,-86 -8,-92 -6,-104", STEEL[0], 3) + oval(-6, -106, 6, 6, "#ff5f5f", 4.5), 4, -68, "sway", .12, .8, "dome")
    f.part("front", at(74, -2, brush, 0, 1.1), 74, -2, "spin", 0, 0)


def lamp():
    f = Foe(29, "lamppost", 0.86, (20, -160), TEAL[0], view=(-120, -180, 250, 200))
    iron = ("#5f7a80", "#34484f", "#b8e0e0")
    f.image("foot", shape("M-14,-10 C-18,2 -18,8 -12,10 L16,10 C20,2 14,-8 10,-12 Z", iron, 6), 0, -10)
    f.put("foot", "leg", 16, -10, 3.14, .6, c=0xB0B8C0)
    f.put("foot", "leg", -14, -8, 0, .6)
    f.part("post", shape("M-24,-12 L-16,-36 L-8,-40 L-6,-112 L8,-112 L10,-40 L18,-36 L26,-12 C12,-4 -12,-4 -24,-12 Z", iron, 7, line("M-14,-34 H16 M-6,-60 H8 M-6,-90 H8", "#34484f", 4)), 0, -10, "head", .28, 0)
    f.part("arm2", tube("M4,-84 C20,-80 26,-70 26,-58", iron, 6, 5) + oval(26, -54, 7, 7, iron[0], 5), 4, -84, "arm", 3.1, 1.5, "post")
    f.part("head", path("M-28,-154 L-20,-112 L24,-112 L32,-154 Z", "#fff0b0", 7.5) + path("M-22,-150 L-16,-116 L0,-116 L-4,-150 Z", "#fffbe8", 0, INK, 'opacity=".7"') + path("M-28,-154 L-20,-112 L24,-112 L32,-154 Z", "none", 7.5)
           + shape("M-38,-152 C-24,-164 -10,-166 -6,-178 L10,-178 C14,-166 28,-164 42,-152 C20,-146 -16,-146 -38,-152 Z", iron, 7) + path("M-24,-114 H28 V-106 H-24 Z", iron[0], 5), 2, -110, "head", .25, 1, "post")
    f.glow(2, -134, 90, 0xFFD870, .5, "head")
    f.part("mouth", path("M0,-122 C6,-118 16,-118 22,-123 C20,-112 14,-110 10,-110 C4,-110 0,-114 0,-122 Z", DARK, 4), 10, -120, "mouth", .3, 0, "head")
    f.eye(-5, -136, 8.5, "head", 0, .3, 0xFFFFFF, "#e8c060")
    f.eye(17, -136, 8, "head", 0, .3, 0xFFFFFF, "#e8c060")
    f.part("arm", tube("M-4,-84 C-20,-80 -26,-70 -26,-58", iron, 6, 5) + oval(-26, -54, 7, 7, iron[0], 5), -4, -84, "arm", 0, -1.5, "post")


def guard():
    f = Foe(30, "gateguard", 0.92, (8, -156), BRASS[0], view=(-150, -200, 320, 230))
    f.image("foot", shape("M-18,-18 L-20,12 C-14,18 26,18 28,10 L22,-6 L14,-18 Z", TEAL, 7, line("M-18,-4 H20", TEAL[1], 4)) + rivets("#fff0b8", (-10, 6), (14, 6)), 0, -16)
    f.put("foot", "leg", 24, -20, 3.14, .55, c=0xB0B8B8)
    f.put("foot", "leg", -24, -18, 0, .55)
    f.part("arm2", tube("M40,-92 C58,-88 62,-74 62,-60", BRASS, 16, 7) + oval(62, -52, 13, 12, TEAL[0], 6.5), 40, -92, "arm", 3.1, 1.6, c=0xC0B8B0)
    f.part("key", line("M0,0 V-22", INK, 15) + line("M0,0 V-22", BRASS[1], 6) + path("M-24,-26 C-24,-44 -4,-42 0,-30 C4,-42 24,-44 24,-26 C20,-14 -20,-14 -24,-26 Z", BRASS[0], 6), 0, 0, "fix")
    f.bits.pop()
    f.put("key", "spin", -44, -78, 1.4, 0, None)
    body = "M-48,-100 C-30,-112 32,-112 50,-100 L56,-34 C36,-20 -34,-20 -54,-34 Z"
    f.part("body", shape(body, BRASS, 8, path("M-60,-62 H60 V-48 H-60 Z", TEAL[0]) + line("M-56,-62 H56 M-58,-48 H58", INK, 4.5) + line("M0,-104 V-62", BRASS[1], 5) + shine(-28, -92, 12, 5, -12, .5)) + rivets("#fff0b8", (-38, -92), (38, -92), (-42, -34), (42, -34)) + oval(4, -80, 11, 11, "#fff0b8", 5) + path("M4,-88 L7,-80 L4,-72 L1,-80 Z", INK), 0, -28, "breath", .02)
    head = "M-26,-104 L-28,-140 C-24,-156 38,-156 42,-140 L40,-104 C24,-98 -10,-98 -26,-104 Z"
    f.part("jaw", shape("M-14,-108 H42 L38,-88 C24,-82 -2,-82 -12,-88 Z", TEAL, 6.5) + line("M-2,-104 V-90 M10,-104 V-88 M22,-104 V-88 M32,-104 V-90", TEAL[1], 4), 6, -106, "jaw", .06, 10, "body")
    f.part("head", shape(head, BRASS, 7.5, path("M-34,-142 H48 V-160 H-34 Z", TEAL[0]) + line("M-30,-142 H44", INK, 5)), 8, -102, "head", .12, 2, "body")
    f.part("plume", shape("M2,-150 C-18,-160 -36,-190 -18,-196 C-6,-186 0,-196 14,-198 C10,-182 22,-168 12,-150 Z", ("#ff5f7a", "#b02a50", "#ffc0b8"), 6.5), 6, -150, "sway", .1, .6, "head")
    f.eye(4, -124, 10, "head", 3, .35, 0xFFF0C8)
    f.eye(28, -124, 9.5, "head", 3, .35, 0xFFF0C8)
    # The arm with the stop sign, which is a shield and a club.
    arm = tube("M-42,-94 C-60,-84 -60,-70 -50,-58", BRASS, 17, 7)
    sign = line("M-46,-12 V-104", INK, 15) + line("M-46,-12 V-104", STEEL[0], 6) + path(star(-46, -124, 34, 31.4, 8, .39), INK, 9) + path(star(-46, -124, 32, 29.6, 8, .39), "#ff5f4f") + path(star(-46, -124, 27, 25, 8, .39), "none", 3.5, "#fff6e6") + path("M-62,-129 H-30 V-119 H-62 Z", "#fff6e6")
    f.part("arm", sign + arm + oval(-47, -54, 14, 13, TEAL[0], 6.5), -42, -94, "arm", 0, -1.7)


def choir():
    f = Foe(31, "choir", 0.86, (0, -176), "#e8d8b0", view=(-140, -200, 280, 220))
    robe = ("#7a5a9c", "#463060", "#c8a8ff")
    f.part("robe", shape("M-34,-96 C-46,-60 -58,-30 -54,-6 C-42,-14 -36,-2 -26,2 C-16,-8 -8,-6 0,4 C10,-8 20,-6 28,2 C36,-4 44,-14 54,-6 C58,-34 46,-62 34,-96 C18,-108 -18,-108 -34,-96 Z", robe, 7.5, line("M-18,-92 C-24,-60 -30,-34 -30,-14 M4,-94 C4,-60 2,-34 2,-12 M24,-90 C30,-60 34,-36 32,-16", robe[1], 5) + path("M-44,-54 C-18,-44 20,-44 46,-54 L50,-42 C20,-32 -18,-32 -50,-42 Z", "#ffc83b")), 0, -60, "sway", .05, .4)
    f.part("dark", shape("M-34,-94 C-36,-128 -18,-146 0,-146 C18,-146 36,-128 34,-94 C16,-84 -16,-84 -34,-94 Z", robe, 7) + oval(0, -108, 22, 24, INK), 0, -92, "head", .08, 2)

    def mask(color, shade, mouth, brow):
        m = shape("M-26,-20 C-26,-36 26,-36 26,-20 C28,8 14,30 0,32 C-14,30 -28,8 -26,-20 Z", (color, shade, "#ffffff"), 6.5, brow)
        return m + oval(-10, -8, 6.5, 8, INK) + oval(11, -8, 6.5, 8, INK) + oval(-9, -9, 2.2, 3, "#fff6b0") + oval(12, -9, 2.2, 3, "#fff6b0") + mouth
    happy = mask("#fff1cf", "#d9b98a", path("M-13,8 C-4,14 6,14 14,8 C12,22 6,25 0,25 C-6,25 -12,20 -13,8 Z", INK), dots("#ff9b8a", (-17, 4, 5, 4), (18, 4, 5, 4)))
    sad = mask("#9bd0ff", "#5a8cd0", path("M-12,22 C-8,8 8,8 13,22 C4,16 -4,16 -12,22 Z", INK), path("M-12,0 L-15,12 L-9,12 Z", "#4a78c0"))
    angry = mask("#ff8f6a", "#c0463f", path("M-14,10 H15 V20 H-14 Z", INK) + fangs((-7, 10, 7, 7), (2, 10, 7, 7), (10, 10, 7, 7), w=0), line("M-20,-22 L-4,-15 M21,-22 L5,-15", INK, 6))
    f.part("mask2", at(-50, -122, sad, -10, .92), -50, -122, "mask", 1, 6)
    f.part("mask3", at(50, -120, angry, 10, .92), 50, -120, "mask", 2, 6)
    f.part("mask1", at(1, -112, happy, 0, 1.12), 1, -112, "mask", 0, 4)
    hand = oval(0, 0, 11, 10, "#fff1cf", 6) + line("M-4,8 L-6,16 M3,9 L3,17", INK, 5)
    f.part("hand2", at(50, -58, hand), 50, -58, "float", 7, 2.4)
    f.part("hand", at(-50, -56, hand), -50, -56, "float", 7, 2.9)


def draw():
    drone()
    lamp()
    guard()
    choir()
