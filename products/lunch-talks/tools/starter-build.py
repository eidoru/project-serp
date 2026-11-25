#!/usr/bin/env python3
"""Starter builder: Lunch Talks (13 checklist sections, products/lunch-talks/rules/lunch-talk-checklist.md).

Copy it to countries/<Country>/lunch-talks/build-page.py on a NEW site, then fill it in from section-map.md:
  python3 -I countries/<Country>/lunch-talks/build-page.py [out.html]      (default: page-copy.html in that folder)
What it reads: site facts from countries/<Country>/DOMAIN.md (URLs, form ID), the palette from DESIGN.md → Build
values (VARS, ROT). The base CSS and script, with the theme fixes built in, come from shared/tools/kti_starter.py.
Its sample words are only there so it builds: replace every section's words and layout with the page's own.
For anything the starter doesn't have yet (map, global footer, hero layout), copy the technique from the closest
finished builder (countries/Pakistan/lunch-talks/build-page.py), never its look. Written 2026-11-21 (D6).
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "page-copy.html")
S = kb.site(HERE)                     # countries/<Country>/DOMAIN.md
D = kb.design(HERE)                   # DESIGN.md → Build values: VARS, ROT
X = "lt"
COUNTRY = os.path.basename(os.path.dirname(HERE)).replace("-", " ")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("lunch talks hub")
FORM_ID = S.number("lunch talk form id")
TOPIC = "Lunch Talk Topic"            # the staging post's topic (section-map.md)

# photos: slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in (Stage 2); final photos at Stage 6.
STAND = ("", 0, 1600, 1000, "")       # a Media Library stand-in from DOMAIN.md (find its path: kti.media)
PHOTOS = {"IMG-01": STAND, "IMG-02": STAND, "IMG-03": STAND, "IMG-04": STAND}

CSS = r"""
/* this page's own look (DESIGN.md): section layouts, motifs, hero */
"""

H = []
def sec(sid, label, h2, intro=None, body="", cls="", level="h2"):
    H.append(f'<section id="{X}-{sid}" class="{X}-section {cls}"><div class="{X}-wrap">'
             f'{ks.head(X, label, h2, intro, level)}{body}</div></section>')
def cards(n, words="A short line for this card."):
    rot = D["ROT"]
    return f'<div class="{X}-grid">' + "".join(
        f'<div class="{X}-card {X}-hover c-{rot[i % len(rot)]}"><h3>Card {i + 1}</h3><p>{words}</p></div>' for i in range(n)) + "</div>"

sec("hero", "Lunch Talk", f"{TOPIC} Lunch Talk in {COUNTRY}", "One line on what the talk gives a team.",
    f'<p><a class="{X}-btn c-{D["ROT"][0]}" href="#{X}-contact">Request this lunch talk</a> '
    f'{kb.ext(HUB, "Browse Lunch Talk Topics", X + "-btn")}</p>' + ks.img(X, UP, "IMG-01", PHOTOS["IMG-01"], "4/3", hero=True),
    level="h1")
sec("about", "About", "What is this lunch talk about?", "The staging post's intro, reshaped.")
sec("framework", "Our framework", "The framework", None, cards(5))
sec("agenda", "Flexible agenda", "Session formats", None, cards(4))
sec("audience", "Who should attend", "Who should attend?", None, cards(5))
sec("workplace", "In practice", "Workplace application", None, ks.img(X, UP, "IMG-02", PHOTOS["IMG-02"], "3/2"))
sec("delivery", "Delivery", "Delivery options", None, ks.img(X, UP, "IMG-03", PHOTOS["IMG-03"], "16/10"))
sec("customise", "Customisable", "Customisable for you", None, cards(5))
sec("locations", "Locations", f"Lunch Talks across {COUNTRY}", "The map and region cards come from countries/<Country>/map/.")
sec("related", "Related", f"Top 6 Lunch Talks for {COUNTRY}", None, cards(6))
FAQS = [(f"Question {i}?", "The answer, from KTI's published information.") for i in range(1, 11)]
sec("faq", "FAQ", f"Questions {COUNTRY} organisations ask", None,
    "".join(ks.faq(X, i + 1, q, a) for i, (q, a) in enumerate(FAQS)))
sec("cta", "Next step", "Take the next step", None, ks.img(X, UP, "IMG-04", PHOTOS["IMG-04"], "16/9"))
sec("contact", "Get in touch", "Get in touch", "We reply within 1 working day: contact@knowlesti.sg",
    f'\n[forminator_form id="{FORM_ID}"]\n')

CSS = ks.base_css(X, D["VARS"], D["ROT"]) + CSS
# design rule U21 (user, 2026-11-25): 2 or 3 sections without a handwritten line between two that have one
_at = [i for i, x in enumerate(H) if f"{X}-hand" in x]
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"handwritten lines in sections {_at}"
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X))
print(f"{OUT}: {n} bytes")
