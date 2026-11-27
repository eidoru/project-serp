#!/usr/bin/env python3
"""Course page builder for belize.knowlesti.com (Corporate Training Courses, page 84390).

Usage:  python3 -I countries/Belize/corporate-training/build-page.py [out.html]
        (default out: shared/tools/.bridge/out/belize-corporate-training.html, the first paste only)

Words: fixed = products/corporate-training/fixed-content.json · per country = DOMAIN.md + the constants below ·
per course = the *Course facts* JSON block of section-map.md. Map: the country's one map (countries/Belize/map/).
Look: this site's own course mock-ups (DESIGN.md; palette VARS, ROT): soft white and pale-sea sections, deep teal-navy
bands, coral buttons, solid and pale colour tiles, Figtree + Inter + Caveat. Base CSS, theme fixes, footer and script:
shared/tools/kti_starter.py. Techniques (never the look) from the reference course builder. Spelling: UK.
Markup contract: shared/tools/kti-browser.js → kti.check. Written 2026-11-26 (Stage 2)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
S = kb.site(HERE)
D = kb.design(HERE)
X = "ctc"
_m = re.search(r"^## Course facts.*?^```json\n(.*?)^```", open(os.path.join(HERE, "section-map.md"), encoding="utf-8").read(), re.S | re.M)
if not _m:
    sys.exit("section-map.md has no '## Course facts' JSON block")
c = json.loads(_m.group(1))
F = json.load(open(os.path.join(ROOT, "products", "corporate-training", "fixed-content.json"), encoding="utf-8"))
M = kb.country_map(os.path.join(HERE, ".."))          # the country's one map (9 cities in 5 districts)

# ---------------------------------------------------------------- per country (DOMAIN.md)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
HUBPATH = HUB[len(SITE):]
REVIEWS = S.url("reviews (real")
FORM_ID = S.number("course form id")
PRICES = re.findall(r"SGD (\d+\.\d\d)", S.field("prices", "product"))   # Lunch Talk · Half Day · Full Day · 2 Days
assert len(PRICES) == 4, PRICES
TOP6 = [(n.strip(), (HUBPATH + u[1:]) if u.startswith("…") else u)
        for n, u in re.findall(r"([A-Z][A-Za-z &]+?) `([^`]+)`", S.field("top 6", "product"))]
assert len(TOP6) == 6, TOP6
TOP6_LOOK = {"Leadership": ("flag", "Inspire people and lead change."), "Communication Skills": ("chat", "Connect, listen and influence."),
             "Customer Service": ("headset", "Create better customer experiences."), "Sales": ("handshake", "Build trust and win business."),
             "Problem Solving & Decision Making": ("bulb", "Think clearly and decide with confidence."),
             "Teamwork and Collaboration": ("users", "Work better together, across teams.")}
LOCAL = {"heading": "Local relevance. Global best practice.",
         "intro": "The course keeps its structure and speaks to the way people work in Belize.",
         "points": [("building", "Belize business context", "Examples drawn from tourism, agriculture, fisheries and aquaculture, and business process outsourcing."),
                    ("users", "Cultural alignment", "Discussion and examples that fit Belize's diverse teams, working across districts, the cayes and functions."),
                    ("doc", "Local case studies", "Situations set in Belize workplaces, adapted to your organisation where useful."),
                    ("flag", "Supporting Horizon 2030", "Skills that sit alongside Belize's national development framework.")]}
LOCATIONS = {"heading": "Training across Belize",
             "intro": "We deliver training at your premises, at arranged venues or live online across Belize, so teams in different towns and on the cayes build the same skills."}
EVIDENCE = {"heading": "Experience your organisation can build on",      # section map, Q9
            "intro": "What stands behind the course when you bring it to your people in Belize."}
PREREQ_BIG = ["None", "All levels", "1–25"]   # fixed-content prereq points, said short
PREREQ_NOTE = ("How the course adapts to your team", "Facilitators adapt the discussions, examples and activities to your participants' experience, so everyone leaves with relevant ideas, practical tools and next steps for work.")
LEARN_BAND = ("Learning shaped around your team", "Tell us about your people and we'll adapt the examples and activities to them.")
CUSTOM_BAND = ("Let's design the right solution for you", "Tell us about your people, priorities and workplace, and we'll shape the course around them.", "Ask about customisation")
# photos: slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in (DOMAIN.md → Stand-in images) until Stage 4.
_ST = {84401: ("2024/06/Leadership-Training-Courses-in-Belize.png", 84401, 2000, 1167, ""),
       83583: ("2024/03/Corporate-Courses-in-Belize.png", 83583, 300, 200, ""),
       82458: ("2024/02/Corporate-Lunch-Time-Lunch-and-Learn-Talks-in-Belize.png", 82458, 300, 200, "")}
PHOTOS = {f"IMG-{i:02d}": _ST[m] for i, m in enumerate([84401, 83583, 82458, 84401, 83583, 82458, 84401, 83583, 82458, 84401, 84401], 1)}

# ---------------------------------------------------------------- helpers
E = ks.esc
ROT = D["ROT"]                       # d · t · gr · c · g (the map regions)
CARDS = D["CARDS"]                   # t · c · gr · g · d: cards and icons (Tweaks 1: bright colours first)
def R(s):
    return (s.replace("[Country]", COUNTRY).replace("[Course]", c["course"]).replace("[Cities]", M.sentence()))
def rot(i): return "c-" + CARDS[i % len(CARDS)]
def hand(*words, cls=""):
    return (f'<p class="ctc-hand {cls}" aria-hidden="true">' + " ".join(f"<span>{w}</span>" for w in words)
            + '<svg viewBox="0 0 90 10"><path d="M3 8C28 4 58 2 87 2" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg></p>')
def head(label, h2, intro=None, note=""):
    s = f'<p class="ctc-eyebrow">{label}</p><h2 class="ctc-h2">{h2}</h2>' + (f'<p class="ctc-intro">{intro}</p>' if intro else "")
    return f'<div class="ctc-top"><div class="ctc-head">{s}</div>{note}</div>'
def ic(name): return f'<span class="ctc-ic">{I(name)}</span>'
def card(icon, title, line, i, cls=""):
    return f'<div class="ctc-card ctc-hover {rot(i)} {cls}">{ic(icon)}<div><h3>{title}</h3><p>{line}</p></div></div>'
def btn(href, text, kind="", arrow=True):
    cls = "ctc-btn" + (f" ctc-btn--{kind}" if kind else "")
    t = text + (" " + I("arrow") if arrow else "")
    return f'<a class="{cls}" href="{href}">{t}</a>' if href.startswith("#") else kb.ext(href, t, cls)
def band(icon, h, line, buttons, col="t"):
    return f'<div class="ctc-band c-{col}">{ic(icon)}<div class="ctc-band__t"><h3>{h}</h3><p>{line}</p></div><div class="ctc-btns">{buttons}</div></div>'
def feat(icon, title, line, i, tag="li", cls=""):
    """The one feature-card style (apply, resources, process): tinted wash, colour bar, solid icon tile."""
    return f'<{tag} class="ctc-fc ctc-hover {rot(i)} {cls}"><span class="ctc-fc__ic">{I(icon)}</span><h3>{title}</h3><p>{line}</p></{tag}>'
def photo(slot, cls="", hero=False, pos="center"):
    s = ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)
    return s.replace(f'class="{X}-img {X}-lowhide', f'class="{X}-img {X}-lowhide {cls}') if cls else s
def sec(sid, cls, body, after=""):
    H.append(f'<section id="{X}-{sid}" class="{X}-section {X}-s-{sid} {cls}"><div class="{X}-wrap">\n{body}\n</div>{after}</section>')

# ---------------------------------------------------------------- icons (line glyphs, 24×24)
LINE = {
    'cal': '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M8 3v4M16 3v4M3.5 10h17M8 14h.01M12 14h.01M16 14h.01M8 17h.01M12 17h.01"/>',
    'laptop': '<rect x="4.5" y="5" width="15" height="10.5" rx="1.4"/><path d="M2 19h20M10 19h4"/>',
    'arrow': '<path d="M4 12h15M13 6l6 6-6 6"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5.2l3.4 2"/>',
    'monitor': '<rect x="3" y="4" width="18" height="12.5" rx="1.5"/><path d="M12 16.5V20M8 20h8"/>',
    'doc': '<path d="M6 3h8l4 4.2V21H6z"/><path d="M13.7 3v4.5H18M9 12h6M9 15.5h6"/>',
    'bulb': '<path d="M9.2 18h5.6M10.2 21h3.6M12 3a6.2 6.2 0 0 0-4 11c.8.7 1.2 1.5 1.2 2.2v.3h5.6v-.3c0-.7.4-1.5 1.2-2.2A6.2 6.2 0 0 0 12 3z"/>',
    'chat': '<path d="M12 4c-5 0-9 3.2-9 7.2 0 2 1 3.800 2.700 5.100L5 20l4-1.800c1 .3 2 .4 3 .4 5 0 9-3.200 9-7.200S17 4 12 4z"/><path d="M8.500 11.300h.01M12 11.300h.01M15.500 11.300h.01" stroke-width="2.600"/>',
    'arrows': '<path d="M4 8h13M13.500 4.500 17 8l-3.500 3.500M20 16H7M10.500 12.500 7 16l3.500 3.500"/>',
    'users': '<circle cx="12" cy="9" r="3.200"/><path d="M6.500 19.500c.2-3.300 2.500-5.400 5.500-5.400s5.300 2.100 5.500 5.400z"/><path d="M7.300 5.300a2.500 2.500 0 1 0-1.600 4.600M2 17.300c.1-2.500 1.300-4.300 3.400-5M16.700 5.300a2.500 2.500 0 1 1 1.600 4.600M22 17.300c-.1-2.500-1.300-4.300-3.400-5"/>',
    'person': '<circle cx="12" cy="8" r="4"/><path d="M4.500 20.500c.3-4.300 3.400-7 7.500-7s7.200 2.700 7.500 7z"/>',
    'cap': '<path d="M12 4.500 1.800 9.300 12 14.100l10.200-4.800zM6 11.500v4.300c0 1.600 2.700 2.900 6 2.900s6-1.300 6-2.900v-4.300M22 9.500v5.500"/>',
    'gear': '<circle cx="12" cy="12" r="3.200"/><path d="M10.200 3h3.600l.6 2.500 1.700.9 2.400-.9 1.800 3.100-1.800 1.800v2.200l1.800 1.800-1.800 3.100-2.400-.9-1.700.9-.6 2.500h-3.600l-.6-2.500-1.700-.9-2.400.9-1.800-3.100 1.800-1.800v-2.200L3.700 8.600l1.800-3.100 2.400.9 1.700-.9z"/>',
    'target': '<circle cx="11" cy="13" r="8"/><circle cx="11" cy="13" r="4"/><path d="M11 13 20 4M16.600 4.400v3h3"/>',
    'chart': '<path d="M3.500 20.500h17M5.500 20V14h3v6M10.500 20v-9.500h3V20M15.500 20V6h3v14"/>',
    'network': '<rect x="9.500" y="3" width="5" height="4.500" rx="1"/><rect x="3" y="16" width="5" height="4.500" rx="1"/><rect x="16" y="16" width="5" height="4.500" rx="1"/><path d="M12 7.500v4M5.500 16v-4.500h13V16"/>',
    'refresh': '<path d="M20 12a8 8 0 0 1-13.900 5.400M4 12A8 8 0 0 1 17.900 6.600M18.400 2.800v4.200h-4.200M5.600 21.200V17h4.200"/>',
    'flag': '<path d="M6 21.500v-19M6 3.500h12.500l-2.800 4.200 2.800 4.300H6"/>',
    'layers': '<path d="m12 3 9 4.800-9 4.800-9-4.800zM3.500 12.200l8.500 4.500 8.500-4.500M3.500 16.500 12 21l8.500-4.500"/>',
    'pin': '<path d="M12 21.500s7-6.300 7-11.500a7 7 0 0 0-14 0c0 5.200 7 11.500 7 11.500z"/><circle cx="12" cy="10" r="2.600"/>',
    'tick': '<path d="m5 12.500 4.500 4.500L19 7.500" stroke-width="2.400"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'book': '<path d="M12 6.500C10 5 7 4.300 3 4.300v14c4 0 7 .7 9 2.200 2-1.500 5-2.200 9-2.200v-14c-4 0-7 .7-9 2.200zM12 6.500v14"/>',
    'clipboard': '<path d="M8 4.500H5.500v16h13v-16H16"/><rect x="8" y="2.800" width="8" height="3.700" rx="1"/><path d="m8.500 13.500 2.300 2.300 4.700-4.700"/>',
    'cert': '<circle cx="12" cy="9" r="6"/><path d="m8.500 14-1.500 7.500 5-2.800 5 2.800L15.500 14M9.700 9l1.700 1.700 3-3.200"/>',
    'sliders': '<path d="M4 7h9M18 7h2M4 12h3M12 12h8M4 17h10M19 17h1"/><circle cx="15.500" cy="7" r="2.200"/><circle cx="9.500" cy="12" r="2.200"/><circle cx="16.500" cy="17" r="2.200"/>',
    'percent': '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.600"/><circle cx="17" cy="17" r="2.600"/>',
    'building': '<path d="M5 21V5l7-2.500L19 5v16M3 21h18M9 9h1.500M13.500 9H15M9 13h1.500M13.500 13H15M10.500 21v-4h3v4"/>',
    'handshake': '<path d="m2 8.500 4-2.500 4.500 1 2.500-1 4.500.5 4.500 2.500M4 7l-2 8 3.500 3M20 7.500l2 7.500-3.500 3M8.500 11.500l3-2.500 7 6.500a1.500 1.500 0 0 1-2.100 2.100L13 14.500M16.300 17.700a1.500 1.500 0 0 1-2.100 2.100L11.500 17M14 19.700a1.500 1.500 0 0 1-2.100.4L8 17"/>',
    'star': '<path d="m12 3 2.700 5.800 6.300.8-4.600 4.400 1.200 6.300-5.600-3.100-5.600 3.100 1.200-6.300L3 9.600l6.300-.8z"/>',
    'shield': '<path d="M12 2.800 4.500 5.500V11c0 5 3 8.600 7.500 10.200 4.500-1.600 7.500-5.200 7.500-10.200V5.500z"/><path d="m8.700 11.800 2.400 2.400 4.300-4.500"/>',
    'headset': '<path d="M4.500 14v-2a7.500 7.500 0 0 1 15 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.500"/><rect x="17" y="13" width="4" height="6" rx="1.500"/><path d="M19 19c0 1.500-1.500 2.500-4.500 2.500"/>',
    'cup': '<path d="M4 8h12v6.500a4.500 4.500 0 0 1-4.500 4.500h-3A4.500 4.500 0 0 1 4 14.500zM16 9.500h1.800a2.300 2.300 0 0 1 0 4.600H16M8 2.500c-.8 1 .8 2 0 3M12 2.500c-.8 1 .8 2 0 3"/>',
    'fork': '<path d="M6 3v6a2.500 2.500 0 0 0 5 0V3M8.500 3v18M17.500 21V3c-2.200 1.500-3.500 4.200-3.500 7.500V14h3.500"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.500 6.500 8.500 6.500 8.500-6.500"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 2.800 4 6 4 9s-1 6.200-4 9c-3-2.800-4-6-4-9s1-6.200 4-9z"/>',
    'phone': '<path d="M6.800 3h3l1.400 4.600-2.200 1.800a13 13 0 0 0 5.600 5.600l1.800-2.200 4.600 1.400v3c0 1.800-1.500 3.100-3.300 2.900A16 16 0 0 1 3.900 6.300C3.700 4.500 5 3 6.800 3z"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="m16.200 16.200 4.800 4.800"/>',
    'question': '<circle cx="12" cy="12" r="9"/><path d="M9.300 9.300a2.800 2.800 0 1 1 4.300 2.400c-1 .7-1.600 1.200-1.600 2.300M12 17.200h.01" stroke-width="2"/>',
    'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.700 5.700l2.800 2.800M15.500 15.500l2.800 2.800M18.300 5.700l-2.800 2.800M8.500 15.500l-2.800 2.800"/>',
    'brain': '<path d="M12 5.500A3 3 0 0 0 6.500 5 3.200 3.200 0 0 0 4 9.500a3.500 3.500 0 0 0 .3 5.300A3.300 3.300 0 0 0 7.500 19a3 3 0 0 0 4.500 1zM12 5.500A3 3 0 0 1 17.500 5 3.200 3.200 0 0 1 20 9.500a3.500 3.500 0 0 1-.3 5.300 3.300 3.300 0 0 1-3.200 4.200 3 3 0 0 1-4.500 1M8 10.500c1.200 0 2 .7 2 1.800M16 10.500c-1.200 0-2 .7-2 1.800"/>',
    'sprout': '<path d="M12 21v-9M12 12c0-4.200 3-6.800 8-6.800 0 4.800-3.200 6.800-8 6.800zM12 15.500c0-3-2.500-5.100-7-5.100 0 3.700 2.600 5.100 7 5.100z"/>',
    'board': '<rect x="3.500" y="4" width="17" height="11" rx="1"/><path d="M12 15v3M8 21l4-3 4 3M8 11l2.500-2.500 2 2L16 7"/>',
    'bolt': '<path d="M13.500 2.500 5 13.500h6L9.800 21.500 19 10h-6.200z"/>',
    'play': '<circle cx="12" cy="12" r="9"/><path d="M10 8.300v7.400l6-3.700z"/>',
    'mirror': '<path d="M12 3v18M9 7 3.500 17H9zM15 7l5.500 10H15z"/>',
    'dome': '<path d="M3 21h18M5 21v-7h14v7M7 14c0-3.600 2-6.300 5-7.500 3 1.200 5 3.900 5 7.500M12 6.500V3M10 21v-3a2 2 0 0 1 4 0v3"/>',
    'arch': '<path d="M2.500 21h19M4 21V8h16v13M4 8V5h3v3M17 8V5h3v3M8 21v-5a4 4 0 0 1 8 0v5M10 8V5.500h4V8"/>',
    'steps': '<path d="M3 21h18M5 21l1-4h12l1 4M7 17l.8-4h8.400l.8 4M8.800 13l.8-4h4.800l.8 4M10.400 9l.6-4h2l.6 4M12 5V3"/>',
    'bridge': '<path d="M2 17h20M6 20.500V6M18 20.500V6M2 13.500C4 12 5.300 9.500 6 6c1.500 5 4 8 6 8s4.500-3 6-8c.7 3.500 2 6 4 7.500M9 12.500V17M12 14v3M15 12.500V17"/>',
    'towers': '<path d="M2.500 21h19M4.500 21V9h5v12M9.500 21V4h5.500v17M15 21V11h4.500v10M12.200 7.500h.01M12.200 11h.01M12.200 14.500h.01M7 12.500h.01M7 16h.01M17.200 14.500h.01"/>',
}
FILL = {
    'quote': '<path d="M10 5C5.800 6.500 3 10 3 14.600V19h7v-7H6.600c.5-2.500 2-4.300 4.200-5.300zM21 5c-4.200 1.500-7 5-7 9.600V19h7v-7h-3.400c.5-2.500 2-4.300 4.200-5.300z"/>',
    'linkedin': '<path d="M4.980 3.500a2.500 2.500 0 1 1 0 5 2.500 2.500 0 0 1 0-5zM3 9.750h4v11H3zM9.500 9.750h3.800v1.600h.06c.53-.95 1.830-1.950 3.770-1.950 4.030 0 4.770 2.550 4.770 5.860v5.490h-4v-4.870c0-1.160-.02-2.660-1.670-2.660-1.670 0-1.930 1.270-1.930 2.580v4.950h-4z"/>',
    'facebook': '<path d="M13.500 21v-7.500h2.530l.38-2.950H13.500V8.670c0-.85.24-1.430 1.460-1.430h1.560V4.600c-.27-.04-1.190-.12-2.270-.12-2.250 0-3.790 1.370-3.790 3.890v2.180H7.920v2.950h2.540V21z"/>',
}
def I(name):
    if name in FILL: return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{FILL[name]}</svg>'
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{LINE[name]}</svg>')

# ---------------------------------------------------------------- CSS (this page's own look; the base CSS is in kti_starter)
CSS = r"""
/* ---- page frame */
#main:has(.ctc-page){padding:0!important}
.post-content:has(.ctc-page)>p:empty{display:none!important}
.ctc-page{--pad:56px;--gut:44px;--mut:#5E6668;--line:#D9E3E5;--ch:#C4573A;container-name:ctc;background:var(--cr);letter-spacing:0}
.ctc-page svg{width:100%;height:100%}
.ctc-page p,.ctc-page li,.ctc-page cite,.ctc-page blockquote{font-family:var(--bf);letter-spacing:0}
.ctc-page .ctc-section{overflow:hidden}
.ctc-page .ctc-wrap{position:relative;z-index:1;max-width:1268px;padding:0 var(--gut)}
/* backgrounds: flat palette colours + one crisp pattern per section (no glows, user Tweaks 2) */
.ctc-page .ctc-cream{background:var(--cr)}
.ctc-page .ctc-sea{background:var(--sea)}
.ctc-page .ctc-white{background:#fff}
.ctc-page .ctc-peach{background:#FCF1E9}
.ctc-page .ctc-section{position:relative}
.ctc-page .ctc-section::before{content:"";position:absolute;z-index:0;pointer-events:none;--pc:rgba(1,125,143,.2)}
.ctc-page .pk-c::before{--pc:rgba(220,105,75,.24)}
.ctc-page .pk-g::before{--pc:rgba(224,170,54,.38)}
.ctc-page .pk-gr::before{--pc:rgba(50,109,90,.2)}
.ctc-page .pk-d::before{--pc:rgba(12,65,84,.13)}
.ctc-page .bg-dots::before{top:0;right:0;width:min(440px,48%);height:320px;background:radial-gradient(circle,var(--pc) 0 1.7px,transparent 2.1px) 0 0/20px 20px;-webkit-mask-image:linear-gradient(215deg,#000 15%,transparent 72%);mask-image:linear-gradient(215deg,#000 15%,transparent 72%)}
.ctc-page .bg-dots.at-bl::before{top:auto;right:auto;bottom:0;left:0;-webkit-mask-image:linear-gradient(35deg,#000 15%,transparent 72%);mask-image:linear-gradient(35deg,#000 15%,transparent 72%)}
.ctc-page .bg-rings::before{top:-210px;right:-210px;width:520px;height:520px;border-radius:50%;background:repeating-radial-gradient(circle,transparent 0 38px,var(--pc) 38px 40px)}
.ctc-page .bg-rings.at-bl::before{top:auto;right:auto;bottom:-230px;left:-230px}
.ctc-page .bg-grid::before{inset:0 0 auto;height:340px;background:linear-gradient(var(--pc) 1px,transparent 1px) 0 0/34px 34px,linear-gradient(90deg,var(--pc) 1px,transparent 1px) 0 0/34px 34px;-webkit-mask-image:linear-gradient(180deg,#000,transparent);mask-image:linear-gradient(180deg,#000,transparent)}
.ctc-page .bg-stripes::before{top:0;right:0;width:min(380px,42%);height:260px;background:repeating-linear-gradient(-45deg,var(--pc) 0 2px,transparent 2px 15px);-webkit-mask-image:linear-gradient(225deg,#000 10%,transparent 70%);mask-image:linear-gradient(225deg,#000 10%,transparent 70%)}
.ctc-page .bg-stripes.at-bl::before{top:auto;right:auto;bottom:0;left:0;-webkit-mask-image:linear-gradient(45deg,#000 10%,transparent 70%);mask-image:linear-gradient(45deg,#000 10%,transparent 70%)}
.ctc-page .bg-waves::before{left:0;right:0;bottom:0;height:120px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='480' height='120' fill='none' stroke-width='2'%3E%3Cpath d='M0 52c60 0 60-22 120-22s60 22 120 22 60-22 120-22 60 22 120 22' stroke='%23017D8F' stroke-opacity='.2'/%3E%3Cpath d='M0 78c60 0 60-22 120-22s60 22 120 22 60-22 120-22 60 22 120 22' stroke='%23E0AA36' stroke-opacity='.45'/%3E%3Cpath d='M0 104c60 0 60-22 120-22s60 22 120 22 60-22 120-22 60 22 120 22' stroke='%23017D8F' stroke-opacity='.12'/%3E%3C/svg%3E") 0 100%/480px 120px repeat-x}
/* a deep-teal top half: the section is dark, a cream panel starts halfway down the card row */
.ctc-page .ctc-dark{background:var(--d)}
.ctc-page .ctc-dark .ctc-eyebrow{color:#CFE4EA}
.ctc-page .ctc-dark .ctc-h2{color:#fff!important}
.ctc-page .ctc-dark .ctc-intro{color:rgba(255,255,255,.9)}
.ctc-page .ctc-dark .ctc-hand{color:#fff}
.ctc-page .ctc-dark::before{inset:0 0 auto;height:300px;background:radial-gradient(circle,rgba(255,255,255,.14) 0 1.7px,transparent 2.1px) 0 0/22px 22px;-webkit-mask-image:linear-gradient(180deg,#000,transparent);mask-image:linear-gradient(180deg,#000,transparent)}
.ctc-page .ctc-lift{position:relative}
.ctc-page .ctc-lift::before{content:"";position:absolute;z-index:-1;top:50%;left:-100vmax;right:-100vmax;bottom:-100vmax;background:var(--cr)}
/* photo frames: a solid colour block offset behind the photo */
.ctc-page .off-g .ctc-split>.ctc-img,.ctc-page .off-g .ctc-aphead>.ctc-img{box-shadow:16px 16px 0 var(--g)}
.ctc-page .off-t .ctc-split>.ctc-img{box-shadow:-16px 16px 0 var(--t)}
.ctc-page .off-c .ctc-split>.ctc-img{box-shadow:-16px 16px 0 var(--c)}
.ctc-page .off-gr .ctc-split>.ctc-img{box-shadow:16px 16px 0 var(--gr)}
.ctc-page .off-mint .ctc-split>.ctc-img{box-shadow:-16px -16px 0 var(--mint)}
.ctc-page .c-d{--cc:var(--d);--ct:#DCE8EC;--ck:#0C4154}
.ctc-page .c-t{--cc:var(--t);--ct:#D3ECEF;--ck:#01606E}
.ctc-page .c-gr{--cc:var(--gr);--ct:#DCEBE3;--ck:#275646}
.ctc-page .c-c{--cc:var(--c);--ct:#FBE3DA;--ck:#A2442A}
.ctc-page .c-g{--cc:var(--g);--ct:#FAEDCF;--ck:#7A570C}
/* ---- section header */
.ctc-page .ctc-top{display:flex;align-items:center;justify-content:space-between;gap:16px 36px;margin-bottom:28px}
.ctc-page .ctc-head{flex:1 1 auto;min-width:0}
.ctc-page .ctc-eyebrow{display:flex;align-items:center;gap:14px;font:600 12.5px/1.4 var(--bf);letter-spacing:.2em;text-transform:uppercase;color:var(--d);margin:0}
.ctc-page .ctc-eyebrow::after{content:"";flex:none;width:44px;height:3px;border-radius:3px;background:linear-gradient(90deg,var(--g),var(--c))}
.ctc-page .ctc-h2{font-size:clamp(28px,3.5cqw,42px)!important;line-height:1.12!important;font-weight:800!important;letter-spacing:-.025em!important;color:var(--n)!important;margin:10px 0 0!important;text-wrap:balance}
.ctc-page .ctc-intro{font-size:17px;line-height:1.5;color:var(--ink);margin:10px 0 0;max-width:780px}
.ctc-page .ctc-intro a{color:var(--t);text-decoration:underline}
.ctc-page .ctc-hand{display:none;flex:none;margin:0 10px 0 0;transform:rotate(-7deg);font:600 27px/1.12 Caveat,cursive!important;color:var(--d);text-align:center}
.ctc-page .ctc-hand span{display:block}
.ctc-page .ctc-hand svg{width:96px;height:11px;margin:5px 0 0 auto;color:var(--g)}
/* ---- shared parts */
.ctc-page .ctc-ic{flex:none;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--cc);color:#fff}
.ctc-page .ctc-card .ctc-ic,.ctc-page .ctc-opt .ctc-ic,.ctc-page .ctc-strip .ctc-ic,.ctc-page .ctc-band .ctc-ic,.ctc-page .ctc-disc .ctc-ic,.ctc-page .ctc-price__h .ctc-ic,.ctc-page .ctc-day__b .ctc-ic{border-radius:16px}
.ctc-page .ctc-ic svg{width:50%;height:50%}
.ctc-page h3{font-size:17px!important;line-height:1.25!important;font-weight:700!important;letter-spacing:-.01em!important;color:var(--n)!important}
.ctc-page .ctc-grid2{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin:0}
.ctc-page .ctc-card{position:relative;overflow:hidden;display:flex;align-items:center;gap:18px;background:var(--ct,#fff);border-radius:16px;padding:22px 20px 20px;box-shadow:none;min-width:0}
.ctc-page .ctc-card::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--cc)}
.ctc-page .ctc-sea .ctc-card,.ctc-page .ctc-plain{background:linear-gradient(165deg,var(--ct,#fff) 0,#fff 48%);box-shadow:0 10px 26px -12px rgba(9,28,42,.2)}
.ctc-page .ctc-card p{font-size:15px;line-height:1.42;color:var(--ink);margin:5px 0 0}
.ctc-page .ctc-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ctc-page .ctc-hover:hover{transform:translateY(-3px);box-shadow:0 18px 30px -16px rgba(9,28,42,.32)}
.ctc-page .ctc-btn{justify-content:center;gap:10px;min-height:50px;padding:10px 24px;border-radius:8px;border:1.5px solid var(--c);font:600 15.5px/1.2 var(--bf)!important;background:var(--c);color:#fff!important;text-align:center;transition:background .2s,color .2s,border-color .2s,transform .2s}
.ctc-page .ctc-btn:hover{background:var(--ch);border-color:var(--ch);transform:translateY(-1px)}
.ctc-page .ctc-btn svg{width:18px;height:18px;flex:none}
.ctc-page .ctc-btn--out{background:#fff;border-color:var(--t);color:var(--t)!important}
.ctc-page .ctc-btn--out:hover{background:var(--t);border-color:var(--t);color:#fff!important}
.ctc-page .ctc-btn--ghost{background:transparent;border-color:rgba(255,255,255,.9)}
.ctc-page .ctc-btn--ghost:hover{background:#fff;border-color:#fff;color:var(--d)!important}
.ctc-page .ctc-btns{display:flex;flex-wrap:wrap;gap:12px}
.ctc-page .ctc-band{display:flex;flex-wrap:wrap;align-items:center;gap:14px 20px;margin-top:20px;padding:18px 22px;background:linear-gradient(100deg,var(--ct) 0,#fff 55%);border-left:5px solid var(--cc);border-radius:16px;box-shadow:0 6px 20px rgba(9,28,42,.07)}
.ctc-page .ctc-band__t{flex:1 1 260px;min-width:0}
.ctc-page .ctc-band__t h3{font-size:19px!important}
.ctc-page .ctc-band__t p{font-size:15px;line-height:1.4;color:var(--ink);margin:4px 0 0}
.ctc-page .ctc-img{position:relative;border-radius:14px;min-width:0;aspect-ratio:16/9}
.ctc-page .ctc-img picture{position:absolute;inset:0;display:block}
.ctc-page .ctc-img img{display:block;max-width:none}
.ctc-page .ctc-split{display:grid;grid-template-columns:minmax(0,1fr);gap:20px}
.ctc-page .ctc-fc{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:24px 20px 20px;border-radius:16px;background:linear-gradient(170deg,var(--ct) 0,#fff 46%);box-shadow:0 10px 26px -12px rgba(9,28,42,.22);overflow:hidden;min-width:0}
.ctc-page .ctc-fc::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--cc)}
.ctc-page .ctc-fc__ic{flex:none;width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;background:var(--cc);color:#fff;margin-bottom:6px}
.ctc-page .ctc-fc__ic svg{width:26px;height:26px}
.ctc-page .ctc-fc p{font-size:14.5px;line-height:1.42;color:var(--ink);margin:0}
.ctc-page .ctc-feat{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
/* ---- 1 hero */
.ctc-page .ctc-hero{position:relative;overflow:hidden;background:#fff}
.ctc-page .ctc-hero::before{content:"";position:absolute;z-index:0;left:0;bottom:0;width:min(420px,40%);height:300px;pointer-events:none;background:radial-gradient(circle,rgba(1,125,143,.2) 0 1.7px,transparent 2.1px) 0 0/20px 20px;-webkit-mask-image:linear-gradient(35deg,#000 15%,transparent 70%);mask-image:linear-gradient(35deg,#000 15%,transparent 70%)}
.ctc-page .ctc-hero .ctc-eyebrow{gap:12px;font-size:13px;letter-spacing:.22em;color:var(--t)}
.ctc-page .ctc-hero .ctc-eyebrow::after{display:none}
.ctc-page .ctc-tag__ic{flex:none;width:36px;height:36px;border-radius:10px;display:flex;align-items:center;justify-content:center;background:var(--t);color:#fff}
.ctc-page .ctc-tag__ic svg{width:21px;height:21px}
.ctc-page .ctc-tag__bar{flex:none;width:52px;height:4px;border-radius:2px;background:linear-gradient(90deg,var(--t) 0 14px,transparent 14px 19px,var(--c) 19px 33px,transparent 33px 38px,var(--g) 38px)}
.ctc-page .ctc-hero h1 span{color:var(--t)}
.ctc-page .ctc-hero__grid{display:grid;grid-template-columns:minmax(0,1fr)}
.ctc-page .ctc-hero__copy{position:relative;z-index:2;padding:40px var(--gut)}
.ctc-page .ctc-hero h1{font-size:clamp(34px,4.4cqw,56px)!important;line-height:1.06!important;font-weight:800!important;letter-spacing:-.03em!important;color:var(--n)!important;margin:14px 0 14px!important;text-wrap:balance}
.ctc-page .ctc-hero__sub{display:flex;align-items:center;gap:12px;font:700 clamp(18px,1.8cqw,21px)/1.3 var(--hf)!important;color:var(--n);margin:0 0 10px!important}
.ctc-page .ctc-hero__sub::before{content:"";flex:none;width:30px;height:4px;border-radius:4px;background:linear-gradient(90deg,var(--g),var(--c))}
.ctc-page .ctc-hero__lead{font-size:clamp(16px,1.6cqw,19px);line-height:1.5;color:var(--ink);max-width:600px;margin:0 0 26px!important}
.ctc-page .ctc-hero__photo{position:relative;min-height:300px}
.ctc-page .ctc-hero__photo .ctc-img{border-radius:0;height:100%;aspect-ratio:16/9}
.ctc-page .ctc-factsbar{position:relative;z-index:2;background:linear-gradient(100deg,#0E5268 0,var(--d) 45%,#09364A 100%)}
.ctc-page .ctc-facts{display:grid;grid-template-columns:minmax(0,1fr);padding-top:16px;padding-bottom:16px}
.ctc-page .ctc-fact{display:flex;align-items:center;gap:14px;padding:10px 0}
.ctc-page .ctc-fact>span{flex:none;width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;background:var(--cc);color:#fff}
.ctc-page .ctc-fact>span svg{width:26px;height:26px}
.ctc-page .ctc-fact b{display:block;font:700 16px/1.25 var(--bf);color:#fff}
.ctc-page .ctc-fact div span{display:block;font-size:14px;line-height:1.35;color:rgba(255,255,255,.82);margin-top:2px}
/* ---- 2 glance (T1 §02: one white card of icon facts with dividers, over a sea band with waves) */
.ctc-page .ctc-gl{position:relative;border-radius:20px;background:#fff;box-shadow:0 22px 46px -24px rgba(9,28,42,.38)}
.ctc-page .ctc-gl.ctc-lift::before{top:42%;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='480' height='120' fill='none' stroke-width='2'%3E%3Cpath d='M0 52c60 0 60-22 120-22s60 22 120 22 60-22 120-22 60 22 120 22' stroke='%23017D8F' stroke-opacity='.22'/%3E%3Cpath d='M0 78c60 0 60-22 120-22s60 22 120 22 60-22 120-22 60 22 120 22' stroke='%23E0AA36' stroke-opacity='.5'/%3E%3Cpath d='M0 104c60 0 60-22 120-22s60 22 120 22 60-22 120-22 60 22 120 22' stroke='%23017D8F' stroke-opacity='.14'/%3E%3C/svg%3E") 0 100%/480px 120px repeat-x,linear-gradient(180deg,var(--sea),var(--sky))}
.ctc-page .ctc-gl.ctc-lift::before{bottom:calc(-1 * var(--pad))}
.ctc-page .ctc-gl__in{display:flex;flex-wrap:wrap;align-items:baseline;gap:8px 22px;padding:24px 26px;border-radius:20px 20px 0 0;border-bottom:1px solid var(--line);background:linear-gradient(90deg,var(--sea),#fff 75%)}
.ctc-page .ctc-gl__k{flex:none;display:inline-flex;align-items:center;gap:10px;font:700 12.5px/1.3 var(--bf);letter-spacing:.2em;text-transform:uppercase;color:var(--t);margin:0}
.ctc-page .ctc-gl__k::before{content:"";width:26px;height:3px;border-radius:3px;background:var(--g)}
.ctc-page .ctc-gl__a{flex:1 1 420px;min-width:0;font:600 clamp(17px,1.7cqw,19.5px)/1.45 var(--hf);color:var(--n);margin:0}
.ctc-page .ctc-gl__row{display:grid;grid-template-columns:minmax(0,1fr);gap:1px;background:var(--line)}
.ctc-page .ctc-gl__row:last-child{border-radius:0 0 20px 20px;overflow:hidden}
.ctc-page .ctc-gl__row+.ctc-gl__row{border-top:1px solid var(--line)}
.ctc-page .ctc-gi{display:flex;align-items:flex-start;gap:14px;padding:20px 22px;background:#fff;min-width:0}
.ctc-page .ctc-gi__ic{flex:none;width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--ct);color:var(--cc)}
.ctc-page .ctc-gi__ic svg{width:26px;height:26px}
.ctc-page .ctc-gi small{display:block;font:700 16px/1.3 var(--hf);color:var(--n);margin-top:3px}
.ctc-page .ctc-gi b{display:block;font:400 15px/1.45 var(--bf);color:var(--ink);margin-top:3px}
/* ---- 4 challenges: one white table, three coloured column heads */
.ctc-page .ctc-flow{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;background:#fff;border-radius:20px;padding:16px;box-shadow:0 16px 40px -18px rgba(9,28,42,.3)}
.ctc-page .ctc-ccol{display:flex;flex-direction:column;min-width:0}
.ctc-page .ctc-ccol>h3{display:flex;align-items:center;gap:10px;margin:0 0 8px!important;padding:12px 14px;border-radius:12px;background:linear-gradient(120deg,var(--cc),color-mix(in srgb,var(--cc) 75%,#fff));font-size:16.5px!important;color:#fff!important}
.ctc-page .c-g.ctc-ccol>h3{color:#2B2205!important}
.ctc-page .ctc-ccol>h3 svg{flex:none;width:24px;height:24px;color:currentColor}
.ctc-page .ctc-ccol ul{flex:1;display:flex;flex-direction:column}
.ctc-page .ctc-ccol li{flex:1 1 auto;display:flex;align-items:center;gap:12px;padding:9px 8px;min-height:54px;font:500 15px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-ccol li+li{border-top:1px solid var(--line)}
.ctc-page .ctc-ccol li>span{flex:none;width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--ct);color:var(--cc)}
.ctc-page .ctc-ccol li>span svg{width:19px;height:19px}
.ctc-page .ctc-farr{display:flex;align-items:center;justify-content:center;color:var(--c)}
.ctc-page .ctc-farr span{width:30px;height:30px;transform:rotate(90deg)}
/* ---- 5 outcomes, 17 learn, 19 resources: solid and pale tiles */
.ctc-page .ctc-tile{background:var(--ct)!important;box-shadow:0 10px 24px -16px rgba(9,28,42,.25)!important}
.ctc-page .ctc-tile .ctc-ic{background:#fff;color:var(--cc)}
.ctc-page .ctc-tile--solid{background:var(--cc)!important}
.ctc-page .ctc-tile--solid h3,.ctc-page .ctc-tile--solid p,.ctc-page .ctc-tile--solid small{color:#fff!important}
.ctc-page .ctc-tile--solid .ctc-ic{background:rgba(255,255,255,.95);color:var(--cc)}
.ctc-page .c-g.ctc-tile--solid h3,.ctc-page .c-g.ctc-tile--solid p{color:#2B2205!important}
/* ---- 6 apply */
.ctc-page .ctc-aphead{display:grid;grid-template-columns:minmax(0,1fr);gap:24px;margin-bottom:28px}
.ctc-page .ctc-aphead .ctc-top{margin:0}
.ctc-page .ctc-aphead .ctc-img{aspect-ratio:16/9;border-radius:18px;box-shadow:0 16px 36px -18px rgba(9,28,42,.45)}
/* ---- 7 framework: icon circles on a line */
.ctc-page .ctc-fw{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-fw li{position:relative}
.ctc-page .ctc-fw .ctc-card{height:100%}
.ctc-page .ctc-fw .ctc-ic{width:72px;height:72px;border-radius:50%;box-shadow:0 0 0 6px #fff,0 0 0 8px var(--ct)}
/* ---- 8 curriculum */
.ctc-page .ctc-mods{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
.ctc-page .ctc-module{position:relative;padding:16px}
.ctc-page .ctc-module small{flex:none;width:32px;height:32px;border-radius:10px;display:flex;align-items:center;justify-content:center;background:#fff;border:2px solid var(--cc);font:800 15px/1 var(--hf);color:var(--ck)}
.ctc-page .ctc-module .ctc-ic{width:54px;height:54px}
.ctc-page .ctc-module h3{font-size:16px!important}
/* ---- 9 scenarios */
.ctc-page .ctc-scen{display:grid;grid-template-rows:auto auto 1fr auto;justify-items:start;gap:0;align-items:start}
.ctc-page .ctc-scen__c{display:inline-flex;align-items:center;gap:6px;padding:5px 12px 5px 8px;border-radius:999px;background:var(--cc);font:600 14px/1.3 var(--bf);color:#fff}
.ctc-page .c-g .ctc-scen__c{color:#2B2205}
.ctc-page .ctc-scen__c svg{width:16px;height:16px}
.ctc-page .ctc-scen h3{font-size:18px!important;margin-top:12px!important}
.ctc-page .ctc-scen__s{display:flex;align-items:center;gap:8px;width:100%;margin-top:12px!important;padding-top:12px;border-top:1px solid var(--line);font-weight:600;font-size:14px!important;color:var(--ck)!important}
.ctc-page .ctc-scen__s svg{flex:none;width:18px;height:18px}
/* ---- 11 audience */
.ctc-page .ctc-aud{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-box{position:relative;overflow:hidden;display:flex;flex-direction:column;border-radius:18px;padding:24px 20px 20px;background:var(--ct);min-width:0;box-shadow:0 10px 24px -16px rgba(9,28,42,.25)}
.ctc-page .ctc-box::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--cc)}
.ctc-page .ctc-box>h3{display:flex;align-items:center;gap:12px;font-size:18px!important;color:var(--ck)!important;margin:0 0 12px!important;min-height:46px}
.ctc-page .ctc-box>h3 .ctc-ic{width:44px;height:44px;border-radius:12px}
.ctc-page .ctc-box ul{display:grid;gap:8px;flex:1;grid-auto-rows:1fr}
.ctc-page .ctc-box li{display:flex;align-items:center;gap:12px;background:#fff;border-radius:8px;padding:8px 14px;min-height:54px;font-size:15px;line-height:1.3;color:var(--n)}
.ctc-page .ctc-box li svg{flex:none;width:22px;height:22px;color:var(--cc)}
/* ---- 12 prereq, strips */
.ctc-page .ctc-pre .ctc-ic{background:#fff;color:var(--cc)}
.ctc-page .ctc-pq{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-pqc{position:relative;display:flex;flex-direction:column;gap:6px;padding:28px 24px 24px;border-radius:18px;background:var(--ct);overflow:hidden;min-width:0;box-shadow:0 10px 26px -16px rgba(9,28,42,.25)}
.ctc-page .ctc-pqc::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--cc)}
.ctc-page .ctc-pqc::after{content:"";position:absolute;right:-46px;top:-46px;width:150px;height:150px;border-radius:50%;background:var(--cc);opacity:.13;pointer-events:none}
.ctc-page .ctc-pqc>*{position:relative;z-index:1}
.ctc-page .ctc-pqc__t{display:flex;align-items:center;gap:14px;margin-bottom:12px}
.ctc-page .ctc-pqc__t .ctc-fc__ic{margin:0}
.ctc-page .ctc-pqc__t h3{font-size:14px!important;letter-spacing:.14em!important;text-transform:uppercase!important;color:var(--ck)!important}
.ctc-page .ctc-pqc b{display:block;font:800 clamp(30px,3.2cqw,38px)/1.05 var(--hf);letter-spacing:-.02em;color:var(--n)}
.ctc-page .ctc-pqc p{font-size:15px;line-height:1.45;color:var(--ink);margin:0}
.ctc-page .ctc-strip{display:flex;align-items:center;gap:18px;margin-top:16px;padding:18px 22px;border-radius:14px;border-left:5px solid var(--cc);background:#fff;box-shadow:0 10px 26px -12px rgba(9,28,42,.2)}
.ctc-page .ctc-cream .ctc-strip{background:var(--ct);box-shadow:none}
.ctc-page .ctc-strip p{font-size:15px;line-height:1.45;color:var(--ink);margin:3px 0 0}
/* ---- 13 assess, 21 evidence */
.ctc-page .ctc-stp{align-items:flex-start}
.ctc-page .ctc-stp small{display:block;font:700 15px/1.2 var(--bf);color:var(--ck);margin-bottom:3px}
/* ---- 14 local: white panel of icon cards */
/* ---- 15 customisation: one white panel, items with dividers */
.ctc-page .ctc-opts{position:relative;overflow:hidden;display:grid;grid-template-columns:minmax(0,1fr);background:#fff;border-radius:20px;padding:10px 22px 6px;box-shadow:0 16px 40px -18px rgba(9,28,42,.3)}
.ctc-page .ctc-opts::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:linear-gradient(90deg,var(--t),var(--c),var(--gr),var(--g),var(--d))}
.ctc-page .ctc-opt{display:flex;align-items:flex-start;gap:16px;padding:18px 4px;min-width:0}
.ctc-page .ctc-opt+.ctc-opt{border-top:1px solid var(--line)}
.ctc-page .ctc-opt .ctc-ic{width:52px;height:52px}
.ctc-page .ctc-opt p{font-size:15px;line-height:1.42;color:var(--ink);margin:5px 0 0}
/* ---- 16 formats */
.ctc-page .ctc-fmt{flex-direction:column;align-items:flex-start;gap:14px;padding:22px}
/* ---- 17, 27 step cards */
.ctc-page .ctc-steps{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-step{position:relative}
.ctc-page .ctc-step .ctc-card{height:100%}
.ctc-page .ctc-step small{display:block;font:700 16px/1.2 var(--bf);color:var(--ck);margin-bottom:3px}
.ctc-page .ctc-s-process .ctc-step .ctc-ic{background:var(--ct);color:var(--ck)}
/* ---- 27 process: cards joined by arrows, a five-colour progress rail ending in an arrowhead (no numbers, Tweaks 2) */
.ctc-page .ctc-proc{position:relative;display:grid;grid-template-columns:minmax(0,1fr);gap:44px;max-width:720px;margin:0 auto}
.ctc-page .ctc-proc>li{position:relative;min-width:0}
.ctc-page .ctc-proc .ctc-fc{height:100%;display:grid;grid-template-columns:50px minmax(0,1fr);align-content:start;gap:4px 16px}
.ctc-page .ctc-proc .ctc-fc__ic{grid-row:span 2;margin:0}
.ctc-page .ctc-proc__arr{position:absolute;left:50%;top:100%;width:44px;height:44px;display:flex;align-items:center;justify-content:center;transform:translateX(-50%) rotate(90deg);color:var(--c)}
.ctc-page .ctc-proc__arr svg{width:30px;height:30px}
.ctc-page .ctc-proc__arr svg path{stroke-width:2.2}
/* ---- 18 agenda */
.ctc-page .ctc-days{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-day{display:flex;flex-direction:column;background:#fff;border-top:4px solid var(--cc);border-radius:18px;padding:12px;min-width:0;box-shadow:0 16px 40px -18px rgba(9,28,42,.3)}
.ctc-page .ctc-day__b{display:flex;align-items:center;gap:16px;padding:6px 6px 14px}
.ctc-page .ctc-day__b .ctc-ic{border-radius:10px;width:56px;height:56px}
.ctc-page .ctc-day__b h3{flex:none;white-space:nowrap;font-size:26px!important;font-weight:800!important;padding-right:16px;border-right:1px solid var(--line)}
.ctc-page .ctc-day__b p{font:600 12.5px/1.45 var(--bf);letter-spacing:.16em;text-transform:uppercase;color:var(--ink);margin:0}
.ctc-page .ctc-row{flex:1 0 auto;display:grid;grid-template-columns:118px minmax(0,1fr);min-height:54px;background:#fff}
.ctc-page .ctc-row:last-child{border-radius:0 0 8px 8px}
.ctc-page .ctc-row--h{flex:none;min-height:0;border-radius:8px 8px 0 0;background:var(--sky);font:700 14px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-row--h>div{padding:9px 10px 9px 14px}
.ctc-page .ctc-row+.ctc-row{border-top:1px solid var(--line)}
.ctc-page .ctc-row>div+div,.ctc-page .ctc-row>time+div{border-left:1px solid var(--line)}
.ctc-page .ctc-row time{display:flex;align-items:center;white-space:nowrap;padding:8px 4px 8px 14px;font-size:14px;line-height:1.25;color:var(--n);font-variant-numeric:tabular-nums}
.ctc-page .ctc-row>time+div{display:flex;align-items:center;gap:14px;padding:8px 12px 8px 14px}
.ctc-page .ctc-row>time+div>svg{flex:none;width:24px;height:24px;color:var(--cc,var(--t))}
.ctc-page .ctc-row small{display:block;font:600 13px/1.3 var(--bf);color:var(--ck,var(--mut))}
.ctc-page .ctc-row b{display:block;font:600 15px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-row--brk{min-height:44px;background:#EAF3F6}
.ctc-page .ctc-row--lunch{background:#E7F1EA}
.ctc-page .ctc-row--brk b{font-weight:500;color:var(--ink)}
.ctc-page .ctc-row--brk>time+div>svg{color:var(--t)}
/* ---- 19 resources */
/* ---- 20 pricing */
.ctc-page .ctc-prices{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-price{display:flex;flex-direction:column;border-radius:18px;background:#fff;text-align:center;min-width:0;overflow:hidden;box-shadow:0 16px 36px -18px rgba(9,28,42,.3)}
.ctc-page .ctc-price__h{display:flex;flex-direction:column;align-items:center;gap:12px;padding:24px 16px 10px;background:linear-gradient(180deg,var(--ct),#fff)}
.ctc-page .ctc-price__h h3{font-size:20px!important}
.ctc-page .ctc-price__b{flex:1;padding:10px 20px 22px}
.ctc-page .ctc-price__b b{display:block;font:800 clamp(25px,2.5cqw,31px)/1.1 var(--hf);letter-spacing:-.02em;color:var(--n)}
.ctc-page .ctc-price__b span{display:block;font-size:14px;color:var(--mut);margin-top:4px}
.ctc-page .ctc-price__b p{font-size:15px;line-height:1.42;color:var(--ink);margin:12px 0 0}
.ctc-page .ctc-price::after{content:"";display:block;height:10px;background:var(--cc)}
.ctc-page .ctc-disc{display:flex;flex-wrap:wrap;align-items:center;gap:14px 20px;margin-top:18px;padding:18px 22px;border-radius:16px;border-left:5px solid var(--d);background:linear-gradient(100deg,var(--sky),#fff 70%)}
.ctc-page .ctc-disc .ctc-ic{background:#fff;color:var(--d)}
/* ---- 22 reviews */
.ctc-page .ctc-revs{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-review{position:relative;display:grid;grid-template-rows:auto 1fr auto;margin:0;border-radius:20px;background:#fff;overflow:hidden;min-width:0;box-shadow:0 16px 36px -16px rgba(9,28,42,.28)}
.ctc-page .ctc-review::after{content:"\201D";position:absolute;right:14px;bottom:-56px;font:800 190px/1 var(--hf);color:var(--ct);pointer-events:none}
.ctc-page .ctc-review>*{position:relative;z-index:1}
.ctc-page .ctc-review__top{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:18px 20px;background:linear-gradient(120deg,var(--ct),color-mix(in srgb,var(--ct) 35%,#fff));border-bottom:3px solid var(--cc)}
.ctc-page .ctc-review__q{flex:none;width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--cc);color:#fff}
.ctc-page .ctc-review__q svg{width:22px;height:22px}
.ctc-page .ctc-review__l{display:flex;align-items:center;justify-content:center;width:150px;height:72px;padding:8px 14px;border-radius:14px;background:#fff;box-shadow:0 6px 16px -6px rgba(9,28,42,.18)}
.ctc-page .ctc-review__l img{display:block;width:auto;height:auto;max-width:100%;max-height:52px;object-fit:contain;border-radius:0}
.ctc-page .ctc-review blockquote{padding:22px 24px 18px!important;font:500 18px/1.5 var(--hf)!important;color:var(--n);font-style:normal}
.ctc-page .ctc-review figcaption{display:flex;align-items:center;gap:12px;margin:0 24px;padding:16px 0 22px;border-top:1px solid var(--line)}
.ctc-page .ctc-review figcaption>span{flex:none;width:10px;height:36px;border-radius:6px;background:var(--cc)}
.ctc-page .ctc-review cite{display:block;font-style:normal}
.ctc-page .ctc-review cite b{display:block;font:700 15.5px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-revnote{margin-top:16px!important;font-size:15px;color:var(--ink)}
.ctc-page .ctc-revnote a{color:var(--t);text-decoration:underline}
/* ---- 23 faq */
.ctc-page .ctc-faqs{display:grid;grid-template-columns:minmax(0,1fr);gap:10px 16px}
.ctc-page .ctc-faqcol{display:grid;gap:10px;align-content:start;min-width:0}
.ctc-page .ctc-faq{margin:0;background:#fff;border:1px solid var(--line);border-left:4px solid var(--cc);border-radius:14px;overflow:hidden;box-shadow:0 8px 20px -12px rgba(9,28,42,.2)}
.ctc-page .ctc-faq summary{gap:14px;min-height:66px;padding:10px 16px;font:600 16px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-faq summary b{flex:none;width:36px;height:36px;border-radius:10px;background:var(--cc);color:#fff;display:flex;align-items:center;justify-content:center;font:700 16px/1 var(--bf)}
.ctc-page .ctc-faq.c-g summary b{color:#2B2205}
.ctc-page .ctc-faq summary span{flex:1 1 auto;min-width:0}
.ctc-page .ctc-faq summary>svg{flex:none;width:20px;height:20px;color:var(--t);transition:transform .25s}
.ctc-page .ctc-faq[open] summary>svg{transform:rotate(45deg)}
.ctc-page .ctc-faq__a{padding:0 20px 18px 66px}
.ctc-page .ctc-faq__a p{font-size:15.5px;line-height:1.5;color:var(--ink)}
/* ---- 24 courses */
.ctc-page .ctc-crs{display:flex;flex-direction:column;border-radius:18px;background:#fff;overflow:hidden;min-width:0;color:var(--ink);box-shadow:0 14px 32px -16px rgba(9,28,42,.3)}
.ctc-page .ctc-crs__art{position:relative;height:118px;padding:16px 20px;overflow:hidden;background:radial-gradient(rgba(255,255,255,.22) 1.3px,transparent 1.8px) 0 0/15px 15px,linear-gradient(135deg,var(--cc) 0,color-mix(in srgb,var(--cc) 62%,#fff) 100%)}
.ctc-page .ctc-crs__art em{display:inline-block;padding:4px 11px;border-radius:999px;background:rgba(255,255,255,.92);font:700 12px/1.3 var(--bf);font-style:normal;letter-spacing:.14em;text-transform:uppercase;color:var(--ck)}
.ctc-page .ctc-crs__bg{position:absolute;right:-14px;bottom:-26px;width:124px;height:124px;color:#fff;opacity:.28;transform:rotate(-12deg)}
.ctc-page .ctc-crs__ic{position:relative;z-index:2;margin:-29px 0 6px;width:58px;height:58px;border-radius:16px;display:flex;align-items:center;justify-content:center;background:#fff;color:var(--cc);box-shadow:0 10px 20px -10px rgba(9,28,42,.45)}
.ctc-page .ctc-crs__ic svg{width:30px;height:30px}
.ctc-page .ctc-crs__b{flex:1;display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:0 20px 18px}
.ctc-page .ctc-crs h3{font-size:19px!important}
.ctc-page .ctc-crs p{font-size:15px;line-height:1.42;color:var(--ink);margin:0}
.ctc-page .ctc-crs__go{align-self:stretch;display:flex;align-items:center;justify-content:space-between;margin-top:auto;padding-top:14px;border-top:1px solid var(--line);font:700 15px/1.3 var(--bf);color:var(--ck)}
.ctc-page .ctc-crs__go svg{flex:none;width:30px;height:30px;padding:6px;border-radius:50%;background:var(--cc);color:#fff;transition:transform .3s}
.ctc-page .ctc-crs:hover .ctc-crs__go svg{transform:translateX(4px)}
.ctc-page .c-g .ctc-crs__go svg{color:#2B2205}
/* ---- 25 locations: the map on a white disc with rings and a compass; heading + district card beside it (T7 §21) */
.ctc-page .ctc-loc{display:grid;grid-template-columns:minmax(0,1fr);grid-template-areas:"head" "map" "list";gap:24px}
.ctc-page .ctc-loc>.ctc-top{grid-area:head;margin:0}
.ctc-page .ctc-loc__map{grid-area:map;position:relative;width:100%;max-width:520px;margin:0 auto}
.ctc-page .ctc-loc__map::before{content:"";position:absolute;z-index:0;left:6%;right:6%;top:50%;aspect-ratio:1;transform:translateY(-50%);border-radius:50%;background:repeating-radial-gradient(circle,#fff 0 52px,rgba(1,125,143,.1) 52px 54px);box-shadow:0 0 0 12px var(--sea),0 0 0 14px rgba(224,170,54,.6)}
.ctc-page .ctc-loc__map>*{position:relative;z-index:1}
.ctc-page .ctc-map{width:100%}
.ctc-page .ctc-map svg{height:auto}
.ctc-page .ctc-compass{position:absolute!important;right:2%;bottom:4%;width:74px;height:74px;color:var(--d)}
.ctc-page .ctc-loc__list{grid-area:list;position:relative;overflow:hidden;background:#fff;border-radius:18px;padding:8px 24px 0;box-shadow:0 16px 40px -20px rgba(9,28,42,.3)}
.ctc-page .ctc-loc__list::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:linear-gradient(90deg,var(--t),var(--c),var(--gr),var(--g),var(--d))}
.ctc-page .ctc-loc__list ul{display:grid;grid-template-columns:minmax(0,1fr);column-gap:30px}
.ctc-page .ctc-loc__list li{display:flex;align-items:flex-start;gap:14px;padding:15px 0}
.ctc-page .ctc-loc__list li+li{border-top:1px solid var(--line)}
.ctc-page .ctc-loc__list li>span{flex:none;width:40px;height:40px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:var(--ct);color:var(--cc)}
.ctc-page .ctc-loc__list li>span svg{width:22px;height:22px}
.ctc-page .ctc-loc__list b{display:block;font:700 16px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-loc__list li div span{display:block;font-size:15px;line-height:1.4;color:var(--ink);margin-top:2px}
.ctc-page .ctc-loc__note{display:flex;align-items:center;gap:12px;margin:4px -24px 0!important;padding:14px 24px;background:var(--sea);font-size:15px;line-height:1.4;color:var(--n)}
.ctc-page .ctc-loc__note svg{flex:none;width:24px;height:24px;color:var(--t)}
/* ---- 26 cta */
.ctc-page .ctc-cta{position:relative;overflow:hidden;background:var(--d) linear-gradient(120deg,#0E4A60,#0C4154 55%,#09364A);color:#fff}
.ctc-page .ctc-cta__main{position:relative;overflow:hidden}
.ctc-page .ctc-cta__bg{position:absolute!important;right:0;top:0;bottom:0;width:56%;border-radius:0!important;aspect-ratio:auto!important;-webkit-mask-image:linear-gradient(90deg,transparent,#000 26%);mask-image:linear-gradient(90deg,transparent,#000 26%)}
.ctc-page .ctc-cta .ctc-wrap{padding-top:60px;padding-bottom:34px}
.ctc-page .ctc-cta__copy{display:flex;flex-direction:column}
.ctc-page .ctc-cta .ctc-eyebrow{color:#CFE4EA}
.ctc-page .ctc-cta .ctc-h2{color:#fff!important;font-size:clamp(30px,3.9cqw,48px)!important}
.ctc-page .ctc-cta .ctc-intro{font-size:clamp(17px,1.7cqw,19px);color:rgba(255,255,255,.94)}
.ctc-page .ctc-cta .ctc-btns{margin-top:28px}
.ctc-page .ctc-pts{position:relative;z-index:1;background:#08303F}
.ctc-page .ctc-pts>div{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;padding-top:20px!important;padding-bottom:20px!important}
.ctc-page .ctc-pt{display:flex;align-items:center;gap:14px}
.ctc-page .ctc-pt>svg{flex:none;width:34px;height:34px;color:var(--g)}
.ctc-page .ctc-pt b{display:block;font:700 16px/1.3 var(--bf);color:#fff}
.ctc-page .ctc-pt span{display:block;font-size:14px;line-height:1.35;color:rgba(255,255,255,.88);margin-top:2px}
/* ---- 28 enquire */
.ctc-page .ctc-enq{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-fcard{background:#fff;border-radius:14px;padding:28px;min-width:0;box-shadow:0 8px 28px rgba(9,28,42,.08)}
.ctc-page .ctc-fcard>h3{font-size:22px!important;margin-top:8px!important}
.ctc-page .ctc-fcard>p{font-size:15px;color:var(--mut);margin:4px 0 18px}
.ctc-page .ctc-fcard>p.ctc-priv{font-size:14px;margin:12px 0 0}
.ctc-page .ctc-fcard>p.ctc-eyebrow{font-size:12.5px;margin:0}
.ctc-page .ctc-priv a{color:var(--t);text-decoration:underline}
.ctc-page .ctc-aside{display:flex;flex-direction:column;gap:16px;min-width:0}
/* side cards (Tweaks 2): white like the form card, the page's 4 px colour bar, solid rounded icon tiles, dividers */
.ctc-page .ctc-side{position:relative;overflow:hidden;border-radius:14px;padding:26px 24px 22px;background:#fff;box-shadow:0 8px 28px rgba(9,28,42,.08)}
.ctc-page .ctc-side::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--cc)}
.ctc-page .ctc-side--b{flex:1;display:flex;flex-direction:column}
.ctc-page .ctc-side>.ctc-eyebrow{font-size:12.5px}
.ctc-page .ctc-side>h3{font-size:19px!important;margin:0!important}
.ctc-page .ctc-side>p{font-size:15px;line-height:1.45;color:var(--ink);margin:6px 0 0}
.ctc-page .ctc-promise{display:grid;margin-top:8px}
.ctc-page .ctc-promise li{display:flex;align-items:flex-start;gap:14px;padding:14px 0}
.ctc-page .ctc-promise li+li{border-top:1px solid var(--line)}
.ctc-page .ctc-promise li .ctc-ic{width:46px;height:46px;border-radius:12px}
.ctc-page .ctc-promise h4{font:700 16.5px/1.3 var(--bf)!important;color:var(--n)!important;margin:2px 0 0!important}
.ctc-page .ctc-promise li p{font-size:15px;line-height:1.4;color:var(--ink);margin:2px 0 0}
.ctc-page .ctc-brief{display:grid;gap:10px;margin-top:14px}
.ctc-page .ctc-brief li{display:flex;align-items:flex-start;gap:12px;padding:10px 12px;border-radius:10px;background:var(--ct);font:500 15px/1.4 var(--bf);color:var(--n)}
.ctc-page .ctc-brief li>span{flex:none;width:24px;height:24px;border-radius:7px;display:flex;align-items:center;justify-content:center;background:var(--cc);color:#fff}
.ctc-page .ctc-brief li>span svg{width:15px;height:15px}
.ctc-page .ctc-ways{display:grid;gap:10px;margin-top:auto;padding-top:20px}
.ctc-page .ctc-ways>h3{display:flex;align-items:center;gap:10px;font-size:16px!important;margin:0!important;padding-top:18px;border-top:1px solid var(--line)}
.ctc-page .ctc-ways a{display:flex;align-items:center;gap:12px;padding:9px 12px;border:1px solid var(--line);border-radius:12px;background:#fff;color:var(--n);font:600 15.5px/1.3 var(--bf);overflow-wrap:anywhere;transition:border-color .2s,background .2s}
.ctc-page .ctc-ways a svg{flex:none;width:34px;height:34px;padding:7px;border-radius:10px;background:var(--t);color:#fff}
.ctc-page .ctc-ways a:hover{border-color:var(--t);background:var(--sea)}
.ctc-page .ctc-form{container:ctcf/inline-size}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:16px;margin:0!important;padding:0!important;background:none!important;border:0!important;font-family:var(--bf)}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>*{grid-column:1/-1;order:9}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>.forminator-row{margin:0 0 14px!important}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>.forminator-row>.forminator-col{padding:0!important;min-width:0}
.ctc-page .ctc-form .forminator-ui .forminator-row:has(#name-1),.ctc-page .ctc-form .forminator-ui .forminator-row:has(#email-1),.ctc-page .ctc-form .forminator-ui .forminator-row:has(#number-1){display:contents!important}
.ctc-page .ctc-form .forminator-ui .forminator-response-message{order:0}
.ctc-page .ctc-form .forminator-ui #name-1,.ctc-page .ctc-form .forminator-ui #email-1,.ctc-page .ctc-form .forminator-ui #phone-1,.ctc-page .ctc-form .forminator-ui #number-1,.ctc-page .ctc-form .forminator-ui #text-1{grid-column:auto;min-width:0;padding:0!important;margin:0 0 14px!important;width:auto!important;max-width:none!important;flex:none!important}
.ctc-page .ctc-form .forminator-ui #name-1{order:1}
.ctc-page .ctc-form .forminator-ui #email-1{order:2}
.ctc-page .ctc-form .forminator-ui #phone-1{order:3}
.ctc-page .ctc-form .forminator-ui #number-1{order:4}
.ctc-page .ctc-form .forminator-ui #text-1{order:5;grid-column:1/-1}
.ctc-page .ctc-form .forminator-ui .forminator-label{display:block!important;font:600 14px/1.3 var(--bf)!important;color:var(--n)!important;margin:0 0 6px!important}
.ctc-page .ctc-form .forminator-ui .forminator-required{color:var(--c)!important}
.ctc-page .ctc-form .forminator-ui input.forminator-input,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:auto!important;min-height:46px;border:1px solid #CBD7DA!important;border-radius:6px!important;padding:11px 14px!important;font:400 15px/1.4 var(--bf)!important;color:var(--ink)!important;background:#fff!important;box-shadow:none!important}
.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{min-height:110px!important;resize:vertical}
.ctc-page .ctc-form .forminator-ui input.forminator-input:focus,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--t)!important;box-shadow:0 0 0 3px rgba(1,125,143,.15)!important;outline:0!important}
.ctc-page .ctc-form .forminator-ui .iti{display:block!important;width:100%!important}
.ctc-page .ctc-form .forminator-ui .iti input.forminator-input{padding-left:92px!important}
.ctc-page .ctc-form .forminator-ui .forminator-checkbox-box{border-color:var(--t)!important}
.ctc-page .ctc-form .forminator-ui .forminator-description:has(>span[data-limit]:only-child),.ctc-page .ctc-form .forminator-ui .forminator-description>span[data-limit]{display:none!important}
.ctc-page .ctc-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:13px!important;color:#B23A1F!important}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit{display:inline-flex!important;align-items:center;justify-content:center;gap:10px;width:100%;min-height:50px;height:auto!important;padding:10px 32px!important;border:0!important;border-radius:8px!important;background:var(--c)!important;color:#fff!important;font:600 16px/1.2 var(--bf)!important;text-transform:none!important;box-shadow:none!important;cursor:pointer}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit::after{content:"\2192";font-size:18px;line-height:1}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit:hover{background:var(--ch)!important}
.ctc-page .ctc-form .forminator-module-edit-link{display:none!important}
.ctc-page .ctc-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container ctcf (max-width:419px){.ctc-page .ctc-form .forminator-ui.forminator-custom-form{grid-template-columns:minmax(0,1fr)}}
@container ctcf (max-width:303px){.ctc-page .ctc-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:244px!important;height:63px!important;overflow:visible!important}}
/* ---- wider pages */
@container ctc (min-width:560px){
.ctc-page .ctc-g2,.ctc-page .ctc-g3,.ctc-page .ctc-mods,.ctc-page .ctc-prices,.ctc-page .ctc-g5,.ctc-page .ctc-opts{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-g5>:last-child:nth-child(odd){grid-column:1/-1}
.ctc-page .ctc-feat,.ctc-page .ctc-crsg,.ctc-page .ctc-gl__row{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-gl__row--3>:last-child{grid-column:1/-1}
.ctc-page .ctc-loc__list ul{grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:column;grid-template-rows:repeat(3,auto);background:linear-gradient(var(--line),var(--line)) 50% 15px/1px calc(100% - 30px) no-repeat}
.ctc-page .ctc-loc__list li:nth-child(4){border-top:0}
.ctc-page .ctc-opts{column-gap:28px}
.ctc-page .ctc-opt:nth-child(2){border-top:0}
.ctc-page .ctc-facts{grid-template-columns:repeat(2,minmax(0,1fr));column-gap:24px}
}
@container ctc (min-width:640px){
.ctc-page .ctc-hero .ctc-btns,.ctc-page .ctc-cta .ctc-btns{flex-wrap:nowrap}
}
@container ctc (min-width:700px){
.ctc-page .ctc-pq{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-aud{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-aud>.ctc-img{grid-column:1/-1;aspect-ratio:5/2}
.ctc-page .ctc-faqs{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-pts>div{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-pt+.ctc-pt{padding-left:18px;border-left:1px solid rgba(255,255,255,.3)}
.ctc-page .ctc-mods{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-mods>:last-child{grid-column:2}
.ctc-page .ctc-module{flex-direction:column;justify-content:flex-start;text-align:center;gap:12px;padding:20px 12px 22px}
.ctc-page .ctc-module small{position:absolute;left:12px;top:12px}
.ctc-page .ctc-module .ctc-ic{width:62px;height:62px}
.ctc-page .ctc-cta__copy{max-width:calc(52cqw - var(--gut))}
.ctc-page .ctc-cta__bg{width:44%}
.ctc-page .ctc-pre .ctc-card,.ctc-page .ctc-g3 .ctc-card{flex-direction:column;align-items:flex-start;gap:14px}
.ctc-page .ctc-g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-opts{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-opt:nth-child(3){border-top:0}
.ctc-page .ctc-fw,.ctc-page .ctc-steps{grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.ctc-page .ctc-fw .ctc-card,.ctc-page .ctc-step .ctc-card{flex-direction:column;text-align:center;gap:12px;padding:20px 10px}
.ctc-page .ctc-fw .ctc-card p,.ctc-page .ctc-step .ctc-card p{font-size:14px}
.ctc-page .ctc-fw li:not(:last-child)::before{content:"";position:absolute;z-index:2;left:calc(50% + 44px);width:calc(100% - 88px + 12px);top:55px;height:2px;background:var(--g)}
}
@container ctc (max-width:699px){.ctc-page .ctc-cta__bg{display:none}}
@container ctc (min-width:860px){
.ctc-page .ctc-flow{grid-template-columns:minmax(0,1fr) 30px minmax(0,1fr) 30px minmax(0,1fr);gap:6px;padding:18px}
.ctc-page .ctc-farr span{transform:none}
}
@container ctc (min-width:900px){
.ctc-page .ctc-hand{display:block}
.ctc-page .ctc-hero__grid{grid-template-columns:minmax(620px,55%) minmax(0,1fr);align-items:stretch}
.ctc-page .ctc-hero__copy{padding:52px 24px 36px max(var(--gut),calc((100cqw - 1180px)/2));display:flex;flex-direction:column;justify-content:center}
.ctc-page .ctc-hero__photo .ctc-img{position:absolute;inset:0;aspect-ratio:auto;-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.06) 7%,rgba(0,0,0,.22) 15%,rgba(0,0,0,.5) 25%,rgba(0,0,0,.8) 35%,#000 46%);mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.06) 7%,rgba(0,0,0,.22) 15%,rgba(0,0,0,.5) 25%,rgba(0,0,0,.8) 35%,#000 46%)}
.ctc-page .ctc-hero .ctc-btn{padding:10px 16px;font-size:15px!important;white-space:nowrap}
.ctc-page .ctc-facts{grid-template-columns:repeat(4,minmax(0,1fr));column-gap:0}
.ctc-page .ctc-fact{padding:8px 18px}
.ctc-page .ctc-fact:first-child{padding-left:0}
.ctc-page .ctc-fact+.ctc-fact{border-left:1px solid rgba(255,255,255,.22)}
.ctc-page .ctc-s-why .ctc-split{grid-template-columns:42fr 58fr;gap:34px;align-items:center}
.ctc-page .ctc-s-why .ctc-top{margin:0}
.ctc-page .ctc-s-why .ctc-card{flex-direction:column;align-items:flex-start;gap:14px;padding:22px}
.ctc-page .ctc-split--l{grid-template-columns:34fr 66fr}
.ctc-page .ctc-split--r{grid-template-columns:64fr 36fr}
.ctc-page .ctc-split--l>.ctc-img,.ctc-page .ctc-split--r>.ctc-img{aspect-ratio:auto;height:100%;min-height:100%}
.ctc-page .ctc-split--r>.ctc-img{order:2}
.ctc-page .ctc-mods{grid-template-columns:repeat(5,minmax(0,1fr))}
.ctc-page .ctc-mods>:last-child{grid-column:auto}
.ctc-page .ctc-prices{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-days{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-cta__copy{max-width:calc(48cqw - max(var(--gut),(100cqw - 1180px)/2))}
.ctc-page .ctc-cta__bg{width:50%}
.ctc-page .ctc-enq{grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);align-items:stretch}
.ctc-page .ctc-gl__row--4{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-gl__row--3{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-gl__row--3>:last-child{grid-column:auto}
.ctc-page .ctc-gl__in{padding:26px 30px}
.ctc-page .ctc-aphead{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);align-items:center;gap:36px}
.ctc-page .ctc-feat4{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-crsg{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-revs{grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:auto 1fr auto;row-gap:0}
.ctc-page .ctc-review{grid-row:span 3;grid-template-rows:subgrid}
.ctc-page .ctc-loc{grid-template-columns:44fr 56fr;grid-template-areas:"map head" "map list";gap:26px 44px;align-items:center}
.ctc-page .ctc-loc>.ctc-top{align-self:end}
.ctc-page .ctc-loc__list{align-self:start}
.ctc-page .ctc-g3x .ctc-card{flex-direction:row;align-items:flex-start;gap:18px}
}
@container ctc (min-width:1000px){
.ctc-page .ctc-proc{grid-template-columns:repeat(5,minmax(0,1fr));gap:26px 36px;max-width:none}
.ctc-page .ctc-proc .ctc-fc{display:flex;flex-direction:column;align-items:center;text-align:center;padding:24px 16px 20px}
.ctc-page .ctc-proc .ctc-fc__ic{margin-bottom:6px}
.ctc-page .ctc-proc__arr{left:100%;top:50%;width:36px;transform:translateY(-50%)}
.ctc-page .ctc-proc>li::after{content:"";position:absolute;left:50%;top:calc(100% + 16px);width:16px;height:16px;margin-left:-8px;border-radius:50%;background:#fff;border:4px solid var(--cc);box-sizing:border-box}
.ctc-page .ctc-proc::after{content:"";grid-column:1/-1;height:20px;margin-top:-12px;background:linear-gradient(90deg,var(--t) 0 20%,var(--c) 20% 40%,var(--gr) 40% 60%,var(--g) 60% 80%,var(--d) 80%);clip-path:polygon(0 6px,calc(100% - 20px) 6px,calc(100% - 20px) 0,100% 10px,calc(100% - 20px) 20px,calc(100% - 20px) 14px,0 14px)}
}
@container ctc (min-width:1060px){
.ctc-page .ctc-aud{grid-template-columns:31fr 35fr 34fr}
.ctc-page .ctc-aud>.ctc-img{grid-column:auto;aspect-ratio:auto;height:100%}
.ctc-page .ctc-fw .ctc-card,.ctc-page .ctc-step .ctc-card{padding:24px 16px}
.ctc-page .ctc-fw .ctc-card p,.ctc-page .ctc-step .ctc-card p{font-size:15px}
.ctc-page .ctc-g5{grid-template-columns:repeat(6,minmax(0,1fr))}
.ctc-page .ctc-g5>*{grid-column:span 2}
.ctc-page .ctc-g5>:nth-child(n+4),.ctc-page .ctc-g5>:last-child:nth-child(odd){grid-column:span 3}
}
/* ---- phones */
.ctc-page .ctc-lowhide{display:block}
@media (max-width:767px){.ctc-page .ctc-lowhide,.ctc-page .ctc-hero__photo{display:none!important}}
@container ctc (max-width:767px){
.ctc-page .ctc-section{--pad:36px;padding:36px 0}
.ctc-page .ctc-wrap,.ctc-page .ctc-hero__copy{padding-left:20px;padding-right:20px}
.ctc-page .ctc-hero__copy{padding-top:36px;padding-bottom:36px}
.ctc-page .ctc-cta .ctc-wrap{padding-top:40px;padding-bottom:28px}
.ctc-page .ctc-fcard{padding:22px 16px}
}
@container ctc (max-width:559px){
.ctc-page .ctc-btns .ctc-btn{width:100%}
.ctc-page .ctc-band .ctc-btns,.ctc-page .ctc-band .ctc-band__t,.ctc-page .ctc-disc .ctc-btns,.ctc-page .ctc-disc .ctc-band__t{flex:1 1 100%}
.ctc-page .ctc-card{padding:16px;gap:14px}
.ctc-page .ctc-review{padding:20px}
.ctc-page .ctc-ic{width:52px;height:52px}
.ctc-page .ctc-flow{padding:12px}
.ctc-page .ctc-day{padding:8px}
.ctc-page .ctc-day__b h3{font-size:22px!important}
.ctc-page .ctc-row{grid-template-columns:100px minmax(0,1fr)}
.ctc-page .ctc-row time{padding-left:8px;font-size:13px}
.ctc-page .ctc-row>time+div{gap:10px;padding-left:10px}
.ctc-page .ctc-faq__a{padding-left:20px}
}
@media (prefers-reduced-motion:reduce){.ctc-page .ctc-hover,.ctc-page .ctc-btn{transition:none}.ctc-page .ctc-btn:hover{transform:none}}
"""

H = []
BTN_E, BTN_H = F["hero"]["buttons"]["enquire"], F["hero"]["buttons"]["hub"]
SOLID = lambda i, cols=3: "ctc-tile--solid" if (i + i // cols) % 2 == 0 else ""

# ---------------------------------------------------------------- 1 hero
h = F["hero"]
H.append(f'''<section id="ctc-hero" class="ctc-hero"><div class="ctc-hero__grid"><div class="ctc-hero__copy">
<p class="ctc-eyebrow ctc-tag"><span class="ctc-tag__ic">{I("cap")}</span>{h["label"]}<span class="ctc-tag__bar"></span></p><h1>{E(c["course"])} Training Course <span>in {COUNTRY}</span></h1>
<p class="ctc-hero__sub">{E(c["hero"]["subtitle"])}</p><p class="ctc-hero__lead">{E(c["hero"]["description"])}</p>
<div class="ctc-btns">{btn("#ctc-enquire", BTN_E)}{btn(HUB, BTN_H, "out", False)}</div></div>
<div class="ctc-hero__photo">{photo("IMG-01", hero=True, pos="60% 20%")}</div></div>
<div class="ctc-factsbar"><div class="ctc-wrap ctc-facts">{"".join(f'<div class="ctc-fact {rot(i)}"><span>{I(n)}</span><div><b>{R(x["title"])}</b><span>{R(x["line"])}</span></div></div>' for i, (n, x) in enumerate(zip(["cal", "users", "target", "pin"], h["facts"])))}</div></div>
</section>''')

# ---------------------------------------------------------------- 2 glance
g = c["glance"]
hf = F["hero"]["facts"]
gl4 = [("cal", "Duration", R(hf[0]["title"])), ("layers", "Curriculum", f'{len(c["curriculum"]["modules"])} modules'), ("users", "Class size", R(hf[1]["title"])), ("monitor", "Delivery", R(hf[0]["line"]))]
gl3 = [("target", F["glance"]["fact_names"][0], g["facts"]["focus"]), ("network", F["glance"]["fact_names"][1], g["facts"]["designed_for"]), ("chart", F["glance"]["fact_names"][2], g["facts"]["outcomes"])]
def gi(i, n, k, t): return f'<li class="ctc-gi {rot(i)}"><span class="ctc-gi__ic">{I(n)}</span><div><small>{k}</small><b>{E(t)}</b></div></li>'
sec("glance", "ctc-cream bg-dots pk-t", f'''{head(F["glance"]["label"], E(g["heading"]), E(g["intro"]))}
<div class="ctc-gl ctc-lift"><div class="ctc-gl__in"><p class="ctc-gl__k">In short</p><p class="ctc-gl__a">{E(g["answer"])}</p></div>
<ul class="ctc-gl__row ctc-gl__row--4">{"".join(gi(i, *x) for i, x in enumerate(gl4))}</ul><ul class="ctc-gl__row ctc-gl__row--3">{"".join(gi(i + 4, *x) for i, x in enumerate(gl3))}</ul></div>''')

# ---------------------------------------------------------------- 3 why
w = c["why"]
sec("why", "ctc-white bg-stripes pk-g", f'''<div class="ctc-split">{head("Why it matters in " + COUNTRY, E(w["heading"]), '</p><p class="ctc-intro">'.join(E(t) for t in w["intro"].split(chr(10))))}
<div class="ctc-grid2 ctc-g2">{"".join(card(p["icon"], E(p["title"]), E(p["line"]), i, "ctc-pre") for i, p in enumerate(w["points"]))}</div></div>''')

# ---------------------------------------------------------------- 4 challenges → skills → outcomes
ch = c["challenges"]
def fcol(col, icon, title, items, icons_):
    return (f'<div class="ctc-ccol c-{col}"><h3>{I(icon)}{title}</h3><ul>' + "".join(f"<li><span>{I(i)}</span>{E(t)}</li>" for t, i in zip(items, icons_)) + "</ul></div>")
fa = f'<div class="ctc-farr" aria-hidden="true"><span>{I("arrow")}</span></div>'
sec("challenges", "ctc-sea bg-grid pk-t", f'''{head("Workplace challenges", E(ch["heading"]), E(ch["intro"]))}
<div class="ctc-flow">{fcol("t", "question", "Common workplace challenge", ch["challenges"], ["users", "chat", "refresh", "laptop", "bulb"])}{fa}{fcol("gr", "gear", "How this course helps", ch["skills"], ["chat", "brain", "layers", "arrows", "laptop", "spark"])}{fa}{fcol("g", "chart", "Business improvement", ch["outcomes"], ["users", "target", "refresh", "chart", "star"])}</div>''')

# ---------------------------------------------------------------- 5 outcomes (solid and pale tiles, checkered)
o = c["outcomes"]
sec("outcomes", "ctc-cream bg-rings at-bl pk-g", f'''{head("Learning outcomes", E(o["heading"]), E(o["intro"]), hand("Skills for", "a brighter tomorrow"))}
<div class="ctc-grid2 ctc-g3 ctc-g3x">{"".join(card(x["icon"], E(x["title"]), E(x["line"]), i, "ctc-tile " + SOLID(i)) for i, x in enumerate(o["items"]))}</div>''')

# ---------------------------------------------------------------- 6 apply
a = c["apply"]
sec("apply", "ctc-white bg-dots pk-c off-g", f'''<div class="ctc-aphead">{head("Where skills show up", E(a["heading"]), E(a["intro"]))}{photo("IMG-02", pos="40% 30%")}</div>
<ul class="ctc-feat ctc-feat4">{"".join(feat(x["icon"], E(x["label"]), E(x["line"]), i) for i, x in enumerate(a["areas"]))}</ul>''')

# ---------------------------------------------------------------- 7 framework
fw = c["framework"]
sec("framework", "ctc-dark", f'''{head(E(fw["label"]), E(fw["heading"]), E(fw["intro"]))}
<ol class="ctc-fw ctc-lift">{"".join(f'<li class="{rot(i)}"><div class="ctc-card ctc-plain ctc-hover">{ic(n)}<div><h3>{E(b["name"])}</h3><p>{E(b["line"])}</p></div></div></li>' for i, (b, n) in enumerate(zip(fw["blocks"], ["sprout", "brain", "chat", "laptop", "target"])))}</ol>''')

# ---------------------------------------------------------------- 8 curriculum
cu, cb = c["curriculum"], F["curriculum_band"]
MOD_ICONS = ["sprout", "brain", "search", "chat", "users", "arrows", "laptop", "gear", "bulb", "target"]
assert len(cu["modules"]) == 10
MOD_COL = [ROT[i % 5] for i in range(10)]
sec("curriculum", "ctc-cream bg-rings pk-t", f'''{head("Course curriculum", E(cu["heading"]), E(cu["intro"]), hand("From learning", "to action"))}
<ol class="ctc-mods">{"".join(f'<li class="ctc-card ctc-module ctc-hover c-{MOD_COL[i]}" data-module="{E(m)}"><small>{i + 1}</small>{ic(MOD_ICONS[i])}<h3>{E(m)}</h3></li>' for i, m in enumerate(cu["modules"]))}</ol>
{band("cal", cb["heading"], cb["line"], btn("#ctc-agenda", cb["button"]), "d")}''')

# ---------------------------------------------------------------- 9 scenarios
sc = c["scenarios"]
sec("scenarios", "ctc-sea bg-dots at-bl pk-gr off-t", f'''{head("Real workplace scenarios", E(sc["heading"]), E(sc["intro"]))}
<div class="ctc-split ctc-split--l">{photo("IMG-03", pos="50% 30%")}<div class="ctc-grid2 ctc-g2">{"".join(f'<div class="ctc-card ctc-plain ctc-hover ctc-scen {rot(i + 1)}"><span class="ctc-scen__c">{I("pin")}{E(x["city"])}</span><h3>{E(x["title"])}</h3><p>{E(x["line"])}</p><p class="ctc-scen__s">{I("tick")}{E(x["skill"])}</p></div>' for i, x in enumerate(sc["cards"]))}</div></div>''')

# ---------------------------------------------------------------- 10 choose
cho = F["choose"]
sec("choose", "ctc-peach bg-stripes pk-c off-gr", f'''{head("Why choose this course", R(cho["heading"]), R(cho["intro"][0]))}
<div class="ctc-split ctc-split--r">{photo("IMG-04", pos="50% 40%")}<div class="ctc-grid2 ctc-g2">{"".join(card(i, R(x["title"]), R(x["line"]), k, "ctc-stp") for k, (x, i) in enumerate(zip(cho["reasons"], ["pin", "gear", "chart", "star", "users", "handshake"])))}</div></div>''')

# ---------------------------------------------------------------- 11 audience
au = F["audience"]
sec("audience", "ctc-white bg-waves", f'''{head("Who should attend", au["heading"], R(au["intro"]), hand("People, potential,", "progress"))}
<div class="ctc-aud"><div class="ctc-box c-t"><h3>{ic("tick")}Ideal for</h3><ul>{"".join(f"<li>{I(n)}{E(t)}</li>" for t, n in zip(au["ideal_for"], ["network", "person", "star", "cap", "users"]))}</ul></div>
<div class="ctc-box c-c"><h3>{ic("target")}{au["consider_label"]}</h3><ul>{"".join(f"<li>{I(n)}{E(t)}</li>" for t, n in zip(c["audience"]["goals"], ["chat", "layers", "users", "sprout", "arrows"]))}</ul></div>
{photo("IMG-05", pos="50% 20%")}</div>
{band("question", au["band"]["heading"], au["band"]["line"], btn("#ctc-enquire", au["band"]["help"]) + btn(HUB, au["band"]["hub"], "out", False), "g")}''')

# ---------------------------------------------------------------- 12 prereq
pr = F["prereq"]
sec("prereq", "ctc-sea bg-grid pk-d", f'''{head("Prerequisites and experience level", pr["heading"], pr["intro"])}
<div class="ctc-pq">{"".join(f'<div class="ctc-pqc ctc-hover c-{k}"><div class="ctc-pqc__t"><span class="ctc-fc__ic">{I(n)}</span><h3>{x["title"]}</h3></div><b>{big}</b><p>{x["line"]}</p></div>' for x, n, k, big in zip(pr["points"], ["tick", "cap", "users"], ["c", "g", "gr"], PREREQ_BIG))}</div>
<div class="ctc-strip c-t">{ic("gear")}<div><h3>{PREREQ_NOTE[0]}</h3><p>{PREREQ_NOTE[1]}</p></div></div>''')

# ---------------------------------------------------------------- 13 assess
s_ = F["assess"]
sec("assess", "ctc-cream bg-dots pk-c off-c", f'''{head("Assessment and learning diagnostic", s_["heading"], s_["intro"])}
<div class="ctc-split ctc-split--l">{photo("IMG-06", pos="40% 30%")}<ol class="ctc-grid2 ctc-g2">{"".join(f'<li class="ctc-card ctc-plain ctc-stp ctc-hover {rot(i)}">{ic(n)}<div><small>{i + 1:02d}</small><h3>{x["title"]}</h3><p>{x["line"]}</p></div></li>' for i, (x, n) in enumerate(zip(s_["steps"], ["clipboard", "search", "sliders", "chart"])))}</ol></div>''')

# ---------------------------------------------------------------- 14 local
sec("local", "ctc-sea bg-rings at-bl pk-t off-mint", f'''{head("Adapting the programme for " + COUNTRY, LOCAL["heading"], LOCAL["intro"], hand("Real skills,", "real impact"))}
<div class="ctc-split ctc-split--l">{photo("IMG-07", pos="50% 40%")}<div class="ctc-grid2 ctc-g2">{"".join(card(n, t, l, i, "ctc-stp") for i, (n, t, l) in enumerate(LOCAL["points"]))}</div></div>''')

# ---------------------------------------------------------------- 15 custom (banner → the form until the Customized page is published, Q3)
cs = F["custom"]
sec("custom", "ctc-white bg-stripes pk-t", f'''{head("Course customisation", cs["heading"], cs["intro"])}
<div class="ctc-opts">{"".join(f'<div class="ctc-opt {rot(i)}">{ic(n)}<div><h3>{x["title"]}</h3><p>{x["line"]}</p></div></div>' for i, (x, n) in enumerate(zip(cs["options"], ["target", "building", "users", "monitor", "layers", "headset"])))}</div>
{band("sliders", CUSTOM_BAND[0], CUSTOM_BAND[1], btn("#ctc-enquire", CUSTOM_BAND[2]), "c")}''')

# ---------------------------------------------------------------- 16 formats
fm = F["formats"]
sec("formats", "ctc-sea bg-dots at-bl pk-g off-g", f'''{head("Choose your training format", fm["heading"], fm["intro"])}
<div class="ctc-split ctc-split--r">{photo("IMG-08", pos="50% 30%")}<div class="ctc-grid2 ctc-g2">{"".join(f'<div class="ctc-card ctc-fmt ctc-hover {rot(i)}">{ic(n)}<div><h3>{x["title"]}</h3><p>{R(x["line"])}</p></div></div>' for i, (x, n) in enumerate(zip(fm["formats"], ["building", "monitor", "cal", "users"])))}</div></div>''')

# ---------------------------------------------------------------- 17 learn, 27 process: step cards
def steps(items, icons_, num, tiles=False):
    out = []
    for i, x in enumerate(items):
        cls = "ctc-tile " + ("ctc-tile--solid" if i % 2 == 0 else "") if tiles else "ctc-plain"
        out.append(f'<li class="ctc-step {rot(i)}"><div class="ctc-card {cls} ctc-hover">' + (f'<span class="ctc-num">{i + 1}</span>' if num else "")
                   + f'{ic(icons_[i])}<div><h3>{x["title"]}</h3><p>{R(x["line"])}</p></div></div>'
                   + (f'<span class="ctc-sarr" aria-hidden="true">{I("arrow")}</span>' if i < len(items) - 1 and num else "") + "</li>")
    return "".join(out)
le = F["learn"]
sec("learn", "ctc-peach bg-rings pk-c", f'''{head("How participants learn", le["heading"], le["intro"])}
<ol class="ctc-steps">{steps(le["steps"], ["play", "users", "gear", "mirror", "sprout"], False, True)}</ol>
{band("users", LEARN_BAND[0], LEARN_BAND[1], btn("#ctc-enquire", "Tell us about your team"), "t")}''')

# ---------------------------------------------------------------- 18 agenda (sessions = the 10 modules; fixed breaks)
ag = F["agenda"]
def mins(t): return int(t[:2]) * 60 + int(t[3:])
def rows(d):
    out = []
    for x in d["sessions"]:
        m = x.get("module")
        n, k = (MOD_ICONS[m - 1], MOD_COL[m - 1]) if m else ("doc", "t")
        out.append((mins(x["start"]), f'<div class="ctc-row c-{k}" data-session="{E(x["name"])}"><time>{x["start"]} – {x["end"]}</time><div>{I(n)}<div>' + (f"<small>Module {m}</small>" if m else "") + f'<b>{E(x["name"])}</b></div></div></div>'))
    for b in ag["breaks"]:
        lunch = "Lunch" in b["name"]
        out.append((mins(b["start"]), f'<div class="ctc-row ctc-row--brk{" ctc-row--lunch" if lunch else ""}" data-break="{b["name"]}"><time>{b["start"]} – {b["end"]}</time><div>{I("fork" if lunch else "cup")}<b>{b["name"]}</b></div></div>'))
    return "".join(r for _, r in sorted(out))
def day(n, d, col):
    return (f'<div class="ctc-day c-{col}"><div class="ctc-day__b">{ic("cal")}<h3>Day {n}</h3><p>{E(d["title"])}</p></div>'
            f'<div class="ctc-row ctc-row--h"><div>Time</div><div>Session</div></div>{rows(d)}</div>')
assert [x["name"] for d in ("day1", "day2") for x in c["agenda"][d]["sessions"] if "module" in x] == cu["modules"]
sec("agenda", "ctc-sea bg-grid pk-t", f'''{head("Course agenda", ag["heading"], R(ag["intro"]), hand("Practical learning,", "real impact"))}
<div class="ctc-days">{day(1, c["agenda"]["day1"], "d")}{day(2, c["agenda"]["day2"], "gr")}</div>
<div class="ctc-strip c-t">{ic("pin")}<div><h3>Group size and venue</h3><p>{R(ag["group_and_venue"])}</p></div></div>''')

# ---------------------------------------------------------------- 19 resources (coloured icon tiles)
re_ = F["resources"]
sec("resources", "ctc-cream bg-dots pk-gr off-gr", f'''{head("Your learning resources", re_["heading"], re_["intro"])}
<div class="ctc-split ctc-split--r">{photo("IMG-09", pos="50% 30%")}<ul class="ctc-grid2 ctc-g2 ctc-g5">{"".join(feat(n, x["title"], x["line"], i) for i, (x, n) in enumerate(zip(re_["items"], ["book", "clipboard", "laptop", "doc", "cert"])))}</ul></div>''')

# ---------------------------------------------------------------- 20 pricing (DOMAIN.md: SGD, never invented)
p = F["pricing"]
units = ["per session", "per participant", "per participant", "per participant"]
sec("pricing", "ctc-dark", f'''{head("Pricing and investment", p["heading"], p["intro"])}
<div class="ctc-prices ctc-lift">{"".join(f'<div class="ctc-price ctc-hover c-{k}"><div class="ctc-price__h">{ic(n_)}<h3>{n}</h3></div><div class="ctc-price__b"><b>SGD {v}</b><span>{u}</span><p>{l}</p></div></div>' for n, l, v, u, n_, k in zip(p["formats"], p["lines"], PRICES, units, ["cup", "clock", "chart", "cal"], ["t", "gr", "c", "g"]))}</div>
<div class="ctc-disc">{ic("percent")}<div class="ctc-band__t"><h3>Team discounts</h3><p>{p["discounts"]}</p></div><div class="ctc-btns">{btn("#ctc-enquire", "Request a proposal")}</div></div>''')

# ---------------------------------------------------------------- 21 evidence
sec("evidence", "ctc-white bg-stripes at-bl pk-g off-t", f'''{head("Why organisations choose us", EVIDENCE["heading"], EVIDENCE["intro"])}
<div class="ctc-split ctc-split--l">{photo("IMG-10", pos="50% 40%")}<div class="ctc-grid2 ctc-g2">{"".join(card(n, x["title"], x["line"], i, "ctc-plain ctc-stp") for i, (x, n) in enumerate(zip(F["evidence"]["points"], ["star", "gear", "chart", "handshake"])))}</div></div>''')

# ---------------------------------------------------------------- 22 reviews (real, word for word; logo + company, no course, no date)
def review(r, k):
    return (f'<figure class="ctc-review ctc-hover c-{k}"><div class="ctc-review__top"><span class="ctc-review__q">{I("quote")}</span>'
            f'<div class="ctc-review__l"><img src="{UP}{r["logo"]}" alt="{E(r["company"])} logo" loading="lazy" decoding="async"></div></div>'
            f'<blockquote>“{E(r["quote"])}”</blockquote><figcaption><span></span><cite><b>{E(r["company"])}</b></cite></figcaption></figure>')
sec("reviews", "ctc-sea bg-dots pk-c", f'''{head("Client feedback", "What participants tell us", "Feedback from organisations that have trained with Knowles, word for word.", hand("Same people,", "brighter possibilities"))}
<div class="ctc-revs">{"".join(review(r, k) for r, k in zip(c["reviews"]["items"], ["c", "t", "g"]))}</div>
<p class="ctc-revnote">Read more on our {kb.ext(REVIEWS, "client reviews page")}.</p>''')

# ---------------------------------------------------------------- 23 faq (3 course + 7 fixed)
fq = [(x["q"], x["a"]) for x in c["faq"]["course_answers"]] + [(R(x["q"]), R(x["a"])) for x in F["faq_fixed"]]
def faq(n, q, an):
    return (f'<details class="ctc-faq {rot(n - 1)}" name="ctc-faq"><summary><b>{n}</b><span>{E(q)}</span>{I("plus")}</summary><div class="ctc-faq__a"><p>{E(an)}</p></div></details>')
sec("faq", "ctc-cream bg-grid pk-d", f'''{head("Questions and answers", E(c["faq"]["heading"]), E(c["faq"]["intro"]))}
<div class="ctc-faqs"><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5))}</div><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5, 10))}</div></div>''')

# ---------------------------------------------------------------- 24 top 6 categories
co = F["courses"]
def course(i, name, u):
    icon, line = TOP6_LOOK[name]
    return (f'<a class="ctc-crs ctc-hover {rot(i)}" href="{SITE}{u}" target="_blank" rel="noopener"><div class="ctc-crs__art"><em>Course category</em><span class="ctc-crs__bg" aria-hidden="true">{I(icon)}</span></div>'
            f'<div class="ctc-crs__b"><span class="ctc-crs__ic">{I(icon)}</span><h3>{name}</h3><p>{line}</p>'
            f'<span class="ctc-crs__go">View courses{I("arrow")}</span></div></a>')
sec("courses", "ctc-white bg-rings pk-c", f'''{head("Top 6 corporate training courses", co["heading"], R(co["intro"]))}
<div class="ctc-grid2 ctc-crsg">{"".join(course(i, n, u) for i, (n, u) in enumerate(TOP6))}</div>
{band("book", "Looking for something else?", f"Browse every corporate training course we deliver in {COUNTRY}.", btn(HUB, co["button"]), "d")}''')

# ---------------------------------------------------------------- 25 locations (the country's one map, list by district)
COMPASS = ('<svg class="ctc-compass" viewBox="0 0 74 74" aria-hidden="true"><circle cx="37" cy="37" r="30" fill="none" stroke="currentColor" stroke-opacity=".35" stroke-width="1.5"/>'
           '<circle cx="37" cy="37" r="22" fill="none" stroke="currentColor" stroke-opacity=".2" stroke-width="1" stroke-dasharray="2 4"/>'
           '<path d="M37 4 42 32 37 37 32 32Z" fill="#DC694B"/><path d="M37 70 32 42 37 37 42 42Z" fill="currentColor"/>'
           '<path d="M70 37 42 42 37 37 42 32Z" fill="currentColor" fill-opacity=".55"/><path d="M4 37 32 32 37 37 32 42Z" fill="currentColor" fill-opacity=".55"/></svg>')
sec("locations", "ctc-sea bg-stripes at-bl pk-g", f'''<div class="ctc-loc">{head("Nationwide delivery", LOCATIONS["heading"], LOCATIONS["intro"])}
<div class="ctc-loc__map"><div class="ctc-map">{M.svg()}</div>{COMPASS}</div>
<div class="ctc-loc__list"><ul>{"".join(f'<li class="{rot(i)}"><span>{I("pin")}</span><div><b>{r}</b><span>{" · ".join(cs_)}</span></div></li>' for i, (r, cs_) in enumerate(M.regions))}</ul>
<p class="ctc-loc__note">{I("globe")}Not on the list? We also deliver live online, anywhere in {COUNTRY}.</p></div></div>''')

# ---------------------------------------------------------------- 26 cta
ct = c["cta"]
tr = [("users", "Develop your people", E(ct["point_course"])), ("chart", F["cta"]["points_fixed"]["2"], F["cta"]["point2_line"]),
      ("flag", "A brighter Belize", "Capable people help organisations across Belize move forward.")]
H.append(f'''<section id="ctc-cta" class="ctc-cta"><div class="ctc-cta__main">{photo("IMG-11", "ctc-cta__bg", pos="60% 20%")}<div class="ctc-wrap"><div class="ctc-cta__copy"><div class="ctc-head"><p class="ctc-eyebrow">Invest in what matters</p><h2 class="ctc-h2">{E(ct["heading"])}</h2><p class="ctc-intro">{E(ct["intro"])}</p></div>
<div class="ctc-btns">{btn("#ctc-enquire", BTN_E)}{btn(HUB, F["cta"]["button"], "ghost", False)}</div></div></div></div>
<div class="ctc-pts"><div class="ctc-wrap">{"".join(f'<div class="ctc-pt">{I(i)}<div><b>{t}</b><span>{l}</span></div></div>' for i, t, l in tr)}</div></div></section>''')

# ---------------------------------------------------------------- 27 process
po = F["process"]
sec("process", "ctc-white bg-waves", f'''{head("A simple path to impact", po["heading"], po["intro"])}
<ol class="ctc-proc">{"".join(f'<li class="{rot(i)}">' + feat(n, x["title"], R(x["line"]), i, "div") + (f'<span class="ctc-proc__arr" aria-hidden="true">{I("arrow")}</span>' if i < 4 else "") + "</li>" for i, (x, n) in enumerate(zip(po["steps"], ["mail", "clipboard", "users", "board", "chart"])))}</ol>''')

# ---------------------------------------------------------------- 28 enquire (contact panel: email + website only, Q4)
en = F["enquire"]
pts = [("bolt", "Fast response", "We reply within 1 working day.", "c"), ("users", "No obligation", "Your enquiry is obligation-free. Explore the options that suit you.", "t"),
       ("gear", "Tailored solution", "We recommend and customise training for your team's goals.", "g")]
BRIEF = ("Helpful to include", "A few details help us shape the right proposal for you.",
         ["Your team size and roles", "The skills or challenges to focus on", "Onsite, at a venue or live online", "Your ideal dates or timeframe"])
sec("enquire", "ctc-cream bg-rings pk-g", f'''{head("Get in touch", en["heading"], R(en["intro"]))}
<div class="ctc-enq"><div class="ctc-fcard"><p class="ctc-eyebrow">Enquiry form</p><h3>Tell us your training requirements.</h3><p>We reply within one working day.</p>
<div class="ctc-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ctc-priv">We use your details only to respond to this enquiry. See our {kb.ext(SITE + "/privacy-policy/", "privacy policy")}.</p></div>
<div class="ctc-aside"><div class="ctc-side c-t"><p class="ctc-eyebrow">A trusted training partner</p>
<ul class="ctc-promise">{"".join(f'<li class="c-{k}">{ic(i)}<div><h4>{ttl}</h4><p>{l}</p></div></li>' for i, ttl, l, k in pts)}</ul></div>
<div class="ctc-side ctc-side--b c-c"><h3>{BRIEF[0]}</h3><p>{BRIEF[1]}</p><ul class="ctc-brief">{"".join(f"<li><span>{I('tick')}</span>{t}</li>" for t in BRIEF[2])}</ul>
<div class="ctc-ways"><h3>Contact us</h3><a href="mailto:contact@knowlesti.sg">{I("mail")}contact@knowlesti.sg</a>{kb.ext(SITE + "/", I("globe") + S.field("footer domain link text"))}</div></div></div></div>''')

# ---------------------------------------------------------------- footer (shared/rules/footer.md): category links = pages or hub tabs with content
CATS = [("Leadership Training", SITE + "/leadership-training-courses-in-belize/"),
        ("Communication Skills", SITE + "/interpersonal-communication-skills-training-courses-workshops-in-belize/"),
        ("Customer Service", HUB + S.tab("Customer Service")), ("Soft Skills", HUB + S.tab("Career Skills")),
        ("Problem Solving", HUB + S.tab("Problem Solving & Decision Making")), ("Teamwork and Collaboration", HUB + S.tab("Teamwork and Collaboration")),
        ("Personal Development", HUB + S.tab("Personal Development")), ("Conflict Resolution", HUB + S.tab("Conflict Resolution and Mediation"))]
H.append(ks.site_footer(X, S, CATS))

_at = [i for i, x in enumerate(H) if "ctc-hand" in x]   # U21: 2 or 3 sections without a handwritten line between two that have one
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"handwritten lines in sections {[i + 1 for i in _at]}"
assert [i + 1 for i in _at] == [5, 8, 11, 14, 18, 22], [i + 1 for i in _at]   # none in the hero (user, Tweaks 1) or the CTA (Tweaks 2)
H = [re.sub(r">[^<]*", lambda m: m.group(0).replace("'", "’"), x) for x in H]   # typographic apostrophes in text only
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Figtree:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')
CSS = (ks.base_css(X, D["VARS"], ROT, ("Inter", "Figtree")) + CSS
       + ks.map_css(X, ROT, style=M.page.get("style")) + ks.footer_css(X, "var(--t)"))
n = ks.write_page(OUT, X, re.sub(r"\n+", "\n", CSS), H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
