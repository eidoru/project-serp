#!/usr/bin/env python3
"""Thailand · Leadership mother page ("Leadership Training Courses in Thailand", products/motherpages-leadership).

  python3 -I countries/Thailand/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/thailand-motherpages-leadership.html

Stage 2, 2026-12-17, for the section map approved 2026-12-17 (user: "section map approved": all 15 open questions at
their defaults). An ELEMENTOR site (Astra): ONE HTML widget (no form: every enquiry button → the Contact page in a new
tab, product rule 2026-12-14), the wrapper `.ml-page`, no markers (kti.elCreate / kti.elPut encode it). The site's own
footer is only a © line, so the page carries the global KTI footer (kti_starter.site_footer) and hides #colophon.
- the WORDS: the checklist's 21 sections in its order (section-map.md), the live page 9769's 44 courses
  (course-catalogue.md, the mock-ups' 6 areas), "half a day to 5 days", its 40 cities, the 3 reviews the Customized page
  16199 quotes word for word; no statistics, no trust line, no brochure band, no article links; UK spelling.
- the LOOK (DESIGN.md): the Python helpers and the card mechanics come from Columbia's signed-off builder (via
  Belgium's: subgrid rows, slim course footers, the accordion catalogue, the FAQ's two columns of five, the Elementor
  widget fix); the stylesheet is written for the Thailand mock-ups: deep teal and gold, pale-teal and cream cards in
  turn, Source Serif 4 headings with the gold rule, the gold Thai lattice, teal head bands (§3, §4, §11), card bands
  without photos (§3, §9, §13, §20), Style D icon banners in place of the mock-ups' card photos (§4, §5, §17, §18, §19).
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
FOLDER = S.product_dir_country              # "Thailand"
COUNTRY = "Thailand"
ADJ = "Thai"
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
CONTACT = SITE + "/contact/"                # DOMAIN.md → Contact (104); no enquiry section (user, 2026-12-14)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"   # this site has no reviews page (Q4)
ext = kb.ext
X = "ml"

# ---------------------------------------------------------------- palette (DESIGN.md → Build values)
_dm = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
D = {k: json.loads(v) for k, v in re.findall(r"^\| `(\w+)` \| `(.+?)` \|", _dm, flags=re.M)}
VARS, ROT, TONES = D["VARS"], D["ROT"], D["TONES"]
TEAL, GOLD = VARS["n"], VARS["a"]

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
assert N == 44 and len(AREAS) == 6, (N, len(AREAS))
C = COURSES.__getitem__
CITIES = [c.strip() for c in re.sub(r"\s*\([^)]*\)", "", S.field("cities").split(":", 1)[1]).split(",")]
assert len(CITIES) == 40, len(CITIES)

# ---------------------------------------------------------------- photos (stand-ins, section map → Photos). Every large photo in this
# Media Library already shows on a public page (checked 2026-12-17: 16478 on the course pages, 16318 / 16284 / 16327 on the
# Customized page, the lunch photos on the Lunch Talk; the rest are 2024 text banners), so the section map's picks stay
# until Stage 4 (Still open in the round report; layout-rules.md → Not a picture another page shows)
PHOTOS = {"IMG-01": ("2026/10/corporate-training-workshop-thailand-hero.webp", 16478, 1800, 1200, "45% 40%"),   # §1 hero
          "IMG-02": ("2026/10/training-program-built-around-your-people-thailand.webp", 16318, 1800, 1200, "50% 35%"),   # §10
          "IMG-03": ("2026/10/wat-arun-bangkok-skyline-dusk.webp", 16284, 1800, 1200, "50% 55%"),   # §11 head band
          "IMG-04": ("2026/10/bangkok-chao-phraya-riverside-golden-hour.webp", 16327, 2400, 800, "50% 60%")}   # §21 CTA


def pic(slot, cls="ml-img", hero=False):
    """A photo slot. D11: a 1×1 GIF on phones (≤767px), so it is not downloaded there. Stand-in: data-standin."""
    src, mid, w, h, pos = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


# ---------------------------------------------------------------- line icons (arrows, chevrons, ticks; kti_mother reads P)
P = {
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "chart": '<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
 "msg": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 "cycle": '<path d="M21 12a9 9 0 0 0-15-6.7L3 8"/><path d="M3 3v5h5"/><path d="M3 12a9 9 0 0 0 15 6.7l3-2.7"/><path d="M16 16h5v5"/>',
 "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "check": '<path d="M20 6L9 17l-5-5"/>',
 "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "chevr": '<path d="M9 18l6-6-6-6"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 7l-10 6L2 7"/>',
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
    """A Style D library icon (shared/icons, kti_cardart) in a tone: g the tone, g2 a paler tone, bg its cut-outs."""
    g = TONES[tone][0]
    return (f'<svg class="ml-ico" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, _mix(g, "#FFFFFF", .5), bg)}</svg>')


def tint(t):
    return TONES[t][1]


TV = {t: t for t in ("teal", "cream", "deep")}
LVT = {"Foundation": "teal", "Intermediate": "cream", "Advanced": "deep"}
LVN = {"Foundation": 1, "Intermediate": 2, "Advanced": 3}


def lv(level):
    """A level chip: three rising bars, as many filled as the level."""
    t, n = LVT[level], LVN[level]
    bars = "".join(f'<rect x="{1 + k * 5}" y="{9 - k * 3}" width="3.4" height="{5 + k * 3}" rx="1" fill="currentColor" opacity="{1 if k < n else .3}"/>' for k in range(3))
    return f'<span class="ml-chip t-{t}"><svg width="14" height="14" viewBox="0 0 15 15" aria-hidden="true">{bars}</svg>{level}</span>'


def pill(text, t):
    return f'<span class="ml-pill t-{t}">{text}</span>'


def head(eye, h2, lead=None, cls=""):
    """The section head: the gold rule left, eyebrow, H2, lead (the mock-ups' number goes, D1)."""
    return (f'<div class="ml-head{(" " + cls) if cls else ""}"><p class="ml-eye">{eye}</p><h2 class="ml-h2">{h2}</h2>'
            + (f'<p class="ml-lead">{lead}</p>' if lead else "") + "</div>")


def split(eye, h2, lead):
    """§7–§9: the H2 left, its line right (the mock-ups' layout)."""
    return (f'<div class="ml-head ml-head--split"><div><p class="ml-eye">{eye}</p><h2 class="ml-h2">{h2}</h2></div>'
            f'<p class="ml-lead">{lead}</p></div>')


def btn(href, text, cls="ml-btn"):
    label = f'{text}{L("arrow", 18)}'
    return f'<a class="{cls}" href="{href}">{label}</a>' if href.startswith("#") else ext(href, label, cls)


def band(icon, title, line, text, href, light=False):
    """A card band (D8; user, 2026-12-17: every section foot with a line and a button): deep teal, a gold icon, a thin gold
    divider, a white serif title + line, the gold button right, no photo; light=True: §20's pale-teal strip."""
    ic = I(icon, "teal", 40, tint("teal")) if light else I(icon, "cream", 40, TEAL)
    return (f'<div class="ml-band{" ml-band--l" if light else ""}"><span class="ml-band__ic">{ic}</span>'
            f'<span class="ml-band__t"><b>{title}</b><span>{line}</span></span>{btn(href, text)}</div>')


def ticks(items, cls="ml-ticks"):
    return f'<ul class="{cls}">' + "".join(f'<li>{L("check", 18, 3)}<span>{x}</span></li>' for x in items) + "</ul>"


def ban(icon, t, size=56, extra=""):
    """A Style D icon banner in place of a mock-up card photo (user, 2026-12-17): the tint, two soft circles, the icon."""
    return f'<span class="ml-ban t-{t}">{I(icon, t, size, tint(t))}{extra}</span>'


def rows_ok(items, n):
    assert max(len(re.sub(r"&\w+;|<[^>]+>", "&", x)) for x in items) <= n, [x for x in items if len(x) > n]


def alt(k):
    return ROT[k % 2]                         # pale teal and cream in turn, as the mock-ups


H = []


def sec(sid, body, bg="w", cls=""):
    H.append(f'<section id="ml-{sid}" class="ml-section ml-bg-{bg}{(" " + cls) if cls else ""}"><div class="ml-wrap">{body}</div></section>')


LAT = '<span class="ml-lat" aria-hidden="true"></span>'   # the gold Thai lattice (CSS only, decorative, U24)

# ================================================================ §1 HERO (T1 top: copy left on the off-white, the H1 behind the gold rule; the photo right,
# fading into the page on its left; the lattice on the far right edge; the 4 facts in one pale-teal strip)
hfacts = [("cap", f"{N} Courses", f"{len(AREAS)} capability areas"), ("column-chart", "All Levels", "New to senior leaders"),
          ("monitor", "3 Formats", "Onsite, virtual or blended"), ("people", "Customised", "To your organisation")]
H.append(f'''<section id="ml-hero" class="ml-hero"><div class="ml-hero__ph" data-img="IMG-01">{pic("IMG-01", "ml-hero__img", hero=True)}</div>{LAT.replace("ml-lat", "ml-lat ml-hero__lat")}
<div class="ml-wrap ml-hero__in"><div class="ml-hero__copy">
<p class="ml-eye">Leadership development for {ADJ} organisations</p>
<h1 class="ml-h1">Leadership Training Courses in {FOLDER}</h1>
<p class="ml-hero__sub">Practical, relevant and results-focused leadership programmes for your people and your organisation.</p>
<p class="ml-hero__p">From new supervisors to senior leaders: communication, coaching, team leadership, strategy, change and performance, onsite in {COUNTRY} or live online.</p>
<div class="ml-btns">{btn("#ml-catalogue", "Explore Leadership Courses")}{ext(CONTACT, "Get a Training Recommendation", "ml-btn ml-btn--line")}</div></div></div>
<div class="ml-wrap"><ul class="ml-hfacts">{"".join(f'<li class="t-{alt(k)}">{I(i, alt(k), 40, "#E8F0EE")}<span><b>{a}</b><small>{b}</small></span></li>' for k, (i, a, b) in enumerate(hfacts))}</ul></div></section>''')

# ================================================================ §2 WHAT IS (T1 440–910: the head, 2 short paragraphs; 4 tinted capability cards across, the icon
# left of the title; "Key things to know at a glance": 6 tinted fact cards 3 × 2 (one-line facts, card rule); the catalogue link)
caps = [("people", "Lead Yourself", "Build self-awareness, focus and the confidence to lead by example."),
        ("column-chart", "Lead a Team", "Set direction, align people and turn strategy into action."),
        ("cycle", "Develop Others", "Coach, give feedback and bring out the best in your people."),
        ("rocket", "Lead Change", "Guide people through change and build your next leaders.")]
rows_ok([c[2] for c in caps], 72)
facts = [("calendar", "Suitable for All Leadership Levels", "Foundation, Intermediate and Advanced"),
         ("layers", "Practical and Workplace-Focused", "Real tools and frameworks, not just theory"),
         ("map-pin", f"Designed for Organisations in {COUNTRY}", "For organisations of every size"),
         ("monitor", "Flexible Learning Formats", f"Onsite in {COUNTRY}, virtual or blended"),
         ("hourglass", "Typical Duration", "Half a day to 5 days"),
         ("gears", "Customised to Your Organisation", "Your goals, context and examples")]
rows_ok([f[2] for f in facts], 44)
sec("what", head("Understand the value", "What Is Leadership Training for Organisations?",
                 f"A practical and structured way to develop the mindset, skills and behaviours your leaders need to lead people, drive performance and support your organisation’s goals in {COUNTRY}’s business environment.")
    + '<div class="ml-what__p"><p>Courses build the skills leaders use every week: setting direction, delegating, giving feedback, coaching, communicating decisions and leading change.</p>'
      f'<p>Each programme is built for {ADJ} workplaces, with examples, scenarios and exercises that reflect how your teams work.</p></div>'
    + '<ul class="ml-g4 ml-caps">' + "".join(f'<li class="ml-card ml-cap t-{alt(k)}"><div class="ml-cap__h">{I(i, alt(k), 44, tint(alt(k)))}<h3>{h}</h3></div><p>{q}</p></li>'
                                          for k, (i, h, q) in enumerate(caps)) + "</ul>"
    + '<h3 class="ml-subh">Key things to know at a glance</h3>'
    + '<ul class="ml-g3 ml-facts">' + "".join(f'<li class="ml-card ml-fact t-{alt(k + 1)}">{I(i, alt(k + 1), 40, tint(alt(k + 1)))}<span><b>{h}</b><small>{q}</small></span></li>'
                                           for k, (i, h, q) in enumerate(facts)) + "</ul>"
    + f'<p class="ml-more"><a class="ml-link" href="#ml-catalogue">Available courses: {N} courses across {len(AREAS)} capability <span class="ml-nw">areas{L("arrow", 18)}</span></a></p>', "w")

# ================================================================ §3 PROBLEMS (T1 920–1390: the deep teal head; a white panel holding 6 tinted cards 3 × 2, the icon
# left, tag, the problem, a 2-line line, the slim course footer (Columbia Tweaks 2), rows on a subgrid; the teal card band)
probs = [("people", "New Leaders", "Leaders need more confidence and capability", "Build strong leadership fundamentals and a more decisive mindset.", "Foundations of Leadership"),
         ("column-chart", "Team Performance", "We need better collaboration across teams", "Break down silos, improve communication and build one team.", "Leading High-Performance Teams"),
         ("signpost", "Change", "Our leaders are struggling with change", "Build the mindset and skills to lead through uncertainty.", "Change Management and Leadership"),
         ("chat", "Communication", "Communication and alignment could be stronger", "Help leaders communicate clearly and build trust across teams.", "Leadership Communication"),
         ("org-chart", "Talent Development", "We want to build our next generation of leaders", "Prepare high-potential talent with the right skills and mindset.", "Coaching and Mentoring Skills"),
         ("compass", "Senior Leadership", "We need a more consistent leadership culture", "Align leadership behaviours, expectations and practices.", "Strategic Leadership")]
rows_ok([p[3] for p in probs], 70)
def prob(k, i, tag, q, line, c):
    t = alt(k)
    return (f'<li class="ml-prob t-{t}"><div class="ml-prob__top">{I(i, t, 44, tint(t))}<span>{pill(tag, t)}<h3>{q}</h3></span></div><p>{line}</p>'
            + ext(C(c)["url"], f'<span class="ml-prob__l"><small>Recommended course</small><b>{c}</b></span><span class="ml-prob__go">{L("arrow", 16)}</span>', "ml-prob__c") + "</li>")
sec("problems", head("Find the right training", "What Are You Trying to Fix in Your Team?",
                     "Select the challenge that best fits your current situation, and we’ll point you to the most relevant leadership training for your organisation.", "ml-head--w")
    + f'<div class="ml-panelw"><ul class="ml-g3 ml-probs">{"".join(prob(k, *p) for k, p in enumerate(probs))}</ul></div>'
    + band("star", "Not sure which course is right for you?", "Tell us about your goals and challenges, and we’ll recommend the most suitable leadership training options.",
           "Get a Training Recommendation", CONTACT), "o", "ml-tealtop")

# ================================================================ §4 FEATURED (T2 0–410: the teal head band with "View All Leadership Courses" right (no photo); 6 tinted
# cards 3 × 2: icon, the course, 2 lines, audience · level, an icon banner on the card's right in place of the photo; the whole card one link)
feat = [("people", "Leading High-Performance Teams", "Build, engage and sustain teams that perform.", "Team leaders"),
        ("target", "Strategic Leadership", "Think strategically and lead through change.", "Senior leaders"),
        ("plant", "Coaching and Mentoring Skills", "Coach your people and grow future leaders.", "Managers"),
        ("cycle", "Change Management and Leadership", "Lead change with clarity and less resistance.", "Change leads"),
        ("chat", "Leadership Communication", "Communicate with impact and align your people.", "All managers"),
        ("bulb", "Adaptive Leadership", "Solve problems and decide well in uncertain times.", "Senior leaders")]
rows_ok([f[2] for f in feat], 52)
BANI = {"people": "handshake", "target": "summit", "plant": "watering-can", "cycle": "signpost", "chat": "megaphone", "bulb": "compass"}
def fcard(k, i, c, line, aud):
    t = alt(k)
    inner = (f'<span class="ml-fc__b">{I(i, t, 40, tint(t))}<b>{c}</b><small>{line}</small>'
             f'<span class="ml-fc__f"><span class="ml-meta"><span>{L("users", 15)}{aud}</span>{lv(C(c)["level"])}</span>'
             f'<span class="ml-go">View course{L("arrow", 16)}</span></span></span>{ban(BANI[i], t, 64)}')
    return "<li>" + ext(C(c)["url"], inner, f"ml-fc t-{t}") + "</li>"
sec("featured", f'<div class="ml-hband">{head("Explore our most popular programmes", f"Featured {COUNTRY} Leadership Training Courses", None, "ml-head--w")}'
                f'{btn("#ml-catalogue", "View All Leadership Courses")}</div>'
    + f'<ul class="ml-g3 ml-feats">{"".join(fcard(k, *f) for k, f in enumerate(feat))}</ul>', "w")

# ================================================================ §5 CATALOGUE (user, 2026-12-17: Columbia's directory: the accordion, first open, one at a time;
# course cards 4-up with the simple banner (tint, two soft circles, the area icon, the level chip); the mock-up's 6 areas and icons)
AREA = [("layers", "teal"), ("people", "cream"), ("target", "teal"), ("cycle", "cream"), ("chat", "teal"), ("gears", "cream")]
def ccard(c, t, i):
    return ("<li>" + ext(c["url"], f'<span class="ml-cc__ban">{I(i, t, 32, tint(t))}{lv(c["level"])}</span><b>{c["name"]}</b><small>{c["line"]}</small><span class="ml-cc__go">View course{L("arrow", 16)}</span>', "ml-cc")
            .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
acc = []
for k, a in enumerate(AREAS):
    i, t = AREA[k]
    op = k == 0
    acc.append(f'<li class="ml-area t-{t}{" is-open" if op else ""}"><h3 class="ml-area__h"><button type="button" class="ml-area__bar" id="ml-ab{k + 1}" '
               f'aria-expanded="{"true" if op else "false"}" aria-controls="ml-ap{k + 1}"><span class="ml-area__ic">{I(i, t, 34, "#fff")}</span>'
               f'<span class="ml-area__n">{a["name"].replace("&", "&amp;")}<small>{a["line"]}</small></span>'
               f'<span class="ml-count">{len(a["courses"])} Courses</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></button></h3>'
               f'<div class="ml-area__p" id="ml-ap{k + 1}" role="region" aria-labelledby="ml-ab{k + 1}"{"" if op else " hidden"}>'
               f'<ul class="ml-ccs">{"".join(ccard(c, t, i) for c in a["courses"])}</ul></div></li>')
sec("catalogue", head("Find the right training for your goals", "Browse All Leadership Courses",
                      f"Explore our complete range of {N} leadership and management training courses in {COUNTRY}. Choose a category to see its courses, then open any course for its outline and delivery options.")
    + f'<ul class="ml-acc">{"".join(acc)}</ul>', "m")

# ================================================================ §6 PATHWAYS (T2 1040–1370: 4 tinted cards across: icon + title, a line; on the 3 level cards 3 numbered
# real courses of the card's own level (no chips, card rule 2026-12-16) and a teal-outline button; the 4th card the help card → Contact;
# the level legend under them)
paths = [("summit", "New &amp; Emerging Leaders", "Foundation", "Just starting your leadership journey? Build a strong base of essential leadership skills.",
          ["Foundations of Leadership", "Transitioning to Leadership", "Leadership Skills for New Managers"], "Start with Fundamentals", "#ml-catalogue"),
         ("people", "Experienced Leaders", "Intermediate", "Looking to sharpen your impact? Deepen your capability for more complex challenges.",
          ["Leading High-Performance Teams", "Coaching and Mentoring Skills", "Change Management and Leadership"], "Explore Intermediate Courses", "#ml-catalogue"),
         ("crown", "Senior Leaders &amp; Executives", "Advanced", "Leading at scale? Shape strategy, lead change and build the next layer of leaders.",
          ["Strategic Leadership", "Transformational Leadership", "Leadership in Digital Transformation"], "Explore Advanced Courses", "#ml-catalogue")]
for _, _, level, _, cs, *_ in paths:
    assert all(C(c)["level"] == level for c in cs), (level, cs)
def path(k, i, h, level, p, cs, b, href):
    t = alt(k)
    rows = "".join(f'<li><span class="ml-num">{n}</span>' + ext(C(c)["url"], f'<span>{c}</span>{L("arrow", 16)}', "ml-path__c") + "</li>" for n, c in enumerate(cs, 1))
    return (f'<li class="ml-path t-{t}"><div class="ml-path__top">{I(i, t, 44, tint(t))}<span><small>{level} level</small><h3>{h}</h3></span></div><p>{p}</p>'
            f'<ol>{rows}</ol>{btn(href, b, "ml-btn ml-btn--line ml-btn--s")}</li>')
helpc = (f'<li class="ml-path t-cream"><div class="ml-path__top">{I("org-chart", "cream", 44, tint("cream"))}<span><small>Several teams</small><h3>Organisations &amp; HR Leaders</h3></span></div>'
         '<p>Planning development for several teams? We can design a customised programme around your goals.</p>'
         + ticks(["Plans for several teams or levels", "Content fitted to your context", f"Onsite in {COUNTRY} or online"], "ml-ticks ml-path__t")
         + ext(CONTACT, "Discuss a Custom Programme" + L("arrow", 18), "ml-btn ml-btn--line ml-btn--s") + "</li>")
legend = [("Foundation", "core knowledge and essential skills"), ("Intermediate", "apply and deepen leadership skills"), ("Advanced", "lead at scale and drive wider impact")]
sec("pathways", head("Get guidance for your leadership journey", "Who It’s For and Where to Start",
                     "Not sure which course is right for you or your team? Start from your role and experience: each path lists three courses of its level.")
    + f'<ul class="ml-g4 ml-paths">{"".join(path(k, *p) for k, p in enumerate(paths))}{helpc}</ul>'
    + '<p class="ml-legend"><b>Course levels</b>' + "".join(f'<span>{lv(n)}{d}</span>' for n, d in legend) + "</p>", "w")

# ================================================================ §7 COMPARE (T3 0–360: the mock-up's table, courses as rows with a green icon square, the
# checklist's rows as columns; no per-course duration (none published, Q9): the format as one line under it; phones: 4 stacked cards)
cmp = [("Leadership Skills for New Managers", "people", "You have just stepped into your first management role", "Leading people, motivation and team performance", "New and aspiring managers"),
       ("Leading High-Performance Teams", "column-chart", "Your team needs better collaboration and accountability", "Team dynamics, collaboration and accountability", "Team leaders and department heads"),
       ("Change Management and Leadership", "cycle", "A change or restructure is under way", "Change leadership and stakeholder alignment", "Leaders driving change"),
       ("Strategic Leadership", "target", "You set direction for a function or the business", "Strategy, decision-making and business impact", "Functional and senior leaders")]
RQ = ["Level", "When to Choose", "Main Purpose", "Best For"]
def cvals(c, when, purpose, best):
    return [lv(C(c)["level"]), when, purpose, best]
thead = '<tr><th scope="col">Course</th>' + "".join(f'<th scope="col">{r}</th>' for r in RQ) + "</tr>"
tbody = "".join(f'<tr><th scope="row">' + ext(C(c)["url"], f'<span class="ml-sq">{I(i, "teal", 26, tint("teal"))}</span><span>{c}</span>', "ml-cmp__c") + "</th>"
                + "".join(f"<td>{v}</td>" for v in cvals(c, *rest)) + "</tr>" for c, i, *rest in cmp)
cards = "".join(f'<li class="ml-cmpc">' + ext(C(c)["url"], f'<span class="ml-sq">{I(i, "teal", 26, tint("teal"))}</span><b>{c}</b>', "ml-cmpc__h") + "<dl>"
                + "".join(f"<div><dt>{r}</dt><dd>{v}</dd></div>" for r, v in zip(RQ, cvals(c, *rest))) + "</dl></li>" for c, i, *rest in cmp)
sec("compare", split("Compare &amp; choose", "Compare Popular Leadership Courses", "Four of our most requested leadership courses side by side, to help you shortlist the right one.")
    + f'<div class="ml-cmp"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="ml-cmpcs">{cards}</ul>'
    + f'<p class="ml-note">{L("monitor", 16)}Every course runs onsite in {COUNTRY} or live online.</p>', "o")

# ================================================================ §8 JOURNEY (T3 410–840: 5 tinted step cards with chevrons between (icon, "1. Assess &amp; Align",
# line); the Expected Outcomes panel under them: a gold block left, 6 green ticks in two columns, written as aims)
steps = [("search" if "search" in ca.ICONS else "magnifier", "Assess &amp; Align", "Understand your leadership goals and current capabilities."),
         ("column-chart", "Build Core Skills", "Develop practical leadership skills and tools for real work."),
         ("gears", "Apply &amp; Practise", "Use hands-on learning, case studies and discussion."),
         ("people", "Grow &amp; Sustain", "Reinforce learning, build new habits and widen your impact."),
         ("summit", "Measure &amp; Advance", "Review progress and plan your next leadership goals.")]
outs = ["Confident leaders who can drive results", "More engaged, collaborative teams", "A clear path for ongoing leadership growth",
        "Managers who delegate, coach and give feedback", "Clearer priorities and shared direction", "Leaders ready to take on bigger roles"]
rows_ok(outs, 48)
sec("journey", split("Development journey", "Leadership Development Journey", "A structured and practical path to build leadership skills, confidence and long-term capability in your organisation.")
    + '<ol class="ml-jsteps">' + "".join(f'<li class="t-{alt(k)}">{I(i, alt(k), 48, tint(alt(k)))}<h3>{k + 1}. {h}</h3><p>{p}</p></li>' for k, (i, h, p) in enumerate(steps)) + "</ol>"
    + f'<div class="ml-outs"><p class="ml-outs__h">{I("target", "cream", 52, GOLD)}<span><b>Expected Outcomes</b><small>What the programmes aim for</small></span></p>{ticks(outs, "ml-ticks ml-ticks--box")}</div>', "w")

# ================================================================ §9 SKILLS (T3 880–1190: 6 tinted cards 6-up, the icon over the serif title, a level chip, a short
# line (2 lines at most, card rule); the teal card band (the mock-up's photo banner, with the checklist's button, no photo))
skills = [("people", "People Leadership", "Inspire and grow your people.", "Foundation"),
          ("chess", "Strategic Thinking", "See the big picture, decide well.", "Advanced"),
          ("chat", "Communication &amp; Influence", "Speak clearly, build trust.", "Intermediate"),
          ("handshake", "Collaboration &amp; Teamwork", "Build teams that work as one.", "Foundation"),
          ("plant", "Change Leadership", "Lead change with confidence.", "Intermediate"),
          ("column-chart", "Performance &amp; Execution", "Turn plans into results.", "Intermediate")]
rows_ok([s[2] for s in skills], 34)
sec("skills", split("Skills &amp; capabilities", "Key Leadership Skills &amp; Capabilities", f"Develop the essential leadership capabilities for today’s complex and fast-changing business environment in {COUNTRY}.")
    + '<ul class="ml-g6 ml-skills">' + "".join(f'<li class="ml-skill t-{alt(k)}">{I(i, alt(k), 52, tint(alt(k)))}<h3>{h}</h3>{lv(l)}<p>{p}</p></li>' for k, (i, h, p, l) in enumerate(skills)) + "</ul>"
    + band("compass", f"Build Well-Rounded Leaders for Today and Tomorrow in {COUNTRY}", "Build the skills, behaviours and confidence to lead real change in your organisation.",
           "Explore Leadership Courses", "#ml-catalogue"), "c")

# ================================================================ §10 APPLICATIONS (T4 0–540: copy left, the photo right fading on its left with the lattice edge; 6 tinted
# cards 3 × 2, the icon left of the function, 4 one-line ticks; a centred deep teal button (a button alone: a plain row, U39 next to §9's band))
apps = [("people", "People &amp; HR", ["Build leaders and talent pipelines", "Strengthen team performance", "Hold better performance talks", "Grow future leaders"]),
        ("gears", "Operations", ["Improve cross-functional work", "Solve problems faster", "Lead continuous improvement", "Raise ownership on the floor"]),
        ("column-chart", "Sales &amp; Commercial", ["Lead and motivate sales teams", "Build influence with clients", "Drive team accountability", "Coach for steady results"]),
        ("monitor", "IT &amp; Digital", ["Lead change and new tools", "Encourage new ideas", "Build agile, focused teams", "Lead projects across teams"]),
        ("coins", "Finance", ["Make sound, timely decisions", "Partner with the business", "Lead well under pressure", "Build an accountable team"]),
        ("megaphone", "Marketing &amp; Customer", ["Collaborate across functions", "Think and plan strategically", "Lead customer-focused teams", "Turn feedback into action"])]
rows_ok([x for *_, b in apps for x in b], 34)
H.append(f'''<section id="ml-applications" class="ml-section ml-bg-w ml-apps-s"><div class="ml-appsh"><div class="ml-appsh__ph" data-img="IMG-02">{pic("IMG-02", "ml-appsh__img")}</div>{LAT.replace("ml-lat", "ml-lat ml-appsh__lat")}
<div class="ml-wrap"><div class="ml-appsh__copy">{head("Apply learning where it matters", "Workplace Applications for Your Organisation",
     "Leadership training applied to real work: practical examples tailored to your teams, functions and business goals.")}</div></div></div>
<div class="ml-wrap"><ul class="ml-g3 ml-apps">{"".join(f'<li class="ml-card ml-app t-{alt(k)}"><div class="ml-app__h">{I(i, alt(k), 48, tint(alt(k)))}<h3>{h}</h3></div>{ticks(b)}</li>' for k, (i, h, b) in enumerate(apps))}</ul>
<div class="ml-centre">{ext(CONTACT, "Discuss Your Use Cases" + L("arrow", 18), "ml-btn ml-btn--d")}</div></div></section>''')

# ================================================================ §11 IN THAILAND (T4 560–1000: the deep teal head band with the Wat Arun photo on its right and the
# lattice in its corner; 4 tinted cards across; 4 fact tiles under them (real facts in the mock-up's stat tiles: Q3))
loc = [("flower", "Culturally Relevant", "Respects Thai workplace values such as harmony, respect and relationship building (kreng jai)."),
       ("target", "Practically Applicable", f"Real-world tools and examples from {ADJ} workplaces you can apply straight away."),
       ("people", "Facilitators Who Know the Region", "Facilitators matched to your sector, with experience of working in the region."),
       ("map-pin", "Regional Reach", "Bangkok, Chiang Mai, Phuket, Pattaya, Khon Kaen, Hat Yai and more, onsite or online.")]
tiles = [("cap", str(N), "Leadership courses"), ("layers", str(len(AREAS)), "Capability areas"), ("map-pin", str(len(CITIES)), f"Cities across {COUNTRY}"),
         ("monitor", "Onsite or Online", "Wherever your teams are")]
H.append(f'''<section id="ml-local" class="ml-section ml-bg-o ml-local"><div class="ml-lband"><div class="ml-lband__ph" data-img="IMG-03">{pic("IMG-03", "ml-lband__img")}</div>{LAT.replace("ml-lat", "ml-lat ml-lband__lat")}
<div class="ml-wrap"><div class="ml-lband__copy">{head(f"Designed for the {COUNTRY} context", f"Why Our Leadership Training Works in {COUNTRY}",
     f"We combine established leadership practice with an understanding of {COUNTRY}’s business environment, culture and workplace dynamics.", "ml-head--w")}</div></div></div>
<div class="ml-wrap"><ul class="ml-g4 ml-locs">{"".join(f'<li class="ml-card ml-loc t-{alt(k)}">{I(i, alt(k), 46, tint(alt(k)))}<h3>{h}</h3><p>{p}</p></li>' for k, (i, h, p) in enumerate(loc))}</ul>
<ul class="ml-g4 ml-tiles">{"".join(f'<li class="ml-tile t-{alt(k)}">{I(i, alt(k), 46, tint(alt(k)))}<span><b{" class=ml-tile--w" if len(v) > 3 else ""}>{v}</b><small>{s}</small></span></li>' for k, (i, v, s) in enumerate(tiles))}</ul></div></section>''')

# ================================================================ §12 DELIVERY (T4 1030–1400: 5 tinted step rows with arrows (5 steps do not fit across the mock-up's
# left two-thirds: a vertical timeline), "What You Can Expect" right: 7 green ticks with bold lead words)
dsteps = [("calendar", "Plan", f"Understand your needs, goals and context in {COUNTRY}."),
          ("layers", "Customise", "Tailor the content, examples and activities to your organisation."),
          ("people", "Deliver", f"Run practical, interactive training within {COUNTRY} or online."),
          ("tools", "Practise", "Try new skills in exercises and realistic workplace scenarios."),
          ("column-chart", "Apply &amp; Grow", "Support real workplace application for your people and business.")]
expect = ["<b>Flexible formats:</b> onsite, virtual (live online) or blended", "<b>Customised content:</b> fitted to your industry, roles and goals",
          "<b>Experienced facilitators:</b> leadership practitioners who know the region", "<b>Practical and engaging:</b> real examples, discussion and practice",
          f"<b>Onsite across {COUNTRY}</b> or live online, wherever your teams are", f"<b>Examples from {ADJ} workplaces</b> in every programme",
          "<b>A reply within one working day</b> to every enquiry"]
sec("delivery", head("A practical, flexible learning experience", "How Training Is Delivered",
                     "A flexible and engaging learning experience designed for real-world application, with formats to suit your goals, people and organisation.")
    + '<div class="ml-dgrid"><ol class="ml-dsteps">' + "".join(f'<li class="t-{alt(k)}"><span class="ml-ds__ic">{I(i, alt(k), 40, tint(alt(k)))}</span><span><h3>{k + 1}. {h}</h3><p>{p}</p></span></li>'
                                                              for k, (i, h, p) in enumerate(dsteps)) + "</ol>"
    + f'<div class="ml-expect"><p class="ml-expect__h">What You Can Expect</p>{ticks(expect, "ml-ticks ml-ticks--box")}</div></div>', "w")

# ================================================================ §13 FORMATS (T5 0–440: the table with the gold head row, gold icons on the format names, delivery
# chips, one benefit line; no prices (Q6); stacked on phones; the teal card band)
fmts = [("coffee", "Lunch &amp; Learn", "60–90 minutes", "A focused topic and quick awareness", "ov", "Easy to fit into the working day"),
        ("clock", "Half-Day", "3–4 hours", "Targeted skill building or team alignment", "ovb", "Focused, little time away"),
        ("calendar", "1-Day", "1 full day", "Core leadership skills with hands-on practice", "ovb", "Tools to use the next day"),
        ("people", "2-Day", "2 consecutive days", "Immersive learning and team alignment", "ob", "More time to practise"),
        ("layers", "Multi-Session", "3–6 sessions", "Live sessions with practice at work in between", "vb", "Skills built over weeks"),
        ("cap", "Custom Pathway", "Half a day to 6+ days", "A multi-module programme for capability building", "ovb", "Fitted to your goals")]
DL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
trs = "".join(f'<tr><th scope="row"><span class="ml-fmt__n">{I(i, "cream", 30, "#fff")}{f}</span></th><td>{du}</td><td>{bf}</td>'
              f'<td><span class="ml-dl">{"".join(f"<span>{DL[k]}</span>" for k in d)}</span></td><td>{kb_}</td></tr>' for i, f, du, bf, d, kb_ in fmts)
sec("formats", head("Programme formats &amp; duration", "Programme Formats &amp; Duration", "Flexible delivery options to fit your objectives, team size and schedule.")
    + '<div class="ml-fmt"><table><thead><tr><th scope="col">Programme Format</th><th scope="col">Typical Duration</th><th scope="col">Best For</th><th scope="col">Delivery</th><th scope="col">Key Benefit</th></tr></thead>'
      f'<tbody>{trs}</tbody></table></div>'
    + band("headset", "Need help choosing the right format?", "Our training consultants can recommend the best approach for your goals, team and timeline.",
           "Get a Programme Recommendation", CONTACT), "m")

# ================================================================ §14 STANDARD VS CUSTOMISED (T5 470–970: 2 cards side by side (pale teal with green ticks, cream with gold
# ticks), icon | divider | serif title + line, 5 ticks each; the 5-step strip in one pale panel with dividers; the centred gold button → the Customized page)
std = ["Fast to deploy and easy to organise", "Practical, well-tested content", "Ideal for building core leadership capability",
       "The same course structure for every group", "Ready to run onsite or online"]
cus = ["Content aligned to your strategy and culture", "Focus on your real business scenarios", "Flexible in format, duration and approach",
       "Your terms, tools and processes in the material", f"{ADJ} workplace examples and scenarios"]
rows_ok(std + cus, 48)
five = [("target", "Contextualise", "Your industry and context"), ("people", "Personalise", "Your people and roles"), ("map-pin", "Localise", f"{ADJ} workplace examples"),
        ("chain", "Align", "Your goals and strategy"), ("column-chart", "Measure", "Agreed success measures")]
def lst(t, icon, h, line, items):
    return (f'<div class="ml-list t-{t}"><div class="ml-list__h">{I(icon, t, 60, tint(t))}<span><b>{h}</b><small>{line}</small></span></div>{ticks(items)}</div>')
sec("custom", head("Standard vs customised", "Standard vs Customised", "Choose a ready-to-run course or tailor a programme to your organisation’s specific needs.")
    + '<div class="ml-std">' + lst("teal", "cube", "Standard Programme", "Proven, ready-to-deliver leadership courses with practical tools you can apply immediately.", std)
    + lst("cream", "toggle", "Customised Programme", "A tailored learning solution designed around your business goals, industry context and team challenges.", cus) + "</div>"
    + '<ul class="ml-five">' + "".join(f'<li>{I(i, alt(k), 44, "#F3F7F6")}<span><b>{h}</b><small>{d}</small></span></li>' for k, (i, h, d) in enumerate(five)) + "</ul>"
    + f'<div class="ml-centre">{ext(CUSTOM, "Discuss Your Training Needs" + L("arrow", 18), "ml-btn")}</div>', "w")

# ================================================================ §15 FACILITATORS (T5 1000–1400: 6 tinted tiles 3 × 2, a large icon over the serif title, a 2-line
# line; the pale-teal italic serif strip with an icon left (a line alone, no button: U39, §13's band two sections up))
facs = [("people", "Real-World Leaders", "Seasoned professionals with leadership experience across industries."),
        ("book", "Learning Specialists", "Skilled in adult learning and practical, hands-on delivery."),
        ("gears", "Industry Knowledge", "Relevant examples from your business context and market."),
        ("medal", "Engaging Delivery", "An interactive, practical and inclusive training style."),
        ("id-badge", "Audience Fit", "Matched to the level and roles of your participants."),
        ("clipboard", "Programme Requirements", "Chosen for your objectives, format and schedule.")]
rows_ok([f[2] for f in facs], 72)
sec("facilitators", head("Expert facilitators", "Our Expert Facilitators", "Learn from experienced practitioners who bring real-world leadership insight and practical experience to every programme.")
    + '<ul class="ml-g3 ml-facs">' + "".join(f'<li class="ml-card ml-fac t-{alt(k)}">{I(i, alt(k), 60, tint(alt(k)))}<h3>{h}</h3><p>{p}</p></li>' for k, (i, h, p) in enumerate(facs)) + "</ul>"
    + f'<p class="ml-strip">{I("people", "teal", 40, "#E1ECEA")}<span>We match the right facilitator to your goals, industry and team needs.</span></p>', "c")

# ================================================================ §16 TESTIMONIALS (T6 0–520: 3 white quote cards: a gold quote mark, the italic quote, a hairline, logo +
# organisation; the mock-up's statistics and reviewers are invented: the 3 knowlesti.sg reviews the Customized page 16199 quotes, word for word (Q4))
revs = [("Yes, definitely. because it offers highly practical insights that help you navigate your role and better manage relationships within your team.", "School of the Arts Singapore", "2026/10/School-of-Arts-Singapore_Logo.webp"),
        ("Yes, the communication strategies are practical enough to be used immediately in our everyday project work.", "Gammon Construction", "2026/10/gammon_Logo.webp"),
        ("Yes definitely, since it teaches a fresh, highly constructive approach to problem-solving and team collaboration.", "ITOL ASIA", "2026/10/Itol-Asia_Logo.webp")]
sec("testimonials", head("Hear from our participants", "What Our Clients Say", "Real feedback from participants’ post-course forms, shown word for word.")
    + '<ul class="ml-g3 ml-quotes">' + "".join(f'<li class="ml-quote"><span class="ml-qm" aria-hidden="true">“</span><blockquote><p>{q}</p></blockquote>'
                                                f'<p class="ml-quote__by"><img src="{UP}{logo}" alt="{who} logo" width="200" height="200" loading="lazy" decoding="async"><b>{who}</b></p></li>' for q, who, logo in revs) + "</ul>"
    + f'<p class="ml-more">{ext(REVIEWS, "Read All Reviews" + L("arrow", 18), "ml-link")}</p>', "o")

# ================================================================ §17 PRACTICE (T6 540–980: 3 white cards, a tinted Style D icon header in place of the photo (sector +
# subline), the title, 4 rows; written as what each programme is designed to do, no results claimed (Q5))
cases = [("factory", "Manufacturing", "Developing Frontline Leaders",
          "New supervisors promoted from the line with little leadership preparation.", "New and emerging frontline leaders.",
          "Practical skills for setting expectations, feedback and team routines.", "Build team engagement and steadier day-to-day performance."),
         ("storefront", "Retail", "Driving Cross-Functional Collaboration",
          "Siloed teams slowing decisions between stores and head office.", "Store managers and department heads.",
          "Real business scenarios and hands-on exercises on collaboration.", "Break down silos and speed up decisions across teams."),
         ("org-chart", "A growing organisation", "Building a Leadership Pipeline",
          "Too few ready leaders for new roles as the business grows.", "High-potential employees and emerging leaders.",
          "A tailored development journey over several sessions.", "Create a consistent pipeline of future leaders.")]
CR = ["Challenge", "Audience", "Solution", "Designed to"]
def case(k, i, sector, h, *vals):
    t = alt(k)
    return (f'<li class="ml-case t-{t}">{ban(i, t, 64, f"<small>{sector}</small>")}<div class="ml-case__b"><h3>{h}</h3><dl>'
            + "".join(f'<div><dt>{r}</dt><dd>{v}</dd></div>' for r, v in zip(CR, vals)) + "</dl></div></li>")
sec("practice", head("Training in action", "Training in Practice",
                     f"Example programmes: how our leadership training can be shaped for organisations in {COUNTRY}. Illustrations of the approach, not client results.")
    + '<ul class="ml-g3 ml-cases">' + "".join(case(k, *c) for k, c in enumerate(cases)) + "</ul>", "w")

# ================================================================ §18 INSIGHTS (T6 1000–1380: 5 white cards, a tinted icon banner in place of the photo, a tag pill (teal /
# gold in turn), title, 2-line line; no read times, no links (no real articles))
ins = [("summit", "Leadership", "Promotion Is Not Preparation", "Strong performers need new skills to lead."),
       ("people", "Team Development", "Managers Learn Through Practice", "Skills stick when they are practised at work."),
       ("ladder", "Organisational Growth", "Pathways Beat One-Offs", "A planned sequence beats a single event."),
       ("layers", "Leadership Levels", "Each Level Needs Its Own Depth", "Each level faces its own challenges."),
       ("flower", f"{COUNTRY} Insights", "Context Shapes How Skills Land", "Harmony and kreng jai shape feedback.")]
rows_ok([x[3] for x in ins], 46)
sec("insights", head("Stay informed", f"Leadership Insights for {ADJ} Organisations", f"Practical ideas we use when planning leadership programmes with organisations in {COUNTRY}.")
    + '<ul class="ml-g5 ml-ins">' + "".join(f'<li class="ml-insc">{ban(i, alt(k), 52)}<div>{pill(tag, alt(k))}<h3>{h}</h3><p>{p}</p></div></li>' for k, (i, tag, h, p) in enumerate(ins)) + "</ul>", "m")

# ================================================================ §19 RELATED (T7 0–400: 6 cream cards 3 × 2 (the checklist's 6; the mock-up draws 4), an icon banner on top
# in place of the photo, a serif title, a line, "Explore →" in gold → the corporate hub 72's category tabs (Q7); the brochure band dropped (Q8))
rel = [("watering-can", "Mentoring &amp; Coaching Skills", "Practical ways to build confidence and grow your people.", 2627),
       ("org-chart", "Organisation Level", "Help teams stay focused during organisational change.", 2629),
       ("handshake", "Teamwork and Collaboration", "Build collaboration, trust and accountability at work.", 26214),
       ("chess", "Strategy Tools", "Tools for planning, priorities and long-term direction.", 26213),
       ("chat", "Communication Skills", "Communicate with clarity and impact at every level.", 2622),
       ("puzzle", "Problem Solving &amp; Decision Making", "Analyse problems and make confident, timely decisions.", 26211)]
rows_ok([r[2] for r in rel], 58)
sec("related", head("Explore more", "Related Topics in Leadership Training", f"Discover related training areas for leadership development, team performance and organisational growth in {COUNTRY}.")
    + '<ul class="ml-g3 ml-rels">' + "".join("<li>" + ext(f"{HUB}#elementor-tab-title-{tab}", f'{ban(i, alt(k), 56)}<span class="ml-rel__b"><b>{h}</b><small>{p}</small><span class="ml-go">Explore{L("arrow", 16)}</span></span>', f"ml-rel t-{alt(k)}") + "</li>"
                                         for k, (i, h, p, tab) in enumerate(rel)) + "</ul>", "w")

# ================================================================ §20 FAQ: the mock-up's 10, in its group order, closed on load, one open at a time, two columns of five,
# no group heads (user, 2026-12-16); answers without prices, figures or promises KTI hasn't published (Q11); the pale-teal card band
FAQS = [(f"What leadership training courses do you offer in {COUNTRY}?", f"{N} leadership courses in {len(AREAS)} areas: leadership fundamentals, people and team leadership, strategic and business leadership, change and transformation, communication and influence, and specialised programmes for functions such as HR, sales, finance and IT."),
        ("How are the training programmes delivered?", f"Onsite at your offices or a venue in {COUNTRY}, live online, or as a blend of the two. Sessions are interactive, with discussion, exercises and practice on real workplace situations."),
        ("Can the training be customised for our organisation?", "Yes. The examples, case studies, exercises and focus areas can reflect your industry, your goals and the challenges your leaders face."),
        ("Who should attend your leadership training?", "Anyone who leads people or work: new and emerging leaders, experienced managers and team leaders, and senior leaders. Each course is marked Foundation, Intermediate or Advanced, so every group gets the right depth."),
        ("What is the ideal group size?", "It depends on the format. Interactive workshops work best with small groups, so everyone can practise; larger groups suit a lunch talk or a programme run over several sessions. We’ll suggest the right set-up for your numbers."),
        (f"Where can the training be conducted in {COUNTRY}?", f"Onsite in {len(CITIES)} cities across {COUNTRY}, including Bangkok, Chiang Mai, Phuket City, Pattaya and Khon Kaen, or live online for teams in different locations."),
        ("How long are the leadership training courses?", "From half a day to five days. Longer programmes can run as several sessions over a few weeks, so people can practise at work between them."),
        ("Can you accommodate our preferred dates?", "Dates are arranged with you when you book, so the training fits your team’s calendar and workload."),
        ("How much does the leadership training cost?", "It depends on the format, the number of participants and how much customisation you need. After a short conversation about your goals, we send a tailored proposal."),
        ("Do you provide post-training support?", "Follow-up options, such as further sessions or a longer programme, are discussed when you enquire, so the plan fits what your leaders need after the course.")]
assert len(FAQS) == 10
def faq(n, q, a):
    return (f'<details class="ml-faq" name="ml-faq"><summary><span class="ml-faq__q">{q}</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></summary>'
            f'<div class="ml-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Frequently asked questions", f"FAQs About Leadership Training in {COUNTRY}", "Find quick answers to common questions about our training programmes, delivery, customisation and more.")
    + '<div class="ml-faqs">' + "".join('<div class="ml-faqcol">' + "".join(faq(n, q, a) for n, (q, a) in enumerate(FAQS[k:k + 5], k + 1)) + "</div>" for k in (0, 5)) + "</div>"
    + band("chat", "Ask Us Anything", "Can’t find the answer you’re looking for? Our team is happy to help with course details, customisation, scheduling or any other question.",
           "Contact Our Team", CONTACT, light=True), "o")

# ================================================================ §21 CTA (T7 1040–1320: a full-width deep teal band (never a card) over the Bangkok river at dusk, centred
# serif H2, a line, 3 points with dividers (no invented counts), gold + white-outline buttons, the 4 service points on its foot)
cpts = [("cap", f"{N} Leadership Courses"), ("column-chart", "Practical, Business-Focused Programmes"), ("people", "Delivered by Experienced Facilitators")]
svc = [("clock", "Fast Response"), ("compass", "Tailored Recommendations"), ("monitor", "Flexible Delivery"), ("headset", "End-to-End Support")]
H.append(f'''<section id="ml-cta" class="ml-cta"><div class="ml-cta__ph" data-img="IMG-04">{pic("IMG-04", "ml-cta__img")}</div>{LAT.replace("ml-lat", "ml-lat ml-cta__lat")}
<div class="ml-wrap ml-cta__in"><p class="ml-eye ml-eye--c">Your next step</p>
<h2 class="ml-h2">Ready to Build Stronger Leaders in {COUNTRY}?</h2>
<p class="ml-cta__p">Equip your people with practical leadership skills and the confidence to lead in {COUNTRY}’s business environment.</p>
<ul class="ml-cpts">{"".join(f'<li>{I(i, "cream", 34, "#0A3F43")}<b>{h}</b></li>' for i, h in cpts)}</ul>
<div class="ml-btns">{ext(CONTACT, "Enquire About a Programme" + L("arrow", 18), "ml-btn")}{ext(HUB, "Explore Corporate Training Courses" + L("arrow", 18), "ml-btn ml-btn--w")}</div></div>
<div class="ml-cta__foot"><div class="ml-wrap"><ul class="ml-svc">{"".join(f'<li>{I(i, "cream", 32, "#052F33")}<b>{h}</b></li>' for i, h in svc)}</ul></div></div></section>''')
ORDER = [re.search(r'id="ml-(\w+)"', h).group(1) for h in H]
assert ORDER == ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
                 "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"], ORDER

# ================================================================ §22 the global KTI footer (checklist row 22; Q12): the site's footer is one © line, so the page carries
# the global footer (kti_starter.site_footer) and hides the site's line (#colophon) on this page only. Course categories → the hub 72's tabs
# (footer.md column 3; no Soft Skills tab: Career Skill, the nearest, as Malaysia)
FCATS = [("Leadership Training", "2626"), ("Communication Skills", "2622"), ("Customer Service", "2624"), ("Soft Skills", "2621"),
         ("Problem Solving", "26211"), ("Teamwork and Collaboration", "26214"), ("Personal Development", "26210"), ("Conflict Resolution", "2623")]
FOOT = ks.site_footer("ml", S, [(n, f"{HUB}#elementor-tab-title-{k}") for n, k in FCATS])

# ================================================================ CSS (one literal: kti_mother reads NG for the domain's corporate mother page)
NG = r"""
.ml-page{--dt:#044448;--dt2:#0A515D;--mt:#1A5C5D;--gd:#B47C0D;--gd2:#9A6907;--gl:#CE8C0B;--pt:#E1ECEA;--cr:#FAF2E4;--off:#F9FAF8;--ink:#0D1C36;--txt:#394556;--mut:#556170;--line:#DDE5E3;--grn:#087035;--sand:#E0CB9C;
 --sf:'Source Serif 4',Georgia,serif;background:var(--off);color:var(--txt);font-family:'Inter',system-ui,sans-serif}
.elementor-widget-html:has(.ml-page){width:100%}
body:has(.ml-page) #colophon{display:none!important}
.ml-page .t-teal{--c:#087035;--t:#E1ECEA;--b:#C8DBD7}.ml-page .t-cream{--c:#B47C0D;--t:#FAF2E4;--b:#EBDDBF}.ml-page .t-deep{--c:#044448;--t:#DCE9E8;--b:#BCD3D1}
.ml-page .ml-section{padding:76px 0;scroll-margin-top:80px}
.ml-page .ml-bg-w{background:#fff}.ml-page .ml-bg-o{background:var(--off)}.ml-page .ml-bg-m{background:#F1F6F5}.ml-page .ml-bg-c{background:#FCF8F0}
.ml-page .ml-wrap{max-width:1240px;margin:0 auto;padding:0 32px}
.ml-page li,.ml-page .ml-card{min-width:0}
.ml-page p{color:var(--txt)}
.ml-page .ml-ico{flex:none}
/* type */
.ml-page h1.ml-h1{font-family:var(--sf)!important;font-weight:700!important;font-size:clamp(38px,4.3cqi,60px)!important;line-height:1.06!important;letter-spacing:-.01em;color:var(--ink)!important;margin:0 0 18px!important;padding-left:24px;border-left:5px solid var(--gd)}
.ml-page h2.ml-h2{font-family:var(--sf)!important;font-weight:700!important;font-size:clamp(28px,2.9cqi,40px)!important;line-height:1.14!important;letter-spacing:-.01em;color:var(--ink)!important;margin:0 0 12px!important;text-transform:none!important}
.ml-page h3{font-family:'Inter',system-ui,sans-serif!important;font-weight:700!important;font-size:17.5px!important;line-height:1.3!important;color:var(--ink)!important;margin:0!important;text-transform:none!important}
.ml-page .ml-eye{margin:0 0 10px;font-size:12.5px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--mt)}
.ml-page .ml-lead{margin:0;font-size:17px;line-height:1.6;color:var(--mut);max-width:72ch}
.ml-page .ml-head{position:relative;max-width:900px;margin:0 0 36px;padding-left:24px;border-left:3px solid var(--gd)}
.ml-page .ml-head--w .ml-eye{color:#E8D6A8}.ml-page .ml-head--w h2.ml-h2{color:#fff!important}.ml-page .ml-head--w .ml-lead{color:rgba(255,255,255,.88)}
.ml-page .ml-head--split{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:16px 48px;align-items:end;max-width:none}
.ml-page .ml-head--split h2.ml-h2{margin:0!important}
.ml-page .ml-head--split .ml-lead{font-size:16.5px;padding-bottom:6px}
.ml-page .ml-subh{font-family:var(--sf)!important;font-size:24px!important;margin:40px 0 18px!important}
/* buttons */
.ml-page .ml-btns{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
.ml-page .ml-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:13px 26px;border-radius:8px;background:linear-gradient(180deg,#C08714,var(--gd));color:#fff!important;font-weight:700;font-size:16px;line-height:1.2;border:2px solid transparent;box-shadow:0 10px 20px -12px rgba(154,105,7,.8);transition:transform .2s ease,background .2s ease,box-shadow .2s ease}
.ml-page .ml-btn:hover{background:var(--gd2);transform:translateY(-2px);box-shadow:0 14px 24px -12px rgba(154,105,7,.9)}
.ml-page .ml-btn--line{background:#fff;color:var(--dt)!important;border-color:var(--dt);box-shadow:none}
.ml-page .ml-btn--line:hover{background:var(--dt);color:#fff!important}
.ml-page .ml-btn--d{background:var(--dt);box-shadow:0 10px 20px -12px rgba(4,68,72,.8)}
.ml-page .ml-btn--d:hover{background:var(--dt2)}
.ml-page .ml-btn--w{background:transparent;color:#fff!important;border-color:rgba(255,255,255,.9);box-shadow:none}
.ml-page .ml-btn--w:hover{background:#fff;color:var(--dt)!important}
.ml-page .ml-btn--s{min-height:46px;padding:10px 18px;font-size:15px;width:100%}
.ml-page .ml-link{display:inline-flex;align-items:center;gap:8px;color:var(--dt);font-weight:700;font-size:16.5px;border-bottom:2px solid var(--gl);padding-bottom:2px}
.ml-page .ml-link:hover{color:var(--gd2)}
.ml-page .ml-more{margin:28px 0 0;text-align:center}
.ml-page .ml-more .ml-link{display:inline;line-height:1.5}.ml-page .ml-more .ml-nw{white-space:nowrap}.ml-page .ml-more .ml-link svg{display:inline-block;vertical-align:-3px;margin-left:8px}
.ml-page .ml-centre{display:flex;justify-content:center;margin-top:34px}
/* chips, pills */
.ml-page .ml-pill{display:inline-block;padding:3px 11px;border-radius:999px;background:#fff;color:color-mix(in srgb,var(--c) 80%,#000);border:1px solid var(--b);font-size:12px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;line-height:1.5}
.ml-page .ml-chip{display:inline-flex;align-items:center;gap:6px;padding:3px 10px;border-radius:6px;background:var(--t);color:color-mix(in srgb,var(--c) 80%,#000);font-size:13px;font-weight:700;line-height:1.35;white-space:nowrap}
.ml-page .ml-chip svg{flex:none}
.ml-page .ml-sq{flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:10px;background:var(--t,#E1ECEA)}
/* cards and grids */
.ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-g5,.ml-page .ml-g6{display:grid;gap:20px}
.ml-page .ml-g3{grid-template-columns:repeat(3,minmax(0,1fr))}.ml-page .ml-g4{grid-template-columns:repeat(4,minmax(0,1fr))}
.ml-page .ml-g5{grid-template-columns:repeat(5,minmax(0,1fr));gap:18px}.ml-page .ml-g6{grid-template-columns:repeat(6,minmax(0,1fr));gap:16px}
.ml-page .ml-g3>li,.ml-page .ml-g4>li,.ml-page .ml-g5>li,.ml-page .ml-g6>li{display:flex}
.ml-page .ml-g3>li>a{display:flex;width:100%}
.ml-page .ml-card{width:100%;background:var(--t);border:1px solid var(--b);border-radius:12px;padding:22px;box-shadow:0 1px 2px rgba(13,28,54,.04),0 12px 26px -20px rgba(13,28,54,.3);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-card:hover{transform:translateY(-3px);box-shadow:0 18px 30px -18px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-card p{margin:0;font-size:15px;line-height:1.55}
/* the gold Thai lattice (decorative, behind content, U24) */
.ml-page .ml-lat{position:absolute;display:block;pointer-events:none;background-color:var(--dt);
 background-image:repeating-linear-gradient(45deg,rgba(206,140,11,.75) 0 1.6px,transparent 1.6px 17px),repeating-linear-gradient(-45deg,rgba(206,140,11,.75) 0 1.6px,transparent 1.6px 17px),radial-gradient(circle at 50% 50%,rgba(224,203,156,.55) 0 3px,transparent 3.5px);
 background-size:auto,auto,24px 24px}
/* card band (D8): deep teal, gold icon, divider, white serif title, gold button right, no photo */
.ml-page .ml-band{display:flex;align-items:center;gap:22px;margin-top:34px;padding:22px 28px;border-radius:14px;background:linear-gradient(100deg,#033A3E 0,var(--dt) 55%,#0A515D 100%);box-shadow:0 18px 36px -24px rgba(4,68,72,.7)}
.ml-page .ml-band__ic{flex:none;display:grid;place-items:center;padding-right:22px;border-right:2px solid rgba(206,140,11,.7)}
.ml-page .ml-band__t{flex:1;display:flex;flex-direction:column;gap:3px;min-width:0}
.ml-page .ml-band__t b{font-family:var(--sf);font-weight:700;font-size:23px;line-height:1.2;color:#fff}
.ml-page .ml-band__t span{font-size:15.5px;line-height:1.5;color:rgba(255,255,255,.86)}
.ml-page .ml-band .ml-btn{flex:none}
.ml-page .ml-band--l{background:linear-gradient(100deg,#E1ECEA,#EAF2F0);border:1px solid #C8DBD7;box-shadow:none}
.ml-page .ml-band--l .ml-band__t b{color:var(--ink)}.ml-page .ml-band--l .ml-band__t span{color:var(--txt)}
/* icon banner (in place of a mock-up card photo) */
.ml-page .ml-ban{position:relative;display:grid;place-items:center;overflow:hidden;background:radial-gradient(circle at 86% -12%,color-mix(in srgb,var(--c) 20%,transparent) 0 52px,transparent 53px),radial-gradient(circle at 12% 118%,color-mix(in srgb,var(--c) 13%,transparent) 0 44px,transparent 45px),var(--t)}
.ml-page .ml-ban svg{position:relative;transition:transform .3s ease}
/* §1 hero */
.ml-page .ml-hero{position:relative;overflow:hidden;background:linear-gradient(90deg,#FBFAF6 0,var(--off) 60%);padding:66px 0 34px;scroll-margin-top:80px}
.ml-page .ml-hero__ph{position:absolute;top:0;right:0;width:57%;height:calc(100% - 96px)}
.ml-page .ml-hero__ph picture,.ml-page .ml-hero__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 30%);mask-image:linear-gradient(90deg,transparent 0,#000 30%)}
.ml-page .ml-hero__lat{top:0;right:0;width:64px;height:calc(100% - 96px);border-left:3px solid var(--gl)}
.ml-page .ml-hero__in{position:relative;z-index:1}
.ml-page .ml-hero__copy{max-width:min(620px,48cqi)}
.ml-page .ml-hero__sub{margin:0 0 12px;font-size:19px;line-height:1.5;color:var(--ink);font-weight:500}
.ml-page .ml-hero__p{margin:0;font-size:16.5px;line-height:1.6;color:var(--mut)}
.ml-page .ml-hfacts{position:relative;z-index:2;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:56px;padding:18px 8px;border:1px solid #CFE0DC;border-radius:14px;background:rgba(232,240,238,.96);box-shadow:0 18px 40px -28px rgba(4,68,72,.5);backdrop-filter:blur(4px)}
.ml-page .ml-hfacts li{display:flex;align-items:center;gap:14px;padding:4px 22px}
.ml-page .ml-hfacts li+li{border-left:1px solid #BFD3CF}
.ml-page .ml-hfacts b{display:block;font-family:var(--sf);font-size:20px;font-weight:700;color:var(--ink);line-height:1.2}
.ml-page .ml-hfacts small{display:block;font-size:14.5px;color:var(--txt);line-height:1.35}
/* §2 what */
.ml-page .ml-what__p{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 40px;margin:-14px 0 30px;padding-left:27px}
.ml-page .ml-what__p p{margin:0;font-size:16px;line-height:1.6}
.ml-page .ml-cap__h{display:flex;align-items:center;gap:14px;margin-bottom:12px}
.ml-page .ml-caps>li{display:grid;grid-row:span 2;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-fact{display:flex;align-items:center;gap:16px;padding:16px 20px}
.ml-page .ml-fact span{min-width:0;display:flex;flex-direction:column}
.ml-page .ml-fact b{font-size:15.5px;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-fact small{font-size:14.5px;color:var(--txt);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* §3 problems: the deep teal head, the white panel */
.ml-page .ml-tealtop{background:linear-gradient(180deg,#033A3E 0,var(--dt) 230px,#0A515D 330px,var(--off) 330px)}
.ml-page .ml-panelw{padding:22px;border-radius:16px;background:#fff;box-shadow:0 24px 50px -30px rgba(13,28,54,.45)}
.ml-page .ml-probs>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;width:100%;border-radius:12px;background:var(--t);border:1px solid var(--b);overflow:hidden;transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-probs>li:hover{transform:translateY(-3px);box-shadow:0 16px 28px -18px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-prob__top{display:flex;gap:14px;align-items:flex-start;padding:20px 22px 0}
.ml-page .ml-prob__top>span{display:flex;flex-direction:column;align-items:flex-start;gap:8px}
.ml-page .ml-prob>p{margin:8px 0 16px;padding:0 22px 0 80px;font-size:15px;line-height:1.5;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-prob__c{display:flex;align-items:center;gap:12px;padding:12px 22px;border-top:1px solid var(--b);background:rgba(255,255,255,.6);color:inherit;transition:background-color .2s ease}
.ml-page .ml-prob__c:hover{background:#fff}
.ml-page .ml-prob__l{flex:1;min-width:0;display:flex;flex-direction:column}
.ml-page .ml-prob__l small{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.ml-page .ml-prob__l b{font-size:15px;color:var(--dt);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-prob__go{flex:none;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:#fff;color:var(--c);border:1px solid var(--b);transition:background-color .2s ease,color .2s ease}
.ml-page .ml-prob__c:hover .ml-prob__go{background:var(--c);color:#fff}
/* §4 featured: the teal head band; cards with the icon banner right */
.ml-page .ml-hband{position:relative;display:flex;align-items:center;justify-content:space-between;gap:24px;margin:0 0 28px;padding:28px 32px;border-radius:14px;overflow:hidden;background:linear-gradient(100deg,#033A3E 0,var(--dt) 60%,#0A515D 100%)}
.ml-page .ml-hband .ml-head{margin:0}
.ml-page .ml-hband .ml-btn{flex:none}
.ml-page a.ml-fc{display:grid;grid-template-columns:minmax(0,1fr) 34%;width:100%;border-radius:12px;background:var(--t);border:1px solid var(--b);overflow:hidden;color:inherit;transition:transform .25s ease,box-shadow .25s ease}
.ml-page a.ml-fc:hover{transform:translateY(-3px);box-shadow:0 18px 30px -18px color-mix(in srgb,var(--c) 60%,transparent)}
.ml-page a.ml-fc:hover .ml-ban svg{transform:translateY(-3px) scale(1.05)}
.ml-page .ml-fc__b{display:flex;flex-direction:column;gap:8px;padding:20px 18px 18px 22px}
.ml-page .ml-fc__b>b{min-height:2.56em;font-size:17.5px;font-weight:700;line-height:1.28;color:var(--ink)}
.ml-page .ml-fc__b>small{font-size:14.5px;line-height:1.5;color:var(--txt);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-fc__f{display:flex;flex-direction:column;gap:10px;margin-top:auto;padding-top:12px;border-top:1px solid var(--b)}
.ml-page .ml-meta{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;font-size:13.5px;color:var(--txt)}
.ml-page .ml-meta>span:first-child{display:inline-flex;align-items:center;gap:6px}
.ml-page .ml-go{display:inline-flex;align-items:center;gap:6px;color:var(--dt);font-weight:700;font-size:14.5px}
.ml-page .ml-fc .ml-ban{border-left:1px solid var(--b)}
.ml-page .ml-feats .ml-chip{background:#fff}
/* §5 catalogue (Columbia's directory) */
.ml-page .ml-acc{display:flex;flex-direction:column;gap:12px}
.ml-page .ml-area{background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 2px 6px rgba(13,28,54,.05);overflow:hidden}
.ml-page .ml-area__h{margin:0!important;font-size:inherit!important}
.ml-page .ml-area__bar{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:16px;width:100%;padding:16px 22px;min-height:72px;cursor:pointer;transition:background-color .2s ease}
.ml-page .ml-area__bar:hover{background:#F6F9F8}
.ml-page .ml-area__bar:focus-visible{outline:3px solid var(--gl);outline-offset:-3px;border-radius:12px}
.ml-page .ml-area__ic{flex:none;display:grid;place-items:center;width:50px;height:50px;border-radius:10px;background:var(--t)}
.ml-page .ml-area__n{flex:1;min-width:0;display:grid;grid-template-columns:minmax(0,auto) minmax(0,1fr);align-items:center;column-gap:18px;font-family:var(--sf);font-weight:700;font-size:20px;color:var(--ink);line-height:1.25}
.ml-page .ml-area__n small{padding-left:18px;border-left:1px solid var(--line);font-family:'Inter',system-ui,sans-serif;font-weight:400;font-size:14.5px;color:var(--mut)}
.ml-page .ml-count{flex:none;padding:5px 13px;border-radius:999px;background:var(--t);color:color-mix(in srgb,var(--c) 80%,#000);font-weight:700;font-size:13.5px}
.ml-page .ml-chev{flex:none;display:inline-flex;color:var(--ink);transition:transform .25s ease}
.ml-page .ml-area.is-open{border-color:#9FC2BC}
.ml-page .ml-area.is-open .ml-area__bar{background:var(--dt)}
.ml-page .ml-area.is-open .ml-area__n,.ml-page .ml-area.is-open .ml-chev{color:#fff}
.ml-page .ml-area.is-open .ml-area__n small{color:rgba(255,255,255,.85);border-left-color:rgba(255,255,255,.3)}
.ml-page .ml-area.is-open .ml-count{background:var(--gd);color:#fff}
.ml-page .ml-area.is-open .ml-chev{transform:rotate(180deg)}
.ml-page .ml-area__p{padding:20px 22px 22px;background:#F6F9F8}
.ml-page .ml-ccs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.ml-page .ml-ccs>li{display:flex}
.ml-page .ml-cc{display:flex;flex-direction:column;gap:8px;width:100%;padding:0 18px;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden;color:inherit;transition:transform .2s ease,box-shadow .2s ease}
.ml-page .ml-cc:hover{transform:translateY(-2px);box-shadow:0 12px 22px -14px rgba(4,68,72,.45)}
.ml-page .ml-cc__ban{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 -18px 4px;padding:14px 18px;min-height:64px;background:radial-gradient(circle at 88% -20%,color-mix(in srgb,var(--c) 22%,transparent) 0 46px,transparent 47px),radial-gradient(circle at 70% 130%,color-mix(in srgb,var(--c) 14%,transparent) 0 34px,transparent 35px),var(--t)}
.ml-page .ml-cc__ban .ml-chip{background:#fff;font-size:12.5px;padding:3px 9px}
.ml-page .ml-cc b{font-size:16px;font-weight:700;line-height:1.3;color:var(--ink)}
.ml-page .ml-cc small{flex:1;font-size:14px;line-height:1.45;color:var(--mut);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-cc__go{display:flex;align-items:center;justify-content:space-between;margin:4px -18px 0;padding:11px 18px;border-top:1px solid var(--line);color:var(--dt);font-weight:700;font-size:14px;transition:background-color .2s ease}
.ml-page .ml-cc:hover .ml-cc__go{background:#F1F6F5}
/* §6 pathways */
.ml-page .ml-paths>li{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;width:100%;padding:22px;border-radius:12px;background:var(--t);border:1px solid var(--b)}
.ml-page .ml-path__top{display:flex;align-items:center;gap:14px}
.ml-page .ml-path__top small{display:block;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:color-mix(in srgb,var(--c) 85%,#000)}
.ml-page .ml-path__top h3{font-family:var(--sf)!important;font-size:20px!important}
.ml-page .ml-path>p{margin:14px 0;font-size:15px;line-height:1.55;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-path ol{display:flex;flex-direction:column;margin-bottom:18px}
.ml-page .ml-path ol li{display:flex;align-items:center;gap:12px;min-height:50px;border-top:1px solid var(--b)}
.ml-page .ml-num{flex:none;display:inline-grid;place-items:center;width:26px;height:26px;border-radius:50%;background:#fff;border:1px solid var(--b);color:color-mix(in srgb,var(--c) 80%,#000);font-weight:700;font-size:13px}
.ml-page .ml-path__c{flex:1;min-width:0;display:flex;align-items:center;justify-content:space-between;gap:8px;color:var(--ink);font-weight:600;font-size:14.5px;line-height:1.35}
.ml-page .ml-path__c svg{flex:none;color:var(--c);transition:transform .2s ease}
.ml-page .ml-path__c:hover{color:var(--dt)}.ml-page .ml-path__c:hover svg{transform:translateX(3px)}
.ml-page .ml-path__t{align-self:start;margin-bottom:18px;gap:0}
.ml-page .ml-path__t li{min-height:50px;align-items:center;border-top:1px solid var(--b);font-size:14.5px}
.ml-page .ml-path .ml-btn{align-self:end}
.ml-page .ml-legend{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px 26px;margin:26px 0 0;font-size:14.5px;color:var(--txt)}
.ml-page .ml-legend b{color:var(--ink)}
.ml-page .ml-legend span{display:inline-flex;align-items:center;gap:8px}
/* §7 compare */
.ml-page .ml-cmp{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 6px rgba(13,28,54,.05);overflow:hidden}
.ml-page .ml-cmp table{width:100%;border-collapse:collapse;margin:0;table-layout:fixed}
.ml-page .ml-cmp th,.ml-page .ml-cmp td{padding:15px 18px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.45;color:var(--txt);background:transparent}
.ml-page .ml-cmp thead th{background:#E1ECEA;color:var(--ink);font-weight:700;font-size:15px}
.ml-page .ml-cmp thead th:first-child{width:27%}.ml-page .ml-cmp thead th:nth-child(2){width:13%}
.ml-page .ml-cmp tbody tr:last-child th,.ml-page .ml-cmp tbody tr:last-child td{border-bottom:0}
.ml-page .ml-cmp tbody tr:hover th,.ml-page .ml-cmp tbody tr:hover td{background:#F6F9F8}
.ml-page .ml-cmp__c{display:flex;align-items:center;gap:12px;color:var(--ink);font-weight:700;font-size:15.5px;line-height:1.3}
.ml-page .ml-cmp__c .ml-sq{width:38px;height:38px;border-radius:9px}
.ml-page .ml-cmp__c:hover span:last-child{color:var(--dt);text-decoration:underline}
.ml-page .ml-cmpcs{display:none}
.ml-page .ml-note{display:flex;align-items:center;justify-content:center;gap:8px;margin:18px 0 0;font-size:15px;color:var(--mut)}
.ml-page .ml-note svg{color:var(--grn)}
/* §8 journey */
.ml-page .ml-jsteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:30px}
.ml-page .ml-jsteps li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding:24px 16px;border-radius:12px;background:var(--t);border:1px solid var(--b)}
.ml-page .ml-jsteps li+li::before{content:"";position:absolute;left:-20px;top:50%;width:9px;height:9px;border-top:2.5px solid var(--grn);border-right:2.5px solid var(--grn);transform:translateY(-50%) rotate(45deg)}
.ml-page .ml-jsteps h3{font-family:var(--sf)!important;font-size:19px!important}
.ml-page .ml-jsteps p{margin:0;font-size:14.5px;line-height:1.5}
.ml-page .ml-outs{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,2.6fr);margin-top:30px;border-radius:14px;overflow:hidden;background:#fff;border:1px solid var(--line);box-shadow:0 2px 6px rgba(13,28,54,.05)}
.ml-page .ml-outs__h{display:flex;align-items:center;gap:16px;margin:0;padding:24px 26px;background:linear-gradient(135deg,#C08714,var(--gd))}
.ml-page .ml-outs__h b{display:block;font-family:var(--sf);font-weight:700;font-size:26px;line-height:1.1;color:#fff}
.ml-page .ml-outs__h small{display:block;margin-top:4px;font-size:13.5px;color:rgba(255,255,255,.9)}
.ml-page .ml-outs .ml-ticks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 30px;align-content:center;padding:22px 28px}
.ml-page .ml-ticks{display:flex;flex-direction:column;gap:10px}
.ml-page .ml-ticks li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.45;color:var(--ink)}
.ml-page .ml-ticks svg{flex:none;margin-top:2px;color:var(--c,var(--grn))}
.ml-page .ml-ticks--box svg{width:20px;height:20px;padding:3px;margin-top:0;border-radius:5px;background:var(--grn);color:#fff;box-sizing:border-box}
/* §9 skills */
.ml-page .ml-skill{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;width:100%;padding:22px 14px;border-radius:12px;background:var(--t);border:1px solid var(--b);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-skill:hover{transform:translateY(-3px);box-shadow:0 16px 28px -18px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-skill h3{font-family:var(--sf)!important;font-size:18px!important;min-height:2.6em;display:flex;align-items:center}
.ml-page .ml-skill .ml-chip{background:#fff}
.ml-page .ml-skill p{margin:0;font-size:14.5px;line-height:1.5}
/* §10 applications: copy left, the photo right with the lattice edge */
.ml-page .ml-apps-s{padding-top:0}
.ml-page .ml-appsh{position:relative;min-height:300px;padding:64px 0 40px;margin-bottom:28px;overflow:hidden}
.ml-page .ml-appsh__ph{position:absolute;top:0;right:0;bottom:0;width:50%}
.ml-page .ml-appsh__ph picture,.ml-page .ml-appsh__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 32%);mask-image:linear-gradient(90deg,transparent 0,#000 32%)}
.ml-page .ml-appsh__lat{top:0;right:0;bottom:0;width:56px;border-left:3px solid var(--gl)}
.ml-page .ml-appsh__copy{position:relative;z-index:1;max-width:min(600px,50cqi)}
.ml-page .ml-appsh__copy .ml-head{margin:0}
.ml-page .ml-apps>li{display:grid;grid-row:span 2;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-app__h{display:flex;align-items:center;gap:14px;margin-bottom:14px}
.ml-page .ml-app .ml-ticks{padding-top:14px;border-top:1px dashed var(--b)}
.ml-page .ml-app .ml-ticks li{font-size:14.5px}
.ml-page .ml-app .ml-ticks span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* §11 in Thailand: the deep teal head band with the photo right and the lattice corner */
.ml-page .ml-local{padding-top:0}
.ml-page .ml-lband{position:relative;overflow:hidden;margin-bottom:28px;padding:64px 0 60px;background:linear-gradient(100deg,#033A3E 0,var(--dt) 45%,#0A515D 100%)}
.ml-page .ml-lband__ph{position:absolute;top:0;right:0;bottom:0;width:56%}
.ml-page .ml-lband__ph picture,.ml-page .ml-lband__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 40%);mask-image:linear-gradient(90deg,transparent 0,#000 40%)}
.ml-page .ml-lband__lat{left:0;bottom:0;width:150px;height:150px;clip-path:polygon(0 0,0 100%,100% 100%);opacity:.9}
.ml-page .ml-lband__copy{position:relative;z-index:1;max-width:min(620px,50cqi)}
.ml-page .ml-lband__copy .ml-head{margin:0}
.ml-page .ml-locs>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-loc h3{margin:14px 0 6px!important}
.ml-page .ml-tiles{margin-top:20px}
.ml-page .ml-tile{display:flex;align-items:center;gap:16px;width:100%;padding:18px 20px;border-radius:12px;background:var(--t);border:1px solid var(--b)}
.ml-page .ml-tile span{display:flex;flex-direction:column;min-width:0}
.ml-page .ml-tile b{font-family:var(--sf);font-weight:700;font-size:36px;line-height:1.05;color:color-mix(in srgb,var(--c) 85%,#000)}
.ml-page .ml-tile b.ml-tile--w{font-size:22px;line-height:1.2;white-space:nowrap}
.ml-page .ml-tile small{font-size:14.5px;color:var(--txt)}
/* §12 delivery: the vertical timeline left, "What You Can Expect" right */
.ml-page .ml-dgrid{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:28px;align-items:start}
.ml-page .ml-dsteps{display:flex;flex-direction:column;gap:14px}
.ml-page .ml-dsteps li{position:relative;display:flex;align-items:center;gap:18px;padding:16px 20px;border-radius:12px;background:var(--t);border:1px solid var(--b)}
.ml-page .ml-dsteps li+li::before{content:"";position:absolute;left:44px;top:-12px;width:8px;height:8px;border-right:2.5px solid var(--grn);border-bottom:2.5px solid var(--grn);transform:rotate(45deg)}
.ml-page .ml-ds__ic{flex:none;display:grid;place-items:center;width:52px;height:52px;border-radius:12px;background:#fff;border:1px solid var(--b)}
.ml-page .ml-dsteps h3{font-family:var(--sf)!important;font-size:19px!important}
.ml-page .ml-dsteps p{margin:2px 0 0;font-size:15px;line-height:1.5}
.ml-page .ml-expect{padding:24px 26px;border-radius:14px;background:#F1F6F5;border:1px solid #C8DBD7}
.ml-page .ml-expect__h{margin:0 0 16px;font-family:var(--sf);font-weight:700;font-size:23px;color:var(--ink)}
.ml-page .ml-expect .ml-ticks{gap:14px}
.ml-page .ml-expect .ml-ticks b{color:var(--ink)}
/* §13 formats */
.ml-page .ml-fmt{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 6px rgba(13,28,54,.05);overflow:hidden}
.ml-page .ml-fmt table{width:100%;border-collapse:collapse;margin:0}
.ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:14px 18px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.4;color:var(--txt);background:transparent}
.ml-page .ml-fmt thead th{background:linear-gradient(180deg,#C08714,var(--gd));color:#fff;font-weight:700;font-size:15px}
.ml-page .ml-fmt thead th+th{border-left:1px solid rgba(255,255,255,.25)}
.ml-page .ml-fmt tbody th{color:var(--ink);font-weight:700;font-size:15.5px;white-space:nowrap}
.ml-page .ml-fmt__n{display:flex;align-items:center;gap:12px}
.ml-page .ml-fmt tbody tr:last-child th,.ml-page .ml-fmt tbody tr:last-child td{border-bottom:0}
.ml-page .ml-fmt tbody tr:hover th,.ml-page .ml-fmt tbody tr:hover td{background:#FCF8F0}
.ml-page .ml-fmt td:nth-child(2){white-space:nowrap;color:var(--ink);font-weight:600}
.ml-page .ml-dl{display:flex;flex-wrap:wrap;gap:4px}
.ml-page .ml-dl span{padding:2px 9px;border-radius:999px;background:#E1ECEA;color:var(--dt);font-weight:600;font-size:12.5px}
/* §14 standard vs customised */
.ml-page .ml-std{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.ml-page .ml-list{padding:26px 28px;border-radius:14px;background:var(--t);border:1px solid var(--b)}
.ml-page .ml-list__h{display:flex;align-items:center;gap:20px;margin-bottom:18px}
.ml-page .ml-list__h>span{padding-left:20px;border-left:2px solid color-mix(in srgb,var(--c) 45%,#fff)}
.ml-page .ml-list__h b{display:block;font-family:var(--sf);font-weight:700;font-size:25px;line-height:1.15;color:var(--ink)}
.ml-page .ml-list__h small{display:block;margin-top:6px;font-size:15px;line-height:1.5;color:var(--txt)}
.ml-page .ml-list .ml-ticks{padding-left:4px}
.ml-page .ml-list .ml-ticks span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-five{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:22px;padding:18px 8px;border-radius:14px;background:#F3F7F6;border:1px solid var(--line)}
.ml-page .ml-five li{display:flex;align-items:center;gap:12px;padding:4px 18px}
.ml-page .ml-five li+li{border-left:1px solid #CFDDDA}
.ml-page .ml-five span{display:flex;flex-direction:column;min-width:0}
.ml-page .ml-five b{font-size:15.5px;color:var(--ink)}
.ml-page .ml-five small{font-size:13.5px;line-height:1.4;color:var(--mut)}
/* §15 facilitators */
.ml-page .ml-fac{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding:26px 24px}
.ml-page .ml-fac h3{font-family:var(--sf)!important;font-size:20px!important}
.ml-page .ml-fac p{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;max-width:36ch}
.ml-page .ml-strip{display:flex;align-items:center;gap:20px;margin:24px 0 0;padding:16px 26px;border-radius:12px;background:linear-gradient(100deg,#E1ECEA,#EAF2F0 70%,#DCEAE6);border:1px solid #C8DBD7}
.ml-page .ml-strip .ml-ico{padding-right:20px;border-right:2px solid var(--gl);box-sizing:content-box}
.ml-page .ml-strip span{font-family:var(--sf);font-style:italic;font-weight:600;font-size:21px;line-height:1.35;color:var(--ink)}
/* §16 testimonials */
.ml-page .ml-quote{display:flex;flex-direction:column;width:100%;padding:26px 28px;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:0 12px 28px -22px rgba(13,28,54,.4)}
.ml-page .ml-qm{font-family:var(--sf);font-weight:700;font-size:64px;line-height:.8;height:36px;color:var(--gd)}
.ml-page .ml-quote blockquote{flex:1}
.ml-page .ml-quote blockquote p{margin:0;font-style:italic;font-size:16.5px;line-height:1.6;color:var(--ink)}
.ml-page .ml-quote__by{display:flex;align-items:center;gap:14px;margin:20px 0 0;padding-top:16px;border-top:1px solid var(--line)}
.ml-page .ml-quote__by img{width:64px;height:64px;object-fit:contain;border-radius:50%;background:#fff;border:1px solid var(--line);padding:6px}
.ml-page .ml-quote__by b{font-size:16px;color:var(--ink);line-height:1.3}
/* §17 practice */
.ml-page .ml-case{display:flex;flex-direction:column;width:100%;border-radius:14px;background:#fff;border:1px solid var(--line);overflow:hidden;box-shadow:0 2px 6px rgba(13,28,54,.05);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-case:hover{transform:translateY(-3px);box-shadow:0 18px 30px -18px rgba(13,28,54,.3)}
.ml-page .ml-case .ml-ban{height:150px;gap:6px;align-content:center}
.ml-page .ml-case .ml-ban small{position:relative;padding:3px 12px;border-radius:999px;background:#fff;border:1px solid var(--b);font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:color-mix(in srgb,var(--c) 80%,#000)}
.ml-page .ml-case__b{flex:1;padding:20px 22px 22px}
.ml-page .ml-case h3{font-size:18px!important;min-height:2.6em;margin:0 0 12px!important}
.ml-page .ml-case dl{margin:0;display:flex;flex-direction:column;gap:9px}
.ml-page .ml-case dl div{display:grid;grid-template-columns:92px minmax(0,1fr);gap:8px;padding-top:9px;border-top:1px solid var(--line)}
.ml-page .ml-case dt{font-weight:700;color:var(--ink);font-size:14px}
.ml-page .ml-case dd{margin:0;font-size:14.5px;line-height:1.45;color:var(--txt)}
/* §18 insights */
.ml-page .ml-insc{display:flex;flex-direction:column;width:100%;border-radius:12px;background:#fff;border:1px solid var(--line);overflow:hidden;box-shadow:0 2px 6px rgba(13,28,54,.05)}
.ml-page .ml-insc .ml-ban{height:110px}
.ml-page .ml-insc>div{display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:16px 18px 20px}
.ml-page .ml-insc .ml-pill{background:var(--c);border-color:var(--c);color:#fff;text-transform:none;letter-spacing:0;font-size:12.5px;white-space:nowrap}
.ml-page .ml-insc h3{font-size:16.5px!important;min-height:2.6em}
.ml-page .ml-insc p{margin:0;font-size:14.5px;line-height:1.5;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
/* §19 related */
.ml-page a.ml-rel{display:flex;flex-direction:column;width:100%;border-radius:12px;background:#FCF8F0;border:1px solid #EBDDBF;overflow:hidden;color:inherit;box-shadow:0 2px 6px rgba(13,28,54,.05);transition:transform .25s ease,box-shadow .25s ease}
.ml-page a.ml-rel:hover{transform:translateY(-3px);box-shadow:0 18px 30px -18px rgba(154,105,7,.45)}
.ml-page a.ml-rel:hover .ml-ban svg{transform:translateY(-3px) scale(1.05)}
.ml-page .ml-rel .ml-ban{height:120px}
.ml-page .ml-rel__b{flex:1;display:flex;flex-direction:column;gap:6px;padding:18px 22px 20px}
.ml-page .ml-rel__b b{font-family:var(--sf);font-weight:700;font-size:20px;line-height:1.25;color:var(--ink)}
.ml-page .ml-rel__b small{flex:1;font-size:14.5px;line-height:1.5;color:var(--txt)}
.ml-page .ml-rel .ml-go{margin-top:6px;color:var(--gd)}
/* §20 FAQ: two columns of five */
.ml-page .ml-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 22px;align-items:start}
.ml-page .ml-faqcol{display:flex;flex-direction:column;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:0 2px 6px rgba(13,28,54,.05);overflow:hidden}
.ml-page .ml-faq{margin:0;border:0;border-top:1px solid var(--line);background:#fff;transition:background-color .2s ease}
.ml-page .ml-faq:first-child{border-top:0}
.ml-page .ml-faq[open]{background:#F6F9F8}
.ml-page .ml-faq summary{display:flex;align-items:center;gap:14px;min-height:62px;padding:12px 22px;cursor:pointer;list-style:none}
.ml-page .ml-faq summary::-webkit-details-marker{display:none}
.ml-page .ml-faq summary:focus-visible{outline:3px solid var(--gl);outline-offset:-3px}
.ml-page .ml-faq__q{flex:1;font-weight:600;font-size:16px;color:var(--ink);line-height:1.4}
.ml-page .ml-faq .ml-chev{color:var(--mt)}
.ml-page .ml-faq[open] .ml-chev{transform:rotate(180deg)}
.ml-page .ml-faq__a{padding:0 22px 18px}
.ml-page .ml-faq__a p{margin:0;font-size:15.5px;line-height:1.6;color:var(--txt)}
/* §21 CTA: full width over the Bangkok river */
.ml-page .ml-cta{position:relative;overflow:hidden;background:var(--dt);scroll-margin-top:80px}
.ml-page .ml-cta__ph{position:absolute;inset:0}
.ml-page .ml-cta__ph picture,.ml-page .ml-cta__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-cta__ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,58,62,.92) 0,rgba(4,68,72,.82) 55%,rgba(3,52,56,.94) 100%)}
.ml-page .ml-cta__lat{top:0;right:0;width:130px;height:130px;clip-path:polygon(0 0,100% 0,100% 100%);opacity:.85}
.ml-page .ml-cta__in{position:relative;z-index:1;padding:72px 32px 40px;text-align:center}
.ml-page .ml-eye--c{color:#E8D6A8}
.ml-page .ml-cta h2.ml-h2{color:#fff!important;font-size:clamp(30px,3.2cqi,44px)!important}
.ml-page .ml-cta__p{max-width:62ch;margin:0 auto;font-size:17.5px;line-height:1.6;color:rgba(255,255,255,.9)}
.ml-page .ml-cpts{display:flex;flex-wrap:wrap;justify-content:center;margin:28px 0 0}
.ml-page .ml-cpts li{display:flex;align-items:center;gap:12px;padding:4px 26px;text-align:left}
.ml-page .ml-cpts li+li{border-left:1px solid rgba(255,255,255,.3)}
.ml-page .ml-cpts b{font-size:15.5px;line-height:1.35;color:#fff;max-width:22ch}
.ml-page .ml-cta .ml-btns{justify-content:center;margin-top:30px}
.ml-page .ml-cta__foot{position:relative;z-index:1;border-top:1px solid rgba(255,255,255,.16);background:rgba(2,38,41,.55)}
.ml-page .ml-svc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));padding:16px 0}
.ml-page .ml-svc li{display:flex;align-items:center;justify-content:center;gap:12px;padding:4px 16px}
.ml-page .ml-svc li+li{border-left:1px solid rgba(255,255,255,.18)}
.ml-page .ml-svc b{font-size:15.5px;color:#fff}
/* widths */
@container (max-width:1180px){
 .ml-page .ml-g6{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-g5,.ml-page .ml-ccs{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-g4{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-hero__lat,.ml-page .ml-appsh__lat{display:none}
 .ml-page .ml-hero__ph{width:52%}
 .ml-page .ml-hfacts{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:16px}
 .ml-page .ml-hfacts li:nth-child(3){border-left:0}
 .ml-page .ml-jsteps{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:22px}
 .ml-page .ml-jsteps li:nth-child(4)::before{display:none}
 .ml-page .ml-outs{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-five{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:16px}
 .ml-page .ml-five li:nth-child(4){border-left:0}
 .ml-page .ml-area__n{display:block}
 .ml-page .ml-area__n small{display:block;padding:0;border:0;margin-top:2px}
 .ml-page .ml-fact b,.ml-page .ml-fact small,.ml-page .ml-prob__l b,.ml-page .ml-app .ml-ticks span,.ml-page .ml-list .ml-ticks span{white-space:normal;overflow:visible;text-overflow:clip}
 .ml-page .ml-fc__b>b,.ml-page .ml-case h3{min-height:0}
 .ml-page .ml-prob>p,.ml-page .ml-fc__b>small,.ml-page .ml-cc small,.ml-page .ml-fac p,.ml-page .ml-insc p,.ml-page .ml-path>p{display:block;-webkit-line-clamp:unset;overflow:visible}
}
@container (max-width:1000px){
 .ml-page .ml-g3,.ml-page .ml-cmpcs{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-head--split{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-cmp{display:none}
 .ml-page .ml-cmpcs{display:grid;gap:18px}
 .ml-page .ml-cmpc{background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
 .ml-page .ml-cmpc__h{display:flex;align-items:center;gap:12px;min-height:76px;padding:14px 18px;background:#E1ECEA;color:var(--ink);font-weight:700;font-size:16.5px}
 .ml-page .ml-cmpc dl{margin:0;padding:4px 18px 16px}
 .ml-page .ml-cmpc dl div{padding:10px 0;border-bottom:1px solid var(--line)}
 .ml-page .ml-cmpc dl div:last-child{border-bottom:0}
 .ml-page .ml-cmpc dt{font-weight:700;color:var(--ink);font-size:13.5px;margin-bottom:3px}
 .ml-page .ml-cmpc dd{margin:0;font-size:15px;color:var(--txt)}
 .ml-page .ml-dgrid{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-fmt th:nth-child(4),.ml-page .ml-fmt td:nth-child(4){display:none}
 .ml-page .ml-svc{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:12px}
 .ml-page .ml-svc li:nth-child(3){border-left:0}
 .ml-page .ml-hband{flex-direction:column;align-items:flex-start}
}
@container (max-width:900px){
 .ml-page .ml-hero{padding-top:44px}
 .ml-page .ml-hero__copy,.ml-page .ml-appsh__copy,.ml-page .ml-lband__copy{max-width:none}
 .ml-page .ml-hero__ph{position:relative;width:auto;height:300px;margin:32px 0 0}
 .ml-page .ml-hero__ph picture,.ml-page .ml-hero__img,.ml-page .ml-appsh__img,.ml-page .ml-lband__img{-webkit-mask-image:none;mask-image:none}
 .ml-page .ml-hfacts{margin-top:-30px;margin-left:0;margin-right:0}
 .ml-page .ml-appsh{padding:48px 0 0}
 .ml-page .ml-appsh__ph{position:relative;width:auto;height:260px;margin-top:28px}
 .ml-page .ml-lband{padding-bottom:0}
 .ml-page .ml-lband__ph{position:relative;width:auto;height:240px;margin-top:28px}
 .ml-page .ml-lband__lat{display:none}
 .ml-page .ml-std{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-what__p{grid-template-columns:minmax(0,1fr)}
}
@container (max-width:767px){
 .ml-page .ml-section{padding:52px 0}
 .ml-page .ml-wrap{padding:0 18px}
 .ml-page .ml-cta__in{padding:52px 18px 34px}
 .ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-g5,.ml-page .ml-g6,.ml-page .ml-ccs,.ml-page .ml-faqs,.ml-page .ml-cmpcs,.ml-page .ml-hfacts{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-hero__ph,.ml-page .ml-appsh__ph,.ml-page .ml-lband__ph{display:none}
 .ml-page .ml-hfacts{margin-top:28px;padding:6px 18px}
 .ml-page .ml-hfacts li{padding:12px 0}
 .ml-page .ml-hfacts li+li{border-left:0;border-top:1px solid #BFD3CF}
 .ml-page .ml-lband{padding:48px 0 44px}
 .ml-page .ml-appsh{padding:0;min-height:0;margin-bottom:24px}
 .ml-page .ml-apps-s{padding-top:52px}
 .ml-page .ml-btns .ml-btn{width:100%}
 .ml-page .ml-band{flex-direction:column;align-items:flex-start;padding:22px 20px}
 .ml-page .ml-band__ic{padding-right:0;border-right:0}
 .ml-page .ml-band .ml-btn{width:100%}
 .ml-page .ml-hband{padding:24px 20px}
 .ml-page .ml-hband .ml-btn{width:100%}
 .ml-page .ml-head,.ml-page .ml-what__p{padding-left:16px}
 .ml-page h1.ml-h1{padding-left:16px}
 .ml-page .ml-probs>li,.ml-page .ml-paths>li,.ml-page .ml-apps>li,.ml-page .ml-caps>li,.ml-page .ml-locs>li{grid-row:auto;display:flex;flex-direction:column}
 .ml-page .ml-prob>p{padding-left:22px}
 .ml-page .ml-prob__c{margin-top:auto}
 .ml-page .ml-panelw{padding:14px}
 .ml-page .ml-tealtop{background:linear-gradient(180deg,#033A3E 0,var(--dt) 300px,#0A515D 400px,var(--off) 400px)}
 .ml-page a.ml-fc{grid-template-columns:minmax(0,1fr) 30%}
 .ml-page .ml-jsteps{grid-template-columns:minmax(0,1fr);row-gap:14px}
 .ml-page .ml-jsteps li::before{display:none!important}
 .ml-page .ml-jsteps li{flex-direction:row;text-align:left;align-items:flex-start}
 .ml-page .ml-outs .ml-ticks{grid-template-columns:minmax(0,1fr);padding:20px}
 .ml-page .ml-skill h3{min-height:0}
 .ml-page .ml-five{grid-template-columns:minmax(0,1fr);padding:8px 18px}
 .ml-page .ml-five li{padding:12px 0}
 .ml-page .ml-five li+li{border-left:0;border-top:1px solid #CFDDDA}
 .ml-page .ml-strip{flex-direction:column;text-align:center}
 .ml-page .ml-strip .ml-ico{padding-right:0;border-right:0}
 .ml-page .ml-area__n small{display:none}
 .ml-page .ml-area__bar{padding:14px;gap:12px}
 .ml-page .ml-area__p{padding:14px 12px}
 .ml-page .ml-fmt thead{display:none}
 .ml-page .ml-fmt tr{display:grid;grid-template-columns:minmax(0,1fr);gap:4px;padding:14px 16px;border-bottom:1px solid var(--line)}
 .ml-page .ml-fmt tbody tr:last-child{border-bottom:0}
 .ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:0;border:0!important;white-space:normal!important}
 .ml-page .ml-fmt td:nth-child(4){display:block}
 .ml-page .ml-cpts{flex-direction:column;align-items:center;gap:12px}
 .ml-page .ml-cpts li+li{border-left:0}
 .ml-page .ml-svc{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-svc li{justify-content:flex-start}
 .ml-page .ml-svc li+li{border-left:0}
 .ml-page .ml-cta .ml-btn{white-space:normal;text-align:center}
 .ml-page .ml-legend{flex-direction:column;align-items:flex-start}
}
@container (max-width:480px){
 .ml-page .ml-area__bar{display:grid;grid-template-columns:auto minmax(0,1fr) auto;column-gap:12px;row-gap:6px;padding:14px}
 .ml-page .ml-area__ic{grid-row:1/3;align-self:center}
 .ml-page .ml-area__n{grid-column:2;font-size:18px}
 .ml-page .ml-count{grid-column:2;grid-row:2;justify-self:start;padding:3px 10px;font-size:12.5px}
 .ml-page .ml-chev{grid-column:3;grid-row:1/3;align-self:center}
 .ml-page a.ml-fc{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-fc .ml-ban{display:none}
 .ml-page .ml-case dl div{grid-template-columns:minmax(0,1fr);gap:2px}
 .ml-page .ml-prob__top{flex-direction:column}
}
@media (prefers-reduced-motion:reduce){.ml-page *{transition:none!important}.ml-page .ml-card:hover,.ml-page .ml-skill:hover,.ml-page .ml-case:hover,.ml-page a.ml-fc:hover,.ml-page a.ml-rel:hover{transform:none}}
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
         '<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,600;0,8..60,700;1,8..60,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')

# ---------------------------------------------------------------- the colour functions kti_mother reads (the domain's corporate mother page,
# later): the Afghanistan reference stylesheet's named colours → the Thailand palette (DESIGN.md → Build values)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)
def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))
FIXED = {"#0f2922": "#0d1c36", "#0f2821": "#0d1c36", "#1d2a27": "#0d1c36", "#3b4d44": "#394556", "#4f645a": "#556170",
         "#4d6258": "#556170", "#56625f": "#556170", "#64796e": "#6b7280", "#6e8378": "#6b7280", "#91a49a": "#9ca3af",
         "#5c7a34": "#044448", "#c98a26": "#b47c0d", "#6d4c6e": "#1a5c5d", "#2f7d6d": "#087035", "#a8432f": "#b47c0d", "#24584a": "#044448"}
def recolour_hex(h):
    h = h.lower()
    if h in FIXED:
        return FIXED[h]
    r, g, b = _hex(h)
    hue, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hue *= 360
    if sat < .05:
        return h
    if 140 <= hue <= 175:                       # deep greens → the Thailand deep teal
        return _out(_hls(183, min(light, .3), min(.9, sat * 1.2)))
    if 30 <= hue <= 55 and light < .8:          # gold → the mock-ups' gold
        return _out(_hls(40, min(max(light, .38), .45), .87))
    if hue <= 55:                               # creams → the cream
        return _out(_hls(39, max(light, .94), min(sat, .7)))
    return h
def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"

# ---------------------------------------------------------------- write (Elementor: ONE HTML widget, no markers, the in-page global footer)
CSS = (ks.base_css(X, VARS, ROT, fonts=("Inter", "Source Serif 4")) + NG + ks.footer_css("ml", accent=GOLD)
       + ".ml-page .ml-footer{--bf:Inter,sans-serif;--hf:Inter,sans-serif;--n:#0D1C36;border-top:1px solid #DDE5E3}\n")
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", "".join(H), flags=re.S)
text = re.sub(r"<[^>]+>", " ", body)
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != FOLDER and os.path.isdir(os.path.join(ROOT, "countries", d))]
assert not [o for o in OTHERS if re.search(rf"\b{o}\b", text) and o != "Singapore"], [o for o in OTHERS if re.search(rf"\b{o}\b", text)]
assert not re.search(r"\d{2,3}[+%]|\b\d{1,3},\d{3}\+|\b\d\.\d/5\b", text), "a statistic (none published, Q3)"
assert not re.search(r"\b(elevate|unlock|unleash|empower(?:s|ed|ing)?|seamless|cutting-edge|world-class|transformative|holistic|leverage|robust|delve)\b", text, re.I), "machine-made words (content-rules.md)"
assert not re.search(r"\b(organization|prioritize|program|programs|practice your)\b", text), "UK spelling"
assert "[forminator_form" not in body and "ml-enquire" not in body, "no enquiry section (user, 2026-12-14)"
for h in re.findall(r'href="(#[^"]+)"', body):
    assert re.search(rf'\sid="{h[1:]}"', body), h
assert len(re.findall(r"<details\b", body)) == 10
n = ks.write_page(OUT, X, CSS, H + [FOOT], JS, FONTS)
print(f"{OUT}: {n} bytes · {len(H)} sections ({', '.join(ORDER)}) · in-page global footer")
