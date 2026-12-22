#!/usr/bin/env python3
"""Starter builder: Lunch Talks (13 checklist sections, products/serp-lunch/checklist.md).

Copy it to countries/<Country>/serp-lunch/build-page.py on a NEW site, then fill it in from section-map.md:
  python3 -I countries/<Country>/serp-lunch/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/<country>-serp-lunch.html, the first paste only: shared/pipeline.md → Stage 2)
What it reads: site facts from countries/<Country>/DOMAIN.md (URLs, form ID), the palette from DESIGN.md → Build
values (VARS, ROT). The base CSS and script, with the theme fixes built in, come from shared/tools/kti_starter.py.
Its sample words are only there so it builds: replace every section's words and layout with the page's own.
The global footer and the country map come from the shared modules (the same on every product); the layouts of the hero, the framework and the session formats come from
shared/tools/kti_parts.py: restyle them in CSS, or redraw them here where the mock-up differs. The build prints what is still to set.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = next(d for d in (os.path.normpath(os.path.join(HERE, *[".."] * n)) for n in (2, 3)) if os.path.isdir(os.path.join(d, "shared", "tools")))   # from products/<product>/ or countries/<Country>/<product>/
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_parts as kp
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
S = kb.site(HERE)                     # countries/<Country>/DOMAIN.md
D = kb.design(HERE)                   # DESIGN.md → Build values: VARS, ROT
X = "lt"
COUNTRY = os.path.basename(os.path.dirname(HERE)).replace("-", " ")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("lunch talks hub")
FORM_ID = S.number("lunch talk form id")
TOPIC = "Lunch Talk Topic"            # the staging post's topic (section-map.md)

# photos: slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in (Stage 2); final photos at Stage 4.
STAND = ("", 0, 1600, 1000, "")       # a Media Library stand-in from DOMAIN.md (find its path: kti.media)
PHOTOS = {"IMG-01": STAND, "IMG-02": STAND, "IMG-03": STAND, "IMG-04": STAND}

CSS = r"""
/* this page's own look (DESIGN.md): section layouts, motifs, hero */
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
def cards(n, words="A short line for this card."):
    rot = D["ROT"]
    return f'<div class="{X}-grid">' + "".join(
        f'<div class="{X}-card {X}-hover c-{rot[i % len(rot)]}"><h3>Card {i + 1}</h3><p>{words}</p></div>' for i in range(n)) + "</div>"

H.append(f'<section id="{X}-hero" class="{X}-section"><div class="{X}-wrap">' + kp.split(X,
    ks.head(X, "Lunch Talk", f"{TOPIC} Lunch Talk in {COUNTRY}", "One line on what the talk gives a team.", "h1")
    + f'<p><a class="{X}-btn c-{D["ROT"][0]}" href="#{X}-contact">Request this lunch talk</a> {kb.ext(HUB, "Browse Lunch Talk Topics", X + "-btn")}</p>',
    ks.img(X, UP, "IMG-01", PHOTOS["IMG-01"], "4/3", hero=True))
    + kp.facts(X, ["30–120 minutes", "Onsite, virtual or hybrid", "All employee levels", "Customisable", f"Delivered across {COUNTRY}"], D["ROT"])
    + "</div></section>")
sec("about", "About", "What is this lunch talk about?", "The staging post's intro, reshaped.")
sec("framework", "Our framework", "The framework", None, kp.steps(X, [(f"Step {i}", "A short line for this step.") for i in range(1, 11)], D["ROT"]))
# checklist §4: the five steps and the five lengths are the same on every page; the lines are the page's own
FLOW = [(t, "A short line for this step.") for t in ("Open", "Understand", "Practise", "Discuss", "Commit")]
DURATIONS = [("30", "Awareness Boost", "A short line: what it covers, who it suits."), ("45", "Explore and Discuss", "A short line: what it covers, who it suits."),
             ("60", "Apply and Practise", "A short line: what it covers, who it suits."), ("90", "Deepen and Develop", "A short line: what it covers, who it suits."),
             ("120", "Custom and Comprehensive", "A short line: what it covers, who it suits.")]
sec("agenda", "Flexible agenda", "Session formats", None, kp.steps(X, FLOW, D["ROT"]) + kp.durations(X, DURATIONS, D["ROT"], popular="60"))
sec("audience", "Who should attend", "Who should attend?", None, cards(5))
sec("workplace", "In practice", "Workplace application", None, ks.img(X, UP, "IMG-02", PHOTOS["IMG-02"], "3/2"))
sec("delivery", "Delivery", "Delivery options", None, ks.img(X, UP, "IMG-03", PHOTOS["IMG-03"], "16/10"))
sec("customise", "Customisable", "Customisable for you", None, cards(5))
sec("locations", "Locations", f"Lunch Talks across {COUNTRY}", "We deliver at your office, at an arranged venue or live online.",
    f'<div class="{X}-map">{MAP_SVG}</div>' + (f'<p>{MAP.sentence()}</p>' if MAP else ""))
sec("related", "Related", f"Top 6 Lunch Talks for {COUNTRY}", None, cards(6))
FAQS = [(f"Question {i}?", "The answer, from KTI's published information.") for i in range(1, 11)]
sec("faq", "FAQ", f"Questions {COUNTRY} organisations ask", None,
    "".join(ks.faq(X, i + 1, q, a) for i, (q, a) in enumerate(FAQS)))
sec("cta", "Next step", "Take the next step", None, ks.img(X, UP, "IMG-04", PHOTOS["IMG-04"], "16/9"))
sec("contact", "Get in touch", "Get in touch", "We reply within 1 working day: contact@knowlesti.sg",
    f'\n[forminator_form id="{FORM_ID}"]\n')
# global footer (shared/rules/core/footer.md): the 8 category links from DOMAIN.md → Category pages and hub tabs (with content)
CATS = [(name, S.url("corporate training courses hub")) for name in ks.FOOT_CATEGORIES]   # replace each URL with its page or hub tab
H.append(ks.site_footer(X, S, CATS))

CSS = ks.base_css(X, D["VARS"], D["ROT"]) + kp.css(X) + CSS + MAP_CSS + ks.footer_css(X, f'var(--{D["ROT"][0]})')
# design rule U21: 2 or 3 sections without a handwritten line between two that have one
_at = [i for i, x in enumerate(H) if f"{X}-hand" in x]
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"handwritten lines in sections {_at}"
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X))
print(f"{OUT}: {n} bytes")
ks.open_items("\n".join(H))
