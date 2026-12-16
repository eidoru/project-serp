#!/usr/bin/env python3
"""Czech Republic lunch mother page (live 86, sha b9fb3f3140bb2f77, signed off 2026-12-14) -> Seychelles, in this page's
own theme A (Tweaks 5, 2026-12-16).

Why: the user, Tweaks 5 (2026-12-16): *"Restructure the sections to our latest spec for Lunch Talk Mother Pages since the
current live page uses the oudated version."* Seychelles live 277 was built 2026-12-04 on the leadership starter's
structure (rules/lunch-mother-checklist-v1.md); the latest spec is the lunch checklist's parts (rules/lunch-mother-
checklist.md: hero with the area cards, the library, help cards, facts band, Get in Touch) in the signed-off layout A
(Mauritius → Czech Republic → Greece). Seychelles has no lunch mock-ups, so the layout comes from Czech live 86 as saved
(the same 232 talks; Nigeria's from-czech.py of the same day is the pattern) and the look stays Seychelles' own theme A:
plum, hibiscus and mango on warm sand, Plus Jakarta Sans heads and Inter text (DESIGN.md → Theme), and its Tweaks 1 rule
**no colour gradients** (only the fades that blend a photo stay).

Seychelles' own decisions kept (DOMAIN.md, user 2026-12-04, lunch Tweaks 2–3): **no enquiry section** (Get in Touch and
its form are left out; every enquiry link opens the site's Contact page in a new tab) and the hero buttons "Browse All
Talks" · "Help Me Choose a Talk". The page is one HTML widget (no shortcode widget).
Areas: the layout's 8 (Czech Republic's grouping of the same talks); Seychelles' 10 stay in talk-catalogue.md.
Figures: only Seychelles' published ones (232 talks, the hub's 60 minutes / longer on request, its 25 places); Czech's
"500+ organisations" is replaced by "Tailoring".

Input (bridge, kti.toDisk): shared/tools/.bridge/work/cz-lunch-86.html = Czech live 86 as saved (sha b9fb3f3140bb2f77).
Output: shared/tools/.bridge/out/seychelles-motherpages-lunch-t5.html, pasted on a new draft (kti.elCreate like live 277).
A record of this paste, not a builder to re-run over later tweaks (PIPELINE.md -> Saving).

  python3 -I countries/Seychelles/motherpages-lunch/from-czech.py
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
OUT = os.path.join(R, "shared/tools/.bridge/out/seychelles-motherpages-lunch-t5.html")
src = open(W + "cz-lunch-86.html", encoding="utf-8").read()
assert hashlib.sha256(src.encode()).hexdigest()[:16] == "b9fb3f3140bb2f77"
CZ, SC = "https://cz.knowlesti.com", "https://seychelles.knowlesti.com"
CONTACT = SC + "/contact/"
out = src


def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:120])
    out = out.replace(old, new)


# ---- 1 · talks: Czech names → Seychelles' (UK spellings), links by name; the same 232 talks
def cat(cn):
    dd = {}
    for line in open(os.path.join(R, f"countries/{cn}/motherpages-lunch/talk-catalogue.md"), encoding="utf-8"):
        mm = re.match(r"\| (.+?) \| `(/[^`]+)` \|", line)
        if mm:
            dd[mm.group(1)] = mm.group(2).rstrip("/") + "/"
    return dd


cz, sc = cat("Czech-Republic"), cat("Seychelles")
RENAME = {"Call Center Training": "Call Centre Training", "Contact Center Training": "Contact Centre Training",
          "Developing Corporate Behavior": "Developing Corporate Behaviour", "Organizational Skills": "Organisational Skills"}
assert {RENAME.get(k, k) for k in cz} == set(sc) and len(sc) == 232
n_talk = 0
for name, p in cz.items():
    new = RENAME.get(name, name)
    k = out.count(f'"{CZ}{p}"')
    assert k >= 1, name
    n_talk += k
    out = out.replace(f'"{CZ}{p}"', f'"{SC}{sc[new]}"')
    if new != name:
        out = out.replace(f'<span class="mlt-dt">{name}</span>', f'<span class="mlt-dt">{new}</span>')
        out = out.replace(f'data-s="{name.lower()} ', f'data-s="{new.lower()} ')

# ---- 2 · Get in Touch out (Seychelles: no enquiry section since 2026-12-04); one HTML widget, the script after the page
i = out.index("<!--kti:el:shortcode-->")
j = out.index("<!--kti:el:html-->\n<div class=\"mlt-page\">\n</div>\n")
out = out[:i] + out[j + len("<!--kti:el:html-->\n<div class=\"mlt-page\">\n</div>\n"):]
NEWTAB = f'href="{CONTACT}" target="_blank" rel="noopener"'
out = out.replace('<a class="mlt-hx__card mlt-box" href="#mlt-enquire">', f'<a class="mlt-hx__card mlt-box" {NEWTAB}>')
sub1('<a class="mlt-btn mlt-btn--fill" href="#mlt-topics">Explore All Topics</a><a class="mlt-btn mlt-btn--line" href="#mlt-enquire">Request a Proposal</a>',
     f'<a class="mlt-btn mlt-btn--fill" href="#mlt-topics">Browse All Talks</a><a class="mlt-btn mlt-btn--line" {NEWTAB}>Help Me Choose a Talk</a>')
sub1("if(o.k==='ask'){go(document.getElementById('mlt-enquire'));return;}",
     f"if(o.k==='ask'){{window.open('{CONTACT}','_blank','noopener');return;}}")
body = out[out.index("</style>"):]
assert 'href="#mlt-enquire"' not in body and "getElementById('mlt-enquire')" not in body

# ---- 3 · site links and photos (DOMAIN.md → URLs, Stand-in images: 12317 hero, 12318 the wide terrace for the band;
#          the Media Library has no smaller sizes of them on the live page, so no srcset)
sub1(f"{CZ}/customized-corporate-training-in-czech-republic/", f"{SC}/customized-corporate-training-in-seychelles/")
out = out.replace(f'href="{CZ}/"', f'href="{SC}/"')
U = SC + "/wp-content/uploads/2026/11/"
PHOTOS = {"IMG-01": (12317, "fear-of-networking-lunch-talk-seychelles-delivery.webp", 1448, 1086),
          "BG-02": (12318, "fear-of-networking-lunch-talk-seychelles-cta.webp", 1913, 822)}
for slot, (mid, path, w, h) in PHOTOS.items():
    i = out.index(f'data-img="{slot}"')
    m = re.compile(r"<img [^>]+>").search(out, i)
    t = m.group(0)
    t = re.sub(r'data-standin="\d+"', f'data-standin="{mid}"', t)
    t = re.sub(r'\ssrc="[^"]+"', f' src="{U}{path}"', t)
    t = re.sub(r'\s(?:srcset|sizes)="[^"]*"', "", t)
    t = re.sub(r'width="\d+" height="\d+"', f'width="{w}" height="{h}"', t)
    out = out[:m.start()] + t + out[m.end():]
sub1("object-fit:cover;object-position:88% 30%", "object-fit:cover;object-position:62% 40%")

# ---- 4 · words: Seychelles' published figures (the hub: 60 minutes, 2–4 hours on request; its 25 places)
WORDS = [
    ("Lunch &amp; Learn Talks <span>in Czech Republic</span>", "Lunch &amp; Learn Talks <span>in Seychelles</span>"),
    ("<p class=\"mlt-hero__intro\">Choose from 232&nbsp;practical lunch &amp; learn topics, 30 to 120&nbsp;minutes each, that inform, inspire and give your team ideas they can use straight away.</p>",
     "<p class=\"mlt-hero__intro\">Teams in Seychelles can choose from 232&nbsp;practical lunch &amp; learn topics: 60-minute talks, longer on request, that inform, inspire and give your people ideas they can use straight away.</p>"),
    ("</svg>30–120&nbsp;minutes</li>", "</svg>60-minute talks</li>"),
    ("</svg>Onsite, virtual or blended</li>", "</svg>Onsite or live online</li>"),
    ('<h2 class="mlt-h2">Lunch &amp; Learn Talks in Czech Republic</h2>', '<h2 class="mlt-h2">Lunch &amp; Learn Talks in Seychelles</h2>'),
    ("<dd>30 to 120 minutes</dd>", "<dd>60 minutes, longer on request</dd>"),
    ("<dd>Onsite, virtual or blended</dd>", "<dd>Onsite or live online</dd>"),
    ("<dt>Locations</dt><dd>10+ across Czech Republic</dd>", "<dt>Locations</dt><dd>25 places across Seychelles</dd>"),
    ("<dt>Organisations trained</dt><dd>500+</dd>", "<dt>Tailoring</dt><dd>Examples from your workplace</dd>"),
    ("Tell us the challenge your team is facing and we’ll help narrow the options.",
     "Tell us the challenge your team is facing and we’ll help you narrow the options."),
]
for k, v in WORDS:
    sub1(k, v)
out = out.replace("'Knowles Training Institute Czech Republic'", "'Knowles Training Institute Seychelles'")
out = out.replace("/* Czech Republic layer (Stage 2, 2026-12-14): the family look of leadership 5823 / corporate 41 (DESIGN.md) */",
                  "/* the hero layer (Czech Republic's layout, Seychelles' lunch theme A: Seychelles DESIGN.md) */")

# ---- 5 · fonts: Plus Jakarta Sans headings, Inter body (this page's, as before)
sub1("family=Inter:wght@400;500;600;700&amp;family=Merriweather:wght@700;900",
     "family=Inter:wght@400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@700;800")
sub1("--hf:'Merriweather',Georgia,serif", "--hf:'Plus Jakarta Sans',Inter,system-ui,sans-serif")

# ---- 6 · colours: Seychelles theme A (DESIGN.md → Theme). The wrapper keeps the Czech slot names:
#          red / orange = hibiscus (primary, white text 6.1:1) · red2 / orange2 = the accent text hibiscus · gold / sky =
#          mango (on plum) · gold2 = amber · blue / czblue = indigo · deep / navy / navy2 = plum · cream / band = warm sand ·
#          aqua / band2 = the hibiscus tint · teal = palm
VARS_CZ = re.search(r"--deep:#0c2038;.*?--gold2:#c27f0c;", out).group(0)
VARS_SC = ("--deep:#1F1230;--navy:#2D1B3D;--navy2:#3D2652;--blue:#4A4FC7;--orange:#B12F67;--orange2:#A12A5D;"
           "--gold:#FFB547;--cream:#FCF7F2;--sky:#FFB547;--teal:#2E7D4F;--aqua:#F8E9EF;--bg:#ffffff;--band:#FCF7F2;"
           "--band2:#F8E9EF;--line:#EBD7E0;--ink:#2D1B3D;--muted:#6B6070;--white:#ffffff;"
           "--red:#B12F67;--red2:#A12A5D;--czblue:#4A4FC7;--gold2:#A15C00;")
out = out.replace(VARS_CZ, VARS_SC)
# the 8 areas (Czech AREA order a1…a8: Leadership · Communication · Productivity · Business & Tech · Learning & Thinking ·
# Mindset & Well-being · Workplace & HR · Sales & Service) → theme A's area accents + three of its own family; amber and
# palm one step darker than DESIGN.md's (#A15C00 4.42:1, #2E7D4F 4.30:1 on the library tint #F8E9EF; now 5.02 and 4.91)
AREA_CZ = ["#B3162F", "#11707A", "#1F6AA5", "#C27F0C", "#11457E", "#8E1126", "#0F7A6C", "#9A6408"]
AREA_SC = ["#B12F67", "#4A4FC7", "#965400", "#1D68A0", "#7A3E8E", "#2A7348", "#5A6470", "#8A4B2A"]
#           hibiscus   indigo     amber      ocean      orchid     palm       granite    cinnamon


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)


for tone in AREA_SC:   # white text on the tone, the tone as text on the library's tint
    assert contrast(tone, "#FFFFFF") >= 4.7 and contrast(tone, "#F8E9EF") >= 4.5, (tone, contrast(tone, "#FFFFFF"))
CSS_LIT = {"#B3162F": "#A12A5D",              # eyebrows, option labels: the accent text
           "#1F6AA5": "#4A4FC7",              # the (unused) in-page footer's blue
           "#D7141A": "#B12F67"}
PAGE = {"#0C2038": "#1F1230", "#122E4D": "#2D1B3D", "#0F2A4D": "#3D2652", "#152238": "#2D1B3D", "#F2B632": "#FFB547",
        "#E2E8F0": "#EBD7E0",
        # panels: the library's cream family and the sky family → warm sand / hibiscus tints
        "#EFE4D2": "#EBD7E0", "#F8F0E3": "#F8E9EF", "#FBF6EE": "#FCF7F2", "#FDFAF5": "#FEFBF8",
        "#D3E4F2": "#EBD7E0", "#E2EEF8": "#F8E9EF", "#EAF4FB": "#FBF1F5", "#F4F9FD": "#FDF9FA", "#F3F6FA": "#FCF7F2"}
KEEP = {"#FFFFFF", "#FFF", "#000", "#111", "#333", "#888", "#3D4A4F", "#E3E8F0", "#DDE3EC", "#C3CCDA", "#DCE6F5",
        "#B8C2D3", "#DCE4F0", "#D92D20", "#E3E3E3", "#5A6271", "#46536A", "#DBE5F1", "#C9D6E6", "#D5DDE8"}
i_style, j_style = out.index("<style>"), out.index("</style>")
pre, css, body = out[:i_style], out[i_style:j_style], out[j_style:]
C_CSS = dict(PAGE, **CSS_LIT)
C_BODY = dict(PAGE, **dict(zip(AREA_CZ, AREA_SC)))
TINT_BASE = dict(zip(AREA_CZ, AREA_SC), **{"#0F2A4D": "#3D2652", "#122E4D": "#2D1B3D"})
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
VAR_SET = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", VARS_SC)}
for part, C in ((css.replace(VARS_SC, ""), C_CSS), (body, C_BODY)):
    used = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", part)}
    for u in sorted(used - set(C) - KEEP - VAR_SET - set(AREA_SC)):   # icon tints: mix(base, white, t) → same mix of the new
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


css_head, css_rest = css.split(VARS_SC, 1)
css = recol(css_head, C_CSS) + VARS_SC + recol(css_rest, C_CSS)
body = recol(body, C_BODY)
out = pre + css + body
RGBA = {"12,32,56": "31,18,48", "18,46,77": "45,27,61", "31,106,165": "74,79,199", "242,182,50": "255,181,71",
        "142,17,38": "161,42,93"}
for k, v in RGBA.items():
    out = out.replace(f"rgba({k},", f"rgba({v},")

# ---- 7 · no colour gradients (Seychelles Tweaks 1, user 2026-12-04): every gradient background becomes one flat colour;
#          the fades that blend a photo in stay (the hero photo's masks, the facts band's overlay on its photo)
PHOTO_FADE = re.compile(r"gfd::before|__img|__bg|__ph|mask")


def flat(text):
    def rule(m):
        sel, decl = m.group(1), m.group(2)
        if "gradient" not in decl or PHOTO_FADE.search(sel):
            return m.group(0)
        def solid(d):
            base = re.split(r",(?=\s*(?:repeating-)?(?:linear|radial|conic)-gradient)", d.group(2))[-1]
            stops = re.findall(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)|var\(--[\w-]+\)|color-mix\((?:[^()]|\([^()]*\))*\)", base)
            imp = "!important" if "!important" in d.group(2) else ""
            return f"{d.group(1)}:{stops[0] if stops else 'transparent'}{imp}"
        return sel + "{" + re.sub(r"(background(?:-image)?)\s*:\s*([^;}]*gradient[^;}]*)", solid, decl) + "}"
    return re.sub(r"([^{}]*)\{([^{}]*)\}", rule, text)


i_style, j_style = out.index("<style>"), out.index("</style>")
out = out[:i_style] + flat(out[i_style:j_style]) + out[j_style:]
css_now = out[out.index("<style>"):out.index("</style>")]
left_grad = [m.group(1).strip()[-60:] for m in re.finditer(r"([^{}]+)\{([^{}]*gradient[^{}]*)\}", css_now)
             if not PHOTO_FADE.search(m.group(1))]
assert not left_grad, left_grad
assert "#d7141a" not in out.lower()

# ---- 8 · Seychelles' layer: no flag stripes (the Czech tricolour rules went flat above; the library H2 rule goes, as
#          Greece and Nigeria), the hero in flat plum (DESIGN.md: dark parts in flat plum), the H1's country line and the
#          tagline in mango, heavy sans heads, the library search as a light card
out, k = re.subn(r"\.mlt-page \.mlt-topics \.mlt-h2::after\{[^}]*\}\n?", "", out)
assert k == 1
LAYER = """
/* Seychelles (Tweaks 5, 2026-12-16): the signed-off lunch layout A in this page's theme A (flat colours) */
.mlt-page .mlt-h1,.mlt-page .mlt-h2{letter-spacing:-.01em}
.mlt-page .mlt-hero .mlt-h1{font-weight:800}
.mlt-page .mlt-hero .mlt-h1 span,.mlt-page .mlt-tag{color:#FFB547}
.mlt-page .mlt-hero,.mlt-page .mlt-hero__top{background:var(--navy)}
.mlt-page .mlt-hpX--a::before,.mlt-page .mlt-skC__p::after{background:var(--orange)}
.mlt-page .mlt-gfd .mlt-gl__rule{background:#FFB547}
/* the library search (as Greece, Czech Republic and Nigeria after their review): a light card, one full-width field, no count */
.mlt-page .mlt-lvM__bar{display:block;padding:16px;background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:0 12px 28px -20px rgba(45,27,61,.4)}
.mlt-page .mlt-lvM__bar .mlt-lsearch{width:100%;height:56px;gap:12px;padding:0 18px;background:#FDF9FA;border:1px solid #E5CCD8;border-radius:12px;color:var(--navy)}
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
left += re.findall(r"(?i).{40}(?:forminator|#mlt-enquire|mlt-enquire\b).{30}", out[out.index("</style>"):out.index("<script>")])
assert not left, left[:5]
assert "<!--kti:el:" not in out and out.count("<h1") == 1
assert out.count(f'"{SC}/') >= 232
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print("talk links", n_talk, "bytes", len(out.encode()), "sha", hashlib.sha256(out.encode()).hexdigest()[:16])
print("colours now", collections.Counter(x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", out)).most_common(14))
