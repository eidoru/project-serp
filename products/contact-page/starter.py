#!/usr/bin/env python3
"""Starter builder: Contact Us page (products/contact-page/checklist.md, in the mock-up's order).

Copy it to countries/<Country>/contact-page/build-page.py on a NEW site, then fill it in from section-map.md:
  python3 -I countries/<Country>/contact-page/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/<country>-contact-us.html, the first paste only)
What it reads: site facts from countries/<Country>/DOMAIN.md (URLs, contact form ID, contact details, page builder), the
palette from DESIGN.md → Build values (VARS, ROT). The base CSS and script come from shared/tools/kti_starter.py; the
country's one map from kti_build.country_map. Its sample words are only there so it builds: replace every section's
words and layout with the page's own. A phone, address or hours only from DOMAIN.md → Contact details (never invented).
Avada site: one Code Block, the global footer in-page. Elementor site (DOMAIN.md → Page builder): three widgets (HTML ·
shortcode with the form · HTML, ks.write_el_page), no in-page footer (data-site-footer).
from the Customized starter.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = next(d for d in (os.path.normpath(os.path.join(HERE, *[".."] * n)) for n in (2, 3)) if os.path.isdir(os.path.join(d, "shared", "tools")))   # from products/<product>/ or countries/<Country>/<product>/
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
S = kb.site(HERE)                     # countries/<Country>/DOMAIN.md
D = kb.design(HERE)                   # DESIGN.md → Build values: VARS, ROT
X = "cu"
EL = ks.is_elementor(S)
COUNTRY = os.path.basename(os.path.dirname(HERE)).replace("-", " ")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
COURSES = S.url("corporate training courses hub")
FORM_ID = S.number("contact form id")
try:                                  # a real phone only (DOMAIN.md → Country content → Contact details)
    PHONE = (re.search(r"\+\d[\d ()-]{6,}\d", S.field("contact details")) or [None])[0]
except KeyError:
    PHONE = None

# photos: slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in (Stage 2); final photos at Stage 4.
STAND = ("", 0, 1600, 1600, "")
PHOTOS = {"IMG-01": STAND, "IMG-02": STAND}

CSS = r"""
/* this page's own look (DESIGN.md): section layouts, motifs, the enquiry panel */
"""

try:                                  # the country's one map (map-config.json → page; the same on every product)
    MAP = kb.country_map(os.path.dirname(HERE))
    MAP_SVG, MAP_CSS = MAP.svg(), ks.map_css(X, D["ROT"], style=MAP.page.get("style"))
except KeyError as e:                 # no shared map yet: add the page block first (shared/new-country.md → N7)
    print(f"note: {e}", file=sys.stderr)
    MAP, MAP_SVG, MAP_CSS = None, "<p>(the country map: map-config.json → page)</p>", ""

H = []
def sec(sid, label, h2, intro=None, body="", cls="", level="h2"):
    H.append(f'<section id="{X}-{sid}" class="{X}-section {cls}"><div class="{X}-wrap">'
             f'{ks.head(X, label, h2, intro, level)}{body}</div></section>')
def cards(items):
    rot = D["ROT"]
    return f'<div class="{X}-grid">' + "".join(
        f'<div class="{X}-card {X}-hover c-{rot[i % len(rot)]}"><h3>{ks.esc(t)}</h3><p>{ks.esc(p)}</p></div>'
        for i, (t, p) in enumerate(items)) + "</div>"
BUTTONS = (f'<p><a class="{X}-btn c-{D["ROT"][0]}" href="#{X}-enquire">Send an Enquiry</a> '
           f'{kb.ext(COURSES, "Browse Corporate Courses", X + "-btn")}</p>')
FACTS = [("Email", "contact@knowlesti.sg"), ("Response time", "Less than 1 working day"),
         ("Delivery", "Onsite / Virtual / Arranged venue"), ("Coverage", f"Across {COUNTRY}")] + ([("Call us", PHONE)] if PHONE else [])

sec("hero", f"Knowles Training Institute · {COUNTRY}", f"Contact Knowles Training Institute {COUNTRY}",
    "Tell us about your team, your dates and the skills you want to build. We reply in less than 1 working day.",
    BUTTONS + cards(FACTS) + ks.img(X, UP, "IMG-01", PHOTOS["IMG-01"], "1/1", hero=True), level="h1")
n_before = len(H)
sec("enquire", "Send an enquiry", "Tell us what your team needs.", "Fill in the form and a training consultant replies directly.",
    f'<div class="{X}-panel"><h3>We\'re here to help</h3><p>Ask about dates, delivery formats, group sizes or a customised '
    f'programme.</p><p><a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></p></div>'
    f'\n[forminator_form id="{FORM_ID}"]\n')
n_form = len(H)
sec("help", "How we can help", "What you can ask us about", None,
    cards([(t, "One line, with a link to a real page.") for t in ("Corporate training courses", "Lunch talks",
                                                                  "Customised training", "Reviews")]))
sec("steps", "Next steps", "From enquiry to delivery", None,
    cards([(t, "One line for this step.") for t in ("You send an enquiry", "A consultant replies", "We recommend a programme",
                                                    "We confirm the details", "We deliver")]))
sec("coverage", "Across the country", f"Available across {COUNTRY}", "At your premises, an arranged venue or live online.",
    f'<div class="{X}-map">{MAP_SVG}</div>' + (f'<p>{len(MAP.cities)} locations: {MAP.sentence()}</p>' if MAP else ""))
FAQS = [(f"Question {i}?", "The answer, from KTI's published information.") for i in range(1, 11)]
sec("faq", "FAQ", "Questions about getting in touch.", None, "".join(ks.faq(X, i + 1, q, a) for i, (q, a) in enumerate(FAQS)))
sec("cta", "Next step", "Ready to invest in your team?", None, BUTTONS + ks.img(X, UP, "IMG-02", PHOTOS["IMG-02"], "12/5"))

CSS = ks.base_css(X, D["VARS"], D["ROT"]) + CSS + MAP_CSS
if EL:                                # Elementor: HTML · shortcode (the form's section) · HTML; the site's own footer
    n = ks.write_el_page(OUT, X, CSS, H[:n_before], H[n_before:n_form], H[n_form:], ks.base_js(X))
else:                                 # Avada: one Code Block, the global footer in-page (shared/rules/core/footer.md)
    CATS = [(name, COURSES) for name in ks.FOOT_CATEGORIES]   # replace each URL with its page or hub tab
    H.append(ks.site_footer(X, S, CATS))
    CSS += ks.footer_css(X, f'var(--{D["ROT"][0]})')
    n = ks.write_page(OUT, X, CSS, H, ks.base_js(X))
print(f"{OUT}: {n} bytes ({'Elementor: three widgets' if EL else 'Avada Code Block'})")
