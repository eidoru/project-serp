#!/usr/bin/env python3
"""Cut each mock-up into one image per section, once (Stage 1), so later stages look at only the slice they need.

  python3 -I shared/tools/slice-mockups.py countries/<Country>/<product> [--min-gap 32] [--min-height 220]
      [--cuts N:y1,y2 …] [--dry-run]

Reads `templates/template-N.png`, finds the horizontal cuts between sections (a band of quiet rows, where nearly every pixel
is the background colour, or the background changing colour), and writes `templates/sections/template-N-sMM.png` plus `templates/sections/index.md`
(which y-range each slice covers). It never changes the mock-ups themselves. Check the cuts in index.md (or look at a slice).
Too many slices (a cut inside a section) → `--min-height 320`. Too few (busy or textured backgrounds) → `--quiet 0.93`.
A missed cut (a thin coloured divider line, India 2026-11-25) → `--cuts 2:544,1010` adds cuts at those rows of template-2.
Running it again replaces only the files in sections/. The slices are not kept in git (they can be remade).
Written 2026-11-21 (shared/archive/RESTRUCTURE-PLAN.md D4).
"""
import argparse, glob, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kti_images import read_png, write_png


def row_stats(row, ch, w):
    """(median colour, share of pixels close to it) over the middle 90% of the row."""
    x0, x1 = w // 20, w - w // 20
    step = max(1, (x1 - x0) // 200)
    px = [tuple(row[x * ch:x * ch + 3]) if ch >= 3 else (row[x * ch],) * 3 for x in range(x0, x1, step)]
    med = tuple(sorted(p[i] for p in px)[len(px) // 2] for i in range(3))
    close = sum(1 for p in px if max(abs(p[i] - med[i]) for i in range(3)) <= 14) / len(px)
    return med, close


def cuts(rows, w, h, ch, min_gap, min_height, quiet_share):
    stats = [row_stats(r, ch, w) for r in rows]
    quiet = [s[1] >= quiet_share for s in stats]
    candidates, y = [], 0
    while y < h:                                             # runs of quiet rows (background, maybe a little decoration)
        if quiet[y]:
            start = y
            while y < h and quiet[y]:
                y += 1
            if y - start >= min_gap:
                candidates.append((start + y) // 2)
        y += 1
    for y in range(1, h):                                    # the background changes colour between two quiet rows
        if quiet[y] and quiet[y - 1] and max(abs(a - b) for a, b in zip(stats[y][0], stats[y - 1][0])) > 10:
            candidates.append(y)
    out, last = [], 0
    for c in sorted(set(candidates)):
        if c - last >= min_height and h - c >= min_height // 2:
            out.append(c)
            last = c
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder"); ap.add_argument("--min-gap", type=int, default=32)
    ap.add_argument("--min-height", type=int, default=220); ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--quiet", type=float, default=0.97, help="share of a row that must match its main colour")
    ap.add_argument("--cuts", action="append", default=[], help="N:y1,y2 — extra cut rows for template-N")
    a = ap.parse_args()
    tdir = os.path.join(a.folder, "templates")
    files = sorted(glob.glob(os.path.join(tdir, "template-*.png")),
                   key=lambda p: int(re.search(r"(\d+)", os.path.basename(p)).group(1)))
    if not files:
        sys.exit(f"no template-N.png in {tdir}")
    sdir = os.path.join(tdir, "sections")
    if not a.dry_run:
        os.makedirs(sdir, exist_ok=True)
        for old in glob.glob(os.path.join(sdir, "template-*-s*.png")):
            os.remove(old)
    index = ["# Mock-up slices", "", f"Made by `shared/tools/slice-mockups.py` (min gap {a.min_gap}px, "
             f"min height {a.min_height}px). One image per section; the full mock-ups are one folder up.", "",
             "| Slice | From mock-up | Rows (y) | Height |", "|---|---|---|---|"]
    extra = {}
    for c in a.cuts:
        n, ys_ = c.split(":")
        extra.setdefault(int(n), []).extend(int(y) for y in ys_.split(","))
    total = 0
    for f in files:
        w, h, ch, rows = read_png(f)
        num = int(re.search(r"(\d+)", os.path.basename(f)).group(1))
        found = cuts(rows, w, h, ch, a.min_gap, a.min_height, a.quiet)
        ys = [0] + sorted(set(found + [y for y in extra.get(num, []) if 0 < y < h])) + [h]
        n = os.path.splitext(os.path.basename(f))[0]
        for i in range(len(ys) - 1):
            y0, y1 = ys[i], ys[i + 1]
            name = f"{n}-s{i + 1:02d}.png"
            index.append(f"| `{name}` | `{os.path.basename(f)}` | {y0}–{y1} | {y1 - y0}px |")
            if not a.dry_run:
                write_png(os.path.join(sdir, name), w, y1 - y0, ch, rows[y0:y1])
        total += len(ys) - 1
        print(f"{os.path.basename(f)}: {len(ys) - 1} slices at y = {', '.join(map(str, ys[1:-1])) or '(none)'}")
    if not a.dry_run:
        open(os.path.join(sdir, "index.md"), "w", encoding="utf-8").write("\n".join(index) + "\n")
    print(f"{total} slices{' (dry run, nothing written)' if a.dry_run else ' → ' + sdir}")


if __name__ == "__main__":
    main()
