#!/usr/bin/env python3
"""Czech Republic lunch mother page (live 86, sha b9fb3f3140bb2f77, done 2026-12-14) -> Greece draft 9436, in the
Greek design language (Tweaks 1, 2026-12-14).

Why a copy: the user, Tweaks 1 (2026-12-14): *"Follow the layout and design of Czech Republic's Lunch Talks Mother
Pages but keep the design language uniquely Greek."* Czech live 86 is the Mauritius layout after three review rounds
(navy hero with the area cards inside it as glass tiles, a full-height hero photo, the hero meta line, the family
catalogue "Option M" library, the help cards, the facts band, the light enquiry side card with its navy foot). The
look: this page's own Greek palette (DESIGN.md → Build values: Aegean navy, the mock-ups' orange, gold, teal, olive,
coral), Plus Jakarta Sans heads, a terracotta primary, the Greek key (meander) in place of the Czech tricolour, olive
sprigs on the middle help card; Greece's approved words (section-map.md) where the sections match.

Input (bridge, kti.toDisk): shared/tools/.bridge/work/cz-lunch-86.html = Czech live 86 as saved (sha
b9fb3f3140bb2f77). Output: shared/tools/.bridge/out/greece-motherpages-lunch-t1.html, pasted on draft 9436
(kti.elPut). A record of this paste, not a builder to re-run over later tweaks (PIPELINE.md -> Saving).

  python3 -I countries/Greece/motherpages-lunch/from-czech.py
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
OUT = os.path.join(R, "shared/tools/.bridge/out/greece-motherpages-lunch-t1.html")
src = open(W + "cz-lunch-86.html", encoding="utf-8").read()
CZ, GR = "https://cz.knowlesti.com", "https://greece.knowlesti.com"
out = src

def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:120])
    out = out.replace(old, new)

# ---- 1 · talk links by talk name (the same 232 talks; Greek slugs)
def cat(cn):
    dd = {}
    for line in open(os.path.join(R, f"countries/{cn}/motherpages-lunch/talk-catalogue.md"), encoding="utf-8"):
        mm = re.match(r"\| (.+?) \| `(/[^`]+)` \|", line)
        if mm:
            dd[mm.group(1)] = mm.group(2).rstrip("/") + "/"
    return dd
cz, gr = cat("Czech-Republic"), cat("Greece")
assert set(cz) == set(gr) and len(cz) == 232, set(cz) ^ set(gr)
n_talk = 0
for name, p in cz.items():
    k = out.count(f'"{CZ}{p}"')
    assert k >= 1, name
    n_talk += k
    out = out.replace(f'"{CZ}{p}"', f'"{GR}{gr[name]}"')

# ---- 2 · other site links (DOMAIN.md → URLs)
sub1(f"{CZ}/customized-corporate-training-in-czech-republic/", f"{GR}/customized-corporate-training-in-greece/")
sub1(f'href="{CZ}/" target="_blank" rel="noopener">cz.knowlesti.com</a>',
     f'href="{GR}/" target="_blank" rel="noopener">greece.knowlesti.com</a>')

# ---- 3 · photos: the Czech stand-ins -> the Greek ones (DOMAIN.md → Stand-ins: hero 62, facts 7006)
P62 = "2024/04/Corporate-Lunch-and-Learn-Lunch-Time-Talks-Greece"
P7006 = "2026/11/customized-corporate-training-greece-athens-golden-hour"
PHOTOS = {
    "IMG-01": (62, P62 + ".png", 2560, 1707, [(f"{P62}-768x512.png", 768), (f"{P62}-1024x683.png", 1024),
               (f"{P62}-1536x1024.png", 1536), (f"{P62}-2048x1366.png", 2048), (P62 + ".png", 2560)]),
    "BG-02": (7006, P7006 + ".webp", 1915, 821, [(f"{P7006}-768x329.webp", 768), (f"{P7006}-1024x439.webp", 1024),
              (f"{P7006}-1536x659.webp", 1536), (P7006 + ".webp", 1915)]),
}
for slot, (mid, path, w, h, sizes) in PHOTOS.items():
    i = out.index(f'data-img="{slot}"')
    m = re.compile(r"<img [^>]+>").search(out, i)
    t = m.group(0)
    t = re.sub(r'data-standin="\d+"', f'data-standin="{mid}"', t)
    t = re.sub(r'\ssrc="[^"]+"', f' src="{GR}/wp-content/uploads/{path}"', t)
    t = re.sub(r'srcset="[^"]+"', 'srcset="' + ", ".join(f"{GR}/wp-content/uploads/{p} {sw}w" for p, sw in sizes) + '"', t)
    t = re.sub(r'width="\d+" height="\d+"', f'width="{w}" height="{h}"', t)
    out = out[:m.start()] + t + out[m.end():]
sub1("object-fit:cover;object-position:88% 30%", "object-fit:cover;object-position:58% 42%")   # IMG-01: the table

# ---- 4 · the form and the words (Greece section-map.md, approved 2026-12-14, where the sections match)
WORDS = [
    ('[forminator_form id="9301"]', '[forminator_form id="9435"]'),
    ("Lunch &amp; Learn Talks <span>in Czech Republic</span>", "Lunch &amp; Learn Talks <span>in Greece</span>"),
    ("<p class=\"mlt-hero__intro\">Choose from 232&nbsp;practical lunch &amp; learn topics",
     "<p class=\"mlt-hero__intro\">Teams in Greece can choose from 232&nbsp;practical lunch &amp; learn topics"),
    ("Choose an area or search, then open any talk to see what it covers and how it runs.",
     "Browse topics by capability, business challenge or workplace need, then open any talk to see what it covers."),
    ("Tell us the challenge your team is facing and we’ll help narrow the options.",
     "Tell us what you have in mind and we’ll help you find a suitable option."),
    ("We can tailor content around your goals, audience and workplace examples.",
     "We can tailor and adapt topics to your team’s goals, industry and existing initiatives."),
    ("Choose a practical lunch &amp; learn your people can apply straight away.",
     "Let’s explore the best topics and format (onsite, virtual or blended) for your organisation."),
    ('<h2 class="mlt-h2">Lunch &amp; Learn Talks in Czech Republic</h2>',
     '<h2 class="mlt-h2">Lunch &amp; Learn Talks in Greece</h2>'),
    ("<dd>232 lunch &amp; learn talks</dd>", "<dd>232 practical, relevant talks</dd>"),
    ("<dd>10+ across Czech Republic</dd>", "<dd>20+ across Greece</dd>"),
    ("Tell us about your team, your goals and your dates — we’ll reply within 1&nbsp;working day with topics that fit.",
     "Have a question or interested in bringing a lunch &amp; learn to your team? Send us an enquiry and we’ll be happy to help."),
]
for k, v in WORDS:
    sub1(k, v)
# comments that name the other site
out = out.replace("'Knowles Training Institute Czech Republic'", "'Knowles Training Institute <Country>'")
out = out.replace("/* Czech Republic layer (Stage 2, 2026-12-14): the family look of leadership 5823 / corporate 41 (DESIGN.md) */",
                  "/* the hero layer (Czech Republic's design, Greek colours: Greece DESIGN.md) */")

# ---- 5 · fonts: Plus Jakarta Sans headings (this page's), Inter body
sub1("family=Inter:wght@400;500;600;700&amp;family=Merriweather:wght@700;900",
     "family=Inter:wght@400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@700;800")
sub1("--hf:'Merriweather',Georgia,serif", "--hf:'Plus Jakarta Sans',Inter,system-ui,sans-serif")

# ---- 6 · colours. The wrapper's variables keep the Czech slot names with Greek values (DESIGN.md → Build values):
#          red = the primary and the accent text = terracotta (the mock-ups' orange, darkened to 6:1 for white text and
#          small text on the sky band) · gold / sky = the light accent on navy = the mock-ups' gold · czblue = the Greek
#          flag blue (the meander on light) · cream = marble · aqua / band2 = the Aegean sky
VARS_CZ = re.search(r"--deep:#0c2038;.*?--gold2:#c27f0c;", out).group(0)
VARS_GR = ("--deep:#002040;--navy:#00305A;--navy2:#0B4377;--blue:#0B5C94;--orange:#A84400;--orange2:#8A3700;"
           "--gold:#F6BA4E;--cream:#F8F4EC;--sky:#F6BA4E;--teal:#007890;--aqua:#E3F2FC;--bg:#ffffff;--band:#F2F7FB;"
           "--band2:#E3F2FC;--line:#D8E2EC;--ink:#05123E;--muted:#46536a;--white:#ffffff;"
           "--red:#A84400;--red2:#8A3700;--czblue:#0D5EAF;--gold2:#CC9006;")
out = out.replace(VARS_CZ, VARS_GR)
C = {
    # page colours used as literals
    "#0C2038": "#002040", "#122E4D": "#00305A", "#0F2A4D": "#0B4377", "#1F6AA5": "#0B5C94", "#152238": "#05123E",
    "#F2B632": "#F6BA4E", "#E2E8F0": "#D8E2EC",
    # the 8 areas (Czech AREA, in its order) → the Greek tones, white text ≥ 5:1 (DESIGN.md → AREA / PILL):
    # leadership flag blue · communication terracotta · productivity gold · business coral · learning teal ·
    # well-being olive · HR Aegean navy · sales bougainvillea
    "#B3162F": "#0D5EAF", "#11707A": "#A84400", "#C27F0C": "#C63A20", "#11457E": "#007890",
    "#8E1126": "#546C0A", "#0F7A6C": "#00305A", "#9A6408": "#A3246A",
    # panels: the library cream → Aegean sky; Get in Touch sky → marble (DESIGN.md → Section backgrounds)
    "#EFE4D2": "#CFE3F3", "#F8F0E3": "#E3F2FC", "#FBF6EE": "#EEF6FC", "#FDFAF5": "#F6FAFE",
    "#D3E4F2": "#E6DCC8", "#E2EEF8": "#F4EEE3", "#EAF4FB": "#F8F4EC", "#F4F9FD": "#FCFAF6", "#F3F6FA": "#F2F7FB",
}
# productivity: Czech #1F6AA5 is both the page blue and the productivity area; the area's uses are --tone / fill
# attributes in the markup, so they take gold there (the CSS literal stays the page blue)
KEEP = {"#FFFFFF", "#FFF", "#000", "#111", "#333", "#888", "#3D4A4F", "#E3E8F0", "#DDE3EC", "#C3CCDA", "#DCE6F5",
        "#B8C2D3", "#DCE4F0", "#D92D20", "#D7141A", "#E3E3E3", "#5A6271", "#46536A", "#DBE5F1", "#C9D6E6", "#D5DDE8"}
VAR_SET = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", VARS_GR)}
i_style = out.index("<style>"); j_style = out.index("</style>")
css, body = out[i_style:j_style], out[j_style:]
pre = out[:i_style]
body = body.replace("#1F6AA5", "#8F6400").replace("#1f6aa5", "#8F6400")      # productivity in the markup
TINT_BASE = {"#B3162F": "#0D5EAF", "#11707A": "#A84400", "#1F6AA5": "#8F6400", "#C27F0C": "#C63A20",
             "#11457E": "#007890", "#8E1126": "#546C0A", "#0F7A6C": "#00305A", "#9A6408": "#A3246A",
             "#0F2A4D": "#0B4377", "#122E4D": "#00305A"}
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
used = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", (css + body).replace(VARS_GR, ""))}
for u in sorted(used - set(C) - KEEP - VAR_SET - {"#8F6400"}):     # icon tints: mix(base, white, t) → same mix of the new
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
    print(f"tint {u} = mix({base},{t:.2f}) -> {C[u]}")
pat = re.compile("|".join(sorted((re.escape(k) for k in C), key=len, reverse=True)) + r"(?![0-9a-fA-F])", re.I)
css_head, css_rest = css.split(VARS_GR, 1)
css = pat.sub(lambda mt: C[mt.group(0).upper()], css_head) + VARS_GR + pat.sub(lambda mt: C[mt.group(0).upper()], css_rest)
body = pat.sub(lambda mt: C[mt.group(0).upper()], body)
out = pre + css + body
RGBA = {"12,32,56": "0,32,64", "18,46,77": "0,48,90", "31,106,165": "11,92,148", "242,182,50": "246,186,78",
        "142,17,38": "138,55,0"}
for k, v in RGBA.items():
    out = out.replace(f"rgba({k},", f"rgba({v},")

# ---- 7 · the Greek layer: the meander (Greek key) where Czech has its tricolour, olive sprigs on the middle help
#          card, the H1's country line and the tagline in the mock-ups' orange (lightened for the navy), heavy sans
KEY = lambda col: ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 14'%3E%3Cpath "
                   f"d='M0 13H20M3 13V1.5H16V10H7.5V5.5H12' fill='none' stroke='{col}' stroke-width='2'/%3E%3C/svg%3E\")")
TRI2 = "linear-gradient(90deg,var(--czblue) 0 50%,#d7141a 50% 100%)"
TRI3 = "linear-gradient(90deg,#fff 0 33%,var(--czblue) 33% 66%,#d7141a 66%)"
assert out.count(TRI2) == 2 and out.count(TRI3) == 1, (out.count(TRI2), out.count(TRI3))
# library H2 rule (64 × 3px) → a 120 × 14px meander line in navy
sub1(".mlt-page .mlt-topics .mlt-h2::after{content:\"\";display:block;width:64px;height:3px;margin-top:12px;background:" + TRI2 + "}",
     ".mlt-page .mlt-topics .mlt-h2::after{content:\"\";display:block;width:120px;height:14px;margin-top:12px;background:"
     + KEY("%2300305A") + " repeat-x 0 50%/20px 14px;opacity:.55}")
# side card top edge (4px) → Aegean blue edge with a fine meander under it
sub1("top:0;height:4px;background:" + TRI2 + "}",
     "top:0;height:4px;background:linear-gradient(90deg,var(--czblue),var(--navy))}\n"
     ".mlt-page .mlt-hpX--a::after{content:\"\";position:absolute;left:24px;right:24px;top:10px;height:14px;background:"
     + KEY("%230D5EAF") + " repeat-x 0 50%/20px 14px;opacity:.22;pointer-events:none}")
# the side card's navy foot (3px tricolour) → a white meander along its foot
sub1("bottom:0;height:3px;background:" + TRI3 + "}",
     "bottom:6px;height:14px;background:" + KEY("%23FFFFFF") + " repeat-x 0 50%/20px 14px;opacity:.28}")
out = out.replace("the tricolour edge", "the meander edge")
assert "d7141a" not in out.lower()
SPRIG = ('<svg class="mlt-sprig{c}" viewBox="0 0 64 32" width="64" height="32" aria-hidden="true" focusable="false">'
         '<path d="M4 27C20 24 40 16 60 5" fill="none" stroke="#546C0A" stroke-width="2" stroke-linecap="round"/>'
         '<g fill="#546C0A"><ellipse cx="15" cy="20" rx="6.5" ry="2.6" transform="rotate(-48 15 20)"/>'
         '<ellipse cx="21" cy="28" rx="6.5" ry="2.6" transform="rotate(8 21 28)"/>'
         '<ellipse cx="30" cy="14" rx="6.5" ry="2.6" transform="rotate(-55 30 14)"/>'
         '<ellipse cx="37" cy="22" rx="6.5" ry="2.6" transform="rotate(0 37 22)"/>'
         '<ellipse cx="45" cy="8" rx="6.5" ry="2.6" transform="rotate(-60 45 8)"/>'
         '<ellipse cx="53" cy="14" rx="6.5" ry="2.6" transform="rotate(10 53 14)"/></g></svg>')
h = out.index('id="mlt-help"')
a = out.index('<span class="mlt-hx__mtop"><span class="mlt-hx__mic">', h)
b = out.index("</span>", out.index("</svg>", a)) + len("</span>")          # end of mlt-hx__mic
out = (out[:a] + '<span class="mlt-hx__mtop">' + SPRIG.format(c="") + out[a + len('<span class="mlt-hx__mtop">'):b]
       + SPRIG.format(c=" mlt-sprig--r") + out[b:])
LAYER = """
/* Greece (Tweaks 1, 2026-12-14): Czech Republic's layout in the Greek design language (DESIGN.md) */
.mlt-page .mlt-h1,.mlt-page .mlt-h2{letter-spacing:-.01em}
.mlt-page .mlt-hero .mlt-h1{font-weight:800}
.mlt-page .mlt-hero .mlt-h1 span,.mlt-page .mlt-tag{color:#FF9A4D}
.mlt-page .mlt-hero__top{background:radial-gradient(60% 80% at 0 0,rgba(13,94,175,.28),transparent 70%),linear-gradient(120deg,var(--deep) 0%,var(--navy) 62%,var(--navy2) 100%)}
.mlt-page .mlt-hx__mtop{position:relative;display:flex;align-items:center;justify-content:center;gap:16px}
.mlt-page .mlt-sprig{flex:none;width:64px;height:32px;opacity:.55;transform:translateY(8px)}
.mlt-page .mlt-sprig--r{transform:translateY(8px) scaleX(-1)}
.mlt-page .mlt-hx__mic{flex:none}
@container (max-width:480px){.mlt-page .mlt-sprig{width:48px;height:24px}}
.mlt-page .mlt-gfd .mlt-gl__rule{background:#FF9A4D}
"""
i = out.index("</style>")
out = out[:i] + LAYER + out[i:]

left = re.findall(r"(?i).{40}(?:czech|prague|cz\.knowlesti|9301|6640|6639|merriweather|castle-and-bridge|cz-cct).{30}", out)
assert not left, left[:5]
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", out)
assert len(parts) == 3 and parts[1].count('[forminator_form id="9435"]') == 1
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print("talk links", n_talk, "bytes", len(out.encode()))
print("colours now", collections.Counter(x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", out)).most_common(16))
