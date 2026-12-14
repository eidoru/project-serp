#!/usr/bin/env python3
"""Mauritius lunch mother page (live 49, signed off, done 2026-12-14) -> Czech Republic's first paste, in the Czech
family look (Stage 2, 2026-12-14).

Why a copy: the section map's layout A (approved 2026-12-14, user: "Approve the defaults") is "the signed-off lunch
layout of Mauritius / Portugal (8 area cards in the hero, the directory list, help B2, facts band E, navy contact card),
drawn in the Czech family look". Mauritius live 49 is that layout with every review tweak in it (Portugal was made the
same way: countries/Portugal/motherpages-lunch/from-mauritius.py). The look: DESIGN.md (leadership 5823 / corporate 41:
Merriweather + Inter, navy hero, red primary buttons, gold highlight, cream and sky bands).

Input (bridge, kti.toDisk): shared/tools/.bridge/work/mu-lunch-49.html = Mauritius live 49 as saved (sha
731fe20b7fd8877a). Output: shared/tools/.bridge/out/czech-republic-motherpages-lunch.html, the first paste on the draft
(kti.elCreate). A record of the first paste, not a builder to re-run over later tweaks (PIPELINE.md -> Saving).

  python3 -I countries/Czech-Republic/motherpages-lunch/from-mauritius.py
"""
import collections
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(R, "shared", "tools"))
import kti_cardart as ca

W = os.path.join(R, "shared/tools/.bridge/work/")
OUT = os.path.join(R, "shared/tools/.bridge/out/czech-republic-motherpages-lunch.html")
src = open(W + "mu-lunch-49.html", encoding="utf-8").read()
MU, CZ = "https://mauritius.knowlesti.com", "https://cz.knowlesti.com"
out = src

# ---- 1 · the footer: the site's own (cz's theme footer IS the global KTI footer, `.kcz-foot`, seen 2026-12-14), so no
#          in-page footer and the theme footer is not hidden; the first wrapper says so (data-site-footer)
a = out.index('<footer id="mlt-footer"'); b = out.index("</footer>", a) + len("</footer>")
out = out[:a] + out[b:]
assert out.count("body:has(.mlt-page) #colophon{display:none!important}") == 1
out = out.replace("\nbody:has(.mlt-page) #colophon{display:none!important}", "")
assert out.count('<div class="mlt-page" data-faq="0">') == 1
out = out.replace('<div class="mlt-page" data-faq="0">', '<div class="mlt-page" data-faq="0" data-site-footer>')

# ---- 2 · talk links by talk name (the same 232 talks; Czech slugs)
def cat(cn):
    dd = {}
    for line in open(os.path.join(R, f"countries/{cn}/motherpages-lunch/talk-catalogue.md"), encoding="utf-8"):
        mm = re.match(r"\| (.+?) \| `(/[^`]+)` \|", line)
        if mm:
            dd[mm.group(1)] = mm.group(2).rstrip("/") + "/"
    return dd
mu, cz = cat("Mauritius"), cat("Czech-Republic")
assert set(mu) == set(cz) and len(mu) == 232, (len(mu), len(cz), set(mu) ^ set(cz))
n_talk = 0
for name, p in mu.items():
    k = out.count(f'"{MU}{p}"')
    assert k >= 1, name
    n_talk += k
    out = out.replace(f'"{MU}{p}"', f'"{CZ}{cz[name]}"')

# ---- 3 · other site links (DOMAIN.md → URLs)
LINKS = {f"{MU}/corporate-training-courses-in-mauritius/": f"{CZ}/corporate-training-courses-in-czech-republic/",
         f"{MU}/customized-corporate-training-in-mauritius/": f"{CZ}/customized-corporate-training-in-czech-republic/",
         f"{MU}/lunch-talks-in-mauritius/": f"{CZ}/lunch-talks-in-czech-republic/",
         f"{MU}/contact/": f"{CZ}/contact/", f"{MU}/about/": f"{CZ}/about/"}
for k, v in LINKS.items():
    out = out.replace(k, v)

# ---- 4 · photos: Mauritius's final photos -> the Czech stand-ins (section-map.md → Photo slots)
def standin(m, mid, path, w, h, sizes):
    srcset = ", ".join(f"{CZ}/wp-content/uploads/{p} {sw}w" for p, sw in sizes)
    t = m.group(0)
    t = re.sub(r'data-media="\d+"', f'data-standin="{mid}"', t)
    t = re.sub(r'\ssrc="[^"]+"', f' src="{CZ}/wp-content/uploads/{path}"', t)
    t = re.sub(r'srcset="[^"]+"', f'srcset="{srcset}"', t)
    t = re.sub(r'alt="[^"]*"', 'alt=""', t)
    t = re.sub(r'width="\d+" height="\d+"', f'width="{w}" height="{h}"', t)
    return t
P59 = "2024/04/Corporate-Lunch-and-Learn-Lunch-Time-Talks-Czech-Republic"
P6639 = "2026/11/castle-and-bridge-reference"
IMG01 = (59, P59 + ".png", 2560, 1707, [(f"{P59}-300x200.png", 300), (f"{P59}-768x512.png", 768),
         (f"{P59}-1024x683.png", 1024), (f"{P59}-1536x1024.png", 1536), (f"{P59}-2048x1366.png", 2048), (P59 + ".png", 2560)])
BG02 = (6639, P6639 + ".jpg", 1600, 1067, [(f"{P6639}-300x200.jpg", 300), (f"{P6639}-768x512.jpg", 768),
        (f"{P6639}-1024x683.jpg", 1024), (f"{P6639}-1536x1024.jpg", 1536), (P6639 + ".jpg", 1600)])
for slot, (mid, path, w, h, sizes) in (("IMG-01", IMG01), ("BG-02", BG02)):
    i = out.index(f'data-img="{slot}"')
    m = re.compile(r"<img [^>]+>").search(out, i)
    out = out[:m.start()] + standin(m, mid, path, w, h, sizes) + out[m.end():]
out = out.replace("object-position:60% 40%", "object-position:62% 45%")       # IMG-01: the table group right of the fade

# ---- 5 · the form and the words (section-map.md, approved 2026-12-14)
WORDS = [('[forminator_form id="31355"]', '[forminator_form id="9301"]'),
         # help cards: the Czech mock-up's lines (section map §4)
         ("Tell us what you’re looking for, and we’ll recommend suitable options.",
          "Tell us the challenge your team is facing and we’ll help narrow the options."),
         ("We can tailor topics to your industry, team needs and business goals.",
          "We can tailor content around your goals, audience and workplace examples."),
         ("Let’s plan a lunch &amp; learn session that fits your team’s week.",
          "Choose a practical lunch &amp; learn your people can apply straight away."),
         (">mauritius.knowlesti.com<", ">cz.knowlesti.com<"),
         (f"{MU}/", f"{CZ}/"),
         ("Mauritius", "Czech Republic"),
         ("a spin-off of Nigeria's leadership course list", "a spin-off of the leadership course list")]   # comments
for k, v in WORDS:
    assert k in out, k
    out = out.replace(k, v)
assert not re.search(r"(?i)mauriti|port louis|morne|caudan|31355|31547|31548", out), \
    re.findall(r"(?i).{30}(?:mauriti|port louis|caudan).{30}", out)[:5]

# ---- 6 · the hero's fact chips (section map §1: the family's row under the buttons)
CHIPS = ["232 topics", "30–120&nbsp;minutes", "Onsite, virtual or blended", "Tailored to your team"]
btns_end = out.index('<a class="mlt-btn mlt-btn--line" href="#mlt-enquire">Request a Proposal</a></div>') + \
    len('<a class="mlt-btn mlt-btn--line" href="#mlt-enquire">Request a Proposal</a></div>')
out = out[:btns_end] + '\n<ul class="mlt-hchips">' + "".join(f"<li>{c}</li>" for c in CHIPS) + "</ul>" + out[btns_end:]

# ---- 7 · fonts: Merriweather headings (the family's), Inter body
out = out.replace("family=Inter:wght@400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@700;800",
                  "family=Inter:wght@400;500;600;700&amp;family=Merriweather:wght@700;900")
assert "--hf:'Plus Jakarta Sans',system-ui,sans-serif" in out
out = out.replace("--hf:'Plus Jakarta Sans',system-ui,sans-serif", "--hf:'Merriweather',Georgia,serif")

# ---- 8 · colours. The wrapper's variables: DESIGN.md → VARS, in Mauritius's slots (Mauritius's names, the Czech
#          values): orange = the family red (tagline rule, accents) · sky = Mauritius's light accent on navy (pill,
#          steps, chips on dark) → the family gold · aqua / band = the light hover tints · bg = white
VARS_MU = re.search(r"--deep:#07082C;.*?--white:#FFFFFF;", out).group(0)
VARS_CZ = ("--deep:#0c2038;--navy:#122e4d;--navy2:#0f2a4d;--blue:#1f6aa5;--orange:#b3162f;--orange2:#8e1126;"
           "--gold:#f2b632;--cream:#fbf6ee;--sky:#f2b632;--teal:#11707a;--aqua:#eaf4fb;--bg:#ffffff;--band:#f3f6fa;"
           "--band2:#eaf4fb;--line:#e2e8f0;--ink:#152238;--muted:#46536a;--white:#ffffff;"
           "--red:#b3162f;--red2:#8e1126;--czblue:#11457e;--gold2:#c27f0c;")
out = out.replace(VARS_MU, VARS_CZ)
C = {
    # page colours used as literals
    "#07082C": "#0C2038", "#022754": "#122E4D", "#0A3A73": "#0F2A4D", "#1554C9": "#1F6AA5", "#E0560A": "#B3162F",
    "#F85F07": "#8E1126", "#FCB441": "#F2B632", "#4DE3DF": "#F2B632", "#00BFC6": "#1F6AA5",
    # the 8 areas, in Mauritius's GROUPS order → DESIGN.md → AREA
    "#1D5FD0": "#B3162F", "#924FFB": "#11707A", "#2FA84F": "#1F6AA5", "#FE820F": "#C27F0C", "#2B83F5": "#11457E",
    "#FD337D": "#8E1126", "#10B39A": "#0F7A6C", "#F2A900": "#9A6408",
    # text-safe tones (eyebrows, profile grid, pills: white text or icons on them) → DESIGN.md → PILL
    "#0379A8": "#B3162F", "#6D28D9": "#11707A", "#2F7D12": "#9A6408", "#C2570A": "#1F6AA5", "#C8174A": "#8E1126",
    "#7533F0": "#11457E", "#23913F": "#0F7A6C", "#5B21B6": "#0B5158", "#C2410C": "#B3162F",
    # panels: the library aqua panel → cream, Get in Touch sand panel → sky (DESIGN.md → Section backgrounds)
    "#D3EEF3": "#EFE4D2", "#E3F5FA": "#F8F0E3", "#EEFBFD": "#FBF6EE", "#F6FCFE": "#FDFAF5",
    "#F1E4CA": "#D3E4F2", "#FFF4DE": "#E2EEF8", "#FFF8EC": "#EAF4FB", "#FFFCF6": "#F4F9FD",
    # rules and chips on the navy card
    "#B9DDE8": "#D3E4F2", "#151A45": "#173A5E", "#0E3550": "#1F4870",
}
KEEP = {"#FFFFFF", "#FFF", "#000", "#111", "#333", "#888", "#3D4A4F", "#E3E8F0", "#DDE3EC", "#C3CCDA", "#DCE6F5",
        "#B8C2D3", "#9FB3CF", "#DCE4F0", "#D92D20", "#E3E3E3", "#5A6271"}
VAR_HEX = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", VARS_CZ)}
used = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", out.replace(VARS_CZ, ""))}
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
for u in sorted(used - set(C) - KEEP):          # icon tints: mix(base, white, t) → the same mix of the Czech colour
    best = None
    for base in list(C):
        for t in [x / 100 for x in range(5, 96)]:
            mx = ca.mix(base, "#FFFFFF", t).upper()
            dist = sum(abs(p - q) for p, q in zip(rgb(mx), rgb(u)))
            if best is None or dist < best[0]:
                best = (dist, base, t)
    dist, base, t = best
    assert dist <= 8, (u, best)
    C[u] = ca.mix(C[base], "#FFFFFF", t).upper()
    print(f"tint {u} = mix({base},{t:.2f}) -> {C[u]}")
pat = re.compile("|".join(sorted((re.escape(k) for k in C), key=len, reverse=True)) + r"(?![0-9a-fA-F])", re.I)
head, rest = out.split(VARS_CZ, 1)
out = pat.sub(lambda mt: C[mt.group(0).upper()], head) + VARS_CZ + pat.sub(lambda mt: C[mt.group(0).upper()], rest)
RGBA = {"7,8,44": "12,32,56", "2,39,84": "18,46,77", "77,227,223": "242,182,50", "0,191,198": "31,106,165",
        "21,84,201": "31,106,165"}
for k, v in RGBA.items():
    out = out.replace(f"rgba({k},", f"rgba({v},")

# ---- 9 · the Czech layer (DESIGN.md → Feel, One row per section): navy hero, red primary buttons, gold highlight,
#          Merriweather headings, the photo fading long into the navy (U27), the tricolour rule under the library H2
def smoother(n=14, end=55):
    st = []
    for i in range(n + 1):
        t = i / n
        a = t * t * t * (t * (t * 6 - 15) + 10)
        st.append(f"rgba(0,0,0,{a:.3f}) {t * end:.1f}%")
    return ",".join(st)
FADE = f"linear-gradient(90deg,{smoother()},#000 55%)"
FOOT = "linear-gradient(180deg,#000 calc(100% - 160px),transparent)"
LAYER = f"""
/* Czech Republic layer (Stage 2, 2026-12-14): the family look of leadership 5823 / corporate 41 (DESIGN.md) */
.mlt-page .mlt-h1,.mlt-page .mlt-h2,.mlt-page .mlt-promo__h,.mlt-page .mlt-tag{{letter-spacing:0}}
.mlt-page .mlt-h2{{font-weight:700}}
.mlt-page .mlt-btn--fill,.mlt-page .mlt-form .forminator-ui .forminator-button-submit{{background:var(--red)!important;box-shadow:0 8px 20px -12px rgba(142,17,38,.8)}}
.mlt-page .mlt-btn--fill:hover,.mlt-page .mlt-form .forminator-ui .forminator-button-submit:hover{{background:var(--red2)!important}}
.mlt-page .mlt-hero{{background:#fff}}
.mlt-page .mlt-hero__top{{background:radial-gradient(60% 80% at 0 0,rgba(31,106,165,.22),transparent 70%),linear-gradient(120deg,var(--deep) 0%,var(--navy) 62%,var(--navy2) 100%);color:#dbe5f1}}
.mlt-page .mlt-hero .mlt-h1{{color:#fff;font-weight:900;font-size:clamp(32px,3.1cqi,46px)!important;line-height:1.12;margin:0 0 12px}}
.mlt-page .mlt-hero .mlt-h1 span{{color:var(--gold)}}
.mlt-page .mlt-tag{{color:var(--gold);font-weight:700;font-size:clamp(20px,1.7cqi,24px)}}
.mlt-page .mlt-hero__intro{{color:#dbe5f1}}
.mlt-page .mlt-hsearch{{border-color:transparent;box-shadow:0 10px 30px -12px rgba(0,0,0,.45)}}
.mlt-page .mlt-hsearch__ic{{color:var(--navy)}}
.mlt-page .mlt-hsearch button{{background:var(--red)}}
.mlt-page .mlt-hsearch button:hover{{background:var(--red2)}}
.mlt-page .mlt-try{{color:#c9d6e6}}
.mlt-page .mlt-try button{{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.3);color:#fff}}
.mlt-page .mlt-try button:hover{{background:rgba(255,255,255,.16);border-color:var(--gold)}}
.mlt-page .mlt-hero .mlt-btn--line{{background:transparent;color:#fff!important;box-shadow:inset 0 0 0 2px rgba(255,255,255,.85)}}
.mlt-page .mlt-hero .mlt-btn--line:hover{{background:rgba(255,255,255,.1)}}
.mlt-page .mlt-hero .mlt-btns a:focus-visible,.mlt-page .mlt-try button:focus-visible{{outline-color:var(--gold)}}
.mlt-page .mlt-hchips{{display:flex;flex-wrap:wrap;gap:8px;margin:24px 0 0;padding:0;list-style:none}}
.mlt-page .mlt-hchips li{{display:inline-flex;align-items:center;gap:8px;min-height:32px;padding:4px 12px;border:1px solid rgba(255,255,255,.22);border-radius:999px;background:rgba(255,255,255,.06);color:#fff;font-size:14px;font-weight:600;line-height:1.3;white-space:nowrap}}
.mlt-page .mlt-hchips li::before{{content:"";width:6px;height:6px;border-radius:50%;background:var(--gold);flex:none}}
.mlt-page .mlt-hero__img{{clip-path:none;-webkit-mask-image:{FADE},{FOOT};mask-image:{FADE},{FOOT};-webkit-mask-composite:source-in;mask-composite:intersect}}
.mlt-page .mlt-topics .mlt-h2::after{{content:"";display:block;width:64px;height:3px;margin-top:12px;background:linear-gradient(90deg,var(--czblue) 0 50%,#d7141a 50% 100%)}}
"""
i = out.index("</style>")
out = out[:i] + LAYER + out[i:]

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print("talk links", n_talk, "bytes", len(out.encode()))
print("colours now", collections.Counter(x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", out)).most_common(14))
