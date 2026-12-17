#!/usr/bin/env python3
"""Malaysia · Leadership mother page ("Leadership Training Courses in Malaysia", products/motherpages-leadership).

  python3 -I countries/Malaysia/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/malaysia-motherpages-leadership.html

Stage 2, 2026-12-17, for the section map approved 2026-12-17 (user: "section map approved", every default of its
14 open questions). An ELEMENTOR site (Astra): ONE HTML widget (no form: every enquiry button → the Contact page /contact/
in a new tab, product rule 2026-12-14), no markers (kti.elCreate / kti.elPut encode it). The site's footer is only a ©
line, so the page carries the global KTI footer (kti_starter.site_footer) and hides the site's line (#colophon) on this
page only (checklist row 22, the Mauritius rule; Q12).
- the WORDS: the checklist's 21 sections in its order, the live page 10378's 44 courses (course-catalogue.md, Columbia's
  5 areas: user, §5 = Columbia's directory), "half a day to 5 days", its 34 cities, the 3 knowlesti.sg reviews Columbia
  quotes word for word; the mock-ups' wording elsewhere (section-map.md); no statistics, no trust line, no brochure band,
  no article links; UK spelling.
- the LOOK (DESIGN.md): each section drawn from its Malaysia mock-up section (deep-green hero with the photo faded in on
  the right, off-white / pale mint / warm cream bands, gold-brown eyebrows behind a gold bar, white cards with pastel
  heads, deep-green card bands with a gold lattice corner, the deep-green CTA over the KL skyline), in Columbia's finish
  (cards, subgrid rows, slim course footers, the accordion directory, the FAQ's two columns of five, the Elementor widget
  fix); Newsreader 800 headings (U31, measured 2026-12-17), Inter everywhere else; every icon from the shared Style D
  library (kti_cardart) in the mock-ups' green · gold · blue · purple rotation; card photo banners are icon banners
  (user, 2026-12-17); every bottom row with text and a button is a card band (user, 2026-12-17).
Site facts from DOMAIN.md, the catalogue from course-catalogue.md, the palette from DESIGN.md → Build values.
The names kti_mother reads (P, BIG, NG, FIXED, TV, FONTS, _hex, _out, _hls, recolour_hex, recolour_rgba) stay literal.
"""
import colorsys, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_cardart as ca

S = kb.site(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country             # "Malaysia"
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
CONTACT = SITE + "/contact/"                # DOMAIN.md → Contact 153 (/contact-us/ is 404: never linked)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"   # no reviews page on this site (DOMAIN.md)
ext = kb.ext
X = "ml"

# ---------------------------------------------------------------- palette (DESIGN.md → Build values)
_dm = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
D = {k: json.loads(v) for k, v in re.findall(r"^\| `(\w+)` \| `(.+?)` \|", _dm, flags=re.M)}
VARS, ROT, TONES = D["VARS"], D["ROT"], D["TONES"]

# ---------------------------------------------------------------- courses (course-catalogue.md: the only source)
AREAS, COURSES = [], {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "course-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    desc = next(l for l in lines if l.strip() and not l.startswith("|"))
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    cs = [dict(name=r[0], level=r[1], url=SITE + r[2].strip("`"), line=r[3]) for r in rows]
    assert len(cs) == int(m.group(2)), head_
    AREAS.append(dict(name=m.group(1), line=desc.strip(), courses=cs))
    for c in cs:
        COURSES[c["name"]] = c
N = len(COURSES)
assert N == 44 and len(AREAS) == 5, (N, len(AREAS))
C = COURSES.__getitem__
CITIES = [c.strip() for c in re.sub(r"\s*\([^)]*\)", "", S.field("cities")).split(":", 1)[1].split(",")]
assert len(CITIES) == 34 and CITIES[0] == "Kuala Lumpur", (len(CITIES), CITIES[:3])

# ---------------------------------------------------------------- photos (stand-ins, section map → Photos; Stage 4 replaces them)
PHOTOS = {"IMG-01": ("2026/12/about-us-malaysia-hero.webp", 32848, 1344, 896, "50% 40%"),      # §1 hero: a facilitator and leaders (unused on the site)
          "IMG-02": ("2026/10/kuala-lumpur-skyline-light.webp", 28760, 1000, 1200, "50% 62%"),  # §11 band: KL by day (Q11)
          "IMG-03": ("2026/10/kuala-lumpur-skyline-dusk.webp", 28756, 2400, 900, "30% 50%")}    # §21 CTA: KL at dusk (Q11)


def pic(slot, cls="ml-img", hero=False):
    """A photo slot. D11: a 1×1 GIF on phones (≤767px), so it is not downloaded there. Stand-in: data-standin."""
    src, mid, w, h, pos = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


# ---------------------------------------------------------------- line icons (arrows, chevrons, ticks; kti_mother reads P)
P = {
 "check": '<path d="M20 6L9 17l-5-5"/>',
 "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "bolt": '<path d="M13 2L3 14h9l-1 8 10-12h-9z"/>',
 "sliders": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
 "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "headset": '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "chart": '<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
 "cap": '<path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
 "book": '<path d="M2 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H2zM22 4h-7a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h8z"/>',
 "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 12h.01M12 12h.01M15.5 12h.01"/>',
}

BIG = {}   # no picture-card banners on this page


def BIGI(k, size=64):
    return ""


def L(name, size=18, sw=2.2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')


def _mix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * t + int(b[i:i + 2], 16) * (1 - t)):02X}" for i in (0, 2, 4))


def I(name, tone, size=40, bg="#fff"):
    """A Style D library icon (shared/icons, kti_cardart) in a tone: g the tone, a paler tone, bg the colour behind it."""
    g = TONES[tone][0]
    return (f'<svg class="ml-ico" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, _mix(g, "#FFFFFF", .5), bg)}</svg>')


def tint(t):
    return TONES[t][1]


TV = {t: t for t in ("green", "gold", "blue", "purple", "orange")}
LVT = {"Foundation": "green", "Intermediate": "blue", "Advanced": "purple"}     # the mock-ups' level chips
LVN = {"Foundation": 1, "Intermediate": 2, "Advanced": 3}


def lv(level):
    """A level chip: three rising bars, as many filled as the level."""
    t, n = LVT[level], LVN[level]
    bars = "".join(f'<rect x="{1 + k * 5}" y="{9 - k * 3}" width="3.4" height="{5 + k * 3}" rx="1" fill="currentColor" opacity="{1 if k < n else .3}"/>' for k in range(3))
    return f'<span class="ml-chip t-{t}"><svg width="14" height="14" viewBox="0 0 15 15" aria-hidden="true">{bars}</svg>{level}</span>'


def pill(text, t):
    return f'<span class="ml-pill t-{t}">{text}</span>'


def head(eye, h2, lead=None):
    return (f'<div class="ml-head"><p class="ml-eye">{eye}</p><h2 class="ml-h2">{h2}</h2>'
            + (f'<p class="ml-lead">{lead}</p>' if lead else "") + "</div>")


def btn(href, text, cls="ml-btn"):
    label = f'{text}{L("arrow", 18)}'
    return f'<a class="{cls}" href="{href}">{label}</a>' if href.startswith("#") else ext(href, label, cls)


LAT = '<span class="ml-lat" aria-hidden="true"></span><span class="ml-lat ml-lat--br" aria-hidden="true"></span>'


def band(title, line, text, href):
    """A card band (D8): deep green, the gold lattice corners (Q4), serif title, a thin divider, the line, the gold button
    right; no photo or skyline art (Columbia rule)."""
    return f'<div class="ml-band">{LAT}<b class="ml-band__t">{title}</b><span class="ml-band__l">{line}</span>{btn(href, text)}</div>'


def ticks(items, cls="ml-ticks"):
    return f'<ul class="{cls}">' + "".join(f'<li>{L("check", 18, 3)}<span>{x}</span></li>' for x in items) + "</ul>"


def dots(items, cls="ml-dots"):
    """Ticks in filled green circles (the mock-ups' outcome and benefit ticks)."""
    return f'<ul class="{cls}">' + "".join(f'<li><span class="ml-dot">{L("check", 13, 3.4)}</span><span>{x}</span></li>' for x in items) + "</ul>"


H = []


def sec(sid, body, bg="w", cls=""):
    H.append(f'<section id="ml-{sid}" class="ml-section ml-bg-{bg}{(" " + cls) if cls else ""}"><div class="ml-wrap">{body}</div></section>')


# ================================================================ §1 HERO (1-s01: deep-green gradient, copy left, the photo right faded into the
# green, the gold lattice corners, one white strip of 4 fact tiles at the foot; the trust line dropped: no published figure, Q2)
hfacts = [("cap", "green", f"{N} Courses", ""), ("people", "gold", "All Levels", ""),
          ("monitor", "blue", "3 Formats:", "Onsite / Virtual / Blended"), ("gears", "green", "Customised to", "Your Organisation")]
H.append(f'''<section id="ml-hero" class="ml-hero"><div class="ml-hero__ph" data-img="IMG-01">{pic("IMG-01", "ml-hero__img", hero=True)}</div>{LAT}
<div class="ml-wrap"><div class="ml-hero__copy"><p class="ml-eye ml-eye--g">Leadership development for Malaysian organisations</p>
<h1 class="ml-h1">Leadership Training Courses <span>in {COUNTRY}</span></h1>
<p class="ml-hero__sub">Build Better Leaders. Drive Real Business Results.</p>
<p class="ml-hero__p">Practical leadership training for organisations in {COUNTRY} to develop confident leaders, stronger teams and higher performance, from emerging supervisors to senior leaders.</p>
<div class="ml-btns">{btn("#ml-catalogue", "Browse All Courses")}{ext(CONTACT, "Help Me Choose a Course", "ml-btn ml-btn--ring")}</div></div>
<ul class="ml-hfacts">{"".join(f'<li><span class="ml-ring t-{t}">{I(i, t, 30, tint(t))}</span><span><b>{a}</b>{f"<small>{b}</small>" if b else ""}</span></li>' for i, t, a, b in hfacts)}</ul></div></section>''')

# ================================================================ §2 WHAT (1-s02/03: off-white; 3 paragraphs left, 2 × 2 tinted capability cards
# right; one white strip of 6 facts with thin dividers; the "Available courses" link with a book icon)
caps = [("summit", "green", "Lead Yourself", "Build self-awareness, resilience and confidence."),
        ("people", "gold", "Lead a Team", "Motivate, align and bring out the best in others."),
        ("column-chart", "blue", "Develop Others", "Coach, support and grow future leaders."),
        ("cycle", "purple", "Lead Change", "Navigate change, drive adoption and keep teams moving forward.")]
facts = [("target", "green", "Best For", "Managers, team leaders and people in leadership roles."),
         ("trophy", "gold", "Common Goals", "Build leadership skills, strengthen team performance and solve people challenges."),
         ("layers", "blue", "Learning Levels", "Emerging, experienced and senior leaders."),
         ("calendar", "orange", "Typical Duration", "Half a day to 5 days, depending on the course."),
         ("monitor", "purple", "Delivery Options", "Onsite, virtual (live) or blended learning."),
         ("gears", "green", "Customisation", "Can be tailored to your team, industry and business goals.")]
sec("what", f'''<div class="ml-what"><div class="ml-what__copy">{head("Leadership, explained", "What Is Leadership Training for Organisations?")}
<p><b>Leadership training for organisations</b> builds the mindset, capabilities and practical skills leaders need to lead people, drive performance and create a positive, high-trust workplace.</p>
<p>It helps organisations develop leaders at every level, from new and emerging leaders to experienced managers and senior leaders, so they can lead with clarity, confidence and impact.</p>
<p>Through practical, real-world learning, your leaders gain the tools to build stronger teams, solve people challenges and deliver sustainable business results in the Malaysian context.</p></div>
<ul class="ml-caps">{"".join(f'<li class="ml-cap t-{t}">{I(i, t, 56, tint(t))}<span><b>{h}</b><small>{q}</small></span></li>' for i, t, h, q in caps)}</ul></div>
<ul class="ml-facts">{"".join(f'<li class="t-{t}"><p class="ml-facts__h">{I(i, t, 34)}<b>{h}</b></p><span>{q}</span></li>' for i, t, h, q in facts)}</ul>
<p class="ml-more">{L("book", 24, 2)}<a class="ml-link" href="#ml-catalogue"><b>Available courses:</b> {N} courses across {len(AREAS)} capability <span class="ml-nw">areas{L("arrow", 18)}</span></a></p>''', "w")

# ================================================================ §3 PROBLEMS (1-s03/04: pale mint; 6 white cards 3-up: tag pill, icon left behind a
# thin rule, the problem, a 2-line line, the slim course footer (Columbia rule); the deep-green card band)
probs = [("people", "green", "New Leaders", "New managers are struggling to lead with confidence.", "Build the core leadership skills and mindset for a strong start.", "Leadership Skills for New Managers"),
         ("org-chart", "blue", "Team Effectiveness", "Delegation is weak and work still bottlenecks at you.", "Learn to delegate well, build trust and give your team real ownership.", "Delegation and Empowerment"),
         ("chat", "orange", "People &amp; Communication", "Difficult conversations are being avoided.", "Practical techniques for clear and respectful conversations.", "Leadership Communication"),
         ("clipboard", "purple", "Team Accountability", "Team accountability is low and follow-through is inconsistent.", "Set clear expectations and build a culture of accountability.", "Performance Management"),
         ("cycle", "green", "Change Leadership", "There is resistance to change or new initiatives.", "Learn to lead change, engage your team and build buy-in.", "Change Management and Leadership"),
         ("column-chart", "blue", "Strategic Leadership", "The team is too focused on day-to-day and lacks the bigger picture.", "Build strategic thinking, clear priorities and long-term focus.", "Strategic Leadership")]


def pcard(i, t, tag, q, line, foot):
    return (f'<li class="ml-card ml-pc t-{t}"><div class="ml-pc__top">{pill(tag, t)}</div>'
            f'<div class="ml-pc__b"><span class="ml-pc__ic">{I(i, t, 48)}</span><div><h3>{q}</h3><p>{line}</p></div></div>{foot}</li>')


def cfoot(c):
    return ext(C(c)["url"], f'<span class="ml-pc__l"><small>Recommended course</small><b>{c}</b></span><span class="ml-pc__go">{L("arrow", 16)}</span>', "ml-pc__f")


sec("problems", head("Start with the leadership problem", "What Are You Trying to Fix in Your Team?",
                     "Pick the challenge that sounds most like your team today; each one points to a course that tackles it.")
    + f'<ul class="ml-g3 ml-pcs">{"".join(pcard(i, t, tag, q, line, cfoot(c)) for i, t, tag, q, line, c in probs)}</ul>'
    + band("Not sure which course is right?", "Tell us your goals and we’ll recommend the most suitable leadership courses for your team.", "Get a Recommendation", CONTACT), "t")

# ================================================================ §4 FEATURED (2-s01: off-white; 6 white cards 3-up: area pill, big icon left + serif
# title + 2 lines, an audience · level row between rules, the slim "View Course" footer; no photo banner in this mock-up)
feat = [("summit", "green", "Foundations of Leadership", "Build the core mindset, skills and confidence to lead effectively.", "New Leaders"),
        ("chat", "blue", "Leadership Communication", "Communicate with clarity and influence to drive action.", "Team Leaders"),
        ("people", "gold", "Delegation and Empowerment", "Assign work well, build ownership and grow your team.", "Managers"),
        ("target", "purple", "Strategic Leadership", "Think strategically and turn plans into results.", "Senior Leaders"),
        ("cycle", "green", "Change Management and Leadership", "Lead change with clarity and bring your people with you.", "Change Leaders"),
        ("plant", "blue", "Coaching and Mentoring Skills", "Coach and mentor your team so they grow in confidence.", "Managers")]
AREA_OF = {c["name"]: a["name"] for a in AREAS for c in a["courses"]}


def fcard(i, t, c, line, aud):
    inner = (f'<span class="ml-fc__top">{pill(AREA_OF[c], t)}</span>'
             f'<span class="ml-fc__b">{I(i, t, 64)}<span><b class="ml-fc__t">{c}</b><small class="ml-fc__d">{line}</small></span></span>'
             f'<span class="ml-meta"><span>{I("people", "gold", 26)}<span><small>Audience:</small>{aud}</span></span>'
             f'<span>{I("layers", "green", 26)}<span><small>Level:</small>{C(c)["level"]}</span></span></span>'
             f'<span class="ml-fc__go">View Course{L("arrow", 16)}</span>')
    return '<li class="ml-fcli">' + ext(C(c)["url"], inner, f"ml-card ml-fc t-{t}") + "</li>"


sec("featured", head("Popular leadership programmes", "Featured Leadership Courses",
                     f"Six courses organisations in {COUNTRY} ask for most, from first leadership steps to strategy and change.")
    + f'<ul class="ml-g3 ml-fcs">{"".join(fcard(*f) for f in feat)}</ul>', "w")

# ================================================================ §5 CATALOGUE = Columbia's directory (user, 2026-12-17): the accordion, first
# open, one at a time; course cards 4-up with a simple icon banner and the level chip, 2-line lines, "View course" footer
AREA = [("summit", "green"), ("gears", "blue"), ("chess", "purple"), ("people", "gold"), ("column-chart", "blue")]


def ccard(c, t, i):
    return ("<li>" + ext(c["url"], f'<span class="ml-cc__ban">{I(i, t, 32, tint(t))}{lv(c["level"])}</span><b>{c["name"]}</b><small>{c["line"]}</small><span class="ml-cc__go">View course{L("arrow", 16)}</span>', "ml-cc")
            .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")


acc = []
for k, a in enumerate(AREAS):
    i, t = AREA[k]
    op = k == 0
    acc.append(f'<li class="ml-area t-{t}{" is-open" if op else ""}"><h3 class="ml-area__h"><button type="button" class="ml-area__bar" id="ml-ab{k + 1}" '
               f'aria-expanded="{"true" if op else "false"}" aria-controls="ml-ap{k + 1}"><span class="ml-area__ic">{I(i, t, 34, "#fff")}</span>'
               f'<span class="ml-area__n">{a["name"]}<small>{a["line"]}</small></span>'
               f'<span class="ml-count">{len(a["courses"])} Courses</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></button></h3>'
               f'<div class="ml-area__p" id="ml-ap{k + 1}" role="region" aria-labelledby="ml-ab{k + 1}"{"" if op else " hidden"}>'
               f'<ul class="ml-ccs">{"".join(ccard(c, t, i) for c in a["courses"])}</ul></div></li>')
sec("catalogue", head("Explore the full leadership portfolio", "Browse All Leadership Courses",
                      f"{N} leadership courses across {len(AREAS)} capability areas. Open an area, then any course for its objectives, outline and delivery options.")
    + f'<ul class="ml-acc">{"".join(acc)}</ul>', "c")

# ================================================================ §6 PATHWAYS (2-s03/04: off-white; 3 cards with a tinted head (icon, title,
# promise), the "Your 3-step course pathway" bar, 3 numbered gold dots on a line with real courses of the card's own level
# (product rule 2026-12-16; no level chips), one level footer each; the "Course levels at a glance" strip (no band, U39)
paths = [("people", "green", "New Leaders", "For newly promoted leaders or those moving into a leadership role for the first time.", "Foundation",
          ["Foundations of Leadership", "Transitioning to Leadership", "Leadership Skills for New Managers"]),
         ("users", "blue", "Established Managers", "For managers with leadership experience who want to strengthen performance, influence and team results.", "Intermediate",
          ["Leadership Communication", "Delegation and Empowerment", "Change Management and Leadership"]),
         ("trophy", "purple", "Senior Leaders", "For senior managers and leaders who drive strategy, transformation and long-term organisational growth.", "Advanced",
          ["Strategic Leadership", "Transformational Leadership", "Adaptive Leadership"])]
for *_, level, cs in paths:
    assert all(C(c)["level"] == level for c in cs), (level, cs)


def path(i, t, h, p, level, cs):
    ic = I(i, t, 48, tint(t)) if i != "users" else I("people", t, 48, tint(t))
    rows = "".join(f'<li><span class="ml-num">{n}</span>' + ext(C(c)["url"], f'<b>{c}</b><small>{C(c)["line"]}</small>', "ml-path__c") + "</li>" for n, c in enumerate(cs, 1))
    return (f'<li class="ml-card ml-path t-{t}"><div class="ml-path__top">{ic}<div><h3>{h}</h3><p>{p}</p></div></div>'
            f'<p class="ml-path__bar">Your 3-step course pathway</p><ol>{rows}</ol><p class="ml-path__f"><span>Level</span>{lv(level)}</p></li>')


legend = [("Foundation", "layers", "green", "Build core leadership knowledge and confidence."),
          ("Intermediate", "layers", "blue", "Apply and deepen leadership skills in real situations."),
          ("Advanced", "layers", "purple", "Tackle complex challenges, lead change and drive organisation-wide impact.")]
sec("pathways", head("Choose your leadership journey", "Who It’s For and Where to Start",
                     "Three starting points, matched to where your leaders are today. Each lists three courses of its level to begin with.")
    + f'<ul class="ml-g3 ml-paths">{"".join(path(*p) for p in paths)}</ul>'
    + '<div class="ml-legend"><b>Course levels at a glance:</b><ul>' + "".join(f'<li class="t-{t}">{I(i, t, 34)}<span><b>{n}</b>{d}</span></li>' for n, i, t, d in legend) + "</ul></div>", "w")

# ================================================================ §7 COMPARE (3-s01/02: pale mint; tinted column heads (icon + course), row labels
# with tinted icons; phones: 4 stacked cards)
cmp = [("Foundations of Leadership", "summit", "green", "When you are new to leading others or want a strong foundation.", "Build an essential leadership mindset, skills and practices.", "New and emerging leaders across all functions."),
       ("Building Your Leadership Identity", "people", "gold", "When you want to lead with greater clarity, confidence and authenticity.", "Strengthen your leadership identity, values and personal style.", "Leaders who want to lead more intentionally and consistently."),
       ("Delegation and Empowerment", "column-chart", "blue", "When you need to give your team more ownership and reduce bottlenecks.", "Build the skills and confidence to delegate effectively and develop your people.", "Team leaders and managers who want to grow team capability and ownership."),
       ("Strategic Leadership", "cycle", "purple", "When you are ready to think more broadly, set direction and drive long-term impact.", "Develop a bigger-picture, forward-looking leadership approach.", "Senior leaders and high-potential leaders preparing for greater responsibility.")]
RQ = [("Level", "cap", "green"), ("When to Choose", "calendar", "orange"), ("Main Purpose", "target", "blue"), ("Best For", "people", "purple")]


def cval(k, c, when, purpose, best):
    return [lv(C(c)["level"]), when, purpose, best][k]


thead = '<tr><td class="ml-cmp__corner"></td>' + "".join(
    f'<th scope="col" class="t-{t}">' + ext(C(c)["url"], f'{I(i, t, 44, tint(t))}<span>{c}</span>') + "</th>" for c, i, t, *_ in cmp) + "</tr>"
tbody = "".join(f'<tr><th scope="row" class="t-{rt}"><span>{I(ri, rt, 30, tint(rt)) if ri != "cap" else f"<span class=ml-cmp__cap>{L(ri, 24, 2)}</span>"}{rk}</span></th>'
                + "".join(f"<td>{cval(k, c, *v)}</td>" for c, i, t, *v in cmp) + "</tr>" for k, (rk, ri, rt) in enumerate(RQ))
cards = "".join(f'<li class="ml-card ml-cmpc t-{t}">' + ext(C(c)["url"], f'{I(i, t, 34, tint(t))}<b>{c}</b>', "ml-cmpc__h") + "<dl>"
                + "".join(f"<div><dt>{rk}</dt><dd>{cval(k, c, *v)}</dd></div>" for k, (rk, *_r) in enumerate(RQ)) + "</dl></li>" for c, i, t, *v in cmp)
sec("compare", head("Course comparison", "Compare Popular Courses", "Four of the most requested courses side by side, to help you shortlist.")
    + f'<div class="ml-cmp"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="ml-cmpcs">{cards}</ul>', "t")

# ================================================================ §8 JOURNEY (3-s02: off-white; 5 tinted step cards under numbered deep-green dots on
# a gold line; the Outcomes panel right (green head with the gold lattice corner, 6 ticks written as aims)
steps = [("mindset", "green", "Understand", "Build self-awareness and recognise your leadership impact."),
         ("people", "gold", "Lead", "Apply core leadership skills to guide and inspire others."),
         ("org-chart", "blue", "Manage", "Drive focus, prioritise work and get the best from your team."),
         ("plant", "purple", "Develop", "Grow the capability, confidence and ownership of your people."),
         ("summit", "green", "Transform", "Lead change, create lasting improvements and greater impact.")]
outs = ["Stronger delegation and ownership across the team", "Clearer and more effective communication", "Better accountability and follow-through",
        "Stronger team performance", "Greater readiness for change and new opportunities", "Confidence to coach and develop others"]
sec("journey", '<div class="ml-jgrid"><div>' + head("Development pathway", "The Leadership Development Journey",
                                                     "A practical, step-by-step journey that builds essential leadership capabilities, from greater self-awareness to leading lasting change.")
    + '<ol class="ml-js">' + "".join(f'<li class="t-{t}"><span class="ml-js__n">{n}</span>{I(i, t, 48, tint(t))}<h3>{h}</h3><p>{p}</p></li>' for n, (i, t, h, p) in enumerate(steps, 1)) + "</ol></div>"
    + f'<div class="ml-card ml-panel"><p class="ml-panel__h">{LAT}{I("target", "gold", 34, "#02382F")}<b>Outcomes</b></p>{dots(outs)}'
    + '<p class="ml-note">What the programmes aim for; results depend on each organisation.</p></div></div>', "w")

# ================================================================ §9 SKILLS (3-s03: warm cream; 6 white cards 3-up: stage pill, icon left behind a thin
# rule, title, line, a level chip; the card band "From Knowledge to Capability.")
skills = [("mindset", "green", "Stage 1: Self", "Self-Awareness", "Know your strengths, blind spots and leadership style.", "Foundation"),
          ("people", "gold", "Stage 2: Team", "Delegation &amp; Accountability", "Delegate with confidence and build a culture of ownership.", "Intermediate"),
          ("column-chart", "blue", "Stage 3: Performance", "Performance Conversations", "Hold constructive conversations that build clarity and trust.", "Intermediate"),
          ("handshake", "purple", "Stage 4: People", "Collaboration &amp; Influence", "Build strong relationships, gain buy-in and work together.", "Intermediate"),
          ("shield-check", "green", "Stage 5: Values", "Ethical Leadership", "Make sound, values-driven decisions and lead with integrity.", "Foundation"),
          ("bulb", "orange", "Stage 6: Change", "Innovation &amp; Change", "Stay open to new ideas and help your team adapt and grow.", "Advanced")]
sec("skills", head("Core leadership capabilities", "Leadership Skills &amp; Capabilities",
                   "Build a well-rounded leadership toolkit with key skills and capabilities that make a real difference at work.")
    + f'<ul class="ml-g3 ml-pcs">{"".join(pcard(i, t, tag, q, line, f"<p class=ml-pc__lv>{lv(l)}</p>") for i, t, tag, q, line, l in skills)}</ul>'
    + band("From Knowledge to <em>Capability.</em>", "Apply practical leadership skills at work and turn insights into lasting results for your team.",
           "Explore Leadership Courses", "#ml-catalogue"), "c")

# ================================================================ §10 APPLICATIONS (4-s01: off-white; 6 cards 3-up with a tinted head (icon + serif
# function name), 4 ticks; the centred gold button + 1 line: a button alone, no band (U39, §9 has one))
apps = [("people", "green", "HR", ["Coach and develop employees.", "Build a positive, high-trust culture.", "Handle people challenges with confidence.", "Drive engagement and retention."]),
        ("coins", "blue", "Finance", ["Influence and align stakeholders.", "Lead change (e.g. new systems, processes).", "Make structured, confident decisions.", "Build a performance- and accountability-focused team."]),
        ("column-chart", "gold", "Sales &amp; Marketing", ["Set a clear direction and sales priorities.", "Motivate and energise the team.", "Lead customer-focused initiatives.", "Balance short-term results and long-term growth."]),
        ("gears", "purple", "Operations", ["Improve teamwork and cross-functional coordination.", "Drive process improvements and efficiency.", "Solve problems and remove roadblocks.", "Keep the team focused on quality and delivery."]),
        ("headset", "green", "Customer Service", ["Lead a service-oriented, solutions-focused team.", "Handle difficult situations with confidence.", "Build empathy and stronger customer relationships.", "Drive continuous service improvement."]),
        ("target", "blue", "Leadership &amp; Strategy", ["Set and communicate a clear vision.", "Align and mobilise people around key goals.", "Make timely, well-informed decisions.", "Lead change and drive long-term business results."])]
sec("applications", head("Workplace applications", "Leadership in Everyday Work",
                         "Leadership skills create real impact across different functions. Here are examples of how they apply in your area.")
    + '<ul class="ml-g3">' + "".join(f'<li class="ml-card ml-app t-{t}"><div class="ml-app__h">{I(i, t, 44, tint(t))}<h3>{h}</h3></div>{ticks(b)}</li>' for i, t, h, b in apps) + "</ul>"
    + f'<div class="ml-centre">{ext(CONTACT, "Discuss Your Use Cases" + L("arrow", 18), "ml-btn ml-btn--wide")}</div>'
    + '<p class="ml-centre__p">Tell us where your leaders work and what they need to do better.</p>', "w")

# ================================================================ §11 IN MALAYSIA (4-s02: pale mint; 4 tinted cards in a row (icon, title, line); the
# skyline band: IMG-02 left, a curved deep-green panel right with 2 real fact tiles (Q2: no 1,000+ / 30+); no map)
loc = [("factory", "green", "Industry-Relevant Examples", "Scenarios drawn from key Malaysian industries."),
       ("people", "gold", "Leading Across Cultures", "Lead inclusive teams in a multicultural workplace."),
       ("medal", "purple", "Expertise Matching", "Trainers matched to your industry and goals."),
       ("map-pin", "blue", "Regional Reach", "Klang Valley, Penang, Johor, Sabah and Sarawak.")]
sec("local", head("The Malaysia context", f"Leadership Training for {COUNTRY}",
                  f"Practical, relevant and grounded in the realities of doing business in {COUNTRY}.")
    + '<ul class="ml-g4 ml-locs">' + "".join(f'<li class="ml-loc t-{t}">{I(i, t, 48, tint(t))}<span><b>{h}</b><small>{p}</small></span></li>' for i, t, h, p in loc) + "</ul>"
    + f'<div class="ml-sky"><div class="ml-sky__ph" data-img="IMG-02">{pic("IMG-02", "ml-sky__img")}</div>'
      f'<div class="ml-sky__panel">{LAT}<p>{L("users", 34, 1.8)}<b>{N}</b><span>Leadership Courses</span></p>'
      f'<p>{L("cap", 34, 1.8)}<b>{len(CITIES)}</b><span>Cities Across {COUNTRY}</span></p></div></div>', "t")

# ================================================================ §12 DELIVERY (4-s03: off-white; 5 step cards with tinted icon heads, numbered pills
# and gold arrows; "What You Can Expect" panel right (green head, gold ticks, bold lead words), 7)
dsteps = [("book", "green", "Explain", "Understand key concepts and established frameworks."),
          ("monitor", "blue", "Demonstrate", "See how the skills work through real examples."),
          ("people", "gold", "Practise", "Build your skills with guided exercises and team activities."),
          ("column-chart", "purple", "Apply", "Use the tools on your own workplace situations and challenges."),
          ("cycle", "green", "Reflect", "Review key takeaways and plan your next steps.")]
expect = [("Practical tools", "you can use immediately."), ("Interactive activities", "that build real skills."),
          ("Discussion and peer learning", "for new perspectives."), ("Application planning", "to take learning back to work."),
          ("Workplace relevance,", "tailored to your roles and business goals."), (f"Onsite across {COUNTRY},", "live virtual or blended."),
          ("A clear next step", "after every session.")]
assert len(expect) == 7
sec("delivery", '<div class="ml-dgrid"><div>' + head("The training experience", "How Training Is Delivered",
                                                      "A practical, hands-on learning journey that builds skills, confidence and real workplace impact.")
    + '<ol class="ml-ds">' + "".join(f'<li class="ml-card t-{t}"><span class="ml-ds__h">{I(i, t, 44, tint(t))}<span class="ml-ds__n">{n}. {h}</span></span><p>{p}</p></li>'
                                     for n, (i, t, h, p) in enumerate(dsteps, 1)) + "</ol></div>"
    + f'<div class="ml-card ml-panel"><p class="ml-panel__h">{LAT}{I("target", "gold", 34, "#02382F")}<b>What You Can Expect</b></p>'
    + '<ul class="ml-gticks">' + "".join(f'<li>{L("check", 18, 3)}<span><b>{a}</b> {b}</span></li>' for a, b in expect) + "</ul></div></div>", "w")

# ================================================================ §13 FORMATS (5-s01/02: warm cream; the table: format with a tinted icon · duration ·
# best for · delivery chips · key benefits with green ticks; no prices; stacked on phones; the card band)
fmts = [("coffee", "gold", "Lunch &amp; Learn", "60–90 mins", "Awareness, bite-sized learning and quick team inspiration.", "Short, focused and easy to fit into a busy schedule."),
        ("hourglass", "purple", "Half-Day", "~3–4 hours", "Targeted skills, tools or practical techniques.", "Focused learning with quick, practical takeaways."),
        ("calendar", "blue", "1-Day", "~6–7 hours", "Core skills, essential frameworks and hands-on practice.", "A comprehensive and balanced learning experience."),
        ("calendar", "green", "2-Day", "~12–14 hours <small>(over 2 days)</small>", "Deeper learning, extensive practice and real-world application.", "More time for skill building, practice and team application."),
        ("layers", "blue", "Multi-Session", "Flexible <small>(e.g. 3–6 sessions)</small>", "Sustained learning, behaviour change and capability building over time.", "Reinforces learning with application, reflection and follow-up."),
        ("tools", "green", "Custom Pathway", "Flexible <small>(based on needs)</small>", "Organisations with specific goals, roles or capability gaps.", "Fully tailored in scope, duration and learning journey.")]
DL = [("Onsite", "green"), ("Virtual", "blue"), ("Blended", "purple")]
FH = [("Programme Format", None, None), ("Duration", "clock", "green"), ("Best For", "people", "gold"), ("Delivery Options", "monitor", "green"), ("Key Benefits", "star", "gold")]
trs = "".join(f'<tr><th scope="row"><span class="ml-fmt__f"><span class="ml-sq t-{t}">{I(i, t, 28, tint(t))}</span>{f}</span></th><td>{du}</td><td>{bf}</td>'
              f'<td><span class="ml-dl">{"".join(pill(*x) for x in DL)}</span></td><td><span class="ml-fmt__k"><span class="ml-dot">{L("check", 12, 3.4)}</span>{kb_}</span></td></tr>'
              for i, t, f, du, bf, kb_ in fmts)
ths = "".join(f'<th scope="col">' + (f'<span class="ml-fmt__th">{I(ic, it, 26, "#E6F2EB")}{h}</span>' if ic else h) + "</th>" for h, ic, it in FH)
sec("formats", head("Plan the right learning approach", "Programme Formats &amp; Duration", "Six formats, from a lunchtime session to a custom pathway over several months.")
    + f'<div class="ml-fmt"><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>'
    + band("Help Me Choose the Right Format.", "Not sure which format fits your goals, team and timeline? Let’s find the best option together.", "Get a Recommendation", CONTACT), "c")

# ================================================================ §14 STANDARD VS CUSTOMISED (5-s02/03: off-white; 2 list cards (mint head "What Stays
# Standard", cream head "What We Customise", green ticks, 5 + 5); a white strip of 5 points; the centred gold button → Customized)
std = ["Established course frameworks and learning flow.", "Essential content, tools and practical activities.", "Consistent learning quality and experience.",
       "Ideal for common leadership and people development needs.", "Delivered by an experienced facilitator."]
cus = ["Content focus, examples and case studies to fit your context.", "Roles, levels and team dynamics (e.g. new managers, senior leaders).",
       "Industry, organisational priorities and current challenges.", "Learning activities, tools and outputs to meet your specific goals.", "Timing, format and session length."]
five = [("target", "green", "Contextualise", "Tailor to your business reality."), ("people", "gold", "Personalise", "Adapt for your people, roles and leadership levels."),
        ("map-pin", "blue", "Localise", "Use relevant Malaysian examples and practices."), ("chain", "purple", "Align", "Connect to your strategy and priorities."),
        ("column-chart", "green", "Measure", "Define meaningful learning outcomes.")]
sec("custom", head("Flexible options for different needs", "Standard vs Customised", "Run a course as it stands, or let us shape it around your organisation.")
    + f'<div class="ml-std"><div class="ml-card ml-list t-green"><p class="ml-list__h">{I("layers", "green", 40, tint("green"))}<b>What Stays Standard</b></p>{dots(std)}</div>'
      f'<div class="ml-card ml-list t-gold"><p class="ml-list__h">{I("tools", "gold", 40, tint("gold"))}<b>What We Customise</b></p>{dots(cus)}</div></div>'
    + '<ul class="ml-five">' + "".join(f'<li class="t-{t}">{I(i, t, 40)}<span><b>{h}</b><small>{p}</small></span></li>' for i, t, h, p in five) + "</ul>"
    + f'<div class="ml-centre">{ext(CUSTOM, "Discuss Customised Training" + L("arrow", 18), "ml-btn ml-btn--wide")}</div>', "w")

# ================================================================ §15 FACILITATORS (5-s03/05: pale mint; 6 white cards 3-up (tinted icon tile, title,
# 2 lines); the italic closing line between gold laurels: no button drawn, no band)
facs = [("briefcase", "green", "Real Practitioner Experience", "Facilitators bring hands-on leadership and business experience, not just theory."),
        ("book", "blue", "Strong Subject Knowledge", "Deep expertise in leadership, people development and related disciplines."),
        ("lectern", "purple", "Skilled Facilitation", "Engaging, inclusive and practical sessions that drive real learning."),
        ("factory", "purple", "Industry Relevance", "Experience across a range of industries, applied to Malaysian workplaces."),
        ("gears", "gold", "Workplace Application", "A practical approach that helps participants apply what they learn on the job."),
        ("target", "green", "Alignment to Learning Goals", "Carefully matched to your programme objectives, team needs and desired outcomes.")]
laurel = I("laurel", "gold", 44, "#F1F7F3")
sec("facilitators", head("Expert facilitation, real-world impact", "The Right Expertise for Your Training Goals",
                         "Each programme is led by a facilitator chosen for your leaders, your sector and your goals.")
    + '<ul class="ml-g3 ml-facs">' + "".join(f'<li class="ml-card ml-fac t-{t}"><span class="ml-sq">{I(i, t, 36, tint(t))}</span><span><b>{h}</b><small>{p}</small></span></li>' for i, t, h, p in facs) + "</ul>"
    + f'<p class="ml-laurel">{laurel}<span>We match the right facilitators to your programme objectives, so your teams learn from experience, gain practical skills and create real workplace impact.</span>{laurel}</p>', "t")

# ================================================================ §16 TESTIMONIALS (6-s01: off-white; 3 quote cards (tinted quote mark, quote, rule,
# logo + organisation); no stars, portraits, invented reviewers, course pills or stat tiles (Q2, Q3); "Read All Reviews")
# The 3 knowlesti.sg reviews Columbia's page quotes, word for word (Q3); logos in this site's Media Library (200 × 200, shown at 56)
revs = [("Yes, the strategic frameworks shared are highly practical and worth learning for career growth.", "Nanyang Polytechnic", "2026/10/Nanyang-Polytechnic_Logo.webp", "green"),
        ("Yes, I would recommend it. Gaining a clear framework on communication styles is highly useful for de-escalating tough client situations", "Ministry of Education Singapore", "2026/10/Ministry-of-Education_Logo.webp", "blue"),
        ("Yes, definitely. because it offers highly practical insights that help you navigate your role and better manage relationships within your team.", "School of the Arts Singapore", "2026/10/School-of-Arts-Singapore_Logo.webp", "purple")]
sec("testimonials", head("Testimonials", "What Participants Say", "Feedback from participants in Knowles Training Institute programmes, published word for word on our reviews page.")
    + '<ul class="ml-g3 ml-quotes">' + "".join(f'<li class="ml-card ml-quote t-{t}"><span class="ml-qm" aria-hidden="true">“</span><blockquote><p>{q}</p></blockquote>'
                                               f'<p class="ml-quote__by"><img src="{UP}{logo}" alt="{who} logo" width="200" height="200" loading="lazy" decoding="async"><b>{who}</b></p></li>' for q, who, logo, t in revs) + "</ul>"
    + f'<div class="ml-centre ml-centre--link">{L("book", 24, 2)}{ext(REVIEWS, "Read All Reviews" + L("arrow", 18), "ml-link")}</div>', "w")

# ================================================================ §17 PRACTICE (6-s02/03: warm cream; 3 cards with a tinted Style D icon banner (icon +
# title + "Example programme" pill: user, 2026-12-17, no skyline photo) and 4 rows with coloured icons; example programmes,
# the Application rows written as what the programme is designed to do (no results claimed)
cases = [("people", "green", "Developing New Managers",
          ["Newly promoted managers lack leadership confidence and structure.", "First-time and new managers across multiple departments.",
           "A practical leadership programme focusing on mindset, people skills and team management.", "Designed to help managers lead with clarity, set clear expectations and handle team issues."]),
         ("org-chart", "blue", "Solving Delegation Challenges",
          ["Leaders are overburdened and struggle to delegate, leading to delays and team dependency.", "Team leaders and department heads.",
           "A delegation and ownership programme with practical tools, workflows and coaching practice.", "Built so leaders delegate with confidence, grow team ownership and free up time for strategic work."]),
         ("chat", "purple", "Improving Performance Conversations",
          ["Performance discussions are inconsistent, often avoided or focused only on problems.", "Managers and people leaders across the organisation.",
           "A performance conversations programme with structured frameworks, real scenarios and practice.", "Aims for constructive, regular and solutions-focused conversations about performance."])]
CROWS = [("Challenge", "target", "green"), ("Audience", "people", "gold"), ("Solution", "gears", "blue"), ("Application", "column-chart", "purple")]
sec("practice", head("Training in practice", "Leadership Training in Practice",
                     f"Example programmes showing how organisations in {COUNTRY} can apply leadership training to people, performance and team challenges.")
    + '<ul class="ml-g3 ml-cases">' + "".join(
        f'<li class="ml-card ml-case t-{t}"><div class="ml-case__h">{I(i, t, 64, tint(t))}<span><h3>{h}</h3>{pill("Example programme", t)}</span></div><dl>'
        + "".join(f'<div><dt>{I(ri, rt, 28)}<span>{rk}:</span></dt><dd>{v}</dd></div>' for (rk, ri, rt), v in zip(CROWS, rows)) + "</dl></li>"
        for i, t, h, rows in cases) + "</ul>", "c")

# ================================================================ §18 INSIGHTS (6-s03/04: off-white; 5 cards 5-up with a tinted icon head, title, 3 lines;
# no links: no real articles)
ins = [("scales", "green", "Build a Culture of Accountability", "Set clear expectations and follow through consistently."),
       ("chat", "gold", "Give Feedback That Drives Growth", "Be clear, specific and future-focused to help people improve."),
       ("mindset", "blue", "Strengthen Your Self-Awareness", "Understand your mindset, triggers and impact as a leader."),
       ("people", "purple", "Communicate with Greater Impact", "Engage, align and build trust through clear and purposeful communication."),
       ("column-chart", "green", "Keep Developing Your Leadership", "Build new skills, stay curious and continue to grow at every stage.")]
sec("insights", head("Insights", "Leadership Insights", "Practical ideas, tips and perspectives to help you lead, grow and make a greater impact.")
    + '<ul class="ml-g5">' + "".join(f'<li class="ml-card ml-ins t-{t}"><span class="ml-ins__h">{I(i, t, 52, tint(t))}</span><h3>{h}</h3><p>{p}</p></li>' for i, t, h, p in ins) + "</ul>", "w")

# ================================================================ §19 RELATED (7-s01: pale mint; 6 white cards 3-up (tinted icon tile, title, line,
# green arrow); the hub 66's real categories (Q7), each → its hub tab; the brochure band dropped (no PDF, Q8)
rel = [("plant", "green", "Mentoring &amp; Coaching", "Coach, mentor and develop the people you lead.", "6317"),
       ("cycle", "gold", "Problem Solving", "Analyse problems and make better, faster decisions.", "63111"),
       ("clipboard", "blue", "Organisational Skills", "Plan, prioritise and organise work across your team.", "6319"),
       ("target", "purple", "Strategy Tools", "Think bigger, see the full picture and make better decisions.", "63113"),
       ("chat", "green", "Communication Skills", "Communicate clearly, influence effectively and build stronger relationships.", "6312"),
       ("people", "purple", "Teamwork &amp; Collaboration", "Strengthen collaboration, trust and team performance.", "63114")]
sec("related", head("Explore more", "Related Topics", f"Related skills from our corporate training courses in {COUNTRY}.")
    + '<ul class="ml-g3 ml-rels">' + "".join("<li>" + ext(f"{HUB}#elementor-tab-title-{tab}", f'<span class="ml-sq">{I(i, t, 36, tint(t))}</span><span class="ml-rel__b"><b>{h}</b><small>{p}</small></span><span class="ml-rel__go">{L("arrow", 20)}</span>', f"ml-card ml-rel t-{t}") + "</li>"
                                             for i, t, h, p, tab in rel) + "</ul>", "t")

# ================================================================ §20 FAQ: exactly 10, two columns of five, no group heads (user, 2026-12-16), the
# mock-up's group order (12 → 10, Q9); the card band "Still have a question?"
FAQS = [("What is leadership training?", "Leadership training is a structured learning programme that builds the mindset, skills and behaviours needed to lead people, drive performance and create a positive, high-trust work environment. Organisations use it to prepare new managers, strengthen established leaders and build a shared way of leading."),
        ("Who should attend leadership training?", f"Anyone who leads people or work: new and aspiring leaders, established managers and team leaders, and senior leaders. Each of our {N} courses is marked Foundation, Intermediate or Advanced, so every group gets the right depth."),
        ("What are the main topics covered?", "Communication and influence, delegation, coaching and feedback, performance management, team leadership, strategic thinking, change, and leading across cultures, in five capability areas from leadership foundations to enterprise leadership."),
        ("How do I choose the right leadership course for my team?", "Start with the challenge you want to solve and the level of your leaders. Tell us about your team and goals, and we will recommend the course, level and format that fit; you do not need a training brief to start."),
        ("Can the training be customised for our organisation?", f"Yes. Every course can be customised: the examples, case studies, role plays and focus areas can reflect your industry, your organisation and the situations your leaders face in {COUNTRY}."),
        ("How is leadership training different from management training?", "Management training focuses on planning, processes and getting work done; leadership training focuses on people: setting direction, influencing, coaching and helping teams grow through change. Most leaders need both, and our courses connect the two."),
        ("What is the difference between onsite, virtual and blended training?", "Onsite training is delivered face to face at your offices or a venue of your choice. Virtual training runs live online with an instructor, which suits teams in different locations. Blended programmes combine the two, often with practice at work between sessions."),
        ("How much does leadership training cost?", "It depends on the format, the number of participants and how much customisation you need. After a short conversation about your goals, we send a tailored proposal."),
        ("How long is the training?", "Courses run from half a day to five days, and longer programmes can be spread over several sessions so participants can apply what they learn between them."),
        ("Where can the training be delivered?", f"Onsite across {COUNTRY}, in {len(CITIES)} cities including {', '.join(CITIES[:3])} and {CITIES[3]}, or live online for teams anywhere. Send us your enquiry and we will reply within 1 working day.")]
assert len(FAQS) == 10


def faq(n, q, a):
    return (f'<details class="ml-faq" name="ml-faq"><summary><span class="ml-faq__n">{n:02d}</span><span class="ml-faq__q">{q}</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></summary>'
            f'<div class="ml-faq__a"><p>{a}</p></div></details>')


sec("faq", head("Your questions, answered", "Frequently Asked Questions", f"Answers to common questions about our leadership training courses in {COUNTRY}.")
    + '<div class="ml-faqs">' + "".join('<div class="ml-faqcol">' + "".join(faq(n, q, a) for n, (q, a) in enumerate(FAQS[k:k + 5], k + 1)) + "</div>" for k in (0, 5)) + "</div>"
    + band("Still have a question?", "Our team will help you choose the right course and format for your leaders.", "Ask Us Anything", CONTACT), "c")

# ================================================================ §21 CTA (7-s04: a full-width deep-green band over the KL skyline at dusk, never a card;
# the gold lattice corners; centred white serif H2 with the second line gold, line, 3 points (no invented counts, Q2),
# gold + white-outline buttons, the 4 service points on its foot)
pts = [("users", f"{N} Leadership Courses"), ("chart", "Practical &amp; Relevant"), ("cap", "Experienced Facilitators")]
svc = [("bolt", "Fast Response"), ("sliders", "Tailored Recommendations"), ("monitor", "Flexible Delivery"), ("headset", "End-to-End Support")]
H.append(f'''<section id="ml-cta" class="ml-cta"><div class="ml-cta__ph" data-img="IMG-03">{pic("IMG-03", "ml-cta__img")}</div>{LAT}
<div class="ml-wrap ml-cta__in"><p class="ml-eye ml-eye--g">Leadership development in {COUNTRY}</p>
<h2 class="ml-h2">Build Stronger Leaders with <span>Leadership Training in {COUNTRY}</span></h2>
<p class="ml-cta__p">Practical, real-world training to develop confident leaders, high-performing teams and lasting business results.</p>
<ul class="ml-cpts">{"".join(f'<li>{L(i, 28, 1.8)}<span>{a}</span></li>' for i, a in pts)}</ul>
<div class="ml-btns">{ext(HUB, "Explore Our Corporate Training Courses" + L("arrow", 18), "ml-btn")}{ext(CONTACT, "Get a Recommendation" + L("arrow", 18), "ml-btn ml-btn--ring")}</div>
<ul class="ml-svc">{"".join(f'<li>{L(i, 24, 1.8)}<span>{h}</span></li>' for i, h in svc)}</ul></div></section>''')
ORDER = [re.search(r'id="ml-(\w+)"', h).group(1) for h in H]
assert ORDER == ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
                 "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"], ORDER

# ================================================================ §22 the global KTI footer (checklist row 22; Q12): the site's footer is one © line, so
# the page carries the global footer (kti_starter.site_footer) and hides the site's line (#colophon) on this page only.
# Course categories → the hub 66's tabs (footer.md column 3; no Soft Skills tab: Career Skills, the nearest)
FCATS = [("Leadership Training", "6316"), ("Communication Skills", "6312"), ("Customer Service", "6314"), ("Soft Skills", "6311"),
         ("Problem Solving", "63111"), ("Teamwork and Collaboration", "63114"), ("Personal Development", "63110"), ("Conflict Resolution", "6313")]
FOOT = ks.site_footer("ml", S, [(n, f"{HUB}#elementor-tab-title-{k}") for n, k in FCATS])

# ================================================================ CSS (one literal: kti_mother reads NG for the domain's corporate mother page)
NG = r"""
.ml-page{--dg:#02382F;--dg2:#002F2A;--gr:#0B5A43;--gold:#EEBF5A;--gold2:#DDB561;--eye:#A3600A;--ink:#0B1210;--txt:#2A3430;--mut:#4A5551;--line:#E6E8E3;--off:#FBF9F8;--mint:#F1F7F3;--cream:#FBF6EC;background:var(--off);color:var(--txt);font-family:'Inter',system-ui,sans-serif}
.ml-page .t-green{--c:#1E7A55;--t:#ECF6F0}.ml-page .t-gold{--c:#C78E04;--t:#FBF4E6}.ml-page .t-blue{--c:#0F63A0;--t:#E4EFF9}.ml-page .t-purple{--c:#7536A2;--t:#ECE5F3}.ml-page .t-orange{--c:#E8730C;--t:#FDEEDF}
.ml-page .ml-section{padding:72px 0;scroll-margin-top:80px}
.ml-page .ml-bg-w{background:var(--off)}.ml-page .ml-bg-t{background:var(--mint)}.ml-page .ml-bg-c{background:var(--cream)}
.ml-page .ml-wrap{position:relative;max-width:1240px;margin:0 auto;padding:0 32px}
.ml-page .ml-head{max-width:1000px;margin:0 0 30px;padding-left:20px;border-left:4px solid var(--gold2)}
.ml-page .ml-eye{display:block;margin:0 0 8px;font-size:14px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:var(--eye)}
.ml-page .ml-eye--g{color:var(--gold)}
.ml-page h2.ml-h2{font-family:'Newsreader',Georgia,serif!important;font-weight:800!important;font-size:clamp(28px,2.75cqi,38px)!important;line-height:1.12!important;letter-spacing:-.01em;text-transform:none!important;color:var(--ink)!important;margin:0 0 10px!important}
.ml-page .ml-lead{font-size:17px;line-height:1.6;color:var(--mut);margin:0}
.ml-page h3{font-family:'Inter',system-ui,sans-serif!important;font-weight:800!important;color:var(--ink)!important;font-size:18px!important;line-height:1.3!important;margin:0 0 6px!important;text-transform:none!important}
.ml-page p{color:var(--mut)}
.ml-page .ml-ico{flex:none}
.ml-page li,.ml-page .ml-card{min-width:0}
/* the gold lattice corner (Q4): decorative, behind content (U24) */
.ml-page .ml-lat{position:absolute;z-index:0;top:0;left:0;width:150px;height:150px;pointer-events:none;opacity:.55;background:repeating-linear-gradient(45deg,var(--gold2) 0 1.4px,transparent 1.4px 13px),repeating-linear-gradient(-45deg,var(--gold2) 0 1.4px,transparent 1.4px 13px);-webkit-mask-image:linear-gradient(135deg,#000 0 34%,transparent 52%);mask-image:linear-gradient(135deg,#000 0 34%,transparent 52%)}
.ml-page .ml-lat--br{top:auto;left:auto;right:0;bottom:0;transform:rotate(180deg)}
/* buttons and links */
.ml-page .ml-btns{display:flex;flex-wrap:wrap;gap:16px;margin-top:28px}
.ml-page .ml-btn{position:relative;z-index:1;display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:12px 26px;border-radius:9px;background:var(--gold);background-image:linear-gradient(180deg,#F4CC72,#E9B44C);color:var(--ink)!important;font-family:'Inter',system-ui,sans-serif;font-weight:700;font-size:16.5px;border:2px solid transparent;box-shadow:0 10px 20px -12px rgba(150,100,10,.8);transition:transform .2s ease,background .2s ease,box-shadow .2s ease}
.ml-page .ml-btn:hover{background-image:linear-gradient(180deg,#F6D486,#EDBD5C);transform:translateY(-2px);box-shadow:0 14px 26px -12px rgba(150,100,10,.9)}
.ml-page .ml-btn--ring{background:transparent;background-image:none;color:#fff!important;border-color:rgba(255,255,255,.85);box-shadow:none}
.ml-page .ml-btn--ring:hover{background:rgba(255,255,255,.1);background-image:none}
.ml-page .ml-btn--wide{min-width:min(100%,320px)}
.ml-page .ml-link{display:inline-flex;align-items:center;gap:8px;color:var(--gr);font-weight:700;font-size:16.5px;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:5px}
.ml-page .ml-link:hover{color:var(--dg)}
.ml-page .ml-centre{display:flex;justify-content:center;align-items:center;gap:12px;margin-top:30px}
.ml-page .ml-centre--link{color:var(--gr)}
.ml-page .ml-centre__p{margin:12px 0 0;text-align:center;font-size:15px}
/* pills, chips, squares */
.ml-page .ml-pill{display:inline-block;padding:3px 12px;border-radius:999px;background:var(--t);color:color-mix(in srgb,var(--c) 80%,#000);font-size:12.5px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;line-height:1.55;white-space:nowrap}
.ml-page .ml-chip{display:inline-flex;align-items:center;gap:6px;padding:4px 11px;border-radius:8px;background:var(--t);color:color-mix(in srgb,var(--c) 80%,#000);font-size:13.5px;font-weight:700;line-height:1.3;white-space:nowrap}
.ml-page .ml-chip svg{flex:none}
.ml-page .ml-sq{flex:none;display:grid;place-items:center;width:56px;height:56px;border-radius:14px;background:var(--t)}
.ml-page .ml-ring{flex:none;display:grid;place-items:center;width:54px;height:54px;border-radius:50%;background:var(--t)}
.ml-page .ml-dot{flex:none;display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#1E7A55;color:#fff}
.ml-page .ml-dots{display:flex;flex-direction:column;gap:11px}
.ml-page .ml-dots li{display:flex;gap:12px;align-items:flex-start;font-size:15.5px;line-height:1.45;color:var(--txt)}
.ml-page .ml-dots .ml-dot{margin-top:1px}
/* cards and grids */
.ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-g5{display:grid;gap:22px}
.ml-page .ml-g3{grid-template-columns:repeat(3,minmax(0,1fr))}.ml-page .ml-g4{grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.ml-page .ml-g5{grid-template-columns:repeat(5,minmax(0,1fr));gap:18px}
.ml-page .ml-g3>li,.ml-page .ml-g4>li,.ml-page .ml-g5>li{display:flex}
.ml-page .ml-card{width:100%;background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px;box-shadow:0 2px 6px rgba(2,56,47,.05),0 12px 26px -18px rgba(2,56,47,.24);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-card:hover{transform:translateY(-3px);box-shadow:0 18px 32px -16px color-mix(in srgb,var(--c,#02382F) 40%,transparent)}
.ml-page .ml-card p{margin:0;font-size:15px;line-height:1.55}
/* card band (D8): deep green, gold lattice corners, serif title | line, gold button right */
.ml-page .ml-band{position:relative;overflow:hidden;display:grid;grid-template-columns:fit-content(36%) minmax(0,1fr) auto;align-items:center;gap:28px;margin-top:34px;padding:24px 30px 24px 130px;border-radius:16px;background:radial-gradient(ellipse at 100% 0,#0A5747,transparent 60%),linear-gradient(100deg,#022C28,var(--dg));box-shadow:0 16px 30px -20px rgba(2,56,47,.75)}
.ml-page .ml-band .ml-lat{width:120px;height:120px}
.ml-page .ml-band__t{position:relative;z-index:1;font-family:'Newsreader',Georgia,serif;font-weight:700;font-size:clamp(22px,2.1cqi,28px);color:#fff;line-height:1.15}
.ml-page .ml-band__t em{font-style:normal;color:var(--gold)}
.ml-page .ml-band__l{position:relative;z-index:1;padding-left:26px;border-left:1px solid rgba(255,255,255,.4);color:rgba(255,255,255,.88);font-size:15.5px;line-height:1.5}
.ml-page .ml-band .ml-btn{flex:none}
/* §1 hero */
.ml-page .ml-hero{position:relative;overflow:hidden;padding:72px 0 30px;background:linear-gradient(100deg,var(--dg2) 0%,#023C32 42%,var(--dg) 100%);scroll-margin-top:80px}
.ml-page .ml-hero .ml-lat{width:200px;height:200px;opacity:.5}
.ml-page .ml-hero__ph{position:absolute;top:0;right:0;bottom:0;width:58%;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 34%);mask-image:linear-gradient(90deg,transparent 0,#000 34%)}
.ml-page .ml-hero__ph picture,.ml-page .ml-hero__img{display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-hero .ml-wrap{z-index:1}
.ml-page .ml-hero__copy{max-width:600px}
.ml-page h1.ml-h1{font-family:'Newsreader',Georgia,serif!important;font-weight:800!important;font-size:clamp(38px,4.4cqi,60px)!important;line-height:1.04!important;letter-spacing:-.012em;color:#fff!important;margin:0 0 18px!important;text-shadow:0 2px 18px rgba(0,30,25,.35)}
.ml-page h1.ml-h1 span{color:var(--gold)}
.ml-page .ml-hero__sub{margin:0 0 12px;color:#fff;font-weight:800;font-size:clamp(18px,1.7cqi,23px);line-height:1.3}
.ml-page .ml-hero__p{margin:0;font-size:17.5px;line-height:1.6;color:rgba(255,255,255,.88);max-width:54ch}
.ml-page .ml-hfacts{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:52px;padding:16px 8px;background:#fff;border-radius:16px;box-shadow:0 20px 40px -22px rgba(0,20,16,.6)}
.ml-page .ml-hfacts li{display:flex;align-items:center;gap:14px;padding:4px 22px}
.ml-page .ml-hfacts li+li{border-left:1px solid var(--line)}
.ml-page .ml-hfacts b{display:block;font-size:17.5px;font-weight:800;color:var(--ink);line-height:1.25;white-space:nowrap}
.ml-page .ml-hfacts small{display:block;font-size:14.5px;font-weight:500;color:var(--mut);white-space:nowrap}
/* §2 what */
.ml-page .ml-what{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.02fr);gap:44px;align-items:center}
.ml-page .ml-what__copy>p{margin:0 0 12px;font-size:16.5px;line-height:1.62;color:var(--txt)}
.ml-page .ml-what__copy>p b{color:var(--ink)}
.ml-page .ml-what__copy>p:last-child{margin-bottom:0}
.ml-page .ml-caps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.ml-page .ml-cap{display:flex;align-items:center;gap:16px;padding:24px 22px;border-radius:14px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 14%,#fff);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-cap:hover{transform:translateY(-3px);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-cap b{display:block;font-weight:800;font-size:19px;color:var(--ink);line-height:1.25}
.ml-page .ml-cap small{display:block;margin-top:4px;font-size:15px;line-height:1.45;color:var(--txt)}
.ml-page .ml-facts{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));margin-top:38px;padding:20px 6px;background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(2,56,47,.05),0 12px 26px -18px rgba(2,56,47,.22)}
.ml-page .ml-facts li{display:flex;flex-direction:column;gap:8px;padding:2px 18px}
.ml-page .ml-facts li+li{border-left:1px solid var(--line)}
.ml-page .ml-facts__h{display:flex;align-items:center;gap:10px;margin:0!important}
.ml-page .ml-facts__h b{font-weight:800;font-size:15.5px;color:var(--ink);line-height:1.25}
.ml-page .ml-facts span{font-size:14.5px;line-height:1.5;color:var(--txt)}
.ml-page .ml-more{display:flex;justify-content:center;align-items:center;gap:12px;margin:24px 0 0;color:var(--gr)}
.ml-page .ml-more .ml-link{display:inline;line-height:1.5}
.ml-page .ml-more .ml-nw{white-space:nowrap}
.ml-page .ml-more .ml-link svg{display:inline-block;vertical-align:-3px;margin-left:8px}
/* §3 problems + §9 skills: tag, icon | copy, footer on shared rows */
.ml-page .ml-pcs>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-pc{padding:0;overflow:hidden}
.ml-page .ml-pc__top{padding:20px 22px 0}
.ml-page .ml-pc__b{display:flex;gap:16px;align-items:flex-start;padding:14px 22px 18px}
.ml-page .ml-pc__ic{flex:none;padding:2px 16px 2px 0;border-right:1px solid var(--line);align-self:stretch;display:flex;align-items:center}
.ml-page .ml-pc h3{font-size:17.5px!important;margin:0 0 6px!important}
.ml-page .ml-pc__b p{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-pc__f{display:flex;align-items:center;gap:12px;padding:13px 22px;border-top:1px solid var(--line);background:#FAFBF9;color:inherit;transition:background-color .2s ease}
.ml-page .ml-pc__f:hover{background:var(--t)}
.ml-page .ml-pc__l{flex:1;min-width:0;display:flex;flex-direction:column}
.ml-page .ml-pc__l small{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#77807C}
.ml-page .ml-pc__l b{font-size:15px;color:var(--gr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-pc__go{flex:none;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:#E3F0E8;color:var(--gr);transition:background-color .2s ease,color .2s ease}
.ml-page .ml-pc__f:hover .ml-pc__go{background:var(--gr);color:#fff}
.ml-page .ml-pc__lv{align-self:end;margin:0!important;padding:12px 22px 18px;border-top:1px dashed var(--line)}
/* §4 featured: pill, icon + serif title + 2 lines, audience · level, link on shared rows */
.ml-page .ml-fcs>li{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0}
.ml-page a.ml-fc{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;padding:0;overflow:hidden;color:inherit}
.ml-page .ml-fc__top{padding:20px 22px 0}
.ml-page .ml-fc__b{display:flex;gap:16px;align-items:flex-start;padding:14px 22px 16px}
.ml-page .ml-fc__b>svg{transition:transform .3s ease}
.ml-page .ml-fc:hover .ml-fc__b>svg{transform:translateY(-3px) scale(1.04)}
.ml-page .ml-fc__t{display:block;font-family:'Newsreader',Georgia,serif;font-size:22px;font-weight:700;line-height:1.15;color:var(--ink)}
.ml-page .ml-fc__d{display:-webkit-box;margin-top:6px;font-size:15px;line-height:1.5;color:var(--mut);-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-meta{display:grid;grid-template-columns:1fr 1fr;align-items:center;margin:0 22px;padding:12px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.ml-page .ml-meta>span{display:flex;align-items:center;gap:10px;font-size:14.5px;color:var(--txt);white-space:nowrap}
.ml-page .ml-meta>span+span{padding-left:16px;border-left:1px solid var(--line)}
.ml-page .ml-meta small{display:block;font-size:13px;font-weight:800;color:var(--ink)}
.ml-page .ml-fc__go{display:flex;align-items:center;justify-content:center;gap:8px;padding:14px 22px 16px;color:var(--gr);font-weight:800;font-size:15.5px;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px;transition:color .2s ease}
.ml-page .ml-fc:hover .ml-fc__go{color:var(--dg)}
/* §5 catalogue (Columbia's directory) */
.ml-page .ml-acc{display:flex;flex-direction:column;gap:12px}
.ml-page .ml-area{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 6px rgba(2,56,47,.05);overflow:hidden}
.ml-page .ml-area__h{margin:0!important;font-size:inherit!important}
.ml-page .ml-area__bar{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:18px;width:100%;padding:16px 24px;cursor:pointer;min-height:70px;transition:background-color .2s ease}
.ml-page .ml-area__bar:hover{background:#FAFBF9}
.ml-page .ml-area__bar:focus-visible{outline:3px solid var(--gold);outline-offset:-3px;border-radius:14px}
.ml-page .ml-area__ic{flex:none;display:flex;padding-right:18px;border-right:2px solid var(--gold2)}
.ml-page .ml-area__n{flex:1;font-family:'Newsreader',Georgia,serif;font-weight:700;font-size:22px;color:var(--ink);line-height:1.2}
.ml-page .ml-area__n small{display:block;font-family:'Inter',system-ui,sans-serif;font-weight:400;font-size:14px;color:var(--mut);margin-top:3px;line-height:1.4}
.ml-page .ml-count{flex:none;padding:5px 15px;border-radius:999px;background:#FBEFCF;border:1px solid #F0D58E;color:#5A4205;font-weight:800;font-size:14px}
.ml-page .ml-chev{flex:none;display:inline-flex;color:var(--gr);transition:transform .25s ease}
.ml-page .ml-area.is-open{border-color:var(--dg)}
.ml-page .ml-area.is-open .ml-area__bar{background:linear-gradient(100deg,#022C28,var(--dg))}
.ml-page .ml-area.is-open .ml-area__n{color:#fff}
.ml-page .ml-area.is-open .ml-area__n small{color:rgba(255,255,255,.8)}
.ml-page .ml-area.is-open .ml-area__ic svg{border-radius:10px}
.ml-page .ml-area.is-open .ml-count{background:var(--gold);border-color:var(--gold);color:var(--ink)}
.ml-page .ml-area.is-open .ml-chev{color:#fff;transform:rotate(180deg)}
.ml-page .ml-area__p{padding:20px 22px 22px}
.ml-page .ml-ccs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.ml-page .ml-ccs>li{display:flex}
.ml-page .ml-cc{display:flex;flex-direction:column;gap:8px;width:100%;padding:0 18px;overflow:hidden;background:#fff;border:1px solid var(--line);border-radius:12px;color:inherit;transition:transform .2s ease,box-shadow .2s ease}
.ml-page .ml-cc:hover{transform:translateY(-2px);box-shadow:0 12px 22px -14px rgba(2,56,47,.45)}
.ml-page .ml-cc__ban{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 -18px 6px;padding:16px 18px;min-height:68px;background:radial-gradient(circle at 88% -20%,color-mix(in srgb,var(--c) 22%,transparent) 0 46px,transparent 47px),radial-gradient(circle at 70% 130%,color-mix(in srgb,var(--c) 14%,transparent) 0 34px,transparent 35px),var(--t)}
.ml-page .ml-cc__ban .ml-chip{background:#fff;font-size:12.5px;padding:3px 9px}
.ml-page .ml-cc b{font-weight:800;font-size:16px;line-height:1.25;color:var(--ink)}
.ml-page .ml-cc small{flex:1;font-size:14px;line-height:1.45;color:var(--mut);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-cc__go{display:flex;align-items:center;justify-content:space-between;margin:6px -18px 0;padding:11px 18px;border-top:1px solid var(--line);color:var(--gr);font-weight:700;font-size:14px;transition:background-color .2s ease}
.ml-page .ml-cc:hover .ml-cc__go{background:#F1F7F3}
/* §6 pathways */
.ml-page .ml-paths>li{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-path{padding:0;overflow:hidden}
.ml-page .ml-path__top{display:flex;gap:16px;align-items:flex-start;padding:22px 22px 18px;background:linear-gradient(180deg,var(--t),#fff)}
.ml-page .ml-path__top h3{font-family:'Newsreader',Georgia,serif!important;font-weight:700!important;font-size:23px!important;margin:0 0 6px!important}
.ml-page .ml-path__top p{font-size:14.5px}
.ml-page .ml-path__bar{margin:0 18px!important;padding:7px 16px;border-radius:999px;background:var(--t);color:color-mix(in srgb,var(--c) 80%,#000);font-size:13px!important;font-weight:800;letter-spacing:.06em;text-transform:uppercase;align-self:start}
.ml-page .ml-path ol{position:relative;display:flex;flex-direction:column;padding:8px 22px 10px}
.ml-page .ml-path ol::before{content:"";position:absolute;left:35px;top:28px;bottom:30px;width:2px;background:#EBDDB8}
.ml-page .ml-path ol li{position:relative;display:flex;align-items:flex-start;gap:14px;padding:10px 0}
.ml-page .ml-num{position:relative;flex:none;display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:#D69E1E;color:#fff;font-weight:800;font-size:14px;box-shadow:0 0 0 4px #fff}
.ml-page .ml-path__c{flex:1;min-width:0;display:flex;flex-direction:column;color:inherit}
.ml-page .ml-path__c b{font-weight:700;font-size:15.5px;line-height:1.3;color:var(--ink);transition:color .2s ease}
.ml-page .ml-path__c small{font-size:14px;line-height:1.45;color:var(--mut)}
.ml-page .ml-path__c:hover b{color:var(--gr);text-decoration:underline}
.ml-page .ml-path__f{display:flex;align-items:center;gap:12px;margin:0!important;padding:14px 22px;border-top:1px solid var(--line);background:#FAFBF9}
.ml-page .ml-path__f>span{font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--txt)}
.ml-page .ml-legend{display:flex;align-items:center;gap:22px;margin-top:26px;padding:18px 24px;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:0 2px 6px rgba(2,56,47,.05)}
.ml-page .ml-legend>b{flex:none;padding-left:14px;border-left:4px solid var(--gold2);font-weight:800;font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:var(--gr)}
.ml-page .ml-legend ul{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.ml-page .ml-legend li{display:flex;align-items:center;gap:12px;padding:0 18px;font-size:14px;line-height:1.4;color:var(--txt)}
.ml-page .ml-legend li b{display:block;font-size:15.5px;color:var(--ink)}
.ml-page .ml-legend li+li{border-left:1px solid var(--line)}
/* §7 compare */
.ml-page .ml-cmp{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(2,56,47,.05);overflow:hidden}
.ml-page .ml-cmp table{width:100%;border-collapse:separate;border-spacing:0;margin:0;table-layout:fixed}
.ml-page .ml-cmp th,.ml-page .ml-cmp td{padding:15px 18px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.45;color:var(--txt);background:transparent}
.ml-page .ml-cmp tr:last-child th,.ml-page .ml-cmp tr:last-child td{border-bottom:0}
.ml-page .ml-cmp tbody th{width:18%;background:#F6F8F5}
.ml-page .ml-cmp tbody th>span{display:flex;align-items:center;gap:12px;color:var(--ink);font-weight:800;font-size:15.5px}
.ml-page .ml-cmp__cap{display:grid;place-items:center;width:30px;height:30px;border-radius:8px;background:var(--t);color:var(--c)}
.ml-page .ml-cmp thead th{background:var(--t);border-left:4px solid #fff;vertical-align:middle;padding:16px 16px}
.ml-page .ml-cmp thead th a{display:flex;align-items:center;gap:12px;color:var(--ink);font-weight:800;font-size:17px;line-height:1.25}
.ml-page .ml-cmp thead th a:hover span{text-decoration:underline}
.ml-page .ml-cmp .ml-cmp__corner{background:#fff;border-bottom:1px solid var(--line)}
.ml-page .ml-cmp td{border-left:4px solid #fff}
.ml-page .ml-cmpcs{display:none}
/* §8 journey */
.ml-page .ml-jgrid{display:grid;grid-template-columns:minmax(0,2.4fr) minmax(0,1fr);gap:28px;align-items:end}
.ml-page .ml-js{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;padding-top:62px}
.ml-page .ml-js::before{content:"";position:absolute;top:20px;left:10%;right:10%;height:3px;background:var(--gold2)}
.ml-page .ml-js li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:20px 14px 22px;border-radius:12px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 16%,#fff);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-js li:hover{transform:translateY(-3px);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-js__n{position:absolute;top:-62px;left:50%;transform:translateX(-50%);display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:var(--dg);color:#fff;font-weight:800;font-size:18px;box-shadow:0 0 0 5px var(--off)}
.ml-page .ml-js h3{font-size:18.5px!important;margin:4px 0 0!important}
.ml-page .ml-js p{margin:0;font-size:14px;line-height:1.5;color:var(--txt)}
.ml-page .ml-panel{padding:0;overflow:hidden}
.ml-page .ml-panel__h{position:relative;overflow:hidden;display:flex;align-items:center;gap:12px;margin:0!important;padding:16px 22px;background:linear-gradient(100deg,#022C28,var(--dg))}
.ml-page .ml-panel__h .ml-lat{left:auto;right:0;width:90px;height:90px;transform:scaleX(-1)}
.ml-page .ml-panel__h b{position:relative;font-family:'Newsreader',Georgia,serif;font-weight:700;font-size:23px;color:#fff}
.ml-page .ml-panel .ml-dots{gap:0;padding:8px 22px 4px}
.ml-page .ml-panel .ml-dots li{align-items:center;padding:11px 0;border-bottom:1px solid var(--line);font-size:15px}
.ml-page .ml-panel .ml-dots li:last-child{border-bottom:0}
.ml-page .ml-note{margin:0!important;padding:0 22px 16px;font-size:13px!important;color:#6B7570!important}
.ml-page .ml-gticks{display:flex;flex-direction:column;gap:11px;padding:18px 22px 22px}
.ml-page .ml-gticks li{display:flex;gap:12px;align-items:flex-start;font-size:15px;line-height:1.45;color:var(--txt)}
.ml-page .ml-gticks svg{flex:none;margin-top:2px;color:#D69E1E}
.ml-page .ml-gticks b{color:var(--ink)}
/* §10 applications */
.ml-page .ml-app{flex-direction:column;padding:0;overflow:hidden}
.ml-page .ml-app__h{display:flex;align-items:center;gap:14px;margin:12px 12px 0;padding:12px 16px;border-radius:10px;background:var(--t)}
.ml-page .ml-app__h h3{font-family:'Newsreader',Georgia,serif!important;font-weight:700!important;margin:0!important;font-size:23px!important}
.ml-page .ml-ticks{display:flex;flex-direction:column;gap:9px}
.ml-page .ml-ticks li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.45;color:var(--txt)}
.ml-page .ml-ticks svg{flex:none;margin-top:2px;color:#D69E1E}
.ml-page .ml-app .ml-ticks{padding:18px 22px 22px}
/* §11 local */
.ml-page .ml-loc{display:flex;align-items:flex-start;gap:14px;width:100%;padding:22px 18px;border-radius:14px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 14%,#fff)}
.ml-page .ml-loc b{display:block;font-weight:800;font-size:17px;color:var(--ink);line-height:1.25;margin-bottom:6px}
.ml-page .ml-loc small{display:block;font-size:14px;line-height:1.5;color:var(--txt)}
.ml-page .ml-sky{position:relative;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);margin-top:26px;border-radius:16px;overflow:hidden;min-height:220px;box-shadow:0 16px 30px -20px rgba(2,56,47,.6);background:var(--dg)}
.ml-page .ml-sky__ph{position:relative}
.ml-page .ml-sky__ph picture,.ml-page .ml-sky__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-sky__panel{position:relative;display:grid;grid-template-columns:1fr 1fr;align-items:center;margin-left:-90px;padding:28px 30px 28px 110px;background:linear-gradient(100deg,#023C32,var(--dg));border-radius:220px 0 0 0/100% 0 0 0}
.ml-page .ml-sky__panel .ml-lat{left:auto;top:auto;right:0;bottom:0;transform:rotate(180deg);width:110px;height:110px}
.ml-page .ml-sky__panel p{position:relative;display:flex;flex-direction:column;align-items:center;gap:4px;margin:0!important;text-align:center;color:#fff}
.ml-page .ml-sky__panel p+p{border-left:1px solid rgba(255,255,255,.35)}
.ml-page .ml-sky__panel svg{color:var(--gold)}
.ml-page .ml-sky__panel b{font-family:'Newsreader',Georgia,serif;font-size:54px;font-weight:800;line-height:1}
.ml-page .ml-sky__panel span{font-family:'Newsreader',Georgia,serif;font-size:21px;font-weight:600;line-height:1.2}
/* §12 delivery */
.ml-page .ml-dgrid{display:grid;grid-template-columns:minmax(0,2.4fr) minmax(0,1fr);gap:28px;align-items:end}
.ml-page .ml-ds{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:24px}
.ml-page .ml-ds li{position:relative;display:flex;flex-direction:column;gap:10px;padding:10px 10px 18px;overflow:visible}
.ml-page .ml-ds li+li::before{content:"";position:absolute;left:-18px;top:62px;width:9px;height:9px;border-top:3px solid #D69E1E;border-right:3px solid #D69E1E;transform:rotate(45deg)}
.ml-page .ml-ds__h{display:flex;flex-direction:column;align-items:center;gap:10px;padding:16px 6px 12px;border-radius:10px;background:var(--t)}
.ml-page .ml-ds__n{padding:3px 10px;border-radius:999px;background:#fff;color:color-mix(in srgb,var(--c) 80%,#000);font-size:13.5px;font-weight:800;white-space:nowrap}
.ml-page .ml-ds p{padding:0 6px;font-size:14px!important;color:var(--txt)}
/* §13 formats */
.ml-page .ml-fmt{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(2,56,47,.05);overflow:hidden}
.ml-page .ml-fmt table{width:100%;border-collapse:collapse;margin:0;table-layout:fixed}
.ml-page .ml-fmt thead th:nth-child(1){width:18%}.ml-page .ml-fmt thead th:nth-child(2){width:13%}.ml-page .ml-fmt thead th:nth-child(3){width:24%}.ml-page .ml-fmt thead th:nth-child(4){width:21%}.ml-page .ml-fmt thead th:nth-child(5){width:24%}
.ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:13px 16px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:14.5px;line-height:1.4;color:var(--txt);background:transparent}
.ml-page .ml-fmt td+td,.ml-page .ml-fmt th+td,.ml-page .ml-fmt thead th+th{border-left:1px solid var(--line)}
.ml-page .ml-fmt thead th{background:#E6F2EB;color:var(--ink);font-weight:800;font-size:15.5px}
.ml-page .ml-fmt__th{display:flex;align-items:center;gap:10px}
.ml-page .ml-fmt tbody th{white-space:nowrap}
.ml-page .ml-fmt .ml-sq{width:44px;height:44px;border-radius:11px}
.ml-page .ml-fmt__f{display:flex;align-items:center;gap:14px;color:var(--ink);font-weight:800;font-size:16px}
.ml-page .ml-fmt tbody tr:last-child th,.ml-page .ml-fmt tbody tr:last-child td{border-bottom:0}
.ml-page .ml-fmt tbody tr:hover th,.ml-page .ml-fmt tbody tr:hover td{background:#FAFBF9}
.ml-page .ml-fmt td:nth-child(2){color:var(--ink);font-weight:600}
.ml-page .ml-fmt td small{display:block;font-weight:400;color:var(--mut);font-size:13.5px}
.ml-page .ml-dl{display:flex;flex-wrap:wrap;gap:5px}
.ml-page .ml-dl .ml-pill{padding:3px 9px;text-transform:none;letter-spacing:0;font-size:12.5px;font-weight:600;border:1px solid color-mix(in srgb,var(--c) 22%,#fff)}
.ml-page .ml-fmt__k{display:flex;gap:10px;align-items:flex-start}
.ml-page .ml-fmt__k .ml-dot{margin-top:1px}
/* §14 custom */
.ml-page .ml-std{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.ml-page .ml-list{padding:0;overflow:hidden}
.ml-page .ml-list__h{display:flex;align-items:center;gap:14px;margin:0!important;padding:14px 22px;background:var(--t)}
.ml-page .ml-list__h b{font-family:'Newsreader',Georgia,serif;font-weight:700;font-size:25px;color:var(--ink)}
.ml-page .ml-list .ml-dots{padding:20px 22px 22px}
.ml-page .ml-five{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:24px;padding:20px 6px;background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(2,56,47,.05),0 12px 26px -18px rgba(2,56,47,.22)}
.ml-page .ml-five li{display:flex;align-items:flex-start;gap:12px;padding:2px 18px}
.ml-page .ml-five li+li{border-left:1px solid var(--line)}
.ml-page .ml-five b{display:block;font-weight:800;font-size:16px;color:var(--ink)}
.ml-page .ml-five small{display:block;font-size:14px;line-height:1.4;color:var(--txt)}
/* §15 facilitators */
.ml-page .ml-fac{display:flex;align-items:flex-start;gap:16px}
.ml-page .ml-fac b{display:block;font-weight:800;font-size:17px;color:var(--ink);line-height:1.3;margin-bottom:5px}
.ml-page .ml-fac small{display:block;font-size:14.5px;line-height:1.5;color:var(--txt)}
.ml-page .ml-laurel{display:flex;align-items:center;justify-content:center;gap:22px;margin:34px auto 0!important;max-width:880px;text-align:center}
.ml-page .ml-laurel span{font-size:18px;line-height:1.55;font-style:italic;font-weight:500;color:var(--ink)}
.ml-page .ml-laurel svg+span+svg{transform:scaleX(-1)}
/* §16 testimonials */
.ml-page .ml-quote{display:flex;flex-direction:column;padding:0;overflow:hidden}
.ml-page .ml-qm{display:grid;place-items:center;width:52px;height:52px;margin:22px 26px 6px;border-radius:50%;background:var(--t);color:var(--c);font-family:Georgia,serif;font-weight:700;font-size:46px;line-height:1;padding-top:18px}
.ml-page .ml-quote blockquote{flex:1;padding:4px 26px 20px!important}
.ml-page .ml-quote blockquote p{color:var(--ink);font-size:17px;line-height:1.6;margin:0;font-style:normal}
.ml-page .ml-quote__by{display:flex;align-items:center;gap:14px;margin:0 22px!important;padding:16px 0 20px;border-top:1px solid var(--line)}
.ml-page .ml-quote__by img{width:56px;height:56px;object-fit:contain;border-radius:50%;background:#fff;padding:5px;box-shadow:0 0 0 4px var(--t)}
.ml-page .ml-quote__by b{font-weight:800;color:var(--ink);font-size:16px;line-height:1.3;padding-left:14px;border-left:1px solid var(--line)}
/* §17 practice: Style D icon banners */
.ml-page .ml-cases>li.ml-case{display:grid;grid-row:span 5;grid-template-rows:subgrid;row-gap:0;padding:0 0 10px;overflow:hidden}
.ml-page .ml-case dl{display:contents}
.ml-page .ml-case__h{display:flex;align-items:center;gap:16px;text-align:left;margin:12px 12px 0;padding:18px 20px;min-height:112px;border-radius:10px;background:radial-gradient(circle at 92% -10%,color-mix(in srgb,var(--c) 20%,transparent) 0 58px,transparent 59px),radial-gradient(circle at 76% 120%,color-mix(in srgb,var(--c) 12%,transparent) 0 44px,transparent 45px),var(--t)}
.ml-page .ml-case__h h3{font-family:'Newsreader',Georgia,serif!important;font-weight:700!important;margin:0 0 8px!important;font-size:23px!important;line-height:1.12!important}
.ml-page .ml-case__h>span{min-width:0}
.ml-page .ml-case__h .ml-pill{background:#fff}
.ml-page .ml-case dl>div{display:grid;grid-template-columns:28px minmax(0,1fr);grid-template-rows:auto 1fr;column-gap:14px;margin:0 22px;padding:12px 0;border-bottom:1px solid var(--line)}
.ml-page .ml-case dt{display:contents}
.ml-page .ml-case dt>svg{grid-column:1;grid-row:1/3}
.ml-page .ml-case dt>span,.ml-page .ml-case dd{grid-column:2}
.ml-page .ml-case dl>div:last-child{border-bottom:0}
.ml-page .ml-case dt>span{font-weight:800;color:var(--ink);font-size:15px}
.ml-page .ml-case dd{margin:2px 0 0;font-size:14.5px;line-height:1.45;color:var(--txt)}
/* §18 insights */
.ml-page .ml-ins{display:flex;flex-direction:column;gap:8px;padding:12px 12px 22px}
.ml-page .ml-ins__h{display:grid;place-items:center;height:88px;margin-bottom:8px;border-radius:10px;background:var(--t)}
.ml-page .ml-ins h3{font-size:17px!important;margin:0 8px!important;min-height:2.6em}
.ml-page .ml-ins p{padding:0 8px;font-size:14.5px}
/* §19 related */
.ml-page .ml-rels>li>a{display:flex;width:100%}
.ml-page a.ml-rel{display:flex;gap:16px;align-items:center;color:inherit}
.ml-page .ml-rel__b{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.ml-page .ml-rel b{font-weight:800;font-size:17.5px;color:var(--ink);line-height:1.3}
.ml-page .ml-rel small{font-size:14.5px;line-height:1.5;color:var(--mut)}
.ml-page .ml-rel__go{flex:none;color:var(--gr);transition:transform .2s ease}
.ml-page .ml-rel:hover .ml-rel__go{transform:translateX(4px)}
/* §20 FAQ */
.ml-page .ml-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 22px;align-items:start}
.ml-page .ml-faqcol{display:flex;flex-direction:column;gap:14px}
.ml-page .ml-faq{margin:0;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 2px 6px rgba(2,56,47,.04);overflow:hidden;transition:border-color .2s ease,box-shadow .2s ease}
.ml-page .ml-faq[open]{border-color:#B9D8C6;box-shadow:0 14px 28px -18px rgba(2,56,47,.45)}
.ml-page .ml-faq summary{display:flex;align-items:center;gap:14px;min-height:64px;padding:12px 20px;cursor:pointer;list-style:none}
.ml-page .ml-faq summary::-webkit-details-marker{display:none}
.ml-page .ml-faq summary:focus-visible{outline:3px solid var(--gold);outline-offset:-3px}
.ml-page .ml-faq[open] summary{background:#ECF6F0}
.ml-page .ml-faq__n{flex:none;display:inline-grid;place-items:center;width:34px;height:34px;border-radius:10px;background:#ECF6F0;color:var(--gr);font-weight:800;font-size:14px}
.ml-page .ml-faq[open] .ml-faq__n{background:var(--dg);color:#fff}
.ml-page .ml-faq__q{flex:1;font-weight:700;font-size:16px;color:var(--ink);line-height:1.35}
.ml-page .ml-faq[open] .ml-chev{transform:rotate(180deg)}
.ml-page .ml-faq__a{padding:14px 20px 18px 68px}
.ml-page .ml-faq__a p{margin:0;font-size:15px;line-height:1.6;color:var(--txt)}
/* §21 CTA: full-width deep-green band over KL at dusk */
.ml-page .ml-cta{position:relative;overflow:hidden;padding:76px 0 0;background:var(--dg);text-align:center;scroll-margin-top:80px}
.ml-page .ml-cta .ml-lat{z-index:1;width:210px;height:210px}
.ml-page .ml-cta__ph{position:absolute;inset:0}
.ml-page .ml-cta__ph picture,.ml-page .ml-cta__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-cta__ph::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,47,42,.72),rgba(2,60,50,.9) 30%,rgba(2,56,47,.93) 70%,rgba(0,47,42,.9))}
.ml-page .ml-cta__in{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center}
.ml-page .ml-cta h2.ml-h2{color:#fff!important;font-size:clamp(30px,3.5cqi,48px)!important;max-width:17em;line-height:1.1!important}
.ml-page .ml-cta h2.ml-h2 span{display:block;color:var(--gold)}
.ml-page .ml-cta__p{margin:6px 0 0;max-width:46em;color:rgba(255,255,255,.92);font-size:18px}
.ml-page .ml-cpts{display:flex;justify-content:center;flex-wrap:wrap;margin-top:26px}
.ml-page .ml-cpts li{display:flex;align-items:center;gap:12px;padding:2px 28px;color:#fff;font-weight:600;font-size:16.5px;line-height:1.25}
.ml-page .ml-cpts li+li{border-left:1px solid rgba(255,255,255,.4)}
.ml-page .ml-cta .ml-btns{justify-content:center;margin-top:30px}
.ml-page .ml-svc{display:grid;grid-template-columns:repeat(4,auto);justify-content:center;margin-top:40px;padding:22px 0 28px;border-top:1px solid rgba(255,255,255,.16);width:100%}
.ml-page .ml-svc li{display:flex;align-items:center;gap:12px;padding:2px 26px;color:#fff;font-weight:500;font-size:15.5px}
.ml-page .ml-svc li svg{color:var(--gold)}
.ml-page .ml-svc li+li{border-left:1px solid rgba(255,255,255,.4)}
/* widths */
@container (max-width:1180px){
 .ml-page .ml-ccs,.ml-page .ml-g5,.ml-page .ml-facts{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-facts{row-gap:22px}
 .ml-page .ml-facts li:nth-child(4){border-left:0}
 .ml-page .ml-g4{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-what,.ml-page .ml-jgrid,.ml-page .ml-dgrid{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-hfacts{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:16px}
 .ml-page .ml-hfacts li:nth-child(3){border-left:0}
 .ml-page .ml-band{grid-template-columns:minmax(0,1fr) auto;padding-left:120px;row-gap:8px}
 .ml-page .ml-band__t{grid-column:1}.ml-page .ml-band__l{grid-column:1;padding-left:0;border-left:0}.ml-page .ml-band .ml-btn{grid-column:2;grid-row:1/3}
 .ml-page .ml-pc__l b,.ml-page .ml-meta>span{white-space:normal;overflow:visible;text-overflow:clip}
 .ml-page .ml-pc__b p,.ml-page .ml-fc__d,.ml-page .ml-cc small{display:block;-webkit-line-clamp:unset;overflow:visible}
 .ml-page .ml-legend{flex-direction:column;align-items:flex-start;gap:12px}
 .ml-page .ml-legend ul{width:100%}
 .ml-page .ml-legend li:first-child{padding-left:0}
 .ml-page .ml-five{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:20px}
 .ml-page .ml-cmp thead th a{flex-direction:column;align-items:flex-start;gap:8px;font-size:16px}
 .ml-page .ml-case__h .ml-pill{font-size:11.5px;padding:3px 9px}
 .ml-page .ml-five li:nth-child(4){border-left:0}
}
@container (max-width:1000px){
 .ml-page .ml-g3,.ml-page .ml-cmpcs{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-hero__ph{width:100%;-webkit-mask-image:none;mask-image:none}
 .ml-page .ml-hero__ph::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,47,42,.94),rgba(2,56,47,.78))}
 .ml-page .ml-cmp{display:none}
 .ml-page .ml-cmpcs{display:grid;gap:18px}
 .ml-page .ml-cmpc{padding:0;overflow:hidden}
 .ml-page .ml-cmpc__h{display:flex;align-items:center;gap:12px;padding:16px 20px;background:var(--t);color:var(--ink);font-weight:800;font-size:17.5px}
 .ml-page .ml-cmpc dl{margin:0;padding:6px 20px 18px}
 .ml-page .ml-cmpc dl div{padding:10px 0;border-bottom:1px solid var(--line)}
 .ml-page .ml-cmpc dl div:last-child{border-bottom:0}
 .ml-page .ml-cmpc dt{font-weight:800;color:var(--ink);font-size:14px;margin-bottom:4px}
 .ml-page .ml-cmpc dd{margin:0;font-size:15px;color:var(--txt)}
 .ml-page .ml-js,.ml-page .ml-ds{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:70px}
 .ml-page .ml-js::before{display:none}
 .ml-page .ml-ds{row-gap:24px}
 .ml-page .ml-ds li:nth-child(4)::before{display:none}
 .ml-page .ml-sky{grid-template-columns:minmax(0,1fr) minmax(0,1.3fr)}
 .ml-page .ml-legend ul{grid-template-columns:minmax(0,1fr);gap:10px}
 .ml-page .ml-legend li{padding:0;border-left:0!important}
 .ml-page .ml-fmt th:nth-child(4),.ml-page .ml-fmt td:nth-child(4){display:none}
 .ml-page .ml-svc{grid-template-columns:repeat(2,auto);row-gap:14px}
 .ml-page .ml-svc li:nth-child(3){border-left:0}
}
@container (max-width:767px){
 .ml-page .ml-section{padding:52px 0}
 .ml-page .ml-wrap{padding:0 18px}
 .ml-page .ml-head{padding-left:14px}
 .ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-g5,.ml-page .ml-caps,.ml-page .ml-ccs,.ml-page .ml-std,.ml-page .ml-faqs,.ml-page .ml-cmpcs{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-facts,.ml-page .ml-five{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-facts li,.ml-page .ml-five li{border-left:0!important}
 .ml-page .ml-pcs>li,.ml-page .ml-paths>li,.ml-page .ml-fcs>li{grid-row:auto;display:flex;flex-direction:column}
 .ml-page .ml-cases>li.ml-case{grid-row:auto;display:flex;flex-direction:column}
 .ml-page a.ml-fc{display:flex;flex-direction:column}
 .ml-page .ml-fc__go{margin-top:auto}
 .ml-page .ml-pc__f,.ml-page .ml-pc__lv{margin-top:auto!important}
 .ml-page .ml-hero{padding:44px 0 28px}
 .ml-page .ml-hero__ph{display:none}
 .ml-page .ml-hero .ml-lat{width:120px;height:120px}
 .ml-page .ml-hfacts{grid-template-columns:minmax(0,1fr);gap:4px;margin-top:32px;padding:10px 4px}
 .ml-page .ml-hfacts li{border-left:0!important;padding:8px 16px}
 .ml-page .ml-hfacts li+li{border-top:1px solid var(--line)}
 .ml-page .ml-hfacts b,.ml-page .ml-hfacts small{white-space:normal}
 .ml-page .ml-btns .ml-btn{width:100%}
 .ml-page .ml-band{display:flex;flex-direction:column;align-items:flex-start;gap:12px;padding:24px 20px}
 .ml-page .ml-band .ml-lat:not(.ml-lat--br){display:none}
 .ml-page .ml-band .ml-btn{width:100%}
 .ml-page .ml-js{grid-template-columns:minmax(0,1fr);row-gap:14px;padding-top:0}
 .ml-page .ml-js li{flex-direction:row;flex-wrap:wrap;text-align:left;align-items:center;column-gap:14px;padding:16px}
 .ml-page .ml-js__n{position:static;transform:none;width:36px;height:36px;font-size:16px;box-shadow:none}
 .ml-page .ml-js li>.ml-ico{display:none}
 .ml-page .ml-js h3{margin:0!important}
 .ml-page .ml-js p{flex-basis:100%}
 .ml-page .ml-ds{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-ds li::before{display:none}
 .ml-page .ml-ds li{flex-direction:row;align-items:center;gap:14px;padding:10px}
 .ml-page .ml-ds__h{flex:none;width:136px}
 .ml-page .ml-ds p{padding:0}
 .ml-page .ml-sky{grid-template-columns:minmax(0,1fr);min-height:0}
 .ml-page .ml-sky__ph{display:none}
 .ml-page .ml-sky__panel{margin-left:0;padding:26px 18px;border-radius:0}
 .ml-page .ml-sky__panel b{font-size:44px}
 .ml-page .ml-sky__panel span{font-size:18px}
 .ml-page .ml-fmt thead{display:none}
 .ml-page .ml-fmt tr{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;padding:16px;border-bottom:1px solid var(--line)}
 .ml-page .ml-fmt tbody tr:last-child{border-bottom:0}
 .ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:0;border:0!important;white-space:normal!important}
 .ml-page .ml-fmt th:nth-child(4),.ml-page .ml-fmt td:nth-child(4){display:block}
 .ml-page .ml-fmt td small{display:inline}
 .ml-page .ml-faq__a{padding-left:20px}
 .ml-page .ml-laurel{gap:10px}
 .ml-page .ml-laurel svg{width:30px;height:30px}
 .ml-page .ml-laurel span{font-size:16.5px}
 .ml-page .ml-cta{padding-top:52px}
 .ml-page .ml-cta .ml-lat{width:120px;height:120px}
 .ml-page .ml-cpts{flex-direction:column;align-items:flex-start;gap:12px}
 .ml-page .ml-cpts li{padding:0}
 .ml-page .ml-cpts li+li{border-left:0}
 .ml-page .ml-cta .ml-btn{white-space:normal;text-align:center}
 .ml-page .ml-svc{grid-template-columns:minmax(0,1fr);justify-content:start;text-align:left}
 .ml-page .ml-svc li{padding:0}
 .ml-page .ml-svc li+li{border-left:0}
 .ml-page .ml-legend{padding:16px}
 .ml-page .ml-area__n small{display:none}
 .ml-page .ml-area__p{padding:14px 12px}
}
@container (max-width:480px){
 .ml-page .ml-facts,.ml-page .ml-five{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-area__bar{display:grid;grid-template-columns:auto minmax(0,1fr) auto;column-gap:12px;row-gap:6px;padding:14px 16px}
 .ml-page .ml-area__ic{grid-row:1/3;align-self:center;padding-right:12px}
 .ml-page .ml-area__n{grid-column:2;font-size:19px}
 .ml-page .ml-count{grid-column:2;grid-row:2;justify-self:start;padding:3px 10px;font-size:13px}
 .ml-page .ml-chev{grid-column:3;grid-row:1/3;align-self:center}
 .ml-page .ml-meta{grid-template-columns:minmax(0,1fr);row-gap:10px}
 .ml-page .ml-meta>span+span{padding-left:0;border-left:0}
 .ml-page .ml-quote__by b{padding-left:0;border-left:0}
 .ml-page .ml-ds li{flex-direction:column;align-items:stretch}
 .ml-page .ml-ds__h{width:auto}
 .ml-page .ml-sky__panel{grid-template-columns:minmax(0,1fr);row-gap:18px}
 .ml-page .ml-sky__panel p+p{border-left:0;border-top:1px solid rgba(255,255,255,.35);padding-top:18px}
 .ml-page .ml-case__h{flex-direction:column;align-items:flex-start;gap:10px}
}
.elementor-widget-html:has(.ml-page){width:100%}
@media (prefers-reduced-motion:reduce){.ml-page *{transition:none!important}.ml-page .ml-card:hover,.ml-page .ml-cap:hover,.ml-page .ml-js li:hover{transform:none}}
"""

JS = r"""<script>
(function(){var root=document.querySelector('.ml-page');if(!root)return;
/* same-page links: smooth, below the sticky header */
root.addEventListener('click',function(e){var a=e.target.closest('a[href^="#ml-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();var y=t.getBoundingClientRect().top+window.pageYOffset-80;window.scrollTo({top:y,behavior:'smooth'});});
/* FAQ: closed on load, one open at a time */
var faqs=root.querySelectorAll('details.ml-faq');faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d&&o.open)o.open=false;});});});
/* catalogue accordion: first open, one at a time */
var areas=[].slice.call(root.querySelectorAll('.ml-area'));
areas.forEach(function(li){var b=li.querySelector('.ml-area__bar'),p=li.querySelector('.ml-area__p');
 b.addEventListener('click',function(){var open=b.getAttribute('aria-expanded')==='true';
  areas.forEach(function(o){var ob=o.querySelector('.ml-area__bar');ob.setAttribute('aria-expanded','false');o.querySelector('.ml-area__p').hidden=true;o.classList.remove('is-open');});
  if(!open){b.setAttribute('aria-expanded','true');p.hidden=false;li.classList.add('is-open');}});});
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,600;6..72,700;6..72,800&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n')


# ---------------------------------------------------------------- the colour functions kti_mother reads (the domain's corporate mother page,
# later): the Afghanistan reference stylesheet's named colours → the Malaysia palette (DESIGN.md → Build values)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)


def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))


FIXED = {"#0f2922": "#022c28", "#0f2821": "#022c28", "#1d2a27": "#1b2421", "#3b4d44": "#2a3430", "#4f645a": "#4a5551",
         "#4d6258": "#4a5551", "#56625f": "#4a5551", "#64796e": "#6b7570", "#6e8378": "#6b7570", "#91a49a": "#9aa39f",
         "#5c7a34": "#1e7a55", "#c98a26": "#c78e04", "#6d4c6e": "#7536a2", "#2f7d6d": "#1e7a55", "#a8432f": "#a3600a", "#24584a": "#02382f"}


def recolour_hex(h):
    h = h.lower()
    if h in FIXED:
        return FIXED[h]
    r, g, b = _hex(h)
    hue, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hue *= 360
    if sat < .05:
        return h
    if 140 <= hue <= 175:                       # deep greens → the Malaysia deep green
        return _out(_hls(166, min(light, .3), min(.9, sat * 1.2)))
    if 30 <= hue <= 55 and light < .8:          # gold → the mock-ups' gold
        return _out(_hls(41, max(light, .55), .8))
    if hue <= 55:                               # creams → the cream
        return _out(_hls(40, max(light, .95), min(sat, .6)))
    return h


def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"


# ---------------------------------------------------------------- write (Elementor: ONE HTML widget, no markers, the in-page global footer)
CSS = (ks.base_css(X, VARS, ROT, fonts=("Inter", "Newsreader")) + NG + ks.footer_css("ml", accent="#0B5A43")
       + ".ml-page .ml-footer{--bf:Inter,sans-serif;--hf:Inter,sans-serif;--n:#0B1210;border-top:1px solid #DDE3DE}\n"
       + "body:has(.ml-page) #colophon{display:none!important}\n")   # the site's one-line footer: the page has the global one
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", "".join(H), flags=re.S)
text = re.sub(r"<[^>]+>", " ", body)
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != COUNTRY and os.path.isdir(os.path.join(ROOT, "countries", d))]
assert not [o for o in OTHERS if re.search(rf"\b{o}\b", text) and o != "Singapore"], [o for o in OTHERS if re.search(rf"\b{o}\b", text)]
assert not re.search(r"\d{2,3}[+%]|\b\d{1,3},\d{3}\+|\b\d\.\d/5\b", text), "a statistic (none published, Q2)"
assert not re.search(r"\b(elevate|unlock|unleash|empower(?:s|ed|ing)?|seamless|cutting-edge|world-class|transformative|holistic|leverage|robust|proven|delve)\b", text, re.I), "machine-made words (content-rules.md)"
assert not re.search(r"\b(organization|prioritize|program|customized)\b", text), "UK spelling"
assert "[forminator_form" not in body and "ml-enquire" not in body, "no enquiry section (user, 2026-12-14)"
assert "/contact-us/" not in body, "the Contact page is /contact/ (DOMAIN.md)"
for h in re.findall(r'href="(#[^"]+)"', body):
    assert re.search(rf'\sid="{h[1:]}"', body), h
assert len(re.findall(r"<details\b", body)) == 10
n = ks.write_page(OUT, X, CSS, H + [FOOT], JS, FONTS)
print(f"{OUT}: {n} bytes · {len(H)} sections ({', '.join(ORDER)}) · in-page global footer")
