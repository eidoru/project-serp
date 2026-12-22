#!/usr/bin/env python3
"""Starter builder: About Us page (products/about-page/checklist.md, in the mock-up's order).

Copy it to countries/<Country>/about-page/build-page.py on a NEW site, then fill it in from section-map.md:
  python3 -I countries/<Country>/about-page/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/<country>-about-page.html, the first paste only)
What it reads: site facts from countries/<Country>/DOMAIN.md (URLs, page builder), the palette from DESIGN.md → Build
values (VARS, ROT). The base CSS and script, with the theme fixes built in, come from shared/tools/kti_starter.py.
Its sample words are only there so it builds: replace every section's words and layout with the page's own, and every
fact with one from products/about-page/guide.md → Facts KTI publishes (never invented).
No form: every enquiry button goes to the domain's Contact page (check it with check-page.py --no-form).
Avada site: the global footer in-page. Elementor site (DOMAIN.md → Page builder): no in-page footer, the wrapper carries
data-site-footer, one HTML widget (shared/rules/elementor/saving.md).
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
X = "au"
EL = ks.is_elementor(S)
COUNTRY = os.path.basename(os.path.dirname(HERE)).replace("-", " ")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
COURSES = S.url("corporate training courses hub")
CONTACT = (re.findall(r"https://[^\s)`|·]+", S.field("contact · about")) or [SITE + "/contact/"])[0]   # the real Contact page (Stage 0)
FOUNDER = "https://knowlesti.sg/about-knowlesti/the-memory-expert-who-inspires-a-conversation-with-sancy-suraj-an-inspirational-speaker/"

# photos: slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in (Stage 2); final photos at Stage 4.
STAND = ("", 0, 1600, 1600, "")
PHOTOS = {"IMG-01": STAND, "IMG-02": STAND, "IMG-03": STAND}

CSS = r"""
/* this page's own look (DESIGN.md): section layouts, motifs, the facts strip, the timeline */
"""

H = []
def sec(sid, label, h2, intro=None, body="", cls="", level="h2"):
    H.append(f'<section id="{X}-{sid}" class="{X}-section {cls}"><div class="{X}-wrap">'
             f'{ks.head(X, label, h2, intro, level)}{body}</div></section>')
def cards(items):
    rot = D["ROT"]
    return f'<div class="{X}-grid">' + "".join(
        f'<div class="{X}-card {X}-hover c-{rot[i % len(rot)]}"><h3>{ks.esc(t)}</h3><p>{ks.esc(p)}</p></div>'
        for i, (t, p) in enumerate(items)) + "</div>"
BUTTONS = (f'<p>{kb.ext(COURSES, "Explore Corporate Training Courses", X + "-btn c-" + D["ROT"][0])} '
           f'<a class="{X}-btn" href="{CONTACT}">Discuss Your Training Needs</a></p>')

sec("hero", f"Knowles Training Institute · {COUNTRY}", f"About Knowles Training Institute {COUNTRY}",
    f"Helping organisations across {COUNTRY} develop stronger people, teams and leaders through practical corporate training.",
    BUTTONS + cards([("Headquarters", "Singapore"), ("Courses", "1,500+"), ("Training since", "2010"),
                     ("Formats", "Onsite, venue or virtual")]) + ks.img(X, UP, "IMG-01", PHOTOS["IMG-01"], "1/1", hero=True),
    level="h1")
sec("who", "Who we are", "Training designed around your organisation", None,
    cards([("Company", "Knowles Training Institute Private Limited"), ("Founder", "Sancy Suraj"),
           ("Training model", "Standard and customised corporate programmes")]) + ks.img(X, UP, "IMG-02", PHOTOS["IMG-02"], "1/1"))
sec("story", "Our story", "From one course in 2010 to 1,500+ corporate training courses", None,
    cards([("2010", "The training journey begins with one course."), ("Today", "1,500+ corporate training courses.")]))
sec("values", "What we believe", "Training should change what happens after the training room", None,
    cards([("Relevant to the workplace", "Connected to real job challenges."), ("Practical enough to apply", "Tools learners use at once."),
           ("Connected to an objective", "Aligned to business outcomes.")]))
sec("method", "How we work", "A proven approach to effective corporate learning", None,
    cards([(s, "One line for this step.") for s in ("Understand", "Design", "Match", "Deliver", "Apply", "Evaluate")]))
sec("topics", "What we teach", "1,500+ corporate training courses across key areas", None,
    cards([(t, "One line for this area.") for t in ("Leadership & Management", "Communication", "Sales & Negotiation",
                                                    "Customer Service", "Artificial Intelligence", "Human Resources")])
    + f'<p>{kb.ext(COURSES, "View all training categories", X + "-link")}</p>')
sec("founder", "Meet the founder", "Sancy Suraj, Founder and CEO", None,
    cards([("Memory sport", "Represented Singapore at the World Memory Championship"),
           ("World record", "Guinness World Record, 160-colour sequence")])
    + f'<p>{kb.ext(FOUNDER, "Read the full founder profile", X + "-link")}</p>')
FAQS = [(f"Question {i}?", "The answer, from KTI's published information.") for i in range(1, 11)]
sec("faq", "FAQ", "What should organisations look for in a training provider?", None,
    "".join(ks.faq(X, i + 1, q, a) for i, (q, a) in enumerate(FAQS)))
sec("cta", "Next step", "Ready to build a stronger team?", None, BUTTONS + ks.img(X, UP, "IMG-03", PHOTOS["IMG-03"], "12/5"))

CSS = ks.base_css(X, D["VARS"], D["ROT"]) + CSS
if EL:                                # Elementor: the site's own footer is the global one
    n = ks.write_page(OUT, X, CSS, H, ks.base_js(X), attrs=" data-site-footer")
else:                                 # Avada: the global footer in-page (shared/rules/core/footer.md)
    CATS = [(name, COURSES) for name in ks.FOOT_CATEGORIES]   # replace each URL with its page or hub tab
    H.append(ks.site_footer(X, S, CATS))
    CSS += ks.footer_css(X, f'var(--{D["ROT"][0]})')
    n = ks.write_page(OUT, X, CSS, H, ks.base_js(X))
print(f"{OUT}: {n} bytes ({'Elementor: one HTML widget' if EL else 'Avada Code Block'})")
