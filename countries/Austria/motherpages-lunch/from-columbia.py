#!/usr/bin/env python3
"""Columbia lunch mother page (live 595 as saved, sha a000f424067e5b82: the signed-off page with its Tweaks 1-4 and the
polished category tiles) -> Austria draft (Stage 2, 2026-12-17), in the Austria mock-ups' look.

Why a copy: the job command (user, 2026-12-17): the library follows Columbia's, the facts strip becomes Columbia's At a
Glance, the form looks like Columbia's and (Stage 2 command) the side card is **Columbia's photo card**; the category
icons and their number follow Qatar's (17, a section of their own, beautified). The look: this page's own palette
(DESIGN.md -> Build values: navy, ice blue, pale gold pill, amber, the mock-up's bright icon set), the hero photo's
curved left edge with a thin amber line and three dots (the mock-up's, in place of Columbia's green hill swoosh).

Input (bridge, kti.toDisk): shared/tools/.bridge/work/co-lunch-595.html = Columbia live 595 as saved.
Output: shared/tools/.bridge/out/austria-motherpages-lunch-s2.html, pasted on the new draft (kti.elCreate).
A record of the first paste, never re-run over later tweaks (PIPELINE.md -> Saving).

  python3 -I countries/Austria/motherpages-lunch/from-columbia.py
"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(R, "shared", "tools"))
import kti_cardart as ca

SRC = os.path.join(R, "shared/tools/.bridge/work/co-lunch-595.html")
OUT = os.path.join(R, "shared/tools/.bridge/out/austria-motherpages-lunch-s2.html")
out = open(SRC, encoding="utf-8").read()
CO, AT = "https://columbia.knowlesti.com", "https://austria.knowlesti.com"
UP = AT + "/wp-content/uploads/"

def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:140])
    out = out.replace(old, new)

def design(name):
    t = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
    return json.loads(re.search(r"^\| `" + name + r"` \| `(.+?)` \|", t, re.M).group(1))
V, AREAS_D, PILL = design("VARS"), design("AREAS"), design("PILL")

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
at, at_area = cat("Austria")
assert set(co) == set(at) and len(at) == 232, set(co) ^ set(at)
assert co_area == at_area, "the areas differ"
n_talk = 0
for name, p in co.items():
    k = out.count(f'"{CO}{p}"')
    assert k >= 1, name
    n_talk += k
    out = out.replace(f'"{CO}{p}"', f'"{AT}{at[name]}"')
# every library row keeps its area key (a1-a17 = the catalogue's order)
for m in re.finditer(r'<li data-area="a(\d+)"[^>]*><a href="([^"]+)"', out):
    nm = next(n for n, p in at.items() if AT + p == m.group(2))
    assert int(m.group(1)) == at_area[nm], (nm, m.group(1))

# ---- 2 · other site links (DOMAIN.md -> URLs)
sub1(f"{CO}/customized-corporate-training-in-colombia/", f"{AT}/customized-corporate-training-in-austria/")

# ---- 3 · photos (section-map.md -> Photo slots): IMG-01 1486 (the hub's lunch photo), BG-02 80172 (Vienna),
#          IMG-03 80163 (five colleagues in a workshop discussion: the About page's "who we are", as Columbia's 9908)
P1486 = "2024/02/Corporate-Lunch-and-Learn-Lunch-Time-Talks-Austria"
PHOTOS = {
    "IMG-01": (1486, P1486 + "-scaled.jpg", 2560, 1707, [(f"{P1486}-768x512.jpg", 768), (f"{P1486}-1024x683.jpg", 1024),
               (f"{P1486}-1536x1024.jpg", 1536), (f"{P1486}-2048x1365.jpg", 2048), (P1486 + "-scaled.jpg", 2560)]),
}
for slot, mid, base in (("BG-02", 80172, "2026/12/vienna-stephansdom-old-town"), ("IMG-03", 80163, "2026/12/about-us-who-we-are-austria")):
    PHOTOS[slot] = (mid, base + ".webp", 1344, 896, [(f"{base}-768x512.webp", 768), (f"{base}-1024x683.webp", 1024), (base + ".webp", 1344)])
for slot, (mid, path, w, h, sizes) in PHOTOS.items():
    i = out.index(f'data-img="{slot}"')
    m = re.compile(r"<img [^>]+>").search(out, i)
    t = m.group(0)
    t = re.sub(r'data-standin="\d+"', f'data-standin="{mid}"', t)
    t = re.sub(r'\ssrc="[^"]+"', f' src="{UP}{path}"', t)
    t = re.sub(r'srcset="[^"]+"', 'srcset="' + ", ".join(f"{UP}{p} {sw}w" for p, sw in sizes) + '"', t)
    t = re.sub(r'width="\d+" height="\d+"', f'width="{w}" height="{h}"', t)
    out = out[:m.start()] + t + out[m.end():]
sub1("object-fit:cover;object-position:50% 45%", "object-fit:cover;object-position:62% 45%")   # IMG-01: the team

# ---- 4 · the form and the words (section-map.md, approved 2026-12-17)
WORDS = [
    ('[forminator_form id="12858"]', '[forminator_form id="81658"]'),
    ("Lunch &amp; Learn Talks <span>in Columbia</span>", "Lunch &amp; Learn Talks <span>in Austria</span>"),
    ("Teams across Colombia can choose", "Teams across Austria can choose"),
    ("We can help your team in Colombia shortlist", "We can help your team in Austria shortlist"),
    ("practical session for your team in Colombia, onsite", "practical session for your team in Austria, onsite"),
    ("<dd>38 cities across Colombia</dd>", "<dd>40 cities across Austria</dd>"),
    ("onsite or online, anywhere in Colombia.", "onsite or online, anywhere in Austria."),
    ("Lunch &amp; Learn in Colombia</p>", "Lunch &amp; Learn in Austria</p>"),
    ("sessions for your team in Colombia and how", "sessions for your team in Austria and how"),
]
for k, v in WORDS:
    sub1(k, v)

# ---- 5 · colours: Columbia's roles -> Austria's (DESIGN.md -> VARS, the same keys)
VARS_CO = re.search(r"--deep:#061E3C;.*?--orange:#C07818;", out).group(0)
assert out.count(VARS_CO) == 1
VARS_AT = "".join(f"--{k}:{v};" for k, v in V.items())
assert [k for k in re.findall(r"--([a-z0-9]+):", VARS_CO)] == list(V), "VARS keys differ"
out = out.replace(VARS_CO, "@@VARS@@")
C = {"#0C6642": V["green"], "#127254": V["green2"], "#4E9C72": V["hill"], "#E49000": V["amber"], "#9A5F0A": V["amber2"],
     "#C07818": V["tag"], "#061E3C": V["deep"], "#0B2A48": V["navy"], "#12304E": V["navy2"], "#FCFAF9": V["cream"],
     "#F2EFE5": V["band"], "#E4EBFB": V["band2"], "#E3F2EA": V["mint"], "#E2DED4": V["line"],
     # warm greys of the band gradient and the edge -> cool ones; the mint hover border -> a gold one
     "#E7E2D7": "#DCE6EF", "#F6F4ED": "#EEF6FC", "#FAF8F4": "#F6FAFD", "#C6E0D2": "#F3DCA0",
     # Columbia's icon tones (help, facts) -> the Austria mock-ups' (blue, amber, teal, navy, green, coral)
     "#007242": "#066FC9", "#EA9600": "#DA8D18", "#D23036": "#FA6A55", "#7818C0": "#104181", "#005AB4": "#0A98A0",
     "#06907E": "#5EA647", "#127E00": "#5EA647", "#F03C8A": "#FA6A55", "#E8EEF6": "#E4F2FB"}
pat = re.compile("|".join(sorted((re.escape(k) for k in C), key=len, reverse=True)) + r"(?![0-9a-fA-F])", re.I)
out = pat.sub(lambda mt: C[mt.group(0).upper()], out)
for k, v in {"6,30,60": "13,44,87", "12,102,66": "11,108,184", "228,144,0": "221,140,26", "18,114,84": "14,129,217"}.items():
    out = out.replace(f"rgba({k},", f"rgba({v},")
out = out.replace("@@VARS@@", VARS_AT)

def art(name, tone, size=44, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF")}</svg>')

# ---- 6 · the area strip: Qatar's 17 (labels and Style D icons) in the Austria strip's colours, Columbia's polished
#          tiles, a <section> of its own (section-map.md row 2)
counts = collections.Counter(at_area.values())
AR = [dict(key=f"a{i + 1}", ck=k, name=lab, icon=icn, tone=col, n=counts[i + 1]) for i, (k, lab, icn, col) in enumerate(AREAS_D)]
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

# ---- 7 · the library's script data: the area pills' dots in the Austria colours; the card banners blue / navy / amber
#          on pale gold or ice blue by turns, labels blue or navy (>= 5.5:1 on white)
ICE = V["band"]
BAN = [(V["green"], V["mint"], V["green"]), (V["navy"], ICE, V["navy"]), (V["amber"], V["mint"], V["green"]),
       (V["green"], ICE, V["green"]), (V["navy"], V["mint"], V["navy"]), (V["amber"], ICE, V["navy"]),
       (V["green2"], V["mint"], V["green"]), (V["navy"], ICE, V["navy"])]
SHAPES = [ca.ICONS[n] for n in ("target", "star", "chart", "cube", "puzzle", "bulb")]
SHAPES_JS = json.dumps([[f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{f(b_[0], ca.mix(b_[0], "#FFFFFF", .42), "#FFFFFF")}</svg>'
                         for f in SHAPES] for b_ in BAN])
AREAS_JS = json.dumps([dict(k=a_["key"], n=a_["name"], t=a_["tone"], b=i % 8, bt=BAN[i % 8][0], bb=BAN[i % 8][1], bl=BAN[i % 8][2])
                       for i, a_ in enumerate(AR)])
out, k1 = re.subn(r"var AREAS=\[\{.*?\}\],AK=\{\}", lambda _: f"var AREAS={AREAS_JS},AK={{}}", out, flags=re.S)
out, k2 = re.subn(r"var SHAPES=\[\[.*?\]\],mArea=", lambda _: f"var SHAPES={SHAPES_JS},mArea=", out, flags=re.S)
assert (k1, k2) == (1, 1), (k1, k2)

# ---- 8 · the help cards' icons (the mock-up's: blue magnifier, coral ruler, blue calendar) and the At a Glance icons
HELP = [("magnifier", "#066FC9"), ("set-square", "#FA6A55"), ("calendar", "#104181")]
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
FACTS = [("book", "#066FC9"), ("clock", "#DA8D18"), ("monitor", "#0A98A0"), ("cap", "#104181"), ("map-pin", "#5EA647"), ("chat", "#FA6A55")]
g0 = out.index('<dl class="mlt-gl__grid">'); g1 = out.index("</dl>", g0)
cells = list(re.finditer(r'<div style="--tone:#[0-9A-Fa-f]{6}"><span class="mlt-gl__ic"><svg .*?</svg></span>', out[g0:g1], re.S))
assert len(cells) == 6
grid = out[g0:g1]
for (icn, tone), m in zip(FACTS, cells):
    grid = grid.replace(m.group(0), f'<div style="--tone:{tone}"><span class="mlt-gl__ic">{art(icn, tone, 26)}</span>')
out = out[:g0] + grid + out[g1:]

# ---- 9 · the hero: Columbia's hill swoosh -> the mock-up's curved photo edge, a thin amber line beside it, three dots
#          (navy, amber, navy) on the line; the pills pale gold with dark text; the strip band ice blue with a navy-and-
#          amber rule on top
sub1('<svg class="mlt-wave mlt-wave--hero" viewBox="0 0 400 160" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
     f'<path d="M0 160C90 150 150 92 236 84c70-6 118 18 164-10v86z" fill="{V["green2"]}"/><path d="M60 160c80-6 140-46 214-52 56-5 94 10 126 0v52z" fill="{V["hill"]}" opacity=".85"/></svg>',
     '<div class="mlt-hcurve" aria-hidden="true"><svg viewBox="0 0 100 100" preserveAspectRatio="none" focusable="false">'
     f'<path d="M12 0C1.5 28 1.5 70 10 100" fill="none" stroke="{V["amber"]}" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>'
     '<i style="left:@@D1@@"></i><i class="mlt-hcurve__a" style="left:@@D2@@"></i><i style="left:@@D3@@"></i></div>')
def bez(t, p=(12, 1.5, 1.5, 10)):
    u = 1 - t
    return u ** 3 * p[0] + 3 * u * u * t * p[1] + 3 * u * t * t * p[2] + t ** 3 * p[3]
def bezy(t, p=(0, 28, 70, 100)):
    return bez(t, p)
for i, t in enumerate((.1, .5, .9), 1):
    out = out.replace(f"left:@@D{i}@@", f"left:{bez(t):.2f}%;top:{bezy(t):.2f}%")
MASK = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'%3E"
        "%3Cpath d='M14 0C3.5 28 3.5 70 12 100H100V0z'/%3E%3C/svg%3E\")")
LAYER = f"""
/* Austria (Stage 2, 2026-12-17): Columbia's signed-off layout in the Austria mock-ups' look (DESIGN.md) */
.mlt-page .mlt-pill{{background:{PILL["bg"]};color:{PILL["text"]}}}
.mlt-page .mlt-hero__img{{-webkit-mask-image:{MASK};mask-image:{MASK};-webkit-mask-size:100% 100%;mask-size:100% 100%;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat}}
.mlt-page .mlt-hcurve{{position:absolute;top:0;right:0;bottom:0;width:50%;z-index:1;pointer-events:none}}
.mlt-page .mlt-hcurve svg{{position:absolute;inset:0;width:100%;height:100%;overflow:visible}}
.mlt-page .mlt-hcurve i{{position:absolute;width:9px;height:9px;margin:-4.5px 0 0 -4.5px;border-radius:50%;background:var(--navy)}}
.mlt-page .mlt-hcurve i.mlt-hcurve__a{{background:var(--amber)}}
@container (max-width:1100px){{.mlt-page .mlt-hcurve{{width:42%}}}}
@container (max-width:767px){{.mlt-page .mlt-hcurve{{display:none}}}}
.mlt-page section.mlt-areas{{padding:0;background:var(--aqua)}}
.mlt-page .mlt-areas::before{{background:linear-gradient(90deg,var(--navy) 0 62%,var(--amber) 62% 100%)}}
"""
i = out.index("</style>")
out = out[:i] + LAYER + out[i:]

# comments that name the other site
out = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"Columbia|Colombia", "the source page", m.group(0)), out, flags=re.S)
left = re.findall(r"(?i).{40}(?:colombia|columbia|cocora|medell|bogot|12858|9865|9915|9908).{30}", out)
assert not left, left[:5]
gone = [h for h in list(C) + ["#4E9C72", "#127254"] if h.lower() in out.lower()]
assert not gone, gone
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", out)
assert len(parts) == 3 and parts[1].count('[forminator_form id="81658"]') == 1
assert out.count("<h1") == 1 and 'data-faq="0"' in out
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print("talk links", n_talk, "bytes", len(out.encode()))
print("colours now", collections.Counter(x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", out)).most_common(20))
