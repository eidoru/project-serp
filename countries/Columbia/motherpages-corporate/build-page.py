#!/usr/bin/env python3
"""Columbia · Corporate mother page ("Corporate Training Courses in Columbia", products/motherpages-corporate).

  python3 -I countries/Columbia/motherpages-corporate/build-page.py [out.html]
  default out: shared/tools/.bridge/out/columbia-motherpages-corporate.html

Stage 2, 2026-12-16 (section map approved, user: "Follow everything from Costa Rica's. But the library/catalogue should
use Qatar's Corporate Mother Pages. Approve and proceed."). An ELEMENTOR site (Astra): ONE HTML widget, no markers, the
wrapper `.mc-page` with data-site-footer (the theme footer is the global KTI footer), NO form (every enquiry button →
the Contact page 220 in a new tab, as the leadership page).
- the LOOK (DESIGN.md): the Columbia leadership mother page, live 8495, section by section in its own final parts (its
  ml- names as mc-). Nothing of its CSS is copied here: its fonts link, stylesheet and page script are read at build time
  from countries/Columbia/motherpages-leadership/reference-8495.html (the live page as served), ml- → mc-; its builder
  is the markup reference; its tones (TONES) are read from its DESIGN.md → Build values;
- the WORDS: section-map.md (the checklist's 21 sections, the leadership page's wording re-written for corporate training
  as a whole, the live hub's facts, Costa Rica's / Greece's / Qatar's picks on the same course set); the COURSES:
  course-catalogue.md (the build's only source, 280 in 14); "Columbia" only in the H1 and in real page titles,
  "Colombia" in the running text; UK spelling;
- this page's own layer (OWN) holds only what the leadership page has no part for: the 280-course directory (§5: Qatar's
  corporate directory, Nigeria's design, in Columbia's green and yellow), category chips where the leadership page shows
  level chips, the search beside the §5 heading, the H1 accent. Every own class is checked against the reference
  (no leadership name reused: Mauritius' lesson).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
CDIR = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_cardart as ca

S = kb.site(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
FOLDER = S.product_dir_country              # "Columbia": the H1 (Q11) and the real page titles
COUNTRY = "Colombia"                        # the running text (Q11)
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
CUSTOM = S.url("customized page")
LUNCH = S.url("lunch talks hub")
LEAD = kb.Site._first_url(kb._rows(S.parts.get("Leadership Mother Page", ""))["live page url"])
CONTACT = SITE + "/contact/"                # DOMAIN.md → Contact (220); no enquiry section (Q8)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"   # as the leadership page (no reviews page here)
ext = kb.ext
X = "mc"
CAT = "#mc-catalogue"

# ---------------------------------------------------------------- the look: the leadership page as served (DESIGN.md → Where the look comes from)
REF = os.path.join(CDIR, "motherpages-leadership", "reference-8495.html")
_ref = open(REF, encoding="utf-8").read()
FONTS = _ref[_ref.index('<link rel="preconnect"'):_ref.index("<style>")].strip() + "\n"
REFCSS = _ref[_ref.index("<style>") + 7:_ref.rindex("</style>")]
REFJS = _ref[_ref.index("<script>", _ref.rindex("</style>")):_ref.rindex("</script>") + 9]
assert ".ml-page" in REFCSS and ".ml-hero__panel" in REFCSS and ".ml-gband" in REFCSS and "details.ml-faq" in REFJS, "reference: the leadership page"
REFCSS, REFJS = re.sub(r"\bml-", "mc-", REFCSS), re.sub(r"\bml-", "mc-", REFJS)

# ---------------------------------------------------------------- palette (DESIGN.md → Build values; the tones from the leadership DESIGN.md)
def _bv(path):
    t = open(path, encoding="utf-8").read()
    return {k: json.loads(v) for k, v in re.findall(r"^\| `(\w+)` \| `(.+?)` \|", t, flags=re.M)}
D = _bv(os.path.join(HERE, "DESIGN.md"))
VARS, ROT, DIR = D["VARS"], D["ROT"], D["DIR"]
TONES = _bv(os.path.join(CDIR, "motherpages-leadership", "DESIGN.md"))["TONES"]
GREEN, YELLOW = VARS["n"], VARS["a"]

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
        if key not in c["cats"]:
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
CAT_IC = {"Career Skills": ("briefcase", "Career Skills"), "Communication Skills": ("chat", "Communication"),
          "Conflict Resolution & Mediation": ("scales", "Conflict Resolution"), "Customer Service": ("headset", "Customer Service"),
          "Facilitation, Teaching & Learning": ("lectern", "Training & Learning"), "Leadership": ("crown", "Leadership"),
          "Mentoring & Coaching": ("plant", "Coaching"), "Marketing": ("megaphone", "Marketing"),
          "Organisational Skills": ("org-chart", "Organisational"), "Personal Development": ("star", "Personal Development"),
          "Problem Solving & Decision Making": ("puzzle", "Problem Solving"), "Sales": ("handshake", "Sales"),
          "Strategy Tools": ("chess", "Strategy Tools"), "Teamwork & Collaboration": ("people", "Teamwork")}
for i, k in enumerate(CATS):
    k["icon"], k["short"] = CAT_IC[k["name"]]
    k["tone"] = ROT[i % len(ROT)]
def cat_of(name, prefer=None):
    ks_ = C(name)["cats"]
    return CK[prefer if prefer in ks_ else ks_[0]]
CITIES = [c.strip() for c in re.sub(r"\s*\([^)]*\)", "", S.field("cities").split(":", 1)[1]).split(",")]
assert len(CITIES) == 38, len(CITIES)

# ---------------------------------------------------------------- photos (stand-ins: section-map.md → Photos; Stage 4 on the user's word)
PHOTOS = {"IMG-01": ("2026/11/21st-century-skills-colombia-after-the-workshop-bogota.webp", 9870, 1672, 941, "100% 75%"),  # §1 hero: anchored right (Tweaks 1)
          "IMG-02": ("2026/11/21st-century-skills-colombia-bogota-eastern-hills.webp", 9868, 1983, 793, "50% 55%"),       # §11 city photo
          "IMG-03": ("2026/11/21st-century-skills-colombia-team-session-medellin.webp", 9869, 1672, 941, "50% 40%")}      # §21 CTA
def pic(slot, cls="mc-img", hero=False):
    """A photo slot (D11: a 1×1 GIF on phones ≤767px, as the leadership page). Stand-in: data-standin."""
    src, mid, w, h, pos = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')

# ---------------------------------------------------------------- the leadership page's markup helpers (its parts, this page's prefix)
LP = {"arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>', "chev": '<path d="M6 9l6 6 6-6"/>', "check": '<path d="M20 6L9 17l-5-5"/>',
      "chevl": '<path d="M15 18l-6-6 6-6"/>', "search": '<circle cx="11" cy="11" r="8"/><path d="M21 21l-4.3-4.3"/>'}
def L(name, size=18, sw=2.2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{LP[name]}</svg>')
def _mix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * t + int(b[i:i + 2], 16) * (1 - t)):02X}" for i in (0, 2, 4))
def I(name, tone, size=40, bg="#fff"):
    """A Style D library icon (shared/icons, kti_cardart) in a tone of the rotation, as the leadership page draws them."""
    g = TONES[tone][0]
    return (f'<svg class="mc-ico" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, _mix(g, "#FFFFFF", .5), bg)}</svg>')
def M(name, size=20):
    """A one-colour library icon (currentColor; its cut-outs white) for the directory's category list."""
    return (f'<svg class="mc-dico" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name]("currentColor", "currentColor", "#fff")}</svg>')
def tint(t):
    return TONES[t][1]
def pill(text, t):
    return f'<span class="mc-pill t-{t}">{text}</span>'
def catchip(name, prefer=None):
    """The leadership page's level chip, as a category chip (the hub has no levels)."""
    k = cat_of(name, prefer)
    return f'<span class="mc-chip t-{k["tone"]}">{I(k["icon"], k["tone"], 16, tint(k["tone"]))}{k["short"]}</span>'
def head(eye, h2, lead=None, center=False):
    return (f'<div class="mc-head{" mc-head--c" if center else ""}"><p class="mc-eye">{eye}</p><h2 class="mc-h2">{h2}</h2>'
            + (f'<p class="mc-lead">{lead}</p>' if lead else "") + "</div>")
def btn(href, text, cls="mc-btn"):
    label = f'{text}{L("arrow", 18)}'
    return f'<a class="{cls}" href="{href}">{label}</a>' if href.startswith("#") else ext(href, label, cls)
def band(icon, tone, title, line, text, href):
    """A card band (D8): pale yellow, icon, title, line, yellow button right; 16px corners (U38), 2–3 sections apart (U39)."""
    return (f'<div class="mc-band"><span class="mc-band__ic">{I(icon, tone, 40, "#FDF2DB")}</span>'
            f'<span class="mc-band__t"><b>{title}</b><span>{line}</span></span>{btn(href, text)}</div>')
def ticks(items, cls="mc-ticks"):
    return f'<ul class="{cls}">' + "".join(f'<li>{L("check", 18, 3)}<span>{x}</span></li>' for x in items) + "</ul>"

H = []
def sec(sid, body, bg="w", cls=""):
    H.append(f'<section id="mc-{sid}" class="mc-section mc-bg-{bg}{(" " + cls) if cls else ""}"><div class="mc-wrap">{body}</div></section>')

# ================================================================ §1 HERO (the leadership hero: green panel with the rounded edge over IMG-01, the white fact strip)
hfacts = [("book", "green", f"{N} Courses", f"In {NC} categories"), ("people", "blue", "Every Team", "Staff to senior leaders"),
          ("monitor", "orange", "3 Formats", "Onsite, virtual or blended"), ("gears", "purple", "Customised", f"For {COUNTRY}n organisations")]
H.append(f'''<section id="mc-hero" class="mc-hero"><div class="mc-hero__ph" data-img="IMG-01"><div class="mc-hero__clip">{pic("IMG-01", "mc-hero__img", hero=True)}</div></div>
<div class="mc-hero__band" aria-hidden="true"></div><div class="mc-hero__panel" aria-hidden="true"></div>
<div class="mc-wrap mc-hero__in"><div class="mc-hero__copy">
<p class="mc-hero__eye">Corporate training for {COUNTRY}n organisations</p>
<h1 class="mc-h1">Corporate Training Courses <span class="mc-h1acc">in {FOLDER}</span></h1>
<p class="mc-hero__sub">Build Skilled Teams. Drive Real Business Results.</p>
<p class="mc-hero__p">Practical training for every level of your organisation: {N}&nbsp;courses in {NC}&nbsp;categories, from communication and customer service to leadership, sales and strategy, delivered onsite across {COUNTRY} or live online.</p>
<div class="mc-btns">{btn(CAT, f"Browse All {N} Courses")}{ext(CONTACT, "Help Me Choose a Course", "mc-btn mc-btn--wline")}</div></div></div>
<div class="mc-wrap mc-hero__fw"><ul class="mc-hfacts">{"".join(f'<li><span class="mc-sq t-{t}">{I(i, t, 30, tint(t))}</span><span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in hfacts)}</ul></div></section>''')

# ================================================================ §2 WHAT IS (copy left, 2 × 2 capability cards right, the facts panel, the centred link)
caps = [("id-badge", "green", "Build Core Skills", "Communication, writing and the everyday skills of effective work."),
        ("people", "red", "Work Better Together", "Teamwork, collaboration and handling conflict constructively."),
        ("headset", "purple", "Serve Customers", "Service, sales and marketing skills that win and keep customers."),
        ("rocket", "blue", "Lead and Improve", "Leadership, strategy, projects and better ways of working.")]
facts = [("trophy", "green", "Best For", "Organisations of every size"), ("target", "orange", "Common Goals", "Skilled people, better results"),
         ("people", "blue", "Who Attends", "New starters to senior leaders"), ("hourglass", "red", "Typical Duration", "Half a day to 5 days"),
         ("calendar", "purple", "Delivery Options", "Onsite, online or blended"), ("gears", "teal", "Customisation", "Your organisation’s needs")]
sec("what", f'''<div class="mc-what"><div class="mc-what__copy">{head("Corporate training explained", "What Is Corporate Training for Organisations?")}
<p>Corporate training develops the skills your people use every day: how they communicate, serve customers, work in teams, solve problems and lead.</p>
<p>Each course is practical and interactive, built around realistic workplace situations in {COUNTRY}, so participants leave with tools they can use the next working day.</p>
<p>Every course can be contextualised to your organisation’s training needs and runs at your offices, live online or as a blend of both, from a half-day workshop to a five-day programme.</p></div>
<ul class="mc-caps">{"".join(f'<li class="mc-card mc-cap t-{t}"><span class="mc-sq">{I(i, t, 30, tint(t))}</span><h3>{h}</h3><p>{q}</p></li>' for i, t, h, q in caps)}</ul></div>
<ul class="mc-facts">{"".join(f'<li class="t-{t}"><span class="mc-sq mc-sq--s">{I(i, t, 24, tint(t))}</span><span><b>{h}</b>{q}</span></li>' for i, t, h, q in facts)}</ul>
<p class="mc-more"><a class="mc-link" href="{CAT}">Available courses: {N} courses across {NC} categories{L("arrow", 18)}</a></p>''', "w")

# ================================================================ §3 PROBLEMS (6 white cards: icon square + tag, question, 2-line line, the slim course footer) + the card band
probs = [("pen", "green", "Write", "green", "Are emails and reports long, and nobody acts on them?", "Write clear, concise messages that get read and acted on.", "Writing Effective Emails"),
         ("headset", "orange", "Serve", "yellow", "Are complaints rising, with front-line staff unsure how to respond?", "Give front-line teams the words and the calm to turn complaints around.", "Handling Difficult Customers"),
         ("people", "blue", "Collaborate", "blue", "Do teams work in silos and pass problems between departments?", "Share information, plan together and solve problems as one team.", "Teamwork Communication"),
         ("hourglass", "purple", "Organise", "purple", "Is everyone busy, yet deadlines still slip?", "Build habits for planning, prioritising and finishing what matters.", "Personal Productivity"),
         ("scales", "red", "Resolve", "red", "Is tension between colleagues draining the team?", "Handle disagreement early, fairly and constructively.", "Dealing with Workplace Conflict"),
         ("crown", "teal", "Lead", "green", "Were strong performers promoted without managing people before?", "Build the confidence to delegate, give feedback and lead a team.", "Learning to Lead")]
assert len({cat_of(c)["key"] for *_, c in probs}) == 6, "6 different categories (checklist §3)"
def prob(i, t, tag, tt, q, line, c):
    return (f'<li class="mc-card mc-prob t-{t}"><div class="mc-prob__top"><span class="mc-sq">{I(i, t, 30, tint(t))}</span><span class="mc-pill t-{tt}">{tag}</span></div>'
            f'<h3>{q}</h3><p>{line}</p>'
            + ext(C(c)["url"], f'<span class="mc-prob__l"><small>Recommended course</small><b>{c}</b></span><span class="mc-prob__go">{L("arrow", 16)}</span>', "mc-prob__c") + "</li>")
sec("problems", head("Start with the business need", "What Are You Trying to Improve in Your Team?",
                     "Pick the challenge that sounds most like your team today; each one points to a course that tackles it.")
    + f'<ul class="mc-g3 mc-probs">{"".join(prob(*p) for p in probs)}</ul>'
    + band("star", "yellow", "Not sure which course is right?", "Tell us about your team’s goals and we’ll recommend the courses that fit.", "Get a Recommendation", CONTACT), "o")

# ================================================================ §4 POPULAR (the leadership featured card: tinted header + large icon + the category pill, title, line, meta, "View Course →")
pop = [("pen", "green", "Business Writing", "Clear, concise writing that gets read and acted on.", "All staff"),
       ("headset", "blue", "Delivering Service Excellence", "Service standards customers notice and remember.", "Front-line teams"),
       ("hourglass", "red", "Time Management", "Plan, prioritise and protect time for the work that matters.", "All staff"),
       ("kanban", "purple", "Project Management Skills", "Plan, run and deliver projects on time and on budget.", "Project teams"),
       ("network", "orange", "Team Building", "Build trust and stronger working relationships in a team.", "Whole teams"),
       ("handshake", "teal", "Sales Skills", "Prospect, present and close with a clear sales process.", "Sales teams")]
POP_CAT = {"Project Management Skills": "c9"}    # listed under Leadership and Organisational Skills: shown as Organisational
assert len({cat_of(c, POP_CAT.get(c))["key"] for _, _, c, *_ in pop}) == 6, "6 different categories (checklist §4)"
def fcard(i, t, c, line, aud):
    k = cat_of(c, POP_CAT.get(c))
    inner = (f'<span class="mc-fc__h">{I(i, t, 84, tint(t))}<span class="mc-pill t-{t}">{k["short"]}</span></span>'
             f'<span class="mc-fc__b"><b>{c}</b><small>{line}</small>'
             f'<span class="mc-fc__f"><span class="mc-meta"><span>{I(k["icon"], t, 16)}{k["short"]}</span><span>{I("people", t, 16)}{aud}</span></span>'
             f'<span class="mc-go">View Course{L("arrow", 16)}</span></span></span>')
    return "<li>" + ext(C(c)["url"], inner, f"mc-card mc-fc t-{t}") + "</li>"
sec("featured", head("Most requested", f"Popular Corporate Training Courses in {COUNTRY}",
                     f"Six courses organisations in {COUNTRY} ask for most, one from each of six categories.")
    + f'<ul class="mc-g3">{"".join(fcard(*f) for f in pop)}</ul>', "w")

# ================================================================ §5 CATALOGUE: Qatar's corporate directory (Nigeria's design; CORPORATE-PAGE.md → About the categories) in
# Columbia's colours: the search beside the heading; All + the 14 categories as a list on the left (icon, name, count, the chosen
# one deep green); every course once, A–Z, as compact numbered cards, 3 columns × ROWS rows paged sideways; the count + pager
# under the course column; phones: the categories one scrolling row. The old toggle's links #elementor-tab-title-<tab> open it.
ROWS = max(8, round((NC + 1) * 0.75))
side = (f'<li><button type="button" class="mc-dfb is-on" data-cat="all" aria-pressed="true">{M("layers")}<span>All courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="mc-dfb" data-cat="{k["key"]}" data-tab="{k["tab"]}" aria-pressed="false">'
                  f'{M(k["icon"])}<span>{k["name"].replace("&", "&amp;")}</span><b>{len(k["courses"])}</b></button></li>' for k in CATS))
crows = []
for c in sorted(BY_URL.values(), key=lambda c: c["name"].lower()):
    a_ = ext(c["url"], f'<span class="mc-dn"></span><span class="mc-dt">{c["name"]}</span><i aria-hidden="true"></i>', "mc-dc")   # arrow drawn in CSS
    crows.append(f'<li data-cat="{" ".join(c["cats"])}">' + a_.replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
SFORM = (f'<form class="mc-dform" role="search"><label class="mc-dsr" for="mc-dq">Search the {N} courses</label>{L("search", 20)}'
         f'<input id="mc-dq" class="mc-dq" type="search" placeholder="Search courses…" autocomplete="off" spellcheck="false"><button type="submit">Search</button></form>')
sec("catalogue", f'<div class="mc-dhead">{head("Our complete course list", f"All {N} Corporate Training Courses", f"Every corporate training course we run in {COUNTRY}, A to Z. Choose a category or search, then open any course for its objectives, outline and delivery options.")}{SFORM}</div>'
    + f'''<div class="mc-dir"><ul class="mc-dside" aria-label="Course categories">{side}</ul>
<div class="mc-dwrap"><ol class="mc-dlist" tabindex="0" aria-label="Corporate training courses" data-rows="{ROWS}">{"".join(crows)}</ol>
<p class="mc-dempty" hidden>No course matches your search. <button type="button" class="mc-dreset">Show all {N} courses</button></p></div>
<div class="mc-dpager"><p class="mc-dstatus" aria-live="polite">Showing <b class="mc-dcount">{N}</b> of {N} courses</p><div class="mc-darr"><button type="button" class="mc-pgprev" aria-label="Previous courses" disabled>{L("chevl", 20, 2.4)}</button><span class="mc-ddots" role="group" aria-label="Pages of courses"></span><button type="button" class="mc-pgnext" aria-label="Next courses">{L("arrow", 20, 2.4)}</button></div></div></div>''', "o")

# ================================================================ §6 PATHWAYS (3 tinted cards, parts on shared rows, 3 numbered courses each; no level ladder) + the card band
paths = [("id-badge", "green", "Every Employee", "Strong everyday foundations for new starters, support staff and specialists in every function.", "book", "Core Skills",
          ["Active Listening", "Business Etiquette", "Goal Setting Skills"]),
         ("people", "blue", "Teams &amp; Front-Line Staff", "Better teamwork and service for teams in the office, on the floor or online.", "headset", "Team Skills",
          ["Team Building", "Resolving Team Conflict", "Delivering Service Excellence"]),
         ("crown", "red", "Managers &amp; Leaders", "Lead people and steer change, for supervisors, managers and heads of department.", "rocket", "Leadership",
          ["Transforming a Manager to Leader", "Performance Management", "Leading Effective Change"])]
def path(i, t, h, p, fi, group, cs):
    rows = "".join(f'<li><span class="mc-num">{n}</span>' + ext(C(c)["url"], f'<span>{c}</span>{L("arrow", 16)}', "mc-path__c") + "</li>" for n, c in enumerate(cs, 1))
    return (f'<li class="mc-path t-{t}"><div class="mc-path__top"><span class="mc-sq">{I(i, t, 30, "#fff")}</span><h3>{h}</h3></div><p>{p}</p>'
            f'<span class="mc-focus">{I(fi, t, 20, _mix(TONES[t][0], tint(t), .22))}{group}</span><ol>{rows}</ol></li>')
sec("pathways", head("Find your starting point", "Who It’s For and Where to Start",
                     "Every group in your organisation has a clear place to begin, with three courses to start from. Leaders and managers also have a page of their own: "
                     + ext(LEAD, f"Leadership Training Courses in {FOLDER}", "mc-link mc-inl") + ".")
    + f'<ul class="mc-g3 mc-paths">{"".join(path(*p) for p in paths)}</ul>'
    + band("compass", "orange", "Not sure where to start?", "Tell us about your people and their roles, and we’ll suggest a starting point for each group.", "Get a Recommendation", CONTACT), "w")

# ================================================================ §7 COMPARE (tinted column heads with icons, row labels left; phones: 4 stacked cards)
cmp = [("Business Writing", "pen", "green", "Reports, emails and proposals are long or unclear.", "Write clear, concise documents that get read and acted on.", "Anyone who writes at work."),
       ("Delivering Service Excellence", "headset", "purple", "Service is uneven or complaints are rising.", "Set service standards customers notice and remember.", "Front-line and customer-facing teams."),
       ("Time Management", "hourglass", "blue", "Deadlines slip and priorities blur.", "Plan, prioritise and protect time for the work that matters.", "Busy professionals at any level."),
       ("Creative Problem Solving Skills", "bulb", "orange", "The usual fixes no longer work.", "Generate and test fresh ideas to solve stubborn problems.", "Teams facing recurring problems.")]
assert len({cat_of(c)["key"] for c, *_ in cmp}) == 4, "4 different categories (checklist §7)"
RQ = ["Category", "When to Choose", "Main Purpose", "Best For"]
def cval(k, c, *v):
    return catchip(c) if k == 0 else v[k - 1]
thead = '<tr><th scope="col" class="mc-cmp__corner">Compare</th>' + "".join(
    f'<th scope="col" class="t-{t}">' + ext(C(c)["url"], f'{I(i, t, 34, tint(t))}<span>{c}</span>') + "</th>" for c, i, t, *_ in cmp) + "</tr>"
tbody = "".join(f'<tr><th scope="row">{rk}</th>' + "".join(f"<td>{cval(k, c, *v)}</td>" for c, i, t, *v in cmp) + "</tr>" for k, rk in enumerate(RQ))
cards = "".join(f'<li class="mc-card mc-cmpc t-{t}">' + ext(C(c)["url"], f'{I(i, t, 34, tint(t))}<b>{c}</b>', "mc-cmpc__h") + "<dl>"
                + "".join(f"<div><dt>{rk}</dt><dd>{cval(k, c, *v)}</dd></div>" for k, rk in enumerate(RQ)) + "</dl></li>" for c, i, t, *v in cmp)
sec("compare", head("Shortlist with confidence", "Compare Popular Courses", "Four of our most requested courses side by side, so you can match the course to the need.")
    + f'<div class="mc-cmp"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="mc-cmpcs">{cards}</ul>', "o")

# ================================================================ §8 JOURNEY (5 white step cards with chevrons, the cream Outcomes panel, the green card band)
steps = [("magnifier", "green", "Assess", "Find the skills your teams need most and where the gaps are."),
         ("id-badge", "orange", "Build", "Strengthen core skills: communication, productivity and focus."),
         ("people", "teal", "Collaborate", "Work better together across teams, functions and with customers."),
         ("gears", "blue", "Apply", "Use the new tools on real work, with practice and feedback."),
         ("rocket", "purple", "Sustain", "Turn new skills into habits that keep improving after the course.")]
outs = [("Clearer communication", "Messages that get read and acted on"), ("Consistent service", "The same standard for every customer"),
        ("On-time delivery", "Better planning and follow-through"), ("Stronger teamwork", "Fewer problems passed between teams"),
        ("Sounder decisions", "Choices based on evidence"), ("Growing skills", "Practice that carries on after the course")]
sec("journey", head("From skills to capability", "Capability Development Journey", "People grow step by step, from strong everyday skills to lasting improvement across the organisation.")
    + '<ol class="mc-jsteps">' + "".join(f'<li class="t-{t}"><div class="mc-js__top"><span class="mc-js__n">{n:02d}</span><span class="mc-sq">{I(i, t, 30, tint(t))}</span></div><h3>{h}</h3><p>{p}</p></li>'
                                        for n, (i, t, h, p) in enumerate(steps, 1)) + "</ol>"
    + f'<div class="mc-outs2"><p class="mc-outs2__h"><span class="mc-sq t-yellow">{I("trophy", "yellow", 30, tint("yellow"))}</span><span><b>Your people become better able to</b>What each course is designed around; results depend on each organisation.</span></p><ul class="mc-ticks">'
    + "".join(f'<li>{L("check", 18, 3)}<span><b>{a}</b><small>{b}</small></span></li>' for a, b in outs) + '</ul></div>'
    + f'<div class="mc-gband"><span class="mc-gband__t"><b>From Knowledge to Capability.</b><span>Every course is built around practice, so new skills carry into the working week.</span></span>'
      f'{btn(CAT, f"Explore All {N} Courses")}</div>', "w")

# ================================================================ §9 SKILLS (6 tinted cards 3-up, icon left, a group chip each: Core skills · Team skills · Leadership)
GT = {"Core Skills": "green", "Team Skills": "blue", "Leadership": "red"}
skills = [("chat", "blue", "Communication", "Speak, write and present with clarity, and listen so people feel heard.", "Core Skills"),
          ("clock", "orange", "Productivity", "Plan, prioritise and manage time and energy for the work that matters.", "Core Skills"),
          ("people", "green", "Collaboration", "Build trust, share information and solve problems together across teams.", "Team Skills"),
          ("heart", "red", "Customer Focus", "Understand customer needs, handle complaints and serve with consistency.", "Team Skills"),
          ("bulb", "purple", "Problem Solving", "Analyse problems, weigh options and make sound decisions with confidence.", "Leadership"),
          ("crown", "yellow", "Leading People", "Lead and motivate teams, give feedback and steer change at every level.", "Leadership")]
sec("skills", head("What strong teams share", "Skills &amp; Capabilities",
                   f"Six capabilities run through our courses: the everyday skills {COUNTRY}n organisations rely on to serve customers, work well together and deliver results.")
    + '<ul class="mc-g3">' + "".join(f'<li class="mc-skill t-{t}">{I(i, t, 48, tint(t))}<div><h3>{h}</h3><p>{p}</p><span class="mc-chip t-{GT[g]}">{g}</span></div></li>'
                                     for i, t, h, p, g in skills) + "</ul>", "o")

# ================================================================ §10 APPLICATIONS (department cards: tinted head, 2-line line, 3 one-line ticks) + the card band
apps = [("gears", "orange", "Operations", "Smoother processes, clearer procedures and better quality.",
         ["Run meetings that decide things", "Solve problems with simple tools", "Write clear procedures"]),
        ("column-chart", "blue", "Sales &amp; Marketing", "A repeatable sales process and campaigns that reach customers.",
         ["Build a clear sales process", "Negotiate and close well", "Plan campaigns and market online"]),
        ("headset", "green", "Customer Service", "Consistent service and calm handling of complaints.",
         ["Set one service standard", "Handle difficult customers", "Build loyalty and repeat business"]),
        ("heart", "red", "HR &amp; People", "Onboarding, performance and a respectful workplace.",
         ["Onboard new staff well", "Manage performance and feedback", "Train the trainers in-house"]),
        ("kanban", "purple", "Project Teams", "Projects planned well, delivered on time and kept on track.",   # Tweaks 2 (user: "2 lines please")
         ["Plan and deliver on time", "Work across functions", "Keep stakeholders aligned"]),
        ("crown", "teal", "Management", "Managers who lead people, decisions and change.",
         ["Lead and motivate teams", "Coach and give feedback", "Lead change and strategy"])]
assert max(len(x) for *_, b in apps for x in b) <= 34
sec("applications", head("Where it applies", "Workplace Applications", "New skills show up in every function. Here is how they apply in the teams our clients most often train.")
    + '<ul class="mc-g3 mc-apps">' + "".join(f'<li class="mc-card mc-app t-{t}"><div class="mc-app__h"><span class="mc-sq">{I(i, t, 30, "#fff")}</span><h3>{h}</h3></div><p>{p}</p>{ticks(b)}</li>' for i, t, h, p, b in apps) + "</ul>"
    + band("briefcase", "orange", "Discuss your use cases", "Tell us which teams you want to develop, and we’ll suggest the courses that fit.", "Discuss Your Use Cases", CONTACT), "w")

# ================================================================ §11 IN COLOMBIA (the 4 points as a 2 × 2 list left, IMG-02 right with the 2 fact tiles over its foot; no map, Q9)
loc = [("briefcase", "green", "Industry-Relevant Examples", "Scenarios matched to your sector and your teams’ daily work."),
       ("globe", "orange", "Working Across Cultures", f"Practical tools for the varied teams of {COUNTRY}’s workplaces."),
       ("bank", "red", "Local Workplace Context", "Activities shaped around your organisation and its ways of working."),
       ("map-pin", "blue", "Regional Reach", "Bogotá, Medellín, Cali, Barranquilla, Cartagena and more, or live online.")]
sec("local", head(f"Training in {COUNTRY}", f"Corporate Training in {COUNTRY}", f"Corporate training courses for organisations across {COUNTRY}, onsite at your premises or live online.")
    + '<div class="mc-loc2"><ul class="mc-loc2__l">' + "".join(f'<li class="t-{t}"><span class="mc-sq">{I(i, t, 30, tint(t))}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, t, h, p in loc) + "</ul>"
    + f'<div class="mc-loc2__r"><div class="mc-loc2__ph" data-img="IMG-02">{pic("IMG-02", "mc-loc2__img")}</div><div class="mc-loc2__facts">'
      f'<p class="mc-fact mc-fact--g">{I("book", "sun", 44, GREEN)}<span><b>{N}</b>Corporate Courses</span></p>'
      f'<p class="mc-fact mc-fact--y">{I("map-pin", "green", 44, YELLOW)}<span><b>{len(CITIES)}</b>Cities across {COUNTRY}</span></p></div></div></div>', "m")

# ================================================================ §12 DELIVERY (the timeline across the width, "What You Can Expect": 8 one-line ticks, 4 + 4)
dsteps = [("magnifier", "green", "Understand", "We learn about your goals, your people and the challenges they face."),
          ("pen", "orange", "Contextualise", "We shape examples and activities around your industry and workplace."),
          ("lectern", "blue", "Learn", "Participants gain practical tools from an experienced facilitator."),
          ("dialogue", "purple", "Practise", "Role plays, discussions and exercises let everyone try the skills."),
          ("clipboard", "teal", "Apply", "Each participant leaves with an action plan for their own work.")]
expect = ["Expert-led, practical group sessions", "Exercises, tools and templates to keep", "Onsite, live online or blended delivery", "Realistic scenarios from your workplace",
          "Peer learning across teams", "A personal action plan for work", "A reply within 1 working day", "Facilitators matched to your sector"]
assert len(expect) == 8 and max(map(len, expect)) <= 44
sec("delivery", head("A practical learning experience", "How Training Is Delivered", "Every course follows the same five steps, so learning turns into action back at work.")
    + '<ol class="mc-tl">' + "".join(f'<li class="t-{t}"><span class="mc-tl__n">{n}</span><span class="mc-sq">{I(i, t, 30, tint(t))}</span><h3>{h}</h3><p>{p}</p></li>'
                                     for n, (i, t, h, p) in enumerate(dsteps, 1)) + "</ol>"
    + f'<div class="mc-exp"><p class="mc-exp__h"><span class="mc-sq t-green">{I("clipboard", "green", 30, tint("green"))}</span><span><b>What You Can Expect</b>In every course, from the first call</span></p>{ticks(expect)}</div>', "w")

# ================================================================ §13 FORMATS (the table across the width, the "at a glance" strip, no prices) + the card band
fmts = [("Lunch &amp; Learn", "60–90 minutes", "A short, focused talk for busy teams", "ov", "Quick Start", "green"),
        ("Half-Day", "3–4 hours", "One focused skill, with practical tools", "ov", "Focused", "blue"),
        ("1-Day", "6–7 hours", "Core skills for a team, with practice", "ovb", "Practical", "purple"),
        ("2-Day", "12–14 hours", "In-depth learning and action planning", "ovb", "In Depth", "green"),
        ("Multi-Session", "3–6 sessions", "One topic or several courses over weeks", "ovb", "Reinforced", "blue"),
        ("Custom Programme", "Flexible", "Your organisation’s own needs and priorities", "ovb", "Tailored", "yellow")]
DL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
trs = "".join(f'<tr><th scope="row">{f}</th><td>{du}</td><td>{bf}</td><td><span class="mc-dl">{"".join(f"<span>{DL[k]}</span>" for k in d)}</span></td><td>{pill(kb_, t)}</td></tr>'
              for f, du, bf, d, kb_, t in fmts)
glance = [("target", "green", "Options for different goals and teams"), ("hourglass", "orange", "From a lunchtime talk to a programme over weeks"),
          ("map-pin", "blue", f"Onsite in {COUNTRY}, live online or blended"), ("pen", "purple", "A tailored proposal for your group")]
sec("formats", head("Choose the format", "Programme Formats &amp; Duration", "Six ways to run corporate training, from a lunchtime talk to a custom programme.")
    + f'<div class="mc-fmt"><table><thead><tr><th scope="col">Format</th><th scope="col">Typical Duration</th><th scope="col">Best For</th><th scope="col">Delivery</th><th scope="col">Key Benefit</th></tr></thead><tbody>{trs}</tbody></table></div>'
    + f'<div class="mc-glance"><p class="mc-glance__h"><span class="mc-sq t-green">{I("calendar", "green", 30, tint("green"))}</span><b>Programme Formats at a Glance</b></p><ul>'
    + "".join(f'<li><span class="mc-sq mc-sq--s t-{t}">{I(i, t, 24, tint(t))}</span><span>{x}</span></li>' for i, t, x in glance) + "</ul></div>"
    + band("calendar", "orange", "Help me choose the right format", "Tell us your goals, audience and timeline, and we’ll recommend the format that fits.", "Get a Recommendation", CONTACT), "o")

# ================================================================ §14 STANDARD VS CUSTOMISED (2 lists, the 5-point strip; the centred button → the Customized page)
std = ["Clear course outlines and objectives", "A structured learning journey", "Interactive, practical activities", "Course materials and tools to keep", "A focus on use at work"]
cus = ["Case studies from your industry", "Role plays on your real situations", "Your terms, policies and values", "A focus aligned to your goals", f"Format and location in {COUNTRY}"]
five = [("funnel", "red", "Contextualise", "Your business context and challenges"), ("id-badge", "green", "Personalise", "Your people, roles and experience"),
        ("map-pin", "purple", "Localise", f"{COUNTRY}’s workplaces and culture"), ("target", "blue", "Align", "Your strategy and current initiatives"),
        ("column-chart", "yellow", "Measure", "The outcomes and measures you choose")]
sec("custom", head("Off the shelf or made to fit", "Standard vs Customised", "Run a course as it is, or let us shape it around your organisation.")
    + f'<div class="mc-std"><div class="mc-list mc-list--g"><p class="mc-list__h">{I("layers", "green", 36, "#E3EEE3")}<b>What You Get with Standard</b></p>{ticks(std)}</div>'
      f'<div class="mc-list mc-list--o"><p class="mc-list__h">{I("tools", "orange", 36, "#FDEEDD")}<b>What We Customise</b></p>{ticks(cus, "mc-ticks mc-ticks--o")}</div></div>'
    + '<ul class="mc-five">' + "".join(f'<li>{I(i, t, 40, "#F7F7F4")}<b>{h}</b><span>{p}</span></li>' for i, t, h, p in five) + "</ul>"
    + f'<div class="mc-centre">{ext(CUSTOM, "Discuss Customised Training" + L("arrow", 18), "mc-btn")}</div>', "w")

# ================================================================ §15 FACILITATORS (6 white cards 3-up, icon square left, 2-line lines; the pale-yellow line strip)
facs = [("cap", "yellow", "Subject Expertise", "Deep knowledge of the course topic and good practice."),
        ("briefcase", "orange", "Workplace Experience", "Real experience of the work your people do."),
        ("people", "purple", "Audience Fit", "Matched to your participants’ level and function."),
        ("bank", "green", "Industry Relevance", f"Examples matched to the {COUNTRY}n business context."),
        ("lectern", "blue", "Delivery Skill", "Engaging facilitation, onsite or live online."),
        ("clipboard", "red", "Programme Fit", "Matched to your goals, format and customisation.")]
sec("facilitators", head("Who runs the training", "Expert Facilitators", "Every course is led by an experienced facilitator chosen for your people, your sector and your goals.")
    + '<ul class="mc-g3">' + "".join(f'<li class="mc-card mc-fac"><span class="mc-sq t-{t}">{I(i, t, 30, tint(t))}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, t, h, p in facs) + "</ul>"
    + f'<p class="mc-strip">{I("people", "orange", 32, "#FDF2DB")}<span>We match facilitators to your objectives, your audience and the context they work in.</span></p>', "c")

# ================================================================ §16 TESTIMONIALS (the leadership page's 3 real knowlesti.sg reviews, word for word; logos 200×200)
revs = [("Yes, the strategic frameworks shared are highly practical and worth learning for career growth.", "Nanyang Polytechnic", "2026/11/Nanyang-Polytechnic_Logo.webp", "green"),
        ("Yes, I would recommend it. Gaining a clear framework on communication styles is highly useful for de-escalating tough client situations", "Ministry of Education Singapore", "2026/11/Ministry-of-Education_Logo.webp", "yellow"),
        ("Yes, definitely. because it offers highly practical insights that help you navigate your role and better manage relationships within your team.", "School of the Arts Singapore", "2026/11/School-of-Arts-Singapore_Logo.webp", "purple")]
sec("testimonials", head("What clients say", "Real Feedback. Real Impact.", "Written feedback from organisations we have trained, published word for word on our reviews page.")
    + '<ul class="mc-g3">' + "".join(f'<li class="mc-quote t-{t}"><span class="mc-qm" aria-hidden="true">“</span><blockquote><p>{q}</p></blockquote>'
                                     f'<p class="mc-quote__by"><img src="{UP}{logo}" alt="{who} logo" width="200" height="200" loading="lazy" decoding="async"><b>{who}</b></p></li>' for q, who, logo, t in revs) + "</ul>"
    + f'<div class="mc-centre">{ext(REVIEWS, "View All Reviews" + L("arrow", 18), "mc-btn")}</div>', "w")

# ================================================================ §17 PRACTICE (3 cards: tinted Style D icon header + "Example programme" pill, title, a 3-row table, a tinted facts foot; no results)
cases = [("factory", "green", "Teams That Solve Problems Together",
          "Production, quality and logistics teams work in silos, so problems pass between them.", "Supervisors and team members from each function, trained together.",
          "Teamwork Communication, then Creative Problem Solving Skills, on a real cross-functional problem.", [("factory", "Manufacturing"), ("calendar", "Multi-session")]),
         ("bank", "orange", "Clearer Writing and Faster Decisions at Work",   # Tweaks 2 (user: 2 lines, as the other two)
          "Long reports and unclear emails slow approvals and create rework.", "Analysts, team leaders and managers who write for decision-makers.",
          "Business Writing with Writing Effective Emails, on live documents and shared templates.", [("bank", "Financial services"), ("monitor", "Onsite and online")]),
         ("house", "purple", "One Service Standard for Every Guest",
          "Guest experience differs from shift to shift, and complaints take too long to close.", "Front-office, guest-relations and service staff with their supervisors.",
          "Delivering Service Excellence, then Handling Difficult Customers, on real complaint cases.", [("house", "Tourism &amp; hospitality"), ("calendar", "2-day")])]
for c in ["Teamwork Communication", "Creative Problem Solving Skills", "Business Writing", "Writing Effective Emails", "Delivering Service Excellence", "Handling Difficult Customers"]:
    assert c in BY_NAME, c
def case(i, t, h, ch, au, ap, facts_):
    return (f'<li class="mc-case t-{t}"><div class="mc-case__h">{I(i, t, 80, tint(t))}<span class="mc-pill t-{t}">Example programme</span></div><div class="mc-case__b">'
            f'<h3>{h}</h3><dl><div><dt>Challenge</dt><dd>{ch}</dd></div><div><dt>Audience</dt><dd>{au}</dd></div><div><dt>Designed to</dt><dd>{ap}</dd></div></dl></div>'
            f'<ul class="mc-case__f">' + "".join(f'<li>{I(fi, t, 26, tint(t))}{fx}</li>' for fi, fx in facts_) + "</ul></li>")
sec("practice", head("Example programmes", "Training in Practice", f"How corporate training can be shaped around an organisation’s challenge in {COUNTRY}. Illustrations of typical programmes, not client results.")
    + '<ul class="mc-g3">' + "".join(case(*c) for c in cases) + "</ul>", "o")

# ================================================================ §18 INSIGHTS (5 small cards 5-up, coloured icon, title, line; no links)
# Tweaks 1 (user, 2026-12-16: "3 lines only"): every line on three lines at most (clamped above 1180px; shorter words)
ins = [("hourglass", "orange", "Skills Fade Without Practice", "Learning sticks when people use it at work within days."),
       ("target", "red", "Focused Beats General", "One clear skill, practised well, does more than an overview."),
       ("people", "purple", "Teams Learn Faster Together", "Training a whole team builds shared language and habits."),
       ("crown", "blue", "Managers Make It Stick", "When managers follow up, new skills become everyday practice."),
       ("map-pin", "green", f"Good Practice in {COUNTRY}", f"The same good practice, applied the way {COUNTRY}n teams work.")]
sec("insights", head("Ideas behind our courses", "Insights", "Five ideas we design every course around, whatever the topic, the team or the format.")
    + '<ul class="mc-g5">' + "".join(f'<li class="mc-card mc-ins t-{t}">{I(i, t, 44)}<h3>{h}</h3><p>{p}</p></li>' for i, t, h, p in ins) + "</ul>", "w")

# ================================================================ §19 MORE WAYS TO TRAIN (the leadership related cards, one fixed size, 3 in a row → the site's three other hubs)
rel = [("crown", "green", f"Leadership Training Courses in {FOLDER}", "Every leadership course in one place, from new managers to senior leaders.", LEAD),
       ("gears", "orange", f"Customized Corporate Training in {COUNTRY}", "Programmes built around your organisation’s goals and challenges.", CUSTOM),
       ("lectern", "blue", f"Lunch &amp; Learn Talks in {FOLDER}", "Short, focused talks for busy teams, at lunchtime or online.", LUNCH)]
# Tweaks 1 (user, 2026-12-16: "Add SVG banner to each card"): a Style D banner (shared/rules/svg-style-guide.md, "waves") in the
# card's tone on top, the title free to take two lines (it was cut off on one), the line and the round arrow under it
def rpal(t):
    g = TONES[t][0]
    return ca.palette(_mix(g, "#FFFFFF", .16), _mix(g, "#FFFFFF", .42), glyph=g, glyph2=_mix(g, "#FFFFFF", .55))
sec("related", head("More ways to train", f"More Ways to Train with Us in {COUNTRY}", "Leadership courses in one place, programmes built around your organisation, and short talks for busy teams.")
    + '<ul class="mc-g3 mc-rels">' + "".join("<li>" + ext(u, f'{ca.banner(i, rpal(t), "waves")}<span class="mc-relb"><span class="mc-relb__t"><b>{h}</b><small>{p}</small></span><span class="mc-rel__go">{L("arrow", 16)}</span></span>', f"mc-card mc-rel t-{t}") + "</li>"
                                     for i, t, h, p, u in rel) + "</ul>", "o")

# ================================================================ §20 FAQ: exactly 10, two columns of five, numbered; the card band (Tweaks 1, user 2026-12-16: "Card band", over U39 and Q7)
FAQS = [("What is corporate training?", "Practical learning for employees, delivered for an organisation, that builds the skills people use at work: communication, customer service, teamwork, problem solving, leadership and more."),
        ("Which courses do you offer?", f"{N} courses in {NC} categories, from career and communication skills to sales, strategy tools and leadership. Use the course list above to browse a category or search for a topic."),
        ("Who is corporate training for?", "Anyone in your organisation: new starters, front-line and support staff, specialists, team leaders and senior managers. Courses can run for one team or for groups from several departments."),
        ("How do we choose the right course?", "Start with the problem you want to solve and the people involved. Tell us about them through our Contact page and we will recommend the courses and format that fit."),
        ("Can several courses be combined into one programme?", "Yes. Courses from different categories can be combined into one programme over several sessions, for example communication, teamwork and customer service for a front-line team."),
        ("Can you customise a course?", "Yes. Every course can be contextualised to your organisation’s training needs, with examples, scenarios and activities from your industry, and aligned to your goals."),
        ("Is live online training as effective as onsite?", "Both are live and interactive. Onsite training suits teams who can meet in one place; live online training suits teams spread across locations. Blended programmes combine the two."),
        ("What is the difference between a lunch talk and a course?", "A lunch and learn talk is a short, focused session of 60 to 90 minutes for busy teams; a course runs from half a day to several days, with more depth, practice and action planning."),
        (f"Where in {COUNTRY} do you deliver?", f"Onsite in {len(CITIES)} cities across {COUNTRY}, including {', '.join(CITIES[:5])}, {', '.join(CITIES[5:9])} and {CITIES[11]}, or live online wherever your teams work."),
        ("How long are the courses, and how do we get a proposal?", "Courses run from half a day to five days, and programmes can run over several weeks. Send us your requirements through our Contact page and we will get back to you in less than 1 working day with a tailored proposal.")]
assert len(FAQS) == 10
def faq(n, q, a):
    return (f'<details class="mc-faq" name="mc-faq"><summary><span class="mc-faq__n">{n:02d}</span><span class="mc-faq__q">{q}</span><span class="mc-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></summary>'
            f'<div class="mc-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Questions and answers", "FAQ", f"Answers to common questions about our corporate training courses in {COUNTRY}.")
    + '<div class="mc-faqs">' + "".join('<div class="mc-faqcol">' + "".join(faq(n, q, a) for n, (q, a) in enumerate(FAQS[k:k + 5], k + 1)) + "</div>" for k in (0, 5)) + "</div>"
    + band("chat", "green", "Still have a question?", "Our team will help you choose the right course and format for your people.", "Ask Us Anything", CONTACT), "w")   # Tweaks 1 (user: "Card band"; wins over U39 here)

# ================================================================ §21 CTA (the full-width green band: copy left, IMG-03 right fading into the green, 2 buttons, the 4 service points on its foot)
svc = [("headset", "Fast Response", "A reply within 1 working day"), ("target", "Tailored Recommendations", "The right courses for your team"),
       ("calendar", "Flexible Delivery", "Onsite, online or blended"), ("people", "End-to-End Support", "From first call to follow-up")]
H.append(f'''<section id="mc-cta" class="mc-cta"><div class="mc-cta__top"><div class="mc-cta__ph" data-img="IMG-03">{pic("IMG-03", "mc-cta__img")}</div>
<div class="mc-wrap"><div class="mc-cta__copy"><p class="mc-eye mc-eye--w">Corporate training in {COUNTRY}</p>
<h2 class="mc-h2">Build a More Capable Team across {COUNTRY}</h2>
<p class="mc-cta__p">Tell us what your people need to do better, and we’ll recommend the courses, format and duration that fit your team.</p>
<div class="mc-btns">{btn(CAT, f"Explore All {N} Courses")}{ext(CONTACT, "Get a Recommendation", "mc-btn mc-btn--wline")}</div></div></div></div>
<div class="mc-cta__foot"><div class="mc-wrap"><ul class="mc-svc">{"".join(f'<li>{I(i, "sun", 34, "#0D4D3C")}<span><b>{h}</b>{p}</span></li>' for i, h, p in svc)}</ul></div></div></section>''')

ORDER = [re.search(r'id="mc-(\w+)"', h).group(1) for h in H]
assert ORDER == ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
                 "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"], ORDER

# ================================================================ this page's own layer (what the leadership page has no part for)
OWN = r"""
/* ---------------------------------------------------------------- Columbia corporate mother page (2026-12-16): only what the leadership page has no part for */
.mc-page .mc-h1acc{color:var(--yl)}
.mc-page .mc-inl{display:inline;font-size:inherit;padding-bottom:0}
/* category chips (the leadership level chip's look): the icon beside the name, on one line */
.mc-page .mc-chip .mc-ico{width:16px;height:16px}
.mc-page .mc-cmp td .mc-chip{white-space:normal;max-width:100%}
.mc-page .mc-skill .mc-chip{margin-top:2px}
/* §5 the course directory: Qatar's corporate directory (Nigeria's design) in Columbia's colours: deep green for the chosen
   category, the Search button, dots and arrows; dark gold numbers; the search beside the heading */
.mc-page .mc-dhead{display:flex;align-items:flex-end;justify-content:space-between;gap:24px 40px;margin:0 0 30px}
.mc-page .mc-dhead .mc-head{margin:0}
.mc-page .mc-dform{flex:0 1 440px;min-width:0;display:flex;align-items:center;gap:10px;height:56px;margin:0;padding:0 6px 0 16px;border:1px solid #D8DCD6;border-radius:12px;background:#fff;box-shadow:0 10px 24px -18px rgba(10,69,53,.45);transition:border-color .2s ease,box-shadow .2s ease}
.mc-page .mc-dform>svg{flex:none;color:@PICK@}
.mc-page .mc-dform input[type=search]{-webkit-appearance:none;appearance:none;flex:1;min-width:0;width:auto!important;height:44px!important;margin:0!important;padding:0 4px!important;border:0!important;border-radius:0!important;background:transparent!important;box-shadow:none!important;font-family:'Inter',system-ui,sans-serif!important;font-size:16px!important;line-height:normal!important;color:#05060A!important;outline:0}
.mc-page .mc-dform input[type=search]::placeholder{color:#6B7280;opacity:1}
.mc-page .mc-dform input[type=search]::-webkit-search-cancel-button{-webkit-appearance:none;display:none}
.mc-page .mc-dform:focus-within{border-color:@PICK@;box-shadow:0 0 0 4px rgba(10,69,53,.14)}
.mc-page .mc-dform button{flex:none;height:44px;margin:0;padding:0 24px;border:0;border-radius:9px;background:@PICK@;color:#fff;font:700 15px/1 'Inter',system-ui,sans-serif;cursor:pointer;transition:background-color .2s ease}
.mc-page .mc-dform button:hover{background:@PICK2@}
.mc-page .mc-dform button:focus-visible{outline:2px solid @PICK@;outline-offset:2px}
.mc-page .mc-dsr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.mc-page .mc-dir{display:grid;grid-template-columns:290px minmax(0,1fr);gap:22px;align-items:stretch}
.mc-page .mc-dside{align-self:start;display:grid;gap:6px;margin:0;padding:12px;list-style:none;border:1px solid var(--line);border-radius:16px;background:#fff;box-shadow:0 12px 26px -20px rgba(10,69,53,.45)}
.mc-page .mc-dside>li{margin:0;padding:0}
.mc-page .mc-dfb{display:grid;grid-template-columns:22px minmax(0,1fr) auto;align-items:center;gap:12px;width:100%;margin:0;padding:10px 12px;border:0;border-radius:10px;background:transparent;color:#05060A;font:600 14px/1.3 'Inter',system-ui,sans-serif;text-align:left;cursor:pointer;transition:background-color .2s ease,color .2s ease}
.mc-page .mc-dfb svg{color:@PICK@}
.mc-page .mc-dfb b{min-width:30px;padding:2px 8px;border-radius:999px;background:@PILL@;font-size:12.5px;font-weight:700;text-align:center;color:#4B5563}
.mc-page .mc-dfb:hover{background:@PILL@}
.mc-page .mc-dfb.is-on{background:@PICK@;color:#fff}
.mc-page .mc-dfb.is-on svg{color:var(--yl)}
.mc-page .mc-dfb.is-on svg [fill="#fff"]{fill:@PICK@}
.mc-page .mc-dfb.is-on svg [stroke="#fff"]{stroke:@PICK@}
.mc-page .mc-dfb.is-on b{background:rgba(255,255,255,.16);color:#fff}
.mc-page .mc-dfb:focus-visible{outline:2px solid @PICK@;outline-offset:2px}
.mc-page .mc-dwrap{display:flex;flex-direction:column;min-width:0;min-height:0;contain:size}
.mc-page .mc-dlist{flex:1 1 0%;min-height:0;display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 20px) / 3);grid-template-rows:repeat(@ROWS@,minmax(0,1fr));gap:10px;align-content:stretch;margin:0;padding:4px 2px;list-style:none;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-padding-left:2px;scrollbar-width:none}
.mc-page .mc-dlist::-webkit-scrollbar{display:none}
.mc-page .mc-dlist:focus-visible{outline:2px solid @PICK@;outline-offset:2px}
.mc-page .mc-dlist>li{min-height:0;margin:0;padding:0;scroll-snap-align:start}
.mc-page .mc-dlist>li[hidden]{display:none}
.mc-page .mc-dc{display:grid;grid-template-columns:40px minmax(0,1fr) 16px;align-items:center;gap:10px;height:100%;padding:8px 14px;border:1px solid @LINE@;border-radius:12px;background:#fff;color:#05060A!important;font:600 14.5px/1.35 'Inter',system-ui,sans-serif;text-decoration:none!important;transition:transform .2s ease,box-shadow .2s ease,border-color .2s ease}
.mc-page .mc-dc:hover{transform:translateY(-3px);border-color:#BFD8C4;box-shadow:0 12px 22px -14px rgba(10,69,53,.45)}
.mc-page .mc-dc:focus-visible{outline:2px solid @PICK@;outline-offset:2px}
.mc-page .mc-dn{padding-right:10px;border-right:1px solid @LINE@;font-size:15px;font-weight:800;color:@NUM@;font-variant-numeric:tabular-nums}
/* a long name never takes a third line: the full name stays in the link text and its title */
.mc-page .mc-dt{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;line-clamp:2;overflow:hidden}
.mc-page .mc-dc>i{width:16px;height:16px;background:@NUM@;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 5l7 7-7 7'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 5l7 7-7 7'/%3E%3C/svg%3E") center/contain no-repeat;transition:transform .2s ease}
.mc-page .mc-dc:hover>i{transform:translateX(3px)}
.mc-page .mc-dempty{margin:12px 0 0;font-size:15px;color:#05060A}
.mc-page .mc-dempty[hidden]{display:none}
.mc-page .mc-dreset{display:inline;margin:0;padding:0;border:0;background:none;font:inherit;font-weight:700;color:@PICK@;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.mc-page .mc-dir>.mc-dpager{grid-column:2;margin-top:-10px}
.mc-page .mc-dpager{display:flex;align-items:center;justify-content:space-between;gap:16px}
.mc-page .mc-dstatus{margin:0;font-size:14px;color:#4B5563}
.mc-page .mc-dcount{font-weight:700;color:#05060A}
.mc-page .mc-darr{display:flex;align-items:center;gap:14px}
.mc-page .mc-dpager.is-one .mc-darr{visibility:hidden}
.mc-page .mc-pgprev,.mc-page .mc-pgnext{display:grid;place-items:center;width:42px;height:42px;margin:0;padding:0;border:1px solid #D8DCD6;border-radius:10px;background:#fff;color:@PICK@;cursor:pointer;transition:border-color .2s ease,background-color .2s ease}
.mc-page .mc-pgprev:hover:not(:disabled),.mc-page .mc-pgnext:hover:not(:disabled){border-color:@PICK@;background:@PILL@}
.mc-page .mc-pgprev:disabled,.mc-page .mc-pgnext:disabled{opacity:.4;cursor:default}
.mc-page .mc-pgprev:focus-visible,.mc-page .mc-pgnext:focus-visible{outline:2px solid @PICK@;outline-offset:2px}
.mc-page .mc-ddots{display:flex;align-items:center;gap:8px}
.mc-page .mc-ddots button{width:9px;height:9px;margin:0;padding:0;border:0;border-radius:99px;background:#D0D6CF;cursor:pointer;transition:background-color .2s ease,width .2s ease}
.mc-page .mc-ddots button.is-on{width:30px;background:@PICK@}
.mc-page .mc-ddots button:focus-visible{outline:2px solid @PICK@;outline-offset:2px}
.mc-page .mc-dpg{min-width:110px;font:700 14px/1.2 'Inter',system-ui,sans-serif;text-align:center;color:#05060A}
@container (max-width:1150px){.mc-page .mc-dlist{grid-auto-columns:calc((100% - 10px) / 2)}}
@container (max-width:900px){
 .mc-page .mc-dhead{flex-direction:column;align-items:stretch}
 .mc-page .mc-dform{flex:none}
 .mc-page .mc-dir{grid-template-columns:minmax(0,1fr)}
 .mc-page .mc-dir>.mc-dpager{grid-column:auto;margin-top:0}
 .mc-page .mc-dwrap{contain:none}
 .mc-page .mc-dside{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* phones and small tablets: the categories are one row that scrolls sideways */
@container (max-width:767px){
 .mc-page .mc-dside{display:flex;flex-wrap:nowrap;gap:8px;padding:8px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin}
 .mc-page .mc-dside>li{flex:none;scroll-snap-align:start}
 .mc-page .mc-dfb{width:auto;white-space:nowrap;grid-template-columns:20px auto auto;border:1px solid var(--line)}
 .mc-page .mc-dfb.is-on{border-color:transparent}}
@container (max-width:640px){
 .mc-page .mc-dlist{grid-auto-columns:100%}
 .mc-page .mc-dpager{flex-direction:column;gap:6px}
 .mc-page .mc-dstatus{text-align:center}}
/* Tweaks 1 (user, 2026-12-16) */
/* §1 hero ("looks weird or cropped in different resolutions"): the photo's group stands in its right third, so it is anchored
   right (above 1180px the whole group shows beside the green panel); at 1180px and below the hero grows taller and the group
   slid under the panel, so the photo stacks under the copy as a 2:1 banner, as the leadership hero does under 900px */
@container (max-width:1180px){
 .mc-page .mc-hero{display:flex;flex-direction:column}
 .mc-page .mc-hero__in{order:1}
 .mc-page .mc-hero__ph{order:2;position:relative;top:auto;right:auto;bottom:auto;left:auto;height:auto;aspect-ratio:2/1;margin-top:36px}
 .mc-page .mc-hero__clip{position:absolute;inset:0;clip-path:none}
 .mc-page .mc-hero__fw{order:3;margin-top:28px}
 .mc-page .mc-hero__panel,.mc-page .mc-hero__band,.mc-page .mc-hero__layer,.mc-page .mc-hero__line{display:none}
 .mc-page .mc-hero__copy{max-width:680px}}
/* §18 insights: three lines at most above 1180px (the lines give way below, as the leadership page's do) */
@container (min-width:1181px){.mc-page .mc-ins p{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}}
/* §19 the related cards: a Style D banner on top, the title on up to two lines, the line and the round arrow under it */
@KCA@
.mc-page a.mc-rel{height:auto;min-height:0;padding:0;gap:0;overflow:hidden}
.mc-page .mc-rel .kca{border-bottom:1px solid var(--line)}
.mc-page .mc-relb{flex:1;display:flex;align-items:flex-start;gap:14px;padding:18px 22px 22px}
.mc-page .mc-relb__t{flex:1;min-width:0;display:flex;flex-direction:column;gap:6px}
.mc-page .mc-relb b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17.5px;line-height:1.3;color:#05060A;min-height:2.6em;white-space:normal;overflow:visible;text-overflow:clip}
.mc-page .mc-relb small{font-size:14.5px;line-height:1.5;color:var(--mut)}
.mc-page .mc-relb .mc-rel__go{flex:none;margin-top:2px}
@container (max-width:1000px){.mc-page .mc-relb b{min-height:0}}
/* phones (2026-12-16, after the push): the leadership page's Tweaks 7 fix, made after reference-8495.html was saved: Elementor's
   HTML widget at full width (without it phones showed ~37,000px of blank space under the CTA), the CTA copy full width and its
   buttons wrapping, the §2 link inline */
.elementor-widget-html:has(.mc-page){width:100%}
.mc-page .mc-more .mc-link{display:inline;line-height:1.5}
.mc-page .mc-more .mc-link svg{display:inline-block;vertical-align:-3px;margin-left:8px}
@container (max-width:767px){.mc-page .mc-cta__copy{max-width:none}.mc-page .mc-cta .mc-btn{white-space:normal;text-align:center}}
/* mobile sweep (2026-12-16): §10 tick lists full width at the card's left edge (they shrank and sat right-aligned; the
   leadership Tweaks 7 rule); an eyebrow that wraps keeps its bar on the first line, tighter tracking on small phones;
   §18 no empty line under a one-line title on phones */
.mc-page .mc-app .mc-ticks{align-self:stretch}
.mc-page .mc-eye,.mc-page .mc-hero__eye{align-items:flex-start}
.mc-page .mc-eye::before,.mc-page .mc-hero__eye::before{margin-top:.45em}
@container (max-width:420px){.mc-page .mc-eye,.mc-page .mc-hero__eye{letter-spacing:.1em}}
@container (max-width:767px){.mc-page .mc-ins h3{min-height:0}}
"""
for k, v in {"@KCA@": ca.css(".mc-page"), "@PICK2@": DIR["pick2"], "@PICK@": DIR["pick"], "@NUM@": DIR["num"], "@PILL@": DIR["pill"], "@LINE@": DIR["line"], "@ROWS@": str(ROWS)}.items():
    OWN = OWN.replace(k, v)
assert "@" not in re.sub(r"@container|@media", "", OWN), "a mark left in OWN"
# Mauritius' lesson: no own class may reuse a leadership class name (the leadership layer arrives as mc-)
_own = set(re.findall(r"\.mc-([\w-]+)", OWN)) - {"page"}
_lead = set(re.findall(r"\.mc-([\w-]+)", REFCSS))
OVERRIDES = {"chip", "ico", "cmp", "skill", "head", "ins", "rel", "rel__go", "more", "link", "cta__copy", "cta", "btn", "app", "ticks", "eye", "hero__eye",   # leadership parts this layer restyles on purpose
             "hero", "hero__band", "hero__clip", "hero__copy", "hero__fw", "hero__in", "hero__layer", "hero__line", "hero__panel", "hero__ph"}
_reused = sorted(c for c in _own - OVERRIDES if c in _lead)
assert not _reused, f"own classes that the leadership stylesheet already has: {_reused}"

JS = r"""<script>
(function(){
if(window.mcDirInit)return;window.mcDirInit=1;
/* the course directory: Qatar's script (Nigeria's design) on this page's classes: categories that overlap (a course in two),
   search over every course (typing goes back to All), numbers per view, ROWS rows on wide screens, dots up to 9 pages and
   "Page n of N" beyond (pages by ceiling), the old hub toggle's links #elementor-tab-title-<tab> / -content-<tab> */
var sec=document.getElementById('mc-catalogue'),list=sec&&sec.querySelector('.mc-dlist');if(!list)return;
var ROWS=+list.getAttribute('data-rows')||8,GAP=10;
var items=[].slice.call(list.children),btns=[].slice.call(sec.querySelectorAll('.mc-dfb')),q=sec.querySelector('.mc-dq'),
 cnt=sec.querySelector('.mc-dcount'),empty=sec.querySelector('.mc-dempty'),dots=sec.querySelector('.mc-ddots'),pager=sec.querySelector('.mc-dpager'),
 lp=sec.querySelector('.mc-pgprev'),ln=sec.querySelector('.mc-pgnext'),cat='all',shown=0;
function pages(){var w=list.clientWidth;if(!w)return;var max=list.scrollWidth-w,tot=Math.max(1,Math.ceil((list.scrollWidth-6)/(w+GAP))),cur=max>2&&list.scrollLeft>=max-2?tot:Math.min(tot,Math.round(list.scrollLeft/(w+GAP))+1);
 if(tot>9){var s=dots.querySelector('.mc-dpg');if(!s){dots.innerHTML='<span class="mc-dpg"></span>';s=dots.firstChild;}s.textContent='Page '+cur+' of '+tot;}
 else{if(dots.children.length!==tot||dots.querySelector('.mc-dpg')){dots.innerHTML='';for(var i=0;i<tot;i++){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Page '+(i+1));b.setAttribute('data-p',i);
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
 var w=vis.length>99?3:2;vis.forEach(function(li,i){var s=String(i+1);while(s.length<w)s='0'+s;li.querySelector('.mc-dn').textContent=s;});
 shown=vis.length;rows();list.scrollLeft=0;cnt.textContent=shown;empty.hidden=shown!==0;
 btns.forEach(function(b){var on=b.getAttribute('data-cat')===cat,side=b.closest('.mc-dside');b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');
  if(on&&side.scrollWidth>side.clientWidth+4)side.scrollTo({left:b.parentNode.offsetLeft-side.offsetLeft-8,behavior:'smooth'});});pages();}
function pick(c){if(!btns.some(function(b){return b.getAttribute('data-cat')===c;}))return;cat=c;q.value='';apply();}
lp.addEventListener('click',function(){step(-1);});ln.addEventListener('click',function(){step(1);});list.addEventListener('scroll',pages);window.addEventListener('resize',function(){rows();pages();});
btns.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');apply();});});
function srch(){if((q.value||'').trim()&&cat!=='all')cat='all';apply();}
q.addEventListener('input',srch);q.form.addEventListener('submit',function(e){e.preventDefault();srch();});
sec.querySelector('.mc-dreset').addEventListener('click',function(){q.value='';cat='all';apply();});
function fromHash(){var m=/^#elementor-tab-(?:title|content)-(\d+)$/.exec(location.hash);if(!m)return;var b=btns.filter(function(x){return x.getAttribute('data-tab')===m[1];})[0];if(!b)return;
 pick(b.getAttribute('data-cat'));setTimeout(function(){window.scrollTo({top:sec.getBoundingClientRect().top+window.pageYOffset-80,behavior:'smooth'});},60);}
window.addEventListener('hashchange',fromHash);
apply();fromHash();
})();
</script>"""

# ---------------------------------------------------------------- write (Elementor: ONE HTML widget, no markers, the site's footer)
CSS = REFCSS.strip() + "\n" + OWN
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", "".join(H), flags=re.S)
text = re.sub(r"<[^>]+>", " ", body)
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != FOLDER and os.path.isdir(os.path.join(ROOT, "countries", d))]
assert not [o for o in OTHERS if re.search(rf"\b{re.escape(o)}\b", text)], [o for o in OTHERS if re.search(rf"\b{re.escape(o)}\b", text)]
_vis = re.sub(r'title="[^"]*"', "", body)
assert len(re.findall(FOLDER, re.sub(r"<[^>]+>", " ", _vis))) == 4, "Columbia only in the H1 and the real page titles: the leadership page (§6, §19), the lunch hub (§19) (Q11)"
assert not re.search(r"\d{2,3}[+%]|\b\d{1,3},\d{3}\+|\b\d\.\d/5\b", text), "a statistic (none published)"
assert not re.search(r"\b(elevate|unlock|unleash|empower(?:s|ed|ing)?|seamless|cutting-edge|world-class|transformative|holistic|leverage|robust|proven|delve)\b", text, re.I), "machine-made words (content-rules.md)"
assert not re.search(r"\b(organization|prioritize|program)\b", text), "UK spelling"
assert not re.search(r"\bml-|\[forminator_form|mc-enquire|Lorem|\bTBD\b", body), "a leadership id, a form or a placeholder left"
ids = re.findall(r'\sid="([^"]+)"', "".join(H))
assert len(ids) == len(set(ids)), "duplicate ids"
for h in re.findall(r'href="(#[^"]+)"', body):
    assert h[1:] in ids, h
assert len(re.findall(r'class="mc-dc"', body)) == N
assert len(re.findall(r"<details\b", body)) == 10
assert not re.search(r"[\w.]+@(?!knowlesti\.sg)[\w-]+\.\w+", body), "only contact@knowlesti.sg"
n = ks.write_page(OUT, X, CSS, H, REFJS + "\n" + JS, FONTS, attrs=" data-site-footer")
print(f"{OUT}: {n} bytes · {N} courses in {NC} categories · look from {os.path.relpath(REF, ROOT)} · {len(H)} sections ({', '.join(ORDER)}) · site footer")
