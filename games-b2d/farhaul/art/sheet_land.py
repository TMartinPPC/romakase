"""What stands on the 30 planets, the places, and small things. It also writes src/land_table.blood, the table of all of it."""
import sys
from pathlib import Path

from kit import Page
from la_land_bits import LIST, MOVES, SORTS, TINTS
import la_land_1  # noqa: F401
import la_land_marks
for more in ("la_land_2", "la_land_3", "la_land_4", "la_land_5"):
    if (Path(__file__).parent / f"{more}.py").exists():
        __import__(more)
if (Path(__file__).parent / "la_land_places.py").exists():
    import la_land_places
else:
    la_land_places = None


def main(out):
    layers, props = [], []
    for k, p in enumerate(LIST):
        s = p["scale"]
        page = Page(out, f"p{k:03}", "-280 -340 560 400", s)
        first = len(layers)
        for i, l in enumerate(p["layers"]):
            x, y = l.at
            body = f'<g transform="translate({x},{y})">{l.body}</g>' if (x or y) else l.body
            page.add(f"{p['name']}.{i}", body, f"{x},{y}")
            layers.append(f"    LaLayer {{ tint: {TINTS.index(l.tint)}, moves: {MOVES.index(l.move)}, x: {x:.1f}, y: {y:.1f} }}")
        page.save()
        props.append(f"    LaProp {{ land: {p['land']}, sort: {SORTS.index(p['sort'])}, only: {p['only']}, many: {p['many']}, from: {first}, layers: {len(p['layers'])}, r: {p['r']:.1f}, wide: {p['wide']:.1f}, sway: {p['sway']:.3f} }}")
    la_land_marks.make(out)
    if la_land_places:
        la_land_places.make(out)
    text = f"""/// The table of all that stands on the planets. art/sheet_land.py writes this file: do not change it by hand.
namespace game

/// `sort`: 0 a landmark, 1 large, 2 middle, 3 small, 4 on the edge of the stones, 5 in the deep. `only` is the one planet that has it, or 99.
@derive(Copy)
struct LaProp {{ land: u32, sort: u32, only: u32, many: u32, from: u64, layers: u64, r: f32, wide: f32, sway: f32 }}
/// `tint`: {', '.join(f'{i} {t or "none"}' for i, t in enumerate(TINTS))}. `moves`: {', '.join(f'{i} {t or "none"}' for i, t in enumerate(MOVES))}.
@derive(Copy)
struct LaLayer {{ tint: u32, moves: u32, x: f32, y: f32 }}
const LA_PROPS: u64 = {len(LIST)}
const LA_PROP_NAME: [str; {len(LIST)}] = [
""" + "\n".join(f'    "{p["name"]}"' for p in LIST) + f"\n]\nconst LA_PROP: [LaProp; {len(LIST)}] = [\n" + "\n".join(props) + f"\n]\nconst LA_LAYER: [LaLayer; {len(layers)}] = [\n" + "\n".join(layers) + "\n]\n" + la_land_marks.table()
    f = Path(__file__).parent.parent / "src/land_table.blood"
    if not f.exists() or f.read_text() != text:
        f.write_text(text)
    print(len(LIST), "things,", len(layers), "layers")


main(sys.argv[1])
