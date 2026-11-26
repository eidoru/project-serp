#!/usr/bin/env python3
"""Starter builder: Corporate Training Courses (28 checklist sections + footer,
products/corporate-training/rules/course-checklist.md).

Copy it to countries/<Country>/corporate-training/build-page.py on a NEW site, then fill it in from section-map.md:
  python3 -I countries/<Country>/corporate-training/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/<country>-corporate-training.html, the first paste only)
What it reads: site facts from countries/<Country>/DOMAIN.md (URLs, form ID), the palette from DESIGN.md → Build values
(VARS, ROT), the per-course words from the *Course facts* JSON block of section-map.md, and the fixed words from
products/corporate-training/fixed-content.json. The base CSS and script, with the theme fixes built in, come from
shared/tools/kti_starter.py. Section ids follow the markup contract that kti.check() counts (kti.courseSections).
Its sample words are only there so it builds: replace every section's words and layout with the page's own.
The global footer and the country map come from the shared modules (the same on every product). For anything else the
starter doesn't have (agenda, pricing, reviews), take the technique from countries/India/corporate-training/build-page.py,
never its look. Written 2026-11-21 (D6); footer, map, output 2026-11-26.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
S = kb.site(HERE)                     # countries/<Country>/DOMAIN.md
D = kb.design(HERE)                   # DESIGN.md → Build values: VARS, ROT
X = "ctc"
COUNTRY = os.path.basename(os.path.dirname(HERE)).replace("-", " ")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
FORM_ID = S.number("course form id")
F = json.load(open(os.path.join(ROOT, "products", "corporate-training", "fixed-content.json"), encoding="utf-8"))
_m = re.search(r"^## Course facts.*?^```json\n(.*?)^```", open(os.path.join(HERE, "section-map.md"), encoding="utf-8").read(), re.S | re.M) \
    if os.path.exists(os.path.join(HERE, "section-map.md")) else None
C = json.loads(_m.group(1)) if _m else {"course": "21st Century Skills in the Workplace"}

# photos: the domain's image library, slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in.
STAND = ("", 0, 1600, 1000, "")
PHOTOS = {f"IMG-{i:02d}": STAND for i in range(1, 12)}

CSS = r"""
/* this page's own look (DESIGN.md): section layouts, motifs, agenda, pricing */
"""

# the country's one map (countries/<Country>/map/map-config.json → page; the same on every product, user 2026-11-26)
try:
    MAP = kb.country_map(os.path.dirname(HERE))
    MAP_SVG, MAP_CSS = MAP.svg(), ks.map_css(X, D["ROT"], style=MAP.page.get("style"))
except KeyError as e:                 # no shared map yet: add the page block first (shared/NEW-COUNTRY.md → N7)
    print(f"note: {e}", file=sys.stderr)
    MAP, MAP_SVG, MAP_CSS = None, "<p>(the country map: map-config.json → page)</p>", ""

H = []
def sec(sid, label, h2, intro=None, body="", cls="", level="h2"):
    H.append(f'<section id="{X}-{sid}" class="{X}-section {cls}"><div class="{X}-wrap">'
             f'{ks.head(X, label, h2, intro, level)}{body}</div></section>')

TITLE = f'{C["course"]} Training Course in {COUNTRY}'
sec("hero", "Corporate Training Course", TITLE, "One line from the course facts.",
    f'<p><a class="{X}-btn c-{D["ROT"][0]}" href="#{X}-enquire">Enquire about this course</a> '
    f'{kb.ext(HUB, "Explore Corporate Training Courses", X + "-btn")}</p>' + ks.img(X, UP, "IMG-01", PHOTOS["IMG-01"], "1/1", hero=True),
    level="h1")
NAMES = ["glance", "why", "challenges", "outcomes", "apply", "framework", "curriculum", "scenarios", "choose", "audience",
         "prereq", "assess", "local", "custom", "formats", "learn", "agenda", "resources", "pricing", "evidence", "reviews"]
for name in NAMES:
    sec(name, name.capitalize(), f"Section: {name}", "Words from the course facts, fixed-content.json or DOMAIN.md.")
FAQS = [(f"Question {i}?", "The answer: 3 per course (course facts) + 7 fixed (fixed-content.json).") for i in range(1, 11)]
sec("faq", "FAQs", "Questions about this course", None, "".join(ks.faq(X, i + 1, q, a) for i, (q, a) in enumerate(FAQS)))
sec("courses", "Courses", "Section: courses")
sec("locations", "Locations", f"Local delivery across {COUNTRY}", "In-person and virtual, wherever your teams are.",
    f'<div class="{X}-map">{MAP_SVG}</div>' + (f'<p>{MAP.sentence()}</p>' if MAP else ""))
for name in ["cta", "process"]:
    sec(name, name.capitalize(), f"Section: {name}")
sec("enquire", "Get in touch", "Enquire about this course", "We reply within 1 working day: contact@knowlesti.sg",
    f'\n[forminator_form id="{FORM_ID}"]\n')
# global footer (shared/rules/footer.md; id ctc-footer, kti.courseSections): the 8 category links from DOMAIN.md
CATS = [(name, HUB) for name in ks.FOOT_CATEGORIES]   # replace each URL with its page or hub tab (checked for content)
H.append(ks.site_footer(X, S, CATS))

# user, 2026-11-25, every course page: 2 or 3 sections without a handwritten line between two that have one
_at = [i for i, x in enumerate(H) if f"{X}-hand" in x]
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"handwritten lines in sections {[i + 1 for i in _at]}"

CSS = ks.base_css(X, D["VARS"], D["ROT"]) + CSS + MAP_CSS + ks.footer_css(X, f'var(--{D["ROT"][0]})')
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X))
print(f"{OUT}: {n} bytes")
