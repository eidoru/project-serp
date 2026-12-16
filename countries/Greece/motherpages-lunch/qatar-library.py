#!/usr/bin/env python3
"""Greece · Lunch mother page · Tweaks 3 (2026-12-16): Qatar's topics and Columbia's At a Glance on the saved page
(a record of one round, written on Portugal's columbia-library.py, Portugal Tweaks 5).

User, 2026-12-16: *"Follow Qatar's implementation of its Lunch Talk Topics. Specifically the Category icons and its
library. Afterwards, follow Columbia's implementation of its At a Glance section. Make sure the Category icons are in its
own section and beautify them. Make sure they are also center aligned. And remove mlt-hmC from the hero since it is not
needed. Make sure as well that the icons are still Greek-inspired."*

Reads the page as saved (live 36, fetched through the bridge) and changes only these parts; everything else (the navy
hero, help cards, Get in Touch, the dial code) stays as saved:
  * hero: the meta line `.mlt-hmC` goes (user); the search, its suggestions go too (LUNCH-MOTHER-PAGE.md §3c: the hero
    has no search when the library has one; Columbia, Portugal); the buttons sit under the intro
  * category icons: the 8 glass area cards inside the navy hero → a section of their own under it
    (`<section id="mlt-areas">`), Qatar's 17 categories (the user's list there) as Columbia's polished tiles (gradient
    squircle, ring, glow; chosen = solid colour, white icon), centred rows of 9 + 8; the icons are the shared Greek set
    (Style D set 5, kti_greek.py), one per category (GREEK_ICON below)
  * library: the directory (areas down the left, numbered rows) and the promo tile → Qatar's family catalogue as
    Columbia built it: search field, the area pills in one scrolling row with arrows, fixed 216 px talk cards (the
    category's Greek icon in the card head, as before), Pager B (7 fixed slots)
  * facts (At a Glance): Columbia's head (pill, "230+ Topics. Countless Learning Possibilities.", the promo line) and
    "How a lunch talk works", the four numbered glass steps, in place of the 8 area rows; the six facts stay Greece's
    published ones
  * CSS: the old directory, area-card, hero-search, meta-line and area-row rules dropped; Columbia's strip, library and
    steps rules added, its green / amber / mint → Greece's flag blue / gold / Aegean sky
  * script: Columbia's (the library, Pager B, one area for the page) with Greece's areas and card icons; Greece's
    dial-code block kept
The talks: talk-catalogue.md (17 areas since this round), hrefs as the saved page links them.

  python3 -I countries/Greece/motherpages-lunch/qatar-library.py <saved.html> <columbia-build.html> <out.html>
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
# Qatar's 17 categories (its user's list and words, Qatar Tweaks 3), each with a Greek icon picked by kti_greek.MEANING
# and a tone from this page's area palette (DESIGN.md → Changed in review; white text >= 5:1, text on white >= 5:1),
# neighbours never the same tone
BLUE, TERRA, BOUG, TEAL, OCHRE, NAVY, CORAL, OLIVE = "#0D5EAF", "#A84400", "#A3246A", "#007890", "#8F6400", "#00305A", "#C63A20", "#546C0A"
AREAS = [("leadership", "Leadership", "corinthian-helmet", BLUE), ("communication", "Communication", "dialogue", TERRA),
         ("feedback", "Feedback", "ostrakon", BOUG), ("networking", "Networking", "constellation", TEAL),
         ("productivity", "Productivity", "sundial", OCHRE), ("learning", "Learning", "oil-lamp", NAVY),
         ("mindset", "Mindset", "philosopher-bust", CORAL), ("wellbeing", "Well-being", "olive-tree", OLIVE),
         ("hr", "HR & Workplace", "parthenon", BLUE), ("project", "Project Management", "meander-tile", TERRA),
         ("sales", "Sales", "amphora", BOUG), ("compliance", "Compliance", "aspis", NAVY),
         ("creativity", "Creativity", "lyre", OCHRE), ("technology", "Technology", "abacus", TEAL),
         ("ai", "AI & Digital", "antikythera", BLUE), ("customer", "Customer Service", "kylix", CORAL),
         ("finance", "Finance", "drachma", OLIVE)]
assert sorted(a[0] for a in AREAS) == sorted(CAT) and len({a[2] for a in AREAS}) == 17
AR = [dict(key=f"a{i + 1}", name=lab, full=CAT[k][0], icon=icn, tone=t,
           talks=sorted(({"name": n, "url": HREF[n]} for n in CAT[k][1]), key=lambda t: t["name"].lower()))
      for i, (k, lab, icn, t) in enumerate(AREAS)]
N = sum(len(a["talks"]) for a in AR)
assert N == 232 and len({t["url"] for a in AR for t in a["talks"]}) == N

def art_on(name, tone, on, size=40):
    g, g2, d = ("#FFFFFF", ca.mix(tone, "#FFFFFF", .55), tone) if on else (tone, ca.mix(tone, "#FFFFFF", .45), "#FFFFFF")
    return (f'<svg class="{x}-aic__{"on" if on else "off"}" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, d)}</svg>')

def swap(text, a, b, what):
    assert text.count(a) == 1, (what, text.count(a))
    return text.replace(a, b)
def cut(text, start, end, new, what):
    assert text.count(start) == 1, what
    i = text.index(start)
    j = text.index(end, i) + len(end)
    return text[:i] + new + text[j:]

# ---------------------------------------------------------------- hero: no search, no meta line
s = cut(s, f'<div class="{x}-hs">', f'</div></div>\n<div class="{x}-btns">', f'<div class="{x}-btns">', "hero search")
s = cut(s, f'<ul class="{x}-hmC">', '</ul>\n', "", "hero meta line")

# ---------------------------------------------------------------- the category icons: a section of their own
tiles = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" aria-pressed="false" '
                f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics"><span class="{x}-aic">{art_on(a["icon"], a["tone"], False)}{art_on(a["icon"], a["tone"], True)}</span>'
                f'<span class="{x}-atl">{e(a["name"])}</span></button></li>' for a in AR)
AREAS_SEC = (f'<section id="{x}-areas" class="{x}-section {x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk categories</h2>'
             f'<ul class="{x}-cats" aria-label="Browse by category">{tiles}</ul></div></section>\n')
s = cut(s, f'<div id="{x}-areas" class="{x}-areas {x}-aoA">', '</ul></div></div></section>\n', '</section>\n' + AREAS_SEC, "areas")

# ---------------------------------------------------------------- the library: Qatar's family catalogue (as Columbia)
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
       f'<div class="{x}-lvM__row"><button type="button" class="{x}-lvM__arr" data-dir="-1" aria-label="Scroll the categories left">{CHEV("m15 18-6-6 6-6")}</button>'
       f'<div class="{x}-lvM__chips" role="group" aria-label="Talk categories"></div>'
       f'<button type="button" class="{x}-lvM__arr" data-dir="1" aria-label="Scroll the categories right">{CHEV("m9 18 6-6-6-6")}</button></div>'
       f'<ul class="{x}-lvM__grid" aria-label="Lunch talks"></ul><div class="{x}-lvM__pager"></div>\n'
       f'<ol class="{x}-src" aria-label="All {N} lunch talks">{SRC}</ol></div>')
TOPICS = (f'<section id="{x}-topics" class="{x}-section {x}-topics {x}-panel {x}-panel--aqua"><div class="{x}-wrap">\n'
          f'<div class="{x}-libhead"><div><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics <em>({N})</em></h2>'
          f'<span class="{x}-arule" aria-hidden="true"></span>\n'
          f'<p class="{x}-lead">Browse topics by capability, business challenge or workplace need, then open any talk to see what it covers.</p></div></div>\n'
          f'{LIB}\n</div></section>')
s = cut(s, f'<section id="{x}-topics"', '</aside>\n</div></section>', TOPICS, "library")

# ---------------------------------------------------------------- At a Glance: Columbia's head and four steps
s = swap(s, f'<p class="{x}-pill">At a Glance</p><h2 class="{x}-h2">Lunch &amp; Learn Talks in Greece</h2><span class="{x}-gl__rule"></span>',
         f'<p class="{x}-pill">At a Glance</p><h2 class="{x}-h2">230+{NB}Topics. Countless Learning Possibilities.</h2>'
         f'<p class="{x}-gfd__p">Short sessions. Practical ideas. Flexible delivery.</p><span class="{x}-gl__rule"></span>', "facts head")
STEPS = [("Pick a topic", "Browse the library above or ask us for a shortlist."),
         ("Tell us about your team", "The group, the goals and the dates you have in mind."),
         ("We tailor the talk", "Examples and activities fitted to your industry and audience."),
         ("Your team meets", f"30 to 120{NB}minutes, onsite, virtual or blended, anywhere in Greece.")]
STEPS_H = (f'<p class="{x}-gl__sub {x}-gl__sub--steps">How a lunch talk works</p><ol class="{x}-gsteps">'
           + "".join(f'<li><b>{h}</b><span>{p}</span></li>' for h, p in STEPS) + '</ol>')
s = cut(s, f'<p class="{x}-gl__sub">Topic areas</p><ul class="{x}-gglass">', '</ul>', STEPS_H, "facts rows")

# ---------------------------------------------------------------- CSS: drop the old parts, add Columbia's
i0, i1 = s.index("<style>") + 7, s.index("</style>")
css = s[i0:i1]
DROP = re.compile(r"mlt-dir|mlt-dn\b|mlt-dt\b|mlt-dot|\.mlt-pg(?![\w-])|mlt-empty|\.mlt-ac\b|mlt-acA|mlt-icB|mlt-aoA|mlt-atx|mlt-areas"
                  r"|mlt-atile|mlt-aic|mlt-hs(?![\w-])|mlt-hsearch|mlt-sug|mlt-try|mlt-promo|mlt-lsearch|mlt-hmC|mlt-lvM|mlt-mc\b|mlt-mc__"
                  r"|mlt-gglass|mlt-gfd__ic|mlt-pg__")
dropped = []
def _drop(m):
    if DROP.search(m.group(1)):
        dropped.append(m.group(1).strip()[-50:])
        return ""
    return m.group(0)
css = re.sub(r"([^{}]+)\{([^{}]*)\}", _drop, css)
for _ in range(3):
    css = re.sub(r"@(?:container|media|supports)[^{}]*\{\s*\}", "", css)
assert len(dropped) > 60 and not DROP.search(css), len(dropped)

ccss = re.search(r"<style>(.*?)</style>", col, re.S).group(1)
ccss = ccss[ccss.index("/* Columbia (build-page.py)"):]
KEEP = re.compile(r"mlt-areas|mlt-cats|mlt-lvM|mlt-mc\b|mlt-mc__|mlt-pg__|mlt-field|mlt-src|mlt-libhead|mlt-h2 em|mlt-arule"
                  r"|mlt-hero__copy \.mlt-btns|\.mlt-mc(?![\w-])|mlt-gsteps|mlt-gl__sub--steps|mlt-gfd__p|mlt-gfd \.mlt-h2")
def rules(text):
    """[(at-rule or '', selector, body)] for one level of nesting"""
    out, i = [], 0
    while True:
        m = re.compile(r"(?:\s*/\*.*?\*/)*\s*", re.S).match(text, i)   # every comment, multi-line too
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
    r = f"{sel}{{{body}}}"
    add.append(f"{at}{{{r}}}" if at else r)
COLCSS = "\n".join(add)
for a, b in [("var(--green) 0 62%,var(--amber) 62% 100%", "var(--czblue) 0 62%,var(--gold) 62% 100%"),
             ("var(--green)", "var(--czblue)"), ("var(--amber)", "var(--gold)"), ("var(--mint)", "var(--aqua)"),
             ("#C6E0D2", "#C9DDF2"), ("rgba(12,102,66,", "rgba(13,94,175,"), ("rgba(6,30,60,", "rgba(0,32,64,")]:
    COLCSS = COLCSS.replace(a, b)
assert not re.search(r"--green|--amber|--mint|#0C6642|#E49000|#0B2A48|#061E3C", COLCSS), "a Columbia colour left"
assert "mlt-cats .mlt-aic" in COLCSS and "mlt-lvM__grid" in COLCSS and "mlt-pg__row" in COLCSS and "mlt-gsteps" in COLCSS
# Greece's own: the band (its own section: no hero padding to undo), the rule under the library H2 in terracotta,
# a faint meander along the band's foot (the Greek layer, DESIGN.md), the tile labels in two lines at most
GR = """
.mlt-page .mlt-areas{padding:0!important}
.mlt-page .mlt-areas::after{content:"";position:absolute;left:0;right:0;bottom:0;height:7px;opacity:.16;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='7' viewBox='0 0 20 7'%3E%3Cpath d='M0 6.5h7V.5h6v4h-3v-2' fill='none' stroke='%2300305A' stroke-width='1'/%3E%3C/svg%3E") repeat-x 0 0/20px 7px;pointer-events:none}
.mlt-page ul.mlt-cats{padding:32px 0 30px}
.mlt-page .mlt-cats .mlt-atile{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;width:100%;border:0;border-radius:16px;box-shadow:none;cursor:pointer;transition:color .2s var(--ease)}
.mlt-page .mlt-cats .mlt-atl{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;max-width:13ch}
.mlt-page .mlt-gsteps li::before{color:var(--deep)}
.mlt-page .mlt-arule{background:var(--orange)}
"""
COLCSS = ("\n/* Tweaks 3 (2026-12-16): the category band, the library (Qatar's family catalogue) and "
          "At a Glance's steps, in Greece's colours */\n" + COLCSS + GR)
s = s[:i0] + css.rstrip() + COLCSS + s[i1:]

# ---------------------------------------------------------------- script: Columbia's, Greece's areas and Greek card icons
cjs = col[col.index("<script>\n(function(){\nif(window.mltInit)"):]
cmain = cjs[:cjs.index("(function(){\n/* the phone's dial code")]
pjs0 = s.index("<script>\n(function(){\nif(window.mltInit)")
pdial = s.index("(function(){\n/* the phone's dial code", pjs0)
AREAS_JS = json.dumps([dict(k=a["key"], n=a["name"], t=a["tone"], b=i, bt=a["tone"], bb=ca.mix(a["tone"], "#FFFFFF", .88), bl=a["tone"])
                       for i, a in enumerate(AR)])
GI_JS = json.dumps({a["key"]: f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{ca.ICONS[a["icon"]](a["tone"], ca.mix(a["tone"], "#FFFFFF", .45), ca.mix(a["tone"], "#FFFFFF", .88))}</svg>'
                    for a in AR})
def jreplace(text, lead, new):
    i = text.index(lead) + len(lead)
    _, n = json.JSONDecoder().raw_decode(text, i)
    return text[:i] + new + text[n:]
cmain = jreplace(cmain, "var AREAS=", AREAS_JS)
cmain = jreplace(cmain, "var SHAPES=", GI_JS)
cmain = swap(cmain, "s=SHAPES[a.b][hash(x.n)%6]", "s=SHAPES[x.k]", "card icon")
cmain = swap(cmain, "{k:'all',n:'All topics',t:'#0B2A48'}", f"{{k:'all',n:'All topics',t:'{NAVY}'}}", "all pill")
s = s[:pjs0] + cmain + s[pdial:]

# ---------------------------------------------------------------- checks
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", s, flags=re.S)
_w = re.search(r"(?i)colombia|columbia|medell|bogot", s)
assert not _w, ("a Columbia word", s[_w.start() - 120:_w.start() + 40])
assert not re.search(r"mlt-dir|mlt-hsearch|mlt-promo|mlt-ac\b|mlt-hmC|mlt-gglass", body)
assert body.count(f'class="{x}-atile"') == 17 and s.count("[forminator_form") == 1 and body.count("<h1") == 1
open(OUT, "w", encoding="utf-8").write(s)
print(f"{OUT}: {len(s)} bytes · {N} talks in {len(AR)} areas · css -{len(dropped)} rules +{len(add)} · "
      f"sections {', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', s))}")
