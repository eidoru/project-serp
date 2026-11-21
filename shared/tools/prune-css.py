"""Drop CSS rules (or selectors) in build-page.py whose .<prefix>-* classes (prefix from the page wrapper: lt, ct, ctc) no longer appear in the built page markup.
Usage: python3 -I shared/tools/prune-css.py <build-page.py> <built.html>"""
import re, sys
def page_prefix(html):
    """The product's class prefix from the page wrapper: lt (Lunch Talks), ct (Customized), ctc (courses)."""
    m = re.search(r'class="([a-z]+)-page\b', html)
    if not m:
        sys.exit("no <div class=\"<prefix>-page\"> wrapper found in the built page")
    return m.group(1)
def css_block(s):
    """The builder's CSS string: CSS = r\"\"\" … \"\"\" followed by H = [] (the course builder's layout; the starter builders use it too)."""
    try:
        return s.index('CSS = r"""') + len('CSS = r"""'), s.index('\n"""\n\nH = []')
    except ValueError:
        sys.exit("this builder has no CSS = r\"\"\"…\"\"\" block followed by H = []: the tool can't edit it")
builder, html = sys.argv[1], open(sys.argv[2]).read()
X = page_prefix(html)
body = re.sub(r"<style>.*?</style>", "", html, flags=re.S)
used = set()
for cl in re.findall(r'class="([^"]+)"', body):
    used.update(cl.split())
s = open(builder).read()
a, b = css_block(s)
out, dropped = [], 0
for line in s[a:b].split("\n"):
    m = re.match(r"^(\s*)([^{}@/][^{]*)\{(.*)$", line)
    if not m:
        out.append(line); continue
    ind, sel, rest = m.groups()
    parts = sel.split(",")
    keep = [x for x in parts if all(c in used for c in re.findall(r"\.(" + X + r"-[\w-]+)", x))]
    if not keep:
        dropped += 1; continue
    if len(keep) != len(parts):
        line = ind + ",".join(keep) + "{" + rest
    out.append(line)
open(builder, "w").write(s[:a] + "\n".join(out) + s[b:])
print("dropped", dropped)
