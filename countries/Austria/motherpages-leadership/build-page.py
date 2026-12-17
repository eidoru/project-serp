#!/usr/bin/env python3
"""Austria · Leadership mother page ("Leadership Training Courses in Austria", products/motherpages-leadership).

  python3 -I countries/Austria/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/austria-motherpages-leadership.html

Stage 2, 2026-12-17, for the section map approved 2026-12-17 (user: "section map approved", every default of its
13 open questions). An ELEMENTOR site (Astra): ONE HTML widget (no form: every enquiry button → the Contact page in a
new tab, product rule 2026-12-14), the wrapper `.ml-page` with data-site-footer (the theme footer is the global KTI
footer), no markers (kti.elCreate / kti.elPut encode it).
- the WORDS: the checklist's 21 sections in its order, the live page 79330's 44 courses (course-catalogue.md, Columbia's
  5 areas: user, §5 = Columbia's directory), "half a day to 5 days", its 40 cities, the 3 knowlesti.sg reviews Columbia
  quotes word for word; no statistics, no trust line, no brochure band, no article links; UK spelling.
- the LOOK (DESIGN.md): each section drawn from its Austria mock-up section (off-white / pale teal / pale rose bands,
  wine eyebrows with a gold bar, white cards with tinted heads, navy card bands with a gold diagonal, the navy CTA over
  Vienna), in Columbia's finish (cards, subgrid rows, slim course footers, the accordion directory, the FAQ's two
  columns of five, the Elementor widget fix); Poppins 700 H2s, Plus Jakarta Sans titles, Inter text; every icon from
  the shared Style D library (kti_cardart) in the mock-ups' wine · gold · teal rotation; card photo banners are icon
  banners (user, 2026-12-17); every bottom row with text and a button is a card band (user, 2026-12-17).
Site facts from DOMAIN.md, the catalogue from course-catalogue.md, the palette from DESIGN.md → Build values, the map
from C/map/ (kti_build.country_map).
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
COUNTRY = S.product_dir_country             # "Austria"
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
CONTACT = SITE + "/contact-us/"             # DOMAIN.md → Contact 76798 (/contact/ redirects to a lunch talk: never linked)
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
CITIES = [c.strip() for c in re.sub(r"\s*\([^)]*\)", "", S.field("cities").split(":", 1)[1]).split(",")]
assert len(CITIES) == 40, len(CITIES)
MAP = kb.country_map(os.path.dirname(HERE))
assert MAP.cities == ["Vienna", "Linz", "Salzburg", "Innsbruck", "Graz"], MAP.cities

# ---------------------------------------------------------------- photos (stand-ins, DOMAIN.md → Stand-in images). Every wide people
# photo in the Media Library is already on a public page (2026-12-17): the hero takes a small case-study picture of the
# About page (not another page's hero), the CTA the Vienna picture of the Contact page (section map). Stage 4 replaces both.
PHOTOS = {"IMG-01": ("2026/12/case-study-financial-services-austria.webp", 80164, 1344, 896, "50% 50%"),   # §1 hero: leaders in a meeting
          "IMG-02": ("2026/12/vienna-stephansdom-old-town.webp", 80172, 1344, 896, "50% 45%")}           # §21 CTA: Vienna


def pic(slot, cls="ml-img", hero=False):
    """A photo slot. D11: a 1×1 GIF on phones (≤767px), so it is not downloaded there. Stand-in: data-standin."""
    src, mid, w, h, pos = PHOTOS[slot]
    load = 'loading="eager" fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


# ---------------------------------------------------------------- line icons (arrows, chevrons, ticks; kti_mother reads P)
P = {
 "check": '<path d="M20 6L9 17l-5-5"/>',
 "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "chevr": '<path d="M9 18l6-6-6-6"/>',
 "bolt": '<path d="M13 2L3 14h9l-1 8 10-12h-9z"/>',
 "sliders": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
 "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "headset": '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "chart": '<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
 "award": '<circle cx="12" cy="8" r="6"/><path d="M15.5 13.5L17 22l-5-3-5 3 1.5-8.5"/>',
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


TV = {t: t for t in ("wine", "gold", "teal", "navy")}
LVT = {"Foundation": "teal", "Intermediate": "gold", "Advanced": "wine"}     # the mock-ups' level chips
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


def band(title, line, text, href):
    """A card band (D8): navy, a thin gold diagonal, title + line left, the wine button right; no photo (Columbia rule)."""
    return (f'<div class="ml-band"><span class="ml-band__t"><b>{title}</b><span>{line}</span></span>{btn(href, text)}</div>')


def ticks(items, cls="ml-ticks"):
    return f'<ul class="{cls}">' + "".join(f'<li>{L("check", 18, 3)}<span>{x}</span></li>' for x in items) + "</ul>"


def rule_row(inner):
    """A centred row between two short gold rules (the mock-ups' lone buttons and lines)."""
    return f'<div class="ml-rrow">{inner}</div>'


H = []


def sec(sid, body, bg="w", cls=""):
    H.append(f'<section id="ml-{sid}" class="ml-section ml-bg-{bg}{(" " + cls) if cls else ""}"><div class="ml-wrap">{body}</div></section>')


# ================================================================ §1 HERO (1-s01: off-white, copy left, the photo right in a white frame
# with a gold shape behind it, 4 white fact tiles under both; the trust line dropped: no published figure)
hfacts = [("people", "wine", str(N), "Leadership Courses"), ("column-chart", "gold", "Foundation to", "Advanced"),
          ("monitor", "teal", "Onsite / Virtual /", "Blended"), ("gears", "navy", "Customised to", "Your Organisation")]
H.append(f'''<section id="ml-hero" class="ml-hero"><div class="ml-wrap"><div class="ml-hero__grid"><div class="ml-hero__copy">
<p class="ml-eye">Leadership development for Austrian organisations</p>
<h1 class="ml-h1">Leadership Training Courses in {COUNTRY}</h1>
<p class="ml-hero__sub">Build Better Leaders. Drive Real Business Results.</p>
<p class="ml-hero__p">Practical leadership development for first-time supervisors, managers and senior leaders. Strengthen judgement, communication, people leadership and organisational performance.</p>
<div class="ml-btns">{btn("#ml-catalogue", "Browse All Courses")}{ext(CONTACT, "Help Me Choose a Course", "ml-btn ml-btn--line")}</div></div>
<div class="ml-hero__ph" data-img="IMG-01"><div class="ml-hero__frame">{pic("IMG-01", "ml-hero__img", hero=True)}</div></div></div>
<ul class="ml-hfacts">{"".join(f'<li><span class="ml-sq t-{t}">{I(i, t, 30, tint(t))}</span><span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in hfacts)}</ul></div></section>''')

# ================================================================ §2 WHAT (1-s02: pale teal; copy left, 2 × 2 tinted capability cards right,
# 6 white fact cards in a row, the "Available courses" link)
caps = [("mindset", "wine", "Lead Yourself", "Self-awareness, focus and resilience"),
        ("people", "teal", "Lead a Team", "Direction, trust and shared results"),
        ("plant", "gold", "Develop Others", "Coaching, feedback and growth"),
        ("column-chart", "wine", "Lead Change", "Clarity and care through change")]
facts = [("target", "wine", "Best For", "Supervisors, managers and senior leaders at all levels."),
         ("summit", "gold", "Common Goals", "Stronger leadership, more engaged teams and better results."),
         ("layers", "teal", "Learning Levels", "Foundation, intermediate and advanced."),
         ("calendar", "wine", "Typical Duration", "Half a day to 5 days, depending on the course."),
         ("monitor", "teal", "Delivery Options", "Onsite, virtual (instructor-led) or blended."),
         ("gears", "gold", "Customisation", "Tailored to your industry, context and leadership goals.")]
sec("what", f'''{head("The capability behind the role", "What Does Leadership Training Build Inside an Organisation?")}<div class="ml-what"><div class="ml-what__copy">
<p>Leadership training for organisations develops the practical mindsets, skills and behaviours needed to lead people, work well with others and deliver results.</p>
<p>It helps leaders at every level strengthen how they think, communicate and make decisions, so they lead with more clarity, confidence and impact.</p>
<p>Courses run onsite across {COUNTRY}, live online or blended, with examples from Austrian workplaces: the aim is stronger teams and an organisation ready for what comes next.</p></div>
<ul class="ml-caps">{"".join(f'<li class="ml-cap t-{t}"><span class="ml-sq">{I(i, t, 30, "#fff")}</span><span><b>{h}</b><small>{q}</small></span></li>' for i, t, h, q in caps)}</ul></div>
<ul class="ml-facts">{"".join(f'<li class="ml-card t-{t}">{I(i, t, 40)}<b>{h}</b><span>{q}</span></li>' for i, t, h, q in facts)}</ul>
<p class="ml-more"><b>Available courses:</b> <a class="ml-link" href="#ml-catalogue">{N} courses across {len(AREAS)} capability <span class="ml-nw">areas{L("arrow", 18)}</span></a></p>''', "t")

# ================================================================ §3 PROBLEMS (1-s03/04: pale rose; 6 white cards 3-up: tag pill, icon left,
# the question, a 2-line line, the slim course footer (Columbia rule); the navy card band)
probs = [("summit", "wine", "New Leaders", "teal", "Moving from Individual Contributor to Manager?", "Build the mindset, skills and confidence to lead others effectively.", "Transitioning to Leadership"),
         ("layers", "gold", "Team Effectiveness", "gold", "Struggling to Delegate Effectively?", "Let go of the right work, build trust and create greater team ownership.", "Delegation and Empowerment"),
         ("plant", "teal", "People Development", "teal", "Want to Be a More Effective Coach?", "Practical coaching skills that build capability and confidence.", "Coaching and Mentoring Skills"),
         ("people", "wine", "Stakeholder Influence", "wine", "Finding It Hard to Gain Buy-in and Influence?", "Communicate with impact, build alignment and bring others on board.", "Leadership and Influence"),
         ("chat", "teal", "Performance Leadership", "teal", "Avoiding Difficult Performance Conversations?", "Hold clear, constructive conversations that drive improvement.", "Performance Management"),
         ("cycle", "gold", "Leading Change", "gold", "Facing Resistance When Leading Change?", "Lead change with clarity, bring people with you and keep the momentum.", "Change Management and Leadership")]


def pcard(i, t, tag, tt, q, line, foot, hcls=""):
    hc = f' class="{hcls}"' if hcls else ""
    return (f'<li class="ml-card ml-pc t-{t}"><div class="ml-pc__top">{pill(tag, tt)}</div>'
            f'<div class="ml-pc__b"><span class="ml-pc__ic">{I(i, t, 44)}</span><div><h3{hc}>{q}</h3><p>{line}</p></div></div>{foot}</li>')


def cfoot(c):
    return ext(C(c)["url"], f'<span class="ml-pc__l"><small>Recommended course</small><b>{c}</b></span><span class="ml-pc__go">{L("arrow", 16)}</span>', "ml-pc__f")


sec("problems", head("Start with the problem", "What Is Getting in the Way of Better Leadership?",
                     "Pick the challenge that sounds most like your team today; each one points to a course that tackles it.")
    + f'<ul class="ml-g3 ml-pcs">{"".join(pcard(i, t, tag, tt, q, line, cfoot(c)) for i, t, tag, tt, q, line, c in probs)}</ul>'
    + band("Not sure which course fits the problem?", "Tell us what is getting in the way and we will suggest a starting point.", "Get a Recommendation", CONTACT), "r")

# ================================================================ §4 FEATURED (2-s01: off-white; 6 cards 3-up; the photo banners are Style D
# icon banners (user, 2026-12-17) with the area pill and the mock-ups' gold corner; title, 2 lines, audience · level, "View Course")
feat = [("summit", "wine", "Foundations of Leadership", "Build a strong leadership mindset, clarify your role and lead with confidence from the start.", "New leaders"),
        ("chat", "teal", "Leadership Communication", "Communicate clearly, build trust and lead constructive, results-focused conversations.", "All leaders"),
        ("target", "gold", "Strategic Leadership", "Think and lead strategically, set direction and turn plans into business results.", "Senior leaders"),
        ("cycle", "wine", "Change Management and Leadership", "Lead change with clarity and confidence, engage people and build lasting adoption.", "Change leaders"),
        ("people", "teal", "Inclusive Leadership", "Create an environment where diverse people, perspectives and talents can thrive.", "All leaders"),
        ("monitor", "gold", "Leadership in Digital Transformation", "Lead digital change, align people and technology, and drive innovation.", "Project leaders")]
AREA_OF = {c["name"]: a["name"] for a in AREAS for c in a["courses"]}


def fcard(i, t, c, line, aud):
    inner = (f'<span class="ml-fc__h">{I(i, t, 76, tint(t))}<span class="ml-pill t-{t}">{AREA_OF[c]}</span></span>'
             f'<b class="ml-fc__t">{c}</b><small class="ml-fc__d">{line}</small>'
             f'<span class="ml-fc__f"><span class="ml-meta"><span>{I("people", t, 20)}{aud}</span><span>{lv(C(c)["level"])}</span></span>'
             f'<span class="ml-go">View Course{L("arrow", 16)}</span></span>')
    return '<li class="ml-fcli">' + ext(C(c)["url"], inner, f"ml-card ml-fc t-{t}") + "</li>"


sec("featured", head("Popular starting points", "Leadership Courses Organisations Choose Most Often",
                     f"Six courses organisations in {COUNTRY} ask for most, from first leadership steps to strategy and digital change.")
    + f'<ul class="ml-g3 ml-fcs">{"".join(fcard(*f) for f in feat)}</ul>', "w")

# ================================================================ §5 CATALOGUE = Columbia's directory (user, 2026-12-17): the accordion, first
# open, one at a time; course cards 4-up with a simple icon banner and the level chip, 2-line lines, "View course" footer
AREA = [("people", "wine"), ("gears", "teal"), ("column-chart", "gold"), ("handshake", "wine"), ("layers", "teal")]


def ccard(c, t, i):
    return ("<li>" + ext(c["url"], f'<span class="ml-cc__ban">{I(i, t, 32, tint(t))}{lv(c["level"])}</span><b>{c["name"]}</b><small>{c["line"]}</small><span class="ml-cc__go">View course{L("arrow", 16)}</span>', "ml-cc")
            .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")


acc = []
for k, a in enumerate(AREAS):
    i, t = AREA[k]
    op = k == 0
    acc.append(f'<li class="ml-area t-{t}{" is-open" if op else ""}"><h3 class="ml-area__h"><button type="button" class="ml-area__bar" id="ml-ab{k + 1}" '
               f'aria-expanded="{"true" if op else "false"}" aria-controls="ml-ap{k + 1}">{I(i, t, 36, "#fff")}'
               f'<span class="ml-area__n">{a["name"]}<small>{a["line"]}</small></span>'
               f'<span class="ml-count">{len(a["courses"])} Courses</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></button></h3>'
               f'<div class="ml-area__p" id="ml-ap{k + 1}" role="region" aria-labelledby="ml-ab{k + 1}"{"" if op else " hidden"}>'
               f'<ul class="ml-ccs">{"".join(ccard(c, t, i) for c in a["courses"])}</ul></div></li>')
sec("catalogue", head("Course directory", f"Explore All {N} Leadership Courses",
                      f"{N} leadership courses across {len(AREAS)} capability areas. Open an area, then any course for its objectives, outline and delivery options.")
    + f'<ul class="ml-acc">{"".join(acc)}</ul>', "t")

# ================================================================ §6 PATHWAYS (2-s03: pale rose; 3 white cards: icon + title + promise, 3 numbered
# real courses of the card's own level (product rule 2026-12-16; the mock-up's step words as their lines), one level per
# footer; the level legend strip)
paths = [("summit", "wine", "New &amp; Aspiring Leaders", "Build your leadership foundation, gain practical skills and grow into your role with confidence.", "Foundation",
          [("Foundations of Leadership", "Build the basics: your role and leadership mindset."),
           ("Transitioning to Leadership", "Develop core skills to communicate, prioritise and lead."),
           ("Leadership Skills for New Managers", "Lead in practice in real leadership situations.")]),
         ("people", "teal", "Established Managers", "Strengthen your leadership impact, lead teams more effectively and drive results in a changing environment.", "Intermediate",
          [("Coaching and Mentoring Skills", "Refine your leadership with new perspectives and tools."),
           ("Leading High-Performance Teams", "Foster collaboration and keep performance high."),
           ("Change Management and Leadership", "Lead through complexity and turn change into results.")]),
         ("laurel", "gold", "Senior Executives", f"Lead with strategic focus, shape the future of your organisation and create long-term value in {COUNTRY} and beyond.", "Advanced",
          [("Strategic Leadership", "Sharpen strategic focus and set the right priorities."),
           ("Transformational Leadership", "Lead transformation, innovation and sustainable growth."),
           ("Leadership in Digital Transformation", "Create lasting impact as technology changes the work.")])]
for *_, level, cs in paths:
    assert all(C(c)["level"] == level for c, _ in cs), (level, cs)


def path(i, t, h, p, level, cs):
    rows = "".join(f'<li><span class="ml-num">{n}</span>' + ext(C(c)["url"], f'<b>{c}</b><small>{d}</small>', "ml-path__c") + "</li>" for n, (c, d) in enumerate(cs, 1))
    return (f'<li class="ml-card ml-path t-{t}"><div class="ml-path__top">{I(i, t, 56)}<div><h3 class="ml-t1">{h}</h3><p class="ml-d3">{p}</p></div></div>'
            f'<ol>{rows}</ol><p class="ml-path__f"><span>Level</span>{lv(level)}</p></li>')


legend = [("Foundation", "Build core leadership knowledge and readiness."), ("Intermediate", "Apply and deepen your leadership skills in practice."),
          ("Advanced", "Lead complex challenges and drive organisation-wide impact.")]
sec("pathways", head("Choose your route", "Three Leadership Paths. Different Starting Points.",
                     "Three starting points, matched to where your leaders are today. Each lists three courses of its level to begin with.")
    + f'<ul class="ml-g3 ml-paths">{"".join(path(*p) for p in paths)}</ul>'
    + '<div class="ml-legend"><b>Level Legend:</b><ul>' + "".join(f'<li>{lv(n)}<span class="ml-d2">{d}</span></li>' for n, d in legend) + "</ul></div>", "r")

# ================================================================ §7 COMPARE (3-s01: off-white; tinted column heads with an icon over the
# course, row labels with icons on teal; phones: 4 stacked cards)
cmp = [("Foundations of Leadership", "column-chart", "wine", "When you are new to a leadership role or want to strengthen the basics.", "Build essential leadership skills, mindset and practical tools.", "New and emerging leaders, team leads and future leaders."),
       ("Building Your Leadership Identity", "mindset", "gold", "When you want to lead with more clarity, confidence and authenticity.", "Clarify your leadership style, values and impact as a leader.", "Leaders who want to deepen self-awareness and lead with intent."),
       ("Delegation and Empowerment", "people", "teal", "When you want to free up capacity, develop others and build ownership.", "Delegate well, give your team ownership and lift performance.", "Managers who want to develop their team and remove bottlenecks."),
       ("Strategic Leadership", "target", "wine", "When you are ready to think more broadly, set direction and drive change.", "Lead with a bigger picture, align people and create lasting impact.", "Experienced leaders, heads of teams or functions.")]
RQ = [("Level", "layers"), ("When to Choose", "calendar"), ("Main Purpose", "target"), ("Best For", "people")]


def cval(k, c, when, purpose, best):
    return [lv(C(c)["level"]), when, purpose, best][k]


thead = '<tr><td class="ml-cmp__corner"><span>Compare</span></td>' + "".join(
    f'<th scope="col" class="t-{t}">' + ext(C(c)["url"], f'{I(i, t, 40, tint(t))}<span>{c}</span>') + "</th>" for c, i, t, *_ in cmp) + "</tr>"
tbody = "".join(f'<tr><th scope="row"><span>{I(ri, "teal", 26, "#E8F1F1")}{rk}</span></th>' + "".join(f"<td>{cval(k, c, *v)}</td>" for c, i, t, *v in cmp) + "</tr>"
                for k, (rk, ri) in enumerate(RQ))
cards = "".join(f'<li class="ml-card ml-cmpc t-{t}">' + ext(C(c)["url"], f'{I(i, t, 34, tint(t))}<b>{c}</b>', "ml-cmpc__h") + "<dl>"
                + "".join(f"<div><dt>{rk}</dt><dd>{cval(k, c, *v)}</dd></div>" for k, (rk, _) in enumerate(RQ)) + "</dl></li>" for c, i, t, *v in cmp)
sec("compare", head("Compare options", "Compare Popular Courses", "Four of the most requested courses side by side, to help you shortlist.")
    + f'<div class="ml-cmp"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="ml-cmpcs">{cards}</ul>', "w")

# ================================================================ §8 JOURNEY (3-s02: pale teal; 5 tinted step cards under numbered coloured dots
# on a gold line, the Outcomes panel right with 6 ticks, written as aims)
steps = [("mindset", "wine", "Understand", "Build self-awareness, recognise your leadership impact and define where you want to grow."),
         ("signpost", "gold", "Lead", "Apply core leadership skills, make clear decisions and create direction for your team."),
         ("plant", "teal", "Develop", "Strengthen your team, build new capabilities and create the conditions for others to grow."),
         ("people", "wine", "Influence", "Build trust, drive collaboration and bring others on board for common goals."),
         ("column-chart", "gold", "Transform", "Create lasting change, lift team and business performance and widen your impact.")]
outs = ["Stronger, more effective managers", "Better delegation and clearer ownership", "Stronger performance conversations",
        "More confident and capable teams", "Teams more likely to stay and grow", "Stronger business impact across the organisation"]
sec("journey", head("From self to organisation", "A Leadership Journey That Builds in Stages",
                    "A practical development journey that starts with you, grows through your team and creates a bigger impact across the organisation.")
    + '<div class="ml-jgrid"><ol class="ml-js">' + "".join(f'<li class="t-{t}"><span class="ml-js__n">{n}</span>{I(i, t, 44, tint(t))}<h3>{h}</h3><p class="ml-d3">{p}</p></li>' for n, (i, t, h, p) in enumerate(steps, 1)) + "</ol>"
    + '<div class="ml-card ml-outs"><p class="ml-outs__h">The Outcomes</p><ul>' + "".join(f'<li><span class="ml-box">{L("check", 14, 3.2)}</span><span>{o}</span></li>' for o in outs) + "</ul>"
    + '<p class="ml-note">What the programmes aim for; results depend on each organisation.</p></div></div>', "t")

# ================================================================ §9 SKILLS (3-s03: pale rose; 6 white cards 3-up: tag pill, icon left, title,
# line, a level chip; the navy card band "From Knowledge to Capability")
skills = [("people", "wine", "Self-Leadership", "teal", "Lead Yourself Effectively", "Stay clear, focused and resilient, and lead with consistency.", "Foundation"),
          ("chat", "gold", "Communication &amp; Clarity", "gold", "Communicate with Impact", "Create clarity, give useful feedback and keep the team aligned.", "Foundation"),
          ("layers", "teal", "Delegation &amp; Accountability", "teal", "Delegate and Build Ownership", "Give the right work to the right people and follow through.", "Intermediate"),
          ("plant", "wine", "Coaching &amp; Development", "wine", "Develop People and Potential", "Support growth, build on strengths and help others take the next step.", "Intermediate"),
          ("network", "teal", "Influence &amp; Collaboration", "teal", "Bring People Together", "Build trust, handle different views and achieve more together.", "Intermediate"),
          ("cycle", "gold", "Strategic &amp; Change Leadership", "gold", "Drive Change and Impact", "Think ahead, steer change and turn plans into results.", "Advanced")]
sec("skills", head("Skills and capabilities", "What Stronger Leadership Looks Like at Work",
                   "Six capabilities the courses build, each marked with the level where it is usually developed.")
    + f'<ul class="ml-g3 ml-pcs">{"".join(pcard(i, t, tag, tt, q, line, f"<p class=ml-pc__lv>{lv(l)}</p>", "ml-t1") for i, t, tag, tt, q, line, l in skills)}</ul>'
    + band("From Knowledge to Capability", "Our training is designed around what leaders need to do differently after the programme.", "Explore Leadership Courses", "#ml-catalogue"), "r")

# ================================================================ §10 APPLICATIONS (4-s01: off-white; 6 cards 3-up with a tinted head (icon +
# function), 4 one-line ticks; the centred wine button between gold rules: a button alone, no band (U39, §9 has one))
apps = [("people", "wine", "Human Resources", ["Lead and support organisational change", "Strengthen feedback and development", "Build a culture of trust and engagement", "Coach and enable managers effectively"]),
        ("coins", "gold", "Finance", ["Lead with clarity in times of change", "Align teams on priorities and goals", "Make and communicate tough decisions", "Build collaboration across functions"]),
        ("column-chart", "teal", "Sales", ["Lead high-performing sales teams", "Build motivation and resilience", "Drive customer focus and collaboration", "Manage pressure and changing targets"]),
        ("gears", "teal", "Operations", ["Lead for efficiency and quality", "Coordinate teams across locations", "Solve problems and remove blockers", "Drive continuous improvement"]),
        ("headset", "wine", "Customer Service", ["Lead service teams with empathy", "Strengthen communication in daily work", "Handle difficult situations confidently", "Build a consistent service culture"]),
        ("summit", "gold", "Leadership &amp; Strategy", ["Turn strategy into clear action", "Align and engage key stakeholders", "Lead through complexity and uncertainty", "Build long-term leadership capability"])]
assert max(len(x) for *_, b in apps for x in b) <= 40
sec("applications", head("Where leadership shows up", "Where Leadership Skills Show Up Every Day", "How leadership training shows up in the day-to-day work of each function.")
    + '<ul class="ml-g3">' + "".join(f'<li class="ml-card ml-app t-{t}"><div class="ml-app__h">{I(i, t, 40, tint(t))}<h3>{h}</h3></div>{ticks(b)}</li>' for i, t, h, b in apps) + "</ul>"
    + rule_row(ext(CONTACT, "Discuss Your Use Cases" + L("arrow", 18), "ml-btn")) + '<p class="ml-rrow__p">Tell us where your leaders work and what they need to do better.</p>', "w")

# ================================================================ §11 IN AUSTRIA (4-s02: pale teal; 4 white cards in a row (icon, title, line);
# 2 fact tiles left (real facts, Q2), the country map right with the mock-up's cities, Vienna marked (Q4))
loc = [("factory", "wine", "Industry-Relevant Examples", f"Realistic, {COUNTRY}-specific scenarios from a wide range of industries."),
       ("people", "teal", "Leading Across Cultures", "Build leadership and collaboration in diverse, multicultural teams."),
       ("lectern", "gold", "Facilitator Matching", "Work with experienced trainers who understand your industry and context."),
       ("map-pin", "teal", f"{COUNTRY}-Wide Delivery", f"Flexible formats, onsite, virtual or blended, for teams across {COUNTRY}.")]
sec("local", head("Built for workplace reality", f"Leadership Development for Organisations in {COUNTRY}",
                  f"Courses shaped for the organisations, sectors and cities of {COUNTRY}, onsite or live online.")
    + '<div class="ml-locgrid"><div class="ml-locl"><ul class="ml-locs">' + "".join(f'<li class="ml-card ml-loc t-{t}"><div class="ml-loc__h">{I(i, t, 44)}<h3>{h}</h3></div><p>{p}</p></li>' for i, t, h, p in loc) + "</ul>"
    + f'<div class="ml-locfacts"><p class="ml-fact t-wine">{I("people", "wine", 48, tint("wine"))}<span><b>{N}</b>Leadership Courses</span></p>'
      f'<p class="ml-fact t-gold">{I("map-pin", "gold", 48, tint("gold"))}<span><b>{len(CITIES)}</b>Cities Across {COUNTRY}</span></p></div></div>'
      f'<div class="ml-map">{MAP.svg("ml-kmap", label=f"Map of {COUNTRY} showing {MAP.sentence()}")}</div></div>', "t")

# ================================================================ §12 DELIVERY (4-s03: pale rose; 5 step cards with tinted icon heads and
# chevrons between them; "What You Can Expect" ticked panel right (7))
dsteps = [("book", "wine", "Explain", "Build a clear understanding of key concepts and principles."),
          ("monitor", "gold", "Demonstrate", "See how it works in practical, real-world situations."),
          ("people", "teal", "Practise", "Try it out in a safe setting with guided feedback."),
          ("target", "wine", "Apply", "Transfer the skills to your own workplace challenges."),
          ("cycle", "gold", "Reflect", "Review, learn and identify what to do differently.")]
expect = ["Interactive discussion and peer learning", f"Realistic, {COUNTRY}-relevant scenarios", "Practical tools you can use right away",
          "Guided practice with expert feedback", "Action planning for lasting impact", "A reply within one working day", f"Onsite across {COUNTRY}, virtual or blended"]
assert len(expect) == 7
sec("delivery", head("The learning experience", "From Explanation to Workplace Application",
                     "Each programme moves from explanation to practice and on to use at work.")
    + '<div class="ml-dgrid"><ol class="ml-ds">' + "".join(f'<li class="ml-card t-{t}"><span class="ml-ds__h">{I(i, t, 44, tint(t))}</span><h3>{h}</h3><p class="ml-d3">{p}</p></li>' for i, t, h, p in dsteps) + "</ol>"
    + f'<div class="ml-card ml-exp"><p class="ml-exp__h">What You Can Expect</p>{ticks(expect)}</div></div>', "r")

# ================================================================ §13 FORMATS (5-s01: off-white; the table: format with a tinted icon · duration ·
# best for · delivery chips · key benefits; no prices; stacked on phones; the navy card band)
fmts = [("coffee", "wine", "Lunch &amp; Learn", "60–90 min", "Focused input, quick team development", "ov", "Practical insights, low time commitment, high relevance"),
        ("hourglass", "gold", "Half-Day", "~3–4 hours", "Targeted skill building with team application", "ovb", "Deepen one key topic and build a shared language"),
        ("calendar", "teal", "1-Day", "~6–7 hours", "Core leadership topics with practice and reflection", "ovb", "Build knowledge, develop skills, plan next steps"),
        ("layers", "wine", "2-Day", "2 × 6–7 hours", "Behaviour change and real business application", "ob", "Go deeper, practise in context, make it last"),
        ("network", "teal", "Multi-Session", "3–6 sessions over weeks", "Sustained development in the flow of work", "ovb", "Build new habits and track progress over time"),
        ("tools", "gold", "Custom Pathway", "Flexible", "Specific leadership goals, contexts or needs", "ovb", "Tailored design, maximum relevance and impact")]
DL = {"o": ("Onsite", "teal"), "v": ("Virtual", "teal"), "b": ("Blended", "wine")}
FH = [("Format", None), ("Duration", "calendar"), ("Best For", "target"), ("Delivery Options", "layers"), ("Key Benefits", "column-chart")]
trs = "".join(f'<tr class="t-{t}"><th scope="row"><span class="ml-fmt__f"><span class="ml-sq ml-sq--s">{I(i, t, 26, tint(t))}</span>{f}</span></th><td data-label="Duration">{du}</td><td data-label="Best For">{bf}</td>'
              f'<td data-label="Delivery Options"><span class="ml-dl">{"".join(f"<span>{DL[k][0]}</span>" for k in d)}</span></td><td data-label="Key Benefits"><span class="ml-kb">{kb_}</span></td></tr>' for i, t, f, du, bf, d, kb_ in fmts)
# the "at a glance" card (Tweaks 1, Columbia's structure): 4 points drawn from the table's own cells, no new claims
glance = [("hourglass", "gold", "From 60–90 minutes to several weeks"), ("monitor", "teal", "Onsite, virtual or blended delivery"),
          ("target", "wine", "From quick team input to sustained development"), ("tools", "gold", "A custom pathway for specific goals")]
ths = "".join(f'<th scope="col">' + (f'<span class="ml-fmt__th">{I(ic, "wine", 22, "#E8F1F1")}{h}</span>' if ic else h) + "</th>" for h, ic in FH)
sec("formats", head("Programme formats", "Choose the Depth That Fits Your Team", "Six formats, from a lunchtime session to a custom pathway over several months.").replace('class="ml-head"', 'class="ml-head ml-head--dash"', 1)
    + f'<div class="ml-fmt"><table><colgroup><col style="width:19%"><col style="width:15%"><col style="width:25%"><col style="width:18%"><col style="width:23%"></colgroup><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>'
    + f'<div class="ml-glance"><p class="ml-glance__h"><span class="ml-sq ml-sq--s t-teal">{I("calendar", "teal", 26, tint("teal"))}</span><b>Programme Formats at a Glance</b></p><ul>'
    + "".join(f'<li><span class="ml-sq ml-sq--s t-{t}">{I(i, t, 24, tint(t))}</span><span class="ml-d2">{x}</span></li>' for i, t, x in glance) + "</ul></div>"
    + band("Not sure which format fits?", "Tell us your goals, group size and timeline, and we will suggest the right depth.", "Help Me Choose the Right Format", CONTACT), "w")

# ================================================================ §14 STANDARD VS CUSTOMISED (5-s02: pale teal; 2 list cards with tinted heads,
# 5 white point tiles, the centred wine button → the Customized page)
std = ["Established leadership frameworks and models", "Best-practice tools and practical methods", "Interactive, application-focused learning",
       "A high-quality, consistent learning experience", "Aligned with recognised leadership capabilities"]
cus = ["Focus areas and learning priorities", "Business context and real organisational challenges", "Industry, function and leadership level",
       "Relevant cases, examples and practice scenarios", "Links to your leadership or talent initiatives"]
five = [("target", "wine", "Contextualise", "Your sector and situations"), ("mindset", "gold", "Personalise", "Your leaders’ level and needs"),
        ("map-pin", "teal", "Localise", f"Examples from {COUNTRY}"), ("chain", "wine", "Align", "Your leadership framework"),
        ("column-chart", "gold", "Measure", "Clear goals to track progress")]
sec("custom", head("A solid core. Your context.", "Standard Programme or Customised Leadership Pathway?", "Run a course as it stands, or let us shape it around your organisation.")
    + f'<div class="ml-std"><div class="ml-card ml-list t-teal"><p class="ml-list__h">{I("layers", "teal", 36, tint("teal"))}<b>What Stays Standard</b></p>{ticks(std)}</div>'
      f'<div class="ml-card ml-list t-wine"><p class="ml-list__h">{I("tools", "wine", 36, tint("wine"))}<b>What We Customise</b></p>{ticks(cus)}</div></div>'
    + '<ul class="ml-five">' + "".join(f'<li class="ml-card">{I(i, t, 44)}<b>{h}</b><span class="ml-d2">{p}</span></li>' for i, t, h, p in five) + "</ul>"
    + f'<div class="ml-centre">{ext(CUSTOM, "Discuss Customised Training" + L("arrow", 18), "ml-btn ml-btn--wide")}</div>', "t")

# ================================================================ §15 FACILITATORS (5-s03: pale rose; 6 white tiles 6-up (icon, two-line title,
# a 1-line description), the line between gold rules: no button drawn, no band)
facs = [("people", "wine", "Leadership Experience", "Practical experience of leading teams"),
        ("layers", "gold", "Subject Expertise", "Depth in the course topic"),
        ("chat", "teal", "Facilitation Skill", "Engaging, practical sessions"),
        ("factory", "wine", "Industry Relevance", "Examples from your sector"),
        ("target", "gold", "Outcome Focus", "Learning tied to your goals"),
        ("handshake", "teal", "Audience Fit", "Matched to your leaders’ level")]
sec("facilitators", head("The right expertise for the programme", "How Facilitator Matching Supports the Learning",
                         "Each programme is led by a facilitator chosen for your leaders, your sector and your goals.")
    + '<ul class="ml-g6">' + "".join(f'<li class="ml-card ml-fac t-{t}">{I(i, t, 48)}<h3>{h}</h3><p>{p}</p></li>' for i, t, h, p in facs) + "</ul>"
    + rule_row('<p class="ml-rrow__t">We match facilitator expertise to the programme objectives, audience and organisational context.</p>'), "r")

# ================================================================ §16 TESTIMONIALS (6-s01: off-white; 3 quote cards with a tinted foot: logo +
# organisation (no stars, portraits or invented reviewers); "Read All Reviews" between gold rules)
# The 3 knowlesti.sg reviews Columbia's page quotes, word for word (Q3); logos in this site's Media Library (200 × 200, shown at 56)
revs = [("Yes, the strategic frameworks shared are highly practical and worth learning for career growth.", "Nanyang Polytechnic", "2026/12/Nanyang-Polytechnic_Logo.webp", "teal"),
        ("Yes, I would recommend it. Gaining a clear framework on communication styles is highly useful for de-escalating tough client situations", "Ministry of Education Singapore", "2026/12/Ministry-of-Education_Logo.webp", "wine"),
        ("Yes, definitely. because it offers highly practical insights that help you navigate your role and better manage relationships within your team.", "School of the Arts Singapore", "2026/12/School-of-Arts-Singapore_Logo.webp", "gold")]
sec("testimonials", head("Participant feedback", "What Organisations and Participants Say", "Written feedback from organisations we have trained, published word for word on our reviews page.")
    + '<ul class="ml-g3 ml-quotes">' + "".join(f'<li class="ml-card ml-quote t-{t}"><span class="ml-qm" aria-hidden="true">“</span><blockquote><p>{q}</p></blockquote>'
                                               f'<p class="ml-quote__by"><img src="{UP}{logo}" alt="{who} logo" width="200" height="200" loading="lazy" decoding="async"><b>{who}</b></p></li>' for q, who, logo, t in revs) + "</ul>"
    + rule_row(ext(REVIEWS, "Read All Reviews" + L("arrow", 18), "ml-link")), "w")

# ================================================================ §17 PRACTICE (6-s02: pale teal; 3 cards with a tinted head (icon + title) and
# 4 rows (Challenge · Audience · Solution · Application) with icons; example programmes: no results claimed)
cases = [("people", "wine", "First-Time Managers",
          ["New managers feel unsure in their role and lack a clear sense of priorities.", "New and recently appointed managers across departments.",
           "A practical, hands-on programme on role clarity, core skills and mindset.", "Participants apply the tools in their own teams and leave with next steps."]),
         ("chat", "teal", "Delegation",
          ["Leaders are too involved in operations, which limits team ownership.", "Team and department leaders with a heavy day-to-day workload.",
           "A focused course on effective delegation, trust and follow-up.", "Delegation is practised on real cases, ready for daily leadership."]),
         ("column-chart", "gold", "Performance Conversations",
          ["Performance discussions are often postponed or feel uncomfortable.", "Managers and team leaders across the organisation.",
           "Practical training with a clear structure and realistic conversation practice.", "Participants prepare a real performance conversation as their next step."])]
CROWS = [("Challenge", "target", "wine"), ("Audience", "people", "teal"), ("Solution", "layers", "gold"), ("Application", "gears", "teal")]
sec("practice", head("From challenge to application", "Leadership Training in Practice",
                     f"Illustrations of typical programmes for organisations in {COUNTRY}, not client results.")
    + '<ul class="ml-g3 ml-cases">' + "".join(
        f'<li class="ml-card ml-case t-{t}"><div class="ml-case__h">{I(i, t, 48, tint(t))}<h3>{h}</h3>{pill("Example programme", t)}</div><dl>'
        + "".join(f'<div><dt>{I(ri, rt, 30)}<span>{rk}</span></dt><dd>{v}</dd></div>' for (rk, ri, rt), v in zip(CROWS, rows)) + "</dl></li>"
        for i, t, h, rows in cases) + "</ul>", "t")

# ================================================================ §18 INSIGHTS (6-s03: pale rose; 5 white cards 5-up: icon, title, line; no links)
ins = [("mindset", "wine", "Leadership Starts With Self-Awareness", "Clearer self-knowledge leads to more deliberate decisions and stronger collaboration."),
       ("layers", "gold", "Practice Makes Leadership Stick", "New behaviours take hold through real application, reflection and repetition."),
       ("people", "teal", "Delegation Is a Development Tool", "It creates capacity, builds trust and helps people grow into more responsibility."),
       ("cycle", "gold", "Small Behaviour Changes Compound", "Consistent, targeted adjustments add up to noticeable and lasting improvement."),
       ("org-chart", "teal", "Leadership Belongs at Every Level", "Not only for top management: strong leaders at all levels make the difference.")]
sec("insights", head("What we see in organisations", "Five Leadership Lessons That Keep Showing Up", "Patterns we see again and again when organisations invest in their leaders.")
    + '<ul class="ml-g5">' + "".join(f'<li class="ml-card ml-ins t-{t}">{I(i, t, 48)}<h3>{h}</h3><p>{p}</p></li>' for i, t, h, p in ins) + "</ul>", "r")

# ================================================================ §19 RELATED (7-s01: off-white; 6 white cards 3-up: icon left, title, line, the
# teal link; the hub 1569's real categories (Q7), every card → the hub (its headings have no anchors); brochure dropped (Q8))
# Tweaks 1: a decorative inline SVG on every card: low-opacity rings in the top-right corner, in the card's own tone (currentColor)
RINGS = ('<span class="ml-rel__art" aria-hidden="true"><svg viewBox="0 0 160 160" width="160" height="160" aria-hidden="true" focusable="false">'
         '<circle cx="160" cy="0" r="34" fill="currentColor" opacity=".55"/>'
         + "".join(f'<circle cx="160" cy="0" r="{r}" fill="none" stroke="currentColor" stroke-width="2"/>' for r in (58, 84, 110, 136)) + "</svg></span>")
rel = [("people", "wine", "Mentoring &amp; Coaching Skills", "Coach, mentor and develop the people you lead."),
       ("cycle", "gold", "Problem Solving Skills", "Analyse problems and make better decisions."),
       ("calendar", "teal", "Organisational Skills", "Plan, prioritise and organise work for your team."),
       ("chat", "teal", "Communication Skills", "Communicate clearly and in a way that builds trust."),
       ("handshake", "wine", "Teamwork &amp; Collaboration Skills", "Build cooperation and positive working relationships."),
       ("column-chart", "gold", "Strategy Tools Skills", "Think ahead, see the big picture and plan with structure.")]
sec("related", head("Explore more", "Leadership Connects to More Than Leadership", f"Related skills from our corporate training courses in {COUNTRY}.")
    + '<ul class="ml-g3 ml-rels">' + "".join("<li>" + ext(HUB, f'{RINGS}<span class="ml-rel__c">{I(i, t, 48)}<span class="ml-rel__b"><b>{h}</b><small>{p}</small></span></span><span class="ml-go">View Courses{L("arrow", 16)}</span>', f"ml-card ml-rel t-{t}") + "</li>"
                                             for i, t, h, p in rel) + "</ul>", "w")

# ================================================================ §20 FAQ: exactly 10, two columns of five, no group heads (user, 2026-12-16), the
# mock-up's group order (12 → 10, Q9); the navy card band "Still have a question?"
FAQS = [("What is leadership training and what are the main benefits?", "Leadership training is a practical, structured development programme that builds the skills, mindset and behaviours needed to lead people, manage change and deliver business results. Organisations use it to prepare new managers, strengthen established leaders and build a shared way of leading."),
        ("Who is leadership training suitable for?", f"Anyone who leads people or work: new and aspiring leaders, established managers and team leaders, and senior leaders. Each of our {N} courses is marked Foundation, Intermediate or Advanced, so every group gets the right depth."),
        ("What results can we realistically expect?", "Courses are designed so participants leave with tools they can use straight away and a plan for applying them in their own team. Lasting change depends on practice at work and support from line managers, which is why longer programmes leave time to apply skills between sessions."),
        ("Which leadership training is right for our organisation?", "Start with the challenge you want to solve and the level of your leaders. Tell us about your team and goals, and we will recommend the course, level and format that fit; you do not need a training brief to start."),
        ("Can the training be tailored to our goals and context?", f"Yes. Every course can be customised: the examples, case studies, role plays and focus areas can reflect your industry, your organisation and the situations your leaders face in {COUNTRY}."),
        ("How do we determine the right level?", "Foundation suits new and aspiring leaders, Intermediate suits managers and team leaders, and Advanced suits senior leaders. For a mixed group, we can suggest a course or pathway that works for everyone."),
        ("Do you offer in-person, virtual or blended formats?", f"All three. Onsite training runs at your offices or a venue of your choice in {len(CITIES)} cities across {COUNTRY}, including {', '.join(CITIES[:4])} and {CITIES[4]}; live online sessions suit teams in different locations; blended programmes combine the two."),
        ("What are the typical duration and group sizes?", "Courses run from half a day to five days, and longer programmes can be spread over several sessions. Group sizes are agreed with you, based on the format and how much practice each participant needs."),
        ("How does pricing work?", "It depends on the format, the number of participants and how much customisation you need. After a short conversation about your goals, we send a tailored proposal."),
        ("How do we get started and what is the lead time?", "Send us a short enquiry through our Contact page. We reply within one working day, agree your goals and dates with you, and confirm the programme; the lead time depends on your dates and how much customisation you need.")]
assert len(FAQS) == 10


def faq(n, q, a):
    return (f'<details class="ml-faq" name="ml-faq"><summary><span class="ml-faq__n">{n:02d}</span><span class="ml-faq__q">{q}</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></summary>'
            f'<div class="ml-faq__a"><p>{a}</p></div></details>')


sec("faq", head("Decision support", "Questions Organisations Ask Before Choosing Leadership Training", f"Answers to common questions about our leadership training courses in {COUNTRY}.")
    + '<div class="ml-faqs">' + "".join('<div class="ml-faqcol">' + "".join(faq(n, q, a) for n, (q, a) in enumerate(FAQS[k:k + 5], k + 1)) + "</div>" for k in (0, 5)) + "</div>"
    + band("Still have a question?", "Our team will help you choose the right course and format for your leaders.", "Ask Us Anything", CONTACT), "r")

# ================================================================ §21 CTA (7-s03: a full-width navy band over the Vienna photo, never a card;
# centred white H2, line, 3 points (no invented counts, Q2), white + wine buttons, the 4 service points on its foot)
pts = [("users", f"{N} Leadership", "Courses"), ("chart", "Practical &amp;", "Relevant"), ("award", "Matched", "Expertise")]
svc = [("bolt", "Fast Response"), ("sliders", "Tailored Recommendations"), ("monitor", "Flexible Delivery"), ("headset", "End-to-End Support")]
H.append(f'''<section id="ml-cta" class="ml-cta"><div class="ml-cta__ph" data-img="IMG-02">{pic("IMG-02", "ml-cta__img")}</div><span class="ml-cta__arc" aria-hidden="true"></span>
<div class="ml-wrap ml-cta__in"><p class="ml-eye ml-eye--w">Leadership development in {COUNTRY}</p>
<h2 class="ml-h2">Build Better Leaders Across Your Organisation</h2>
<p class="ml-cta__p">We help organisations build practical leadership capability, from first-time supervisors to senior executives.</p>
<ul class="ml-cpts">{"".join(f'<li>{L(i, 30, 1.8)}<span>{a}<br>{b}</span></li>' for i, a, b in pts)}</ul>
<div class="ml-btns">{ext(HUB, "Explore Our Corporate Training Courses" + L("arrow", 18), "ml-btn ml-btn--white")}{ext(CONTACT, "Get a Recommendation" + L("arrow", 18), "ml-btn ml-btn--ring")}</div>
<ul class="ml-svc">{"".join(f'<li>{L(i, 24, 1.8)}<span>{h}</span></li>' for i, h in svc)}</ul></div></section>''')
ORDER = [re.search(r'id="ml-(\w+)"', h).group(1) for h in H]
assert ORDER == ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
                 "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"], ORDER

# ================================================================ CSS (one literal: kti_mother reads NG for the domain's corporate mother page)
NG = r"""
.ml-page{--wine:#8E192A;--wine2:#74121F;--gold:#C9973F;--gold2:#D6A957;--teal:#1F6F72;--navy:#0C3754;--navy2:#0C2940;--ink:#1E2633;--mut:#4A5260;--line:#ECE6E7;--off:#F7F5F5;--pt:#E8F1F1;--pr:#F8F0F1;background:var(--off);color:var(--ink);font-family:'Inter',system-ui,sans-serif}
.ml-page .t-wine{--c:#8E192A;--t:#F8E8EA}.ml-page .t-gold{--c:#B8862E;--t:#F9EED5}.ml-page .t-teal{--c:#1F6F72;--t:#DFECEB}.ml-page .t-navy{--c:#0C3754;--t:#E6ECF2}
.ml-page .ml-section{padding:72px 0;scroll-margin-top:80px}
.ml-page .ml-bg-w{background:var(--off)}.ml-page .ml-bg-t{background:var(--pt)}.ml-page .ml-bg-r{background:var(--pr)}
.ml-page .ml-wrap{max-width:1240px;margin:0 auto;padding:0 32px}
.ml-page .ml-head{max-width:1000px;margin:0 0 32px}
.ml-page .ml-eye{display:block;margin:0 0 14px;font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--wine)}
.ml-page .ml-eye::after{content:"";display:block;width:64px;height:3px;margin-top:9px;border-radius:2px;background:var(--gold2)}
.ml-page .ml-eye--w{color:#fff}
.ml-page h2.ml-h2{font-family:'Poppins',system-ui,sans-serif!important;font-weight:700!important;font-size:clamp(26px,2.5cqi,34px)!important;line-height:1.18!important;letter-spacing:-.015em;text-transform:none!important;color:var(--navy2)!important;margin:0 0 12px!important}
.ml-page .ml-lead{font-size:17px;line-height:1.6;color:var(--mut);margin:0}
.ml-page h3{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important;font-weight:800!important;color:var(--navy2)!important;font-size:18px!important;line-height:1.28!important;margin:0 0 6px!important;text-transform:none!important}
.ml-page p{color:var(--mut)}
.ml-page .ml-ico{flex:none}
.ml-page li,.ml-page .ml-card{min-width:0}
/* buttons and links */
.ml-page .ml-btns{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}
.ml-page .ml-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:12px 26px;border-radius:10px;background:var(--wine);background-image:linear-gradient(180deg,#9E2234,#82162A);color:#fff!important;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:700;font-size:16.5px;border:2px solid transparent;box-shadow:0 10px 20px -12px rgba(142,25,42,.75);transition:transform .2s ease,background .2s ease,box-shadow .2s ease}
.ml-page .ml-btn:hover{background:var(--wine2);transform:translateY(-2px);box-shadow:0 14px 26px -12px rgba(142,25,42,.85)}
.ml-page .ml-btn--line{background:#fff;color:var(--wine)!important;border-color:var(--wine);box-shadow:none}
.ml-page .ml-btn--line:hover{background:var(--wine);color:#fff!important}
.ml-page .ml-btn--white{background:#fff;color:var(--wine)!important;box-shadow:0 10px 22px -12px rgba(0,0,0,.5)}
.ml-page .ml-btn--white:hover{background:#F8E8EA}
.ml-page .ml-btn--ring{border-color:rgba(255,255,255,.75)}
.ml-page .ml-btn--wide{min-width:min(100%,480px)}
.ml-page .ml-link{display:inline-flex;align-items:center;gap:8px;color:var(--teal);font-weight:700;font-size:16.5px;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:5px}
.ml-page .ml-link:hover{color:var(--navy2)}
.ml-page .ml-centre{display:flex;justify-content:center;margin-top:30px}
.ml-page .ml-rrow{display:flex;align-items:center;justify-content:center;gap:28px;margin-top:34px;text-align:center}
.ml-page .ml-rrow::before,.ml-page .ml-rrow::after{content:"";flex:0 1 110px;height:2px;background:var(--gold2)}
.ml-page .ml-rrow__t{margin:0;font-size:17.5px;color:var(--ink);font-weight:500}
.ml-page .ml-rrow__p{margin:10px 0 0;text-align:center;font-size:15px}
/* pills, chips, squares */
.ml-page .ml-pill{display:inline-block;padding:3px 12px;border-radius:999px;background:var(--t);color:color-mix(in srgb,var(--c) 78%,#000);font-size:12.5px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;line-height:1.55;white-space:nowrap}
.ml-page .ml-chip{display:inline-flex;align-items:center;gap:6px;padding:4px 11px;border-radius:8px;background:var(--t);color:color-mix(in srgb,var(--c) 78%,#000);font-size:13.5px;font-weight:700;line-height:1.3;white-space:nowrap}
.ml-page .ml-chip svg{flex:none}
.ml-page .ml-sq{flex:none;display:grid;place-items:center;width:52px;height:52px;border-radius:14px;background:var(--t)}
.ml-page .ml-sq--s{width:42px;height:42px;border-radius:11px}
/* cards and grids */
.ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-g5,.ml-page .ml-g6{display:grid;gap:22px}
.ml-page .ml-g3{grid-template-columns:repeat(3,minmax(0,1fr))}.ml-page .ml-g4{grid-template-columns:repeat(4,minmax(0,1fr))}
.ml-page .ml-g5{grid-template-columns:repeat(5,minmax(0,1fr));gap:18px}.ml-page .ml-g6{grid-template-columns:repeat(6,minmax(0,1fr));gap:16px}
.ml-page .ml-g3>li,.ml-page .ml-g4>li,.ml-page .ml-g5>li,.ml-page .ml-g6>li{display:flex}
.ml-page .ml-card{width:100%;background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px;box-shadow:0 2px 6px rgba(12,41,64,.05),0 12px 26px -18px rgba(12,41,64,.22);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-card:hover{transform:translateY(-3px);box-shadow:0 18px 32px -16px color-mix(in srgb,var(--c,#0C3754) 40%,transparent)}
.ml-page .ml-card p{margin:0;font-size:15px;line-height:1.55}
/* card band (D8): navy, thin gold diagonal, button right */
.ml-page .ml-band{position:relative;overflow:hidden;display:flex;align-items:center;gap:24px;margin-top:34px;padding:22px 28px;border-radius:16px;background:radial-gradient(ellipse at 100% 0,#134A6E,transparent 60%),var(--navy);box-shadow:0 16px 30px -20px rgba(12,41,64,.7)}
.ml-page .ml-band__t{flex:1;display:flex;flex-direction:column;gap:3px}
.ml-page .ml-band__t b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:clamp(20px,1.9cqi,25px);color:#fff;line-height:1.2}
.ml-page .ml-band__t span{color:rgba(255,255,255,.85);font-size:15.5px}
.ml-page .ml-band .ml-btn{flex:none;border-color:rgba(255,255,255,.55)}
/* §1 hero */
.ml-page .ml-hero{position:relative;overflow:hidden;padding:56px 0 64px;background:var(--off);background-image:radial-gradient(ellipse at 80% 0,#FFFFFF,transparent 60%);scroll-margin-top:80px}
.ml-page .ml-hero::before{content:"";position:absolute;z-index:3;top:0;left:0;width:230px;height:70px;background:linear-gradient(165deg,var(--wine) 0 34%,#fff 34% 44%,var(--wine) 44% 52%,transparent 52%);opacity:.95;pointer-events:none}
.ml-page .ml-hero__grid{position:relative;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:48px;align-items:stretch}
.ml-page .ml-hero__copy{align-self:center}
.ml-page h1.ml-h1{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important;font-weight:800!important;font-size:clamp(36px,4.3cqi,58px)!important;line-height:1.06!important;letter-spacing:-.015em;color:var(--navy2)!important;margin:0 0 16px!important}
.ml-page .ml-hero__sub{margin:0 0 12px;color:var(--navy2);font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:clamp(19px,1.75cqi,24px);line-height:1.3}
.ml-page .ml-hero__p{margin:0;font-size:18px;line-height:1.6;color:#3A4250;max-width:58ch}
/* Tweaks 1: the photo runs to the right edge of the screen and the full height of the row; the gold frame peeks out left, top and bottom */
.ml-page .ml-hero__ph{position:relative;z-index:1;display:flex;align-self:stretch;min-height:min(80vh,680px);margin-right:calc(-1 * (max(0px,(100cqw - 1240px) / 2) + 32px));padding:24px 0 24px 24px}
.ml-page .ml-hero__ph::before{content:"";position:absolute;inset:0;border-radius:20px 0 0 20px;background:linear-gradient(135deg,var(--gold2),#B98A3A)}
.ml-page .ml-hero__frame{position:relative;z-index:1;flex:1;min-width:0;min-height:320px;border:12px solid #fff;border-right:0;border-radius:18px 0 0 18px;overflow:hidden;background:#fff;box-shadow:0 26px 50px -26px rgba(12,41,64,.55)}
.ml-page .ml-hero__frame picture,.ml-page .ml-hero__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;object-position:center}
.ml-page .ml-hfacts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:40px}
.ml-page .ml-hfacts li{display:flex;align-items:center;gap:14px;padding:16px 18px;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 2px 6px rgba(12,41,64,.05),0 12px 26px -18px rgba(12,41,64,.22)}
.ml-page .ml-hfacts b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:17px;font-weight:800;color:var(--navy2);line-height:1.25;white-space:nowrap}
.ml-page .ml-hfacts small{display:block;font-size:15px;font-weight:600;color:#3A4250;white-space:nowrap}
.ml-page .ml-hfacts li:first-child b{font-size:24px}
/* §2 what */
.ml-page .ml-what{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:40px;align-items:center}
.ml-page .ml-what__copy>p{margin:0 0 12px;font-size:16.5px;line-height:1.62;color:#3A4250}
.ml-page .ml-what__copy>p:last-child{margin-bottom:0}
.ml-page .ml-caps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.ml-page .ml-cap{display:flex;align-items:center;gap:14px;padding:20px;border-radius:12px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 16%,#fff);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-cap:hover{transform:translateY(-3px);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-cap .ml-sq{background:#fff;box-shadow:0 2px 6px rgba(12,41,64,.07)}
.ml-page .ml-cap b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:18.5px;color:var(--navy2);line-height:1.25}
.ml-page .ml-cap small{display:block;margin-top:3px;font-size:14.5px;line-height:1.45;color:#3A4250}
.ml-page .ml-facts{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:14px;margin-top:34px}
.ml-page .ml-facts li{display:flex;flex-direction:column;gap:8px;padding:18px}
.ml-page .ml-facts b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16px;color:var(--navy2);line-height:1.25;margin-top:4px}
.ml-page .ml-facts span{font-size:14.5px;line-height:1.5;color:#3A4250}
.ml-page .ml-more{margin:26px 0 0;font-size:17px;color:var(--wine)}
.ml-page .ml-more>b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;margin-right:4px}
.ml-page .ml-more .ml-link{display:inline;line-height:1.5}
.ml-page .ml-more .ml-nw{white-space:nowrap}
.ml-page .ml-more .ml-link svg{display:inline-block;vertical-align:-3px;margin-left:8px}
/* §3 problems + §9 skills: tag, icon + copy, footer on shared rows */
.ml-page .ml-pcs>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;grid-template-columns:minmax(0,1fr);row-gap:0}
.ml-page .ml-pc{padding:0;overflow:hidden}
.ml-page .ml-pc__top{padding:20px 22px 0}
.ml-page .ml-pc__b{display:flex;gap:16px;align-items:flex-start;padding:14px 22px 18px}
.ml-page .ml-pc__ic{flex:none;padding-top:2px}
.ml-page .ml-pc h3{font-size:18px!important;margin:0 0 6px!important}
.ml-page .ml-pc__b p{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-pc__f{display:flex;align-items:center;gap:12px;padding:13px 22px;border-top:1px solid var(--line);background:#FBF9F9;color:inherit;transition:background-color .2s ease}
.ml-page .ml-pc__f:hover{background:var(--t)}
.ml-page .ml-pc__l{flex:1;min-width:0;display:flex;flex-direction:column}
.ml-page .ml-pc__l small{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#7A808B}
.ml-page .ml-pc__l b{font-size:15px;color:var(--teal);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-pc__go{flex:none;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:#DFECEB;color:var(--teal);transition:background-color .2s ease,color .2s ease}
.ml-page .ml-pc__f:hover .ml-pc__go{background:var(--teal);color:#fff}
.ml-page .ml-pc__lv{align-self:end;margin:0!important;padding:12px 22px 18px;border-top:1px dashed var(--line)}
/* §4 featured: icon banner, title, 2 lines, meta, link on shared rows */
.ml-page .ml-fcs>li{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0}
.ml-page a.ml-fc{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;padding:0;overflow:hidden;color:inherit}
.ml-page .ml-fc__h{position:relative;display:grid;place-items:center;height:132px;overflow:hidden;background:radial-gradient(60% 90% at 50% 100%,#fff 0,transparent 70%),var(--t)}
.ml-page .ml-fc__h::after{content:"";position:absolute;right:0;bottom:0;width:58px;height:58px;background:linear-gradient(135deg,transparent 50%,var(--gold2) 50%)}
.ml-page .ml-fc__h svg{width:76px;height:76px;transition:transform .3s ease}
.ml-page .ml-fc:hover .ml-fc__h svg{transform:translateY(-3px) scale(1.04)}
.ml-page .ml-fc__h .ml-pill{position:absolute;top:14px;left:16px;background:#fff;box-shadow:0 2px 6px rgba(12,41,64,.1)}
.ml-page .ml-fc__t{padding:18px 22px 0;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:19px;font-weight:800;line-height:1.28;color:var(--navy2)}
.ml-page .ml-fc__d{padding:6px 22px 0;font-size:15px;line-height:1.5;color:var(--mut);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-fc__f{display:flex;flex-direction:column;gap:12px;margin:16px 22px 20px;padding-top:14px;border-top:1px solid var(--line)}
.ml-page .ml-meta{display:flex;align-items:center;flex-wrap:nowrap;gap:8px 16px;white-space:nowrap;font-size:14px;font-weight:600;color:#3A4250}
.ml-page .ml-meta>span{display:inline-flex;align-items:center;gap:8px}
.ml-page .ml-meta>span+span{padding-left:18px;border-left:1px solid var(--line)}
.ml-page .ml-go{display:inline-flex;align-items:center;gap:6px;color:var(--teal);font-weight:800;font-size:15px;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}
.ml-page .ml-fc:hover .ml-go{color:var(--navy2)}
/* §5 catalogue (Columbia's directory) */
.ml-page .ml-acc{display:flex;flex-direction:column;gap:12px}
.ml-page .ml-area{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 6px rgba(12,41,64,.05);overflow:hidden}
/* Tweaks 1: the open area takes a tint of its own icon colour (8 %, border 20 %); closed rows stay white */
.ml-page .ml-area.t-wine{--area-accent:#8E192A;--area-tint:#F6EDEE;--area-line:#E8D1D4}
.ml-page .ml-area.t-teal{--area-accent:#1F6F72;--area-tint:#EDF3F4;--area-line:#D2E2E3}
.ml-page .ml-area.t-gold{--area-accent:#B8862E;--area-tint:#F9F5EE;--area-line:#F1E6D5}
.ml-page .ml-area.is-open{background:var(--area-tint);background:color-mix(in srgb,var(--area-accent) 8%,#fff);border-color:var(--area-line);border-color:color-mix(in srgb,var(--area-accent) 20%,#fff)}
.ml-page .ml-area__h{margin:0!important;font-size:inherit!important}
.ml-page .ml-area__bar{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:16px;width:100%;padding:20px 24px;cursor:pointer;min-height:68px}
.ml-page .ml-area__bar:focus-visible{outline:3px solid var(--gold2);outline-offset:-3px;border-radius:14px}
.ml-page .ml-area__n{flex:1;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:20px;color:var(--navy2);line-height:1.25}
.ml-page .ml-area__n small{display:block;font-family:'Inter',system-ui,sans-serif;font-weight:400;font-size:14px;color:var(--mut);margin-top:2px}
.ml-page .ml-count{flex:none;padding:5px 14px;border-radius:999px;background:#F8E8EA;border:1px solid #EFCDD2;color:var(--wine);font-weight:800;font-size:14px}
.ml-page .ml-chev{flex:none;display:inline-flex;color:var(--navy2);transition:transform .25s ease}
.ml-page .ml-area.is-open .ml-chev{transform:rotate(180deg)}
.ml-page .ml-area__p{padding:4px 22px 22px}
.ml-page .ml-ccs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.ml-page .ml-ccs>li{display:flex}
.ml-page .ml-cc{display:flex;flex-direction:column;gap:8px;width:100%;padding:0 18px;overflow:hidden;background:#fff;border:1px solid var(--line);border-radius:12px;color:inherit;transition:transform .2s ease,box-shadow .2s ease}
.ml-page .ml-cc:hover{transform:translateY(-2px);box-shadow:0 12px 22px -14px rgba(142,25,42,.45)}
.ml-page .ml-cc__ban{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 -18px 6px;padding:16px 18px;min-height:68px;background:radial-gradient(circle at 88% -20%,color-mix(in srgb,var(--c) 22%,transparent) 0 46px,transparent 47px),radial-gradient(circle at 70% 130%,color-mix(in srgb,var(--c) 14%,transparent) 0 34px,transparent 35px),var(--t)}
.ml-page .ml-cc__ban .ml-chip{background:#fff;font-size:12.5px;padding:3px 9px}
.ml-page .ml-cc b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16px;line-height:1.25;color:var(--navy2)}
.ml-page .ml-cc small{flex:1;font-size:14px;line-height:1.45;color:var(--mut);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-cc__go{display:flex;align-items:center;justify-content:space-between;margin:6px -18px 0;padding:11px 18px;border-top:1px solid var(--line);color:var(--teal);font-weight:700;font-size:14px;transition:background-color .2s ease}
.ml-page .ml-cc:hover .ml-cc__go{background:#F1F7F7}
/* §6 pathways */
.ml-page .ml-paths>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;grid-template-columns:minmax(0,1fr);row-gap:0}
.ml-page .ml-paths{align-items:stretch}
.ml-page .ml-path{padding:0;overflow:hidden;height:100%}
.ml-page .ml-path__top>div,.ml-page .ml-pc__b>div{flex:1;min-width:0}
.ml-page .ml-path__top{display:flex;gap:16px;align-items:flex-start;padding:22px 22px 16px;border-bottom:1px solid var(--line)}
.ml-page .ml-path__top h3{font-size:20px!important;margin:0 0 6px!important}
.ml-page .ml-path__top p{font-size:14.5px;--lh:1.55}
.ml-page .ml-path ol{position:relative;display:flex;flex-direction:column;padding:8px 22px}
.ml-page .ml-path ol::before{content:"";position:absolute;left:35px;top:28px;bottom:28px;width:2px;background:#EBD5D8}
.ml-page .ml-path ol li{position:relative;display:flex;align-items:flex-start;gap:14px;padding:10px 0}
.ml-page .ml-num{position:relative;flex:none;display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--wine);color:#fff;font-weight:800;font-size:14px;box-shadow:0 0 0 4px #fff}
.ml-page .ml-path__c{flex:1;min-width:0;display:flex;flex-direction:column;color:inherit}
.ml-page .ml-path__c b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:15.5px;line-height:1.3;color:var(--navy2);transition:color .2s ease}
.ml-page .ml-path__c small{font-size:14px;line-height:1.45;color:var(--mut)}
.ml-page .ml-path__c:hover b{color:var(--teal);text-decoration:underline}
.ml-page .ml-path__f{display:flex;align-items:center;gap:12px;margin:0!important;padding:14px 22px;border-top:1px solid var(--line);background:#FBF9F9}
.ml-page .ml-path__f>span{font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#3A4250}
.ml-page .ml-legend{display:flex;align-items:center;gap:22px;margin-top:24px;padding:18px 24px;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:0 2px 6px rgba(12,41,64,.05)}
.ml-page .ml-legend>b{flex:none;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17px;color:var(--navy2)}
.ml-page .ml-legend ul{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.ml-page .ml-legend li{display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:0 18px;font-size:14px;line-height:1.4;color:#3A4250;--lh:1.4}
.ml-page .ml-legend li+li{border-left:1px solid var(--line)}
/* §7 compare */
.ml-page .ml-cmp{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(12,41,64,.05);overflow:hidden}
.ml-page .ml-cmp table{width:100%;border-collapse:separate;border-spacing:0;margin:0;table-layout:fixed}
.ml-page .ml-cmp th,.ml-page .ml-cmp td{padding:15px 18px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.45;color:#3A4250;background:transparent}
.ml-page .ml-cmp tr:last-child th,.ml-page .ml-cmp tr:last-child td{border-bottom:0}
.ml-page .ml-cmp tbody th{width:19%;background:#EEF5F5}
.ml-page .ml-cmp tbody th>span{display:flex;align-items:center;gap:12px;color:var(--navy2);font-weight:800;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:15.5px}
.ml-page .ml-cmp thead th{background:var(--t);border-left:4px solid #fff;text-align:center;vertical-align:top;padding:18px 14px}
.ml-page .ml-cmp thead th a{display:flex;flex-direction:column;align-items:center;gap:10px;color:var(--navy2);font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16.5px;line-height:1.25}
.ml-page .ml-cmp thead th a:hover span{text-decoration:underline}
.ml-page .ml-cmp .ml-cmp__corner{background:#EEF5F5;border-left:0;border-bottom:1px solid var(--line)}
.ml-page .ml-cmp .ml-cmp__corner>span{display:flex;align-items:center;color:var(--navy2);font-weight:800;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:15.5px;white-space:nowrap}
.ml-page .ml-cmp td{border-left:4px solid #fff}
.ml-page .ml-cmpcs{display:none}
/* §8 journey */
.ml-page .ml-jgrid{display:grid;grid-template-columns:minmax(0,2.2fr) minmax(0,1fr);gap:26px;align-items:stretch}
.ml-page .ml-js{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;padding-top:62px}
.ml-page .ml-js::before{content:"";position:absolute;top:20px;left:10%;right:10%;height:2px;background:var(--gold2)}
.ml-page .ml-js li{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:8px;padding:20px 14px 22px;border-radius:12px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 18%,#fff);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-js li:hover{transform:translateY(-3px);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-js__n{position:absolute;top:-62px;left:50%;transform:translateX(-50%);display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:var(--c);color:#fff;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:18px;box-shadow:0 0 0 5px var(--pt)}
.ml-page .ml-js h3{font-size:18.5px!important;margin:4px 0 0!important}
.ml-page .ml-js p{margin:0;font-size:14px;line-height:1.5;color:#3A4250}
.ml-page .ml-outs{display:flex;flex-direction:column;align-self:stretch;margin-top:62px;padding:16px 18px 14px}
.ml-page .ml-outs__h{margin:0 0 4px!important;font-size:15px!important;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--wine)!important}
.ml-page .ml-outs li{display:flex;align-items:center;gap:10px;padding:4px 0;border-bottom:1px solid var(--line);font-size:14px;line-height:1.35;color:var(--ink)}
.ml-page .ml-outs li:last-child{border-bottom:0}
.ml-page .ml-box{flex:none;display:grid;place-items:center;width:24px;height:24px;border-radius:6px;background:var(--teal);color:#fff}
.ml-page .ml-note{margin:auto 0 0!important;padding-top:6px;font-size:12.5px!important;line-height:1.4!important;color:#6B7280!important}
/* §10 applications */
.ml-page .ml-app{flex-direction:column;padding:0;overflow:hidden}
.ml-page .ml-app__h{display:flex;align-items:center;gap:14px;padding:16px 20px;background:var(--t);border-bottom:1px solid color-mix(in srgb,var(--c) 18%,#fff)}
.ml-page .ml-app__h h3{margin:0!important;font-size:19px!important}
.ml-page .ml-ticks{display:flex;flex-direction:column;gap:9px}
.ml-page .ml-ticks li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.45;color:#2A303B}
.ml-page .ml-ticks svg{flex:none;margin-top:2px;color:var(--wine)}
.ml-page .ml-app .ml-ticks{padding:18px 20px 20px}
.ml-page .ml-app .ml-ticks span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* §11 local */
.ml-page .ml-loc{display:flex;flex-direction:column;gap:12px}
.ml-page .ml-loc__h{display:flex;align-items:center;gap:14px}
.ml-page .ml-loc__h h3{margin:0!important;font-size:17.5px!important}
.ml-page #ml-local{padding:52px 0}
.ml-page .ml-locgrid{display:grid;grid-template-columns:minmax(0,58fr) minmax(0,42fr);gap:32px;align-items:stretch}
.ml-page .ml-locl{display:flex;flex-direction:column;gap:20px}
.ml-page .ml-locs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.ml-page .ml-locs>li{display:flex}
.ml-page .ml-locfacts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.ml-page .ml-fact{display:flex;align-items:center;gap:16px;margin:0!important;padding:22px;border-radius:14px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 18%,#fff)}
.ml-page .ml-fact span{display:flex;flex-direction:column;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:18px;line-height:1.15;color:var(--navy2)}
.ml-page .ml-fact b{font-size:46px;line-height:1;color:var(--c)}
.ml-page .ml-map{display:flex;flex-direction:column;justify-content:center;align-items:center;min-width:0}
.ml-page .ml-map svg{display:block;width:100%;max-width:100%;height:auto}
.ml-page .ml-map::after{content:"";display:block;width:80%;height:30px;margin-top:-12px;border-radius:0 0 50% 50%/0 0 100% 100%;border-bottom:5px solid var(--gold2);pointer-events:none}
/* §12 delivery */
.ml-page .ml-dgrid{display:grid;grid-template-columns:minmax(0,2.2fr) minmax(0,1fr);gap:26px;align-items:stretch}
.ml-page .ml-ds{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px}
.ml-page .ml-ds li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:0 14px 20px;overflow:visible}
.ml-page .ml-ds li+li::before{content:"";position:absolute;left:-17px;top:46px;width:10px;height:10px;border-top:3px solid var(--gold2);border-right:3px solid var(--gold2);transform:rotate(45deg)}
.ml-page .ml-ds__h{display:grid;place-items:center;align-self:stretch;margin:0 -14px 6px;padding:18px 0;border-radius:12px 12px 0 0;background:var(--t)}
.ml-page .ml-ds h3{font-size:18.5px!important;margin:0!important}
.ml-page .ml-ds p{font-size:14px!important;color:#3A4250;--lh:1.5}
.ml-page .ml-exp{align-self:stretch;padding:12px 18px}
.ml-page .ml-exp__h{margin:0 0 6px!important;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:19px!important;line-height:1.2!important;color:var(--navy2)!important}
.ml-page .ml-exp .ml-ticks{gap:4px}
.ml-page .ml-exp .ml-ticks li{font-size:14px;line-height:1.35}
.ml-page .ml-exp .ml-ticks svg{margin-top:0}
/* §13 formats */
/* Tweaks 1, Columbia's structure: dash eyebrow, the table as a card (tinted head, row hairlines only, grey delivery pills, one benefit
   pill per row in the row's colour), the "at a glance" card, the band (kept) */
.ml-page .ml-head--dash .ml-eye{display:flex;align-items:center;gap:10px}
.ml-page .ml-head--dash .ml-eye::before{content:"";flex:none;width:28px;height:3px;border-radius:2px;background:var(--gold2)}
.ml-page .ml-head--dash .ml-eye::after{display:none}
.ml-page .ml-fmt{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(12,41,64,.05);overflow:hidden}
.ml-page .ml-fmt table{width:100%;border-collapse:collapse;margin:0;table-layout:fixed}
.ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:18px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.45;color:#3A4250;background:transparent}
.ml-page .ml-fmt thead th{padding:15px 18px;background:#EDF3F4;background:color-mix(in srgb,var(--teal) 9%,#fff);color:var(--navy2);font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:15px}
.ml-page .ml-fmt__th{display:flex;align-items:center;gap:10px}
.ml-page .ml-fmt__f{display:flex;align-items:center;gap:12px;color:var(--navy2);font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16px}
.ml-page .ml-fmt tbody tr:last-child th,.ml-page .ml-fmt tbody tr:last-child td{border-bottom:0}
.ml-page .ml-fmt tbody tr:hover th,.ml-page .ml-fmt tbody tr:hover td{background:#FBF9F9}
.ml-page .ml-dl{display:flex;flex-wrap:wrap;gap:5px}
.ml-page .ml-dl span{padding:3px 10px;border-radius:999px;background:#F1F1F3;border:1px solid #E4E4E8;color:#4B5563;font-weight:600;font-size:12.5px;line-height:1.5}
.ml-page .ml-kb{display:inline-block;padding:5px 12px;border-radius:12px;background:var(--t);color:color-mix(in srgb,var(--c) 78%,#000);font-weight:700;font-size:13.5px;line-height:1.4}
.ml-page .ml-glance{display:grid;gap:18px;margin-top:24px;padding:22px 26px;border-radius:16px;background:#EDF3F4;background:color-mix(in srgb,var(--teal) 8%,#fff);border:1px solid #D2E2E3}
.ml-page .ml-glance__h{display:flex;align-items:center;gap:12px;margin:0!important}
.ml-page .ml-glance__h b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:19px;line-height:1.25;color:var(--navy2)}
.ml-page .ml-glance ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.ml-page .ml-glance li{display:flex;align-items:center;gap:12px;font-size:14.5px;color:#2A303B;--lh:1.45}
.ml-page .ml-glance li+li{padding-left:18px;border-left:1px solid #C9DCDD}
.ml-page #ml-formats .ml-band{margin-top:24px}
/* §14 custom */
.ml-page .ml-std{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.ml-page .ml-list{padding:0;overflow:hidden}
.ml-page .ml-list__h{display:flex;align-items:center;gap:12px;margin:0!important;padding:14px 22px;background:var(--t)}
.ml-page .ml-list__h b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:21px;color:var(--navy2)}
.ml-page .ml-list .ml-ticks{padding:18px 22px 22px}
.ml-page .ml-list .ml-ticks li{font-size:15.5px}
.ml-page .ml-list .ml-ticks svg{color:var(--c)}
.ml-page .ml-list .ml-ticks span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-five{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;margin-top:22px;align-items:stretch}
.ml-page .ml-five li{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:18px 14px}
.ml-page .ml-five b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:18px;color:var(--navy2);margin-top:4px}
.ml-page .ml-five span{font-size:14px;line-height:1.4;color:#3A4250;--lh:1.4}
/* §15 facilitators */
.ml-page .ml-fac{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:22px 14px}
.ml-page .ml-fac h3{font-size:17px!important;margin:4px 0 0!important}
.ml-page .ml-fac p{font-size:14px!important}
/* §16 testimonials */
.ml-page .ml-quote{display:flex;flex-direction:column;padding:0;overflow:hidden}
.ml-page .ml-qm{padding:20px 26px 0;font-family:Georgia,serif;font-weight:700;font-size:64px;line-height:.8;height:44px;color:var(--gold2)}
.ml-page .ml-quote blockquote{flex:1;padding:4px 26px 20px!important}
.ml-page .ml-quote blockquote p{color:#2A303B;font-size:16.5px;line-height:1.6;font-style:italic;margin:0}
.ml-page .ml-quote__by{display:flex;align-items:center;gap:14px;margin:0!important;padding:14px 22px;background:var(--t);border-top:1px solid color-mix(in srgb,var(--c) 16%,#fff)}
.ml-page .ml-quote__by img{width:56px;height:56px;object-fit:contain;border-radius:10px;background:#fff;padding:4px;box-shadow:0 2px 6px rgba(12,41,64,.08)}
.ml-page .ml-quote__by b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;color:var(--navy2);font-size:16px;line-height:1.3;padding-left:14px;border-left:1px solid color-mix(in srgb,var(--c) 30%,#fff)}
/* §17 practice */
.ml-page .ml-case{flex-direction:column;padding:0;overflow:hidden}
.ml-page .ml-case__h{display:flex;align-items:center;flex-wrap:wrap;gap:8px 14px;padding:18px 22px;background:var(--t);border-bottom:1px solid color-mix(in srgb,var(--c) 18%,#fff)}
.ml-page .ml-case__h h3{flex:1;margin:0!important;font-size:19.5px!important}
.ml-page .ml-case__h .ml-pill{background:#fff}
.ml-page .ml-case dl{margin:0;padding:6px 22px 14px}
.ml-page .ml-case dl>div{display:grid;grid-template-columns:30px minmax(0,1fr);column-gap:14px;padding:12px 0;border-bottom:1px solid var(--line)}
.ml-page .ml-case dt{display:contents}
.ml-page .ml-case dt>svg{grid-column:1;grid-row:1/3}
.ml-page .ml-case dt>span,.ml-page .ml-case dd{grid-column:2}
.ml-page .ml-case dl>div:last-child{border-bottom:0}
.ml-page .ml-case dt>span{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;color:var(--navy2);font-size:15px}
.ml-page .ml-case dd{margin:2px 0 0;font-size:14.5px;line-height:1.45;color:#3A4250}
/* §18 insights */
.ml-page .ml-ins{display:flex;flex-direction:column;gap:8px;padding:22px 18px}
.ml-page .ml-ins h3{font-size:16.5px!important;margin:8px 0 0!important;min-height:2.56em}
.ml-page .ml-ins p{font-size:14.5px}
/* §19 related */
.ml-page .ml-rels>li>a{display:flex;width:100%}
/* Tweaks 1: the card is a column (content, then the link at its foot), low-opacity rings in its own tone top right */
.ml-page a.ml-rel{position:relative;overflow:hidden;display:flex;flex-direction:column;height:100%;color:inherit}
.ml-page .ml-rel__art{position:absolute;inset:0;overflow:hidden;border-radius:inherit;pointer-events:none;z-index:0;color:var(--c)}
.ml-page .ml-rel__art svg{position:absolute;top:0;right:0;width:150px;height:150px;opacity:.13}
.ml-page .ml-rel__c{position:relative;z-index:1;flex:1;display:flex;gap:16px;align-items:flex-start}
.ml-page .ml-rel__b{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.ml-page .ml-rel b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:18px;color:var(--navy2);line-height:1.3}
.ml-page .ml-rel small{font-size:14.5px;line-height:1.5;color:var(--mut)}
.ml-page .ml-rel .ml-go{position:relative;z-index:1;align-self:flex-start;margin:auto 0 0 64px;padding-top:12px;font-size:14.5px}
.ml-page .ml-rel:hover .ml-go{color:var(--navy2)}
/* §20 FAQ */
.ml-page .ml-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 22px;align-items:start}
.ml-page .ml-faqcol{display:flex;flex-direction:column;gap:14px}
.ml-page .ml-faq{margin:0;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 2px 6px rgba(12,41,64,.04);overflow:hidden;transition:border-color .2s ease,box-shadow .2s ease}
.ml-page .ml-faq[open]{border-color:#E7C3C9;box-shadow:0 14px 28px -18px rgba(142,25,42,.45)}
.ml-page .ml-faq summary{display:flex;align-items:center;gap:14px;min-height:64px;padding:12px 20px;cursor:pointer;list-style:none}
.ml-page .ml-faq summary::-webkit-details-marker{display:none}
.ml-page .ml-faq summary:focus-visible{outline:3px solid var(--gold2);outline-offset:-3px}
.ml-page .ml-faq__n{flex:none;display:inline-grid;place-items:center;width:34px;height:34px;border-radius:10px;background:#F8E8EA;color:var(--wine);font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:14px}
.ml-page .ml-faq[open] .ml-faq__n{background:var(--wine);color:#fff}
.ml-page .ml-faq__q{flex:1;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:700;font-size:16px;color:var(--navy2);line-height:1.35}
.ml-page .ml-faq[open] .ml-chev{transform:rotate(180deg)}
.ml-page .ml-faq__a{padding:0 20px 18px 68px}
.ml-page .ml-faq__a p{margin:0;font-size:15px;line-height:1.6;color:#3A4250}
/* §21 CTA: full-width navy band over Vienna */
.ml-page .ml-cta{position:relative;overflow:hidden;padding:72px 0 0;background:var(--navy2);text-align:center;scroll-margin-top:80px}
.ml-page .ml-cta__ph{position:absolute;inset:0}
.ml-page .ml-cta__ph picture,.ml-page .ml-cta__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-cta__ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,41,64,.9),rgba(12,55,84,.82) 55%,rgba(10,34,52,.95))}
.ml-page .ml-cta__arc{position:absolute;z-index:1;left:-160px;top:-230px;width:520px;height:330px;border-radius:50%;border-bottom:5px solid var(--gold2);transform:rotate(-14deg);pointer-events:none}
.ml-page .ml-cta__in{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center}
.ml-page .ml-cta .ml-eye{display:flex;flex-direction:column;align-items:center}
.ml-page .ml-cta h2.ml-h2{color:#fff!important;font-size:clamp(30px,3.4cqi,46px)!important;max-width:16em}
.ml-page .ml-cta__p{margin:0;max-width:44em;color:rgba(255,255,255,.9);font-size:18px}
.ml-page .ml-cpts{display:flex;justify-content:center;flex-wrap:wrap;margin-top:26px}
.ml-page .ml-cpts li{display:flex;align-items:center;gap:12px;padding:2px 26px;color:#fff;text-align:left;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:700;font-size:16px;line-height:1.25}
.ml-page .ml-cpts li+li{border-left:2px solid var(--gold2)}
.ml-page .ml-cta .ml-btns{justify-content:center;margin-top:28px}
.ml-page .ml-svc{display:grid;grid-template-columns:repeat(4,auto);justify-content:center;margin-top:40px;padding:22px 0 26px;border-top:1px solid rgba(255,255,255,.16);width:100%}
.ml-page .ml-svc li{display:flex;align-items:center;gap:12px;padding:2px 26px;color:#fff;font-weight:600;font-size:15.5px}
.ml-page .ml-svc li+li{border-left:2px solid var(--gold2)}
/* the map: Vienna wine, the other cities teal */
.ml-page .ml-kmap .km-land{fill:#FFFFFF;stroke:var(--navy);stroke-width:1.6}
.ml-page .ml-kmap .km-label{font-size:12px;font-weight:700}
.ml-page .ml-kmap .km-r1{--km:var(--wine)}.ml-page .ml-kmap .km-r2,.ml-page .ml-kmap .km-r3,.ml-page .ml-kmap .km-r4,.ml-page .ml-kmap .km-r5{--km:var(--teal)}
/* Tweaks 1: one-line titles (the script steps the size down 10 % before the ellipsis is used) and clamped lines with a fixed
   height (the full text stays in the HTML) */
.ml-page h3.ml-t1{--fs:18px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:var(--fs)!important}
.ml-page .ml-path__top h3.ml-t1{--fs:20px}
.ml-page h3.ml-t1.is-fit{font-size:calc(var(--fs) * .9)!important}
.ml-page h3.ml-t1.is-fit2{font-size:calc(var(--fs) * .8)!important}
.ml-page .ml-d2,.ml-page .ml-d3{display:-webkit-box!important;-webkit-box-orient:vertical;overflow:hidden;line-height:var(--lh,1.5)!important}
.ml-page .ml-d2{-webkit-line-clamp:2;line-clamp:2;min-height:calc(2em * var(--lh,1.5))}
.ml-page .ml-d3{-webkit-line-clamp:3;line-clamp:3;min-height:calc(3em * var(--lh,1.5))}
/* widths */
@container (max-width:1180px){
 .ml-page .ml-ccs,.ml-page .ml-g5{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-g6,.ml-page .ml-facts{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-g4{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-what,.ml-page .ml-jgrid,.ml-page .ml-dgrid{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-outs{margin-top:0}
 .ml-page .ml-hfacts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-pc__l b,.ml-page .ml-app .ml-ticks span,.ml-page .ml-list .ml-ticks span,.ml-page .ml-rel b{white-space:normal;overflow:visible;text-overflow:clip}
 .ml-page .ml-pc__b p,.ml-page .ml-fc__d,.ml-page .ml-cc small{display:block;-webkit-line-clamp:unset;overflow:visible}
}
@container (max-width:1000px){
 .ml-page .ml-g3,.ml-page .ml-cmpcs{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-hero__grid{grid-template-columns:minmax(0,1fr);gap:30px}
 .ml-page .ml-hero__ph{min-height:0}
 .ml-page .ml-hero__frame{aspect-ratio:16/9;min-height:0}
 .ml-page .ml-cmp{display:none}
 .ml-page .ml-cmpcs{display:grid;gap:18px}
 .ml-page .ml-cmpc{padding:0;overflow:hidden}
 .ml-page .ml-cmpc__h{display:flex;align-items:center;gap:12px;padding:16px 20px;background:var(--t);color:var(--navy2);font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17.5px}
 .ml-page .ml-cmpc dl{margin:0;padding:6px 20px 18px}
 .ml-page .ml-cmpc dl div{padding:10px 0;border-bottom:1px solid var(--line)}
 .ml-page .ml-cmpc dl div:last-child{border-bottom:0}
 .ml-page .ml-cmpc dt{font-weight:800;color:var(--navy2);font-size:14px;margin-bottom:4px}
 .ml-page .ml-cmpc dd{margin:0;font-size:15px;color:#3A4250}
 .ml-page .ml-js,.ml-page .ml-ds{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:70px}
 .ml-page .ml-js::before{display:none}
 .ml-page .ml-ds{row-gap:24px}
 .ml-page .ml-ds li:nth-child(4)::before{display:none}
 .ml-page .ml-locgrid{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-map{max-width:620px;width:100%;justify-self:center}
 .ml-page .ml-five{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-fmt{overflow-x:auto}
 .ml-page .ml-fmt table{min-width:720px}
 .ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:12px;font-size:14px}
 .ml-page .ml-glance ul{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:16px}
 .ml-page .ml-glance li:nth-child(3){padding-left:0;border-left:0}
 .ml-page .ml-svc{grid-template-columns:repeat(2,auto);row-gap:14px}
 .ml-page .ml-svc li:nth-child(3){border-left:0}
}
@container (max-width:767px){
 .ml-page .ml-section{padding:52px 0}
 .ml-page .ml-wrap{padding:0 18px}
 .ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-g5,.ml-page .ml-caps,.ml-page .ml-ccs,.ml-page .ml-std,.ml-page .ml-faqs,.ml-page .ml-cmpcs{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-g6,.ml-page .ml-facts,.ml-page .ml-five,.ml-page .ml-locfacts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-pcs>li,.ml-page .ml-paths>li,.ml-page .ml-fcs>li{grid-row:auto;display:flex;flex-direction:column}
 .ml-page a.ml-fc{display:flex;flex-direction:column}
 .ml-page .ml-fc__f{margin-top:auto}
 .ml-page .ml-pc__f,.ml-page .ml-pc__lv{margin-top:auto!important}
 .ml-page .ml-hero{padding:40px 0 44px}
 .ml-page .ml-hero::before{width:150px;height:46px}
 .ml-page .ml-hero__ph{display:none}
 .ml-page .ml-hfacts{grid-template-columns:minmax(0,1fr);gap:10px;margin-top:28px}
 .ml-page .ml-hfacts b,.ml-page .ml-hfacts small{white-space:normal}
 .ml-page .ml-btns .ml-btn{width:100%}
 .ml-page .ml-band{flex-direction:column;align-items:flex-start;padding:22px 20px}
 .ml-page .ml-band .ml-btn{width:100%}
 .ml-page .ml-js{grid-template-columns:minmax(0,1fr);row-gap:14px;padding-top:0}
 .ml-page .ml-js li{flex-direction:row;flex-wrap:wrap;text-align:left;align-items:center;column-gap:14px;padding:16px}
 .ml-page .ml-js__n{position:static;transform:none;width:36px;height:36px;font-size:16px;box-shadow:none}
 .ml-page .ml-js li>.ml-ico{display:none}
 .ml-page .ml-js h3{margin:0!important}
 .ml-page .ml-js p{flex-basis:100%}
 .ml-page .ml-ds{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-ds li::before{display:none}
 .ml-page .ml-ds li{flex-direction:row;flex-wrap:wrap;text-align:left;padding:0 16px 16px 0;column-gap:14px}
 .ml-page .ml-ds__h{align-self:stretch;margin:0;padding:12px;border-radius:12px 0 12px 0}
 .ml-page .ml-ds li h3{align-self:center}
 .ml-page .ml-ds li p{flex-basis:100%;padding-left:16px}
 .ml-page .ml-fmt{background:none;border:0;border-radius:0;box-shadow:none;overflow:visible}
 .ml-page .ml-fmt table,.ml-page .ml-fmt tbody,.ml-page .ml-fmt tr,.ml-page .ml-fmt th,.ml-page .ml-fmt td{display:block;min-width:0}
 .ml-page .ml-fmt colgroup,.ml-page .ml-fmt thead{display:none}
 .ml-page .ml-fmt tbody{display:grid;gap:12px}
 .ml-page .ml-fmt tr{padding:16px;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 6px rgba(12,41,64,.05)}
 .ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:10px 0 0;border:0!important;background:transparent!important}
 .ml-page .ml-fmt th{padding:0 0 2px}
 .ml-page .ml-fmt td::before{content:attr(data-label);display:block;margin-bottom:4px;font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#6B7280}
 .ml-page .ml-glance{padding:20px}
 .ml-page .ml-glance ul{grid-template-columns:minmax(0,1fr);gap:12px}
 .ml-page .ml-glance li+li{padding-left:0;border-left:0}
 .ml-page .ml-faq__a{padding-left:20px}
 .ml-page .ml-rrow{gap:14px}
 .ml-page .ml-rrow::before,.ml-page .ml-rrow::after{flex-basis:30px}
 .ml-page .ml-cta{padding-top:48px}
 .ml-page .ml-cta__arc{display:none}
 .ml-page .ml-cpts{flex-direction:column;align-items:flex-start;gap:12px}
 .ml-page .ml-cpts li{padding:0}
 .ml-page .ml-cpts li+li{border-left:0}
 .ml-page .ml-cta .ml-btn{white-space:normal;text-align:center}
 .ml-page .ml-svc{grid-template-columns:minmax(0,1fr);justify-content:start;text-align:left}
 .ml-page .ml-svc li{padding:0}
 .ml-page .ml-svc li+li{border-left:0}
 .ml-page .ml-legend{flex-direction:column;align-items:flex-start;gap:12px;padding:16px}
 .ml-page .ml-legend ul{width:100%;grid-template-columns:minmax(0,1fr);gap:12px}
 .ml-page .ml-legend li{padding:0;border-left:0!important}
 .ml-page .ml-area__n small{display:none}
 .ml-page .ml-area__p{padding:4px 12px 14px}
 .ml-page #ml-local{padding:40px 0}
 .ml-page .ml-locgrid{gap:18px}
 .ml-page .ml-locl{display:contents}
 .ml-page .ml-locs{order:1;grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-map{order:2;max-width:none}
 .ml-page .ml-locfacts{order:3}
}
@container (max-width:480px){
 .ml-page .ml-g6,.ml-page .ml-facts,.ml-page .ml-five,.ml-page .ml-locfacts{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-area__bar{display:grid;grid-template-columns:auto minmax(0,1fr) auto;column-gap:12px;row-gap:6px;padding:16px}
 .ml-page .ml-area__bar>.ml-ico{grid-row:1/3;align-self:center}
 .ml-page .ml-area__n{grid-column:2;font-size:18px}
 .ml-page .ml-count{grid-column:2;grid-row:2;justify-self:start;padding:3px 10px;font-size:13px}
 .ml-page .ml-chev{grid-column:3;grid-row:1/3;align-self:center}
 .ml-page .ml-meta{flex-wrap:wrap}
 .ml-page .ml-meta>span+span{padding-left:0;border-left:0}
 .ml-page .ml-quote__by b{padding-left:0;border-left:0}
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
/* one-line titles: 10% smaller when the title does not fit (20% on narrow phones), the ellipsis only after that */
function over(e){return e.scrollWidth>e.clientWidth;}
function fit(){root.querySelectorAll('.ml-t1').forEach(function(e){e.classList.remove('is-fit','is-fit2');if(over(e)){e.classList.add('is-fit');if(over(e)&&root.offsetWidth<=480)e.classList.add('is-fit2');}});}
fit();window.addEventListener('resize',fit);window.addEventListener('load',fit);setTimeout(fit,1500);setTimeout(fit,3500);if(document.fonts){document.fonts.ready.then(fit);document.fonts.addEventListener('loadingdone',fit);}
/* catalogue accordion: first open, one at a time */
var areas=[].slice.call(root.querySelectorAll('.ml-area'));
areas.forEach(function(li){var b=li.querySelector('.ml-area__bar'),p=li.querySelector('.ml-area__p');
 b.addEventListener('click',function(){var open=b.getAttribute('aria-expanded')==='true';
  areas.forEach(function(o){var ob=o.querySelector('.ml-area__bar');ob.setAttribute('aria-expanded','false');o.querySelector('.ml-area__p').hidden=true;o.classList.remove('is-open');});
  if(!open){b.setAttribute('aria-expanded','true');p.hidden=false;li.classList.add('is-open');}});});
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Poppins:wght@600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n')


# ---------------------------------------------------------------- the colour functions kti_mother reads (the domain's corporate mother page,
# later): the Afghanistan reference stylesheet's named colours → the Austria palette (DESIGN.md → Build values)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)


def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))


FIXED = {"#0f2922": "#0c2940", "#0f2821": "#0c2940", "#1d2a27": "#1e2633", "#3b4d44": "#3a4250", "#4f645a": "#4a5260",
         "#4d6258": "#4a5260", "#56625f": "#4a5260", "#64796e": "#6b7280", "#6e8378": "#6b7280", "#91a49a": "#9ca3af",
         "#5c7a34": "#1f6f72", "#c98a26": "#c9973f", "#6d4c6e": "#8e192a", "#2f7d6d": "#1f6f72", "#a8432f": "#8e192a", "#24584a": "#0c3754"}


def recolour_hex(h):
    h = h.lower()
    if h in FIXED:
        return FIXED[h]
    r, g, b = _hex(h)
    hue, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hue *= 360
    if sat < .05:
        return h
    if 140 <= hue <= 175:                       # deep greens → the Austria navy
        return _out(_hls(204, min(light, .4), min(.75, sat * 1.2)))
    if 30 <= hue <= 55 and light < .8:          # gold → the mock-ups' gold
        return _out(_hls(38, max(light, .5), .55))
    if hue <= 55:                               # creams → the cream
        return _out(_hls(40, max(light, .95), min(sat, .6)))
    return h


def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"


# ---------------------------------------------------------------- write (Elementor: ONE HTML widget, no markers, the site's footer)
CSS = ks.base_css(X, VARS, ROT, fonts=("Inter", "Plus Jakarta Sans")) + ks.map_css(X, ROT, land="#FFFFFF", edge="#0C3754", text="#0C2940") + NG
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", "".join(H), flags=re.S)
text = re.sub(r"<[^>]+>", " ", body)
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != COUNTRY and os.path.isdir(os.path.join(ROOT, "countries", d))]
assert not [o for o in OTHERS if re.search(rf"\b{o}\b", text)], [o for o in OTHERS if re.search(rf"\b{o}\b", text)]
assert not re.search(r"\d{2,3}[+%]|\b\d{1,3},\d{3}\+|\b\d\.\d/5\b", text), "a statistic (none published, Q2)"
assert not re.search(r"\b(elevate|unlock|unleash|empower(?:s|ed|ing)?|seamless|cutting-edge|world-class|transformative|holistic|leverage|robust|proven|delve)\b", text, re.I), "machine-made words (content-rules.md)"
assert not re.search(r"\b(organization|prioritize|program|customized)\b", text), "UK spelling"
assert "[forminator_form" not in body and "ml-enquire" not in body, "no enquiry section (user, 2026-12-14)"
for h in re.findall(r'href="(#[^"]+)"', body):
    assert re.search(rf'\sid="{h[1:]}"', body), h
assert len(re.findall(r"<details\b", body)) == 10
n = ks.write_page(OUT, X, CSS, H, JS, FONTS, attrs=" data-site-footer")
print(f"{OUT}: {n} bytes · {len(H)} sections ({', '.join(ORDER)}) · site footer")
