"""Drop CSS rules (or selectors) in build-page.py whose .ctc-* classes no longer appear in the built page markup.
Usage: python3 -I products/corporate-training/tools/prune-css.py <build-page.py> <built.html>"""
import re, sys
builder, html = sys.argv[1], open(sys.argv[2]).read()
body = re.sub(r"<style>.*?</style>", "", html, flags=re.S)
used = set()
for cl in re.findall(r'class="([^"]+)"', body):
    used.update(cl.split())
s = open(builder).read()
a = s.index('CSS = r"""') + len('CSS = r"""'); b = s.index('\n"""\n\nH = []')
out, dropped = [], 0
for line in s[a:b].split("\n"):
    m = re.match(r"^(\s*)([^{}@/][^{]*)\{(.*)$", line)
    if not m:
        out.append(line); continue
    ind, sel, rest = m.groups()
    parts = sel.split(",")
    keep = [x for x in parts if all(c in used for c in re.findall(r"\.(ctc-[\w-]+)", x))]
    if not keep:
        dropped += 1; continue
    if len(keep) != len(parts):
        line = ind + ",".join(keep) + "{" + rest
    out.append(line)
open(builder, "w").write(s[:a] + "\n".join(out) + s[b:])
print("dropped", dropped)
