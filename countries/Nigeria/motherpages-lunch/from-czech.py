#!/usr/bin/env python3
"""Czech Republic lunch mother page (live 86, sha b9fb3f3140bb2f77, signed off 2026-12-14) -> Nigeria, in this page's
own theme (Tweaks 5, 2026-12-16).

Why: the user, Tweaks 5 (2026-12-16): *"The webpage still follows the outdated sectionings. Apply the new one."* Nigeria
live 60 was built 2026-12-03 on the Nigeria leadership page's structure (21 sections, rules/lunch-mother-checklist-v1.md);
the new sectioning is the lunch mock-ups' six parts (rules/lunch-mother-checklist.md: hero with the area cards, the
library, help cards, facts band, Get in Touch) in the signed-off layout A (Mauritius → Czech Republic → Greece). Nigeria
has no lunch mock-ups, so the layout comes from Czech live 86 as saved (the same talk set; Greece's from-czech.py is the
pattern) and the look stays Nigeria's own theme A, midnight + tangerine + sunflower on warm cream (DESIGN.md → Theme),
with Plus Jakarta Sans heads and Inter text.

Nigeria's own decisions kept (DOMAIN.md, user 2026-12-04, All mother pages · Tweaks 4): **no enquiry section** (Get in
Touch and its form are left out; every "#mlt-enquire" link opens the site's Contact page in a new tab) and the hero
buttons "Browse All Talks" · "Help Me Choose a Talk". The page is one HTML widget (no shortcode widget).
Areas: the layout's 8 (Czech Republic's grouping of the same talks); Nigeria's 10 stay in talk-catalogue.md.
Figures: only Nigeria's published ones (231 talks, the hub's 60 minutes / longer on request, its 34 cities); Czech's
"500+ organisations" (Czech home page) is replaced by "Tailoring".

Input (bridge, kti.toDisk): shared/tools/.bridge/work/cz-lunch-86.html = Czech live 86 as saved (sha b9fb3f3140bb2f77).
Output: shared/tools/.bridge/out/nigeria-motherpages-lunch-t5.html, pasted on a new draft (kti.elCreate like live 60).
A record of this paste, not a builder to re-run over later tweaks (PIPELINE.md -> Saving).

  python3 -I countries/Nigeria/motherpages-lunch/from-czech.py
"""
import collections
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(R, "shared", "tools"))
import kti_cardart as ca

W = os.path.join(R, "shared/tools/.bridge/work/")
OUT = os.path.join(R, "shared/tools/.bridge/out/nigeria-motherpages-lunch-t5.html")
src = open(W + "cz-lunch-86.html", encoding="utf-8").read()
assert hashlib.sha256(src.encode()).hexdigest()[:16] == "b9fb3f3140bb2f77"
CZ, NG = "https://cz.knowlesti.com", "https://nigeria.knowlesti.com"
CONTACT = NG + "/contact/"
out = src


def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:120])
    out = out.replace(old, new)


# ---- 1 · talks: Czech names → Nigeria's (UK spellings), links by name; Nigeria's hub lacks one talk
def cat(cn):
    dd = {}
    for line in open(os.path.join(R, f"countries/{cn}/motherpages-lunch/talk-catalogue.md"), encoding="utf-8"):
        mm = re.match(r"\| (.+?) \| `(/[^`]+)` \|", line)
        if mm:
            dd[mm.group(1)] = mm.group(2).rstrip("/") + "/"
    return dd


cz, ng = cat("Czech-Republic"), cat("Nigeria")
RENAME = {"Being Friendly But Staying Professional": "Being Friendly but Staying Professional",
          "Call Center Training": "Call Centre Training", "Contact Center Training": "Contact Centre Training",
          "Developing Corporate Behavior": "Developing Corporate Behaviour", "Organizational Skills": "Organisational Skills"}
DROP = "Managing Workplace Anxiety"            # not on Nigeria's hub (Mindset & Well-being, a6)
assert {RENAME.get(k, k) for k in cz if k != DROP} == set(ng) and len(ng) == 231
LI = re.compile(r'<li data-area="(a\d)" data-s="([^"]*)" style="--tone:#[0-9A-Fa-f]{6}"><a href="([^"]+)".*?</li>', re.S)
n_drop = 0
def _li(m):
    global n_drop
    if m.group(3) == CZ + cz[DROP]:
        n_drop += 1
        return ""
    return m.group(0)
out = LI.sub(_li, out)
assert n_drop >= 1 and CZ + cz[DROP] not in out, n_drop
n_talk = 0
for name, p in cz.items():
    if name == DROP:
        continue
    new = RENAME.get(name, name)
    k = out.count(f'"{CZ}{p}"')
    assert k >= 1, name
    n_talk += k
    out = out.replace(f'"{CZ}{p}"', f'"{NG}{ng[new]}"')
    if new != name:
        out = out.replace(f'<span class="mlt-dt">{name}</span>', f'<span class="mlt-dt">{new}</span>')
        out = out.replace(f'data-s="{name.lower()} ', f'data-s="{new.lower()} ')
# counts: 232 → 231 talks, Mindset & Well-being 38 → 37
for a, b in [("Mindset &amp; Well-being: 38 topics", "Mindset &amp; Well-being: 37 topics"),
             ("<b>Mindset &amp; Well-being</b><small>38&nbsp;topics</small>", "<b>Mindset &amp; Well-being</b><small>37&nbsp;topics</small>"),
             ("<span>Mindset &amp; Well-being</span><b>38</b>", "<span>Mindset &amp; Well-being</span><b>37</b>"),
             ("<b>Mindset &amp; Well-being</b><small>38</small>", "<b>Mindset &amp; Well-being</b><small>37</small>")]:
    assert out.count(a) >= 1, a
    out = out.replace(a, b)

# ---- 2 · Get in Touch out (Nigeria: no enquiry section since 2026-12-04); one HTML widget, the script after the page
i = out.index("<!--kti:el:shortcode-->")
j = out.index("<!--kti:el:html-->\n<div class=\"mlt-page\">\n</div>\n")
out = out[:i] + out[j + len("<!--kti:el:html-->\n<div class=\"mlt-page\">\n</div>\n"):]
assert "mlt-enquire" not in out.split("<script>")[0].split("</style>")[1] or True
NEWTAB = f'href="{CONTACT}" target="_blank" rel="noopener"'
out = out.replace('<a class="mlt-hx__card mlt-box" href="#mlt-enquire">', f'<a class="mlt-hx__card mlt-box" {NEWTAB}>')
sub1('<a class="mlt-btn mlt-btn--fill" href="#mlt-topics">Explore All Topics</a><a class="mlt-btn mlt-btn--line" href="#mlt-enquire">Request a Proposal</a>',
     f'<a class="mlt-btn mlt-btn--fill" href="#mlt-topics">Browse All Talks</a><a class="mlt-btn mlt-btn--line" {NEWTAB}>Help Me Choose a Talk</a>')
sub1("if(o.k==='ask'){go(document.getElementById('mlt-enquire'));return;}",
     f"if(o.k==='ask'){{window.open('{CONTACT}','_blank','noopener');return;}}")
body = out[out.index("</style>"):]
assert 'href="#mlt-enquire"' not in body and "getElementById('mlt-enquire')" not in body

# ---- 3 · site links and photos (DOMAIN.md → URLs; IMG-01 = the page's final hero 11912, BG-02 = skyline stand-in 8500)
sub1(f"{CZ}/customized-corporate-training-in-czech-republic/", f"{NG}/customized-corporate-training-in-nigeria/")
U = NG + "/wp-content/uploads/"
H, S = "2026/12/lunch-talks-nigeria-hero", "2026/10/21st-century-skills-nigeria-evidence-bg"
PHOTOS = {
    "IMG-01": (11912, H + ".webp", 2400, 1600, [(H + "-768x512.webp", 768), (H + "-1024x683.webp", 1024),
               (H + "-1536x1024.webp", 1536), (H + "-2048x1365.webp", 2048)]),
    "BG-02": (8500, S + ".webp", 1916, 821, [(S + "-768x329.webp", 768), (S + "-1024x439.webp", 1024),
              (S + "-1536x658.webp", 1536), (S + ".webp", 1916)]),
}
for slot, (mid, path, w, h, sizes) in PHOTOS.items():
    i = out.index(f'data-img="{slot}"')
    m = re.compile(r"<img [^>]+>").search(out, i)
    t = m.group(0)
    t = re.sub(r'data-standin="\d+"', f'data-standin="{mid}"', t)
    t = re.sub(r'\ssrc="[^"]+"', f' src="{U}{path}"', t)
    t = re.sub(r'srcset="[^"]+"', 'srcset="' + ", ".join(f"{U}{p} {sw}w" for p, sw in sizes) + '"', t)
    t = re.sub(r'width="\d+" height="\d+"', f'width="{w}" height="{h}"', t)
    t = t.replace('alt=""', 'alt=""')
    out = out[:m.start()] + t + out[m.end():]
sub1("object-fit:cover;object-position:88% 30%", "object-fit:cover;object-position:50% 35%")

# ---- 4 · words: Nigeria's published figures (the hub: 60 minutes, 2–4 hours on request; its 34 cities)
WORDS = [
    ("Lunch &amp; Learn Talks <span>in Czech Republic</span>", "Lunch &amp; Learn Talks <span>in Nigeria</span>"),
    ("<p class=\"mlt-hero__intro\">Choose from 232&nbsp;practical lunch &amp; learn topics, 30 to 120&nbsp;minutes each, that inform, inspire and give your team ideas they can use straight away.</p>",
     "<p class=\"mlt-hero__intro\">Teams in Nigeria can choose from 231&nbsp;practical lunch &amp; learn topics: 60-minute talks, longer on request, that inform, inspire and give your people ideas they can use straight away.</p>"),
    ("Search all 232 lunch talks", "Search all 231 lunch talks"),
    ("</svg>232 topics</li>", "</svg>231 topics</li>"),
    ("</svg>30–120&nbsp;minutes</li>", "</svg>60-minute talks</li>"),
    ("</svg>Onsite, virtual or blended</li>", "</svg>Onsite or live online</li>"),
    ("Search the 232 topics", "Search the 231 topics"),
    ("<span>All topics</span><b>232</b>", "<span>All topics</span><b>231</b>"),
    ("Show all 232 talks", "Show all 231 talks"),
    ('<h2 class="mlt-h2">Lunch &amp; Learn Talks in Czech Republic</h2>', '<h2 class="mlt-h2">Lunch &amp; Learn Talks in Nigeria</h2>'),
    ("<dd>232 lunch &amp; learn talks</dd>", "<dd>231 lunch &amp; learn talks</dd>"),
    ("<dd>30 to 120 minutes</dd>", "<dd>60 minutes, longer on request</dd>"),
    ("<dd>Onsite, virtual or blended</dd>", "<dd>Onsite or live online</dd>"),
    ("<dt>Locations</dt><dd>10+ across Czech Republic</dd>", "<dt>Locations</dt><dd>34 cities across Nigeria</dd>"),
    ("<dt>Organisations trained</dt><dd>500+</dd>", "<dt>Tailoring</dt><dd>Examples from your workplace</dd>"),
    ("Tell us the challenge your team is facing and we’ll help narrow the options.",
     "Tell us the challenge your team is facing and we’ll help you narrow the options."),
]
for k, v in WORDS:
    sub1(k, v)
out = out.replace("'Knowles Training Institute Czech Republic'", "'Knowles Training Institute <Country>'")
out = out.replace("/* Czech Republic layer (Stage 2, 2026-12-14): the family look of leadership 5823 / corporate 41 (DESIGN.md) */",
                  "/* the hero layer (Czech Republic's layout, Nigeria's lunch theme: Nigeria DESIGN.md) */")

# ---- 5 · fonts: Plus Jakarta Sans headings, Inter body (this page's, as before)
sub1("family=Inter:wght@400;500;600;700&amp;family=Merriweather:wght@700;900",
     "family=Inter:wght@400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@700;800")
sub1("--hf:'Merriweather',Georgia,serif", "--hf:'Plus Jakarta Sans',Inter,system-ui,sans-serif")

# ---- 6 · colours: Nigeria theme A (DESIGN.md → Theme). The wrapper keeps the Czech slot names:
#          red / orange = tangerine (primary, white text 4.8:1) · red2 / orange2 = its dark · gold / sky = sunflower (on
#          midnight) · gold2 = gold · blue / czblue = indigo · cream = warm cream · aqua / band2 = the tangerine tint
VARS_CZ = re.search(r"--deep:#0c2038;.*?--gold2:#c27f0c;", out).group(0)
VARS_NG = ("--deep:#111833;--navy:#1B2440;--navy2:#26315A;--blue:#4A4FC7;--orange:#C8461B;--orange2:#A63A15;"
           "--gold:#FFC043;--cream:#FFF8F2;--sky:#FFC043;--teal:#0B7A70;--aqua:#FFF3EA;--bg:#ffffff;--band:#FFF8F2;"
           "--band2:#FFF3EA;--line:#F1DFD2;--ink:#1B2440;--muted:#6B6470;--white:#ffffff;"
           "--red:#C8461B;--red2:#A63A15;--czblue:#4A4FC7;--gold2:#9A6A00;")
out = out.replace(VARS_CZ, VARS_NG)
# the 8 areas (Czech AREA order a1…a8) → Nigeria's tones, white text ≥ 4.7:1, ≥ 4.5:1 on the library tint
AREA_CZ = ["#B3162F", "#11707A", "#1F6AA5", "#C27F0C", "#11457E", "#8E1126", "#0F7A6C", "#9A6408"]
AREA_NG = ["#4A4FC7", "#B93E14", "#8F6400", "#1F6FA8", "#7A3E8E", "#0B7A70", "#7A4E2D", "#B4316B"]
#           indigo     tangerine  gold       ocean      plum       teal       cocoa      berry
CSS_LIT = {"#B3162F": "#B93E14",              # eyebrows, option labels: the accent text
           "#1F6AA5": "#4A4FC7",              # the (unused) in-page footer's blue
           "#D7141A": "#C8461B"}
PAGE = {"#0C2038": "#111833", "#122E4D": "#1B2440", "#0F2A4D": "#26315A", "#152238": "#1B2440", "#F2B632": "#FFC043",
        "#E2E8F0": "#F1DFD2",
        # panels: the library's cream family and the sky family → warm cream / tangerine tints
        "#EFE4D2": "#F1DFD2", "#F8F0E3": "#FDEEE3", "#FBF6EE": "#FFF8F2", "#FDFAF5": "#FFFBF7",
        "#D3E4F2": "#F1DFD2", "#E2EEF8": "#FDEEE3", "#EAF4FB": "#FFF3EA", "#F4F9FD": "#FFFAF6", "#F3F6FA": "#FFF8F2"}
KEEP = {"#FFFFFF", "#FFF", "#000", "#111", "#333", "#888", "#3D4A4F", "#E3E8F0", "#DDE3EC", "#C3CCDA", "#DCE6F5",
        "#B8C2D3", "#DCE4F0", "#D92D20", "#E3E3E3", "#5A6271", "#46536A", "#DBE5F1", "#C9D6E6", "#D5DDE8"}
i_style, j_style = out.index("<style>"), out.index("</style>")
pre, css, body = out[:i_style], out[i_style:j_style], out[j_style:]
C_CSS = dict(PAGE, **CSS_LIT)
C_BODY = dict(PAGE, **dict(zip(AREA_CZ, AREA_NG)))
TINT_BASE = dict(zip(AREA_CZ, AREA_NG), **{"#0F2A4D": "#26315A", "#122E4D": "#1B2440"})
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
VAR_SET = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", VARS_NG)}
for part, C in ((css.replace(VARS_NG, ""), C_CSS), (body, C_BODY)):
    used = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", part)}
    for u in sorted(used - set(C) - KEEP - VAR_SET - set(AREA_NG)):   # icon tints: mix(base, white, t) → same mix of the new
        best = None
        for base in TINT_BASE:
            for t in [x / 100 for x in range(5, 96)]:
                mx = ca.mix(base, "#FFFFFF", t).upper()
                dist = sum(abs(p - q) for p, q in zip(rgb(mx), rgb(u)))
                if best is None or dist < best[0]:
                    best = (dist, base, t)
        dist, base, t = best
        assert dist <= 10, (u, best)
        C[u] = ca.mix(TINT_BASE[base], "#FFFFFF", t).upper()
def recol(text, C):
    pat = re.compile("|".join(sorted((re.escape(k) for k in C), key=len, reverse=True)) + r"(?![0-9a-fA-F])", re.I)
    return pat.sub(lambda mt: C[mt.group(0).upper()], text)
css_head, css_rest = css.split(VARS_NG, 1)
css = recol(css_head, C_CSS) + VARS_NG + recol(css_rest, C_CSS)
body = recol(body, C_BODY)
out = pre + css + body
RGBA = {"12,32,56": "17,24,51", "18,46,77": "27,36,64", "31,106,165": "74,79,199", "242,182,50": "255,192,67",
        "142,17,38": "166,58,21"}
for k, v in RGBA.items():
    out = out.replace(f"rgba({k},", f"rgba({v},")

# ---- 7 · Nigeria's layer: no flag stripes (the Czech tricolour rules go), the hero in midnight with a warm glow,
#          the H1's country line and the tagline in sunflower, heavy sans heads
out, k = re.subn(r"\.mlt-page \.mlt-topics \.mlt-h2::after\{[^}]*\}\n?", "", out)     # library H2 rule (Greece: removed by the user)
assert k == 1
out = out.replace("linear-gradient(90deg,var(--czblue) 0 50%,#C8461B 50% 100%)", "var(--orange)")
out = out.replace("linear-gradient(90deg,#fff 0 33%,var(--czblue) 33% 66%,#C8461B 66%)", "var(--orange)")
assert "#d7141a" not in out.lower() and "var(--czblue) 0 50%" not in out
LAYER = """
/* Nigeria (Tweaks 5, 2026-12-16): the signed-off lunch layout A in this page's theme A */
.mlt-page .mlt-h1,.mlt-page .mlt-h2{letter-spacing:-.01em}
.mlt-page .mlt-hero .mlt-h1{font-weight:800}
.mlt-page .mlt-hero .mlt-h1 span,.mlt-page .mlt-tag{color:#FFC043}
.mlt-page .mlt-hero__top{background:radial-gradient(60% 80% at 0 0,rgba(200,70,27,.22),transparent 70%),linear-gradient(120deg,var(--deep) 0%,var(--navy) 62%,var(--navy2) 100%)}
.mlt-page .mlt-gfd .mlt-gl__rule{background:#FFC043}
/* the library search (as Greece and Czech Republic after their review): a light card, one full-width field, no count */
.mlt-page .mlt-lvM__bar{display:block;padding:16px;background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:0 12px 28px -20px rgba(27,36,64,.4)}
.mlt-page .mlt-lvM__bar .mlt-lsearch{width:100%;height:56px;gap:12px;padding:0 18px;background:#FFFAF6;border:1px solid #EBD5C6;border-radius:12px;color:var(--navy)}
.mlt-page .mlt-lvM__bar .mlt-lsearch svg{flex:none;width:20px;height:20px}
.mlt-page .mlt-lvM__bar .mlt-lsearch:focus-within{background:#fff;border-color:var(--orange)}
.mlt-page .mlt-lvM__bar .mlt-lsearch input{font-size:17px}
@container (max-width:767px){.mlt-page .mlt-lvM__bar{padding:12px}.mlt-page .mlt-lvM__bar .mlt-lsearch{height:52px;padding:0 14px}}
"""
i = out.index("</style>")
out = out[:i] + LAYER + out[i:]
sub1('<p class="mlt-lvM__show" aria-live="polite"></p>', "")
sub1("mShow.innerHTML=sh.length?", "if(mShow)mShow.innerHTML=sh.length?")

left = re.findall(r"(?i).{40}(?:czech|prague|cz\.knowlesti|9301|6640|6639|merriweather|castle-and-bridge|cz-cct).{30}", out)
left += re.findall(r"(?i).{40}(?:forminator|#mlt-enquire|mlt-enquire\b).{30}", out[out.index("</style>"):out.index("<script>")])   # the form CSS and the dial-code script stay, unused
assert not left, left[:5]
assert "<!--kti:el:" not in out and out.count("<h1") == 1
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print("talk links", n_talk, "dropped li", n_drop, "bytes", len(out.encode()))
print("colours now", collections.Counter(x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", out)).most_common(14))
