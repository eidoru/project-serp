#!/usr/bin/env python3
"""Czech Republic lunch mother page (live 86, sha b9fb3f3140bb2f77) -> Costa Rica draft, Stage 2 (2026-12-16).

Why a copy: section map question 1, layout **A** (user, 2026-12-16: "Approve the defaults"): the newest signed-off
lunch layout, Czech Republic live 86, as Greece took it (navy hero with the area cards inside it as glass tiles and a
full-height photo, the hero meta line, the family catalogue library, the help cards, the facts band, the light enquiry
side card with its navy foot), in the Costa Rica mock-ups' own colours and type (DESIGN.md → Build values). Greece's
Tweaks 1 follow-ups that the Costa Rica DESIGN.md takes are applied too: flat icon squares on the hero tiles, the light
library search card with no count, no decoration on the side card's top or under the library H2. No Costa Rican layer
beyond the photos (question 2): the Czech tricolour edges are dropped, not replaced. Area icons: SVG Style D library
icons (shared/icons), one per area, white on the hero tiles, the area colour elsewhere.

Input (bridge): shared/tools/.bridge/work/cz-lunch-86.html = Czech live 86 as saved (taken for Greece, 2026-12-14).
Output: shared/tools/.bridge/out/costa-rica-motherpages-lunch.html, the first paste on the draft (kti.elCreate).
A record of this paste, not a builder to re-run over later tweaks (PIPELINE.md -> Saving).

  python3 -I countries/Costa-Rica/motherpages-lunch/from-czech.py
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

W = os.path.join(R, "shared/tools/.bridge/work/")
OUT = os.path.join(R, "shared/tools/.bridge/out/costa-rica-motherpages-lunch.html")
src = open(W + "cz-lunch-86.html", encoding="utf-8").read()
CZ, CR = "https://cz.knowlesti.com", "https://costarica.knowlesti.com"
out = src


def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:120])
    out = out.replace(old, new)


def add_css(block):
    global out
    i = out.index("</style>")
    out = out[:i] + block + out[i:]


# ---- 1 · talk links by talk name (the same 232 talks; Costa Rica slugs from talk-catalogue.md)
def cat(cn):
    dd = {}
    for line in open(os.path.join(R, f"countries/{cn}/motherpages-lunch/talk-catalogue.md"), encoding="utf-8"):
        mm = re.match(r"\| (.+?) \| `(/[^`]+)` \|", line)
        if mm:
            dd[mm.group(1)] = mm.group(2).rstrip("/") + "/"
    return dd


cz, cr = cat("Czech-Republic"), cat("Costa-Rica")
assert set(cz) == set(cr) and len(cz) == 232, set(cz) ^ set(cr)
n_talk = 0
for name, p in cz.items():
    k = out.count(f'"{CZ}{p}"')
    assert k >= 1, name
    n_talk += k
    out = out.replace(f'"{CZ}{p}"', f'"{CR}{cr[name]}"')

# ---- 2 · other site links (DOMAIN.md → URLs)
sub1(f"{CZ}/customized-corporate-training-in-czech-republic/", f"{CR}/customized-corporate-training-in-costa-rica/")
sub1(f'href="{CZ}/" target="_blank" rel="noopener">cz.knowlesti.com</a>',
     f'href="{CR}/" target="_blank" rel="noopener">costarica.knowlesti.com</a>')

# ---- 3 · photos: the Czech stand-ins -> Costa Rica's (DOMAIN.md → Stand-ins: hero 8211, facts backdrop 8202)
P8211 = "2026/11/fear-of-networking-lunch-talk-costa-rica-hero-escazu-terrace"
P8202 = "2026/11/customized-corporate-training-costa-rica-arenal-volcano"
PHOTOS = {
    "IMG-01": (8211, P8211 + ".webp", 1254, 1254, [(f"{P8211}-768x768.webp", 768), (f"{P8211}-1024x1024.webp", 1024),
               (P8211 + ".webp", 1254)]),
    "BG-02": (8202, P8202 + ".webp", 1914, 822, [(f"{P8202}-768x330.webp", 768), (f"{P8202}-1024x440.webp", 1024),
              (f"{P8202}-1536x660.webp", 1536), (P8202 + ".webp", 1914)]),
}
for slot, (mid, path, w, h, sizes) in PHOTOS.items():
    i = out.index(f'data-img="{slot}"')
    m = re.compile(r"<img [^>]+>").search(out, i)
    t = m.group(0)
    t = re.sub(r'data-standin="\d+"', f'data-standin="{mid}"', t)
    t = re.sub(r'\ssrc="[^"]+"', f' src="{CR}/wp-content/uploads/{path}"', t)
    t = re.sub(r'srcset="[^"]+"', 'srcset="' + ", ".join(f"{CR}/wp-content/uploads/{p} {sw}w" for p, sw in sizes) + '"', t)
    t = re.sub(r'width="\d+" height="\d+"', f'width="{w}" height="{h}"', t)
    out = out[:m.start()] + t + out[m.end():]
sub1("object-fit:cover;object-position:88% 30%", "object-fit:cover;object-position:62% 40%")   # IMG-01: the three colleagues

# ---- 4 · the form and the words (Costa Rica section-map.md, approved 2026-12-16, where the sections match)
sub1('[forminator_form id="9301"]', '[forminator_form id="11249"]')
sub1("Lunch &amp; Learn Talks <span>in Czech Republic</span>", "Lunch &amp; Learn Talks <span>in Costa Rica</span>")
out, k = re.subn(r'<p class="mlt-hero__intro">.*?</p>',
                 '<p class="mlt-hero__intro">Teams in Costa Rica can choose from 232&nbsp;practical lunch &amp; learn '
                 'topics, 60 to 90&nbsp;minutes each, that build skills, spark new ideas and improve workplace '
                 'performance.</p>', out, count=1, flags=re.S)
assert k == 1
WORDS = [
    ("Choose an area or search, then open any talk to see what it covers and how it runs.",
     "Browse topics by capability, business challenge or workplace need, then open any talk to see what it covers."),
    ("Tell us the challenge your team is facing and we’ll help narrow the options.",
     "Tell us what your team needs and we’ll help you find the best lunch &amp; learn topic for your goals."),
    ("We can tailor content around your goals, audience and workplace examples.",
     "Content, examples and activities can be tailored to your industry, team and learning objectives."),
    ("Choose a practical lunch &amp; learn your people can apply straight away.",
     "Let’s plan a simple, engaging and high-impact lunch &amp; learn for your team in Costa&nbsp;Rica."),
    ('<h2 class="mlt-h2">Lunch &amp; Learn Talks in Czech Republic</h2>',
     '<h2 class="mlt-h2">Lunch &amp; Learn Talks in Costa Rica</h2>'),
    ("<dd>30 to 120 minutes</dd>", "<dd>60 to 90 minutes</dd>"),
    ("<dd>10+ across Czech Republic</dd>", "<dd>35 across Costa Rica</dd>"),
    ("<dt>Organisations trained</dt><dd>500+</dd>", "<dt>Reply time</dt><dd>Within 1 working day</dd>"),
    ("Tell us about your team, your goals and your dates — we’ll reply within 1&nbsp;working day with topics that fit.",
     "Have a question or interested in bringing a lunch &amp; learn to your team? Send us an enquiry and we’ll be happy to help."),
    ("Questions about topics, formats or tailoring a talk? Our team will gladly help.",
     "Have a question, need a recommendation or want to discuss a customised lunch &amp; learn for your team in "
     "Costa&nbsp;Rica? Our team is ready to support you."),
    ("in 8 areas, 30 to 120 minutes each", "in 8 areas, 60 to 90 minutes each"),
]
for a, b in WORDS:
    sub1(a, b)
# the hero meta line and the facts: the hub's 60–90 minutes, the home page's "onsite or online"
for a, b in [("30–120 minutes", "60–90 minutes"), ("30–120&nbsp;minutes", "60–90&nbsp;minutes"),
             ("Onsite, virtual or blended", "Onsite or online")]:
    out = out.replace(a, b)
left120 = re.findall(r".{60}(?:120|virtual or blended).{20}", re.sub(r"<style>.*?</style>", "", out, flags=re.S))
assert not [x for x in left120 if "minute" in x or "blended" in x], left120
out = out.replace("'Knowles Training Institute Czech Republic'", "'Knowles Training Institute <Country>'")
out = out.replace("/* Czech Republic layer (Stage 2, 2026-12-14): the family look of leadership 5823 / corporate 41 (DESIGN.md) */",
                  "/* the hero layer (layout A, Costa Rica colours: DESIGN.md) */")

# ---- 5 · fonts: Plus Jakarta Sans headings (the mock-ups', loaded by the site), Inter body
sub1("family=Inter:wght@400;500;600;700&amp;family=Merriweather:wght@700;900",
     "family=Inter:wght@400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@700;800")
sub1("--hf:'Merriweather',Georgia,serif", "--hf:'Plus Jakarta Sans',Inter,system-ui,sans-serif")

# ---- 6 · colours. The wrapper's variables keep the Czech slot names with Costa Rica values (DESIGN.md → Build values):
#          red = the primary (filled buttons, side-card accents) = the mock-ups' royal blue · orange = the mock-ups'
#          orange (rules only; the tagline gets its light orange below) · gold = gold on navy · sky = the pale sky pill
VARS_CZ = re.search(r"--deep:#0c2038;.*?--gold2:#c27f0c;", out).group(0)
VARS_CR = ("--deep:#002048;--navy:#003060;--navy2:#0F477E;--blue:#0058B0;--orange:#D87020;--orange2:#A84E00;"
           "--gold:#F0B810;--cream:#FDF3DF;--sky:#C0E2F8;--teal:#007A86;--aqua:#E1F2FB;--bg:#ffffff;--band:#F0F7FC;"
           "--band2:#E1F2FB;--line:#D6E4F0;--ink:#040B28;--muted:#3E4C64;--white:#ffffff;"
           "--red:#0058B0;--red2:#00468C;--czblue:#0058B0;--gold2:#8A6500;")
out = out.replace(VARS_CZ, VARS_CR)
# the 8 areas (Czech AREA, in its order) → Costa Rica's (DESIGN.md → AREA, white text ≥ 4.9:1)
AREA_CZ_CR = {"#B3162F": "#0058B0", "#11707A": "#0B6E99", "#1F6AA5": "#00806A", "#C27F0C": "#0F477E",
              "#11457E": "#A84E00", "#8E1126": "#B8385A", "#0F7A6C": "#8A6500", "#9A6408": "#1F7A3D"}
C = {
    # page colours used as literals
    "#0C2038": "#002048", "#122E4D": "#003060", "#0F2A4D": "#0F477E", "#1F6AA5": "#0058B0", "#152238": "#040B28",
    "#F2B632": "#F0B810", "#E2E8F0": "#D6E4F0",
    **{k: v for k, v in AREA_CZ_CR.items() if k != "#1F6AA5"},
    # panels: the library's cream → the mock-ups' sky; Get in Touch's sky → Costa Rica's sky (DESIGN.md → backgrounds)
    "#EFE4D2": "#C9E3F4", "#F8F0E3": "#E1F2FB", "#FBF6EE": "#EEF6FC", "#FDFAF5": "#F6FAFE",
    "#D3E4F2": "#C6E0F2", "#E2EEF8": "#DCEEF9", "#EAF4FB": "#E6F3FB", "#F4F9FD": "#F3F9FD", "#F3F6FA": "#F0F7FC",
}
# productivity: Czech #1F6AA5 is both the page blue and the productivity area; the area's uses are --tone / fill
# attributes in the markup, so they take the area's green there (the CSS literal stays the page blue)
KEEP = {"#FFFFFF", "#FFF", "#000", "#111", "#333", "#888", "#3D4A4F", "#E3E8F0", "#DDE3EC", "#C3CCDA", "#DCE6F5",
        "#B8C2D3", "#DCE4F0", "#D92D20", "#D7141A", "#E3E3E3", "#5A6271", "#46536A", "#DBE5F1", "#C9D6E6", "#D5DDE8"}
VAR_SET = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", VARS_CR)}
i_style = out.index("<style>"); j_style = out.index("</style>")
css, body = out[i_style:j_style], out[j_style:]
pre = out[:i_style]
body = body.replace("#1F6AA5", "#00806A").replace("#1f6aa5", "#00806A")      # productivity in the markup
TINT_BASE = {**AREA_CZ_CR, "#0F2A4D": "#0F477E", "#122E4D": "#003060"}
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
used = {x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", (css + body).replace(VARS_CR, ""))}
for u in sorted(used - set(C) - KEEP - VAR_SET - {"#00806A"}):     # icon tints: mix(base, white, t) → same mix of the new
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
css_head, css_rest = css.split(VARS_CR, 1)
css = pat.sub(lambda mt: C[mt.group(0).upper()], css_head) + VARS_CR + pat.sub(lambda mt: C[mt.group(0).upper()], css_rest)
body = pat.sub(lambda mt: C[mt.group(0).upper()], body)
out = pre + css + body
RGBA = {"12,32,56": "0,32,72", "18,46,77": "0,48,96", "31,106,165": "0,88,176", "242,182,50": "240,184,16",
        "142,17,38": "0,70,140"}
for k, v in RGBA.items():
    out = out.replace(f"rgba({k},", f"rgba({v},")

# ---- 7 · no Costa Rican layer (question 2): the Czech tricolour edges go. Library H2 rule and the side card's top
#          edge: gone (Greece Tweaks 1 follow-ups); the side card's navy foot: a 3px line in the mock-up's growth-bar
#          colours (blue · teal · orange)
TRI2 = "linear-gradient(90deg,var(--czblue) 0 50%,#d7141a 50% 100%)"
TRI3 = "linear-gradient(90deg,#fff 0 33%,var(--czblue) 33% 66%,#d7141a 66%)"
assert out.count(TRI2) == 2 and out.count(TRI3) == 1, (out.count(TRI2), out.count(TRI3))
out, k = re.subn(r"\.mlt-page \.mlt-topics \.mlt-h2::after\{[^}]*\}\n?", "", out)
assert k == 1
out, k = re.subn(r"\.mlt-page \.mlt-hpX--a::before\{[^}]*\}\n?", "", out)
assert k == 1
sub1("bottom:0;height:3px;background:" + TRI3 + "}",
     "bottom:0;height:3px;background:linear-gradient(90deg,#10A0E8 0 33%,#28B8A0 33% 66%,#E08818 66%)}")
out = out.replace("the tricolour edge", "a plain edge")
assert "d7141a" not in out.lower()
add_css("""
/* Costa Rica (Stage 2, 2026-12-16): layout A in the Costa Rica mock-ups' look (DESIGN.md) */
.mlt-page .mlt-h1,.mlt-page .mlt-h2{letter-spacing:-.01em}
.mlt-page .mlt-hero .mlt-h1{font-weight:800}
.mlt-page .mlt-hero .mlt-h1 span,.mlt-page .mlt-tag{color:#FFA54D}
.mlt-page .mlt-hero__top{background:radial-gradient(60% 80% at 0 0,rgba(16,160,232,.22),transparent 70%),linear-gradient(120deg,var(--deep) 0%,var(--navy) 62%,var(--navy2) 100%)}
.mlt-page .mlt-hsearch button{background:var(--navy)}
.mlt-page .mlt-hsearch button:hover{background:var(--deep)}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit{background:var(--navy)!important;box-shadow:0 8px 20px -12px rgba(0,32,72,.8)}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit:hover{background:var(--deep)!important}
.mlt-page .mlt-gfd .mlt-gl__rule{background:#FFA54D}
""")

# ---- 8 · area icons: SVG Style D library icons (shared/icons), flat 3-tone (g glyph, g2 tint, d = the backdrop's
#          colour for cut-outs): white on the hero's flat area tiles, the area colour on white in the library's area
#          list and the facts' area rows, the area colour on the card head's tint in every library card (the GI map)
PICK = {"a1": "helm", "a2": "chat", "a3": "clock", "a4": "briefcase", "a5": "bulb", "a6": "heart",
        "a7": "org-chart", "a8": "handshake"}
TONE = {"a1": "#0058B0", "a2": "#0B6E99", "a3": "#00806A", "a4": "#0F477E", "a5": "#A84E00", "a6": "#B8385A",
        "a7": "#8A6500", "a8": "#1F7A3D"}


def GI(k, size, g, g2, d):
    return (f'<svg class="mlt-gi" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            + ca._icon(PICK[k])(g, g2, d) + "</svg>")


tint = lambda k, t: ca.mix(TONE[k], "#FFFFFF", t).upper()
n_gi = collections.Counter()


def _gi_btn(m):
    k, inner = m.group(2), m.group(3)
    hero = 'class="mlt-aic"' in inner
    new = GI(k, 32, "#FFFFFF", tint(k, .55), TONE[k]) if hero else GI(k, 24, TONE[k], tint(k, .5), "#FFFFFF")
    inner, a = re.subn(r'<svg class="mlt-gl".*?</svg>', lambda _: new, inner, flags=re.S)
    inner, b = re.subn(r'(<span class="mlt-gfd__ic">)<svg .*?</svg>', lambda g_: g_.group(1) + new, inner, flags=re.S)
    n_gi["hero" if hero else "list"] += a
    n_gi["facts"] += b
    return m.group(1) + inner + "</button>"


out = re.sub(r'(<button type="button" class="mlt-(?:atile|dir__fb)" data-area="(a\d)"[^>]*>)(.*?)</button>', _gi_btn,
             out, flags=re.S)
assert n_gi == {"hero": 8, "list": 8, "facts": 8}, n_gi
assert 'class="mlt-gl"' not in out
GIJS = "var GI=" + json.dumps({k: GI(k, 44, TONE[k], tint(k, .45), tint(k, .86)) for k in PICK}, separators=(",", ":")) + ";"
sub1("var MM=root.querySelector('.mlt-lvM'),", GIJS + "\nvar MM=root.querySelector('.mlt-lvM'),")
sub1("'+SHAPES[mHash(x.n)%SHAPES.length]+'", "'+(GI[x.k]||SHAPES[mHash(x.n)%SHAPES.length])+'")
add_css("""/* area icons: SVG Style D library icons */
.mlt-page .mlt-ac .mlt-gi{width:32px;height:32px}
.mlt-page .mlt-gfd__ic .mlt-gi,.mlt-page .mlt-dir__fb .mlt-gi{width:24px;height:24px}
.mlt-page .mlt-mc__sh svg.mlt-gi{width:44px;height:44px}
""")

# ---- 9 · flat icon squares on the hero's area tiles (Greece Tweaks 1 follow-up; DESIGN.md: "flat")
sub1(".mlt-page .mlt-icB .mlt-aic{border-radius:16px;color:#fff;background:linear-gradient(150deg,color-mix(in srgb,var(--tone) 72%,#fff) 0%,var(--tone) 48%,color-mix(in srgb,var(--tone) 72%,#000) 100%);box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 10px 20px -10px color-mix(in srgb,var(--tone) 70%,#000)}",
     ".mlt-page .mlt-icB .mlt-aic{border-radius:16px;color:#fff;background:var(--tone);box-shadow:none}")

# ---- 10 · the light library search (Greece Tweaks 1 follow-up; DESIGN.md: one pale field, navy magnifier, no count)
sub1('<p class="mlt-lvM__show" aria-live="polite"></p>', "")
sub1("mShow.innerHTML=sh.length?", "if(mShow)mShow.innerHTML=sh.length?")
add_css("""/* the library search: a light card, one full-width field, no count */
.mlt-page .mlt-lvM__bar{display:block;padding:16px;background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:0 12px 28px -20px rgba(0,48,96,.4)}
.mlt-page .mlt-lvM__bar .mlt-lsearch{width:100%;height:56px;gap:12px;padding:0 18px;background:#F6FAFE;border:1px solid #C6DCEE;border-radius:12px;color:var(--navy)}
.mlt-page .mlt-lvM__bar .mlt-lsearch svg{flex:none;width:20px;height:20px}
.mlt-page .mlt-lvM__bar .mlt-lsearch:focus-within{background:#fff;border-color:var(--blue)}
.mlt-page .mlt-lvM__bar .mlt-lsearch input{font-size:17px}
@container (max-width:767px){.mlt-page .mlt-lvM__bar{padding:12px}.mlt-page .mlt-lvM__bar .mlt-lsearch{height:52px;padding:0 14px}}
""")

# ---- 11 · Name and Email in one row wherever the form is ≥420px (shared/rules/forms.md, user 2026-12-14, Czech
#           Republic Tweaks 4, saved there after live 86 was copied); phones keep them stacked
add_css("""/* Name + Email side by side (forms.md) */
@container mltf (min-width:420px){.mlt-page .mlt-ecard .forminator-ui .forminator-row:has(>.forminator-field-name){display:flex!important;gap:16px;margin-left:0!important;margin-right:0!important}.mlt-page .mlt-ecard .forminator-ui .forminator-row:has(>.forminator-field-name)>.forminator-col{flex:1 1 0!important;min-width:0;width:auto!important;max-width:none!important;padding:0!important;margin-bottom:0!important}}
""")

left = re.findall(r"(?i).{0,40}(?:czech|prague|cz\.knowlesti|9301|6640|6639|merriweather|castle-and-bridge|cz-cct).{0,30}", out)
assert not left, left[:5]
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", out)
assert len(parts) == 3 and parts[1].count('[forminator_form id="11249"]') == 1
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print("talk links", n_talk, "bytes", len(out.encode()))
print("colours now", collections.Counter(x.upper() for x in re.findall(r"#[0-9a-fA-F]{6}\b", out)).most_common(16))
