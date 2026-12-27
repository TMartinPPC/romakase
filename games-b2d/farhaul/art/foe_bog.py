"""The swamp: Mud Blob, Reed Stalker, Bubble Toad, Bog Lamp."""
from foe_kit import *

MUD = ("#a8765a", "#694239", "#f0c0a0")
REED = ("#a8c46a", "#64803f", "#f0ffb0")
TOAD = ("#6fc084", "#357058", "#d0ffc0")


def blob():
    f = Foe(44, "mudblob", 0.6, (2, -106), MUD[0], view=(-110, -130, 230, 150))
    d = "M-70,-10 C-78,-36 -50,-44 -44,-66 C-36,-92 -14,-98 8,-96 C34,-94 46,-76 50,-56 C58,-38 82,-32 74,-8 C54,6 -50,6 -70,-10 Z"
    f.part("body", shape(d, MUD, 8, dots(MUD[1], (-42, -18, 10, 6), (40, -14, 12, 6), (-24, -74, 7, 5)) + shine(-18, -84, 12, 5, -24) + dots("#c89478", (-50, -30, 5, 4), (52, -34, 5, 4))), 0, 0, "breath", .1)
    f.part("reed", line("M-18,-92 C-20,-110 -26,-116 -36,-120", INK, 9) + line("M-18,-92 C-20,-110 -26,-116 -36,-120", REED[0], 4) + path("M-24,-108 C-10,-120 0,-118 6,-112 C-4,-104 -14,-102 -24,-108 Z", REED[0], 5), -18, -92, "sway", .12, .7, "body")
    f.part("mouth", path("M-14,-40 C2,-32 28,-32 42,-42 C44,-18 26,-10 14,-10 C0,-10 -14,-18 -14,-40 Z", DARK, 6) + line("M-4,-36 V-24 M12,-33 V-18 M28,-35 V-24", MUD[0], 5), 14, -38, "mouth", .3, 0, "body")
    f.eye(-4, -62, 16, "body", 0, .12)
    f.eye(28, -62, 14, "body", 0, .12)
    f.part("drip", path("M-60,-16 C-62,-4 -58,4 -54,4 C-50,4 -50,-6 -50,-14 Z", MUD[0], 0), -55, -14, "sway", .05, .2)


def stalker():
    f = Foe(45, "stalker", 0.84, (12, -150), REED[0], view=(-120, -170, 260, 190))
    tall = lambda x, h, k: line(f"M{x},4 C{x + k * .3},{-h * .4} {x + k * .6},{-h * .7} {x + k},{-h}", INK, 10) + line(f"M{x},4 C{x + k * .3},{-h * .4} {x + k * .6},{-h * .7} {x + k},{-h}", REED[1], 4.5)
    cat = lambda x, y, a: at(x, y, path(box(-7, -28, 14, 34, 7), "#8a5240", 6) + line("M0,-28 V-40", INK, 5) + shine(-2.5, -14, 2, 9), a)
    f.part("reeds", tall(-34, 106, -8) + cat(-42, -100, -5) + tall(30, 118, 10) + cat(40, -112, 6) + tall(-16, 84, -20) + path("M10,4 C14,-40 30,-66 54,-78 C46,-50 30,-20 22,4 Z", REED[0], 6), 0, 0, "sway", .05, .3, keep=True)
    leg = tube("M0,0 C-6,14 2,24 -2,38", REED, 7, 5.5) + path("M-10,38 L14,38 L8,30 L-4,30 Z", REED[0], 5)
    f.image("leg", leg, 0, 0)
    f.put("leg", "leg", 12, -40, 3.14, .5, c=0xB8C0A8)
    f.put("leg", "leg", -8, -38, 0, .5)
    f.part("body", shape("M-18,-36 C-24,-60 -20,-84 -4,-98 L20,-98 C28,-80 26,-54 18,-36 C8,-28 -8,-28 -18,-36 Z", REED, 7, line("M-16,-52 C-4,-46 10,-46 22,-52 M-18,-68 C-4,-62 12,-62 24,-68 M-12,-84 C0,-78 12,-78 22,-84", REED[1], 4)), 0, -36, "sway", .05, .4)
    f.part("arm2", tube("M16,-86 C34,-84 40,-72 46,-62", REED, 7, 5.5), 16, -86, "arm", 3.1, .8, "body", c=0xC8D0B8)
    f.part("head", shape("M-20,-104 C-22,-128 0,-142 18,-140 C38,-136 60,-118 74,-104 C58,-90 32,-88 10,-88 C-8,-88 -18,-92 -20,-104 Z", REED, 7) + line("M42,-98 C54,-98 64,-100 72,-104", INK, 4.5), 4, -94, "head", .3, 2, "body")
    f.eye(14, -116, 14, "head", 0, .3, 0xFFF08A)
    f.eye(40, -112, 11, "head", 0, .3, 0xFFF08A)
    f.part("top", tall(-6, 0, 0) and path("M-4,-134 C-14,-152 -10,-162 -2,-168 C6,-156 8,-146 8,-136 Z M10,-136 C14,-152 26,-158 36,-156 C32,-144 26,-138 20,-134 Z", REED[1], 5.5), 4, -134, "sway", .1, .5, "head")
    # The long arm with the spear.
    f.part("arm", line("M-62,-72 L88,-72", INK, 12) + line("M-62,-72 L88,-72", "#c98e60", 5) + path("M84,-84 L122,-72 L84,-60 L92,-72 Z", "#fff1cf", 6) + path("M80,-76 L70,-88 L74,-72 L66,-60 Z", "#ff5f4f", 4.5) + tube("M-8,-86 C-20,-80 -14,-72 0,-72", REED, 8, 5.5), -6, -84, "slideq", 46, 0, "body")
    # What still looks out of the reeds while it hides.
    f.part("peek", oval(-2, -46, 13, 12, INK) + oval(20, -46, 12, 11, INK), 8, -46, "pile", 0, 1)
    f.eye(-2, -46, 9, "peek", 0, .3, 0xFFF08A, "#64803f")
    f.eye(20, -46, 8.5, "peek", 0, .3, 0xFFF08A, "#64803f")


def toad():
    f = Foe(46, "bubbletoad", 0.72, (0, -108), TOAD[0], view=(-130, -140, 270, 160))
    leg = shape("M-22,-22 C-40,-10 -42,8 -30,10 C-14,14 20,14 28,8 C26,-2 14,-4 8,-14 Z", TOAD, 7, line("M4,0 L10,10 M-10,2 L-8,12", TOAD[1], 4))
    f.image("leg", leg, 0, -12)
    f.put("leg", "leg", 54, -12, 3.1, .35, sx=-1, c=0xB0C8B8)
    f.put("leg", "leg", -46, -12, 0, .35)
    f.part("body", shape("M-66,-34 C-72,-70 -40,-88 0,-88 C42,-88 72,-68 66,-34 C62,-10 36,-4 0,-4 C-36,-4 -60,-12 -66,-34 Z", TOAD, 8, dots(TOAD[1], (-44, -58, 9, 7), (-22, -72, 7, 5), (44, -62, 8, 6)) + path("M-50,-16 C-40,-40 40,-40 54,-16 L50,4 L-50,4 Z", "#f0ffd0")), 0, -16, "breath", .06)
    f.part("throat", oval(18, -22, 26, 20, "#ffb8d8", 6) + shine(10, -30, 8, 5, -20, .8), 18, -24, "grow", .25, 0, "body")
    f.part("mouth", line("M-26,-48 C-6,-38 40,-38 62,-50", INK, 6), 18, -46, "low", 0, 0, "body")
    f.part("mouth2", oval(20, -46, 17, 14, INK) + oval(20, -44, 11, 8, DARK), 20, -46, "high", 0, 0, "body")
    lump = lambda x: shape(ring(x, -86, 21, 20), TOAD, 7)
    f.part("lumps", lump(-12) + lump(38), 13, -86, "head", .05, 2, "body")
    f.eye(-9, -88, 15, "lumps", 2, .22, 0xFFE86A)
    f.eye(41, -88, 14, "lumps", 2, .22, 0xFFE86A)


def boglamp():
    g = ("#b8ffc8", "#5fc89c", "#ffffff")
    f = Foe(47, "boglamp", 0.56, (0, -150), g[0], view=(-90, -170, 190, 190))
    f.glow(4, -62, 110, 0x8FFFB8, .4)
    f.part("tail", shape("M-26,-40 C-24,-16 -8,-10 -14,8 C6,4 26,-14 28,-40 Z", g, 6.5), 0, -40, "tail", .25, 4)
    f.part("body", shape("M-34,-64 C-36,-88 -14,-96 -8,-122 C4,-108 14,-112 18,-128 C36,-108 42,-86 38,-64 C34,-40 18,-32 2,-32 C-16,-32 -30,-40 -34,-64 Z", g, 7.5, oval(-2, -56, 24, 18, "#f0fff4")), 0, -44, "breath", .07)
    f.part("mouth", line("M-6,-52 C2,-45 14,-45 22,-52", INK, 5), 8, -50, "fix", up="body")
    f.eye(-7, -70, 12, "body", 0, .1)
    f.eye(22, -70, 11, "body", 0, .1)
    hand = shape("M-8,-4 C-10,8 0,14 8,8 C14,2 10,-8 0,-8 C-4,-8 -8,-8 -8,-4 Z", g, 5.5)
    f.part("hand", at(-42, -52, hand), -42, -52, "float", 5, 3)
    # An old lamp hangs from its hand.
    f.part("lamp", line("M52,-66 V-52", INK, 5) + path("M40,-52 H66 L62,-22 H44 Z", "#ffe08a", 6) + path("M36,-52 H70 L60,-62 H46 Z", "#8a5a48", 5.5) + path("M40,-22 H66 V-14 H40 Z", "#8a5a48", 5) + oval(53, -36, 5, 8, "#fff6dc") + at(52, -68, hand), 52, -68, "sway", .2, 1.0)


def draw():
    blob()
    stalker()
    toad()
    boglamp()
