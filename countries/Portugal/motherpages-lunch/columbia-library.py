#!/usr/bin/env python3
"""Portugal · Lunch mother page · Tweaks 5 (2026-12-16): Columbia's topics on the saved page (a record of one round).

User, 2026-12-16: *"Follow how Columbia implemented its Lunch Talk Topics. Also, remove the search bar in the hero since
the adjacent section has a search bar. Also, replace the library to use Columbia's. This includes the category icons
should be in its separate section. Beautify them as well."*

Reads the page as saved (live 53, fetched through the bridge) and changes only these parts; everything else (the hero
photo tweaks, help cards, facts band, Get in Touch, the dial code) stays as saved:
  * hero: the search, its suggestions and the "Try:" chips go (Columbia Tweaks 1: the buttons under the intro)
  * area strip: the 8 area cards over the photo's foot → Columbia's page-width white band under the hero with the 17
    category tiles (its polished tiles: gradient squircle, ring, glow; chosen = solid colour, white icon), in
    Portugal's tones (DESIGN.md → AREAS)
  * library: the directory (areas down the left, numbered chips, dots) and the promo tile → Columbia's (Qatar's family
    catalogue): search band, the area pills in one scrolling row with arrows, fixed 216px talk cards, Pager B; banners
    in Portugal's blue / navy / orange on pale blue or sand
  * facts: the 8 group rows → the 17 areas (one area for the whole page: strip, pills and these rows)
  * CSS: the old directory, area-card and hero-search rules dropped; Columbia's strip and library rules added, with
    its green / amber / mint → Portugal's blue / orange / pale blue
  * script: Columbia's (the library, Pager B, one area for the page), Portugal's dial-code block kept
The talks: talk-catalogue.md (17 areas since this round), hrefs as the saved page links them.

  python3 -I countries/Portugal/motherpages-lunch/columbia-library.py <saved.html> <columbia-build.html> <out.html>
"""
import html as _h
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_cardart as ca

SAVED, COLB, OUT = sys.argv[1:4]
s = open(SAVED, encoding="utf-8").read()
col = open(COLB, encoding="utf-8").read()
x = "mlt"
e = lambda t: _h.escape(t, quote=False)
ea = lambda t: _h.escape(t, quote=True)
NB = "&nbsp;"

# ---------------------------------------------------------------- the talks: catalogue areas, the saved page's hrefs
HREF = {_h.unescape(n): u for u, n in re.findall(r'<a href="([^"]+)"[^>]*><span class="mlt-dn">\d+</span><span class="mlt-dt">(.*?)</span>', s)}
assert len(HREF) == 232, len(HREF)
CAT = {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "talk-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    m = re.match(r"\d+ · (.+?) \((\d+)\)", blk)
    k = re.search(r"Key (\w+) · Chip", blk).group(1)
    rows = [l.split("|")[1].strip() for l in blk.splitlines() if l.startswith("| ") and "`" in l]
    assert len(rows) == int(m.group(2)), blk[:40]
    CAT[k] = (m.group(1), rows)
# DESIGN.md → AREAS: Columbia's 17 (order, labels, icons) in Portugal's tones (the 8 group tones + the flag's red and green)
AREAS = [("leadership", "Leadership", "people", "#E8A21A"), ("communication", "Communication", "chat", "#14A3A0"),
         ("feedback", "Feedback", "thumbs-up", "#E8571E"), ("networking", "Networking", "network", "#7C4DDB"),
         ("productivity", "Productivity", "column-chart", "#1D4ED8"), ("learning", "Learning", "book", "#046A38"),
         ("mindset", "Mindset", "mindset", "#D63A7A"), ("wellbeing", "Well-being", "heart", "#D52B1E"),
         ("hr", "HR & Workplace", "briefcase", "#0F4B73"), ("project", "Project Management", "org-chart", "#22A15A"),
         ("sales", "Sales", "target", "#E8571E"), ("compliance", "Compliance", "shield-check", "#7C4DDB"),
         ("creativity", "Creativity", "bulb", "#E8A21A"), ("technology", "Technology", "monitor", "#1D4ED8"),
         ("ai", "AI & Digital", "robot", "#14A3A0"), ("customer", "Customer Service", "headset", "#D63A7A"),
         ("finance", "Finance", "coins", "#046A38")]
assert sorted(a[0] for a in AREAS) == sorted(CAT)
AR = [dict(key=f"a{i + 1}", name=lab, full=CAT[k][0], icon=icn, tone=t,
           talks=sorted(({"name": n, "url": HREF[n]} for n in CAT[k][1]), key=lambda t: t["name"].lower()))
      for i, (k, lab, icn, t) in enumerate(AREAS)]
N = sum(len(a["talks"]) for a in AR)
assert N == 232 and len({t["url"] for a in AR for t in a["talks"]}) == N

def art(name, tone, size=44):
    return (f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF")}</svg>')
def art_on(name, tone, on, size=40):
    g, g2, d = ("#FFFFFF", ca.mix(tone, "#FFFFFF", .55), tone) if on else (tone, ca.mix(tone, "#FFFFFF", .45), "#FFFFFF")
    return (f'<svg class="{x}-aic__{"on" if on else "off"}" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, d)}</svg>')

def swap(text, a, b, what):
    assert text.count(a) == 1, (what, text.count(a))
    return text.replace(a, b)
def cut(text, start, end, new, what):
    i = text.index(start)
    j = text.index(end, i) + len(end)
    assert text.count(start) == 1, what
    return text[:i] + new + text[j:]

# ---------------------------------------------------------------- hero: no search (the library's search is next to it)
s = cut(s, f'<div class="{x}-hs">', f'</p>\n<div class="{x}-btns">', f'<div class="{x}-btns">', "hero search")

# ---------------------------------------------------------------- the category tiles: a page-width band under the hero
tiles = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" aria-pressed="false" '
                f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics"><span class="{x}-aic">{art_on(a["icon"], a["tone"], False)}{art_on(a["icon"], a["tone"], True)}</span>'
                f'<span class="{x}-atl">{e(a["name"])}</span></button></li>' for a in AR)
s = cut(s, f'<div id="{x}-areas" class="{x}-areas">', '</ul></div></div>',
        f'<div id="{x}-areas" class="{x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2><ul class="{x}-cats">{tiles}</ul></div></div>', "areas")

# ---------------------------------------------------------------- the library: Columbia's (Qatar's family catalogue)
def talk_li(t, a):
    s_ = ea(f'{t["name"]} {a["name"]} {a["full"]}'.lower().replace(chr(8217), chr(39)))
    return f'<li data-area="{a["key"]}" data-s="{s_}"><a href="{t["url"]}" target="_blank" rel="noopener"><span class="{x}-tt">{e(t["name"])}</span></a></li>'
SRC = "".join(talk_li(t, a) for a in AR for t in a["talks"])
CHEV = lambda d: (f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                  f'stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="{d}"/></svg>')
SEARCH = ('<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
          'stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>')
LIB = (f'<div class="{x}-lvM">\n<div class="{x}-lvM__bar"><label class="{x}-field" role="search">{SEARCH}<span class="{x}-sr">Search the {N} topics</span>'
       f'<input class="{x}-mq" type="search" placeholder="Search within topics (e.g. leadership, communication, productivity)…" autocomplete="off"></label>'
       f'<p class="{x}-lvM__show" aria-live="polite"></p></div>\n'
       f'<div class="{x}-lvM__row"><button type="button" class="{x}-lvM__arr" data-dir="-1" aria-label="Scroll the areas left">{CHEV("m15 18-6-6 6-6")}</button>'
       f'<div class="{x}-lvM__chips" role="group" aria-label="Talk areas"></div>'
       f'<button type="button" class="{x}-lvM__arr" data-dir="1" aria-label="Scroll the areas right">{CHEV("m9 18 6-6-6-6")}</button></div>'
       f'<ul class="{x}-lvM__grid" aria-label="Lunch talks"></ul><div class="{x}-lvM__pager"></div>\n'
       f'<ol class="{x}-src" aria-label="All {N} lunch talks">{SRC}</ol></div>')
TOPICS = (f'<section id="{x}-topics" class="{x}-section {x}-topics {x}-panel {x}-panel--aqua"><div class="{x}-wrap">\n'
          f'<div class="{x}-libhead"><div><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics <em>({N})</em></h2>'
          f'<span class="{x}-arule" aria-hidden="true"></span>\n'
          f'<p class="{x}-lead">Browse topics by capability, business challenge or workplace need, then open any talk to see what it covers.</p></div></div>\n'
          f'{LIB}\n</div></section>')
s = cut(s, f'<section id="{x}-topics"', '</aside>\n</div></section>', TOPICS, "library")

# ---------------------------------------------------------------- facts: the 17 areas as the glass rows
glass = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" aria-label="{ea(a["name"])}: {len(a["talks"])} topics">'
                f'<span class="{x}-gfd__ic">{art(a["icon"], a["tone"], 24)}</span><b>{e(a["name"])}</b><small>{len(a["talks"])}</small></button></li>' for a in AR)
s = cut(s, f'<ul class="{x}-gglass">', '</ul>', f'<ul class="{x}-gglass">{glass}</ul>', "facts rows")

# ---------------------------------------------------------------- CSS: drop the old parts, add Columbia's strip + library
i0, i1 = s.index("<style>") + 7, s.index("</style>")
css = s[i0:i1]
DROP = re.compile(r"mlt-dir|mlt-dn\b|mlt-dt\b|mlt-dot|\.mlt-pg(?![\w-])|mlt-empty|\.mlt-ac\b|mlt-atx"
                  r"|mlt-hs(?![\w-])|mlt-hsearch|mlt-sug|mlt-try|mlt-promo|mlt-lsearch")
dropped = []
def _drop(m):
    if DROP.search(m.group(1)):
        dropped.append(m.group(1).strip()[-50:])
        return ""
    return m.group(0)
css = re.sub(r"([^{}]+)\{([^{}]*)\}", _drop, css)
css = re.sub(r"@(?:container|media)[^{}]*\{\s*\}", "", css)
assert len(dropped) > 60 and not DROP.search(css), len(dropped)

ccss = re.search(r"<style>(.*?)</style>", col, re.S).group(1)
ccss = ccss[ccss.index("/* Columbia (build-page.py)"):]
KEEP = re.compile(r"mlt-areas|mlt-cats|mlt-lvM|mlt-mc\b|mlt-mc__|mlt-pg__|mlt-field|mlt-src|mlt-libhead|mlt-h2 em|mlt-arule"
                  r"|\.mlt-hero\{|\.mlt-hero__top|mlt-hero__copy \.mlt-btns|\.mlt-mc(?![\w-])")
def rules(text):
    """[(at-rule or '', selector, body)] for one level of nesting"""
    out, i = [], 0
    while True:
        m = re.compile(r"\s*(/\*.*?\*/)?\s*").match(text, i)
        i = m.end()
        if i >= len(text):
            return out
        j = text.index("{", i)
        head = text[i:j].strip()
        if head.startswith("@"):
            depth, k = 1, j + 1
            while depth:
                depth += {"{": 1, "}": -1}.get(text[k], 0)
                k += 1
            for _, sel, body in rules(text[j + 1:k - 1]):
                out.append((head, sel, body))
            i = k
        else:
            k = text.index("}", j)
            out.append(("", head, text[j + 1:k]))
            i = k + 1
add = []
for at, sel, body in rules(ccss):
    if not KEEP.search(sel + "{") or "mlt-wave" in sel:
        continue
    if ".mlt-hero{" in sel + "{" and "padding-bottom" not in body:
        continue
    r = f"{sel}{{{body}}}"
    add.append(f"{at}{{{r}}}" if at else r)
COLCSS = "\n".join(add)
for a, b in [("var(--green) 0 62%,var(--amber) 62% 100%", "var(--navy) 0 62%,var(--orange) 62% 100%"),
             ("var(--green)", "var(--blue)"), ("var(--amber)", "var(--orange)"), ("var(--mint)", "var(--aqua)"),
             ("#C6E0D2", "#C9DDF2"), ("rgba(12,102,66,", "rgba(23,54,168,"), ("rgba(6,30,60,", "rgba(10,30,60,")]:
    COLCSS = COLCSS.replace(a, b)
assert not re.search(r"--green|--amber|--mint|#0C6642|#E49000|#0B2A48|#061E3C", COLCSS), "a Columbia colour left"
assert "mlt-cats .mlt-aic" in COLCSS and "mlt-lvM__grid" in COLCSS and "mlt-pg__row" in COLCSS
COLCSS = ("\n/* Tweaks 5 (2026-12-16): the category band and the library (the family catalogue) in "
          "Portugal's colours */\n" + COLCSS + "\n")
s = s[:i0] + css.rstrip() + COLCSS + s[i1:]

# ---------------------------------------------------------------- script: Columbia's, Portugal's areas and banners
cjs = col[col.index("<script>\n(function(){\nif(window.mltInit)"):]
cmain = cjs[:cjs.index("(function(){\n/* the phone's dial code")]
pjs0 = s.index("<script>\n(function(){\nif(window.mltInit)")
pdial = s.index("(function(){\n/* the phone's dial code", pjs0)
SHAPES = [ca.ICONS[n] for n in ("target", "star", "chart", "cube", "puzzle", "bulb")]
BLUE, NAVY, ORANGE, TEAL, NAVY2 = "#1736A8", "#053769", "#E0601E", "#14A3A0", "#0F4B73"
AQUA, SAND = "#EBF5FF", "#FDF1DC"
# banners: icon, banner tint, area label (labels >= 4.5:1 on the white card body: 8.9, 12.4, 5.6, 4.9, 9.6)
BAN = [(BLUE, AQUA, BLUE), (NAVY, SAND, NAVY), (ORANGE, AQUA, NAVY), (BLUE, SAND, BLUE), (NAVY, AQUA, NAVY),
       (ORANGE, SAND, "#B94A12"), (TEAL, AQUA, "#0F7F7C"), (NAVY2, SAND, NAVY2)]
SHAPES_JS = json.dumps([[f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{f(b[0], ca.mix(b[0], "#FFFFFF", .42), "#FFFFFF")}</svg>'
                         for f in SHAPES] for b in BAN])
AREAS_JS = json.dumps([dict(k=a["key"], n=a["name"], t=a["tone"], b=i % 8, bt=BAN[i % 8][0], bb=BAN[i % 8][1], bl=BAN[i % 8][2]) for i, a in enumerate(AR)])
def jreplace(text, lead, new):
    i = text.index(lead) + len(lead)
    _, n = json.JSONDecoder().raw_decode(text, i)
    return text[:i] + new + text[n:]
cmain = jreplace(cmain, "var AREAS=", AREAS_JS)
cmain = jreplace(cmain, "var SHAPES=", SHAPES_JS)
cmain = swap(cmain, "{k:'all',n:'All topics',t:'#0B2A48'}", f"{{k:'all',n:'All topics',t:'{NAVY}'}}", "all pill")
s = s[:pjs0] + cmain + s[pdial:]

# ---------------------------------------------------------------- checks
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", s, flags=re.S)
assert not re.search(r"(?i)colombia|columbia|medell|bogot", s), "a Columbia word"
assert not re.search(r"mlt-dir|mlt-hsearch|mlt-promo|mlt-ac\b", body)
assert body.count(f'class="{x}-atile"') == 34 and s.count("[forminator_form") == 1
open(OUT, "w", encoding="utf-8").write(s)
print(f"{OUT}: {len(s)} bytes · {N} talks in {len(AR)} areas · css -{len(dropped)} rules +{len(add)} · "
      f"sections {', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', s))}")
