#!/usr/bin/env python3
"""Columbia lunch mother page (live 595 as saved, sha a000f424067e5b82: the signed-off page with its Tweaks 1-4 and the
polished category tiles) -> Malaysia draft (Stage 2, 2026-12-17), in the Malaysia mock-ups' look.

Why a copy: the job command (user, 2026-12-17): the library follows Columbia's, the facts strip becomes Columbia's At a
Glance, the form looks like Columbia's and the side card is **Columbia's photo card** (our pick, section map question 1,
approved with every default); the category icons and their number follow Qatar's (17, a section of their own,
beautified). The look: this page's own palette (DESIGN.md -> Build values: deep green, navy buttons, gold, the pale mint
pill, the mock-up's five-colour icons), a heavy serif (Newsreader 800, the Malaysia leadership page's U31 face), the gold
lattice corners. Malaysia's theme footer is one (c) line, so the page carries the global KTI footer, as the Malaysia
leadership draft 32867 (section map question 10).

Input (bridge, kti.toDisk): shared/tools/.bridge/work/co-lunch-595.html = Columbia live 595 as saved.
Output: shared/tools/.bridge/out/malaysia-motherpages-lunch-s2.html, pasted on the new draft (kti.elCreate).
A record of the first paste, never re-run over later tweaks (PIPELINE.md -> Saving).

  python3 -I countries/Malaysia/motherpages-lunch/from-columbia.py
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

SRC = os.path.join(R, "shared/tools/.bridge/work/co-lunch-595.html")
OUT = os.path.join(R, "shared/tools/.bridge/out/malaysia-motherpages-lunch-s2.html")
out = open(SRC, encoding="utf-8").read()
CO, MY = "https://columbia.knowlesti.com", "https://malaysia.knowlesti.com"
UP = MY + "/wp-content/uploads/"
FORM = "32883"

def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:140])
    out = out.replace(old, new)

def design(name):
    t = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
    return json.loads(re.search(r"^\| `" + name + r"` \| `(.+?)` \|", t, re.M).group(1))
V, AREAS_D = design("VARS"), design("AREAS")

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
my, my_area = cat("Malaysia")
assert set(co) == set(my) and len(my) == 232, set(co) ^ set(my)
assert co_area == my_area, "the areas differ"
n_talk = 0
for name, p in co.items():
    k = out.count(f'"{CO}{p}"')
    assert k >= 1, name
    n_talk += k
    out = out.replace(f'"{CO}{p}"', f'"{MY}{my[name]}"')
for m in re.finditer(r'<li data-area="a(\d+)"[^>]*><a href="([^"]+)"', out):
    nm = next(n for n, p in my.items() if MY + p == m.group(2))
    assert int(m.group(1)) == my_area[nm], (nm, m.group(1))

# ---- 2 · other site links (DOMAIN.md -> URLs)
sub1(f"{CO}/customized-corporate-training-in-colombia/", f"{MY}/customized-corporate-training-in-malaysia/")

# ---- 3 · photos (section-map.md -> Photo slots; paths and sizes from the site's REST media, 2026-12-17)
def sizes(base, ext, full, steps):
    return [(f"{base}-{w}x{h}.{ext}", w) for w, h in steps] + [(f"{base}.{ext}", full)]
PHOTOS = {
    "IMG-01": (32850, "2026/12/about-us-who-we-are-malaysia.webp", 1344, 896,
               sizes("2026/12/about-us-who-we-are-malaysia", "webp", 1344, [(768, 512), (1024, 683)])),
    "BG-02": (28756, "2026/10/kuala-lumpur-skyline-dusk.webp", 2400, 900,
              sizes("2026/10/kuala-lumpur-skyline-dusk", "webp", 2400, [(768, 288), (1024, 384), (1536, 576), (2048, 768)])),
    "IMG-03": (32854, "2026/12/contact-us-malaysia-hero.webp", 1344, 896,
               sizes("2026/12/contact-us-malaysia-hero", "webp", 1344, [(768, 512), (1024, 683)])),
}
for slot, (mid, path, w, h, ss) in PHOTOS.items():
    i = out.index(f'data-img="{slot}"')
    m = re.compile(r"<img [^>]+>").search(out, i)
    t = m.group(0)
    t = re.sub(r'data-standin="\d+"', f'data-standin="{mid}"', t)
    t = re.sub(r'\ssrc="[^"]+"', f' src="{UP}{path}"', t)
    t = re.sub(r'srcset="[^"]+"', 'srcset="' + ", ".join(f"{UP}{p} {sw}w" for p, sw in ss) + '"', t)
    t = re.sub(r'width="\d+" height="\d+"', f'width="{w}" height="{h}"', t)
    out = out[:m.start()] + t + out[m.end():]
sub1("object-fit:cover;object-position:50% 45%", "object-fit:cover;object-position:60% 45%")   # IMG-01: the table

# ---- 4 · the form and the words (section-map.md, approved 2026-12-17 with every default)
WORDS = [
    ('[forminator_form id="12858"]', f'[forminator_form id="{FORM}"]'),
    ("Lunch &amp; Learn Talks <span>in Columbia</span>", "Lunch &amp; Learn Talks <span>in Malaysia</span>"),
    ("Teams across Colombia can choose from a library of 232&nbsp;practical lunch &amp; learn topics: 60-minute talks "
     "(longer on request) that inform, engage and give your people ideas they can use straight away.",
     "Choose from our library of 232&nbsp;practical lunch &amp; learn topics: 60-minute talks (longer on request) that "
     "help your team learn over lunch."),
    ("We can help your team in Colombia shortlist the Lunch &amp; Learn topics that fit.",
     "Get recommendations based on your team’s goals and needs."),
    ("We can tailor a topic to your business needs, industry context or audience.",
     "We can adapt the learning to your workplace and context."),
    ("We can arrange a practical session for your team in Colombia, onsite or online.",
     "Request a proposal and we’ll help you plan the right session."),
    ("<dd>Onsite or online</dd>", "<dd>At your office, anywhere in Malaysia</dd>"),
    ("<dd>38 cities across Colombia</dd>", "<dd>34 cities across Malaysia</dd>"),
    ("A 60-minute session, onsite or online, anywhere in Colombia.", "A 60-minute session at your office, anywhere in Malaysia."),
    ("Let’s talk about Lunch &amp; Learn sessions for your team in Colombia and how we can support its growth.",
     "Drop us an enquiry and let’s explore how a Lunch &amp; Learn session can support your team’s learning goals."),
    ('<p class="mlt-eyebrow">Lunch &amp; Learn in Colombia</p>', '<p class="mlt-eyebrow">We’re Here to Help</p>'),
    ("<p>A 60-minute session over lunch, onsite or online.</p>",
     "<p>Share your needs and we’ll recommend suitable topics and tailor the session to your team in Malaysia.</p>"),
]
for k, v in WORDS:
    sub1(k, v)

# ---- 5 · fonts: Plus Jakarta Sans -> Newsreader 800 (headings), Inter stays
sub1("family=Plus+Jakarta+Sans:wght@700;800", "family=Newsreader:opsz,wght@6..72,700;6..72,800")
sub1("--hf:'Plus Jakarta Sans',system-ui,sans-serif;", "--hf:'Newsreader',Georgia,serif;")

# ---- 6 · colours: Columbia's roles -> Malaysia's (DESIGN.md -> VARS, the same keys)
VARS_CO = re.search(r"--deep:#061E3C;.*?--orange:#C07818;", out).group(0)
assert out.count(VARS_CO) == 1
assert re.findall(r"--([a-z0-9]+):", VARS_CO) == list(V), "VARS keys differ"
out = out.replace(VARS_CO, "@@VARS@@")
C = {"#0C6642": V["green"], "#127254": V["green2"], "#4E9C72": V["hill"], "#E49000": V["amber"], "#9A5F0A": V["amber2"],
     "#C07818": V["tag"], "#061E3C": V["deep"], "#0B2A48": V["navy"], "#12304E": V["navy2"], "#FCFAF9": V["cream"],
     "#F2EFE5": V["band"], "#E4EBFB": V["band2"], "#E3F2EA": V["mint"], "#E2DED4": V["line"], "#46536A": V["muted"],
     # Columbia's icon tones (help, facts, script) -> the Malaysia mock-ups' five (blue, teal, coral, amber, purple)
     "#007242": "#22A88F", "#EA9600": "#E8A033", "#D23036": "#F2806A", "#7818C0": "#9F5CC9", "#005AB4": "#2A7EDE",
     "#06907E": "#22A88F", "#127E00": "#22A88F", "#F03C8A": "#F2806A", "#E8EEF6": "#E5F0F8"}
pat = re.compile("|".join(sorted((re.escape(k) for k in C), key=len, reverse=True)) + r"(?![0-9a-fA-F])", re.I)
out = pat.sub(lambda mt: C[mt.group(0).upper()], out)
for k, v in {"6,30,60": "7,68,59", "12,102,66": "14,107,85", "228,144,0": "226,174,74", "18,114,84": "19,134,107"}.items():
    out = out.replace(f"rgba({k},", f"rgba({v},")
out = out.replace("@@VARS@@", "".join(f"--{k}:{v};" for k, v in V.items()))

def art(name, tone, size=44, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF")}</svg>')

# ---- 7 · the area strip: Qatar's 17 (labels and Style D icons) in the Malaysia strip's colours, Columbia's polished
#          tiles, a <section> of its own (section-map.md row 2)
counts = collections.Counter(my_area.values())
AR = [dict(key=f"a{i + 1}", name=lab, icon=icn, tone=col, n=counts[i + 1]) for i, (k, lab, icn, col) in enumerate(AREAS_D)]
assert len(AR) == 17 and sum(a["n"] for a in AR) == 232
def art_on(name, tone, on, size=40):
    g, g2, d = ("#FFFFFF", ca.mix(tone, "#FFFFFF", .55), tone) if on else (tone, ca.mix(tone, "#FFFFFF", .45), "#FFFFFF")
    return (f'<svg class="mlt-aic__{"on" if on else "off"}" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, d)}</svg>')
esc = lambda s: s.replace("&", "&amp;")
tiles = "".join(f'<li><button type="button" class="mlt-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" aria-pressed="false" '
                f'aria-label="{esc(a["name"])}: {a["n"]} topics"><span class="mlt-aic">{art_on(a["icon"], a["tone"], False)}{art_on(a["icon"], a["tone"], True)}</span>'
                f'<span class="mlt-atl">{esc(a["name"])}</span></button></li>' for a in AR)
a = out.index('<ul class="mlt-cats">') + len('<ul class="mlt-cats">')
b = out.index("</ul>", a)
assert out[a:b].count('class="mlt-atile"') == 17
out = out[:a] + tiles + out[b:]
sub1('</div>\n<div id="mlt-areas" class="mlt-areas"><div class="mlt-wrap"><h2 class="mlt-sr">Lunch talk areas</h2><ul class="mlt-cats">',
     '</div></section>\n<section id="mlt-areas" class="mlt-section mlt-areas"><div class="mlt-wrap"><h2 class="mlt-sr">Lunch talk areas</h2><ul class="mlt-cats">')
sub1('</ul></div></div></section>\n<section id="mlt-topics"', '</ul></div></section>\n<section id="mlt-topics"')

# ---- 8 · the library's script data: the area pills' dots in the Malaysia colours; the card banners green / navy / gold
#          on mint or sand by turns, labels green or navy (>= 6:1 on white)
SAND = V["band"]
BAN = [(V["green"], V["mint"], V["green"]), (V["navy"], SAND, V["navy"]), (V["amber"], V["mint"], V["green"]),
       (V["green"], SAND, V["green"]), (V["navy"], V["mint"], V["navy"]), (V["amber"], SAND, V["navy"]),
       (V["green2"], V["mint"], V["green"]), (V["navy"], SAND, V["navy"])]
SHAPES = [ca.ICONS[n] for n in ("target", "star", "chart", "cube", "puzzle", "bulb")]
SHAPES_JS = json.dumps([[f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{f(b_[0], ca.mix(b_[0], "#FFFFFF", .42), "#FFFFFF")}</svg>'
                         for f in SHAPES] for b_ in BAN])
AREAS_JS = json.dumps([dict(k=a_["key"], n=a_["name"], t=a_["tone"], b=i % 8, bt=BAN[i % 8][0], bb=BAN[i % 8][1], bl=BAN[i % 8][2])
                       for i, a_ in enumerate(AR)])
out, k1 = re.subn(r"var AREAS=\[\{.*?\}\],AK=\{\}", lambda _: f"var AREAS={AREAS_JS},AK={{}}", out, flags=re.S)
out, k2 = re.subn(r"var SHAPES=\[\[.*?\]\],mArea=", lambda _: f"var SHAPES={SHAPES_JS},mArea=", out, flags=re.S)
assert (k1, k2) == (1, 1), (k1, k2)

# ---- 9 · the help cards' icons (the mock-up's: blue compass, amber sliders, coral people) and the At a Glance icons
#          (the mock-up strip's: blue book, teal stopwatch, coral laptop, purple cap, teal pin, amber chat)
HELP = [("compass", "#2A7EDE"), ("toggle", "#E8A033"), ("people", "#F2806A")]
h0 = out.index('<section id="mlt-help"'); h1 = out.index("</section>", h0)
sec = out[h0:h1]
lis = list(re.finditer(r'<li style="--tone:#[0-9A-Fa-f]{6}">(.*?)</li>', sec, re.S))
assert len(lis) == 3
new = sec
for (icn, tone), m in zip(HELP, lis):
    body, k = re.subn(r'<svg viewBox="0 0 100 100" width="56" height="56".*?</svg>', lambda _: art(icn, tone, 56), m.group(1), count=1, flags=re.S)
    assert k == 1
    new = new.replace(m.group(0), f'<li style="--tone:{tone}">{body}</li>')
out = out[:h0] + new + out[h1:]
FACTS = [("book", "#2A7EDE"), ("clock", "#22A88F"), ("monitor", "#F2806A"), ("cap", "#9F5CC9"), ("map-pin", "#22A88F"), ("chat", "#E8A033")]
g0 = out.index('<dl class="mlt-gl__grid">'); g1 = out.index("</dl>", g0)
cells = list(re.finditer(r'<div style="--tone:#[0-9A-Fa-f]{6}"><span class="mlt-gl__ic"><svg .*?</svg></span>', out[g0:g1], re.S))
assert len(cells) == 6
grid = out[g0:g1]
for (icn, tone), m in zip(FACTS, cells):
    grid = grid.replace(m.group(0), f'<div style="--tone:{tone}"><span class="mlt-gl__ic">{art(icn, tone, 26)}</span>')
out = out[:g0] + grid + out[g1:]

# ---- 10 · the gold arabesque lattice (the mock-ups' corners: hero top left, the side card's foot top right), an ogee
#           tile in gold lines fading out from its corner; the hero's hidden hill swoosh removed
def lattice(cls, fade_from):
    pid, mid = f"mltlp-{cls}", f"mltlm-{cls}"
    cx, cy = fade_from
    return (f'<svg class="mlt-lat mlt-lat--{cls}" viewBox="0 0 240 180" aria-hidden="true" focusable="false"><defs>'
            f'<pattern id="{pid}" width="30" height="40" patternUnits="userSpaceOnUse">'
            f'<path d="M15 0C15 10 27 10 27 20S15 30 15 40M15 0C15 10 3 10 3 20S15 30 15 40M0 20h3M27 20h3" fill="none" '
            f'stroke="{V["amber"]}" stroke-width="1.3"/></pattern>'
            f'<radialGradient id="{mid}g" cx="{cx}" cy="{cy}" r="1"><stop offset="0" stop-color="#fff"/>'
            f'<stop offset=".75" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<mask id="{mid}"><rect width="240" height="180" fill="url(#{mid}g)"/></mask></defs>'
            f'<rect width="240" height="180" fill="url(#{pid})" mask="url(#{mid})"/></svg>')
out, k = re.subn(r'<svg class="mlt-wave mlt-wave--hero".*?</svg>', "", out, count=1, flags=re.S)
assert k == 1
sub1('<section id="mlt-hero" class="mlt-section mlt-hero"><div class="mlt-hero__top">',
     '<section id="mlt-hero" class="mlt-section mlt-hero"><div class="mlt-hero__top">' + lattice("hero", ("0", "0")))
sub1('<div class="mlt-sc__foot">', '<div class="mlt-sc__foot">' + lattice("card", ("1", "0")))

# ---- 11 · the global KTI footer (the site's own is one (c) line): kti_starter.site_footer, the leadership draft's
#           categories (the corporate hub 66's tabs); the site's line hidden on this page only
S = kb.site(HERE)
HUB = S.url("corporate training courses hub")
FCATS = [("Leadership Training", "6316"), ("Communication Skills", "6312"), ("Customer Service", "6314"), ("Soft Skills", "6311"),
         ("Problem Solving", "63111"), ("Teamwork and Collaboration", "63114"), ("Personal Development", "63110"), ("Conflict Resolution", "6313")]
FOOT = ks.site_footer("mlt", S, [(n, f"{HUB}#elementor-tab-title-{k}") for n, k in FCATS])
sub1('<div class="mlt-page" data-faq="0" data-site-footer>', '<div class="mlt-page" data-faq="0">')
sub1("</section>\n</div>\n<!--kti:el:html-->\n<script>",
     f'</section>\n</div>\n<!--kti:el:html-->\n<div class="mlt-page">{FOOT}</div>\n<script>')   # a widget of its own (no autop)

LAYER = f"""
/* Malaysia (Stage 2, 2026-12-17): the signed-off layout in the Malaysia mock-ups' look (DESIGN.md) */
.mlt-page .mlt-hero .mlt-pill{{background:#C0E4D2;color:{V["deep"]}}}
.mlt-page .mlt-h1,.mlt-page .mlt-h2,.mlt-page .mlt-sc h3{{letter-spacing:-.005em}}
.mlt-page .mlt-lat{{position:absolute;pointer-events:none;z-index:1}}
.mlt-page .mlt-lat--hero{{top:0;left:0;width:260px;height:195px;opacity:.55}}
.mlt-page .mlt-hero__top>.mlt-wrap{{position:relative;z-index:2}}
.mlt-page .mlt-sc__foot{{position:relative}}
.mlt-page .mlt-lat--card{{top:0;right:0;width:200px;height:150px;opacity:.6}}
.mlt-page .mlt-sc__foot>:not(.mlt-lat){{position:relative;z-index:2}}
@container (max-width:767px){{.mlt-page .mlt-lat--hero{{width:170px;height:128px;opacity:.4}}}}
.mlt-page section.mlt-areas{{background:#fff}}
.mlt-page .mlt-areas::before{{background:linear-gradient(90deg,var(--navy) 0 62%,var(--amber) 62% 100%)}}
""" + ks.footer_css("mlt", accent=V["green"]) + "body:has(.mlt-page) #colophon{display:none!important}\n"
i = out.index("</style>")
out = out[:i] + LAYER + out[i:]

# comments that name the other site
out = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"Columbia|Colombia", "the source page", m.group(0)), out, flags=re.S)
left = re.findall(r"(?i).{40}(?:colombia|columbia|cocora|medell|bogot|12858|9865|9915|9908|jakarta).{30}", out)
assert not left, left[:5]
gone = [h for h in list(C) + ["#4E9C72", "#127254"] if h.lower() in out.lower()]
assert not gone, gone
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", out)
assert len(parts) == 3 and parts[1].count(f'[forminator_form id="{FORM}"]') == 1 and 'id="mlt-footer"' in parts[2]
assert out.count("<h1") == 1 and 'data-faq="0"' in out and "data-site-footer" not in out
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print("talk links", n_talk, "bytes", len(out.encode()))
print("colours now", collections.Counter(x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", out)).most_common(24))
