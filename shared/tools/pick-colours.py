#!/usr/bin/env python3
"""Sample the main colours of mock-up PNGs (Stage 1: the palette for DESIGN.md → Build values).

  python3 -I shared/tools/pick-colours.py countries/<Country>/<product>/templates/*.png [--top 14] [--md] [--json]

Counts every 3rd pixel, groups near-identical colours, and prints the commonest with their share of the page.
Big shares are backgrounds; small but frequent saturated colours are the accents. Pick the palette from these
(no guessing by eye), then write it into DESIGN.md. --md prints a table to paste.
Written 2026-11-21 (shared/archive/RESTRUCTURE-PLAN.md D4).
"""
import colorsys, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kti_images import read_png


def kind(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    if l > 0.93:
        return "light / background"
    if l < 0.12:
        return "near black / text"
    if s < 0.15:
        return "grey"
    return "colour"


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="+"); ap.add_argument("--top", type=int, default=14)
    ap.add_argument("--md", action="store_true"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    files, top = a.files, a.top
    counts, total = {}, 0
    for f in files:
        w, h, ch, rows = read_png(f)
        for y in range(0, h, 3):
            row = rows[y]
            for x in range(0, w, 3):
                i = x * ch
                if ch >= 3:
                    r, g, b = row[i], row[i + 1], row[i + 2]
                else:
                    r = g = b = row[i]
                key = (r >> 3, g >> 3, b >> 3)                 # 32 levels per channel
                c = counts.setdefault(key, [0, 0, 0, 0])
                c[0] += 1; c[1] += r; c[2] += g; c[3] += b
                total += 1
    groups = []                                               # merge neighbours (within 2 levels per channel)
    for key, (n, sr, sg, sb) in sorted(counts.items(), key=lambda kv: -kv[1][0]):
        for g in groups:
            if all(abs(p - q) <= 2 for p, q in zip(g["key"], key)):
                g["n"] += n; g["s"] = [g["s"][0] + sr, g["s"][1] + sg, g["s"][2] + sb]
                break
        else:
            groups.append({"key": key, "n": n, "s": [sr, sg, sb]})
    out = []
    for g in sorted(groups, key=lambda g: -g["n"])[:top]:
        r, gg, b = (round(v / g["n"]) for v in g["s"])   # the average of the real pixels in the group
        out.append({"hex": f"#{r:02X}{gg:02X}{b:02X}", "share": round(100 * g["n"] / total, 2), "kind": kind(r, gg, b)})
    if a.json:
        print(json.dumps(out, indent=1))
    elif a.md:
        print("| Colour | Share of the mock-ups | Kind |\n|---|---|---|")
        for c in out:
            print(f"| `{c['hex']}` | {c['share']} % | {c['kind']} |")
    else:
        for c in out:
            print(f"{c['hex']}  {c['share']:6.2f} %  {c['kind']}")
    print(f"({len(files)} file(s), {total} pixels sampled; each hex is the average of its group)",
          file=sys.stderr)


if __name__ == "__main__":
    main()
