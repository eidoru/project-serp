#!/usr/bin/env python3
"""Columbia lunch mother page (live 595 as saved, sha a000f424067e5b82, signed off 2026-12-16) -> Thailand draft, Stage 2
(2026-12-17), in the Thailand mock-ups' look.

Why a copy: the user's five rules for this page (job command 2026-12-17, DESIGN.md -> The user's rules) take the library,
At a Glance, the form card and (our pick, approved with the section map) the side card from Columbia as signed off, and
the category icons from Qatar (17, a section of their own, beautified); the Thai mock-ups draw the same six parts. So the
page is Columbia's saved page converted (LUNCH-MOTHER-PAGE.md -> Stage 2), as Austria (same side card) and Belgium
(the help cards), with these changes:
  * talk links matched by name (talk-catalogue.md, the same 232 talks, the same areas), site links, form 19405
  * stand-ins 16470 (hero), 16309 (At a Glance), 16284 (side card)
  * Thailand's words (section-map.md): hero intro, facts, steps, Get in Touch line, reply time
  * the colours: Columbia's variables and literals -> Thailand's (DESIGN.md -> Build values), tints recomputed
  * the category icons: a section of their own (section#mlt-areas), Qatar's 17 Style D glyphs in the Thai strip's
    colours, Columbia's polished tiles, on the pale aqua band with a navy-and-gold rule (user rule 1)
  * the help cards: the Thai mock-up's three white cards (large icon on top, centred title, two lines) on the deep teal
    band with thin gold arcs, the centred navy button with a gold border under them
  * the side card: Columbia's photo card (rule 4), its foot in the mock-up's words: "We're Here to Help", the line, phone /
    mail / web rows with round icons, the motto
  * the hero: a dotted gold curve along the photo's left edge (the mock-up's) for Columbia's green hills
  * the in-page global KTI footer in the last widget (the site's Astra footer is one copyright line; hidden on this page)
Input (bridge, kti.toDisk): shared/tools/.bridge/work/co-lunch-595.html. Output:
shared/tools/.bridge/out/thailand-motherpages-lunch.html. A record of the first paste, never re-run over later tweaks
(PIPELINE.md -> Saving).

  python3 -I countries/Thailand/motherpages-lunch/from-columbia.py
"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(R, "shared", "tools"))
import kti_build as kb
import kti_cardart as ca
import kti_starter as ks

W = os.path.join(R, "shared/tools/.bridge/work/")
OUT = os.path.join(R, "shared/tools/.bridge/out/thailand-motherpages-lunch.html")
out = open(W + "co-lunch-595.html", encoding="utf-8").read()
CO, TH = "https://columbia.knowlesti.com", "https://thailand.knowlesti.com"
CUST = f"{TH}/customized-corporate-training-thailand/"
UP = f"{TH}/wp-content/uploads/2026/10/"
x = "mlt"
S = kb.site(HERE)


def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:140])
    out = out.replace(old, new)


def cut(start, end, new, what):
    """Replace from `start` to the first `end` after it (inclusive)."""
    global out
    assert out.count(start) == 1, (what, out.count(start))
    i = out.index(start)
    j = out.index(end, i) + len(end)
    out = out[:i] + new + out[j:]


def design(name):
    t = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
    return json.loads(re.search(r"^\| `" + name + r"` \| `(.+?)` \|", t, re.M).group(1))


V, AREAS = design("VARS"), design("AREAS")
assert len(AREAS) == 17


# ---- 1 · talk links by talk name (the same 232 talks, the same areas row by row)
def cat(cn):
    dd, area, k = {}, {}, 0
    for line in open(os.path.join(R, f"countries/{cn}/motherpages-lunch/talk-catalogue.md"), encoding="utf-8"):
        if line.startswith("## "):
            k += 1
        mm = re.match(r"\| (.+?) \| `(/[^`]+)` \|", line)
        if mm:
            dd[mm.group(1)] = mm.group(2).rstrip("/") + "/"
            area[mm.group(1)] = k
    return dd, area


co, co_area = cat("Columbia")
th, th_area = cat("Thailand")
assert set(co) == set(th) and len(th) == 232, set(co) ^ set(th)
assert co_area == th_area, "the areas differ"
n_talk = 0
for name, p in co.items():
    k = out.count(f'"{CO}{p}"')
    assert k >= 1, name
    n_talk += k
    out = out.replace(f'"{CO}{p}"', f'"{TH}{th[name]}"')
for m in re.finditer(r'<li data-area="a(\d+)"[^>]*><a href="([^"]+)"', out):
    nm = next(n for n, p in th.items() if TH + p == m.group(2))
    assert int(m.group(1)) == th_area[nm], (nm, m.group(1))

# ---- 2 · site links, form
sub1(f"{CO}/customized-corporate-training-in-colombia/", CUST)
sub1('[forminator_form id="12858"]', '[forminator_form id="19405"]')

# ---- 3 · stand-ins (section-map.md -> Photo slots; sizes from the Media Library, 2026-12-17)
PHOTOS = {
    "IMG-01": (16470, "lunch-talk-thailand-hero", 1536, 1024, [(768, 512), (1024, 683)]),
    "BG-02": (16309, "bangkok-skyline-grand-palace-day", 2400, 900, [(768, 288), (1024, 384), (1536, 576), (2048, 768)]),
    "IMG-03": (16284, "wat-arun-bangkok-skyline-dusk", 1800, 1200, [(768, 512), (1024, 683), (1536, 1024)]),
}
for slot, (mid, base, w, h, sizes) in PHOTOS.items():
    i = out.index(f'data-img="{slot}"')
    m = re.compile(r"<img [^>]+>").search(out, i)
    t = m.group(0)
    srcset = ", ".join([f"{UP}{base}-{sw}x{sh}.webp {sw}w" for sw, sh in sizes] + [f"{UP}{base}.webp {w}w"])
    t = re.sub(r'data-standin="\d+"', f'data-standin="{mid}"', t)
    t = re.sub(r'\ssrc="[^"]+"', f' src="{UP}{base}.webp"', t)
    t = re.sub(r'srcset="[^"]+"', f'srcset="{srcset}"', t)
    t = re.sub(r'width="\d+" height="\d+"', f'width="{w}" height="{h}"', t)
    out = out[:m.start()] + t + out[m.end():]
sub1("object-fit:cover;object-position:50% 45%", "object-fit:cover;object-position:55% 50%")   # IMG-01: the table and the window

# ---- 4 · words (section-map.md, approved 2026-12-17; UK spelling)
WORDS = [
    ("Lunch &amp; Learn Talks <span>in Columbia</span>", "Lunch &amp; Learn Talks <span>in Thailand</span>"),
    ("Teams across Colombia can choose from a library of 232&nbsp;practical lunch &amp; learn topics: 60-minute talks (longer on request) "
     "that inform, engage and give your people ideas they can use straight away.",
     "Teams across Thailand can choose from a library of 232&nbsp;practical lunch &amp; learn topics: 60-minute talks (longer on request) "
     "that build workplace skills your people can use straight away."),
    ("<dd>Onsite or online</dd>", "<dd>On-site or online</dd>"),
    ("<dd>Industry experts</dd>", "<dd>Professional trainers and consultants</dd>"),
    ("<dd>38 cities across Colombia</dd>", "<dd>40 cities across Thailand</dd>"),
    ("<dd>Within 1&nbsp;working day</dd>", "<dd>Less than 1&nbsp;working day</dd>"),
    ("A 60-minute session, onsite or online, anywhere in Colombia.", "A 60-minute session, on-site or online, anywhere in Thailand."),
    ("Let’s talk about Lunch &amp; Learn sessions for your team in Colombia and how we can support its growth.",
     "Let’s talk about Lunch &amp; Learn sessions for your team in Thailand."),
    ("We reply within 1&nbsp;working day and use your details only to answer this enquiry.",
     "We reply in less than 1&nbsp;working day and use your details only to answer this enquiry."),
]
for k, v in WORDS:
    sub1(k, v)

GOLD, GOLDL = V["gold"], V["sky"]          # #D09828 rules and arcs; #E0B040 the light gold on navy


def art(name, tone, size, sparks=None, cls=""):
    c = f' class="{cls}"' if cls else ""
    extra = ca.sparks(76, 18, sparks) if sparks else ""
    return (f'<svg{c} viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF")}{extra}</svg>')


# ---- 5 · the help cards: the Thai mock-up's three cards on the deep teal band + the centred button
ARROW = re.search(r'<a class="mlt-btn mlt-btn--fill" href="' + re.escape(CUST) + r'"[^>]*>.*?(<svg.*?</svg>)</a>', out, re.S).group(1)
HELP = [("target", "#F66C66", "Can’t find the right topic?",
         "Tell us your workplace challenge and we’ll suggest a suitable talk.", "Get a suggestion"),
        ("gears", "#662AB4", "Need a customised topic?",
         "Adapt the content to your team’s goals and industry.", "Ask for a custom topic"),
        ("calendar", "#0C9C54", "Ready to bring learning to your team?",
         "Arrange a focused session at a time that suits your organisation.", "Plan a session")]
cards = "".join(f'<li style="--tone:{t}"><a class="{x}-h3c__card" href="#{x}-enquire"><span class="{x}-h3c__ic">{art(i, t, 84, GOLD)}</span>'
                f'<b>{h}</b><span class="{x}-h3c__p">{p}</span><span class="{x}-h3c__go">{g}{ARROW}</span></a></li>'
                for i, t, h, p, g in HELP)
ARCS = (f'<svg class="{x}-harc {x}-harc--tl" viewBox="0 0 200 200" aria-hidden="true" focusable="false"><g fill="none" stroke="{GOLD}" stroke-width="1.5">'
        '<path d="M-20 150A170 170 0 0 1 150 -20"/><path d="M-20 120A140 140 0 0 1 120 -20" opacity=".6"/><path d="M-20 90A110 110 0 0 1 90 -20" opacity=".35"/></g></svg>'
        f'<svg class="{x}-harc {x}-harc--br" viewBox="0 0 200 200" aria-hidden="true" focusable="false"><g fill="none" stroke="{GOLD}" stroke-width="1.5">'
        '<path d="M220 50A170 170 0 0 0 50 220"/><path d="M220 80A140 140 0 0 0 80 220" opacity=".6"/><path d="M220 110A110 110 0 0 0 110 220" opacity=".35"/></g></svg>')
HELP_SEC = (f'<section id="{x}-help" class="{x}-section {x}-help">{ARCS}<div class="{x}-wrap"><h2 class="{x}-sr">How we can help</h2>'
            f'<ul class="{x}-h3c">{cards}</ul><p class="{x}-h3c__cta"><a class="{x}-btn {x}-btn--fill" href="{CUST}" target="_blank" '
            f'rel="noopener"><span>Explore Customised <span class="{x}-wide">Corporate </span>Training</span>{ARROW}</a></p></div></section>')
cut(f'<section id="{x}-help" ', "</section>", HELP_SEC, "help section")

# ---- 6 · the category icons: a section of their own, Qatar's 17 glyphs in the Thai strip's colours
COUNTS = dict(re.findall(r'aria-label="([^"]+): (\d+) topics"', out))
assert sum(int(v) for v in COUNTS.values()) == 232 and len(COUNTS) == 17


def art_on(name, tone, on, size=40):
    g, g2, d = ("#FFFFFF", ca.mix(tone, "#FFFFFF", .55), tone) if on else (tone, ca.mix(tone, "#FFFFFF", .45), "#FFFFFF")
    return (f'<svg class="{x}-aic__{"on" if on else "off"}" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" '
            f'focusable="false">{ca.ICONS[name](g, g2, d)}</svg>')


tiles = []
for i, (_k, lab, icn, tone) in enumerate(AREAS, 1):
    la = lab.replace("&", "&amp;")
    tiles.append(f'<li><button type="button" class="{x}-atile" data-area="a{i}" style="--tone:{tone}" aria-pressed="false" '
                 f'aria-label="{la}: {COUNTS[la]} topics"><span class="{x}-aic">{art_on(icn, tone, False)}{art_on(icn, tone, True)}</span>'
                 f'<span class="{x}-atl">{la}</span></button></li>')
cut(f'<ul class="{x}-cats">', "</ul>", f'<ul class="{x}-cats">{"".join(tiles)}</ul>', "tiles")
sub1(f'</div>\n<div id="{x}-areas" class="{x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2>',
     f'</div></section>\n<section id="{x}-areas" class="{x}-section {x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2>')
sub1(f'</ul></div></div></section>\n<section id="{x}-topics"', f'</ul></div></section>\n<section id="{x}-topics"')
sub1(f'class="{x}-section {x}-topics {x}-panel {x}-panel--aqua"', f'class="{x}-section {x}-topics {x}-panel {x}-panel--page"')
m = re.search(r"var AREAS=(\[.*?\]),AK=", out)
tab = json.loads(m.group(1))
for a, (_k, lab, _i, tone) in zip(tab, AREAS):
    assert a["n"] == lab, (a["n"], lab)
    a["t"] = tone
out = out[:m.start(1)] + json.dumps(tab, ensure_ascii=False) + out[m.end(1):]

# ---- 7 · At a Glance icons: the mock-up's set in solid circles (green stack, gold clock, blue laptop, violet people,
#          teal pin, gold chat), in Columbia's order of the six facts
FACTS = [("layers", "#0C9C54"), ("clock", "#C98A10"), ("monitor", "#3C8AE4"), ("people", "#662AB4"), ("map-pin", "#0C8A72"), ("chat", "#C98A10")]
g0 = out.index('<dl class="mlt-gl__grid">'); g1 = out.index("</dl>", g0)
grid = out[g0:g1]
cells = list(re.finditer(r'<div style="--tone:#[0-9A-Fa-f]{6}"><span class="mlt-gl__ic"><svg .*?</svg></span>', grid, re.S))
assert len(cells) == 6
for (icn, tone), mm in zip(FACTS, cells):
    grid = grid.replace(mm.group(0), f'<div style="--tone:{tone}"><span class="mlt-gl__ic">{art(icn, tone, 26)}</span>')
out = out[:g0] + grid + out[g1:]

# ---- 8 · the hero: a dotted gold curve along the photo's left edge (the mock-up's) for Columbia's hills
cut(f'<svg class="{x}-wave {x}-wave--hero"', "</svg>",
    f'<svg class="{x}-hcurve" viewBox="0 0 100 600" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    f'<path d="M86 -4C40 150 22 330 30 604" fill="none" stroke="{GOLD}" stroke-width="3.5" stroke-dasharray="0 10" '
    f'vector-effect="non-scaling-stroke" stroke-linecap="round"/></svg>', "hero hills")

# ---- 9 · the side card: Columbia's photo card, its foot in the Thai mock-up's words and rows
PHONE = '<path d="M6.6 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.1 6.1l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2z"/>'
ICO = lambda p: (f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" '
                 f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{p}</svg>')
ROWS = [("#0C9C54", PHONE, '<a href="tel:+6567146663">+65&nbsp;6714&nbsp;6663</a>'),
        ("#F66C66", ks.FOOT_ICONS["mail"], '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'),
        ("#3C8AE4", ks.FOOT_ICONS["globe"], f'<a href="{TH}/" target="_blank" rel="noopener">thailand.knowlesti.com</a>')]
FOOT_SC = (f'<div class="{x}-sc__foot"><span class="{x}-sc__rule" aria-hidden="true"></span><h3>We’re Here to Help</h3>'
           f'<p>Tell us what your team needs and we’ll help you select the right Lunch &amp; Learn topic.</p><ul class="{x}-sc__rows">'
           + "".join(f'<li style="--tone:{t}"><span class="{x}-sc__ic">{ICO(p)}</span>{a}</li>' for t, p, a in ROWS)
           + f'</ul><p class="{x}-sc__motto">Empowering Potential. Elevating Performance.</p></div>')
cut(f'<div class="{x}-sc__foot">', "</ul></div>", FOOT_SC, "side card foot")

# ---- 10 · the colours: Columbia's palette -> Thailand's (DESIGN.md -> Build values), tints recomputed
VARS_CO = re.search(r"--deep:#061E3C;.*?--orange:#C07818;", out).group(0)
assert out.count(VARS_CO) == 1
TV = {"deep": V["deep"], "navy": V["navy"], "navy2": V["navy2"], "green": V["teal"], "green2": V["navy2"], "hill": GOLD,
      "amber": GOLD, "amber2": V["gold2"], "tag": V["tag"], "cream": V["cream"], "band": V["band"], "band2": V["band2"],
      "mint": V["band"], "line": V["line"], "ink": V["ink"], "muted": V["muted"], "white": "#FFFFFF", "bg": V["bg"],
      "aqua": V["aqua"], "sky": GOLDL, "blue": V["blue"], "orange": V["orange"]}
assert re.findall(r"--([a-z0-9]+):", VARS_CO) == list(TV), re.findall(r"--([a-z0-9]+):", VARS_CO)
out = out.replace(VARS_CO, "@@VARS@@")
BASE = {"#061E3C": V["deep"], "#0B2A48": V["navy"], "#12304E": V["navy2"], "#0C6642": V["teal"], "#127254": V["navy2"],
        "#4E9C72": GOLD, "#E49000": GOLD, "#EA9600": GOLDL, "#9A5F0A": V["gold2"], "#C07818": V["tag"],
        "#FCFAF9": V["cream"], "#F2EFE5": V["band"], "#F6F4ED": V["band2"], "#FAF8F4": "#F2F8F7", "#E2DED4": V["line"],
        "#E7E2D7": V["line"], "#E4EBFB": V["band2"], "#E3F2EA": V["mint"], "#E8EEF6": V["band2"], "#46536A": V["muted"],
        # Columbia's icon tones -> the Thai mock-up's many-coloured set
        "#007242": "#0C9C54", "#D23036": "#F66C66", "#7818C0": "#662AB4", "#005AB4": "#3C8AE4", "#06907E": "#0C8A72",
        "#F03C8A": "#F6726C", "#127E00": "#12A854"}
KEEP = {"#FFFFFF", "#3D4A4F", "#DCE6F5", "#C3CCDA", "#DCE4F0", "#415970"} | {a[3].upper() for a in AREAS} \
    | {v.upper() for v in BASE.values()}
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def tint_of(h):
    """(base, t) when h = base mixed with white at t (each channel within 3), else None."""
    c = rgb(h)
    best = None
    for b in BASE:
        bb = rgb(b)
        k = max(range(3), key=lambda i: abs(bb[i] - 255))
        if abs(bb[k] - 255) < 40:
            continue
        t = (c[k] - bb[k]) / (255 - bb[k])
        if not 0 < t < 1:
            continue
        err = max(abs(bb[i] + t * (255 - bb[i]) - c[i]) for i in range(3))
        if err <= 3 and (best is None or err < best[2]):
            best = (b, t, err)
    return best


def recolour(text):
    seen = {h.upper() for h in re.findall(r"#[0-9A-Fa-f]{6}\b", text)}
    left, mp = [], {}
    for h in seen:
        if h in BASE:
            mp[h] = BASE[h]
        elif h in KEEP:
            continue
        else:
            tb = tint_of(h)
            if tb:
                mp[h] = ca.mix(BASE[tb[0]], "#FFFFFF", tb[1]).upper()
            else:
                left.append(h)
    text = re.sub(r"#[0-9A-Fa-f]{6}\b", lambda mt: mp.get(mt.group(0).upper(), mt.group(0)), text)
    return text, left


# the new parts (tiles, help, side card foot, facts icons) are already Thai: keep them out of the map
NEW = [(f'<ul class="{x}-cats">', "</ul>"), (f'<section id="{x}-help" ', "</section>"), (f'<div class="{x}-sc__foot">', "</ul>"),
       ('<dl class="mlt-gl__grid">', "</dl>"), (f'<svg class="{x}-hcurve"', "</svg>")]
holes = []
for start, end in NEW:
    i = out.index(start)
    j = out.index(end, i) + len(end)
    holes.append(out[i:j])
    out = out[:i] + f"@@HOLE{len(holes) - 1}@@" + out[j:]
out, left = recolour(out)
print("colours left as they were:", sorted(left))
for a, b in [("rgba(6,30,60", "rgba(8,36,56"), ("rgba(12,102,66", "rgba(8,72,88"), ("rgba(18,114,84", "rgba(11,74,94"),
             ("rgba(228,144,0", "rgba(208,152,40")]:
    out = out.replace(a, b)
for k, h in enumerate(holes):
    sub1(f"@@HOLE{k}@@", h)
out = out.replace("@@VARS@@", "".join(f"--{k}:{v};" for k, v in TV.items()))

# ---- 11 · the global KTI footer in the last widget (footer.md; the site's footer is one © line). Course categories
#           -> hub 72's tabs (as the Thailand leadership draft)
HUB = S.url("corporate training courses hub")
FCATS = [("Leadership Training", "2626"), ("Communication Skills", "2622"), ("Customer Service", "2624"), ("Soft Skills", "2621"),
         ("Problem Solving", "26211"), ("Teamwork and Collaboration", "26214"), ("Personal Development", "26210"), ("Conflict Resolution", "2623")]
FOOT = ks.site_footer(x, S, [(n, f"{HUB}#elementor-tab-title-{k}") for n, k in FCATS])
sub1("<!--kti:el:html-->\n<script>", f'<!--kti:el:html-->\n<div class="{x}-page">\n{FOOT}\n</div>\n<script>')

# ---- 12 · Thailand's layer (DESIGN.md -> One row per section), at the end of the style block
LAYER = """
/* ===== Thailand (from-columbia.py, 2026-12-17): the mock-ups' off-white page, pale aqua bands, teal-navy and gold ===== */
body:has(.mlt-page) #colophon{display:none!important}
.mlt-page .mlt-pill{background:var(--mintpill);color:var(--deep)}
.mlt-page .mlt-tag{color:var(--tag)}
.mlt-page .mlt-libhead .mlt-h2 em,.mlt-page .mlt-h2 em{color:var(--amber2)}
/* hero: the photo to the page edge with the mock-up's dotted gold curve along its left edge */
.mlt-page .mlt-hcurve{position:absolute;top:0;bottom:0;right:calc(50% - 36px);width:120px;height:100%;z-index:1;pointer-events:none;overflow:visible}
@container (max-width:1100px){.mlt-page .mlt-hcurve{right:calc(42% - 36px)}}
@container (max-width:767px){.mlt-page .mlt-hcurve{display:none}}
/* the category icons: a section of their own on the pale aqua band (user rule 1) */
.mlt-page section.mlt-areas{padding:0;margin:0!important;background:var(--band);border-bottom:1px solid var(--line)}
.mlt-page section.mlt-areas::before{background:linear-gradient(90deg,var(--navy) 0 62%,var(--amber) 62% 100%)}
.mlt-page .mlt-cats .mlt-atile{color:var(--navy)}
/* the library on the page colour */
.mlt-page .mlt-panel--page{background:var(--bg);border-bottom:1px solid var(--line)}
/* help cards: the Thai mock-up's (white cards on the deep teal band with gold arcs), the button under them */
.mlt-page section.mlt-help{position:relative;overflow:hidden;isolation:isolate;background:linear-gradient(160deg,var(--tealband) 0,var(--tealband2) 100%)}
.mlt-page .mlt-harc{position:absolute;width:220px;height:220px;z-index:-1;pointer-events:none}
.mlt-page .mlt-harc--tl{left:0;top:0}
.mlt-page .mlt-harc--br{right:0;bottom:0}
.mlt-page ul.mlt-h3c{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-h3c>li{margin:0;display:flex}
.mlt-page .mlt-h3c__card{flex:1;display:flex;flex-direction:column;align-items:center;gap:10px;padding:32px 28px 28px;border-radius:16px;background:#fff;box-shadow:0 10px 30px rgba(0,30,40,.22);text-align:center;color:var(--ink);transition:transform .35s var(--ease),box-shadow .35s var(--ease)}
.mlt-page .mlt-h3c__card:hover{transform:translateY(-3px);box-shadow:0 18px 32px -14px color-mix(in srgb,var(--tone) 75%,#000)}
.mlt-page .mlt-h3c__ic{display:grid;place-items:center;width:112px;height:112px;margin-bottom:6px;border-radius:50%;background:radial-gradient(circle,color-mix(in srgb,var(--tone) 12%,#fff) 0 62%,transparent 63%)}
.mlt-page .mlt-h3c__card b{font:800 clamp(21px,2cqi,25px)/1.2 var(--hf);letter-spacing:-.02em;color:var(--deep)}
.mlt-page .mlt-h3c__p{font-size:16px;line-height:1.55;color:var(--muted);max-width:30ch}
.mlt-page .mlt-h3c__go{margin-top:auto;padding-top:6px;display:inline-flex;align-items:center;gap:6px;font:700 15px/1.3 var(--bf);color:var(--navy)}
.mlt-page .mlt-h3c__go svg{width:16px;height:16px;transition:transform .25s var(--ease)}
.mlt-page .mlt-h3c__card:hover .mlt-h3c__go svg{transform:translateX(3px)}
.mlt-page .mlt-h3c__card:focus-visible{outline:2px solid #fff;outline-offset:3px}
.mlt-page p.mlt-h3c__cta{margin:32px 0 0;text-align:center}
.mlt-page .mlt-h3c__cta .mlt-btn{background:var(--navy);color:#fff;box-shadow:inset 0 0 0 2px var(--sky)}
.mlt-page .mlt-h3c__cta .mlt-btn:hover{background:var(--deep)}
.mlt-page .mlt-h3c__cta .mlt-btn:focus-visible{outline-color:#fff}
@container (max-width:960px){.mlt-page ul.mlt-h3c{grid-template-columns:minmax(0,1fr);gap:16px}.mlt-page .mlt-h3c__card{flex-direction:row;flex-wrap:wrap;text-align:left;align-items:center;column-gap:20px;padding:22px}
.mlt-page .mlt-h3c__ic{width:84px;height:84px;margin:0}.mlt-page .mlt-h3c__ic svg{width:64px;height:64px}.mlt-page .mlt-h3c__card b{flex:1 1 200px}
.mlt-page .mlt-h3c__p{flex:1 1 100%;max-width:none}.mlt-page .mlt-h3c__go{margin-top:0}.mlt-page .mlt-harc{width:150px;height:150px}}
@container (max-width:767px){.mlt-page section.mlt-help{padding:32px 0}.mlt-page p.mlt-h3c__cta{margin-top:24px}.mlt-page .mlt-h3c__cta .mlt-btn{width:100%;justify-content:center}}
/* the side card: Columbia's photo card (user rule 4) over a teal-navy foot with a thin gold rule */
.mlt-page .mlt-sc--c{background:var(--navy)}
.mlt-page .mlt-sc__rule{display:block;width:56px;height:3px;border-radius:2px;background:var(--amber);margin:0 0 14px}
.mlt-page ul.mlt-sc__rows{display:grid;gap:10px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-sc__rows li{display:flex;align-items:center;gap:12px;margin:0;min-width:0}
.mlt-page .mlt-sc__ic{flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--tone);color:#fff}
.mlt-page .mlt-sc__rows a{font:700 16px/1.3 var(--bf);color:#fff!important;overflow-wrap:anywhere;border-bottom:1px solid transparent;transition:border-color .2s var(--ease),color .2s var(--ease)}
.mlt-page .mlt-sc__rows a:hover{color:var(--sky)!important;border-bottom-color:var(--sky)}
.mlt-page p.mlt-sc__motto{margin:18px 0 0;padding-top:14px;border-top:1px solid rgba(224,176,64,.35);font:700 14px/1.4 var(--hf);letter-spacing:.02em;color:var(--sky)}
"""
LAYER = LAYER.replace("var(--mintpill)", V["mint"]).replace("var(--tealband)", V["teal"]).replace("var(--tealband2)", V["teal2"])
sub1("</style>", LAYER.strip() + "\n" + ks.footer_css(x, accent=V["navy"]).strip() + "\n</style>")

# the source page's names in CSS / script comments: the family's words (a grep for another country must come back empty)
out = re.sub(r"/\*.*?\*/", lambda mt: re.sub(r"(?i)\b(columbia|colombia|qatar)(['’]s)?\b", "the family's", mt.group(0)), out, flags=re.S)
for bad in ("columbia", "colombia", "qatar", "Cocora", "12858", "9865", "9915", "9908", "santa-marta", "medell", "bogot"):
    hits = [mt.start() for mt in re.finditer(bad, out, re.I)]
    assert not hits, (bad, out[hits[0] - 80:hits[0] + 80])
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", out)
assert len(parts) == 3 and parts[1].count('[forminator_form id="19405"]') == 1 and "[forminator_form" not in parts[0] + parts[2]
assert out.count("<h1") == 1 and 'data-faq="0"' in out and "2026&ndash;2027" in parts[2]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print(OUT, len(out.encode()), "bytes;", n_talk, "talk links")
print("colours now", collections.Counter(h.upper() for h in re.findall(r"#[0-9a-fA-F]{6}\b", out)).most_common(24))
