"""Fast line-based diff in mkdiff.py's format: {"ops": [[start, end, text], ...] (descending), "len", "sha"} (char offsets).
Usage: python3 -I linediff.py old.html new.html > diff.json"""
import difflib, hashlib, json, sys
a = open(sys.argv[1], encoding="utf-8").read(); b = open(sys.argv[2], encoding="utf-8").read()
al = a.splitlines(keepends=True); bl = b.splitlines(keepends=True)
off = [0]
for l in al: off.append(off[-1] + len(l))
ops = []
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, al, bl, autojunk=False).get_opcodes():
    if tag != "equal":
        ops.append([off[i1], off[i2], "".join(bl[j1:j2])])
ops.sort(key=lambda o: -o[0])
s = a
for x, y, t in ops: s = s[:x] + t + s[y:]
assert s == b
print(json.dumps({"ops": ops, "len": len(b), "sha": hashlib.sha256(b.encode()).hexdigest()[:16]}, ensure_ascii=False))
