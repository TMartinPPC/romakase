"""What all monsters share: eyes, lids, signs over the head, effects of the weapons, and the things that they throw."""
from foe_kit import *

_hi = oval(-3.4, -4, 3.4, 3.6, "#fff") + oval(3, 4, 1.7, 1.7, "#fff", 0, 'opacity=".8"')
PUPILS = [
    oval(0, 0, 9, 10, INK) + _hi,
    path("M0,-14 C7,-5 7,5 0,14 C-7,5 -7,-5 0,-14 Z", INK) + oval(-2, -6, 2, 3, "#fff"),
    path(box(-12, -5.5, 24, 11, 5.5), INK) + oval(-6, -2, 2.6, 2.2, "#fff"),
    oval(0, 0, 13, 13, "#c4342f") + oval(0, 0, 8.5, 8.5, "#ff7a3d") + oval(0, 0, 4, 4, "#fff6c8") + oval(-6, -7, 3, 2.4, "#fff", 0, 'opacity=".8"'),
    oval(0, 0, 4.6, 5, INK) + oval(-1.4, -1.8, 1.5, 1.5, "#fff"),
    oval(0, 0, 13, 13.5, "#7a4bd0") + oval(0, 0, 8, 9, INK) + _hi,
]


class Shared:
    def __init__(s, name, scale, view):
        s.name, s.scale, s.view, s.images = name, scale, view, []
        SHARED.append(s)

    def add(s, name, body, x=0, y=0):
        s.images.append((name, body, (x, y)))


def shared():
    e = Shared("fo_eyes", 1.3, (-30, -30, 60, 60))
    e.add("fo_ball", oval(0, 0, 20, 20, "#ffffff", 6.5) + path("M-17,6 A17,17 0 0,0 17,6 A19,22 0 0,1 -17,6 Z", INK, 0, INK, 'opacity=".16"'))
    e.add("fo_lid", path("M-20,-2 A20,20 0 0,1 20,-2 C20,20 12,20 0,20 C-12,20 -20,20 -20,-2 Z", "#ffffff") + line("M-20,3 C-20,17 -11,20 0,20 C11,20 20,17 20,3", INK, 5.5) + path("M-20,0 A20,20 0 0,1 20,0", "none", 5.5), 0, -20)
    for i, p in enumerate(PUPILS):
        e.add(f"fo_pup{i}", p)
    e.add("fo_shut", line("M-15,-2 C-9,9 9,9 15,-2 M-12,4 L-16,9 M12,4 L16,9", INK, 6))
    e.add("fo_wince", line("M-11,-11 L9,0 L-11,11", INK, 7))
    e.add("fo_dizzy", line("M0,0 C4,-4 8,2 3,6 C-4,10 -11,3 -8,-5 C-4,-14 12,-13 14,-1", INK, 5))

    m = Shared("fo_marks", 1.0, (-70, -70, 140, 140))
    m.add("fo_wow", path("M-9,-46 L9,-46 L5,-14 L-5,-14 Z", "#ffc83b", 7) + oval(0, -1, 6.5, 6.5, "#ffc83b", 6), 0, 0)
    m.add("fo_what", line("M-13,-34 C-12,-52 14,-52 13,-34 C12,-22 0,-24 0,-13", INK, 17) + oval(0, 0, 8, 8, INK) + line("M-13,-34 C-12,-52 14,-52 13,-34 C12,-22 0,-24 0,-13", "#9be8ff", 7) + oval(0, 0, 4, 4, "#9be8ff"), 0, 0)
    m.add("fo_zed", line("M-10,-12 L10,-12 L-10,12 L10,12", INK, 15) + line("M-10,-12 L10,-12 L-10,12 L10,12", "#d8e8ff", 6.5))
    m.add("fo_star", path(star(0, 0, 20, 9, 5, -1.57), "#ffe08a", 6) + shine(-5, -6, 4, 3))
    m.add("fo_note", line("M8,16 V-20 L22,-14", INK, 14) + oval(0, 18, 12, 9, INK) + line("M8,16 V-20 L22,-14", "#ffe08a", 6) + oval(0, 18, 8, 5.5, "#ffe08a"), 4, 0)
    m.add("fo_crown", path("M-26,10 L-30,-20 L-14,-6 L0,-28 L14,-6 L30,-20 L26,10 C10,16 -10,16 -26,10 Z", "#ffc83b", 6.5) + path("M-26,10 C-10,16 10,16 26,10 L27,2 C10,8 -10,8 -27,2 Z", "#d98a1e") + oval(0, -2, 5, 5, "#ff4f64", 3) + oval(-17, 0, 3.6, 3.6, "#5ce1ff", 3) + oval(17, 0, 3.6, 3.6, "#5ce1ff", 3), 0, 12)
    m.add("fo_scar", line("M-10,-16 L8,16 M-12,-2 L2,-8 M-6,12 L10,4", INK, 5))

    f = Shared("fo_effects", 0.9, (-90, -110, 180, 170))
    f.add("fo_ice", path("M-62,40 L-70,-30 L-44,-78 L-6,-92 L46,-80 L70,-34 L64,38 L20,48 L-30,50 Z", "#aee9ff", 7, INK, 'fill-opacity=".62"') + path("M-62,40 L-52,-22 L-44,-78 M-52,-22 L10,-40 L46,-80 M10,-40 L20,48 M10,-40 L70,-34", "none", 3.5, "#ffffff", 'opacity=".75"')
          + path("M-46,-14 L-36,-62 L-22,-68 L-34,-10 Z", "#ffffff", 0, INK, 'opacity=".8"'), 0, 46)
    f.add("fo_bubble", oval(0, 0, 72, 72, "#bff6ff", 0, 'opacity=".22"') + oval(0, 0, 69, 69, "none", 0, 'stroke="#e8feff" stroke-width="7" opacity=".9"') + oval(0, 0, 63, 63, "none", 0, 'stroke="#ff9be0" stroke-width="4" opacity=".55"')
          + line("M-48,-24 C-42,-40 -30,-50 -16,-54", "#ffffff", 10) + oval(38, 34, 8, 6, "#fff", 0, 'opacity=".8"'))
    f.add("fo_flame", path("M0,30 C-26,30 -34,8 -24,-12 C-20,-4 -14,-4 -12,-8 C-16,-30 -2,-46 10,-60 C10,-40 30,-26 30,-2 C30,20 18,30 0,30 Z", "#ff7a2a", 6) + path("M2,28 C-14,28 -18,12 -10,-2 C-6,4 -2,0 0,-14 C8,-6 18,2 17,14 C16,24 10,28 2,28 Z", "#ffd84a") + oval(2, 18, 6, 8, "#fff6c8"), 0, 28)
    f.add("fo_glue", path("M-60,-14 C-50,-40 46,-42 60,-12 C66,6 54,18 48,6 C44,-4 38,2 38,20 C38,38 22,36 22,18 C22,4 12,6 10,24 C8,42 -10,40 -10,20 C-10,4 -22,6 -24,16 C-28,34 -42,28 -40,8 C-40,-4 -48,0 -52,8 C-62,12 -64,-2 -60,-14 Z", "#ff9be0", 6, INK, 'fill-opacity=".92"') + shine(-26, -20, 18, 6, -8, .8), 0, -8)

    b = Shared("fo_bads", 1.0, (-90, -90, 180, 180))
    # A shot, which the code tints. The bright warm edge says that it hurts.
    b.add("fo_shot", oval(0, 0, 21, 21, INK) + oval(0, 0, 17.5, 17.5, "#ffe08a") + oval(0, 0, 13.5, 13.5, "#ff5a4a") + oval(-3, -4, 7, 6, "#ffd0b8"))
    b.add("fo_stone", shape("M-26,6 C-30,-12 -16,-28 2,-28 C20,-28 30,-14 28,4 C26,22 12,28 -4,26 C-16,26 -24,18 -26,6 Z", ("#c98e60", "#8a4a34", "#ffd0a0"), 6, line("M-10,-10 L0,-2 L-4,8 M12,-12 L14,0", "#8a4a34", 4)))
    b.add("fo_snow", oval(0, 0, 24, 24, INK) + oval(0, 0, 19, 19, "#a8d8f8") + oval(-3, -4, 14.5, 14, "#ffffff"))
    b.add("fo_thorn", path("M-30,-7 L30,0 L-30,7 L-20,0 Z", "#ffe6a8", 6) + path("M-26,0 L20,0 L-28,6 Z", "#ff7a4a"))
    b.add("fo_quill", path("M-34,0 C-20,-16 14,-14 36,0 C14,14 -20,16 -34,0 Z", "#ffe08a", 6) + line("M-40,0 L30,0", "#d9592f", 4) + line("M-12,-10 L-4,0 L-12,10 M6,-10 L14,0 L6,9", "#d9592f", 3))
    b.add("fo_puff", oval(-24, 8, 30, 26, "#ffffff", 0, 'opacity=".8"') + oval(22, 10, 32, 26, "#ffffff", 0, 'opacity=".8"') + oval(0, -14, 34, 30, "#ffffff", 0, 'opacity=".9"') + oval(-10, -22, 14, 10, "#ffffff"))
    b.add("fo_blot", path("M-70,4 C-76,-26 -50,-30 -40,-44 C-26,-62 -6,-46 12,-56 C34,-66 46,-46 58,-32 C78,-20 76,6 62,18 C58,40 34,36 20,48 C2,60 -14,44 -32,48 C-56,48 -54,26 -70,4 Z", "#ffffff") + path("M-52,-8 C-50,-28 -30,-34 -18,-38 C-28,-24 -40,-20 -52,-8 Z", "#ffffff", 0, "#fff", 'opacity=".6"'))
    b.add("fo_ringo", oval(0, 0, 78, 78, "none", 0, 'stroke="#ffffff" stroke-width="9"') + oval(0, 0, 68, 68, "none", 0, 'stroke="#ffffff" stroke-width="7" opacity=".4"'))
    b.add("fo_mark", oval(0, 0, 80, 80, "#ff5a3a", 0, 'opacity=".28"') + oval(0, 0, 76, 76, "none", 0, 'stroke="#ffd24a" stroke-width="8" stroke-dasharray="34 17"') + oval(0, 0, 52, 52, "none", 0, 'stroke="#ff5a3a" stroke-width="5" opacity=".8"'))
    b.add("fo_shroom", path("M-18,60 C-12,40 -12,22 -10,6 L12,6 C12,24 14,42 20,60 C8,66 -8,66 -18,60 Z", "#fff1cf", 6) + shape("M-52,10 C-54,-30 -26,-56 2,-56 C32,-56 54,-28 52,10 C30,20 -30,20 -52,10 Z", ("#ff7a59", "#c23f4f", "#ffd0a0"), 6, dots("#fff3cf", (-20, -26, 11, 9), (18, -34, 9, 7), (30, -4, 8, 6), (-36, 0, 7, 5))), 0, 62)
    b.add("fo_light", '<radialGradient id="fo_soft"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".35" stop-color="#fff" stop-opacity=".55"/><stop offset=".7" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><circle r="64" fill="url(#fo_soft)"/>')
    b.add("fo_seed", path("M-24,0 C-20,-18 8,-20 26,0 C8,20 -20,18 -24,0 Z", "#ffb84a", 6) + path("M-18,4 C-8,14 8,12 18,2 C6,6 -8,8 -18,4 Z", "#d9592f") + shine(-6, -6, 7, 3.5, -10))
    b.add("fo_bolt", path("M-44,6 L-12,-14 L-10,-2 L44,-10 L10,14 L8,2 Z", "#fff6a8", 6))
    b.add("fo_drop", path("M0,-30 C10,-12 20,0 20,12 C20,24 10,30 0,30 C-10,30 -20,24 -20,12 C-20,0 -10,-12 0,-30 Z", "#ffffff", 6) + oval(-6, 12, 5, 8, "#fff"))
    b.add("fo_can", shape(box(-20, -24, 40, 48, 8), STEEL, 6, path("M-20,-10 H20 V12 H-20 Z", "#ff6b4a")) + line("M-20,-18 H20 M-20,18 H20", INK, 3))
    b.add("fo_tooth", path("M-16,-20 C-6,-26 6,-26 16,-20 C18,0 10,24 0,28 C-10,24 -18,0 -16,-20 Z", "#fff6dc", 6))
    b.add("fo_spit", path("M-40,0 C-24,-6 -16,-20 4,-20 C20,-20 28,-10 28,0 C28,12 20,20 4,20 C-16,20 -24,6 -40,0 Z", "#ffffff", 6) + oval(8, -6, 8, 5, "#ffffff"))

    d = Shared("fo_ground", 1.0, (-90, -70, 180, 110))
    d.add("fo_mound", path("M-44,8 C-40,-4 -32,-8 -26,-20 C-18,-34 14,-36 24,-20 C30,-10 40,-4 46,8 C30,18 -28,18 -44,8 Z", "#ffffff", 6.5) + path("M-44,8 C-28,18 30,18 46,8 C44,2 38,-2 34,-4 C20,8 -20,8 -34,-2 C-38,0 -42,4 -44,8 Z", INK, 0, INK, 'opacity=".22"') + line("M-8,-22 L-14,-10 M10,-18 L16,-6", INK, 4) + oval(-30, 6, 6, 5, "#ffffff", 4) + oval(32, 9, 7, 5, "#ffffff", 4), 0, 8)
    d.add("fo_hole", oval(0, 0, 56, 26, INK) + oval(0, 3, 48, 20, "#3a2430") + oval(0, 8, 36, 12, "#1d1420"))
