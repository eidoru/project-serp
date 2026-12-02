#!/usr/bin/env python3
"""Nigeria · Leadership mother page ("Leadership Training Courses in Nigeria"), Stage 2 builder (2026-12-02).

  python3 -I countries/Nigeria/motherpages-leadership/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/nigeria-motherpages-leadership.html: the first save of the draft only)

Elementor site (products/motherpages-leadership/LEADERSHIP-PAGE.md → Saving on an Elementor site): the output is three
parts joined by marker comments, one per Elementor widget, as the Nigeria Customized page 8417:
  HTML widget (fonts, <style>, §1–§20) · <!--kti:el:shortcode--> · shortcode widget (the enquiry, [forminator_form]) ·
  <!--kti:el:html--> · HTML widget (§21 CTA + the script).
kti.elCreate / kti.elPut (shared/tools/kti-browser.js) split the file at the markers; the joined text is the page's
`content` (what Yoast reads). Each part has its own `.ml-page` wrapper (a widget cannot hold half an element); the first
carries data-site-footer: the site's Elementor footer is the global KTI footer, so the page builds none (check-page.py).
Words: section-map.md (approved 2026-12-02, defaults) · courses: course-catalogue.md (read here, never copied) · palette:
DESIGN.md → Build values · site facts: ../DOMAIN.md. Base CSS and helpers: shared/tools/kti_starter.py.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
import kti_build as kb
import kti_starter as ks

S = kb.site(HERE)
D = kb.design(HERE)
X = "ml"
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
FORM_ID = S.number("enquiry form id")
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"   # the source of the 3 reviews (section-map Q3)
CITIES = [c.strip() for c in re.sub(r"\(\d+\).*", "", S.field("cities")).split(":", 1)[1].split(",")]
ext = kb.ext

# ---------------------------------------------------------------- courses (course-catalogue.md: the only source)
AREAS, COURSES = [], {}
_cat = open(os.path.join(HERE, "course-catalogue.md"), encoding="utf-8").read()
for blk in re.split(r"^## ", _cat, flags=re.M)[1:]:
    head, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head)
    if not m:
        continue
    desc = next(l for l in lines if l.strip() and not l.startswith("|"))
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    cs = [dict(name=r[0], level=r[1], url=SITE + r[2].strip("`"), line=r[3]) for r in rows]
    assert len(cs) == int(m.group(2)), f"{head}: {len(cs)} rows"
    AREAS.append(dict(name=m.group(1), line=desc.strip(), courses=cs))
    for c in cs:
        COURSES[c["name"]] = c
N = len(COURSES)
assert N == 44, N

def short(line):
    """The catalogue's line without its "… in this essential course." tail (our copy, so it may be shortened)."""
    s = re.sub(r"\s+(?:in|with) (?:this|our) [^.]*?course\.$", ".", line)
    return s

def C(name):
    return COURSES[name]

# ---------------------------------------------------------------- photos (section-map.md → Photos; stand-ins, DOMAIN.md)
PHOTOS = {"IMG-01": ("2026/10/customized-corporate-training-nigeria-hero.webp", 8442, 1915, 821, ""),
          "IMG-02": ("2026/10/customized-corporate-training-nigeria-skills-practice.webp", 8446, 1586, 992, ""),
          "IMG-03": ("2026/10/customized-corporate-training-nigeria-workshop.webp", 8448, 1448, 1086, ""),
          "IMG-04": ("2026/10/21st-century-skills-nigeria-assessment.webp", 8494, 1536, 1024, ""),
          "IMG-05": ("2026/10/customized-corporate-training-nigeria-three-ways.webp", 8447, 1672, 941, ""),
          "IMG-06": ("2026/10/21st-century-skills-nigeria-abuja-business-district.webp", 8501, 1190, 1322, ""),   # §21 CTA band (2026-12-02)
          "IMG-07": ("2026/10/21st-century-skills-nigeria-hero.webp", 8490, 1672, 941, "")}                       # enquiry side (2026-12-02)
SKY = ("2026/10/21st-century-skills-nigeria-evidence-bg.webp", 8500, 1916, 821)     # BG-01, the skyline backdrop
# client logos in this site's Media Library (organisations on knowlesti.sg's reviews page): the logo strip under §16
STRIP = [("2026/10/frieslandcampina-logo.webp", 200, 150, "FrieslandCampina Development Centre AMEA Pte Ltd"),
         ("2026/10/itol-asia-logo.webp", 200, 150, "ITOL ASIA"), ("2026/10/nanyang-polytechnic-logo.webp", 200, 150, "Nanyang Polytechnic"),
         ("2026/10/alexandra-hospital-logo.webp", 200, 150, "Alexandra Hospital"), ("2026/10/singapore-police-force-logo.webp", 200, 150, "Singapore Police Force"),
         ("2026/10/gammon-construction-logo.webp", 200, 150, "Gammon Construction"), ("2026/10/sim-group-logo.webp", 200, 96, "SIM Group"),
         ("2026/10/global-psa-logo.webp", 168, 81, "Global PSA")]
PHONE = None   # the Nigerian number for the enquiry panel (user, 2026-12-02): not on record yet; the line appears once it is set
LOGOS = {"FrieslandCampina": ("2026/10/frieslandcampina-logo.webp", 200, 150),
         "ITOL": ("2026/10/itol-asia-logo.webp", 200, 150),
         "NYP": ("2026/10/nanyang-polytechnic-logo.webp", 200, 150)}

def photo(slot, pos="center", hero=False):
    return ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)

def sky(cls=""):
    """BG-01: the Lagos skyline, faint, behind a section's heading row or the CTA (U24); not downloaded on phones."""
    src, mid, w, h = SKY
    return (f'<figure class="ml-sky {cls}" data-img="BG-01" aria-hidden="true"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{src}" alt="" data-standin="{mid}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture></figure>')

# ---------------------------------------------------------------- icons (24×24; solid glyphs in tinted circles, as the mock-ups)
_L = 'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
 "people": '<circle cx="12" cy="7.3" r="3.3"/><circle cx="5.3" cy="9" r="2.5"/><circle cx="18.7" cy="9" r="2.5"/><path d="M6.3 20.5c0-3.7 2.6-6.4 5.7-6.4s5.7 2.7 5.7 6.4z"/><path d="M1.2 19.3c0-2.9 1.9-5 4.2-5 1 0 1.8.3 2.4.8-1.4 1.3-2.1 3-2.3 4.2zM22.8 19.3c0-2.9-1.9-5-4.2-5-1 0-1.8.3-2.4.8 1.4 1.3 2.1 3 2.3 4.2z"/>',
 "person": '<circle cx="12" cy="7.8" r="4.3"/><path d="M3.8 21.2c0-4.6 3.7-7.8 8.2-7.8s8.2 3.2 8.2 7.8z"/>',
 "bars": '<rect x="3.5" y="13" width="4.4" height="8.5" rx="1.1"/><rect x="9.8" y="8" width="4.4" height="13.5" rx="1.1"/><rect x="16.1" y="2.5" width="4.4" height="19" rx="1.1"/>',
 "chat": '<path d="M4.5 3.5h15a2.5 2.5 0 0 1 2.5 2.5v9.5a2.5 2.5 0 0 1-2.5 2.5H11l-5.2 4v-4H4.5A2.5 2.5 0 0 1 2 15.5V6a2.5 2.5 0 0 1 2.5-2.5z"/>',
 "chats": '<path d="M3.5 2.5h11A2.5 2.5 0 0 1 17 5v6.5a2.5 2.5 0 0 1-2.5 2.5H8l-4 3v-3h-.5A2.5 2.5 0 0 1 1 11.5V5a2.5 2.5 0 0 1 2.5-2.5z"/><path d="M19 8h1.5A2.5 2.5 0 0 1 23 10.5V17a2.5 2.5 0 0 1-2.5 2.5H20v3l-4-3h-5a2.5 2.5 0 0 1-2.4-1.8h6.9A3.5 3.5 0 0 0 19 14.2z"/>',
 "cycle": f'<path {_L} d="M20 10.5A8.2 8.2 0 0 0 5.6 6.6M4 13.5a8.2 8.2 0 0 0 14.4 3.9"/><path {_L} d="M5 2.8v4.4h4.4M19 21.2v-4.4h-4.4"/>',
 "crown": '<path d="M2.5 6.5l5 4.2L12 3.5l4.5 7.2 5-4.2-2.2 11.5H4.7z"/><rect x="4.7" y="19.6" width="14.6" height="2.4" rx="1.2"/>',
 "book": '<path d="M1.8 4.8c3.6-1.3 7.2-.9 9.6 1.4v14.3c-2.4-2-6-2.4-9.6-1.2zM22.2 4.8c-3.6-1.3-7.2-.9-9.6 1.4v14.3c2.4-2 6-2.4 9.6-1.2z"/>',
 "compass": f'<circle {_L} cx="12" cy="12" r="9.2"/><path d="M16.3 7.7l-2.6 6-6 2.6 2.6-6z"/>',
 "sprout": f'<path {_L} d="M12 21.5v-8.5"/><path d="M12 13.2C12 8.9 8.8 6.3 3.4 6.3c0 4.8 3.2 6.9 8.6 6.9zM12.2 11c0-3.7 2.7-6.4 8.4-6.4 0 4.3-2.8 6.4-8.4 6.4z"/><path {_L} d="M8 21.5h8"/>',
 "target": f'<circle {_L} cx="12" cy="12" r="9"/><circle {_L} cx="12" cy="12" r="4.8"/><circle cx="12" cy="12" r="1.8"/>',
 "clock": f'<circle {_L} cx="12" cy="12" r="9"/><path {_L} d="M12 7v5.3l3.4 2"/>',
 "screen": f'<rect {_L} x="2.5" y="3.8" width="19" height="12.7" rx="2"/><path {_L} d="M12 16.5v4M8 20.8h8"/>',
 "gear": '<path fill-rule="evenodd" d="M10.3 1.8h3.4l.6 2.7 1.9.8 2.3-1.5 2.4 2.4-1.5 2.3.8 1.9 2.7.6v3.4l-2.7.6-.8 1.9 1.5 2.3-2.4 2.4-2.3-1.5-1.9.8-.6 2.7h-3.4l-.6-2.7-1.9-.8-2.3 1.5-2.4-2.4 1.5-2.3-.8-1.9-2.7-.6v-3.4l2.7-.6.8-1.9-1.5-2.3 2.4-2.4 2.3 1.5 1.9-.8zM12 8.4a3.6 3.6 0 1 0 0 7.2 3.6 3.6 0 1 0 0-7.2z"/>',
 "building": '<path fill-rule="evenodd" d="M3.5 22V3.4a1.4 1.4 0 0 1 1.4-1.4h9.2a1.4 1.4 0 0 1 1.4 1.4V22zM7 5.5v2.2h2.2V5.5zm3.8 0v2.2H13V5.5zM7 9.8V12h2.2V9.8zm3.8 0V12H13V9.8zM7 14.1v2.2h2.2v-2.2zm3.8 0v2.2H13v-2.2zM8.4 22v-3.2h3.2V22z"/><path d="M16.5 8.5h2.6a1.4 1.4 0 0 1 1.4 1.4V22h-4z"/>',
 "pin": '<path fill-rule="evenodd" d="M12 22.5s-7.5-6.6-7.5-12.3a7.5 7.5 0 0 1 15 0c0 5.7-7.5 12.3-7.5 12.3zm0-15.3a3 3 0 1 0 0 6 3 3 0 1 0 0-6z"/>',
 "star": '<path d="M12 2.2l2.9 6.2 6.8.8-5 4.7 1.3 6.7L12 17.3l-6 3.3 1.3-6.7-5-4.7 6.8-.8z"/>',
 "bolt": '<path d="M13.5 1.8L4 13.6h6.4l-1.9 8.6L20 9.6h-6.6z"/>',
 "headset": f'<path {_L} d="M3.5 14.5V12a8.5 8.5 0 0 1 17 0v2.5"/><rect x="2.5" y="13" width="5" height="7.5" rx="2"/><rect x="16.5" y="13" width="5" height="7.5" rx="2"/><path {_L} d="M19 20.5c0 1.3-1.6 2-4 2h-2"/>',
 "heart": '<path d="M12 21s-9-5.6-9-12a5 5 0 0 1 9-3 5 5 0 0 1 9 3c0 6.4-9 12-9 12z"/>',
 "shield": '<path d="M12 1.8l8.5 3.3v6.3c0 5.2-3.6 9.3-8.5 10.8-4.9-1.5-8.5-5.6-8.5-10.8V5.1z"/>',
 "check": f'<path {_L} stroke-width="2.8" d="M5 12.5l4.5 4.5L19 7.2"/>',
 "arrow": f'<path {_L} d="M4.5 12h15M13.5 6l6 6-6 6"/>',
 "chev": f'<path {_L} d="M6 9l6 6 6-6"/>',
 "chevr": f'<path {_L} d="M9 6l6 6-6 6"/>',
 "mail": f'<rect {_L} x="2.8" y="4.8" width="18.4" height="14.4" rx="2"/><path {_L} d="M3 7l9 6 9-6"/>',
 "phone": '<path d="M6.6 2.5l3 .4 1.4 4.6-2.2 1.6a12.6 12.6 0 0 0 6.1 6.1l1.6-2.2 4.6 1.4.4 3c.1 1-.7 2.1-1.8 2.1A17.6 17.6 0 0 1 2.5 4.3c0-1.1 1-1.9 2.1-1.8z"/>',
 "quote": '<path d="M4 20v-6.5C4 8.3 6.6 5.2 10.3 4l1 2C9 7.1 8 8.8 7.9 11H11v9zm9.4 0v-6.5c0-5.2 2.6-8.3 6.3-9.5l1 2C18.4 7.1 17.4 8.8 17.3 11h3.1v9z"/>',
 "cup": '<path d="M3 9h14v5.5A5.5 5.5 0 0 1 11.5 20h-3A5.5 5.5 0 0 1 3 14.5z"/><path fill="none" stroke="currentColor" stroke-width="2" d="M17 11h1.5a2.6 2.6 0 0 1 0 5.2H17"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" d="M7 2.5c-.9 1 .9 2 0 3.5M11 2.5c-.9 1 .9 2 0 3.5"/><rect x="2" y="21" width="16" height="1.6" rx=".8"/>',
 "cal": '<path fill-rule="evenodd" d="M7 1.5h2v2.2h6V1.5h2v2.2h2.5A2.5 2.5 0 0 1 22 6.2v13.3a2.5 2.5 0 0 1-2.5 2.5h-15A2.5 2.5 0 0 1 2 19.5V6.2a2.5 2.5 0 0 1 2.5-2.5H7zM4.5 9.5v10h15v-10zM6.5 11.5h3v2.6h-3zm4 0h3v2.6h-3zm4 0h3v2.6h-3zm-8 3.9h3V18h-3zm4 0h3V18h-3z"/>',
 "layers": '<path d="M12 2l10 5.2-10 5.2L2 7.2z"/><path d="M4.4 11.2L12 15.2l7.6-4 2.4 1.3-10 5.2-10-5.2z"/><path d="M4.4 15.8L12 19.8l7.6-4 2.4 1.3-10 5.2-10-5.2z"/>',
 "trophy": '<path d="M6 2.5h12v6.5a6 6 0 0 1-12 0z"/><path fill="none" stroke="currentColor" stroke-width="2" d="M6 5H3.2v1.6A3.8 3.8 0 0 0 6.6 10.4M18 5h2.8v1.6a3.8 3.8 0 0 1-3.4 3.8"/><path d="M10.6 14.5h2.8v3.5h-2.8z"/><rect x="7" y="18.3" width="10" height="3.4" rx="1"/>',
 "swap": f'<path {_L} d="M4 8h15M15 4l4 4-4 4M20 16H5M9 12l-4 4 4 4"/>',
 "warn": '<path fill-rule="evenodd" d="M10.3 3.2a2 2 0 0 1 3.4 0l8.6 15a2 2 0 0 1-1.7 3H3.4a2 2 0 0 1-1.7-3zM11 9v5h2V9zm0 6.5v2.2h2v-2.2z"/>',
 "bulb": '<path d="M12 1.8a7 7 0 0 1 4.3 12.5c-.8.6-1.3 1.5-1.3 2.5v.7H9v-.7c0-1-.5-1.9-1.3-2.5A7 7 0 0 1 12 1.8z"/><rect x="9" y="18.6" width="6" height="1.8" rx=".9"/><rect x="10" y="21.2" width="4" height="1.6" rx=".8"/>',
 "search": f'<circle {_L} stroke-width="2.6" cx="10.5" cy="10.5" r="6.5"/><path {_L} stroke-width="2.8" d="M15.5 15.5l5.5 5.5"/>',
 "doc": '<path fill-rule="evenodd" d="M5.5 1.8h9l5 5v14a1.4 1.4 0 0 1-1.4 1.4H5.5a1.4 1.4 0 0 1-1.4-1.4V3.2a1.4 1.4 0 0 1 1.4-1.4zM8 11v2h8v-2zm0 4v2h8v-2zm0-8v2h4V7z"/>',
 "trend": '<rect x="3" y="14.5" width="3.6" height="7" rx=".9"/><rect x="8.6" y="11.5" width="3.6" height="10" rx=".9"/><rect x="14.2" y="8.5" width="3.6" height="13" rx=".9"/><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M3.5 10l5.5-4.5 4 2.5 6.5-5.5M15.5 2.5h4v4"/>',
 "tree": '<rect x="9" y="2" width="6" height="5" rx="1.2"/><rect x="2" y="16.5" width="6" height="5" rx="1.2"/><rect x="16" y="16.5" width="6" height="5" rx="1.2"/><path fill="none" stroke="currentColor" stroke-width="2" d="M12 7v5M5 16.5V12h14v4.5"/>',
 "cap": '<path d="M12 3L1 8.5 12 14l9-4.5V16h2V8.5z"/><path d="M5.5 12.6v4.2c1.7 1.9 4 2.9 6.5 2.9s4.8-1 6.5-2.9v-4.2L12 15.9z"/>',
 "share": '<circle cx="18" cy="5" r="3.2"/><circle cx="6" cy="12" r="3.2"/><circle cx="18" cy="19" r="3.2"/><path fill="none" stroke="currentColor" stroke-width="2" d="M8.8 10.6l6.4-4.2M8.8 13.4l6.4 4.2"/>',
 "globe": f'<circle {_L} cx="12" cy="12" r="9.2"/><path {_L} d="M2.8 12h18.4M12 2.8c2.6 2.5 3.9 5.6 3.9 9.2s-1.3 6.7-3.9 9.2c-2.6-2.5-3.9-5.6-3.9-9.2s1.3-6.7 3.9-9.2z"/>',
 "tick": '<circle cx="12" cy="12" r="10.5"/><path fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" d="M7.2 12.4l3.2 3.2 6.4-6.6"/>',
}
def I(name):
    return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{ICONS[name]}</svg>'

ROT = D["ROT"]                                         # green · amber · indigo · coral · teal
LV = {"Foundation": "f", "Intermediate": "i", "Advanced": "a"}
def chip(level):
    return f'<span class="ml-chip lv-{LV[level]}">{level}</span>'
def tag(text, tone):
    return f'<span class="ml-tag c-{tone}">{text}</span>'
def ic(name, tone, cls="ml-ic"):
    return f'<span class="{cls} c-{tone}">{I(name)}</span>'
def go(text):
    return f'{text} {I("arrow")}'

# ---------------------------------------------------------------- page helpers
H1, H2, H3 = [], [], []          # the three widgets (HTML · shortcode · HTML)
H = H1
def hl(text):
    return f'<span class="ml-hl">{text}</span>'
def head(label, h2, intro=None):
    return f'<div class="ml-head">{ks.head(X, label, h2, intro)}</div>'
def hand(text, static=False):
    return f'<p class="ml-hand{" ml-hand--s" if static else ""}" aria-hidden="true"><span>{text}</span></p>'
def headrow(label, h2, intro=None, extra=""):
    return f'<div class="ml-headrow">{head(label, h2, intro)}{extra}</div>'
def sec(sid, body, cls=""):
    H.append(f'<section id="ml-{sid}" class="ml-section{" " + cls if cls else ""}">'
             f'{body}</section>')
def wrap(body):
    return f'<div class="ml-wrap">{body}</div>'
def btn(text, href, cls="", arrow=True):
    label = go(text) if arrow else text
    if href.startswith("#"):
        return f'<a class="ml-btn {cls}" href="{href}">{label}</a>'
    return ext(href, label, f"ml-btn {cls}".strip())
def band(icon, title, line, button):
    return (f'<div class="ml-band"><span class="ml-band__ic">{I(icon)}</span><div class="ml-band__txt"><h3>{title}</h3>'
            f'<p>{line}</p></div>{button}</div>')
ENQ = "#ml-enquire"

# ================================================================ §1 HERO (slice 1-s01; structure of the Afghanistan reference hero, user 2026-12-02)
hfacts = [("people", "green", "Emerging to senior leaders"), ("screen", "amber", "Onsite, virtual or blended"),
          ("pin", "indigo", f"Across {COUNTRY}"), ("gear", "coral", "Customised programmes")]
crumbs = [("Home", SITE + "/"), ("Corporate Training Courses", HUB)]
sec("hero", f'''<div class="ml-hero__photo">{photo("IMG-01", "62% 30%", hero=True)}</div>{wrap(f"""<div class="ml-hero__txt">
<nav class="ml-bc" aria-label="Breadcrumb"><ol>{"".join(f'<li>{ext(u, t)}{I("chevr")}</li>' for t, u in crumbs)}<li aria-current="page">Leadership Training Courses in {COUNTRY}</li></ol></nav>
<p class="ml-eyebrow">Leadership development for Nigerian organisations</p>
<h1 class="ml-h1">Leadership Training Courses {hl("in " + COUNTRY)}</h1>
<p class="ml-hero__sub">Build better leaders. Drive real business results.</p>
<p class="ml-hero__lead">Develop leadership capability from emerging supervisors to senior leaders through practical corporate training in communication, coaching, team leadership, strategy, change and performance. Explore {N} leadership courses for organisations in {COUNTRY}, onsite or virtually.</p>
<div class="ml-btns">{btn(f"Browse all {N} courses", "#ml-catalogue", arrow=False)}{btn("Request a proposal", ENQ, "ml-btn--o", arrow=False)}</div>
{hand("Stronger People, Stronger Nigeria")}</div>
<ul class="ml-hfacts">{"".join(f'<li class="c-{t}"><span class="ml-hfacts__ic">{I(i)}</span><span>{a}</span></li>' for i, t, a in hfacts)}</ul>""")}''', "ml-hero")

# ================================================================ §2 WHAT IS (1-s02)
caps = [("person", "green", "Lead yourself", "Build self-awareness, discipline and personal effectiveness."),
        ("people", "amber", "Lead a team", "Communicate, delegate and create high-performing teams."),
        ("sprout", "teal", "Develop others", "Coach, give feedback and grow future leaders."),
        ("trend", "coral", "Lead change", "Inspire, align and sustain change in a complex environment.")]
facts = [("target", "green", "Best for", "Organisations of all sizes"), ("bars", "indigo", "Common goals", "Stronger leaders, better performance"),
         ("people", "amber", "Learning levels", "Emerging to senior leaders"), ("clock", "teal", "Typical duration", "Half a day to 5 days"),
         ("screen", "coral", "Delivery options", "Onsite, virtual or blended"), ("gear", "indigo", "Customisation", "Tailored to your industry and goals")]
sec("what", wrap(f'''<div class="ml-what"><div>{head("Build capability, not just knowledge", "What is leadership training for organisations?")}
<p>Leadership training helps organisations develop the judgement, communication and people skills needed to lead effectively in today’s complex business environment.</p>
<p>It builds practical skills in delegation, coaching, team leadership, decision-making and change leadership, so leaders at all levels can drive stronger performance.</p>
<p>Our courses are designed for real workplace challenges, equipping Nigerian organisations with leaders who can build high-performing teams and deliver sustainable results.</p></div>
<div class="ml-caps">{"".join(f'<div class="ml-cap ml-tint c-{t}">{ic(i, t)}<div><h3>{a}</h3><p>{b}</p></div></div>' for i, t, a, b in caps)}</div></div>
<ul class="ml-facts">{"".join(f'<li class="c-{t}"><span class="ml-facts__ic">{I(i)}</span><span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in facts)}</ul>
<p class="ml-textlink"><a href="#ml-catalogue">Available courses: {N} courses across 6 capability areas {I("arrow")}</a></p>'''), "ml-white")

# ================================================================ §3 PROBLEMS (1-s03)
probs = [("people", "green", "New leaders", "Our specialists were promoted but were never taught how to lead.", "Build confidence in delegation, communication and team leadership.", "Foundations of Leadership"),
         ("bars", "amber", "Team performance", "Managers are doing the work instead of leading the people.", "Improve delegation, accountability and performance management.", "Delegation and Empowerment"),
         ("chat", "indigo", "Communication", "Managers avoid difficult conversations.", "Strengthen clarity, feedback and confidence in challenging situations.", "Leadership Communication"),
         ("people", "coral", "Talent development", "Our managers need to coach instead of constantly solving problems.", "Build confidence and people-development skills.", "Coaching and Mentoring Skills"),
         ("cycle", "teal", "Change", "People understand the strategy but struggle to lead change.", "Strengthen change communication, judgement and alignment.", "Change Management and Leadership"),
         ("crown", "amber", "Senior leadership", "Experienced managers need broader strategic leadership capability.", "Build influence, judgement and executive-level leadership.", "Strategic Leadership")]
sec("problems", wrap(headrow("Start with the leadership problem", "What are you trying to fix in your team?", None, hand("Practical Leadership for a Stronger Nigeria"))
    + '<div class="ml-grid3">' + "".join(
        f'<div class="ml-prob ml-tint c-{t}">{ic(i, t)}<div class="ml-prob__body">{tag(g, t)}<h3>{p}</h3><p>{l}</p>'
        f'{ext(C(c)["url"], go(c), "ml-link")}</div></div>' for i, t, g, p, l, c in probs) + "</div>"
    + band("compass", "Not sure which course is right?", "Tell us about your team’s goals and challenges, and we’ll recommend the best courses for your organisation.",
           btn("Get a recommendation", ENQ))), "ml-alt")

# ================================================================ §4 FEATURED (2-s01; the reference's "popular courses" picture cards)
feat = [("bars", "green", "Leadership foundations", "Foundations of Leadership", "Build the core leadership skills, mindset and confidence to lead effectively.", "Emerging leaders"),
        ("people", "amber", "Leadership foundations", "Leadership Skills for New Managers", "Give new managers the essential skills to lead people and deliver results.", "New managers"),
        ("chat", "indigo", "Communication", "Leadership Communication", "Communicate with clarity, influence and confidence as a leader.", "All leaders"),
        ("people", "coral", "People & teams", "Coaching and Mentoring Skills", "Develop coaching skills to unlock potential and build high-performing teams.", "Managers"),
        ("cycle", "teal", "Strategy & change", "Change Management and Leadership", "Equip your team to navigate change with confidence and resilience.", "All leaders"),
        ("crown", "amber", "Strategy & change", "Strategic Leadership", "Build strategic thinking, decision-making and executive presence for greater impact.", "Senior leaders")]
sec("featured", wrap(head("Featured leadership courses", f"Popular Leadership Courses {hl('in ' + COUNTRY)}",
        "Six courses organisations ask for most, from a first leadership role to the executive table.")
    + '<div class="ml-grid3 ml-pcs">' + "".join(
        ext(C(c)["url"], f'<span class="ml-pc__img">{I(i)}<span class="ml-pill">{g}</span></span>'
            f'<span class="ml-pc__b"><b>{c}</b><small>{l}</small><span class="ml-pc__meta"><span class="ml-aud">{I("people")}{a}</span>{chip(C(c)["level"])}</span>'
            f'<span class="ml-more">{go("View course")}</span></span>', f"ml-pc ml-hover c-{t}") for i, t, g, c, l, a in feat) + "</div>"), "ml-white")

# ================================================================ §5 CATALOGUE (2-s02; the reference's area list + numbered list, every course)
AREA_IC = [("book", "green"), ("people", "coral"), ("chat", "indigo"), ("cycle", "teal"), ("gear", "amber"), ("building", "indigo")]
side = (f'<li><button type="button" class="ml-fb is-on" data-cat="all" aria-pressed="true">{I("layers")}<span>All leadership courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="ml-fb c-{AREA_IC[k][1]}" data-cat="a{k + 1}" aria-pressed="false">{I(AREA_IC[k][0])}<span>{a["name"]}</span><b>{len(a["courses"])}</b></button></li>'
                  for k, a in enumerate(AREAS)))
_rows, _n = [], 0
for k, a in enumerate(AREAS):
    for c in a["courses"]:
        _n += 1
        _rows.append(f'<li data-cat="a{k + 1}">' + kb.ext(c["url"], f'<span class="ml-n">{_n:02d}</span><span class="ml-t">{c["name"]}</span>{I("chevr")}')
                     .replace('<a ', f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
sec("catalogue", sky("ml-sky--head") + wrap(headrow("Our complete leadership course list", f"All {N} {hl('Leadership Courses')}",
        f"Every leadership course we run in {COUNTRY}, in 6 capability areas. Choose an area or search, then open any course to see its objectives, outline and delivery options.")
    + f'''<div class="ml-all"><ul class="ml-side" aria-label="Capability areas">{side}</ul>
<div class="ml-listwrap"><div class="ml-bar"><p class="ml-status" aria-live="polite">Showing <b class="ml-cnt">{N}</b> of {N} courses</p>
<div class="ml-search" role="search"><span class="ml-search__ic">{I("search")}</span><label class="ml-sr" for="ml-q">Search the {N} leadership courses</label><input id="ml-q" class="ml-q" type="search" placeholder="Search courses…" autocomplete="off"></div></div>
<ol class="ml-clist" aria-label="Leadership courses">{"".join(_rows)}</ol>
<p class="ml-empty" hidden>No course matches your search. <button type="button" class="ml-reset">Show all {N} courses</button></p></div></div>'''), "ml-alt")

# ================================================================ §6 PATHWAYS (2-s03)
paths = [("person", "green", "Emerging leaders", "New to leadership? Start here.", "Build core skills, confidence and the right mindset to lead effectively at the early stages of your career.",
          ["Foundations of Leadership", "Transitioning to Leadership", "Building Your Leadership Identity"], "Foundation level", "Ideal for new and aspiring leaders"),
         ("people", "amber", "Managers & team leaders", "Lead people, not just work.", "Strengthen your people leadership, coaching and communication skills to deliver higher performance.",
          ["Leadership Skills for New Managers", "Coaching and Mentoring Skills", "Leading High-Performance Teams"], "Intermediate level", "Ideal for current managers and team leaders"),
         ("crown", "coral", "Senior leaders", "Drive strategic impact.", "Build advanced leadership capabilities to shape strategy, influence at the highest levels and lead organisational change.",
          ["Strategic Leadership", "Transformational Leadership", "Leadership and Influence"], "Advanced level", "Ideal for senior leaders and executives")]
legend = [("f", "Foundation level", "Core skills and essential knowledge"), ("i", "Intermediate level", "Build and apply your skills"),
          ("a", "Advanced level", "For senior leaders and complex challenges")]
sec("pathways", wrap(head("A path for every leadership stage", "Who It’s For and Where to Start",
        "Whether you’re an emerging leader, an experienced manager or a senior executive, there is a clear learning pathway to help you build the right capabilities and achieve your leadership goals.")
    + '<div class="ml-paths-row"><div class="ml-paths">' + "".join(
        f'<div class="ml-path ml-tint c-{t}"><div class="ml-path__head">{ic(i, t)}<div><h3>{n}</h3><p class="ml-path__promise">{pr}</p></div></div>'
        f'<p>{d}</p><ol>' + "".join(f'<li><span class="ml-num">{k + 1}</span>{ext(C(c)["url"], c)}{chip(C(c)["level"])}</li>' for k, c in enumerate(cs))
        + f'</ol><div class="ml-path__foot">{I("bars")}<span><b>{lv}</b>{lvl}</span></div></div>' for i, t, n, pr, d, cs, lv, lvl in paths)
    + f'</div><div class="ml-paths__photo">{photo("IMG-02", "60% 30%")}</div></div>'
    + band("compass", "Not sure where to start?", "Tell us about your role, experience and goals, and we’ll recommend the best learning pathway for you or your team.",
           btn("Get a recommendation", ENQ))
    + '<ul class="ml-legend" aria-label="Course levels">' + "".join(f'<li><span class="ml-dot lv-{k}"></span><span><b>{a}</b>{b}</span></li>' for k, a, b in legend) + "</ul>"), "ml-white")

# ================================================================ §7 COMPARE (3-s01): 4 real courses, columns with subgrid rows
cmp_rows = ["Level", "When to choose", "Main purpose", "Best for"]
cmp = [("people", "green", "Foundations of Leadership", "Ideal for new and emerging leaders.", "Build core leadership knowledge, mindset and practical skills.", "Emerging leaders, new managers and high-potential talent."),
       ("bars", "amber", "Leadership Skills for New Managers", "Best for people stepping up from doing the work to leading it.", "Shift from managing tasks to leading people and performance.", "New and recently promoted managers."),
       ("people", "coral", "Coaching and Mentoring Skills", "Choose this if you want to build coaching skills to develop others.", "Develop coaching capability to unlock individual and team potential.", "Leaders, managers and HR professionals who coach others."),
       ("crown", "indigo", "Strategic Leadership", "Designed for experienced leaders driving strategic change.", "Strengthen strategic thinking, influence and organisational impact.", "Senior leaders and executives shaping the future of their organisations.")]
sec("compare", sky("ml-sky--head") + wrap(headrow("Shortlist with confidence", "Compare Popular Courses",
        "See how our most popular leadership courses differ, so you can choose the best fit for your goals, your team and your organisation.")
    + '<div class="ml-cmp"><div class="ml-cmp__col ml-cmp__labels" aria-hidden="true"><div class="ml-cmp__h"></div>'
    + "".join(f'<div class="ml-cmp__c">{r}</div>' for r in cmp_rows) + "</div>" + "".join(
        f'<div class="ml-cmp__col c-{t}"><div class="ml-cmp__h">{ic(i, t)}<h3>{ext(C(c)["url"], c)}</h3></div>'
        f'<div class="ml-cmp__c"><b>Level</b>{chip(C(c)["level"])}</div><div class="ml-cmp__c"><b>When to choose</b>{w}</div>'
        f'<div class="ml-cmp__c"><b>Main purpose</b>{p}</div><div class="ml-cmp__c"><b>Best for</b>{b}</div></div>' for i, t, c, w, p, b in cmp)
    + "</div>"), "ml-alt")

# ================================================================ §8 JOURNEY (3-s02)
steps = [("person", "green", "Prepare", "Build self-awareness, understand your leadership style and set clear goals."),
         ("people", "amber", "Lead", "Apply core leadership skills to lead your team effectively."),
         ("sprout", "indigo", "Develop", "Grow others through coaching, feedback and development conversations."),
         ("chats", "coral", "Influence", "Build influence, collaborate across teams and lead positive change."),
         ("bars", "teal", "Transform", "Drive strategic impact and create a high-performing, future-ready organisation.")]
outcomes = ["Greater leadership confidence in complex situations", "Clearer team direction and higher performance",
            "Stronger accountability across teams", "Better coaching conversations and people development",
            "More consistent, higher-quality decisions", "Greater organisational alignment to strategy and goals"]
sec("journey", wrap(f'''<div class="ml-journey"><div>{headrow("From individual contributor to organisational leader", "Leadership Development Journey",
        "Our leadership training helps you grow step by step, from building self-awareness to creating sustained organisational impact.", hand("Real Learning. Real Impact."))}
<ol class="ml-steps">{"".join(f'<li class="c-{t}"><span class="ml-step__n">{k + 1}</span>{ic(i, t)}<h3>{n}</h3><p>{d}</p></li>' for k, (i, t, n, d) in enumerate(steps))}</ol></div>
<div class="ml-outcomes"><h3>{ic("target", "green")}Outcomes</h3><p class="ml-small">What the training is designed to build:</p>
<ul class="ml-ticks">{"".join(f"<li>{I('tick')}<span>{o}</span></li>" for o in outcomes)}</ul></div></div>'''), "ml-white")

# ================================================================ §9 SKILLS (3-s03)
skills = [("compass", "green", "Foundation", "Direction", "Set a clear vision, prioritise effectively and align your team to what matters most."),
          ("chat", "amber", "Foundation", "Communication", "Communicate with clarity, listen actively and build trust across your organisation."),
          ("people", "indigo", "Intermediate", "Delegation", "Empower others, delegate effectively and create accountability for results."),
          ("sprout", "teal", "Intermediate", "Coaching", "Use coaching skills to develop talent and unlock higher performance in your team."),
          ("share", "coral", "Advanced", "Influence", "Build influence, strengthen stakeholder relationships and lead change."),
          ("bars", "indigo", "Advanced", "Strategic judgement", "Think strategically, make better decisions and navigate complexity with confidence.")]
sec("skills", wrap(head("The capabilities behind effective leadership", "Skills & Capabilities",
        "Our courses develop the key skills and capabilities Nigerian leaders need to build high-performing teams and deliver lasting impact.")
    + '<div class="ml-grid6">' + "".join(f'<div class="ml-skill ml-card c-{t}">{chip(lv)}{ic(i, t)}<h3>{n}</h3><p>{d}</p></div>' for i, t, lv, n, d in skills) + "</div>"
    + band("bars", "From knowledge to capability", "Practical, hands-on leadership training that helps you apply learning in the real world, for your team and your organisation.",
           btn("Explore leadership courses", "#ml-catalogue"))), "ml-alt")

# ================================================================ §10 APPLICATIONS (4-s01)
apps = [("gear", "green", "Operations", ["Improve operational decision-making", "Build stronger team coordination", "Drive continuous improvement", "Lead change and new initiatives"]),
        ("bars", "indigo", "Sales", ["Inspire and motivate sales teams", "Build customer-focused leadership", "Improve performance conversations", "Drive a culture of accountability"]),
        ("people", "amber", "Customer service", ["Lead high-performing service teams", "Improve customer experience", "Handle difficult conversations", "Build resilience and service excellence"]),
        ("people", "coral", "HR & people teams", ["Strengthen people leadership capability", "Lead organisational change", "Improve stakeholder management", "Build inclusive, high-trust workplaces"]),
        ("tree", "teal", "Project teams", ["Lead cross-functional teams", "Manage complex projects and stakeholders", "Improve communication and collaboration", "Drive successful project delivery"]),
        ("crown", "indigo", "Senior management", ["Strengthen strategic leadership", "Lead organisational transformation", "Improve executive communication", "Build high-performing leadership teams"])]
sec("applications", wrap(head("Leadership where work actually happens", "Workplace Applications",
        "Our leadership training helps teams apply new skills to real workplace challenges, improving performance and collaboration across different functions.")
    + '<div class="ml-apps-row"><div class="ml-apps">' + "".join(
        f'<div class="ml-app ml-tint c-{t}"><h3>{ic(i, t)}{n}</h3><ul>' + "".join(f"<li>{b}</li>" for b in bs) + "</ul></div>" for i, t, n, bs in apps)
    + f'</div><div class="ml-apps__photo">{photo("IMG-03", "55% 35%")}</div></div>'
    + band("chats", "Discuss your use cases", "Talk to our team about your departments’ challenges and how a leadership programme can be tailored to your organisation.",
           btn("Discuss your use cases", ENQ))), "ml-white")

# ================================================================ §11 IN NIGERIA (4-s02; the reference's flexible-delivery structure with the country map)
local = [("building", "green", "Industry-relevant examples", "Case studies and scenarios chosen for your sector, from public and private organisations to development work."),
         ("people", "teal", "Leading across cultures", "Build cultural intelligence and inclusive leadership for diverse, multi-ethnic and multi-generational teams."),
         ("person", "amber", "Experienced facilitators", "Learn from experienced facilitators who bring practical, relevant insights to your business realities."),
         ("screen", "indigo", "Onsite or online", "At your premises or a venue near you, or live online for teams in several locations.")]
MAP = kb.country_map(os.path.dirname(HERE))          # countries/Nigeria/map: the country's one map (every product)
ZONE_ROT = ["green", "amber", "indigo", "coral", "teal", "green"]
legend2 = [(MAP.regions[k][1][0], z, ZONE_ROT[k]) for k, (z, _) in enumerate(MAP.regions)]
sec("local", wrap(f'''<div class="ml-del"><div class="ml-del__l">{head("Built for real organisational contexts", f"Leadership Training {hl('in ' + COUNTRY)}",
        f"Our leadership training is designed for the realities of doing business in {COUNTRY}. We deliver it across the country, including Lagos, Abuja, Port Harcourt and Kano, onsite or live online.")}
{hand("Developing Leaders for a Stronger Nigeria", static=True)}
<div class="ml-ways">{"".join(f'<div class="ml-loc ml-card c-{t}">{ic(i, t)}<div><h3>{a}</h3><p>{b}</p></div></div>' for i, t, a, b in local)}</div>
<p class="ml-del__facts"><b>{N}</b> leadership courses · <b>{len(CITIES)}</b> cities we deliver in, onsite or live online</p></div>
<div class="ml-del__map"><div class="ml-mapbox">{MAP.svg()}</div><ul class="ml-legend2" aria-label="Map legend">{"".join(
    f'<li class="c-{t}"><span class="ml-lg__pin">{I("pin")}</span><span><b>{city}</b><small>Training in {city} and the {zone}</small></span></li>' for city, zone, t in legend2)}</ul></div></div>'''), "ml-alt")

# ================================================================ §12 DELIVERY (4-s03): 5 steps on a rail (U26), then the "what you can expect" card
dsteps = [("search", "green", "Understand", "We learn about your organisation’s goals, challenges and team needs."),
          ("doc", "indigo", "Contextualise", "We tailor the content to your industry, context and real workplace scenarios."),
          ("people", "amber", "Learn", "Participants gain new knowledge, tools and frameworks from experienced facilitators."),
          ("gear", "coral", "Practise", "Through discussions, exercises and simulations, participants apply what they learn in a safe environment."),
          ("bars", "teal", "Apply", "Participants create action plans to use their new skills in the workplace.")]
expect = ["Expert-led, facilitated discussion", "Realistic leadership scenarios", "Practical exercises and tools", "Peer learning and experience sharing",
          "Guided reflection on personal and team growth", "Action planning for immediate impact", "Workplace application with follow-up guidance"]
sec("delivery", wrap(head("A practical learning experience", "How Training Is Delivered",
        "Our training combines expert facilitation, real-world examples and interactive learning, so participants gain practical skills they can apply immediately.")
    + '<ol class="ml-dsteps">' + "".join(f'<li class="ml-dstep ml-tint c-{t}"><span class="ml-step__n">{k + 1}</span>{ic(i, t)}<h3>{n}</h3><p>{d}</p></li>' for k, (i, t, n, d) in enumerate(dsteps)) + "</ol>"
    + f'<div class="ml-expect ml-card"><h3>{ic("check", "green")}What you can expect</h3><ul class="ml-ticks">' + "".join(f"<li>{I('tick')}<span>{e}</span></li>" for e in expect) + "</ul></div>"), "ml-white")

# ================================================================ §13 FORMATS (5-s01)
fmts = [("cup", "green", "Lunch & learn", "1–2 hours", "Busy teams, awareness and quick learning", "ov", "High-impact, bite-sized learning with minimal disruption."),
        ("people", "indigo", "Half-day", "3–4 hours", "Focused skill development and practical tools", "ovb", "Builds specific skills with interactive learning."),
        ("cal", "amber", "1-day", "1 day", "Core leadership capabilities and team development", "ovb", "Balanced depth and practical application."),
        ("cal", "coral", "2-day", "2 days", "In-depth learning, behaviour change and action planning", "ovb", "Greater depth, practice and sustained impact."),
        ("layers", "teal", "Multi-session", "Weeks to months", "Ongoing development and leadership programmes", "ovb", "Reinforces learning over time with real-world application."),
        ("gear", "indigo", "Custom pathway", "Tailored", "Unique organisational needs and strategic priorities", "ovb", "A fully tailored experience aligned to your goals.")]
DEL = {"o": ("Onsite", "green"), "v": ("Virtual", "indigo"), "b": ("Blended", "teal")}
fhead = [("people", "Programme format"), ("clock", "Duration"), ("target", "Best for"), ("screen", "Delivery options"), ("star", "Key benefits")]
sec("formats", wrap(headrow("Match the format to the outcome", "Programme Formats & Duration",
        "Choose a format that fits your goals, timeline and team availability. Every programme can run onsite, virtually or blended, and be tailored to your context.",
        hand("Stronger People, Stronger Nigeria"))
    + '<div class="ml-fmt" role="table" aria-label="Programme formats"><div class="ml-fmt__row ml-fmt__head" role="row">'
    + "".join(f'<span role="columnheader">{I(i)}{t}</span>' for i, t in fhead) + "</div>" + "".join(
        f'<div class="ml-fmt__row" role="row"><span role="cell" class="ml-fmt__name">{ic(i, t, "ml-ic ml-ic--s")}<b>{n}</b></span>'
        f'<span role="cell" data-l="Duration">{du}</span><span role="cell" data-l="Best for">{bf}</span>'
        f'<span role="cell" data-l="Delivery" class="ml-fmt__del">' + "".join(f'<span class="ml-tag c-{DEL[k][1]}">{DEL[k][0]}</span>' for k in dl)
        + f'</span><span role="cell" data-l="Key benefit">{kb_}</span></div>' for i, t, n, du, bf, dl, kb_ in fmts) + "</div>"
    + band("compass", "Help me choose the right format", "Tell us about your goals, audience and timeline, and we’ll recommend the best format for your team.",
           btn("Get a recommendation", ENQ))), "ml-alt")

# ================================================================ §14 STANDARD VS CUSTOMISED (5-s02)
std = ["Research-based content and proven frameworks", "A structured learning journey and facilitation approach", "Interactive, practical, adult-learning methods",
       "High-quality learning materials and tools", "A focus on real-world application and clear outcomes"]
cus = ["Case studies and examples relevant to your industry", "Scenarios, role plays and discussions based on your context", "Language, terminology and organisational policies",
       "Focus areas aligned to your strategic goals", "Links to your current initiatives and challenges"]
csteps = [("target", "green", "Contextualise", "Use your real business context and challenges."), ("person", "indigo", "Personalise", "Tailor to your people, roles and maturity level."),
          ("pin", "amber", "Localise", "Reflect the Nigerian operating environment."), ("trend", "coral", "Align", "Link to your strategic goals and initiatives."),
          ("trophy", "teal", "Measure", "Define relevant outcomes and success measures.")]
def tl(title, icon, tone, items):
    return (f'<div class="ml-list ml-tint c-{tone}"><h3>{ic(icon, tone)}{title}</h3><ul class="ml-ticks">'
            + "".join(f"<li>{I('tick')}<span>{x}</span></li>" for x in items) + "</ul></div>")
sec("custom", wrap(head("Consistency where it matters", "Standard vs Customised",
        "We combine proven frameworks with the flexibility to tailor content, examples and activities to your organisation’s context, industry and goals.")
    + f'<div class="ml-custom-row"><div class="ml-lists">{tl("What stays standard", "gear", "green", std)}{tl("What we customise", "people", "amber", cus)}</div>'
    + f'<div class="ml-custom__photo">{photo("IMG-04", "50% 30%")}</div></div>'
    + '<ul class="ml-csteps ml-card">' + "".join(f'<li class="c-{t}">{ic(i, t)}<h3>{n}</h3><p>{d}</p></li>' for i, t, n, d in csteps) + "</ul>"
    + band("gear", "Need a programme built around your organisation?", "See how we customise corporate training for teams across Nigeria.",
           btn("Discuss customised training", CUSTOM))), "ml-white")

# ================================================================ §15 FACILITATORS (5-s03)
crit = [("cap", "green", "Subject expertise", "Deep knowledge of leadership topics, models and best practice."),
        ("people", "indigo", "Leadership experience", "Real-world leadership experience across diverse organisations."),
        ("person", "amber", "Audience fit", "Facilitators matched to your team’s level, function and learning needs."),
        ("building", "coral", "Industry relevance", "Experience in your industry or similar environments."),
        ("screen", "teal", "Delivery capability", "Skilled in engaging, interactive and inclusive facilitation."),
        ("gear", "indigo", "Programme requirements", "Carefully matched to your goals, format and customisation needs.")]
sec("facilitators", sky("ml-sky--head") + wrap(headrow("The right expertise for the requirement", "Expert Facilitators",
        "We match your programme with facilitators who have the right blend of subject expertise, leadership experience and industry knowledge.")
    + '<div class="ml-grid3">' + "".join(f'<div class="ml-crit ml-card c-{t}">{ic(i, t)}<div><h3>{a}</h3><p>{b}</p></div></div>' for i, t, a, b in crit) + "</div>"
    + band("people", "Matched to your organisational goals", "We match facilitators to your objectives, audience and context for a relevant, engaging learning experience.",
           btn("Find the right facilitator", ENQ))), "ml-alt")

# ================================================================ §16 TESTIMONIALS: 3 real reviews, word for word (section-map Q3), then the logo strip
# Source: knowlesti.sg's reviews page, as quoted on this site's leadership course pages (e.g. Leadership Skills for New Managers,
# read 2026-12-02). Record only (not shown, content-rules): Critical Thinking Course · Appreciative Inquiry Course · Strategic Thinking Course.
# Structure of the Afghanistan reference (user, 2026-12-02): quote cards with the organisation's name, the logos in a strip below.
revs = [("green", "FrieslandCampina Development Centre AMEA Pte Ltd",
         "Yes, because it helped me learn the basics of critical thinking to generate new ideas, analyze articles, and make arguments."),
        ("indigo", "ITOL ASIA", "Yes definitely, since it teaches a fresh, highly constructive approach to problem-solving and team collaboration."),
        ("amber", "Nanyang Polytechnic", "Yes, the strategic frameworks shared are highly practical and worth learning for career growth.")]
def logos(hidden=False):
    return "".join(f'<li class="ml-mq__i"><img src="{UP}{f}" alt="{"" if hidden else n + " logo"}" width="{w}" height="{h}" loading="lazy" decoding="async"></li>' for f, w, h, n in STRIP)
sec("testimonials", wrap(head("What clients experience", f"Real feedback. {hl('Real impact.')}",
        "Post-course feedback from organisations we have trained, published word for word on the Knowles Training Institute reviews page.")
    + '<ul class="ml-rv3">' + "".join(f'<li class="ml-rv ml-card c-{t}"><span class="ml-rv__q">{I("quote")}</span><blockquote><p>“{q}”</p></blockquote><p class="ml-rv__by"><b>{n}</b></p></li>' for t, n, q in revs) + "</ul>"
    + f'<div class="ml-trust"><p class="ml-trust__t">Some of the organisations on our {ext(REVIEWS, "published reviews page")}</p>'
    + f'<div class="ml-mq" role="region" aria-label="Client logos"><ul class="ml-mq__track">{logos()}</ul><ul class="ml-mq__track" aria-hidden="true">{logos(True)}</ul></div></div>'), "ml-tintsec")

# ================================================================ §17 TRAINING IN PRACTICE: example programmes, no results claimed (Q4)
prac = [("trend", "green", "From functional expert to people leader", "Manufacturing organisation",
         "Newly promoted managers lack people-management skills, so team performance is uneven.", "New and emerging managers across operations.",
         "A blended leadership programme on core management skills, communication and team leadership.",
         "Managers practise new techniques on live team projects, designed to lift engagement and performance."),
        ("people", "indigo", "Building a stronger leadership pipeline", "Financial services organisation",
         "A thin internal pipeline for senior roles and strong competition for key talent.", "High-potential employees across several business units.",
         "A multi-level leadership journey combining training, coaching and stretch assignments.",
         "Participants take on real business projects and build cross-functional networks, preparing them for broader leadership roles."),
        ("target", "amber", "Improving cross-functional collaboration", "Energy company",
         "Siloed teams and slow decision-making hold back the delivery of strategic projects.", "Mid- to senior managers across functions.",
         "A customised programme on influencing, stakeholder management and collaborative leadership.",
         "Managers put new collaboration practices to work, aimed at faster decisions and better project delivery.")]
PROWS = [("warn", "coral", "Challenge"), ("people", "indigo", "Audience"), ("bulb", "amber", "Solution"), ("gear", "green", "Application")]
sec("practice", wrap(f'<div class="ml-prac-head">{head("From learning need to workplace action", "Training in Practice", "Example programmes showing how leadership training is shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")}'
    + f'<div class="ml-prac__photo">{photo("IMG-05", "50% 25%")}</div></div>'
    + '<div class="ml-pracs">' + "".join(
        f'<div class="ml-prac ml-card c-{t}"><div class="ml-prac__top">{ic(i, t)}<div><h3>{n}</h3><p>{s}</p></div></div>' + "".join(
            f'<div class="ml-prac__row"><span class="ml-prac__k c-{rt}">{I(ri)}{rk}</span><span>{v}</span></div>' for (ri, rt, rk), v in zip(PROWS, vals))
        + "</div>" for i, t, n, s, *vals in prac) + "</div>"), "ml-alt")

# ================================================================ §18 INSIGHTS (6-s03)
ins = [("people", "green", "Promotion is not preparation", "Moving into a management role requires new skills, mindsets and support."),
       ("trend", "indigo", "Pathways drive better results than one-offs", "A structured learning journey builds deeper capability and lasting impact."),
       ("person", "amber", "Managers learn through practice", "Real progress happens when learning is applied to real workplace challenges."),
       ("layers", "coral", "Different levels need different depth", "Emerging, mid-level and senior leaders need different focuses to be effective."),
       ("gear", "teal", "Context changes application", f"Leadership principles stay constant, but how they are applied must reflect {COUNTRY}’s business environment.")]
sec("insights", wrap(headrow("Leadership development insights", "Insights",
        "Five ideas that shape how we design leadership training.", hand("Ideas for a Stronger Nigeria"))
    + '<div class="ml-grid5">' + "".join(f'<div class="ml-ins ml-tint c-{t}">{ic(i, t)}<h3>{a}</h3><p>{b}</p></div>' for i, t, a, b in ins) + "</div>"), "ml-white")

# ================================================================ §19 RELATED TOPICS → the hub's tabs (DOMAIN.md; brochure band dropped, Q5)
rel = [("people", "green", "Mentoring & Coaching", "2017", "Develop people through structured coaching and mentoring approaches."),
       ("chat", "indigo", "Communication Skills", "2012", "Communicate with clarity, confidence and impact across your organisation."),
       ("people", "coral", "Teamwork and Collaboration", "20114", "Build stronger, more collaborative teams that deliver results."),
       ("gear", "teal", "Problem Solving & Decision Making", "20111", "Apply structured thinking to solve complex problems and make better decisions."),
       ("swap", "amber", "Conflict Resolution", "2013", "Handle disagreement constructively and keep teams working together."),
       ("person", "indigo", "Personal Development", "20110", "Grow the self-management and personal effectiveness every leader relies on.")]
sec("related", sky("ml-sky--head") + wrap(headrow("Build the capabilities around leadership", "Related Topics",
        "Explore related training categories to build complementary capabilities across your organisation.")
    + '<div class="ml-grid3">' + "".join(ext(f"{HUB}#elementor-tab-title-{n}", f'{ic(i, t)}<span><b>{a} {I("arrow")}</b><span>{b}</span></span>', f"ml-rel ml-tint ml-hover c-{t}")
                                    for i, t, a, n, b in rel) + "</div>"), "ml-alt")

# ================================================================ §20 FAQ: exactly 10, closed, one open at a time; two columns of five (the reference)
QA = [
 ("What is leadership training?", "Leadership training helps people develop the skills, behaviours and mindset to lead effectively, influence others and deliver better results in today’s complex work environment."),
 ("Who is leadership training for?", "Anyone who leads people or work: emerging leaders and new supervisors, experienced managers and team leaders, and senior leaders and executives. Our courses are grouped by level so each group gets the right depth."),
 ("What are the main benefits?", "Leaders who communicate clearly, delegate and coach well, make sound decisions and lead change. For the organisation, that means stronger teams, better performance and a pipeline of future leaders."),
 ("How do I choose the right course?", "Start with your goals, your team’s current capability and the skills you want to strengthen. Tell us about them in the enquiry form and we will recommend the courses that fit."),
 ("Can you customise a course?", "Yes. Every course can be tailored with examples, scenarios and activities from your industry and organisation, and aligned to your strategic goals."),
 ("Do you offer different levels?", "Yes. Courses are marked Foundation (emerging leaders), Intermediate (managers and team leaders) or Advanced (senior leaders), so you can build a pathway from one level to the next."),
 ("How is leadership training different from management training?", "Leadership training focuses on influence, strategic thinking and inspiring others, while management training is more about planning, organising and day-to-day execution. Most managers need both."),
 ("Is live online training as effective as onsite?", "Live online training is interactive, with facilitated discussion, breakout exercises and practice, and suits teams spread across locations. Onsite training suits teams who can meet in one place; blended programmes combine both."),
 (f"Where and how is training delivered in {COUNTRY}?", f"Onsite at your premises, virtually (live online) or blended. We deliver across {COUNTRY}, including {', '.join(CITIES[:-1])} and {CITIES[-1]}."),
 ("How long are the courses, and what affects the cost?", "Courses run from half a day to 5 days, and longer programmes can run over several weeks. The cost depends on the format, the number of participants and how much customisation you need: send us your requirements and we will reply with a tailored quote within 1 working day.")]
assert len(QA) == 10
def faqitem(q, a):
    return (f'<details class="ml-faq" name="ml-faq"><summary><span>{q}</span>{I("chev")}</summary>'
            f'<div class="ml-faq__a"><p>{a}</p></div></details>')
sec("faq", wrap(head("Answers before you shortlist", f"Common questions about our {hl('leadership training courses')}",
        f"Quick answers to common questions about our leadership training courses in {COUNTRY}.")
    + '<div class="ml-faq2"><div>' + "".join(faqitem(*x) for x in QA[:5]) + '</div><div>' + "".join(faqitem(*x) for x in QA[5:]) + '</div></div>'), "ml-white")

# ================================================================ ENQUIRY (Add; the shortcode widget): the reference's layout, the leadership form (DOMAIN.md, 11723)
H = H2
contacts = ([("mail", "Email us", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>')]
            + ([("phone", "Call us", f'<a href="tel:{re.sub(r"[^+0-9]", "", PHONE)}">{PHONE}</a>')] if PHONE else [])
            + [("clock", "Quick reply", "We reply in less than 1 working day."), ("pin", f"Across {COUNTRY}", f"Training delivered across {COUNTRY}, onsite or online.")])
sec("enquire", wrap(f'''<div class="ml-req"><div class="ml-formcard"><div class="ml-formhead"><p class="ml-formlabel">Enquiry form</p><h3>Send us an enquiry</h3><p>Fill in the form and we’ll get back to you in less than 1 working day.</p></div>
<div class="ml-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ml-formnote">Your information will only be used to respond to your enquiry.</p></div>
<div class="ml-req__side"><div class="ml-req__ph">{photo("IMG-07", "50% 30%")}</div><div class="ml-req__panel">{head("Get a recommendation", "Tell us about your leaders",
    "Share the challenge, who would attend and how many, their levels and your target dates and format. We’ll recommend the right courses.")}
<ul class="ml-req__list">{"".join(f"<li><i>{I(i)}</i><span><b>{a}</b>{b}</span></li>" for i, a, b in contacts)}</ul></div></div></div>'''), "ml-alt")

# ================================================================ §21 CTA (the reference's range band: copy left, photo right; before the FAQ)
H = H1
pts = [("book", f"{N} leadership courses", "From first-time leaders to executives"), ("bars", "Practical & relevant", "Real-world application"),
       ("star", "Experienced facilitators", "Matched to your goals")]
sec("cta", f'<div class="ml-cta__ph">{photo("IMG-06", "50% 40%")}</div>' + wrap(f'''<div class="ml-cta"><p class="ml-cta__eb">Invest in people. Build a stronger Nigeria.</p>
<h2 class="ml-h2">Build Better Leaders Across Your Organisation</h2>
<p class="ml-cta__lead">Equip your people with the skills, confidence and mindset to lead, inspire and deliver sustainable results. Beyond leadership, we offer corporate training in many other areas, each tailored to your organisation.</p>
<ul class="ml-cta__pts">{"".join(f"<li>{I(i)}<span><b>{a}</b>{b}</span></li>" for i, a, b in pts)}</ul>
<div class="ml-btns">{btn("Request a proposal", ENQ, "ml-btn--w", arrow=False)}{btn("Explore our corporate training courses", HUB, "ml-btn--ow", arrow=False)}</div></div>'''), "ml-ctasec")

# ================================================================ CSS
CSS = r"""
body:has(.ml-page){overflow-x:hidden}
body:has(.ml-page) .elementor-widget-html:has(.ml-page),body:has(.ml-page) .elementor-widget-shortcode:has(.ml-page){width:100%;margin:0!important}
.e-con:has(>.e-con-inner>.elementor-widget>.ml-page),.e-con:has(>.elementor-widget>.ml-page){--padding-top:0px;--padding-bottom:0px;--padding-left:0px;--padding-right:0px;--gap:0px;--row-gap:0px;--column-gap:0px}
.ml-page{--pad:64px;--r:16px;--hand:'Caveat',cursive;background:var(--bg);color:var(--ink);font-size:16.5px;line-height:1.6;overflow-x:clip;-webkit-font-smoothing:antialiased;text-align:left}
html:has(.ml-page){scroll-behavior:smooth}
.ml-page .c-green{--tone:var(--green);--tint:#E6F2EC}
.ml-page .c-amber{--tone:#C27C0E;--tint:#FCF1DC}
.ml-page .c-indigo{--tone:var(--indigo);--tint:#ECECFB}
.ml-page .c-coral{--tone:#D2413A;--tint:#FCE9E7}
.ml-page .c-teal{--tone:var(--teal);--tint:#E2F4F0}
.ml-page h1,.ml-page h2,.ml-page h3{color:var(--navy);letter-spacing:-.012em}
.ml-page h3{font-size:19px;line-height:1.25}
.ml-page p{text-wrap:pretty}
.ml-page a{color:inherit}
.ml-page .ml-section{scroll-margin-top:90px;overflow:clip}
.ml-page .ml-alt{background:linear-gradient(180deg,#F1F7F3,#F9FBFA)}
.ml-page .ml-white{background:#fff}
.ml-page .ml-wrap{position:relative;z-index:1}
.ml-page .ml-head{max-width:780px;margin-bottom:28px}
.ml-page .ml-eyebrow{display:flex;align-items:center;gap:14px;font-size:12.5px;font-weight:700;letter-spacing:.14em;color:var(--green);margin:0 0 10px}
.ml-page .ml-eyebrow::after{content:"";width:44px;height:2px;background:var(--green);flex:none}
.ml-page .ml-h2{font-size:clamp(30px,3.6cqi,44px)!important;line-height:1.1;margin-bottom:0;text-wrap:balance}
.ml-page .ml-intro{font-size:17.5px;max-width:720px;margin:14px 0 0;color:var(--ink)}
.ml-page .ml-headrow{position:relative}
.ml-page .ml-headrow .ml-head{position:relative;z-index:1}
.ml-page .ml-small{font-size:14.5px;color:var(--mut)}
/* handwritten lines (U21): in the heading row's free corner, never over a photo; under the intro on narrower columns */
.ml-page .ml-hand{font-family:var(--hand);font-size:30px;line-height:1.05;color:var(--deep);font-weight:600;margin:0}
.ml-page .ml-hand span{display:inline-block;transform:rotate(-5deg);padding-bottom:8px;background:linear-gradient(100deg,transparent 4%,var(--green) 6%,#2C8A62 90%,transparent 92%) 0 100%/100% 4px no-repeat;border-radius:2px}
.ml-page .ml-headrow .ml-hand{position:absolute;right:0;top:4px;max-width:240px;text-align:right}
.ml-page .ml-journey .ml-headrow .ml-hand{position:static;max-width:none;text-align:left;margin:-12px 0 22px}
/* the skyline backdrop BG-01 (U24): absolute, faint, fades out leftwards and downwards; no height of its own */
.ml-page .ml-sky{position:absolute!important;margin:0!important;pointer-events:none;z-index:0}
.ml-page .ml-sky img{display:block;width:100%;height:100%;object-fit:cover;max-width:none}
.ml-page .ml-sky--head{top:0;right:0;width:min(620px,50cqi);aspect-ratio:1916/821;opacity:.32;-webkit-mask-image:linear-gradient(90deg,transparent,#000 45%),linear-gradient(0deg,transparent,#000 40%);mask-image:linear-gradient(90deg,transparent,#000 45%),linear-gradient(0deg,transparent,#000 40%);-webkit-mask-composite:source-in;mask-composite:intersect}
/* cards */
.ml-page .ml-card{background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:0 2px 10px -4px rgba(15,34,53,.08)}
.ml-page .ml-tint{background:linear-gradient(160deg,var(--tint),#fff 85%);border:1px solid color-mix(in srgb,var(--tone) 18%,#fff);border-radius:var(--r)}
.ml-page .ml-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ml-page .ml-hover:hover{transform:translateY(-3px);box-shadow:0 18px 32px -16px color-mix(in srgb,var(--tone) 55%,transparent)}
.ml-page .ml-ic{flex:none;width:54px;height:54px;border-radius:50%;background:var(--tint);color:var(--tone);display:inline-flex;align-items:center;justify-content:center}
.ml-page .ml-ic svg{width:27px;height:27px}
.ml-page .ml-ic--s{width:40px;height:40px}
.ml-page .ml-ic--s svg{width:21px;height:21px}
.ml-page .ml-tag{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;line-height:1.3;padding:4px 10px;border-radius:999px;background:var(--tint);color:color-mix(in srgb,var(--tone) 85%,#000)}
.ml-page .ml-chip{display:inline-block;white-space:nowrap;font-size:12.5px;font-weight:600;line-height:1.3;padding:4px 11px;border-radius:999px}
.ml-page .lv-f{background:#E3F2EA;color:#0B5B3D}
.ml-page .lv-i{background:#FCEFD6;color:#8A5600}
.ml-page .lv-a{background:#FCE4E2;color:#B1302A}
.ml-page .ml-dot{width:16px;height:16px;border-radius:50%;flex:none;margin-top:3px}
.ml-page .ml-dot.lv-f{background:var(--green)}
.ml-page .ml-dot.lv-i{background:#E3A21A}
.ml-page .ml-dot.lv-a{background:#E5534B}
.ml-page .ml-link,.ml-page .ml-more,.ml-page .ml-textlink a{display:inline-flex;align-items:center;gap:6px;font-weight:700;color:var(--green)}
.ml-page .ml-link svg,.ml-page .ml-more svg,.ml-page .ml-textlink svg{width:17px;height:17px;transition:transform .25s}
.ml-page a:hover>svg,.ml-page a:hover .ml-more svg{transform:translateX(3px)}
.ml-page .ml-link{border-bottom:1.5px solid color-mix(in srgb,var(--green) 40%,transparent)}
.ml-page .ml-textlink{margin:22px 0 0}
.ml-page .ml-textlink a{border-bottom:1.5px solid currentColor;padding-bottom:1px;font-size:17px}
.ml-page .ml-ticks{display:grid;gap:12px}
.ml-page .ml-ticks li{display:flex;gap:11px;align-items:flex-start;line-height:1.45}
.ml-page .ml-ticks li>svg{flex:none;width:22px;height:22px;color:var(--green);margin-top:1px}
/* buttons (no arrows in the hero and CTA: U32) */
.ml-page .ml-btns{display:flex;flex-wrap:wrap;gap:14px;margin:26px 0 0}
.ml-page .ml-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:12px 26px;border-radius:9px;font-weight:600;font-size:16.5px;line-height:1.2;background:var(--deep);color:#fff!important;border:2px solid var(--deep);transition:background .25s,border-color .25s,color .25s,transform .25s;white-space:nowrap}
.ml-page .ml-btn svg{width:18px;height:18px}
.ml-page .ml-btn:hover{background:var(--green);border-color:var(--green);transform:translateY(-1px)}
.ml-page .ml-btn--o{background:#fff;color:var(--deep)!important;border-color:color-mix(in srgb,var(--deep) 55%,#fff)}
.ml-page .ml-btn--o:hover{background:var(--tint,#E6F2EC);color:var(--deep)!important;border-color:var(--deep)}
.ml-page .ml-btn--w{background:#fff;color:var(--deep)!important;border-color:#fff}
.ml-page .ml-btn--w:hover{background:#E9F4EE;border-color:#E9F4EE}
.ml-page .ml-btn--ow{background:transparent;color:#fff!important;border-color:rgba(255,255,255,.75)}
.ml-page .ml-btn--ow:hover{background:rgba(255,255,255,.12);border-color:#fff}
/* card band (D8, U34) */
.ml-page .ml-band{display:flex;align-items:center;gap:22px;margin-top:28px;padding:22px 28px;background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:0 6px 22px -14px rgba(15,34,53,.25)}
.ml-page .ml-band__ic{flex:none;width:58px;height:58px;border-radius:50%;background:var(--deep);color:#fff;display:flex;align-items:center;justify-content:center}
.ml-page .ml-band__ic svg{width:28px;height:28px}
.ml-page .ml-band__txt{flex:1;min-width:0}
.ml-page .ml-band h3{font-size:23px;margin-bottom:4px}
.ml-page .ml-band p{margin:0;color:var(--mut)}
/* grids */
.ml-page .ml-grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.ml-page .ml-grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.ml-page .ml-grid5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px}
.ml-page .ml-grid6{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px}
/* §1 hero */
.ml-page .ml-hero{position:relative;background:linear-gradient(180deg,#fff,#F4F9F6)}
.ml-page .ml-hero__txt{position:relative;z-index:2;max-width:600px}
.ml-page .ml-h1{font-size:clamp(38px,5cqi,62px)!important;line-height:1.04!important;margin:0}
.ml-page .ml-hero__sub{font-family:var(--bf);font-size:clamp(19px,2cqi,23px);font-weight:700;color:var(--navy);margin:16px 0 10px}
.ml-page .ml-hero__lead{font-size:17.5px;max-width:580px}
.ml-page .ml-hero__photo{position:absolute;top:0;right:0;bottom:0;width:min(58%,980px);z-index:0}
.ml-page .ml-hero__photo .ml-img{height:100%;border-radius:0;-webkit-mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.006) 4%,rgba(0,0,0,.04) 8%,rgba(0,0,0,.11) 12%,rgba(0,0,0,.22) 16%,rgba(0,0,0,.36) 20%,rgba(0,0,0,.5) 24%,rgba(0,0,0,.64) 28%,rgba(0,0,0,.78) 32%,rgba(0,0,0,.89) 36%,rgba(0,0,0,.96) 40%,rgba(0,0,0,.995) 44%,#000 48%);mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.006) 4%,rgba(0,0,0,.04) 8%,rgba(0,0,0,.11) 12%,rgba(0,0,0,.22) 16%,rgba(0,0,0,.36) 20%,rgba(0,0,0,.5) 24%,rgba(0,0,0,.64) 28%,rgba(0,0,0,.78) 32%,rgba(0,0,0,.89) 36%,rgba(0,0,0,.96) 40%,rgba(0,0,0,.995) 44%,#000 48%)}
.ml-page .ml-tiles b,.ml-page .ml-facts b{display:block;font-size:16px;color:var(--navy);line-height:1.25;white-space:nowrap}
.ml-page .ml-tiles small,.ml-page .ml-facts small{display:block;font-size:14px;color:var(--mut);line-height:1.35;white-space:nowrap;margin-top:3px}
.ml-page .ml-hero .ml-hand{margin:26px 0 0 6px}
/* §2 what is */
.ml-page .ml-what{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:44px;align-items:center}
.ml-page .ml-caps{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ml-page .ml-cap{display:flex;gap:14px;padding:22px 20px}
.ml-page .ml-cap p,.ml-page .ml-loc p,.ml-page .ml-crit p,.ml-page .ml-prob p,.ml-page .ml-feat p,.ml-page .ml-skill p,.ml-page .ml-ins p{font-size:15.5px;color:var(--mut);line-height:1.5;margin:6px 0 0}
.ml-page .ml-facts{display:grid;grid-template-columns:repeat(6,auto);justify-content:space-between;margin:34px 0 0;padding:20px 24px;background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:0 4px 18px -12px rgba(15,34,53,.2)}
.ml-page .ml-facts li{display:flex;gap:10px;align-items:flex-start;padding:2px 18px;border-left:1px solid var(--line)}
.ml-page .ml-facts li:first-child{border-left:0;padding-left:0}
.ml-page .ml-facts li:last-child{padding-right:0}
.ml-page .ml-facts__ic{color:var(--tone);flex:none}
.ml-page .ml-facts__ic svg{width:26px;height:26px}
/* §3 problems · §4 featured */
.ml-page .ml-prob{display:flex;gap:16px;padding:24px 22px}
.ml-page .ml-prob__body{display:flex;flex-direction:column;align-items:flex-start;min-width:0}
.ml-page .ml-prob h3{font-size:19px;margin:10px 0 0;min-height:3.75em}
.ml-page .ml-prob p{margin-bottom:14px}
.ml-page .ml-prob .ml-link{margin-top:auto}
.ml-page .ml-feat{display:flex;flex-direction:column;padding:24px 22px 18px;color:var(--ink)!important}
.ml-page .ml-feat__top{display:flex;gap:16px;flex:1}
.ml-page .ml-feat__top>span:last-child{display:flex;flex-direction:column;align-items:flex-start}
.ml-page .ml-feat h3{font-size:20px;margin:10px 0 0;min-height:2.5em}
.ml-page .ml-feat__foot{display:flex;align-items:center;flex-wrap:wrap;gap:10px 14px;margin-top:18px;padding-top:14px;border-top:1px solid var(--line);font-size:14.5px}
.ml-page .ml-aud{display:inline-flex;align-items:center;gap:7px;color:var(--navy);font-weight:500}
.ml-page .ml-aud svg{width:20px;height:20px;color:var(--tone)}
.ml-page .ml-feat .ml-more{margin-left:auto}
/* §5 catalogue */
/* §6 pathways */
.ml-page .ml-paths-row{display:grid;grid-template-columns:minmax(0,1fr) clamp(220px,21cqi,280px);gap:22px;align-items:stretch}
.ml-page .ml-paths{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.ml-page .ml-path{display:flex;flex-direction:column;padding:20px 18px 18px}
.ml-page .ml-path__head{display:flex;gap:12px;align-items:center;margin-bottom:12px}
.ml-page .ml-path__head{min-height:62px}
.ml-page .ml-path__head .ml-ic{width:44px;height:44px}
.ml-page .ml-path h3{font-size:19px}
.ml-page .ml-path__promise{margin:2px 0 0;font-size:14.5px;font-weight:600;color:var(--tone)}
.ml-page .ml-path>p{font-size:15px;line-height:1.5;color:var(--mut)}
.ml-page .ml-path ol{display:grid;gap:10px;margin:6px 0 16px;flex:1;align-content:start}
.ml-page .ml-path li{display:grid;grid-template-columns:26px minmax(0,1fr);gap:4px 10px;align-items:start;font-size:15px;line-height:1.35}
.ml-page .ml-path li a{font-weight:600;color:var(--navy)}
.ml-page .ml-path li a:hover{color:var(--green)}
.ml-page .ml-path li .ml-chip{grid-column:2;justify-self:start;font-size:12px;padding:2px 9px}
.ml-page .ml-num{width:26px;height:26px;border-radius:50%;background:var(--tone);color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center}
.ml-page .ml-path__foot{display:flex;gap:12px;align-items:center;padding:12px 14px;border-radius:10px;background:var(--tone);color:#fff}
.ml-page .ml-path__foot svg{width:26px;height:26px;flex:none}
.ml-page .ml-path__foot b{display:block;font-size:13px;letter-spacing:.08em;text-transform:uppercase}
.ml-page .ml-path__foot span{font-size:13.5px;line-height:1.35}
.ml-page .ml-paths__photo .ml-img{height:100%;border-radius:var(--r)}
.ml-page .ml-legend{display:flex;flex-wrap:wrap;gap:12px 34px;margin:18px 0 0;padding:0 6px}
.ml-page .ml-legend li{display:flex;gap:10px;font-size:14.5px;line-height:1.35;color:var(--mut)}
.ml-page .ml-legend b{display:block;color:var(--navy)}
/* §7 compare (subgrid rows) */
.ml-page .ml-cmp{display:grid;grid-template-columns:150px repeat(4,minmax(0,1fr));grid-template-rows:auto repeat(4,auto);background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;box-shadow:0 6px 24px -16px rgba(15,34,53,.3)}
.ml-page .ml-cmp__col{display:grid;grid-row:1/span 5;grid-template-rows:subgrid;border-left:1px solid var(--line)}
.ml-page .ml-cmp__labels{border-left:0;background:#F4F8F6}
.ml-page .ml-cmp__h{display:flex;align-items:center;gap:12px;padding:18px 16px;background:var(--tint)}
.ml-page .ml-cmp__labels .ml-cmp__h{background:#F4F8F6}
.ml-page .ml-cmp__h .ml-ic{width:46px;height:46px;background:#fff}
.ml-page .ml-cmp__h h3{font-size:18px}
.ml-page .ml-cmp__h a{color:var(--navy)!important}
.ml-page .ml-cmp__h a:hover{color:var(--green)!important}
.ml-page .ml-cmp__c{padding:16px;border-top:1px solid var(--line);font-size:15.5px;line-height:1.5}
.ml-page .ml-cmp__labels .ml-cmp__c{font-family:var(--hf);font-weight:700;font-size:17px;color:var(--navy)}
.ml-page .ml-cmp__col:not(.ml-cmp__labels) .ml-cmp__c b{display:none}
/* §8 journey */
.ml-page .ml-journey{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:34px;align-items:start}
.ml-page .ml-steps{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px;margin-top:8px}
.ml-page .ml-steps::before{content:"";position:absolute;left:10%;right:10%;top:14px;height:2px;background:linear-gradient(90deg,var(--green),#3D3FB8,#1C9D84);opacity:.35}
.ml-page .ml-steps li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center}
.ml-page .ml-step__n{position:relative;z-index:1;width:30px;height:30px;border-radius:50%;background:var(--tone);color:#fff;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 5px #fff;margin-bottom:14px}
.ml-page .ml-steps .ml-ic{width:64px;height:64px}
.ml-page .ml-steps .ml-ic svg{width:30px;height:30px}
.ml-page .ml-steps h3{font-size:19px;margin:12px 0 6px}
.ml-page .ml-steps p{font-size:14.5px;line-height:1.5;color:var(--mut);margin:0}
.ml-page .ml-outcomes{background:linear-gradient(160deg,#E9F4EE,#F7FBF8);border:1px solid #D3E6DB;border-radius:var(--r);padding:26px 24px}
.ml-page .ml-outcomes h3{display:flex;align-items:center;gap:12px;font-size:26px;margin-bottom:4px}
.ml-page .ml-outcomes h3 .ml-ic{width:46px;height:46px;background:var(--deep);color:#fff}
.ml-page .ml-outcomes .ml-ticks li{font-size:15.5px}
/* §9 skills */
.ml-page .ml-grid6{row-gap:16px}
.ml-page .ml-skill{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;justify-items:center;align-content:start;text-align:center;padding:18px 14px 20px}
.ml-page .ml-skill .ml-chip{align-self:start}
.ml-page .ml-skill .ml-ic{margin:14px 0 10px;width:58px;height:58px}
.ml-page .ml-skill h3{font-size:18px}
/* §10 applications */
.ml-page .ml-apps-row{display:grid;grid-template-columns:minmax(0,1fr) clamp(240px,26cqi,340px);gap:22px;align-items:stretch}
.ml-page .ml-apps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:1fr;gap:14px;margin:0}
.ml-page .ml-app{padding:18px 16px}
.ml-page .ml-app h3{display:flex;align-items:center;gap:10px;font-family:var(--bf)!important;font-size:17px;margin-bottom:10px}
.ml-page .ml-app h3 .ml-ic{width:40px;height:40px}
.ml-page .ml-app h3 .ml-ic svg{width:21px;height:21px}
.ml-page .ml-app ul{display:grid;gap:6px}
.ml-page .ml-app li{position:relative;padding-left:16px;font-size:14.5px;line-height:1.4}
.ml-page .ml-app li::before{content:"";position:absolute;left:2px;top:.55em;width:6px;height:6px;border-radius:50%;background:var(--tone)}
.ml-page .ml-apps__photo .ml-img{height:100%;border-radius:var(--r)}
/* §11 local */
.ml-page .ml-loc{padding:22px 20px}
.ml-page .ml-loc h3{margin-top:14px;min-height:2.5em}
/* §12 delivery */
.ml-page .ml-dsteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:30px;position:relative}
.ml-page .ml-dstep{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 16px 22px}
.ml-page .ml-dstep .ml-step__n{margin:-15px 0 12px}
.ml-page .ml-dstep .ml-ic{width:60px;height:60px;background:#fff}
.ml-page .ml-dstep h3{font-size:19px;margin:12px 0 6px}
.ml-page .ml-dstep p{font-size:14.5px;line-height:1.5;color:var(--mut);margin:0}
.ml-page .ml-dstep:not(:last-child)::after{content:"";position:absolute;right:-24px;top:50%;width:18px;height:18px;background:var(--navy);opacity:.55;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 12h15M13 6l6 6-6 6'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 12h15M13 6l6 6-6 6'/%3E%3C/svg%3E") center/contain no-repeat}
.ml-page .ml-dsteps{margin-top:30px}
.ml-page .ml-expect{margin-top:24px;padding:24px 28px}
.ml-page .ml-expect h3{display:flex;align-items:center;gap:12px;font-size:23px;margin-bottom:16px}
.ml-page .ml-expect h3 .ml-ic{width:44px;height:44px;background:var(--deep);color:#fff}
.ml-page .ml-expect .ml-ticks{grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px 26px}
/* §13 formats */
.ml-page .ml-fmt{background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;box-shadow:0 6px 24px -16px rgba(15,34,53,.3)}
.ml-page .ml-fmt__row{display:grid;grid-template-columns:1.15fr .8fr 1.35fr 1.35fr 1.45fr;align-items:center;border-top:1px solid var(--line)}
.ml-page .ml-fmt__row>span{padding:12px 16px;font-size:15px;line-height:1.45}
.ml-page .ml-fmt__head{border-top:0;background:#EAF4EE}
.ml-page .ml-fmt__head>span{display:flex;align-items:center;gap:10px;font-weight:700;color:var(--navy);font-size:14.5px}
.ml-page .ml-fmt__head svg{width:21px;height:21px;color:var(--green);flex:none}
.ml-page .ml-fmt__name{display:flex;align-items:center;gap:12px}
.ml-page .ml-fmt__name b{color:var(--navy);font-size:16px}
.ml-page .ml-fmt__del{display:flex;flex-wrap:wrap;gap:6px}
.ml-page .ml-fmt__del .ml-tag{text-transform:none;letter-spacing:0;font-size:13px;font-weight:600}
/* §14 custom */
.ml-page .ml-custom-row{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:22px;align-items:stretch}
.ml-page .ml-lists{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.ml-page .ml-list{padding:22px 22px 24px}
.ml-page .ml-list h3{display:flex;align-items:center;gap:12px;font-size:22px;margin-bottom:16px}
.ml-page .ml-list .ml-ticks li{font-size:15.5px}
.ml-page .ml-list .ml-ticks li>svg{color:var(--tone)}
.ml-page .ml-custom__photo .ml-img{height:100%;border-radius:var(--r)}
.ml-page .ml-csteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:22px;padding:22px 10px}
.ml-page .ml-csteps li{display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 16px;border-left:1px solid var(--line)}
.ml-page .ml-csteps li:first-child{border-left:0}
.ml-page .ml-csteps h3{font-size:18px;margin:12px 0 4px}
.ml-page .ml-csteps p{font-size:14.5px;line-height:1.45;color:var(--mut);margin:0}
/* §15 facilitators */
.ml-page .ml-crit{display:flex;gap:16px;align-items:flex-start;padding:20px}
.ml-page .ml-crit h3{font-size:18px}
/* §16 testimonials */
/* §17 practice */
.ml-page .ml-prac-head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.9fr);gap:30px;align-items:end;margin-bottom:24px}
.ml-page .ml-prac-head .ml-head{margin-bottom:0}
.ml-page .ml-prac__photo .ml-img{aspect-ratio:2/1;border-radius:var(--r)}
.ml-page .ml-pracs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:auto repeat(4,auto);gap:0 22px}
.ml-page .ml-prac{display:grid;grid-row:span 5;grid-template-rows:subgrid;padding:22px 22px 10px}
.ml-page .ml-prac__top{display:flex;gap:14px;align-items:center;padding-bottom:14px}
.ml-page .ml-prac__top h3{font-size:19px}
.ml-page .ml-prac__top p{margin:4px 0 0;font-size:14.5px;color:var(--mut)}
.ml-page .ml-prac__row{display:grid;grid-template-columns:minmax(0,1fr);gap:4px;padding:12px 0;border-top:1px solid var(--line);font-size:15px;line-height:1.45}
.ml-page .ml-prac__k{display:flex;gap:7px;align-items:flex-start;font-weight:700;color:var(--tone)}
.ml-page .ml-prac__k svg{width:19px;height:19px;flex:none;margin-top:1px}
/* §18 insights · §19 related */
.ml-page .ml-ins{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;align-content:start;padding:22px 18px}
.ml-page .ml-ins h3{font-size:19px;margin-top:14px}
.ml-page .ml-rel{display:flex;gap:16px;align-items:flex-start;padding:22px 20px;color:var(--ink)!important}
.ml-page .ml-rel b{display:flex;align-items:center;gap:6px;font-size:17.5px;color:var(--navy)}
.ml-page .ml-rel b svg{width:17px;height:17px;flex:none}
.ml-page .ml-rel span span{display:block;font-size:15.5px;color:var(--mut);line-height:1.5;margin-top:4px}
/* §20 FAQ */
.ml-page .ml-faq{background:#fff;border:1px solid var(--line);border-radius:10px;margin:0 0 10px}
.ml-page .ml-faq summary{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:13px 14px;cursor:pointer;list-style:none;font-weight:600;font-size:15.5px;line-height:1.35;color:var(--navy)}
.ml-page .ml-faq summary::-webkit-details-marker{display:none}
.ml-page .ml-faq summary svg{width:20px;height:20px;flex:none;color:var(--tone);transition:transform .25s}
.ml-page .ml-faq[open] summary svg{transform:rotate(180deg)}
.ml-page .ml-faq[open] summary{background:var(--tint);border-radius:10px 10px 0 0}
.ml-page .ml-faq__a{padding:12px 14px 14px;font-size:15px;line-height:1.55}
/* enquiry (Customized layout; U28: the panel is as tall as the form card) */
.ml-page .ml-formcard{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:32px 32px 26px;box-shadow:0 10px 30px -18px rgba(15,34,53,.35);container:mlf / inline-size}
.ml-page .ml-formlabel{display:flex;align-items:center;gap:10px;font-size:12.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--green);margin:0 0 8px}
.ml-page .ml-formlabel::before{content:"";width:26px;height:2px;background:var(--green)}
.ml-page .ml-formhead h3{font-size:25px}
.ml-page .ml-formhead p:last-child{color:var(--mut);margin:6px 0 18px}
.ml-page .ml-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.ml-page .ml-form .forminator-ui .forminator-row{margin-bottom:14px!important}
.ml-page .ml-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:700!important;color:var(--navy)!important;margin:0 0 6px!important;font-family:var(--bf)!important}
.ml-page .ml-form .forminator-ui .forminator-required{color:#C4372F!important}
.ml-page .ml-form .forminator-ui input.forminator-input,.ml-page .ml-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:46px!important;border:1px solid #C7D3CD!important;border-radius:7px!important;background:#fff!important;padding:2px 14px 0!important;font-size:15.5px!important;color:var(--navy)!important;font-family:var(--bf)!important;box-shadow:none!important}
.ml-page .ml-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:120px!important;padding:12px 14px!important}
.ml-page .ml-form .forminator-ui input.forminator-input:focus,.ml-page .ml-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--green)!important;box-shadow:0 0 0 3px rgba(6,92,64,.15)!important;outline:0!important}
.ml-page .ml-form .forminator-ui .iti{display:block!important;width:100%!important}
.ml-page .ml-form .forminator-ui .iti input[type=text],.ml-page .ml-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.ml-page .ml-form .forminator-ui .forminator-checkbox-box{border-color:var(--green)!important}
.ml-page .ml-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:52px!important;background:var(--deep)!important;color:#fff!important;border:0!important;border-radius:9px!important;font-size:17px!important;font-weight:600!important;font-family:var(--bf)!important;transition:background .25s}
.ml-page .ml-form .forminator-ui .forminator-button-submit:hover{background:var(--green)!important}
.ml-page .ml-form .forminator-module-edit-link{display:none!important}
.ml-page .ml-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.ml-page .ml-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container mlf (max-width:303px){.ml-page .ml-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:243px!important;height:63px!important}}
.ml-page .ml-formnote{margin:14px 0 0;font-size:14px;color:var(--mut)}
/* §21 CTA: a different strip from the hero's tiles (U33) */
.ml-page .ml-ctasec{position:relative;background:linear-gradient(120deg,#023B2C 0%,#034836 45%,#065C40 100%);color:#fff}
.ml-page .ml-cta__eb{display:flex;align-items:center;justify-content:flex-start;gap:16px;font-size:12.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#CFE6DA;margin:0 0 14px}
.ml-page .ml-cta__eb::after{content:"";width:44px;height:1.5px;background:rgba(255,255,255,.5)}
.ml-page .ml-cta .ml-h2{color:#fff}
.ml-page .ml-cta__lead{font-size:18px;color:rgba(255,255,255,.9);margin:14px 0 0}
.ml-page .ml-cta__pts{display:flex;flex-wrap:wrap;gap:14px 0;margin:24px 0 0}
.ml-page .ml-cta__pts li{display:flex;gap:12px;align-items:center;text-align:left;padding:0 26px;border-left:1px solid rgba(255,255,255,.25)}
.ml-page .ml-cta__pts li:first-child{border-left:0;padding-left:0}
.ml-page .ml-cta__pts svg{width:30px;height:30px;flex:none}
.ml-page .ml-cta__pts b{display:block;font-size:16.5px}
.ml-page .ml-cta__pts span{font-size:14.5px;color:rgba(255,255,255,.82);line-height:1.35}

/* ---------------------------------------------------------------- the reference's structure (Afghanistan page, user 2026-12-02), Nigeria's colours */
.ml-page .ml-hl{color:var(--green)}
.ml-page .ml-h1 .ml-hl{display:block}
.ml-page .ml-bc ol{display:flex;flex-wrap:wrap;align-items:center;gap:4px 8px;margin:0 0 18px;font-size:13.5px;color:var(--mut)}
.ml-page .ml-bc li{display:inline-flex;align-items:center;gap:8px}
.ml-page .ml-bc a{color:var(--mut)!important}
.ml-page .ml-bc a:hover{color:var(--green)!important}
.ml-page .ml-bc svg{width:13px;height:13px}
.ml-page .ml-bc li[aria-current]{color:var(--navy);font-weight:600}
.ml-page .ml-hfacts{position:relative;z-index:2;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:30px 0 0}
.ml-page .ml-hfacts li{display:flex;align-items:center;gap:12px;padding:12px 14px;background:rgba(255,255,255,.94);border:1px solid var(--line);border-radius:12px;box-shadow:0 8px 20px -12px rgba(15,34,53,.3);font-size:15px;font-weight:600;color:var(--navy);line-height:1.3;white-space:nowrap}
.ml-page .ml-hfacts__ic{flex:none;width:40px;height:40px;border-radius:10px;background:var(--tint);color:var(--tone);display:flex;align-items:center;justify-content:center}
.ml-page .ml-hfacts__ic svg{width:22px;height:22px}
/* §4 picture cards */
.ml-page .ml-pc{display:flex;flex-direction:column;overflow:hidden;background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:0 2px 10px -4px rgba(15,34,53,.08);color:var(--ink)!important}
.ml-page .ml-pc__img{position:relative;display:flex;align-items:center;justify-content:center;height:124px;background:radial-gradient(120% 130% at 85% 0,color-mix(in srgb,var(--tone) 24%,#fff),var(--tint) 62%);color:var(--tone)}
.ml-page .ml-pc__img>svg{width:56px;height:56px}
.ml-page .ml-pill{position:absolute;top:12px;left:12px;padding:4px 11px;border-radius:999px;background:rgba(255,255,255,.92);font-size:12px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:color-mix(in srgb,var(--tone) 85%,#000)}
.ml-page .ml-pc__b{display:flex;flex-direction:column;flex:1;padding:18px 20px 16px}
.ml-page .ml-pc__b b{font-family:var(--hf);font-size:20px;line-height:1.25;color:var(--navy);min-height:2.5em}
.ml-page .ml-pc__b small{display:block;margin-top:6px;font-size:15px;line-height:1.5;color:var(--mut);flex:1}
.ml-page .ml-pc__meta{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:14px;padding-top:12px;border-top:1px solid var(--line);font-size:14.5px}
.ml-page .ml-pc .ml-more{margin-top:12px}
/* §5 area list + numbered list */
.ml-page .ml-all{display:grid;grid-template-columns:290px minmax(0,1fr);gap:22px;align-items:start}
.ml-page .ml-side{display:grid;gap:4px;padding:10px;background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:0 4px 16px -10px rgba(15,34,53,.2)}
.ml-page .ml-fb{all:unset;box-sizing:border-box;width:100%;display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:10px;cursor:pointer;font-size:15px;font-weight:600;line-height:1.3;color:var(--navy);transition:background .2s}
.ml-page .ml-fb svg{width:20px;height:20px;flex:none;color:var(--tone,var(--green))}
.ml-page .ml-fb span{flex:1}
.ml-page .ml-fb b{font-size:13px;font-weight:700;padding:2px 10px;border-radius:999px;background:var(--bg);color:var(--deep)}
.ml-page .ml-fb:hover{background:var(--bg)}
.ml-page .ml-fb:focus-visible{outline:3px solid color-mix(in srgb,var(--green) 45%,transparent);outline-offset:1px}
.ml-page .ml-fb.is-on{background:var(--deep);color:#fff}
.ml-page .ml-fb.is-on svg{color:#fff}
.ml-page .ml-fb.is-on b{background:rgba(255,255,255,.18);color:#fff}
.ml-page .ml-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px}
.ml-page .ml-status{margin:0;font-size:15px;color:var(--mut)}
.ml-page .ml-status b{color:var(--navy)}
.ml-page .ml-search{position:relative;flex:0 1 320px}
.ml-page .ml-search__ic{position:absolute;left:15px;top:50%;transform:translateY(-50%);display:flex;color:var(--mut)}
.ml-page .ml-search__ic svg{width:17px;height:17px}
.ml-page input.ml-q{width:100%;height:44px;margin:0;padding:0 16px 0 42px!important;border:1px solid #C7D3CD!important;border-radius:999px!important;background:#fff!important;font:15px var(--bf)!important;color:var(--navy)!important;box-shadow:none!important}
.ml-page input.ml-q:focus{border-color:var(--green)!important;outline:0}
.ml-page .ml-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.ml-page .ml-clist{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.ml-page .ml-clist li{display:flex}
.ml-page .ml-clist li[hidden],.ml-page .ml-empty[hidden]{display:none}
.ml-page .ml-clist a{display:flex;align-items:center;gap:12px;width:100%;padding:12px 14px;background:#fff;border:1px solid var(--line);border-radius:12px;font-size:15px;font-weight:600;line-height:1.3;color:var(--navy)!important;transition:border-color .2s,transform .25s,box-shadow .25s}
.ml-page .ml-clist a:hover{border-color:color-mix(in srgb,var(--green) 55%,#fff);transform:translateY(-2px);box-shadow:0 12px 22px -16px color-mix(in srgb,var(--green) 60%,transparent)}
.ml-page .ml-n{flex:none;min-width:24px;font-family:var(--hf);font-size:15px;font-weight:700;color:var(--green)}
.ml-page .ml-t{flex:1}
.ml-page .ml-clist a>svg{width:16px;height:16px;flex:none;color:var(--green)}
.ml-page .ml-empty{margin:14px 0 0;font-size:15px;color:var(--mut)}
.ml-page .ml-reset{all:unset;cursor:pointer;font-weight:700;color:var(--green);text-decoration:underline}
/* §16 quotes + logo strip */
.ml-page .ml-tintsec{background:var(--tint)}
.ml-page .ml-rv3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:auto 1fr auto;gap:0 22px}
.ml-page .ml-rv{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;padding:24px 24px 20px}
.ml-page .ml-rv__q{color:var(--tone)}
.ml-page .ml-rv__q svg{width:36px;height:36px}
.ml-page .ml-rv blockquote,.ml-page .ml-rv blockquote p{font-style:normal}
.ml-page .ml-rv blockquote p{margin:10px 0 0;font-family:var(--hf);font-size:19px;line-height:1.45;color:var(--navy)}
.ml-page .ml-rv__by{margin:16px 0 0;padding-top:14px;border-top:1px solid var(--line);font-size:15.5px;color:var(--navy)}
.ml-page .ml-trust{margin-top:30px}
.ml-page .ml-trust__t{margin:0 0 14px;text-align:center;font-size:15px;color:var(--mut)}
.ml-page .ml-trust__t a{font-weight:700;color:var(--green)!important;border-bottom:1.5px solid currentColor}
.ml-page .ml-mq{display:flex;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent);mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent)}
.ml-page .ml-mq__track{display:flex;flex:none;gap:16px;padding-right:16px;animation:mlMarquee 42s linear infinite}
.ml-page .ml-mq:hover .ml-mq__track{animation-play-state:paused}
.ml-page .ml-mq__i{flex:none;display:flex;align-items:center;justify-content:center;width:168px;height:100px;padding:12px 18px;background:#fff;border:1px solid var(--line);border-radius:14px}
.ml-page .ml-mq__i img{max-width:100%;max-height:70px;object-fit:contain}
@keyframes mlMarquee{to{transform:translateX(-100%)}}
@media (prefers-reduced-motion:reduce){.ml-page .ml-mq__track{animation:none}.ml-page .ml-mq{flex-wrap:wrap;justify-content:center;-webkit-mask-image:none;mask-image:none}.ml-page .ml-mq__track{flex-wrap:wrap;justify-content:center}.ml-page .ml-mq__track[aria-hidden]{display:none}}
/* §11 flexible delivery: text + 4 cards, the map + legend */
.ml-page .ml-del{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:34px;align-items:center}
.ml-page .ml-del .ml-head{margin-bottom:18px}
.ml-page .ml-hand--s{position:static!important;max-width:none!important;text-align:left!important;margin:-6px 0 18px!important}
.ml-page .ml-ways{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.ml-page .ml-ways .ml-loc{display:flex;gap:14px;align-items:flex-start;padding:18px}
.ml-page .ml-ways .ml-loc h3{margin:0;min-height:0;font-size:17.5px}
.ml-page .ml-ways .ml-ic{width:46px;height:46px}
.ml-page .ml-ways .ml-ic svg{width:23px;height:23px}
.ml-page .ml-del__facts{margin:16px 0 0;font-size:15.5px;color:var(--mut)}
.ml-page .ml-del__facts b{font-family:var(--hf);font-size:20px;color:var(--navy)}
.ml-page .ml-del__map{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ml-page .ml-mapbox .kti-map{max-width:none}
.ml-page .ml-legend2{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 16px}
.ml-page .ml-legend2 li{display:flex;gap:10px;align-items:flex-start;font-size:13.5px;line-height:1.35;color:var(--mut)}
.ml-page .ml-legend2 b{display:block;font-size:15px;color:var(--navy)}
.ml-page .ml-legend2 small{display:block;font-size:13.5px}
.ml-page .ml-lg__pin{display:flex;color:var(--tone)}
.ml-page .ml-lg__pin svg{width:20px;height:20px}
/* §21 CTA band: copy left, photo right (no overlay on the photo: a long fade, U16 / U27) */
.ml-page .ml-cta__ph{position:absolute;top:0;right:0;bottom:0;width:46%;z-index:0}
.ml-page .ml-cta__ph .ml-img{height:100%;border-radius:0;-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.05) 10%,rgba(0,0,0,.25) 22%,rgba(0,0,0,.6) 36%,#000 50%);mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.05) 10%,rgba(0,0,0,.25) 22%,rgba(0,0,0,.6) 36%,#000 50%)}
.ml-page .ml-cta{position:relative;z-index:1;max-width:min(620px,50cqi)}
/* §20 FAQ: two columns of five */
.ml-page .ml-faq2{--tone:var(--green);--tint:#E6F2EC;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 18px;align-items:start}
/* enquiry: form card left; photo + contact panel right (U28: the side is as tall as the form card) */
.ml-page .ml-req{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:24px;align-items:stretch}
.ml-page .ml-req__side{display:flex;flex-direction:column;overflow:hidden;border-radius:var(--r);background:linear-gradient(160deg,#034836 0%,#065C40 60%,#0B6A4A 100%);color:#fff}
.ml-page .ml-req__ph .ml-img{border-radius:0;aspect-ratio:16/7}
.ml-page .ml-req__panel{flex:1;display:flex;flex-direction:column;justify-content:center;padding:28px 32px}
.ml-page .ml-req__panel .ml-head{margin-bottom:20px}
.ml-page .ml-req__panel .ml-eyebrow{color:#F2C46B}
.ml-page .ml-req__panel .ml-eyebrow::after{background:#F2C46B}
.ml-page .ml-req__panel .ml-h2{color:#fff;font-size:clamp(28px,3cqi,38px)!important}
.ml-page .ml-req__panel .ml-intro{color:rgba(255,255,255,.88);font-size:16.5px}
.ml-page .ml-req__list{display:grid;gap:14px}
.ml-page .ml-req__list li{display:flex;gap:14px;align-items:flex-start;font-size:15px;line-height:1.4;color:rgba(255,255,255,.85)}
.ml-page .ml-req__list b{display:block;font-size:15.5px;color:#fff}
.ml-page .ml-req__list a{color:#fff!important;border-bottom:1px solid rgba(255,255,255,.45)}
.ml-page .ml-req__list i{flex:0 0 42px;height:42px;border-radius:50%;background:rgba(255,255,255,.13);color:#F2C46B;display:flex;align-items:center;justify-content:center}
.ml-page .ml-req__list i svg{width:20px;height:20px}
/* ---------------------------------------------------------------- narrower columns */
@container (max-width:1180px){
 .ml-page .ml-clist{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-hfacts{grid-template-columns:repeat(2,max-content)}
 .ml-page .ml-facts{grid-template-columns:repeat(3,auto);row-gap:18px}
 .ml-page .ml-facts li:nth-child(4){border-left:0;padding-left:0}
 .ml-page .ml-grid6{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-grid5{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-journey{grid-template-columns:minmax(0,1fr)}
}
@container (max-width:1080px){
 .ml-page .ml-del{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-all{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-side{display:flex;flex-wrap:wrap;gap:6px}
 .ml-page .ml-side li{flex:0 0 auto}
 .ml-page .ml-fb{width:auto;padding:8px 12px}
 .ml-page .ml-mapbox{max-width:560px;margin:0 auto}
 .ml-page .ml-headrow .ml-hand{position:static;max-width:none;text-align:left;margin:-14px 0 24px}
 .ml-page .ml-what{grid-template-columns:minmax(0,1fr);gap:28px}
 .ml-page .ml-paths-row,.ml-page .ml-apps-row,.ml-page .ml-custom-row{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-paths__photo .ml-img,.ml-page .ml-apps__photo .ml-img,.ml-page .ml-custom__photo .ml-img{aspect-ratio:21/9;height:auto}
 .ml-page .ml-grid4{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-dsteps{grid-template-columns:minmax(0,1fr);gap:16px}
 .ml-page .ml-dstep{display:grid;grid-template-columns:auto auto minmax(0,1fr);grid-template-rows:auto auto;column-gap:16px;align-items:center;text-align:left;padding:16px 20px}
 .ml-page .ml-dstep .ml-step__n{grid-row:span 2;margin:0;box-shadow:none}
 .ml-page .ml-dstep .ml-ic{grid-row:span 2;width:52px;height:52px}
 .ml-page .ml-dstep h3{margin:0}
 .ml-page .ml-dstep:not(:last-child)::after{display:none}
 .ml-page .ml-hero__photo{width:46%}
 .ml-page .ml-hero__txt{max-width:56%}
}
@container (max-width:960px){
 .ml-page .ml-rv3{grid-template-columns:minmax(0,1fr);grid-template-rows:none;gap:16px}
 .ml-page .ml-rv{grid-row:auto;grid-template-rows:none}
 .ml-page .ml-faq2,.ml-page .ml-req{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-cta__ph{display:none}
 .ml-page .ml-cta{max-width:none}
 .ml-page .ml-grid3,.ml-page .ml-revs,.ml-page .ml-pracs{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-paths{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-apps{grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:auto}
 .ml-page .ml-revs,.ml-page .ml-pracs{grid-template-rows:none;gap:20px}
 .ml-page .ml-rev,.ml-page .ml-prac{grid-row:auto;grid-template-rows:none}
 .ml-page .ml-cmp{grid-template-columns:120px repeat(4,minmax(0,1fr))}
 .ml-page .ml-cmp__h{flex-direction:column;align-items:flex-start}
 .ml-page .ml-steps{grid-template-columns:minmax(0,1fr);gap:14px}
 .ml-page .ml-steps::before{left:15px;right:auto;top:0;bottom:0;width:2px;height:auto;background:linear-gradient(180deg,var(--green),#3D3FB8,#1C9D84)}
 .ml-page .ml-steps li{display:grid;grid-template-columns:30px 56px minmax(0,1fr);column-gap:14px;align-items:center;text-align:left}
 .ml-page .ml-steps li .ml-step__n{grid-row:span 2;margin:0}
 .ml-page .ml-steps li .ml-ic{grid-row:span 2;width:56px;height:56px}
 .ml-page .ml-steps h3{margin:0 0 2px}
 .ml-page .ml-csteps{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:22px}
 .ml-page .ml-csteps li:nth-child(4){border-left:0}
 .ml-page .ml-lists{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-prac-head{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-fmt__head{display:none}
 .ml-page .ml-fmt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;background:none;border:0;box-shadow:none;overflow:visible}
 .ml-page .ml-fmt__row{grid-template-columns:minmax(0,1fr);background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:8px 0}
 .ml-page .ml-fmt__row>span{padding:6px 18px}
 .ml-page .ml-fmt__row>span[data-l]::before{content:attr(data-l);display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
 .ml-page .ml-hero__photo{width:42%}
 .ml-page .ml-hero__txt{max-width:62%}
}
@container (max-width:767px){
 .ml-page .ml-clist,.ml-page .ml-ways{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-hfacts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-hfacts li{white-space:normal}
 .ml-page .ml-legend2{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-req__ph{display:none}
 .ml-page .ml-req__panel{padding:26px 20px}
 .ml-page .ml-search{flex:1 1 100%}
 .ml-page .ml-side li{flex:1 1 100%}
 .ml-page .ml-fb{width:100%}
 .ml-page{--pad:40px}
 .ml-page .ml-section{padding:40px 0}
 .ml-page .ml-hero__txt{max-width:none}
 .ml-page .ml-sky,.ml-page .ml-hero__photo,.ml-page .ml-paths__photo,.ml-page .ml-apps__photo,.ml-page .ml-custom__photo,.ml-page .ml-prac__photo{display:none}
 .ml-page .ml-btn{white-space:normal;text-align:center}
 .ml-page .ml-btns .ml-btn{flex:1 1 220px}
 .ml-page .ml-caps,.ml-page .ml-grid3,.ml-page .ml-grid4,.ml-page .ml-revs,.ml-page .ml-pracs,.ml-page .ml-apps,.ml-page .ml-faqs,.ml-page .ml-fmt,.ml-page .ml-grid5{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-grid6{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-facts{grid-template-columns:repeat(2,minmax(0,1fr));padding:18px}
 .ml-page .ml-facts li,.ml-page .ml-facts li:nth-child(4){border-left:0;padding:0}
 .ml-page .ml-facts b,.ml-page .ml-facts small{white-space:normal}
 .ml-page .ml-cmp{display:grid;grid-template-columns:minmax(0,1fr);grid-template-rows:none;gap:14px;background:none;border:0;box-shadow:none;overflow:visible}
 .ml-page .ml-cmp__col.ml-cmp__labels{display:none}
 .ml-page .ml-cmp__col{grid-row:auto;grid-template-rows:none;display:block;background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
 .ml-page .ml-cmp__h{flex-direction:row;align-items:center}
 .ml-page .ml-cmp__col:not(.ml-cmp__labels) .ml-cmp__c b{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin-bottom:2px}
 .ml-page .ml-csteps{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-csteps li,.ml-page .ml-csteps li:nth-child(4){border-left:0;border-top:1px solid var(--line);padding:16px 8px}
 .ml-page .ml-csteps li:first-child{border-top:0;padding-top:0}
 .ml-page .ml-band{flex-direction:column;align-items:flex-start;padding:22px 20px}
 .ml-page .ml-band .ml-btn{width:100%}
 .ml-page .ml-formcard{padding:24px 18px 20px}
 .ml-page .ml-cta__pts{flex-direction:column;align-items:flex-start;gap:14px;max-width:320px;margin-left:auto;margin-right:auto}
 .ml-page .ml-cta__pts li{border-left:0;padding:0}
 .ml-page .ml-feat__foot .ml-more{margin-left:0}
 .ml-page .ml-prob h3,.ml-page .ml-feat h3,.ml-page .ml-loc h3{min-height:0}
}
@container (max-width:420px){
 .ml-page .ml-hfacts,.ml-page .ml-facts,.ml-page .ml-grid6{grid-template-columns:minmax(0,1fr)}
}
"""
CSS = CSS.replace("var(--deep)", "var(--deep)")
assert "url(data:" not in re.sub(r'url\("data:image/svg\+xml[^"]*"\)', "", CSS), "only the arrow mask may be a data URL (inside <style>)"

JS = """<script>
(function(){
if(window.mlInit)return;window.mlInit=1;
document.addEventListener('click',function(e){
 var a=e.target.closest('.ml-page a[href^="#ml-"]');
 if(a){var t=document.getElementById(a.getAttribute('href').slice(1));if(t){e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});history.replaceState(null,'','#'+t.id);}return;}
});
var list=document.querySelector('.ml-page .ml-clist');
if(list){var items=[].slice.call(list.children),cnt=document.querySelector('.ml-page .ml-cnt'),q=document.querySelector('.ml-page .ml-q'),
 empty=document.querySelector('.ml-page .ml-empty'),btns=document.querySelectorAll('.ml-page .ml-fb'),cat='all';
 var apply=function(){var t=(q.value||'').trim().toLowerCase(),n=0;items.forEach(function(li){var ok=(cat==='all'||li.getAttribute('data-cat')===cat)&&(!t||li.textContent.toLowerCase().indexOf(t)>-1);li.hidden=!ok;if(ok)n++;});cnt.textContent=n;empty.hidden=n>0;};
 var pick=function(b){cat=b.getAttribute('data-cat');btns.forEach(function(o){o.classList.toggle('is-on',o===b);o.setAttribute('aria-pressed',o===b?'true':'false');});apply();};
 btns.forEach(function(b){b.addEventListener('click',function(){pick(b);});});
 q.addEventListener('input',apply);
 document.querySelector('.ml-page .ml-reset').addEventListener('click',function(){q.value='';pick(btns[0]);});}
var faqs=document.querySelectorAll('.ml-page details.ml-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d&&o.open)o.open=false;});});});
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=Caveat:wght@600&display=swap" rel="stylesheet">\n')
FULL_CSS = (ks.base_css(X, D["VARS"], ROT, fonts=("Inter", "Source Serif 4")) + CSS
            + ks.map_css(X, ZONE_ROT, land="#E3EFE8", edge="#8FBBA5", text="var(--navy)"))

# ---------------------------------------------------------------- write: three widget parts joined by the markers
ORDER = ['hero', 'featured', 'catalogue', 'what', 'problems', 'pathways', 'compare', 'journey', 'skills', 'applications', 'delivery', 'formats', 'custom', 'facilitators', 'practice', 'insights', 'related', 'testimonials', 'local', 'cta', 'faq']
_id = lambda h: re.match(r'<section id="ml-([a-z]+)"', h).group(1)
assert sorted(map(_id, H1)) == sorted(ORDER), sorted(map(_id, H1))
H1.sort(key=lambda h: ORDER.index(_id(h)))
MARK_SC, MARK_HTML = "<!--kti:el:shortcode-->", "<!--kti:el:html-->"
part1 = FONTS + f"<style>{FULL_CSS.strip()}</style>\n" + '<div class="ml-page" data-site-footer>\n' + "\n".join(H1) + "\n</div>"
part2 = '<div class="ml-page">\n' + "\n".join(H2) + "\n</div>"
part3 = JS        # the third widget holds only the script now (the CTA moved before the FAQ, 2026-12-02)
page = f"{part1}\n{MARK_SC}\n{part2}\n{MARK_HTML}\n{part3}\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined", body), "placeholder text left"
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in part1 + part3 and part2.count("[forminator_form") == 1, "the form sits in the shortcode widget only"
secs = re.findall(r'<section id="ml-([a-z]+)"', page)
_at = [i for i, s in enumerate(re.split(r"<section\b", body)[1:]) if re.search(r'class="ml-hand\b', s)]
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"U21: handwritten lines in sections {_at}"
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {len(secs)} sections ({', '.join(secs)}) · hand lines at {_at}")
