#!/usr/bin/env python3
"""Starter builder: Corporate Training Courses (28 checklist sections + footer,
products/serp-corporate/checklist.md).

Copy it to countries/<Country>/serp-corporate/build-page.py on a NEW site, then fill it in from section-map.md:
  python3 -I countries/<Country>/serp-corporate/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/<country>-serp-corporate.html, the first paste only)
What it reads: site facts from countries/<Country>/DOMAIN.md (URLs, form ID), the palette from DESIGN.md → Build values
(VARS, ROT), the per-course words from the *Course facts* JSON block of section-map.md, and the fixed words from
products/serp-corporate/fixed-content.json. The base CSS and script, with the theme fixes built in, come from
shared/tools/kti_starter.py. Section ids follow the markup contract that kti.check() counts (kti.courseSections).
Its sample words are only there so it builds: replace every section's words and layout with the page's own.
The global footer and the country map come from the shared modules (the same on every product); the layouts of the agenda, the pricing and the reviews come from
shared/tools/kti_parts.py: restyle them in CSS, or redraw them here where the mock-up differs. The build prints what is still to set.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = next(d for d in (os.path.normpath(os.path.join(HERE, *[".."] * n)) for n in (2, 3)) if os.path.isdir(os.path.join(d, "shared", "tools")))   # from products/<product>/ or countries/<Country>/<product>/
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_parts as kp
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
F = json.load(open(os.path.join(ROOT, "products", "serp-corporate", "fixed-content.json"), encoding="utf-8"))
_m = re.search(r"^## Course facts.*?^```json\n(.*?)^```", open(os.path.join(HERE, "section-map.md"), encoding="utf-8").read(), re.S | re.M) \
    if os.path.exists(os.path.join(HERE, "section-map.md")) else None
C = json.loads(_m.group(1)) if _m else {"course": "21st Century Skills in the Workplace"}

# photos: the domain's image library, slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in.
STAND = ("", 0, 1600, 1000, "")
PHOTOS = {f"IMG-{i:02d}": STAND for i in range(1, 12)}

# real reviews, word for word (content.md): (quote, organisation, (logo path under uploads, width, height)) × 3
REVIEWS = []
# DOMAIN.md → Currency and Prices (never invented): the four prices, in the order of fixed-content.json → pricing → formats
CURRENCY, PRICES = "", [None, None, None, None]

CSS = r"""
/* this page's own look (DESIGN.md): section layouts, motifs, agenda, pricing */
"""

# the country's one map (countries/<Country>/map/map-config.json → page; the same on every product)
try:
    MAP = kb.country_map(os.path.dirname(HERE))
    MAP_SVG, MAP_CSS = MAP.svg(), ks.map_css(X, D["ROT"], style=MAP.page.get("style"))
except KeyError as e:                 # no shared map yet: add the page block first (shared/new-country.md → N7)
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
def R(s):                             # fixed words with this page's names in them
    return (s[0] if isinstance(s, list) else s).replace("[Country]", COUNTRY).replace("[Course]", C["course"])
_days = C.get("agenda") or {f"day{d}": {"title": "The day's title (course facts)", "sessions": [
    {"start": "09:00", "end": "10:30", "name": "Session (course facts)"}, {"start": "10:45", "end": "12:15", "name": "Session (course facts)"},
    {"start": "13:15", "end": "14:45", "name": "Session (course facts)"}, {"start": "15:00", "end": "17:00", "name": "Session (course facts)"}]} for d in (1, 2)}
BODY = {"agenda": kp.agenda(X, [(_days[d]["title"], _days[d]["sessions"]) for d in ("day1", "day2")], F["agenda"]["breaks"], D["ROT"])
                  + f'<p>{R(F["agenda"]["group_and_venue"])}</p>',
        "pricing": kp.prices(X, list(zip(F["pricing"]["formats"], PRICES, ["per session"] + ["per participant"] * 3, F["pricing"]["lines"])), CURRENCY, D["ROT"])
                   + f'<p>{F["pricing"]["discounts"]}</p>',
        "reviews": kp.reviews(X, UP, REVIEWS, D["ROT"])}
for name in NAMES:
    fixed = F.get(name, {})
    sec(name, name.capitalize(), R(fixed.get("heading", f"Section: {name}")), R(fixed.get("intro", "Words from the course facts, fixed-content.json or DOMAIN.md.")),
        BODY.get(name, ""))
FAQS = [(f"Question {i}?", "The answer: 3 per course (course facts) + 7 fixed (fixed-content.json).") for i in range(1, 11)]
sec("faq", "FAQs", "Questions about this course", None, "".join(ks.faq(X, i + 1, q, a) for i, (q, a) in enumerate(FAQS)))
sec("courses", "Courses", "Section: courses")
sec("locations", "Locations", f"Local delivery across {COUNTRY}", "In-person and virtual, wherever your teams are.",
    f'<div class="{X}-map">{MAP_SVG}</div>' + (f'<p>{MAP.sentence()}</p>' if MAP else ""))
for name in ["cta", "process"]:
    sec(name, name.capitalize(), f"Section: {name}")
sec("enquire", "Get in touch", "Enquire about this course", "We reply within 1 working day: contact@knowlesti.sg",
    f'\n[forminator_form id="{FORM_ID}"]\n')
# global footer (shared/rules/core/footer.md; id ctc-footer, kti.courseSections): the 8 category links from DOMAIN.md
CATS = [(name, HUB) for name in ks.FOOT_CATEGORIES]   # replace each URL with its page or hub tab (checked for content)
H.append(ks.site_footer(X, S, CATS))

# user, every course page: 2 or 3 sections without a handwritten line between two that have one
_at = [i for i, x in enumerate(H) if f"{X}-hand" in x]
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"handwritten lines in sections {[i + 1 for i in _at]}"

CSS = ks.base_css(X, D["VARS"], D["ROT"]) + kp.css(X) + CSS + MAP_CSS + ks.footer_css(X, f'var(--{D["ROT"][0]})')
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X))
print(f"{OUT}: {n} bytes")
ks.open_items("\n".join(H))
