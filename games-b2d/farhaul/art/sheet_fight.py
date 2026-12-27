"""The sheet of the ground: what the weapons shoot, the gadgets, bits that fly, treasure, and pictures for the screen."""
import math
import random
import sys

from kit import INK, Page, at, box, cel, line, oval, path, ring

OUT = sys.argv[1]


def poly(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def star(n, a, b, turn=-90.0):
    return poly([(math.cos(math.radians(turn + i * 180 / n)) * (a if i % 2 == 0 else b), math.sin(math.radians(turn + i * 180 / n)) * (a if i % 2 == 0 else b)) for i in range(2 * n)])


def gear(r, teeth, deep):
    pts = []
    for i in range(teeth):
        a = i / teeth * math.tau
        w = math.tau / teeth
        pts += [(math.cos(a) * r, math.sin(a) * r), (math.cos(a + w * .42) * (r + deep), math.sin(a + w * .42) * (r + deep)), (math.cos(a + w * .55) * r, math.sin(a + w * .55) * r)]
    return poly(pts)


def rivets(pts, c="#fff2c0", r=4):
    return "".join(oval(x, y, r, r, INK) + oval(x - 1, y - 1, r * .55, r * .55, c) for x, y in pts)


# ------------------------------------------------------------------------------------------------ what the weapons shoot
p = Page(OUT, "shots", "-120 -120 240 240", 0.6)
p.add("rivet", line("M-62,0 L-20,0", "#ffb52e", 16, 'opacity=".55"') + cel(box(-24, -9, 40, 18, 6), "#ffe08a", "#c98324", 7, -3, -4, "#fff8d8") + cel(box(8, -18, 18, 36, 8), "#ffd24a", "#b8691e", 7, -3, -5, "#fff8d8"))
p.add("bit", cel(ring(0, 0, 17, 14), "#ffc06a", "#c4502c", 7, -4, -4, "#fff0c0"))
p.add("saw", cel(gear(47, 11, 17), "#c9d7ea", "#6f80a6", 8, -7, -6, "#ffffff") + path(ring(0, 0, 28), "#e0703f", 7) + path(ring(-3, -3, 15), "#ffb27a") + oval(0, 0, 8, 8, INK) + line("M-34,-26 C-28,-36 -16,-42 -4,-43", "#fff", 6))
p.add("foam", path("M-34,14 C-54,8 -50,-20 -30,-20 C-26,-46 8,-48 16,-28 C42,-38 60,-6 40,10 C44,34 8,42 -4,28 C-18,40 -38,32 -34,14 Z", "#ff9be0", 8) + path("M-28,-14 C-22,-36 2,-38 10,-22", "none", 0) + oval(-14, -16, 14, 10, "#ffe0f7") + oval(18, -12, 9, 7, "#ffe0f7") + oval(2, 14, 11, 7, "#d966b8"))
p.add("rocket", path("M-46,-14 L-78,-30 L-66,0 L-78,30 L-46,14 Z", "#ffc83b", 7) + cel("M-50,-18 H22 C46,-18 62,-6 66,0 C62,6 46,18 22,18 H-50 Z", "#f1ece0", "#a99a9a", 8, -4, -7, "#ffffff", path("M24,-22 H70 V22 H24 Z", "#e0453a") + path("M24,-22 H70 V-8 H24 Z", "#ff7a5c") + path("M-30,-22 h10 v44 h-10 Z", "#ffc83b")) + line("M24,-17 V17", INK, 5) + oval(2, 0, 6, 6, INK))
p.add("needle", line("M-70,0 L-24,0", "#ff7a9a", 9, 'opacity=".5"') + path("M-28,-7 L18,-6 L46,0 L18,6 L-28,7 Z", "#ffd0dc", 6) + path("M-28,-7 L-14,-7 L-14,7 L-28,7 Z", "#d9365a", 5))
p.add("bubble", oval(0, 0, 54, 54, "#8ce8c8", 0, 'opacity=".34"') + f'<ellipse cx="0" cy="0" rx="54" ry="54" fill="none" stroke="{INK}" stroke-width="7" opacity=".75"/>' + f'<ellipse cx="0" cy="0" rx="47" ry="47" fill="none" stroke="#d8fff0" stroke-width="7"/>' + path("M-34,-16 C-30,-32 -18,-40 -6,-41", "none", 10, "#ffffff") + oval(26, 24, 7, 7, "#ffffff"))
p.add("bee", cel(ring(0, 0, 34, 27), "#ffd24a", "#d98a1e", 8, -5, -6, "#fff6c0", path("M-14,-34 h12 v68 h-12 Z M10,-34 h11 v68 h-11 Z", "#4a2f38")) + path("M-34,0 L-52,-5 L-52,5 Z", "#fff", 5) + oval(23, -8, 7, 9, "#fff", 4) + oval(25, -7, 3.4, 4.6, INK) + line("M20,-26 C24,-40 34,-42 38,-38", INK, 5))
p.add("wing", path("M0,0 C-26,-22 -20,-58 6,-54 C24,-50 20,-18 0,0 Z", "#e8fbff", 6, more='fill-opacity=".85"'), "0,0")
p.add("star", cel(star(5, 56, 27), "#ffe98a", "#e0a02c", 9, -5, -6, "#ffffff") + oval(-9, 0, 5, 8, INK) + oval(11, 0, 5, 8, INK) + path("M-6,14 C0,20 6,20 10,14", "none", 5))
p.add("flake", "".join(at(0, 0, line("M0,-46 V46 M-14,-34 L0,-20 L14,-34 M-14,34 L0,20 L14,34", INK, 17), i * 60) for i in range(3)) + "".join(at(0, 0, line("M0,-46 V46 M-14,-34 L0,-20 L14,-34 M-14,34 L0,20 L14,34", "#dff8ff", 8), i * 60) for i in range(3)))
# Bits without a colour of their own: white, so that the code gives them one.
p.add("puff", path("M-44,18 C-70,14 -66,-20 -44,-20 C-42,-48 -8,-54 2,-36 C16,-54 50,-40 44,-18 C70,-16 68,18 44,20 C34,42 6,42 -2,28 C-16,44 -42,38 -44,18 Z", "#fff") + path("M-44,18 C-16,28 24,16 44,-18 C70,-16 68,18 44,20 C34,42 6,42 -2,28 C-16,44 -42,38 -44,18 Z", "#d9d0dc"))
p.add("boom", path(star(9, 98, 52, 10), "#fff", 10) + path(star(9, 70, 36, 30), "#ffe9b0"))
p.add("flash", path("M0,-14 C30,-40 60,-34 104,-10 C70,-8 70,8 104,14 C60,36 30,40 0,14 C-10,8 -10,-8 0,-14 Z", "#fff") + path("M4,-7 C26,-20 46,-18 70,0 C46,18 26,20 4,7 Z", "#ffd873"), "0,0")
p.add("spark", path(star(4, 60, 12), "#fff"))
p.add("chunk1", cel("M-30,10 L-24,-20 L4,-28 L30,-8 L22,22 L-10,26 Z", "#ffffff", "#a89aa6", 8, -6, -7))
p.add("chunk2", cel("M-22,16 L-26,-8 L-4,-24 L24,-14 L20,18 Z", "#ffffff", "#a89aa6", 8, -5, -6))
p.add("leaf", path("M-34,6 C-20,-26 14,-28 36,-8 C20,18 -10,26 -34,6 Z", "#fff", 7) + line("M-24,4 C-6,-4 10,-6 24,-6", "#b8a8b8", 5))
p.add("drop", path("M0,-34 C14,-12 24,0 24,12 C24,28 12,36 0,36 C-12,36 -24,28 -24,12 C-24,0 -14,-12 0,-34 Z", "#fff", 7) + oval(-8, 12, 5, 8, "#ffffff"))
p.add("splat", "".join(oval(math.cos(i * .9) * (30 + 12 * (i % 3)), math.sin(i * .9) * (26 + 9 * (i % 2)), 17 - i % 4 * 2, 13 - i % 3 * 2, "#fff") for i in range(8)) + oval(0, 0, 38, 32, "#fff"))
p.add("ember", path("M0,-40 C8,-20 28,-14 26,10 C24,30 12,36 0,36 C-14,36 -26,28 -26,10 C-26,-4 -14,-10 -14,-22 C-6,-18 -2,-26 0,-40 Z", "#fff"))
p.save()

# ------------------------------------------------------------------------------------------------ gadgets that stand in the world
p = Page(OUT, "gear", "-150 -200 300 300", 0.6)
p.add("bomb", cel(ring(0, 0, 40, 40), "#ffc83b", "#c46a22", 9, -7, -8, "#fff3b0") + path("M-40,0 C-30,10 30,10 40,0 L40,8 C30,20 -30,20 -40,8 Z", INK) + path(box(-14, -56, 28, 20, 5), "#6f7f99", 7) + oval(-12, -8, 6, 9, INK) + oval(12, -8, 6, 9, INK) + line("M0,-56 C2,-74 18,-78 26,-70", INK, 7) + path("M-24,24 l10,-8 l8,12 l-10,8 Z M4,28 l10,-10 l10,10 l-10,9 Z", INK), "0,0")
p.add("fuse", path(star(7, 30, 13), "#fff3b0") + path(star(7, 18, 8, 20), "#ff8a3d"), "0,0")
legs = line("M-8,-34 L-46,2 M8,-34 L46,2 M0,-34 L0,10", INK, 21) + line("M-8,-34 L-46,2 M8,-34 L46,2 M0,-34 L0,10", "#6f7f99", 10)
p.add("turret_leg", legs + path(box(-26, -52, 52, 26, 9), "#4a5270", 7) + path("M-26,-44 h12 l-8,16 h-4 Z M2,-52 h12 l-14,26 h-12 Z M26,-46 v12 l-6,8 h-10 Z", "#ffc83b", 0) + path(box(-26, -52, 52, 26, 9), "none", 7), "0,0")
p.add("turret_head", path(box(20, -26, 58, 14, 4), "#9fb0c9", 7) + path(box(20, 4, 58, 14, 4), "#9fb0c9", 7) + cel("M-46,-22 C-46,-44 -20,-46 0,-42 C28,-40 36,-20 36,-4 C36,16 26,32 0,32 C-30,32 -46,22 -46,-2 Z", "#e0703f", "#8f3a2c", 8, -6, -7, "#ffc9a0") + oval(14, -10, 15, 16, "#fff", 6) + oval(19, -9, 7, 9, INK) + oval(21, -12, 2.5, 3, "#fff") + rivets([(-32, -22), (-34, 8), (-14, 22)]), "-4,0")
p.add("duck", cel("M-58,-22 C-66,-46 -52,-52 -40,-40 C-20,-34 0,-36 8,-48 C-4,-92 58,-100 56,-54 C54,-38 46,-30 48,-16 C50,16 20,28 -8,28 C-40,28 -54,8 -58,-22 Z", "#ffe08a", "#e09a2e", 9, -7, -8, "#fff9dc") + path("M50,-66 L88,-60 C88,-50 66,-44 52,-48 Z", "#ff8a3d", 7) + oval(32, -66, 8, 10, INK) + oval(35, -70, 3, 4, "#fff") + path("M-34,-10 C-20,-26 6,-22 10,-8 C0,8 -26,8 -34,-10 Z", "#ffca52", 6) + path(box(-22, 26, 34, 14, 5), "#9fb0c9", 7) + line("M12,33 h14 M26,24 v18", INK, 8), "0,36")
p.add("frog", cel("M-54,8 C-60,-26 -34,-38 -30,-42 C-34,-62 -8,-66 -4,-48 H8 C12,-66 38,-62 34,-42 C44,-36 62,-24 56,8 C52,24 -48,24 -54,8 Z", "#9be564", "#4c8f2f", 9, -6, -8, "#e8ffc0") + oval(-18, -46, 11, 11, "#fff", 6) + oval(22, -46, 11, 11, "#fff", 6) + oval(-16, -45, 5, 6, INK) + oval(24, -45, 5, 6, INK) + path("M-30,-14 C-12,2 18,2 34,-14", "none", 7) + path(box(-12, -30, 26, 12, 4), "#6f7f99", 6), "0,16")
p.add("post", path("M-20,6 L-14,-18 H14 L20,6 C10,14 -10,14 -20,6 Z", "#4a5270", 8) + path(box(-9, -84, 18, 70, 4), "#8f7fd6", 7) + path("M-9,-60 h18 v8 h-18 Z M-9,-40 h18 v8 h-18 Z", INK) + cel("M0,-118 L18,-98 L0,-76 L-18,-98 Z", "#fff2a8", "#e8a83a", 7, -3, -4, "#fff"), "0,0")
p.add("egg", cel("M0,-78 C32,-78 48,-34 46,-8 C44,20 22,30 0,30 C-22,30 -44,20 -46,-8 C-48,-34 -32,-78 0,-78 Z", "#fff1dc", "#d9a98c", 9, -7, -7, "#ffffff", path("M-60,-30 C-40,-44 -26,-20 -8,-32 C10,-44 26,-18 52,-34 V-12 C30,2 14,-20 -4,-8 C-24,4 -38,-16 -60,-8 Z", "#ff8fb0")) + oval(-16, -52, 7, 10, "#fff"), "0,20")
p.add("nest_hay", path("M-66,14 C-70,-6 -40,-10 0,-10 C40,-10 70,-6 66,14 C56,34 -56,34 -66,14 Z", "#c98e55", 8) + line("M-56,6 L-20,16 M-40,20 L0,8 M-10,22 L36,10 M20,22 L56,8 M-30,2 L10,20", "#8f5a36", 6) + line("M-50,14 L-14,4 M0,18 L44,18", "#ffd79a", 5), "0,20")
p.add("song", path(ring(0, 0, 62), "#2b2338", 9) + "".join(f'<ellipse cx="0" cy="0" rx="{r}" ry="{r}" fill="none" stroke="#574a6e" stroke-width="4"/>' for r in (50, 41, 32)) + path(ring(0, 0, 23), "#5ce1ff", 6) + path("M-5,8 V-12 L12,-16 V4", "none", 5) + oval(-9, 8, 6, 5, INK) + oval(8, 4, 6, 5, INK) + path("M-44,-22 C-36,-38 -24,-46 -10,-49", "none", 7, "#ffffff"), "0,0")
p.add("lamp_fire", path("M0,-86 C14,-52 48,-36 46,8 C44,36 22,48 0,48 C-24,48 -46,34 -46,8 C-46,-18 -28,-24 -26,-48 C-14,-40 -6,-58 0,-86 Z", "#ffb52e") + path("M2,-44 C8,-20 30,-10 28,14 C26,34 12,42 0,42 C-14,42 -28,32 -26,14 C-24,0 -12,-4 -12,-20 C-4,-16 0,-28 2,-44 Z", "#fff3b0"), "0,40")
p.save()

# ------------------------------------------------------------------------------------------------ pictures for the screen
p = Page(OUT, "hud", "-150 -100 300 200", 0.7)
p.add("tank", cel(box(-128, -26, 246, 52, 24), "#4a5270", "#2c3350", 9, -4, -5, "#8fa0cc") + path(box(-112, -15, 206, 30, 14), "#161a2e", 6) + path(box(114, -14, 20, 28, 6), "#ffc83b", 7) + path(box(-138, -18, 14, 36, 6), "#e0703f", 7), "0,0")
p.add("tank_shine", path(box(-106, -11, 196, 6, 3), "#ffffff", 0, more='opacity=".45"'), "0,0")
p.add("bag", cel("M-46,46 C-58,40 -56,-6 -46,-26 C-36,-44 36,-44 46,-26 C56,-6 58,40 46,46 C30,54 -30,54 -46,46 Z", "#c98e55", "#8a4f34", 9, -7, -7, "#ffe2b0") + path("M-22,-38 C-22,-70 22,-70 22,-38", "none", 9) + cel("M-50,-22 C-36,-48 36,-48 50,-22 C52,0 40,14 0,14 C-40,14 -52,0 -50,-22 Z", "#e0a562", "#b0703c", 8, -5, -6, "#fff0cc") + path(box(-10, 2, 20, 24, 5), "#ffc83b", 7) + path(box(-32, 26, 64, 18, 6), "#a5623c", 6), "0,0")
p.add("nose", cel("M-30,40 C-54,34 -52,8 -34,2 C-28,-26 -18,-56 4,-56 C26,-56 34,-24 40,2 C58,8 58,36 34,40 C24,48 14,42 4,42 C-8,42 -18,48 -30,40 Z", "#ffb0a0", "#d9685c", 9, -6, -7, "#fff") + oval(-14, 28, 9, 7, INK) + oval(20, 28, 9, 7, INK), "0,0")
p.add("pin", path("M0,44 L-24,4 C-46,-34 -22,-62 0,-62 C22,-62 46,-34 24,4 Z", "#fff", 9) + oval(0, -26, 17, 17, INK), "0,44")
p.add("ship_pin", cel("M-44,16 C-52,-18 -20,-34 0,-34 C34,-34 56,-12 60,8 C48,26 -38,30 -44,16 Z", "#ff8a3d", "#b84a2a", 9, -5, -6, "#ffe0b0") + path("M20,-22 C36,-18 46,-8 50,2 H22 Z", "#9be8ff", 6) + path("M-44,-4 L-66,-22 V26 L-44,14 Z", "#6f7f99", 7) + line("M-20,24 V38 M24,24 V38", INK, 8), "0,0")
p.add("gate_pin", path("M-36,40 V-6 C-36,-50 36,-50 36,-6 V40 Z", "#8c7bff", 9) + path("M-18,40 V0 C-18,-24 18,-24 18,0 V40 Z", INK), "0,0")
p.add("box_pin", cel(box(-36, -26, 72, 56, 8), "#e0a562", "#9a5c36", 9, -5, -6, "#ffe9c4") + line("M-36,-2 H36", INK, 7) + path(box(-9, -10, 18, 18, 4), "#ffc83b", 6), "0,0")
p.add("nest_pin", path("M-40,30 C-44,-10 -20,-36 0,-36 C20,-36 44,-10 40,30 C20,40 -20,40 -40,30 Z", "#d9365a", 9) + oval(-13, 0, 8, 10, "#fff") + oval(13, 0, 8, 10, "#fff") + oval(-11, 2, 4, 5, INK) + oval(11, 2, 4, 5, INK), "0,0")
p.add("note_pin", path(box(-32, -36, 64, 66, 8), "#9be8ff", 9) + line("M-16,-16 H16 M-16,0 H16 M-16,16 H4", INK, 7), "0,0")
p.add("help_pin", path(ring(0, 0, 38), "#ffb0d9", 9) + path("M0,24 C-30,4 -26,-20 -12,-20 C-4,-20 0,-14 0,-8 C0,-14 4,-20 12,-20 C26,-20 30,4 0,24 Z", "#e0457a"), "0,0")
p.add("boss_pin", cel("M-40,-8 C-44,-46 44,-46 40,-8 L30,12 V30 H-30 V12 Z", "#fff1dc", "#c9a58c", 9, -5, -6, "#fff") + oval(-16, -8, 10, 12, INK) + oval(16, -8, 10, 12, INK) + line("M-12,30 V18 M0,30 V18 M12,30 V18", INK, 6) + path("M-38,-26 L-52,-58 L-18,-40 Z M38,-26 L52,-58 L18,-40 Z", "#ffc83b", 7), "0,0")
p.add("ray", path("M0,0 L-26,-96 L26,-96 Z", "#fff"), "0,0")
p.save()
