#!/usr/bin/env python3
"""Diff two versions of page-copy.html for the browser (every product).

Usage:  python3 -I shared/tools/mkdiff.py old.html new.html [--chars] > diff.json
Output: {"ops": [[start, end, text], ...] (descending, character offsets), "len": N, "sha": sha256[:16] of new}

Default: a line diff (instant, even on a full redesign). --chars: a character diff (smallest ops; slow on big
changes, use `timeout 600`). Both formats are the same; apply with kti.apply() in the browser helpers.
Merged 2026-11-21 from Lunch Talks' mkdiff.py (chars) and Corporate Training's linediff.py (lines).
"""
import difflib, hashlib, json, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
if len(args) != 2:
    sys.exit(__doc__)
a = open(args[0], encoding="utf-8").read()
b = open(args[1], encoding="utf-8").read()
ops = []
if "--chars" in sys.argv:
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            ops.append([i1, i2, b[j1:j2]])
else:
    al = a.splitlines(keepends=True); bl = b.splitlines(keepends=True)
    off = [0]
    for line in al:
        off.append(off[-1] + len(line))
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, al, bl, autojunk=False).get_opcodes():
        if tag != "equal":
            ops.append([off[i1], off[i2], "".join(bl[j1:j2])])
ops.sort(key=lambda o: -o[0])
s = a
for x, y, t in ops:
    s = s[:x] + t + s[y:]
assert s == b, "diff does not rebuild the new file"
print(json.dumps({"ops": ops, "len": len(b), "sha": hashlib.sha256(b.encode()).hexdigest()[:16]}, ensure_ascii=False))
