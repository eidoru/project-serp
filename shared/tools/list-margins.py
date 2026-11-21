#!/usr/bin/env python3
"""Make margin/padding on list classes beat the theme reset (user, 2026-11-20).

The page CSS resets lists with `.ctc-page ul,.ctc-page ol{margin:0;padding:0}` (needed against Avada's own list styles),
and that (0,1,1) rule beats a single-class rule such as `.ctc-agbar{margin-bottom:28px}` (0,1,0). For every rule whose
whole selector is one class used on a <ul>/<ol> in the built page, this moves only its margin/padding declarations into
a second rule `.ctc-page .class{…}` right after it, so the other declarations keep their low specificity and container
queries can still override them. Idempotent (skips rules already followed by their `.ctc-page` twin).

Usage: python3 -I shared/tools/list-margins.py countries/<Country>/corporate-training/build-page.py <built.html>"""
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
lists = set()
for cl in re.findall(r'<(?:ul|ol)\b[^>]*\bclass="([^"]+)"', body):
    lists.update(c for c in cl.split() if c.startswith(X + "-"))
s = open(builder).read()
a, b = css_block(s)
out, n = [], 0
for line in s[a:b].split("\n"):
    m = re.match(r"^(\s*)\.(" + X + r"-[\w-]+)\{(.*)\}\s*$", line)
    if m and m.group(2) in lists and re.search(r"(^|;)\s*(margin|padding)", m.group(3)):
        ind, cls, decl = m.groups()
        parts = [d for d in decl.split(";") if d.strip()]
        mp = [d for d in parts if re.match(r"\s*(margin|padding)", d)]
        rest = [d for d in parts if d not in mp]
        if rest:
            out.append(f"{ind}.{cls}{{{';'.join(rest)}}}")
        out.append(f"{ind}.{X}-page .{cls}{{{';'.join(mp)}}}")
        n += 1
        continue
    out.append(line)
open(builder, "w").write(s[:a] + "\n".join(out) + s[b:])
print("list classes:", len(lists), "rules split:", n)
