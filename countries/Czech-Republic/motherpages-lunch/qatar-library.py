#!/usr/bin/env python3
"""Czech Republic · Lunch mother page · Tweaks 5 (2026-12-16): Qatar's topics on the saved page (a record of one round).

User, 2026-12-16: *"Follow Qatar's implementation of its Lunch Talk Topics. Specifically the Category icons and its
library. Afterwards, follow Columbia's implementation of its At a Glance section. Make sure the Category icons are in its
own section and beautify them. Make sure they are also center aligned. And remove mlt-hmC from the hero since it is not
needed."*

Reads the page as saved (live 86, fetched through the bridge) and changes only these parts; everything else (the navy
hero, help cards, the facts profile grid, Get in Touch, the dial code) stays as saved:
  * hero: the meta line `ul.mlt-hmC` (232 topics · 30–120 minutes · onsite…) and its rules go
  * category icons: the 8 dark glass area cards inside the hero → a section of their own under it (`section#mlt-areas`):
    Qatar's 17 categories (its labels and Style D icons, DESIGN.md → Areas) as Columbia's polished tiles (gradient
    squircle, ring, glow; chosen = solid colour, white icon), centred rows of 9 · 6 · 4 · 3, in the Czech area tones
  * library: the family catalogue of Tweaks 3/4 (driven by the hidden old directory) and the promo tile → Qatar's
    (as Columbia carries it, the same markup and script): white search with the count under it, the area pills in one
    sideways-scrolling row with arrows, fixed 216px talk cards, Pager B; banners red / navy / gold on pale rose or sky
  * At a Glance (facts): Columbia's: the promo line as the head ("230+ Topics. Countless Learning Possibilities." + its
    sub-line), the profile grid kept, the 8 area rows → "How a lunch talk works", four numbered glass steps
  * CSS: the old directory, hero area-card, meta-line, catalogue and glass-row rules dropped; Columbia's strip, library
    and steps rules added with its green / amber / mint → the Czech red / gold / pale rose
  * script: Columbia's (the library, Pager B, the tiles), Czech's dial-code block and what follows kept
The talks: talk-catalogue.md (17 areas since this round), hrefs as the saved page links them.

  python3 -I countries/Czech-Republic/motherpages-lunch/qatar-library.py <saved.html> <columbia-build.html> <out.html>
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

# ---------------------------------------------------------------- the talks: catalogue areas, the saved page's hrefs
HREF = {_h.unescape(n): u for u, n in re.findall(r'<a href="([^"]+)"[^>]*><span class="mlt-dn">\d+</span><span class="mlt-dt">(.*?)</span>', s)}
assert len(HREF) == 232, len(HREF)
CAT = {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "talk-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    m = re.match(r"\d+ · (.+?) \((\d+)\)", blk)
    k = re.search(r"Key (\w+) · Chip", blk).group(1)
    rows = [_h.unescape(l.split("|")[1].strip()) for l in blk.splitlines() if l.startswith("| ") and "`" in l]
    assert len(rows) == int(m.group(2)), blk[:40]
    CAT[k] = (m.group(1), rows)
# DESIGN.md → Areas: Qatar's 17 (its order, labels and icons) in the Czech area tones (DESIGN.md → AREA), cycled so no
# two neighbours share a tone, across or down a row of 9
T = ["#B3162F", "#11707A", "#1F6AA5", "#C27F0C", "#11457E", "#8E1126", "#0F7A6C", "#9A6408"]
AREAS = [("leadership", "Leadership", "compass"), ("communication", "Communication", "chat"),
         ("feedback", "Feedback", "dialogue"), ("networking", "Networking", "network"),
         ("productivity", "Productivity", "hourglass"), ("learning", "Learning", "book"),
         ("mindset", "Mindset", "mindset"), ("wellbeing", "Well-being", "heart"), ("hr", "HR & Workplace", "people"),
         ("project", "Project Management", "kanban"), ("sales", "Sales", "chart"),
         ("compliance", "Compliance", "shield-check"), ("creativity", "Creativity", "bulb"),
         ("technology", "Technology", "monitor"), ("ai", "AI & Digital", "robot"),
         ("customer", "Customer Service", "headset"), ("finance", "Finance", "coins")]
assert sorted(a[0] for a in AREAS) == sorted(CAT), sorted(CAT)
missing = [n for k in CAT for n in CAT[k][1] if n not in HREF]
assert not missing, missing
AR = [dict(key=f"a{i + 1}", name=lab, full=CAT[k][0], icon=icn, tone=T[i % 8],
           talks=sorted(({"name": n, "url": HREF[n]} for n in CAT[k][1]), key=lambda t: t["name"].lower()))
      for i, (k, lab, icn) in enumerate(AREAS)]
N = sum(len(a["talks"]) for a in AR)
assert N == 232 and len({t["url"] for a in AR for t in a["talks"]}) == N


def art_on(name, tone, on, size=40):
    g, g2, d = ("#FFFFFF", ca.mix(tone, "#FFFFFF", .55), tone) if on else (tone, ca.mix(tone, "#FFFFFF", .45), "#FFFFFF")
    return (f'<svg class="{x}-aic__{"on" if on else "off"}" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, d)}</svg>')


def cut(text, start, end, new, what):
    assert text.count(start) == 1, (what, text.count(start))
    i = text.index(start)
    j = text.index(end, i) + len(end)
    return text[:i] + new + text[j:]


# ---------------------------------------------------------------- hero: no meta line (mlt-hmC)
s = cut(s, f'\n<ul class="{x}-hmC">', '</ul>', "", "hero meta line")

# ---------------------------------------------------------------- the category icons: a section of their own
tiles = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" aria-pressed="false" '
                f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics"><span class="{x}-aic">{art_on(a["icon"], a["tone"], False)}{art_on(a["icon"], a["tone"], True)}</span>'
                f'<span class="{x}-atl">{e(a["name"])}</span></button></li>' for a in AR)
s = cut(s, f'<div id="{x}-areas"', '</ul></div></div></section>',
        f'</section>\n<section id="{x}-areas" class="{x}-section {x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2>'
        f'<ul class="{x}-cats">{tiles}</ul></div></section>', "areas")

# ---------------------------------------------------------------- the library: Qatar's (as Columbia carries it)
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
          f'<p class="{x}-lead">Choose an area or search, then open any talk to see what it covers and how it runs.</p></div></div>\n'
          f'{LIB}\n</div></section>')
s = cut(s, f'<section id="{x}-topics"', '</section>', TOPICS, "library")

# ---------------------------------------------------------------- At a Glance: Columbia's head and steps
s = cut(s, f'<h2 class="{x}-h2">Lunch &amp; Learn Talks in Czech Republic</h2>', f'<span class="{x}-gl__rule"></span>',
        f'<h2 class="{x}-h2">230+&nbsp;Topics. Countless Learning Possibilities.</h2>\n'
        f'<p class="{x}-gfd__p">Short sessions. Practical ideas. Flexible delivery.</p><span class="{x}-gl__rule"></span>', "facts head")
STEPS = [("Pick a topic", "Browse the library above or ask us for a shortlist."),
         ("Tell us about your team", "The group, the goals and the dates you have in mind."),
         ("We tailor the talk", "Examples and activities fitted to your industry and audience."),
         ("Your team meets", "A 30 to 120&nbsp;minute session, onsite, virtual or blended, anywhere in Czech Republic.")]
s = cut(s, f'<p class="{x}-gl__sub">Topic areas</p><ul class="{x}-gglass">', '</ul>',
        f'<p class="{x}-gl__sub {x}-gl__sub--steps">How a lunch talk works</p><ol class="{x}-gsteps">'
        + "".join(f'<li><b>{b}</b><span>{t}</span></li>' for b, t in STEPS) + '</ol>', "facts rows")

# ---------------------------------------------------------------- CSS: drop the old parts, add Columbia's
i0, i1 = s.index("<style>") + 7, s.index("</style>")
css = s[i0:i1]
DROP = re.compile(r"mlt-dir|mlt-dn\b|mlt-dt\b|mlt-dot|\.mlt-pg(?![\w-])|mlt-empty|\.mlt-ac(?![\w-])|mlt-ac[A-Z]|mlt-atx"
                  r"|mlt-hs(?![\w-])|mlt-hsearch|mlt-sug|mlt-try|mlt-promo|mlt-lsearch|mlt-lvM|mlt-hm[ABC]\b"
                  r"|mlt-ao[A-Z]|mlt-ic[A-Z]\b|mlt-areas|mlt-atile|mlt-aic|mlt-gglass|mlt-gfd__ic|mlt-reset|mlt-mc\b|mlt-mc__")
dropped = []


def _drop(m):
    if DROP.search(m.group(1)):
        dropped.append(m.group(1).strip()[-60:])
        return ""
    return m.group(0)


css = re.sub(r"([^{}]+)\{([^{}]*)\}", _drop, css)
for _ in range(3):
    css = re.sub(r"@(?:container|media|supports)[^{}]*\{\s*\}", "", css)
assert len(dropped) > 60 and not DROP.search(css), len(dropped)

ccss = re.search(r"<style>(.*?)</style>", col, re.S).group(1)
ccss = ccss[ccss.index("/* Columbia (build-page.py)"):]
KEEP = re.compile(r"mlt-areas|mlt-cats|mlt-lvM|mlt-mc\b|mlt-mc__|mlt-pg__|mlt-field|mlt-src|mlt-libhead|mlt-h2 em|mlt-arule"
                  r"|mlt-gsteps|mlt-gl__sub--steps|mlt-gfd__p|\.mlt-mc(?![\w-])")


def rules(text):
    """[(at-rule or '', selector, body)] for one level of nesting"""
    out, i = [], 0
    while True:
        m = re.compile(r"\s*(/\*.*?\*/)?\s*", re.S).match(text, i)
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
    if not KEEP.search(sel + "{") or "mlt-wave" in sel or "mlt-hero" in sel:
        continue
    if re.search(r"\.mlt-areas\{", sel + "{") and "margin-top:-84px" in body:
        continue
    r = f"{sel}{{{body}}}"
    add.append(f"{at}{{{r}}}" if at else r)
COLCSS = "\n".join(add)
for a, b in [("var(--green) 0 62%,var(--amber) 62% 100%", "var(--czblue) 0 62%,var(--red) 62% 100%"),
             ("var(--green)", "var(--red)"), ("var(--amber)", "var(--gold)"), ("var(--mint)", "#FBEDEF"),
             ("#C6E0D2", "#F0CDD3"), ("rgba(12,102,66,", "rgba(179,22,47,"), ("rgba(6,30,60,", "rgba(12,32,56,")]:
    COLCSS = COLCSS.replace(a, b)
left = re.findall(r"--green|--amber|--amber2|--mint|#0C6642|#E49000|#0B2A48|#061E3C|#127254|#4E9C72", COLCSS)
assert not left, ("a Columbia colour left", sorted(set(left)))
assert "mlt-cats .mlt-aic" in COLCSS and "mlt-lvM__grid" in COLCSS and "mlt-pg__row" in COLCSS and "mlt-gsteps" in COLCSS
OWN = """
/* the category band, a section of its own (user, 2026-12-16): centred rows, the label centred under its tile */
.mlt-page section.mlt-areas{padding:0;background:#fff}
.mlt-page .mlt-cats .mlt-atile{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;width:100%;margin:0 auto;border:0;box-shadow:none}
.mlt-page .mlt-cats .mlt-atl{display:block;max-width:13ch;margin:0 auto;text-align:center}
"""
COLCSS = ("\n/* Tweaks 5 (2026-12-16): the category band, the library (the family catalogue) and the At a Glance steps "
          "in the Czech colours */\n" + COLCSS + OWN)
s = s[:i0] + css.rstrip() + COLCSS + s[i1:]

# ---------------------------------------------------------------- script: Columbia's, the Czech areas and banners
cjs = col[col.index("<script>\n(function(){\nif(window.mltInit)"):]
cmain = cjs[:cjs.index("(function(){\n/* the phone's dial code")]
pjs0 = s.index("<script>\n(function(){\nif(window.mltInit)")
pdial = s.index("(function(){\n/* the phone's dial code", pjs0)
SHAPES = [ca.ICONS[n] for n in ("target", "star", "chart", "cube", "puzzle", "bulb")]
RED, NAVY, GOLD, ROSE, SKY = "#B3162F", "#122E4D", "#C27F0C", "#FBEDEF", "#EAF4FB"
# banners: icon, banner tint, area label (labels on the white card body: red 6.8:1, navy 13.8:1); the site palette, as Qatar
BAN = [(RED, ROSE, RED), (NAVY, SKY, NAVY), (GOLD, ROSE, RED), (RED, SKY, NAVY),
       (NAVY, ROSE, NAVY), (GOLD, SKY, NAVY), (RED, ROSE, RED), (NAVY, SKY, NAVY)]
SHAPES_JS = json.dumps([[f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{f(b[0], ca.mix(b[0], "#FFFFFF", .42), "#FFFFFF")}</svg>'
                         for f in SHAPES] for b in BAN])
AREAS_JS = json.dumps([dict(k=a["key"], n=a["name"], t=a["tone"], b=i % 8, bt=BAN[i % 8][0], bb=BAN[i % 8][1], bl=BAN[i % 8][2]) for i, a in enumerate(AR)])


def jreplace(text, lead, new):
    i = text.index(lead) + len(lead)
    _, n = json.JSONDecoder().raw_decode(text, i)
    return text[:i] + new + text[n:]


cmain = jreplace(cmain, "var AREAS=", AREAS_JS)
cmain = jreplace(cmain, "var SHAPES=", SHAPES_JS)
assert cmain.count("{k:'all',n:'All topics',t:'#0B2A48'}") == 1
cmain = cmain.replace("{k:'all',n:'All topics',t:'#0B2A48'}", f"{{k:'all',n:'All topics',t:'{NAVY}'}}")
s = s[:pjs0] + cmain + s[pdial:]

# ---------------------------------------------------------------- checks
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", s, flags=re.S)
_w = re.findall(r"(?i).{60}(?:colombia|columbia|medell|bogot|qatar|doha).{40}", s)
assert not _w, _w[:3]
assert not re.search(r"mlt-dir|mlt-hsearch|mlt-promo|mlt-ac\b|mlt-hmC|mlt-gglass", s)
assert body.count(f'class="{x}-atile"') == 17 and s.count("[forminator_form") == 1
open(OUT, "w", encoding="utf-8").write(s)
print(f"{OUT}: {len(s)} bytes · {N} talks in {len(AR)} areas · css -{len(dropped)} rules +{len(add)} · "
      f"sections {', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', s))}")
