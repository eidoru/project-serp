#!/usr/bin/env python3
"""Starter builder: Customized Corporate Training (12 checklist sections,
products/serp-customized/checklist.md, in the mock-up's order).

Copy it to countries/<Country>/serp-customized/build-page.py on a NEW site, then fill it in from section-map.md:
  python3 -I countries/<Country>/serp-customized/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/<country>-serp-customized.html, the first paste only)
What it reads: site facts from countries/<Country>/DOMAIN.md (URLs, form ID, hub tabs), the palette from DESIGN.md →
Build values (VARS, ROT). The base CSS and script, with the theme fixes built in, come from shared/tools/kti_starter.py.
Its sample words are only there so it builds: replace every section's words and layout with the page's own.
The global footer and the country map come from the shared modules (the same on every product); the layouts of the enquiry panel, the reviews and the topic tiles come from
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
X = "ct"
COUNTRY = os.path.basename(os.path.dirname(HERE)).replace("-", " ")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
COURSES = S.url("corporate training courses hub")
FORM_ID = S.number("customized form id")

# photos: slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in (Stage 2); final photos at Stage 4.
STAND = ("", 0, 1600, 1600, "")
PHOTOS = {"IMG-01": STAND, "IMG-02": STAND, "IMG-03": STAND}

# real reviews, word for word (content.md): (quote, organisation, (logo path under uploads, width, height)) × 3
REVIEWS = []

CSS = r"""
/* this page's own look (DESIGN.md): section layouts, motifs, enquiry panel */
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

sec("hero", None, f"Customized Corporate Training in {COUNTRY}", "One line on what the page offers.",
    f'<p><a class="{X}-btn c-{D["ROT"][0]}" href="#{X}-enquire">Start Your Enquiry</a> '
    f'{kb.ext(COURSES, "Browse Corporate Courses", X + "-btn")}</p>' + ks.img(X, UP, "IMG-01", PHOTOS["IMG-01"], "1/1", hero=True),
    level="h1")
sec("formats", "Formats", "Training formats", None, cards(5))
sec("why", "Why", "Start with what you see at work", None, cards(4))
H.append(f'<section id="{X}-enquire" class="{X}-section"><div class="{X}-wrap">' + kp.enquiry(X,
    ks.head(X, "Enquire", "What would you like your team to achieve?", "Tell us about your team, your goals and the skills you want to build.")
    + '<ul><li>Your team</li><li>Your goals</li><li>The skills you want to build</li></ul>'
    + '<p>Prefer email? <a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></p>', FORM_ID, SITE + "/privacy-policy/") + "</div></section>")
sec("approach", "Our approach", "Three ways to build the right program", None, cards(3))
sec("fit", "Fit", "What we can fit to your team", None, ks.img(X, UP, "IMG-02", PHOTOS["IMG-02"], "1/1"))
sec("journey", "Journey", "A clear next step at every stage", None, cards(4))
TOPICS = ["Leadership", "Corporate communication", "Interpersonal communication", "Sales", "Customer service", "Soft skills", "Personal development"]
sec("topics", "Topics", "What does your team need to strengthen?", None,       # replace each URL with its category page (checked for content)
    kp.tiles(X, [(t, COURSES, "A short line for this topic.") for t in TOPICS], D["ROT"], last=("See all", COURSES, f"Every corporate training course we run in {COUNTRY}.")))
sec("locations", "Locations", "Planning across teams and locations?", "Training across multiple sites, flexible delivery.",
    f'<div class="{X}-map">{MAP_SVG}</div>' + (f'<p>{len(MAP.cities)} locations: {MAP.sentence()}</p>' if MAP else ""))
sec("testimonials", "Reviews", "What clients say", None, kp.reviews(X, UP, REVIEWS, D["ROT"]))
FAQS = [(f"Question {i}?", "The answer, from KTI's published information.") for i in range(1, 11)]
sec("faq", "FAQ", "Questions we are asked most", None, "".join(ks.faq(X, i + 1, q, a) for i, (q, a) in enumerate(FAQS)))
sec("cta", "Next step", "Shape the right program for your team", None, ks.img(X, UP, "IMG-03", PHOTOS["IMG-03"], "12/5"))
# global footer (shared/rules/core/footer.md): the 8 category links from DOMAIN.md → Category pages and hub tabs (with content)
CATS = [(name, COURSES) for name in ks.FOOT_CATEGORIES]   # replace each URL with its page or hub tab
H.append(ks.site_footer(X, S, CATS, spelling="US"))

CSS = ks.base_css(X, D["VARS"], D["ROT"]) + kp.css(X) + CSS + MAP_CSS + ks.footer_css(X, f'var(--{D["ROT"][0]})')
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X))
print(f"{OUT}: {n} bytes")
ks.open_items("\n".join(H))
