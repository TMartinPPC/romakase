"""Crystal deep: Shard Mite, Mirror Ray, Gravel Giant, Volt Wisp."""
from foe_kit import *

CYAN = ("#6fe0ff", "#2f8fd0", "#e8ffff")
VIOLET = ("#b48cff", "#6a4fc8", "#f0e0ff")
ROCK = ("#8f8fc9", "#565690", "#d8dcff")


def crystal(x, y, h, w, turn, c):
    return at(x, y, path(f"M{-w},0 L{-w},{-h * .62} L0,{-h} L{w},{-h * .66} L{w},0 Z", c[1], 6) + path(f"M{-w},0 L{-w},{-h * .62} L0,{-h} L{w * .1},{-h * .5} L0,0 Z", c[0]) + path(f"M{-w * .7},{-h * .2} L{-w * .7},{-h * .58} L{-w * .3},{-h * .74} L{-w * .3},{-h * .2} Z", c[2], 0, INK, 'opacity=".8"') + path(f"M{-w},0 L{-w},{-h * .62} L0,{-h} L{w},{-h * .66} L{w},0 Z", "none", 6), turn)


def mite():
    f = Foe(24, "mite", 0.56, (0, -128), CYAN[0])
    f.image("leg", tube("M0,0 C-8,8 -10,14 -8,24", ROCK, 9, 5.5), 0, 0)
    for x, ph in ((-22, 3.1), (6, 5.2), (30, 1.1)):
        f.put("leg", "leg", x, -26, ph, .7, c=0xB0B0C8)
    f.part("left", crystal(-32, -58, 58, 13, -30, CYAN) + crystal(-14, -66, 74, 15, -8, CYAN), -20, -56, "sway", .03, .2)
    f.part("right", crystal(34, -56, 54, 13, 32, VIOLET) + crystal(14, -66, 64, 14, 12, VIOLET), 20, -56, "sway", .03, .2)
    f.part("body", shape("M-50,-46 C-52,-74 -26,-86 2,-86 C32,-86 54,-72 52,-46 C50,-24 28,-16 0,-16 C-28,-16 -48,-24 -50,-46 Z", ROCK, 7.5, dots(ROCK[1], (-32, -34, 7, 5), (-20, -72, 6, 4)) + line("M0,-86 L-6,-70 L4,-60", ROCK[1], 5)), 0, -44, "breath", .04)
    for x, ph in ((-34, 0), (-6, 2.1), (22, 4.2)):
        f.put("leg", "leg", x, -22, ph, .7)
    f.part("mouth", path("M4,-36 C16,-30 34,-30 44,-38 C44,-20 32,-16 24,-16 C14,-16 4,-24 4,-36 Z", DARK, 5) + fangs((14, -33, 8, 9), (32, -33, 8, 9), w=2.6), 24, -36, "mouth", .5, 0, "body")
    f.eye(8, -58, 15, "body", 0, .3)
    f.eye(37, -57, 13, "body", 0, .3)


def ray():
    f = Foe(25, "ray", 0.72, (10, -112), "#8fa8e8", view=(-190, -150, 360, 180))
    c = ("#8fa8e8", "#5468b8", "#f0f8ff")
    f.part("tail", tube("M-52,-54 C-84,-46 -100,-62 -132,-50", c, 9, 6) + path("M-130,-62 L-156,-50 L-130,-40 L-122,-50 Z", CYAN[0], 6), -52, -54, "tail", .25, 4)
    f.part("wing2", shape("M20,-74 C30,-104 60,-122 92,-124 C84,-104 82,-84 70,-66 Z", c, 7), 36, -70, "wing", -.3, 4.5, c=0xC8D0E8)
    d = "M-62,-52 C-50,-84 -8,-94 34,-90 C74,-86 98,-68 100,-54 C96,-36 66,-24 28,-22 C-10,-20 -50,-28 -62,-52 Z"
    f.part("body", shape(d, c, 7.5, path("M-40,-34 C0,-22 60,-22 98,-46 L98,-10 L-40,-10 Z", "#d8e4ff") + dots(c[1], (-30, -66, 9, 6), (-6, -76, 7, 5))), 10, -50, "breath", .04)
    wing = shape("M-6,-62 C-30,-54 -62,-30 -84,8 C-50,2 -10,4 34,-24 C44,-44 20,-62 -6,-62 Z", c, 7.5, line("M-10,-50 C-34,-36 -52,-18 -66,0 M10,-46 C-6,-28 -20,-14 -32,-2", c[1], 5))
    f.part("wing", wing, 6, -56, "wing", .35, 4.5, "body")
    f.part("mouth", line("M58,-40 C70,-34 84,-36 94,-46", INK, 5.5), 70, -40, "fix", up="body")
    f.eye(56, -66, 13, "body", 0, .35)
    f.eye(82, -62, 10.5, "body", 0, .35)
    # The mirror in front of it.
    m = path("M96,-104 L124,-84 L130,-40 L112,-4 L98,-22 L94,-60 Z", INK, 8) + path("M96,-104 L124,-84 L130,-40 L112,-4 L98,-22 L94,-60 Z", "#c8f4ff") + path("M96,-104 L124,-84 L108,-62 L94,-60 Z", "#ffffff") + path("M108,-62 L130,-40 L112,-4 L98,-22 Z", "#8fd0ff") + path("M100,-88 L104,-90 L102,-50 L98,-52 Z", "#fff") + path("M96,-104 L124,-84 L130,-40 L112,-4 L98,-22 L94,-60 Z", "none", 6)
    f.part("mirror", m, 112, -54, "part", 0, 0, "body")


def giant():
    f = Foe(26, "gravel", 1.0, (6, -140), ROCK[0], view=(-150, -190, 310, 230))
    foot = shape("M-24,-18 C-30,2 -30,14 -24,20 C-6,26 18,26 26,18 C32,2 24,-12 18,-20 Z", ROCK, 7, line("M-8,0 L-4,18", ROCK[1], 4))
    f.image("foot", foot, 0, -16)
    f.put("foot", "leg", 30, -22, 3.14, .5, c=0xB8B8D0)
    f.put("foot", "leg", -30, -20, 0, .5)
    hand = shape("M-6,0 C-18,10 -20,26 -12,38 L10,38 C18,24 16,8 8,0 Z", ROCK, 7) + shape("M-30,40 C-34,22 -10,18 6,22 C26,28 32,48 22,62 C8,74 -18,72 -28,58 Z", ("#a8a8dc", "#6464a4", "#e8ecff"), 7.5, line("M-6,28 L-2,44 L-10,56 M12,30 L10,44", "#6464a4", 5)) + crystal(16, 32, 26, 7, 50, CYAN)
    f.part("arm2", at(52, -96, hand, -12), 52, -96, "arm", 3.1, 2.2, c=0xC0C0D8)
    d = "M-56,-44 C-66,-74 -58,-108 -28,-118 C2,-126 46,-122 58,-96 C68,-70 62,-44 48,-34 C20,-24 -34,-24 -56,-44 Z"
    f.part("body", shape(d, ROCK, 8, line("M-20,-116 L-28,-92 L-8,-78 L-18,-54 M58,-84 L34,-74 L38,-50 M-8,-78 L14,-84", ROCK[1], 6) + dots("#a8a8dc", (-40, -64, 10, 8), (24, -40, 10, 6)) + shine(-34, -104, 12, 6, -30, .4)) + crystal(-34, -108, 40, 10, -24, CYAN) + crystal(-14, -114, 30, 8, -4, VIOLET), 0, -36, "breath", .025)
    f.part("jaw", shape("M0,-92 C18,-84 44,-84 60,-94 C62,-76 46,-68 30,-68 C14,-68 0,-76 0,-92 Z", ROCK, 6.5) + fangs((16, -86, 11, -13), (42, -86, 11, -13)), 14, -90, "jaw", .2, 6, "body")
    f.part("head", shape("M-10,-108 C-14,-136 12,-148 34,-146 C58,-144 72,-128 68,-104 C62,-88 40,-84 24,-84 C4,-84 -8,-92 -10,-108 Z", ROCK, 7.5, line("M36,-146 L30,-132 L42,-126", ROCK[1], 5) + path("M4,-124 C20,-116 46,-116 64,-126 L62,-134 C40,-128 20,-128 6,-134 Z", ROCK[1])), 28, -92, "head", .25, 2.5, "body")
    f.eye(16, -112, 11, "head", 0, .42, 0x9FF4FF)
    f.eye(46, -113, 10.5, "head", 0, .42, 0x9FF4FF)
    f.part("arm", at(-52, -100, hand, 8, 1.05), -52, -100, "arm", 0, 2.3)
    # The heap that it is after it falls apart. Two eyes still look out of it.
    s = lambda x, y, k, c: at(x, y, shape("M-26,6 C-30,-12 -16,-26 2,-26 C20,-26 30,-12 28,4 C26,18 12,24 -4,22 C-16,22 -24,16 -26,6 Z", c, 6.5, line("M-8,-8 L2,0 L-2,8", c[1], 4)), 0, k)
    f.part("pile", s(-46, -18, 1.0, ROCK) + s(48, -16, .95, ROCK) + s(20, -46, .9, ROCK) + s(-16, -44, 1.0, ("#a8a8dc", "#6464a4", "#e8ecff")) + crystal(-40, -34, 40, 10, -30, CYAN) + s(0, -16, 1.2, ("#a8a8dc", "#6464a4", "#e8ecff")) + crystal(40, -30, 32, 9, 24, VIOLET), 0, 0, "pile", .02, 1.5)
    f.eye(-6, -20, 9, "pile", 0, .2, 0x9FF4FF)
    f.eye(16, -20, 9, "pile", 0, .2, 0x9FF4FF)


def wisp():
    v = ("#fff08a", "#ffb02a", "#ffffff")
    f = Foe(27, "wisp", 0.48, (2, -132), v[0])
    f.glow(0, -66, 100, 0xFFE060, .4)
    spike = path("M-7,0 L0,-34 L7,0 Z", "#fff08a", 6)
    f.part("rays", "".join(at(0 + math.sin(a) * 40, -64 - math.cos(a) * 40, spike, a * 57.3) for a in [i * math.pi / 4 + .39 for i in range(8)]), 0, -64, "spin", .8, .1)
    f.part("body", shape(star(0, -64, 46, 41, 9, .2, 1, .7), v, 7.5, oval(-4, -58, 28, 26, "#fffbe0")), 0, -64, "breath", .07)
    f.part("mouth", path("M-10,-52 C0,-46 18,-46 28,-54 C28,-38 16,-34 10,-34 C0,-34 -10,-42 -10,-52 Z", DARK, 5), 10, -50, "mouth", .45, 0, "body")
    f.eye(-8, -72, 13, "body", 0, 0, 0xFFFFFF, "#ffb02a")
    f.eye(20, -72, 12, "body", 0, 0, 0xFFFFFF, "#ffb02a")
    hand = oval(0, 0, 13, 13, v[0], 6.5) + line("M8,-6 L18,-12 M10,2 L21,2", INK, 5)
    f.part("hand", at(60, -58, hand), 60, -58, "float", 7, 4)
    f.part("hand2", at(-58, -56, hand, 180), -58, -56, "float", 7, 4.6)
    f.part("tuft", path("M-8,-104 L4,-140 L6,-122 L20,-130 L10,-102 Z", "#fff08a", 6), 2, -104, "sway", .12, .6, "body")


def draw():
    mite()
    ray()
    giant()
    wisp()
