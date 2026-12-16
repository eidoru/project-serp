#!/usr/bin/env python3
"""Costa Rica · Corporate mother page ("Corporate Training Courses in Costa Rica", products/motherpages-corporate).

  python3 -I countries/Costa-Rica/motherpages-corporate/build-page.py [out.html]
  default out: shared/tools/.bridge/out/costa-rica-motherpages-corporate.html

Stage 2, 2026-12-16 (section map approved, user: "Follow everything from Costa Rica's. But the library/catalogue should
use [another domain's] Corporate Mother Pages."). An ELEMENTOR site: ONE HTML widget (no form: every enquiry button → the Contact
page /contact/, new tab), the wrapper with data-site-footer (the site's own footer), as the leadership page 7330.
- the LOOK (DESIGN.md): the Costa Rica leadership mother page, live 7330, section by section in its own parts (klw- / cr-
  classes, its ml- names as mc-). Nothing of its CSS is copied here: its fonts link, stylesheet and page script are read
  at build time from countries/Costa-Rica/motherpages-leadership/reference-7330.html (the live page as served),
  ml- → mc-; its line icons (P) through shared/tools/kti_mother.py; its builder is the markup reference;
- the WORDS: section-map.md (the checklist's 21 sections; the leadership page's wording re-written for corporate training
  as a whole; the picks of the other corporate mother pages with this 280-course set); the COURSES: course-catalogue.md (the build's only source, 280 in 14);
- this page's own layer (OWN) holds only what the leadership page has no part for: §5 the course directory (the
  approved corporate directory design, section-map.md row 5, in Costa Rica's deep green and orange: DESIGN.md → DIR), the H1 accent, the
  pathway category labels, the old toggle's #elementor-tab-title-<n> links.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_cardart as ca
import kti_mother as km

S = kb.site(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
CUSTOM = S.url("customized page")
LUNCH = S.url("lunch talks hub")
LEAD = SITE + "/leadership-training-courses-in-costa-rica/"      # the leadership mother page 7330 (live)
CONTACT = SITE + "/contact/"   # every enquiry button: the Contact page (194), new tab; /contact-us/ is a 404 here
CITIES = [re.sub(r"\s*\(.*?\)", "", c).strip() for c in S.field("cities").split("): ", 1)[1].split(",")]
assert len(CITIES) == 35, CITIES
ext = kb.ext
D = kb.design(HERE)
VARS, ROT, DIR = D["VARS"], D["ROT"], D["DIR"]
TONE = {t: VARS[t] for t in ("leaf", "sky", "orange", "purple", "magenta")} | {"deep": VARS["deep"]}
CAT = "#mc-catalogue"

# ---------------------------------------------------------------- the look: the leadership page as served (DESIGN.md → Where the look comes from)
REF = os.path.join(os.path.dirname(HERE), "motherpages-leadership", "reference-7330.html")
_ref = open(REF, encoding="utf-8").read()
FONTS = _ref[_ref.index('<link rel="preconnect"'):_ref.index("<style>")].strip() + "\n"
REFCSS = _ref[_ref.index("<style>") + 7:_ref.rindex("</style>")]
REFJS = _ref[_ref.index("<script>", _ref.rindex("</style>")):_ref.rindex("</script>") + 9]
assert ".ml-page" in REFCSS and ".cr-hero" in REFCSS and ".cr-rel" in REFCSS and "mlInit" in REFJS, "reference: the leadership page"
M = km.Mother(os.path.dirname(HERE), "mc")      # the leadership builder's literals (line icons P, tone vars TV); its CSS is not used
REFCSS, REFJS = M.swap(REFCSS), M.swap(REFJS)
I, TV = M.I, M.TV

# ---------------------------------------------------------------- courses (course-catalogue.md: the only source)
CATS, BY_URL = [], {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "course-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    t = re.match(r"Tab (\w+)\. (.+)", next(l for l in lines if l.strip()))
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    key = f"c{len(CATS) + 1}"
    cs = []
    for r in rows:
        url = SITE + r[1].strip("`")
        c = BY_URL.setdefault(url, dict(name=r[0], url=url, cats=[]))
        c["cats"].append(key)
        cs.append(c)
    assert len(cs) == int(m.group(2)), head_
    CATS.append(dict(key=key, name=m.group(1), tab=t.group(1), line=t.group(2), courses=cs))
N, NC = len(BY_URL), len(CATS)
assert (N, NC) == (280, 14), (N, NC)
BY_NAME = {}
for c in BY_URL.values():
    BY_NAME.setdefault(c["name"], c)
C = BY_NAME.__getitem__
CK = {k["key"]: k for k in CATS}
# the categories' icons (the shared Style D library) and chip names; tones cycle through the page's five accents
CAT_IC = {"Career Skills": ("briefcase", "Career Skills"), "Communication Skills": ("chat", "Communication"),
          "Conflict Resolution & Mediation": ("scales", "Conflict Resolution"), "Customer Service": ("headset", "Customer Service"),
          "Facilitation, Teaching & Learning": ("lectern", "Training & Learning"), "Leadership": ("crown", "Leadership"),
          "Mentoring & Coaching": ("plant", "Coaching"), "Marketing": ("megaphone", "Marketing"),
          "Organisational Skills": ("org-chart", "Organisation"), "Personal Development": ("star", "Personal Development"),
          "Problem Solving & Decision Making": ("puzzle", "Problem Solving"), "Sales": ("handshake", "Sales"),
          "Strategy Tools": ("chess", "Strategy Tools"), "Teamwork & Collaboration": ("people", "Teamwork")}
for i, k in enumerate(CATS):
    k["icon"], k["short"] = CAT_IC[k["name"]]
    k["tone"] = ROT[i % len(ROT)]
def cat_of(name, prefer=None):
    ks_ = C(name)["cats"]
    return CK[prefer if prefer in ks_ else ks_[0]]

# ---------------------------------------------------------------- photos: stand-ins (section-map.md → Photos; Stage 4 on the user's word)
PHOTOS = {"IMG-01": ("2026/11/customized-corporate-training-costa-rica-workshop-escazu.webp", 8200, 1914, 822),   # §1 hero (Customized page)
          "IMG-02": ("2026/11/customized-corporate-training-costa-rica-office-heredia.webp", 8201, 1672, 941),   # §11 (Customized page)
          "BG-01": ("2026/11/21st-century-skills-costa-rica-practice-session-alajuela.webp", 8224, 2000, 667)}   # §21 CTA (course page)
# §16: the knowlesti.sg reviewers' logos, already in this site's Media Library (the leadership page's)
LOGO = {"Singapore Institute of Management": ("2026/11/singapore-institute-of-management_Logo.webp", 8188, 200, 200),
        "Global PSA": ("2026/11/Global-PSA_Logo.webp", 8179, 200, 200),
        "FrieslandCampina Development Centre AMEA Pte Ltd": ("2026/11/FrieslandCampina_Logo.webp", 8177, 200, 200)}
def pic(slot, pos="center", hero=False, cls="klw-img"):
    """A photo slot (D11: a 1×1 GIF on phones, so it is not downloaded there). Stand-in: data-standin."""
    src, mid, w, h = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')

# ---------------------------------------------------------------- the leadership page's markup helpers (its builder's, this page's prefix)
def _mix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * t + int(b[i:i + 2], 16) * (1 - t)):02X}" for i in (0, 2, 4))
def _i_tick(g, g2, d):
    return (f'<circle cx="50" cy="50" r="46" fill="{g}"/>'
            f'<path d="M29 51l14 14 29-30" fill="none" stroke="{d}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
def LI(name, size=24, g="currentColor", g2=None, d="#fff"):
    body = _i_tick(g, g2, d) if name == "tick" else ca.ICONS[name](g, g2 or g, d)
    return f'<svg class="cr-li" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">{body}</svg>'
def SD(name, t, size=24, d="#fff"):
    g = TONE[t]
    return LI(name, size, g, _mix(g, "#FFFFFF", .55), d)
def cv(t):
    return f' style="--c:var(--{TV[t]})"'
def bic(icon, t, size=26, d="#fff"):
    return f'<span class="cr-ic"{cv(t)}>{SD(icon, t, size, d)}</span>'
def head(eye, h2, lead=None):
    return (f'<div class="klw-head cr-head"><p class="cr-eye">{eye}</p><h2>{h2}</h2>' + (f'<p class="klw-lead">{lead}</p>' if lead else "") + "</div>")
def tag(text, t, up=False):
    return f'<span class="cr-tag{" cr-tag--up" if up else ""}"{cv(t)}>{text}</span>'
def link(href, text, cls, tone=None):
    a = ext(href, text, cls)
    return a.replace("<a ", f"<a{cv(tone)} ", 1) if tone else a
def btn(href, text, cls="klw-gband__btn"):
    return f'<a class="{cls}" href="{href}">{text}</a>' if href.startswith("#") else ext(href, text, cls)
def hills(cls="cr-hills"):
    """the leadership page's signature motif (its builder's markup): three rolling green hills, behind the content (U24)"""
    return (f'<svg class="{cls}" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            '<path d="M0 70C140 30 260 28 400 58S660 104 820 70 1120 18 1280 40 1400 70 1440 64V120H0Z" fill="#BFE3C6" opacity=".55"/>'
            '<path d="M0 92C170 60 330 64 480 84S760 112 940 88 1220 54 1440 82V120H0Z" fill="#8CCB97" opacity=".55"/>'
            '<path d="M0 108C200 92 380 96 560 106S900 118 1080 104 1320 96 1440 106V120H0Z" fill="#4FA65E" opacity=".45"/></svg>')
def gband(icon, title, line, text, href, hill=False):
    return (f'<div class="klw-gband cr-band{" cr-band--hills" if hill else ""}"><div class="klw-gband__in">'
            + (hills("cr-hills cr-hills--band") if hill else "")
            + f'<span class="klw-gband__ic">{SD(icon, "leaf", 44, "#EAF5EC")}</span>'
            f'<span class="klw-gband__t"><b>{title}</b>{line}</span>{btn(href, f'{text} {I("arrow", 18)}')}</div></div>')
def crow(lead, line, text=None, href=None):
    """the plain centred row (section map Q7: §10, §14, §20; the five bands by U39)"""
    return (f'<div class="cr-row"><p><b>{lead}</b> {line}</p>' + (btn(href, f'{text} {I("arrow", 18)}', "klw-gband__btn") if text else "") + "</div>")
def tl(s):
    a, b = s.split("|")
    return f'<span class="cr-l">{a}</span> <span class="cr-l">{b}</span>'
def ctag(name, prefer=None):
    k = cat_of(name, prefer)
    return tag(k["short"], k["tone"])
CTINT = {"leaf": "#EAF6EB", "sky": "#E6F1FB", "orange": "#FDEFE4", "purple": "#F3ECFA", "magenta": "#FBEFF6"}
def chip(icon, t, cls):
    return f'<span class="{cls}" style="background:{CTINT[t]}">{SD(icon, t, 28, CTINT[t])}</span>'

H = []
def sec(sid, body, cls="klw-sec", wrap=True):
    H.append(f'<section id="mc-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")

# ================================================================ §1 HERO: light, copy left, the photo right fading into the page, 4 white fact tiles, the hills along the foot
htiles = [("book", "purple", f"{N} Courses", f"in {NC} categories"), ("people", "orange", "Every Team", "Staff to senior leaders"),
          ("monitor", "sky", "3 Formats", "Onsite / Virtual / Blended"), ("gears", "leaf", "Customised", "to your organisation")]
sec("hero", f'''<div class="cr-hero__ph" data-img="IMG-01">{pic("IMG-01", "50% 40%", hero=True)}</div>{hills("cr-hills cr-hills--hero")}
<div class="klw-wrap cr-hero__in"><div class="cr-hero__copy"><p class="cr-eye cr-eye--hero">Corporate training for Costa Rican organisations</p>
<h1 id="mc-h1"><span class="mc-l">Corporate Training</span> <span class="mc-l">Courses <em class="mc-acc">in {COUNTRY}</em></span></h1>
<p class="cr-hero__sub">Build skilled teams. Drive real business results.</p>
<p class="cr-hero__p">Practical corporate training for organisations in {COUNTRY}: {N}&nbsp;courses in {NC}&nbsp;categories, from communication and customer service to leadership, sales and strategy. Onsite across {COUNTRY} or live online.</p>
<div class="cr-btns"><a class="cr-btn cr-btn--fill" href="{CAT}">Browse All {N} Courses</a>{ext(CONTACT, "Help Me Choose a Course", "cr-btn cr-btn--line")}</div></div>
<ul class="cr-htiles">{"".join(f'<li{cv(t)}>{SD(i, t, 40)}<span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in htiles)}</ul></div>''',
    "klw-sec cr-hero", wrap=False)

# ================================================================ §2 WHAT IS: copy left, 2 × 2 capability cards right, the facts panel, the course-count link
caps = [("id-badge", "leaf", "Build Core Skills", "Communication, writing and the everyday skills of good work."),
        ("people", "sky", "Work Better Together", "Teamwork, collaboration and handling conflict well."),
        ("headset", "orange", "Serve Customers", "Service, sales and marketing that win and keep customers."),
        ("rocket", "purple", "Lead and Improve", "Leadership, strategy and projects that improve the work.")]
facts = [("people", "leaf", "Best for", "Organisations of every size"),
         ("target", "sky", "Common goals", "Skilled people, better results"),
         ("id-badge", "orange", "Who attends", "New starters to senior leaders"),
         ("calendar", "purple", "Typical duration", "Half a day to five days"),
         ("monitor", "magenta", "Delivery options", "Onsite, virtual or blended"),
         ("gears", "leaf", "Customisation", "Your organisation’s needs")]
sec("what", f'''<div class="cr-what"><div class="cr-what__txt">{head("Why corporate training", "What Corporate Training Helps Organisations Do")}
<p>Corporate training develops the skills your people use every day: how they communicate, serve customers, work in teams, solve problems and lead.</p>
<p>Each course is practical and interactive, built around realistic workplace situations, so participants leave with tools they can use the next working day.</p>
<p>Every course can be contextualised to meet your organisation’s training needs in {COUNTRY}, delivered onsite or live online, from half-day sessions to intensive five-day programmes.</p></div>
<ul class="cr-caps">{"".join(f'<li class="klw-card cr-cap"{cv(t)}>{chip(i, t, "cr-tile")}<h3>{a}</h3><p>{b}</p></li>' for i, t, a, b in caps)}</ul></div>
<ul class="cr-facts">{"".join(f'<li{cv(t)}>{chip(i, t, "cr-fi")}<span><b>{a}</b>{b}</span></li>' for i, t, a, b in facts)}</ul>
<p class="cr-more"><a href="{CAT}">Available courses: {N} courses across {NC} categories {I("chev", 18)}</a></p>''')

# ================================================================ §3 PROBLEMS: 6 cards (bare icon · solid tag · problem · line · one real course) + the card band
probs = [("pen", "leaf", "Write", "Emails are long and nobody acts on them.", "Write clear, concise messages that get read and acted on.", "Writing Effective Emails"),
         ("headset", "sky", "Serve", "Staff struggle to handle complaints well.", "Give front-line teams the words and calm to turn complaints around.", "Handling Difficult Customers"),
         ("people", "orange", "Collaborate", "Teams work in silos and pass problems on.", "Improve how teams share information, plan and solve problems.", "Teamwork Communication"),
         ("clock", "purple", "Organise", "Busy people still miss their deadlines.", "Build habits for planning, prioritising and finishing what matters.", "Personal Productivity"),
         ("scales", "magenta", "Resolve", "Colleague tension is draining the team.", "Handle disagreement early, fairly and constructively.", "Dealing with Workplace Conflict"),
         ("crown", "leaf", "Lead", "New managers have never led a team.", "Build the confidence to delegate, give feedback and lead a team.", "Learning to Lead")]
def prob(i, t, g, p, l, c):
    return (f'<li class="klw-card cr-prob"{cv(t)}>{bic(i, t, 44)}{tag(g, t, up=True)}<h3>{p}</h3><p>{l}</p>'
            + ext(C(c)["url"], f'<span>View relevant course</span> {I("arrow", 16)}', "cr-go cr-prob__go").replace("<a ", f'<a title="{c} Training Course in {COUNTRY}" ', 1) + "</li>")
sec("problems", head("Common challenges", "Start With the Problem You Can Already See", "Pick the challenge that sounds most like your team, and start with the course built for it.")
    + '<ul class="cr-g3 cr-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("chat", "Not sure which course is right?", "Tell us your goal and we’ll recommend the best option for your team.", "Get a Recommendation", CONTACT))

# ================================================================ §4 FEATURED: 6 cards (icon · category tag · course · line; audience | category; View course)
feat = [("pen", "leaf", "Business Writing", "Clear, concise writing that gets read and acted on.", "All staff"),
        ("headset", "sky", "Delivering Service Excellence", "Service standards customers notice and remember.", "Front-line teams"),
        ("hourglass", "magenta", "Time Management", "Plan, prioritise and protect time for what matters.", "All staff"),
        ("kanban", "orange", "Project Management Skills", "Plan, run and deliver projects on time and on budget.", "Project teams"),
        ("network", "leaf", "Team Building", "Build trust and stronger working relationships.", "Whole teams"),
        ("handshake", "purple", "Sales Skills", "Prospect, present and close with a proven process.", "Sales teams")]
def fcard(i, t, c, l, a):
    k = cat_of(c)
    inner = (f'{bic(i, t, 52)}{tag(k["short"], t, up=True)}<b class="cr-fc__t">{c}</b><small class="cr-fc__l">{l}</small>'
             f'<span class="cr-fc__m"><span>{SD("id-badge", t, 18)}{a}</span><span>{SD("monitor", t, 18)}Onsite or online</span></span>'
             f'<span class="cr-go cr-fc__go">View Course {I("arrow", 16)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card cr-fc", t).replace("<a ", f'<a title="{c} Training Course in {COUNTRY}" ', 1) + "</li>"
sec("featured", head("Start here", "Popular Corporate Training Courses", f"Six of our most requested corporate training courses in {COUNTRY}, for every team.")
    + '<ul class="cr-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ §5 CATALOGUE: the approved corporate course directory (section-map.md row 5, Q12) in Costa Rica's colours
# the search field with its button beside the heading; All + the 14 categories as a list on the left (icon, name, count pill, the chosen
# one solid deep green); every course once, A–Z, as compact numbered cards (orange number | name | orange arrow), 3 columns × ROWS rows
# paged sideways, as tall as the category list; the count + pager (arrows, dots up to 9 pages, "Page n of N" beyond) under the course
# column; phones: the categories one scrolling row. The old toggle's links #elementor-tab-title-<tab> (and -content-) open their category.
ROWS = max(8, round((NC + 1) * 0.75))       # the category list sets the list's height (15 buttons = 11 rows)
side = (f'<li><button type="button" class="mc-fb is-on" data-cat="all" aria-pressed="true">{LI("layers", 20)}<span>All courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="mc-fb" data-cat="{k["key"]}" data-tab="{k["tab"]}" aria-pressed="false">'
                  f'{LI(k["icon"], 20)}<span>{k["name"].replace("&", "&amp;")}</span><b>{len(k["courses"])}</b></button></li>' for k in CATS))
crows = []
for c in sorted(BY_URL.values(), key=lambda c: c["name"].lower()):
    a_ = ext(c["url"], f'<span class="mc-n"></span><span class="mc-t">{c["name"]}</span><i aria-hidden="true"></i>', "mc-c")   # arrow drawn in CSS
    crows.append(f'<li data-cat="{" ".join(c["cats"])}">' + a_.replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
SFORM = (f'<form class="mc-sform" role="search"><label class="mc-sr" for="mc-dq">Search the {N} courses</label>{LI("magnifier", 20)}'
         f'<input id="mc-dq" class="mc-q" type="search" placeholder="Search courses…" autocomplete="off" spellcheck="false"><button type="submit">Search</button></form>')
sec("catalogue", '<div class="mc-dirhead">' + head("Full catalogue", f"All {N} Corporate Training Courses",
        f"Every corporate training course we run in {COUNTRY}, A to Z. Choose a category or search, then open any course to see its objectives, outline and delivery options.")
    + SFORM + "</div>"
    + f'''<div class="mc-dir"><ul class="mc-side" aria-label="Course categories">{side}</ul>
<div class="mc-listwrap"><ol class="mc-list" tabindex="0" aria-label="Corporate training courses" data-rows="{ROWS}">{"".join(crows)}</ol>
<p class="mc-empty" hidden>No course matches your search. <button type="button" class="mc-reset">Show all {N} courses</button></p></div>
<div class="mc-dpager"><p class="mc-status" aria-live="polite">Showing <b class="mc-dcount">{N}</b> of {N} courses</p><div class="mc-parr"><button type="button" class="mc-pgprev" aria-label="Previous courses" disabled>{I("chevl", 22)}</button><span class="mc-pdots" role="group" aria-label="Pages of courses"></span><button type="button" class="mc-pgnext" aria-label="Next courses">{I("chevr", 22)}</button></div></div></div>''')

# ================================================================ §6 PATHWAYS: 3 tinted cards (icon + title · line · 3 numbered real courses with their category · the pathway foot bar) + the card band
paths = [("id-badge", "leaf", "f", "Every Employee", "For new starters, support staff and specialists in every function.", "Core Skills Pathway",
          ["Active Listening", "Business Etiquette", "Goal Setting Skills"]),
         ("people", "sky", "i", "Teams and Front-Line Staff", "For teams in the office, on the floor or online, and the people who serve customers.", "Team Pathway",
          ["Team Building", "Resolving Team Conflict", "Delivering Service Excellence"]),
         ("crown", "purple", "a", "Managers and Leaders", "For supervisors, managers and heads of department who lead people and change.", "Leadership Pathway",
          ["Transforming a Manager to Leader", "Performance Management", "Leading Effective Change"])]
PATH_TINT = {"f": "#EAF6EB", "i": "#E6F1FB", "a": "#F6EAF8"}
def path(i, t, k_, nm, d, foot, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="cr-num">{n + 1}</span><span class="cr-pc"><b>{c}</b><small class="mc-pcat">{cat_of(c)["short"]}</small></span>') + "</li>" for n, c in enumerate(cs))
    return (f'<li class="klw-card cr-path cr-path--{k_}"{cv(t)}><div class="cr-path__top">{bic(i, t, 48, PATH_TINT[k_])}<h3>{nm}</h3></div><p class="cr-path__d">{d}</p>'
            f'<ol>{ol}</ol><p class="cr-path__foot">{foot}</p></li>')
sec("pathways", head("Pathways", "Who It’s For and Where to Start", "Three starting points, by role, each with three real courses to begin with. Leaders and managers also have a page of their own: "
        + ext(LEAD, f"Leadership Training Courses in {COUNTRY}", "mc-inl") + ".")
    + '<ul class="cr-g3 cr-paths">' + "".join(path(*p) for p in paths) + "</ul>"
    + gband("signpost", "Not sure where to start?", "Tell us about your people and goals, and we’ll suggest a starting point for each group.", "Get a Recommendation", CONTACT))

# ================================================================ §7 COMPARE: the table (a deep-green Aspect column with icons, each course column in its accent); phones: 4 stacked cards
cmp = [("leaf", "Business Writing", "Reports, emails and proposals are long or unclear.", "Write clear, concise documents that get acted on.", "Anyone who writes at work."),
       ("sky", "Delivering Service Excellence", "Service is uneven or complaints are rising.", "Set service standards customers notice.", "Front-line and customer-facing teams."),
       ("orange", "Time Management", "Deadlines slip and priorities blur.", "Plan, prioritise and protect time for what matters.", "Busy professionals at any level."),
       ("purple", "Creative Problem Solving Skills", "The usual fixes no longer work.", "Generate and test fresh ideas for stubborn problems.", "Teams facing recurring problems.")]
RQ = [("layers", "Category"), ("magnifier", "When to choose"), ("clipboard", "Main purpose"), ("star", "Best for")]
thead = '<tr><th scope="col">Aspect</th>' + "".join(f'<th scope="col"{cv(t)}>' + ext(C(c)["url"], f'<span>{c}</span>') + "</th>" for t, c, *_ in cmp) + "</tr>"
def rqh(k):
    i, q = RQ[k]
    return f'<th scope="row"><span>{SD(i, "leaf", 26, "#EEF7F0")}{q}</span></th>'
tbody = (f'<tr>{rqh(0)}' + "".join(f"<td>{ctag(c)}</td>" for _, c, *_ in cmp) + "</tr>"
         + "".join(f'<tr>{rqh(k + 1)}' + "".join(f"<td>{row[2 + k]}</td>" for row in cmp) + "</tr>" for k in range(3)))
ccards = "".join("<li>" + ext(C(c)["url"], f'<span class="cr-ccard__h"{cv(t)}><b>{c}</b></span><span class="cr-ccard__b"><span><small>Category</small>{ctag(c)}</span>'
                              + "".join(f"<span><small>{q}</small>{v}</span>" for (_, q), v in zip(RQ[1:], (w, pu, b))) + "</span>", "klw-card cr-ccard") + "</li>"
                 for t, c, w, pu, b in cmp)
sec("compare", head("Side by side", "Compare Popular Courses", "Four of our most requested courses side by side, so you can match the course to the need.")
    + f'<div class="cr-cmp klw-card"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="cr-ccards">{ccards}</ul>')

# ================================================================ §8 JOURNEY: 5 numbered steps + the Outcomes panel
steps = [("magnifier", "deep", "Assess", "Find the skills your teams need most and where the gaps are."),
         ("id-badge", "sky", "Build", "Strengthen core skills: communication, productivity and focus."),
         ("people", "orange", "Collaborate", "Work better together across teams and with customers."),
         ("gears", "orange", "Apply", "Use the new tools on real work, with practice and feedback."),
         ("rocket", "purple", "Sustain", "Turn new skills into habits that keep improving.")]
outcomes = ["Communicate clearly and with confidence", "Serve customers consistently and well", "Plan their work and deliver on time",
            "Work together across departments", "Solve problems and make sound decisions", "Keep building their skills through practice"]
st = "".join(f'<li class="klw-card cr-jy"{cv(t)}><span class="cr-jy__n">{k + 1}</span>{bic(i, t, 40)}<h3>{nm}</h3><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(steps))
sec("journey", head("Development journey", "From Everyday Skills to Organisational Capability", "People grow step by step, from strong everyday skills to lasting improvement across the organisation.")
    + f'<div class="cr-journey"><ol class="cr-jys">{st}</ol><div class="klw-card cr-outc"><h3>Outcomes</h3><p class="cr-outc__p">Your people become better able to</p><ul>'
    + "".join(f'<li>{LI("tick", 22, TONE["leaf"], None, "#fff")}<span>{o}</span></li>' for o in outcomes) + "</ul></div></div>")

# ================================================================ §9 SKILLS: 6 cards in a row (icon · solid tag · title · line) + the knowledge-to-capability band with the hills
GT = {"Core skills": "leaf", "Team skills": "sky", "Leadership": "purple"}
skills = [("chat", "leaf", "Core skills", "Clear|Communication", "Speak, write and present with clarity, and listen well."),
          ("clock", "sky", "Core skills", "Personal|Productivity", "Plan, prioritise and manage time for what matters."),
          ("people", "orange", "Team skills", "Team|Collaboration", "Build trust and solve problems across teams."),
          ("heart", "purple", "Team skills", "Customer|Focus", "Understand needs and serve customers consistently."),
          ("bulb", "magenta", "Leadership", "Problem|Solving", "Analyse problems and make sound decisions."),
          ("crown", "leaf", "Leadership", "Leading|People", "Motivate teams, give feedback and steer change.")]
sec("skills", head("Capabilities", "Skills and Capabilities Developed", f"Six capabilities run through our courses: the everyday skills organisations in {COUNTRY} rely on.")
    + '<ul class="cr-skills">' + "".join(f'<li class="klw-card cr-skill"{cv(t)}>{bic(i, t, 48)}{tag(lv, GT[lv], up=True)}<h3>{tl(nm)}</h3><p>{d}</p></li>' for i, t, lv, nm, d in skills) + "</ul>"
    + gband("plant", "From Knowledge to Capability.", "Every course is built around practice, so new skills carry into the working week.", f"Explore All {N} Courses", CAT, hill=True))

# ================================================================ §10 APPLICATIONS: 6 function cards (icon + title, 4 green ticks) + a plain centred row (Q7)
apps = [("gears", "sky", "Operations", ["Run meetings and processes that work", "Solve problems with structured tools", "Improve productivity and quality", "Write clear procedures and reports"]),
        ("megaphone", "orange", "Sales &amp; Marketing", ["Build a repeatable sales process", "Negotiate and close with confidence", "Plan campaigns and market online", "Present and persuade clearly"]),
        ("headset", "purple", "Customer Service", ["Deliver consistent service standards", "Handle complaints and difficult customers", "Listen and respond with empathy", "Build loyalty and repeat business"]),
        ("people", "sky", "HR &amp; People Teams", ["Onboard and develop new staff", "Manage performance and feedback", "Build inclusive, respectful workplaces", "Train the trainers in-house"]),
        ("kanban", "leaf", "Project Teams", ["Plan and deliver projects on time", "Collaborate across functions", "Manage stakeholders and risks", "Keep teams aligned and productive"]),
        ("trophy", "orange", "Management", ["Lead and motivate teams", "Coach and give feedback", "Make sound, timely decisions", "Lead change and strategy"])]
sec("applications", head("On the job", "Where These Skills Get Used at Work", f"How corporate training shows up across the functions of a typical organisation in {COUNTRY}.")
    + '<ul class="cr-g3 cr-apps">' + "".join(f"<li class='klw-card cr-app'{cv(t)}><div class='cr-app__h'>{bic(i, t, 40)}<h3>{nm}</h3></div><ul>"
                                    + "".join(f"<li>{LI('tick', 20, TONE['leaf'], None, '#fff')}<span>{x}</span></li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps) + "</ul>"
    + gband("briefcase", "Training for every team.", "Tell us which teams you want to develop, and we’ll suggest the courses that fit.", "Discuss Your Use Cases", CONTACT))

# ================================================================ §11 COSTA RICA CONTEXT: the photo left, as tall as the right; 4 point cards 2 × 2 + 2 fact cards
local = [("chart", "orange", "Industry-relevant examples", "Scenarios matched to your sector and your teams’ daily work."),
         ("people", "leaf", "Working across cultures", "Practical tools for diverse, multi-generational teams."),
         ("bank", "sky", "Local workplace context", "Examples shaped around your organisation and its ways of working."),
         ("map-pin", "purple", "Regional reach", "San José, Alajuela, Cartago, Heredia, Liberia and more; or online.")]
assert all(x in CITIES for x in ("San José", "Alajuela", "Cartago", "Heredia", "Liberia"))
lfacts = [("book", str(N), f"courses in {NC} categories"), ("map-pin", str(len(CITIES)), f"places across {COUNTRY}, onsite or online")]
sec("local", head(f"In {COUNTRY}", f"Corporate Training in the {COUNTRY} Context", f"Corporate training courses for organisations across {COUNTRY}, delivered onsite at your premises or live online.")
    + f'''<div class="cr-local"><div class="cr-local__ph" data-img="IMG-02">{pic("IMG-02", "90% 56%")}</div>
<div class="cr-local__r"><ul class="cr-lpts">{"".join(f'<li class="klw-card"{cv(t)}>{chip(i, t, "cr-tile")}<h3>{a}</h3><p>{b}</p></li>' for i, t, a, b in local)}</ul>
<ul class="cr-lfacts">{"".join(f'<li class="klw-card"{cv(t_)}>{chip(i, t_, "cr-fi")}<span><b>{a}</b>{b}</span></li>' for (i, a, b), t_ in zip(lfacts, ("leaf", "sky")))}</ul></div></div>''')

# ================================================================ §12 DELIVERY: 5 step cards with orange arrows in the gaps (U26) + "What you can expect" (mint)
dsteps = [("book", "magenta", "Understand", "Learn your goals, your people and the challenges they face."),
          ("map-pin", "sky", "Contextualise", "Shape examples and activities around your workplace."),
          ("lectern", "purple", "Learn", "Practical tools and frameworks from an experienced facilitator."),
          ("gears", "orange", "Practise", "Role plays, discussion and exercises to try the skills safely."),
          ("signpost", "sky", "Apply", "Each participant leaves with an action plan for their work.")]
expect = ["Facilitators with real-world workplace experience", "Interactive exercises, discussion and practice", "Practical tools, templates and frameworks",
          "Course materials to keep and use afterwards", "Examples and cases drawn from your own workplace", f"Delivered onsite in {COUNTRY} or live online",
          "A personal action plan for your own work", "A reply to your enquiry within 1 working day"]   # Tweaks 1 (user): every item on two lines
def stepcards(items, cls):
    return (f'<ol class="cr-dsteps {cls}">' + "".join(f'<li class="klw-card"{cv(t)}>{bic(i, t, 44)}<h3>{nm}</h3><p>{d}</p>'
            + (f'<span class="cr-dsteps__arr" aria-hidden="true">{I("arrow", 20)}</span>' if k < len(items) - 1 else "") + "</li>" for k, (i, t, nm, d) in enumerate(items)) + "</ol>")
sec("delivery", head("How it works", "How Corporate Training Works in Practice", "Every course follows the same five steps, so learning turns into action back at work.")
    + stepcards(dsteps, "")
    + '<div class="klw-card cr-expect"><h3>What You Can Expect</h3><ul>' + "".join(f"<li>{LI('tick', 20, TONE['leaf'], None, '#fff')}<span>{x}</span></li>" for x in expect) + "</ul></div>")

# ================================================================ §13 FORMATS: the table (deep-green head, outlined delivery pills, one key benefit); no prices (Q6) + the card band
fmts = [("lectern", "leaf", "Lunch &amp; Learn", "60–90 minutes", "Short, focused talks for busy teams", "ov", "Minimal time away from work"),
        ("clock", "sky", "Half-Day", "3–4 hours", "One focused skill with practical application", "ov", "Focused, practical and easy to schedule"),
        ("calendar", "orange", "1-Day", "6–7 hours", "Core skill building with hands-on practice", "ovb", "In-depth learning with real workplace application"),
        ("calendar", "magenta", "2-Day", "12–14 hours<small>2 days</small>", "Deeper learning, practice and action planning", "ovb", "More practice, feedback and real-world planning"),
        ("people", "purple", "Multi-Session", "3–6 sessions<small>e.g. weekly</small>", "Several courses or one topic over weeks", "vb", "Learning reinforced between real work"),
        ("layers", "leaf", "Custom Programme", "Flexible<small>e.g. 1–6 days</small>", "A tailored programme for your goals and context", "ovb", "Built around your organisation’s needs and timing")]
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
fh = ["Programme Format", "Duration", "Best For", "Delivery Options", "Key Benefit"]
def frow(i, t, nm, du, bf, dl, kb_):
    chips = "".join(f'<span class="cr-chip cr-chip--{x}">{DEL[x]}</span>' for x in dl)
    return (f'<tr><th scope="row"><span class="cr-fmt">{SD(i, t, 26)}{nm}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips}</td><td data-l="Key benefit">{kb_}</td></tr>')
sec("formats", head("Formats", "Choose the Right Format for Your Team", "From a lunch-time talk or a half-day session to a five-day course or a programme over several weeks.")
    + '<div class="klw-cmp klw-fmt cr-fmtt"><table><thead><tr>' + "".join(f'<th scope="col">{x}</th>' for x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("calendar", "Help Me Choose the Right Format.", "Tell us about your goals, team and timeline, and we’ll recommend the best option.", "Get a Recommendation", CONTACT))

# ================================================================ §14 STANDARD VS CUSTOMISED: 2 panels (mint · blush) + 5 step cards with arrows + a plain row to the Customized page (Q7)
std = ["Proven, research-based frameworks", "A structured, practical learning design", "Clear learning outcomes and takeaways",
       "Activities that drive workplace application", "Experienced facilitators and quality materials"]
cus = ["Case studies and examples from your industry", "Role plays based on your real situations", "Your terms, policies and values",
       "Focus and depth aligned to your goals", "Format, duration and schedule that fit your teams"]
ways = [("target", "magenta", "Contextualise", "Use real situations from your workplace."), ("people", "sky", "Personalise", "Tailor the learning to your people’s roles."),
        ("map-pin", "orange", "Localise", f"Make it relevant to the {COUNTRY} context."), ("layers", "purple", "Align", "Support your goals and priorities."),
        ("chart", "orange", "Measure", "Track progress and the impact of learning.")]
def stdbox(title, icon, t, k, items, tick, d):
    return (f'<div class="klw-card cr-std__box cr-std__box--{k}"{cv(t)}><div class="cr-std__h">{bic(icon, t, 40, d)}<h3>{title}</h3></div><ul>'
            + "".join(f"<li>{LI('tick', 22, tick, None, '#fff')}<span>{x}</span></li>" for x in items) + "</ul></div>")
sec("custom", head("Standard vs customised", "Standard Framework. Customised Delivery.", "Every course keeps a proven core; the examples, depth and focus are shaped around your organisation.")
    + f'<div class="cr-std">{stdbox("What Stays Standard", "clipboard", "leaf", "s", std, TONE["leaf"], "#EAF5EC")}{stdbox("What We Customise", "pen", "magenta", "c", cus, "#9AAE2E", "#FBEFF6")}</div>'
    + stepcards(ways, "cr-ways")
    + gband("gears", "Need a programme built around your organisation?", f"See how we customise corporate training for teams in {COUNTRY}.", "Discuss Customised Training", CUSTOM))

# ================================================================ §15 FACILITATORS: 6 cards in a row (icon · 2-line title · line) + the band with the hills
crit = [("cap", "leaf", "Subject|Expertise", "Deep knowledge of the course topic and good practice."),
        ("briefcase", "purple", "Workplace|Experience", "Real experience of the work your people do."),
        ("id-badge", "sky", "Audience|Fit", "Matched to the level and roles of your participants."),
        ("bank", "sky", "Industry|Relevance", "Experience in your sector or similar settings."),
        ("dialogue", "orange", "Delivery|Capability", "Interactive, engaging sessions, onsite or online."),
        ("target", "leaf", "Programme|Requirements", "Matched to your goals, format and customisation.")]
sec("facilitators", head("Facilitators", "Expert Facilitators, Matched to Your Goals", "We match each programme to an experienced facilitator on six criteria.")
    + '<ul class="cr-facs">' + "".join(f"<li class='klw-card cr-fac'{cv(t)}>{bic(i, t, 48)}<h3>{tl(a)}</h3><p>{b}</p></li>" for i, t, a, b in crit) + "</ul>"
    + gband("summit", "The Right Facilitator for Your Team.", "We’ll match you with an experienced facilitator who fits your goals, audience and context.", "Find the Right Facilitator", CONTACT, hill=True))

# ================================================================ §16 TESTIMONIALS: the leadership page's 3 real knowlesti.sg reviews, word for word: logo · quote · name
revs = [("leaf", "Singapore Institute of Management", "Good if can also tailor to the level of participants in the workshop (similar to how it was conducted today). The trainer is very flexible!"),
        ("sky", "Global PSA", "It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills."),
        ("purple", "FrieslandCampina Development Centre AMEA Pte Ltd", "I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.")]
def rev(t, nm, q):
    f, _, w, h = LOGO[nm]
    return (f'<li class="klw-card cr-rv"{cv(t)}><span class="cr-rv__q" aria-hidden="true">“</span><blockquote>{q}</blockquote>'
            f'<p class="cr-rv__by"><span class="cr-rv__logo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
            f'<b>{nm}</b></p></li>')
sec("testimonials", head("Testimonials", "What Our Participants Say", "Feedback from Knowles Training Institute participants, quoted word for word.")
    + '<ul class="cr-g3 cr-rvs">' + "".join(rev(*r) for r in revs) + "</ul>")

# ================================================================ §17 TRAINING IN PRACTICE: example programmes (no results claimed, no company names)
prac = [("truck", "leaf", "Manufacturing", "Teams That Solve Problems Together",
         "Production, quality and logistics teams work in silos, so problems pass between them.", "Supervisors and team members from each function.",
         "Teamwork Communication, then Creative Problem Solving Skills.", "Designed so mixed teams solve a real cross-functional problem together."),
        ("bank", "sky", "Financial services", "Clearer Writing, Faster Decisions",
         "Long reports and unclear emails slow approvals and create rework.", "Analysts, team leaders and managers who write for decision-makers.",
         "Business Writing with Writing Effective Emails.", "Designed so participants rewrite live documents with shared templates."),
        ("house", "orange", "Tourism &amp; hospitality", "One Service Standard for Every Guest",
         "Guest experience differs from shift to shift, and complaints take too long to close.", "Front-office, guest-relations and service staff with their supervisors.",
         "Delivering Service Excellence, then Handling Difficult Customers.", "Designed so staff practise real complaint cases and agree one standard.")]
for c in ["Teamwork Communication", "Creative Problem Solving Skills", "Business Writing", "Writing Effective Emails", "Delivering Service Excellence", "Handling Difficult Customers"]:
    assert c in BY_NAME, c
PROWS = [("target", "magenta", "Challenge"), ("people", "sky", "Audience"), ("gears", "sky", "Solution"), ("plant", "leaf", "Application")]
def case(icon, t, sector, nm, *vals):
    dl = "".join(f"<div><dt>{SD(ri, rt, 22)}{rk}</dt><dd>{v}</dd></div>" for (ri, rt, rk), v in zip(PROWS, vals))
    return (f'<li class="klw-card cr-case"{cv(t)}><div class="cr-case__h">{hills("cr-hills cr-hills--case")}<span class="cr-case__ic">{LI(icon, 72, "#FFFFFF", _mix(TONE[t], "#FFFFFF", .45), _mix(TONE[t], "#003D2E", .55))}</span>'
            f'<span class="cr-case__tag">Example · {sector}</span><h3>{nm}</h3></div><dl>{dl}</dl></li>')
sec("practice", head("Example programmes", "Corporate Training in Practice", "How a programme can be shaped around an organisation’s challenge. These are illustrations of the approach, not case studies.")
    + '<ul class="cr-g3 cr-cases">' + "".join(case(*p) for p in prac) + "</ul>")

# ================================================================ §18 INSIGHTS: 5 tinted cards in a row (icon · title · line), no links
ins = [("plant", "leaf", "#EAF6EB", "Skills Fade Without Practice", "Learning sticks when people use it at work within days."),
       ("target", "sky", "#E6F1FB", "Focused Beats General", "A practical course on one clear skill does more than an overview."),
       ("people", "orange", "#FDF3E4", "Teams Learn Faster Together", "Training a whole team builds a shared language and habits."),
       ("summit", "purple", "#F3ECFA", "Managers Make It Stick", "When managers follow up, new skills become everyday practice."),
       ("chart", "magenta", "#FBEFF6", "Context Changes Application", f"Good practice holds; how it is applied depends on {COUNTRY}’s workplaces.")]
sec("insights", head("Insights", "Ideas That Shape Our Programmes", "Five ideas we design every course around, whatever the topic, the team or the format.")
    + '<ul class="cr-ins5">' + "".join(f"<li class='klw-card cr-ins' style='--c:var(--{TV[t]});--tint:{bg}'>{bic(i, t, 48, bg)}<h3>{a}</h3><p>{b}</p></li>" for i, t, bg, a, b in ins) + "</ul>")

# ================================================================ §19 MORE WAYS TO TRAIN: the leadership related cards (pastel Style D banner) → the site's 3 other hubs, one row of three
rel = [("crown", "leaf", f"Leadership Training Courses in {COUNTRY}", "Leadership courses for every level, in one place.", LEAD),
       ("gears", "sky", f"Customized Corporate Training in {COUNTRY}", "Programmes built around your organisation’s goals.", CUSTOM),
       ("lectern", "orange", f"Lunch Talks in {COUNTRY}", "Short, focused talks for busy teams at lunch time.", LUNCH)]
def rpal(t):
    return ca.palette(_mix(TONE[t], "#FFFFFF", .16), _mix(TONE[t], "#FFFFFF", .42), glyph=TONE[t], glyph2=_mix(TONE[t], "#FFFFFF", .55))
sec("related", head("More ways to train", f"Explore More Training in {COUNTRY}", "Leadership courses, programmes built around your organisation, and short talks for busy teams.")
    + '<ul class="cr-g3 cr-rels">' + "".join("<li>" + link(u, f'{ca.banner(i, rpal(t), "waves")}<span class="cr-rel__b"><span class="cr-rel__t"><h3>{a}</h3><p>{b}</p></span><span class="cr-rel__go">{I("arrow", 20)}</span></span>', "klw-card cr-rel", t) + "</li>"
                                           for i, t, a, b, u in rel) + "</ul>")

# ================================================================ §20 FAQ: exactly 10, two columns of five, each question in its group's colour + a plain row (Q7, U39)
QA = [
 ("What is corporate training?", "Corporate training is practical learning for employees, delivered for an organisation, that builds the skills people use at work: communication, customer service, teamwork, problem solving, leadership and more."),
 ("Which courses do you offer?", f"{N} courses in {NC} categories, from career and communication skills to sales, strategy tools and leadership. Use the course directory above to browse a category or search for a topic."),
 ("Who is corporate training for?", "Anyone in your organisation: new starters, front-line and support staff, specialists, team leaders and senior managers. Courses can run for one team or for groups from several departments."),
 ("How do I choose the right course?", "Start with the problem you want to solve and the people involved. Tell us about them through our Contact page and we will recommend the courses and format that fit."),
 ("Can several courses be combined into one programme?", "Yes. Courses from different categories can be combined into one programme over several sessions, for example communication, teamwork and customer service for a front-line team."),
 ("Can you customise a course?", "Yes. Every course can be contextualised to meet your organisation’s training needs, with examples, scenarios and activities from your industry, and aligned to your goals."),
 ("Is live online training as effective as onsite?", "Our courses are available both online and face to face, and both are live and interactive. Onsite suits teams who can meet in one place; live online suits teams spread across locations. Blended programmes combine the two."),
 ("What is the difference between a lunch talk and a course?", "A lunch and learn talk is a short, focused session, typically lasting 60 to 90 minutes; a course runs from half a day to five days, with more depth, practice and action planning."),
 (f"Where do you deliver corporate training in {COUNTRY}?", f"Onsite at your premises or a venue of your choice in San José, Alajuela, Cartago, Heredia, Liberia and other places across {COUNTRY}, or live online wherever your teams work."),
 ("How do we get a quotation?", "Send us your requirements, team size and preferred format through our Contact page. We will get back to you in less than 1 working day with recommendations and a tailored proposal.")]
assert len(QA) == 10
FAQT = ["leaf"] * 3 + ["sky"] * 2 + ["purple"] * 3 + ["orange"] * 2
def faq(k, q, a):
    return (f'<details class="klw-faq mc-faq" name="mc-faq"{cv(FAQT[k - 1])}><summary><span class="mc-qn">{k:02d}</span><span>{q}</span><span class="mc-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("FAQ", "Questions Companies Ask About Corporate Training", f"Quick answers to common questions about our corporate training in {COUNTRY}, from course options to delivery.")
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>"
    + gband("chat", "Still have a question?", "Our team will help you choose the right course and format.", "Ask a Question", CONTACT),
    "klw-sec mc-faqsec")

# ================================================================ §21 CTA: deep green, the copy left, BG-01 on the right fading into the green (U27), white + outline buttons (no arrows, U32), the 4 service points
serv = [("clock", "Fast Response", "A reply within 1 working day"), ("layers", "Tailored Recommendations", "Courses matched to your goals"),
        ("calendar", "Flexible Delivery", "Onsite, online or blended"), ("headset", "End-to-End Support", "From planning to follow-up")]
sec("cta", f'''<div class="cr-cta__ph" data-img="BG-01">{pic("BG-01", "60% 55%")}</div>
<div class="klw-wrap cr-cta__in"><div class="cr-cta__copy"><p class="cr-eye cr-eye--dark">Start the conversation</p><h2>Build a More Capable Team Across {COUNTRY}</h2>
<p class="cr-cta__p">Tell us what your people need to do better, and we’ll recommend the courses, format and duration that fit your team.</p>
<div class="cr-btns cr-ctas"><a class="cr-btn cr-btn--white" href="{CAT}">Explore All {N} Courses</a>{ext(CONTACT, "Get a Recommendation", "cr-btn cr-btn--ghost")}</div>
</div></div>
<div class="cr-servbar"><div class="klw-wrap"><ul class="cr-serv">{"".join(f"<li>{LI(i, 32, '#F6C343', '#FBE29A', '#003D2E')}<span><b>{x}</b><small>{d}</small></span></li>" for i, x, d in serv)}</ul></div></div>''',
    "klw-sec cr-cta", wrap=False)

# ---------------------------------------------------------------- order: the checklist's 21 (section-map.md); no enquiry section
ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="mc-([a-z]+)"', h).group(1)
assert [_id(h) for h in H] == ORDER, [_id(h) for h in H]
# U37 + U38: the leadership page's section tones (its PANEL), never the same as a neighbour
PANEL = {"problems": "m", "catalogue": "b", "compare": "c", "skills": "m", "local": "b", "formats": "c", "facilitators": "m",
         "practice": "k", "related": "b"}
H[:] = [h.replace('class="klw-sec', f'class="klw-sec cr-panel cr-panel--{PANEL[_id(h)]}', 1) if _id(h) in PANEL else h for h in H]
_k = [PANEL.get(i, "h" if i == "hero" else "d" if i == "cta" else "p") for i in ORDER]
assert all(a != b for a, b in zip(_k, _k[1:])), _k

# ================================================================ this page's own layer (what the leadership page has no part for)
OWN = r"""
/* ---------------------------------------------------------------- Costa Rica corporate mother page (2026-12-16): only what the leadership page has no part for */
.mc-page .mc-acc{font-style:normal;color:#00543E}
.mc-page .mc-inl{display:inline;font-size:inherit;font-weight:600;color:#00543E;text-decoration:underline;text-underline-offset:3px}
.mc-page .cr-pc .mc-pcat{display:block;margin-top:2px;font-size:12.5px;font-weight:600;line-height:1.3;color:var(--c)}
/* §5 the course directory (section-map.md row 5) in Costa Rica's deep green and orange (DESIGN.md → DIR):
   the search beside the heading, the category list left (it sets the height), compact numbered cards paged sideways, the pager */
.mc-page #mc-catalogue{--dg:@pick@;--dg2:@pick2@;--dnum:@num@;--dpill:@pill@;--dline:@line@;--dease:cubic-bezier(.2,.7,.2,1)}
.mc-page .mc-dirhead{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:18px 32px;margin:0 0 26px}
.mc-page .mc-dirhead .cr-head{flex:1 1 520px;margin:0}
.mc-page .mc-sform{flex:0 1 440px;min-width:0;max-width:100%;display:flex;align-items:center;gap:10px;height:56px;box-sizing:border-box;margin:0;padding:0 6px 0 16px;border:1px solid var(--dline);border-radius:12px;background:#fff;box-shadow:0 10px 24px -18px rgba(0,84,62,.45);transition:border-color .2s var(--dease),box-shadow .2s var(--dease)}
.mc-page .mc-sform>svg{flex:none;color:var(--dg)}
.mc-page .mc-sform input[type=search]{-webkit-appearance:none;appearance:none;flex:1 1 0%;min-width:0!important;width:0!important;height:44px!important;margin:0!important;padding:0 4px!important;border:0!important;border-radius:0!important;background:transparent!important;box-shadow:none!important;font-family:"Inter",sans-serif!important;font-size:16px!important;line-height:normal!important;color:#0B1B2B!important;outline:0}
.mc-page .mc-sform input[type=search]::placeholder{color:#7A8290;opacity:1}
.mc-page .mc-sform input[type=search]::-webkit-search-cancel-button{-webkit-appearance:none;display:none}
.mc-page .mc-sform:focus-within{border-color:var(--dg);box-shadow:0 0 0 4px rgba(0,84,62,.14)}
.mc-page .mc-sform button{flex:none;height:44px;margin:0;padding:0 24px;border:0;border-radius:9px;background:var(--dg);color:#fff;font:700 15px/1 "Inter",sans-serif;cursor:pointer;transition:background-color .2s var(--dease)}
.mc-page .mc-sform button:hover{background:var(--dg2)}
.mc-page .mc-sform button:focus-visible{outline:2px solid var(--dg);outline-offset:2px}
.mc-page .mc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.mc-page .mc-dir{display:grid;grid-template-columns:280px minmax(0,1fr);gap:22px;align-items:stretch}
.mc-page .mc-side{align-self:start;display:grid;gap:8px;margin:0;padding:12px;list-style:none;border:1px solid var(--dline);border-radius:16px;background:#fff;box-shadow:0 12px 26px -20px rgba(11,27,43,.45)}
.mc-page .mc-side>li{margin:0;padding:0}
.mc-page .mc-fb{display:grid;grid-template-columns:22px minmax(0,1fr) auto;align-items:center;gap:12px;width:100%;margin:0;padding:10px 12px;border:0;border-radius:10px;background:transparent;color:#0B1B2B;font:600 14px/1.3 "Inter",sans-serif;text-align:left;cursor:pointer;transition:background-color .2s var(--dease),color .2s var(--dease)}
.mc-page .mc-fb svg{color:var(--dg)}
.mc-page .mc-fb b{min-width:30px;padding:2px 8px;border-radius:999px;background:var(--dpill);font-size:12.5px;font-weight:700;text-align:center;color:#5B6470}
.mc-page .mc-fb:hover{background:var(--dpill)}
.mc-page .mc-fb.is-on{background:var(--dg);color:#fff}
.mc-page .mc-fb.is-on svg{color:#fff}
.mc-page .mc-fb.is-on svg [fill="#fff"]{fill:var(--dg)}
.mc-page .mc-fb.is-on svg [stroke="#fff"]{stroke:var(--dg)}
.mc-page .mc-fb.is-on b{background:rgba(255,255,255,.18);color:#fff}
.mc-page .mc-fb:focus-visible{outline:2px solid var(--dg);outline-offset:2px}
.mc-page .mc-listwrap{display:flex;flex-direction:column;min-width:0;min-height:0;contain:size}
.mc-page .mc-list{flex:1 1 0%;min-height:0;display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 20px) / 3);grid-template-rows:repeat(11,minmax(0,1fr));gap:10px;align-content:stretch;margin:0;padding:4px 2px;list-style:none;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-padding-left:2px;scrollbar-width:none}
.mc-page .mc-list::-webkit-scrollbar{display:none}
.mc-page .mc-list:focus-visible{outline:2px solid var(--dg);outline-offset:2px}
.mc-page .mc-list>li{min-height:0;margin:0;padding:0;scroll-snap-align:start}
.mc-page .mc-list>li[hidden]{display:none}
.mc-page .mc-c{display:grid;grid-template-columns:40px minmax(0,1fr) 16px;align-items:center;gap:10px;height:100%;box-sizing:border-box;padding:8px 14px;border:1px solid var(--dline);border-radius:12px;background:#fff;color:#0B1B2B!important;font:600 14.5px/1.35 "Inter",sans-serif;text-decoration:none!important;transition:transform .2s var(--dease),box-shadow .2s var(--dease),border-color .2s var(--dease)}
.mc-page .mc-c:hover{transform:translateY(-3px);border-color:color-mix(in srgb,var(--dg) 30%,#fff);box-shadow:0 12px 22px -14px rgba(0,84,62,.45)}
.mc-page .mc-c:focus-visible{outline:2px solid var(--dg);outline-offset:2px}
.mc-page .mc-n{padding-right:10px;border-right:1px solid var(--dline);font-size:15px;font-weight:800;color:var(--dnum);font-variant-numeric:tabular-nums}
/* a long name never takes a third line: the full name stays in the link text and its title */
.mc-page .mc-t{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;line-clamp:2;overflow:hidden}
.mc-page .mc-c>i{width:16px;height:16px;background:var(--dnum);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 5l7 7-7 7'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 5l7 7-7 7'/%3E%3C/svg%3E") center/contain no-repeat;transition:transform .2s var(--dease)}
.mc-page .mc-c:hover>i{transform:translateX(3px)}
.mc-page .mc-empty{margin:12px 0 0;font-size:15px;color:#2B3442}
.mc-page .mc-empty[hidden]{display:none}
.mc-page .mc-reset{display:inline;margin:0;padding:0;border:0;background:none;font:inherit;font-weight:700;color:var(--dg);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.mc-page .mc-dir>.mc-dpager{grid-column:2;margin-top:-10px}
.mc-page .mc-dpager{display:flex;align-items:center;justify-content:space-between;gap:16px}
.mc-page .mc-status{margin:0;font-size:14px;color:#5B6470}
.mc-page .mc-dcount{font-weight:700;color:#0B1B2B}
.mc-page .mc-parr{display:flex;align-items:center;gap:14px}
.mc-page .mc-dpager.is-one .mc-parr{visibility:hidden}
.mc-page .mc-pgprev,.mc-page .mc-pgnext{display:grid;place-items:center;width:42px;height:42px;margin:0;padding:0;border:1px solid var(--dline);border-radius:10px;background:#fff;color:var(--dg);cursor:pointer;transition:border-color .2s var(--dease),background-color .2s var(--dease)}
.mc-page .mc-pgprev:hover:not(:disabled),.mc-page .mc-pgnext:hover:not(:disabled){border-color:var(--dg);background:#E6F3E8}
.mc-page .mc-pgprev:disabled,.mc-page .mc-pgnext:disabled{opacity:.4;cursor:default}
.mc-page .mc-pgprev:focus-visible,.mc-page .mc-pgnext:focus-visible{outline:2px solid var(--dg);outline-offset:2px}
.mc-page .mc-pdots{display:flex;align-items:center;gap:8px}
.mc-page .mc-pdots button{width:9px;height:9px;margin:0;padding:0;border:0;border-radius:99px;background:#CFD9D5;cursor:pointer;transition:background-color .2s var(--dease),width .2s var(--dease)}
.mc-page .mc-pdots button.is-on{width:30px;background:var(--dg)}
.mc-page .mc-pdots button:focus-visible{outline:2px solid var(--dg);outline-offset:2px}
.mc-page .mc-pg{min-width:110px;font:700 14px/1.2 "Inter",sans-serif;text-align:center;color:#0B1B2B}
@container klw (max-width:1150px){.mc-page .mc-list{grid-auto-columns:calc((100% - 10px) / 2)}}
@container klw (max-width:900px){
 .mc-page .mc-sform{flex:1 1 100%}
 .mc-page .mc-dir{grid-template-columns:minmax(0,1fr)}
 .mc-page .mc-dir>.mc-dpager{grid-column:auto;margin-top:0}
 .mc-page .mc-listwrap{contain:none}
 .mc-page .mc-side{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* phones and small tablets: the categories are one row that scrolls sideways */
@container klw (max-width:767px){
 .mc-page .mc-side{display:flex;flex-wrap:nowrap;gap:8px;padding:8px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin}
 .mc-page .mc-side>li{flex:none;scroll-snap-align:start}
 .mc-page .mc-fb{width:auto;white-space:nowrap;grid-template-columns:20px auto auto;border:1px solid var(--dline)}
 .mc-page .mc-fb.is-on{border-color:transparent}}
@container klw (max-width:640px){
 .mc-page .mc-list{grid-auto-columns:100%}
 .mc-page .mc-dpager{flex-direction:column;gap:6px}
 .mc-page .mc-status{text-align:center}}
/* ---------------------------------------------------------------- Tweaks 1 (user, 2026-12-16; review-notes.md) */
/* 1 · the hero photo never crops anyone: over 1100px the box is never taller than the photo's own shape (height =
   min(the hero, width / 2.33)), so its whole width always shows; the left fade 45% long (U27) so the first person stays
   clear, a soft foot when the box ends above the hero's foot; the box starts 20px right of the H1 (the wrap's left edge
   + the H1's width, ≈ 10.1 × its clamp(34px,3.5cqw,50px) size: kti.layoutAt headingOverPhoto); 768–1100px a banner over
   the copy, the whole photo, no fade */
@container klw (min-width:1101px){
 .mc-page .cr-hero__ph{--phw:min(60cqw,calc(100cqw - max(24px,50cqw - 596px) - min(35.5cqw,506px) - 20px));width:var(--phw);bottom:auto;height:min(100%,calc(var(--phw) / 2.33));-webkit-mask-image:linear-gradient(90deg,@FADE@),linear-gradient(180deg,#000 calc(100% - 110px),transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,@FADE@),linear-gradient(180deg,#000 calc(100% - 110px),transparent);mask-composite:intersect}
 .mc-page .cr-hero__ph img{object-position:100% 40%!important}}
@container klw (min-width:768px) and (max-width:1100px){
 .mc-page .cr-hero__ph{position:relative;inset:auto;width:auto;height:auto;margin:0 24px 28px;aspect-ratio:7/3;border-radius:16px;overflow:hidden;-webkit-mask-image:none;mask-image:none}
 .mc-page .cr-hero__ph img{object-position:100% 40%!important}
 .mc-page .cr-hero__copy{max-width:680px}}
/* 2 · problem headings: two lines (the copy is shorter) */
/* 3–4 · popular courses: every card the same size; the line sits right under the title (no shared title row), the
   audience | delivery row and View Course at the foot */
.mc-page .cr-fcs{grid-auto-rows:1fr;row-gap:16px}
.mc-page .cr-fcs>li{display:flex;grid-row:auto;grid-template-rows:none;margin:0}
.mc-page .cr-fc{grid-row:auto;grid-template-rows:auto auto auto 1fr auto;width:100%;box-sizing:border-box}
.mc-page .cr-fc__m{align-self:end;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.mc-page .cr-fc__m>span{white-space:nowrap}
@container klw (max-width:420px){.mc-page .cr-fc{grid-template-rows:none}}
/* 6 · the §11 photo framed on the three people: they stand at 59–80% of its width, so the crop sits at 90% and the
   photo is drawn 1.4× from the box centre (still sharper than 1:1 at every width) */
.mc-page .cr-local__ph img{transform:scale(1.4);transform-origin:50% 56%}
/* 7 · what you can expect: every item on two lines (one measure, balanced) */
.mc-page .cr-expect li span{max-width:25ch;text-wrap:balance}
"""
for k_, v_ in DIR.items():
    OWN = OWN.replace(f"@{k_}@", v_)
FADE = ",".join(f"rgba(0,0,0,{(x := k / 13) ** 3 * (6 * x * x - 15 * x + 10):.3f}) {45 * x:.1f}%" for k in range(14))   # smootherstep, solid at 45% (U27)
OWN = OWN.replace("@FADE@", FADE)
assert "@" not in re.sub(r"@container", "", OWN), "a DIR value left"

JS = r"""<script>
(function(){
if(window.mcDirInit)return;window.mcDirInit=1;
/* the course directory (section-map.md row 5): the corporate mother pages' directory script on this page:
   categories that overlap (a course in two), search over every course (typing goes back to All), numbers per view, ROWS rows
   on wide screens, dots up to 9 pages and "Page n of N" beyond (pages by ceiling), the old toggle's #elementor-tab-title-<n> links */
var sec=document.getElementById('mc-catalogue'),list=sec&&sec.querySelector('.mc-list');if(!list)return;
var ROWS=+list.getAttribute('data-rows')||8,GAP=10;
var items=[].slice.call(list.children),btns=[].slice.call(sec.querySelectorAll('.mc-fb')),q=sec.querySelector('.mc-q'),
 cnt=sec.querySelector('.mc-dcount'),empty=sec.querySelector('.mc-empty'),dots=sec.querySelector('.mc-pdots'),pager=sec.querySelector('.mc-dpager'),
 lp=sec.querySelector('.mc-pgprev'),ln=sec.querySelector('.mc-pgnext'),cat='all',shown=0;
function pages(){var w=list.clientWidth;if(!w)return;var max=list.scrollWidth-w,tot=Math.max(1,Math.ceil((list.scrollWidth-6)/(w+GAP))),cur=max>2&&list.scrollLeft>=max-2?tot:Math.min(tot,Math.round(list.scrollLeft/(w+GAP))+1);
 if(tot>9){var s=dots.querySelector('.mc-pg');if(!s){dots.innerHTML='<span class="mc-pg"></span>';s=dots.firstChild;}s.textContent='Page '+cur+' of '+tot;}
 else{if(dots.children.length!==tot||dots.querySelector('.mc-pg')){dots.innerHTML='';for(var i=0;i<tot;i++){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Page '+(i+1));b.setAttribute('data-p',i);
  b.addEventListener('click',function(){list.scrollTo({left:+this.getAttribute('data-p')*(list.clientWidth+GAP),behavior:'smooth'});});dots.appendChild(b);}}
  [].forEach.call(dots.children,function(b,i){var on=i===cur-1;b.classList.toggle('is-on',on);b.setAttribute('aria-current',on?'true':'false');});}
 lp.disabled=cur===1;ln.disabled=cur===tot;pager.classList.toggle('is-one',tot===1);}
function step(d){list.scrollBy({left:d*(list.clientWidth+GAP),behavior:'smooth'});}
/* narrow screens: rows from the courses shown (at most 8), every view keeping the full list's row height */
var hAll=0,hW=0;
function rows(){if(sec.clientWidth>900){list.style.gridTemplateRows='repeat('+ROWS+',minmax(0,1fr))';return;}
 var li=items.filter(function(x){return !x.hidden;})[0],cols=li?Math.max(1,Math.round((list.clientWidth+GAP)/(li.offsetWidth+GAP))):1,r=Math.min(8,Math.max(1,Math.ceil(shown/cols)));
 if(cat==='all'&&!(q.value||'').trim()){list.style.gridTemplateRows='repeat('+r+',minmax(57px,1fr))';if(items[0]){hAll=items[0].offsetHeight;hW=list.clientWidth;}}
 list.style.gridTemplateRows='repeat('+r+',minmax('+(hW===list.clientWidth?Math.max(57,hAll):57)+'px,1fr))';}
function apply(){var t=(q.value||'').toLowerCase().trim(),vis=[];items.forEach(function(li){var ok=(cat==='all'||(' '+li.getAttribute('data-cat')+' ').indexOf(' '+cat+' ')!==-1)&&(!t||li.textContent.toLowerCase().indexOf(t)!==-1);li.hidden=!ok;if(ok)vis.push(li);});
 var w=vis.length>99?3:2;vis.forEach(function(li,i){var s=String(i+1);while(s.length<w)s='0'+s;li.querySelector('.mc-n').textContent=s;});
 shown=vis.length;rows();list.scrollLeft=0;cnt.textContent=shown;empty.hidden=shown!==0;
 btns.forEach(function(b){var on=b.getAttribute('data-cat')===cat,side=b.closest('.mc-side');b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');
  if(on&&side.scrollWidth>side.clientWidth+4)side.scrollTo({left:b.parentNode.offsetLeft-side.offsetLeft-8,behavior:'smooth'});});pages();}
function pick(c){if(!btns.some(function(b){return b.getAttribute('data-cat')===c;}))return;cat=c;q.value='';apply();}
lp.addEventListener('click',function(){step(-1);});ln.addEventListener('click',function(){step(1);});list.addEventListener('scroll',pages);window.addEventListener('resize',function(){rows();pages();});
btns.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');apply();});});
function srch(){if((q.value||'').trim()&&cat!=='all')cat='all';apply();}
q.addEventListener('input',srch);q.form.addEventListener('submit',function(e){e.preventDefault();srch();});
sec.querySelector('.mc-reset').addEventListener('click',function(){q.value='';cat='all';apply();});
/* the old hub toggle's links (#elementor-tab-title-<n> / #elementor-tab-content-<n>) open their category */
function fromHash(){var m=/^#elementor-tab-(?:title|content)-(\d+)$/.exec(location.hash);if(!m)return;var b=btns.filter(function(x){return x.getAttribute('data-tab')===m[1];})[0];if(!b)return;
 pick(b.getAttribute('data-cat'));setTimeout(function(){var bar=document.getElementById('wpadminbar');window.scrollTo({top:sec.getBoundingClientRect().top+window.pageYOffset-(bar?bar.offsetHeight:0)-10,behavior:'smooth'});},60);}
window.addEventListener('hashchange',fromHash);
apply();fromHash();
})();
</script>"""

# ---------------------------------------------------------------- own class names never reuse a leadership name (CORPORATE-PAGE.md → About the look)
_LEAD = set(re.findall(r"\bml-([a-zA-Z0-9_-]+)", _ref))
_OWNC = set(re.findall(r"\.mc-([a-zA-Z0-9_-]+)", OWN)) - {"page", "l", "faq", "qn", "qc", "h1", "faqsec", "catalogue"}
assert not (_OWNC & _LEAD), sorted(_OWNC & _LEAD)

# ---------------------------------------------------------------- write: ONE html widget (no form: kti.elEncode takes a page without markers as one HTML widget)
CSS = REFCSS.strip() + "\n" + OWN
page = FONTS + f"<style>{CSS}</style>\n" + '<div class="mc-page klw kaf" data-site-footer>\n' + "\n".join(H) + "\n</div>\n" + REFJS + "\n" + JS + "\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|Afghanistan|\bml-|mlInit", body), "placeholder, reference text or a leadership name left"
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != os.path.basename(os.path.dirname(HERE))]
assert not [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", body, re.I)], [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", body, re.I)]
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in page and "<!--kti:el:" not in page and "mc-enquire" not in page
assert "/contact-us/" not in body, "this site's Contact page is /contact/ (/contact-us/ is a 404)"
for a in re.findall(r'<a\b[^>]*href="https?://[^"]*"[^>]*>', body):
    assert 'target="_blank"' in a, a                # every link off the page opens in a new tab
for h in re.findall(r'href="(#[^"]+)"', body):
    assert h[1:] in ids, h
assert len(re.findall(r'class="mc-c"', body)) == N
for c in BY_URL.values():
    assert c["url"] in body, c["name"]              # every course of the catalogue is linked
assert not re.search(r"\d{2,3}[+%]|\b\d{1,3},\d{3}\+|4\.8", re.sub(r"<[^>]+>", " ", body)), "a statistic (none published)"
assert not re.search(r"[\w.]+@(?!knowlesti\.sg)[\w-]+\.\w+", body), "only contact@knowlesti.sg"
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {N} courses in {NC} categories · look from {os.path.relpath(REF, ROOT)} · {len(H)} sections")
