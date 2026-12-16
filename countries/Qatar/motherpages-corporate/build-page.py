#!/usr/bin/env python3
"""Qatar · Corporate mother page ("Corporate Training Courses in Qatar", products/motherpages-corporate).

  python3 -I countries/Qatar/motherpages-corporate/build-page.py [out.html]
  default out: shared/tools/.bridge/out/qatar-motherpages-corporate.html

Stage 2, 2026-12-16 (section map approved with its defaults, user: "Approve, defaults"). The first corporate mother page
on an AVADA site: one Code Block, one wrapper (.mc-page), the in-page global KTI footer (the theme's hidden), no markers,
NO form (every enquiry button → the Contact page, new tab), as the Qatar leadership page.
- the LOOK (DESIGN.md): the Qatar leadership mother page, live 81405, section by section in its own parts (its ml- names
  as mc-). Nothing of its CSS is copied here: its fonts link, stylesheet and page script are read at build time from
  countries/Qatar/motherpages-leadership/reference-81405.html (the live page as served), ml- → mc-; its builder is the
  markup reference;
- the WORDS: section-map.md (the checklist's 21 sections, the leadership page's wording re-written for corporate
  training as a whole, the live hub's facts); the COURSES: course-catalogue.md (the build's only source, 276 in 14);
- this page's own layer (OWN) holds only what the leadership page has no part for: the 276-course directory (§5,
  Nigeria's design since Tweaks 1),
  category chips where it shows level chips.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_cardart as ca

S = kb.site(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
LUNCH = S.url("lunch talks hub")
LEAD = kb.Site._first_url(kb._rows(S.parts.get("Leadership Mother Page", ""))["live page url"])
CONTACT = SITE + "/contact-us/"                                  # no form, no enquiry section (section map Q6)
REVIEWS = SITE + "/knowles-training-institute-review-qatar/"     # the site menu's reviews page (§16)
ext = kb.ext
X = "mc"
CAT = "#mc-catalogue"

# ---------------------------------------------------------------- the look: the leadership page as served (DESIGN.md → Where the look comes from)
REF = os.path.join(os.path.dirname(HERE), "motherpages-leadership", "reference-81405.html")
_ref = open(REF, encoding="utf-8").read()
FONTS = _ref[_ref.index('<link rel="preconnect"'):_ref.index("<style>")].strip() + "\n"
REFCSS = _ref[_ref.index("<style>") + 7:_ref.rindex("</style>")]
REFJS = _ref[_ref.index("<script>", _ref.rindex("</style>")):_ref.rindex("</script>") + 9]
assert ".ml-page" in REFCSS and ".ml-hero" in REFCSS and ".ml-rel__art" in REFCSS and "mlInit" in REFJS, "reference: the leadership page"
swap = lambda t: re.sub(r"\bml(Init)\b", r"mc\1", re.sub(r"\bml-", "mc-", t))
REFCSS, REFJS = swap(REFCSS), swap(REFJS)

# ---------------------------------------------------------------- palette (DESIGN.md → Build values)
_dm = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
D = {k: json.loads(v) for k, v in re.findall(r"^\| `(\w+)` \| `(.+?)` \|", _dm, flags=re.M)}
VARS, ROT = D["VARS"], D["ROT"]
TINT = {"maroon": "tMaroon", "blue": "tBlue", "green": "tGreen", "amber": "tAmber", "purple": "tPurple", "cyan": "tCyan"}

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
assert (N, NC) == (276, 14), (N, NC)
BY_NAME = {}
for c in BY_URL.values():
    BY_NAME.setdefault(c["name"], c)
C = BY_NAME.__getitem__
CK = {k["key"]: k for k in CATS}
# the categories' icons (the shared Style D library) and chip names; tones cycle through the page's six
CAT_IC = {"Career Skills": ("briefcase", "Career Skills"), "Communication Skills": ("chat", "Communication"),
          "Conflict Resolution & Mediation Skills": ("scales", "Conflict Resolution"), "Customer Service Skills": ("headset", "Customer Service"),
          "Facilitation, Teaching, Training & Learning Skills": ("lectern", "Training & Learning"),
          "Leadership & Management Skills": ("crown", "Leadership"), "Mentoring & Coaching Skills": ("plant", "Coaching"),
          "Marketing Skills": ("megaphone", "Marketing"), "Organisation Level Training": ("org-chart", "Organisation"),
          "Personal Development Skills": ("star", "Personal Development"), "Problem Solving & Decision Making": ("puzzle", "Problem Solving"),
          "Sales Skills": ("handshake", "Sales"), "Strategy Tools": ("chess", "Strategy Tools"), "Teamwork & Collaboration Skills": ("people", "Teamwork")}
for i, k in enumerate(CATS):
    k["icon"], k["short"] = CAT_IC[k["name"]]
    k["tone"] = ROT[i % len(ROT)]
def cat_of(name, prefer=None):
    ks_ = C(name)["cats"]
    return CK[prefer if prefer in ks_ else ks_[0]]

# ---------------------------------------------------------------- photos: stand-ins (section-map.md → Photos; Stage 4 on the user's word)
PHOTOS = {"IMG-01": ("2026/12/corporate-training-session-doha-hero.webp", 93278, 2400, 850, "60% 45%"),   # §1 hero, under the arch
          "BG-01": ("2026/12/professionals-meeting-doha-office-cta.webp", 93282, 2400, 800, "60% 45%")}  # §21 CTA backdrop
def pic(slot, cls="mc-img", hero=False):
    """A photo slot (D11: a 1×1 GIF on phones ≤767px, the hero too, as the leadership page). Stand-in: data-standin."""
    src, mid, w, h, pos = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')

# ---------------------------------------------------------------- the leadership page's markup helpers (its parts, this page's prefix)
def I_line(d, size=22, sw=1.75):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>')
QUOTE = ('<path d="M3 21c3 0 7-1 7-8V5c0-1.2-.8-2-2-2H4c-1.2 0-2 .8-2 2v6c0 1.2.8 2 2 2h3c0 3-2 5-4 5z"/>'
         '<path d="M14 21c3 0 7-1 7-8V5c0-1.2-.8-2-2-2h-4c-1.2 0-2 .8-2 2v6c0 1.2.8 2 2 2h3c0 3-2 5-4 5z"/>')
CLOCK = '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'
# every icon from the shared Style D library (the leadership page's Tweaks 2 set): g = the icon, g2 = the accent, d = the cut-outs
def _i_arrow(g, g2, d, rot=0):
    return (f'<g transform="rotate({rot} 50 50)"><circle cx="50" cy="50" r="46" fill="{g}"/>'
            f'<path d="M28 50h40M52 33l17 17-17 17" fill="none" stroke="{d}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></g>')
def _i_tick(g, g2, d):
    return (f'<circle cx="50" cy="50" r="46" fill="{g}"/>'
            f'<path d="M29 51l14 14 29-30" fill="none" stroke="{d}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
def _i_close(g, g2, d):
    return (f'<circle cx="50" cy="50" r="46" fill="{g}"/>'
            f'<path d="M34 34l32 32M66 34L34 66" fill="none" stroke="{d}" stroke-width="11" stroke-linecap="round"/>')
ARROWS = {"arrow": 0, "down": 90, "upright": -45, "left": 180}
DRAWN = {"tick": _i_tick, "close": _i_close}
def LI(name, size=16, g="currentColor", g2=None, d="#fff"):
    g2 = g2 or VARS["gold"]
    body = _i_arrow(g, g2, d, ARROWS[name]) if name in ARROWS else DRAWN[name](g, g2, d) if name in DRAWN else ca.ICONS[name](g, g2, d)
    return f'<svg class="mc-li" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">{body}</svg>'
def I(name, size=22, t=None, d=None, g2=None):
    """A library icon: t = the card tone whose tint is behind it (the cut-outs take it)."""
    return LI(name, size, g2=g2, d=d or (VARS[TINT[t]] if t else "#fff"))
def sd(name, tone, size=84):
    g, d = VARS[tone], VARS[TINT[tone]]
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">{ca.ICONS[name](g, VARS["gold"], d)}</svg>'
def _mixhex(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * t + int(b[i:i + 2], 16) * (1 - t)):02X}" for i in (0, 2, 4))
def tc(t):
    return f" t-{t}"
def tile(icon, t, size=22, cls="mc-ic"):
    d = _mixhex(VARS[t], "#141B3F", .7) if "--solid" in cls else VARS[TINT[t]]
    return f'<span class="{cls} t-{t}">{I(icon, size, d=d)}</span>'
def head(eye, h2, lead=None, center=False, side=""):
    h = (f'<div class="mc-head{" mc-head--c" if center else ""}"><p class="mc-eye">{eye}</p><h2 class="mc-h2">{h2}</h2>'
         + (f'<p class="mc-lead">{lead}</p>' if lead else "") + "</div>")
    return f'<div class="mc-headrow">{h}<div class="mc-headside">{side}</div></div>' if side else h
def chip(text, t, icon=None):
    """The leadership page's level chip in a category's (or group's) tone."""
    return f'<span class="mc-lv t-{t}">{I(icon, 14, t=t) if icon else ""}{text}</span>'
def catchip(name, prefer=None):
    k = cat_of(name, prefer)
    return chip(k["short"], k["tone"], k["icon"])
def go(text, icon="arrow"):
    return f'<span class="mc-go">{text}{LI(icon, 16)}</span>'
def cta(href, text, cls="mc-btn"):
    return f'<a class="{cls}" href="{href}">{text}</a>' if href.startswith("#") else ext(href, text, cls)
def band(icon, title, line, text, href, dark=False):
    """A card band (D8), content width, 16px corners (U38), 2–3 sections apart (U39)."""
    ic = LI(icon, 28, "#141B3F", VARS["maroon"], VARS["gold"]) if dark else LI(icon, 28, "#fff", "#E6C27A", VARS["maroon"])
    return (f'<div class="mc-band{" mc-band--dark" if dark else ""}"><span class="mc-band__ic">{ic}</span>'
            f'<span class="mc-band__t"><b>{title}</b><span>{line}</span></span>{cta(href, text, "mc-btn mc-btn--light" if dark else "mc-btn")}</div>')
# no plain centred rows: every button outside the hero and CTA sits in a card band (Tweaks 3, user 2026-12-16: "All instances of
# this in other sections should be a card band"; on this page that wins over U39's spacing, so §9–§10 and §13–§15 have bands in a row)

H = []
def sec(sid, body, cls="mc-section"):
    H.append(f'<section id="mc-{sid}" class="{cls}"><div class="mc-wrap">{body}</div></section>')

# ================================================================ §1 HERO (the leadership hero: arch photo right, fact strip across its foot)
hfacts = [("book", "maroon", f"{N} Courses", f"{NC} categories"), ("people", "blue", "Every Team", "Staff to senior leaders"),
          ("smartphone", "green", "3 Formats", "Onsite, virtual or blended"), ("toggle", "amber", "Customised", "To your organisation")]
FLAG = ('<svg class="mc-flag" width="32" height="20" viewBox="0 0 32 20" aria-hidden="true"><rect width="32" height="20" rx="2" fill="#7A1737"/>'
        '<path d="M0 0h9l3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1H0z" fill="#fff"/>'
        '<rect x=".5" y=".5" width="31" height="19" rx="1.5" fill="none" stroke="#E6E6EC"/></svg>')
H.append(f'''<section id="mc-hero" class="mc-hero">
<div class="mc-hero__ph" data-img="IMG-01"><div class="mc-arch">{pic("IMG-01", hero=True)}</div></div>
<div class="mc-wrap mc-hero__in"><div class="mc-hero__copy">
<p class="mc-hero__eye">{FLAG}<span>Corporate training for {COUNTRY} organisations</span></p>
<h1 id="mc-h1"><span class="mc-l">Corporate Training</span> <span class="mc-l">Courses in <em>{COUNTRY}</em></span></h1>
<p class="mc-hero__sub">Build skilled teams. Drive real business results.</p>
<p class="mc-hero__p">Practical training for every level of your organisation: {N}&nbsp;courses in {NC}&nbsp;categories, from communication and customer service to leadership, sales and strategy, delivered onsite across {COUNTRY} or live online.</p>
<div class="mc-btns"><a class="mc-btn" href="{CAT}">Browse All {N} Courses</a>{ext(CONTACT, "Help Me Choose a Course", "mc-btn mc-btn--line")}</div></div>
<ul class="mc-hfacts">{"".join(f'<li>{tile(i, t, 24)}<span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in hfacts)}</ul></div></section>''')

# ================================================================ §2 WHAT IS (copy left, 2×2 cards right, facts panel, centred link)
caps = [("id-badge", "maroon", "Build core skills", "Communication, writing, productivity and the everyday skills of effective work."),
        ("people", "blue", "Work together", "Teamwork, collaboration and handling conflict constructively."),
        ("headset", "green", "Serve customers", "Service, sales and marketing skills that win and keep customers."),
        ("rocket", "amber", "Lead and improve", "Leadership, strategy, projects and the tools that improve how work gets done.")]
facts = [("people", "maroon", "Best for", "Organisations of all sizes"), ("target", "blue", "Common goals", "Skilled people, better performance"),
         ("id-badge", "green", "Who attends", "New starters to senior leaders"), ("clock", "amber", "Typical duration", "Half a day to five days"),
         ("monitor", "purple", "Delivery options", "Onsite, online or blended"), ("toggle", "cyan", "Customisation", "Your industry and goals")]
sec("what", f'''<div class="mc-what"><div class="mc-what__copy">{head("Build capability, not just knowledge", "What is corporate training for organisations?")}
<p>Corporate training develops the skills your people use every day: how they communicate, serve customers, work in teams, solve problems and lead.</p>
<p>Each course is practical and interactive, built around realistic workplace situations, so participants leave with tools they can use the next working day.</p>
<p>Every course can be contextualised to your organisation’s training needs and shaped for {COUNTRY} workplaces, delivered onsite or live online, from half-day intensives to five-day deep dives.</p></div>
<ul class="mc-caps">{"".join(f'<li class="mc-card mc-cap{tc(t)}">{tile(i, t)}<h3>{a}</h3><p>{b}</p></li>' for i, t, a, b in caps)}</ul></div>
<ul class="mc-facts">{"".join(f'<li class="t-{t}"><span class="mc-fi">{I(i, 24, t=t)}</span><span><b>{a}</b>{b}</span></li>' for i, t, a, b in facts)}</ul>
<p class="mc-more"><a href="{CAT}">Available courses: {N} courses across {NC} categories {LI("down", 16)}</a></p>''')

# ================================================================ §3 PROBLEMS ("business need" cards, 3 × 2) + the card band
probs = [("chat", "maroon", "Communication", "“Our emails and reports are long, and nobody acts on them.”", "Write clear, concise messages that get read, understood and acted on.", "Writing Effective Emails"),
         ("headset", "blue", "Customer service", "“Complaints are rising and front-line staff don’t know how to respond.”", "Give front-line teams the words and the calm to turn complaints around.", "Handling Difficult Customers"),
         ("people", "green", "Teamwork", "“Teams work in silos and pass problems between departments.”", "Improve how teams share information, plan together and solve problems.", "Teamwork Communication"),
         ("clock", "amber", "Productivity", "“Everyone is busy, yet deadlines still slip and priorities blur.”", "Build habits for planning, prioritising and finishing what matters.", "Personal Productivity"),
         ("scales", "purple", "Conflict", "“Tension between colleagues is draining the team’s energy.”", "Handle disagreement early, fairly and constructively, before it escalates.", "Dealing with Workplace Conflict"),
         ("crown", "cyan", "New managers", "“Strong performers were promoted but have never managed people.”", "Build the confidence to delegate, give feedback and lead a team.", "Learning to Lead")]
ARR16 = LI("arrow", 16)
def prob(i, t, g, p, l, c):
    return (f'<li class="mc-card mc-prob{tc(t)}"><span class="mc-prob__top">{tile(i, t)}<span class="mc-tag t-{t}">{g}</span></span>'
            f'<h3>{p}</h3><p>{l}</p><span class="mc-prob__rec"><small>Recommended course</small>{ext(C(c)["url"], c + " " + ARR16, "mc-link")}</span></li>')
sec("problems", head("Start with the business need", "What are you trying to improve in your team?",
        "Pick the challenge that sounds most like your team, and start with the course built for it.")
    + '<ul class="mc-g3 mc-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + band("compass", "Not sure which course is right?", "Tell us about your team’s goals and challenges, and we’ll recommend the courses that fit.", "Get a Recommendation", CONTACT),
    "mc-section mc-band-grey")

# ================================================================ §4 POPULAR (the leadership featured cards: a Style D icon header, real courses)
pop = [("pen", "maroon", "Business Writing", "Clear, concise writing that gets read and acted on.", "All staff"),
       ("headset", "blue", "Delivering Service Excellence", "Service standards customers notice and remember.", "Front-line teams"),
       ("hourglass", "green", "Time Management", "Plan, prioritise and protect time for the work that matters.", "All staff"),
       ("kanban", "amber", "Project Management Skills", "Plan, run and deliver projects on time and on budget.", "Project teams"),
       ("network", "purple", "Team Building", "Build trust and stronger working relationships in a team.", "Whole teams"),
       ("handshake", "cyan", "Sales Skills", "Prospect, present and close with a proven sales process.", "Sales teams")]
def fcard(ic, t, c, line, a):
    k = cat_of(c)
    inner = (f'<span class="mc-fc__h t-{t}">{sd(ic, t)}<span class="mc-pill t-{t}"><i></i>{k["short"]}</span></span>'
             f'<span class="mc-fc__b"><b>{c}</b><small>{line}</small>'
             f'<span class="mc-fc__f"><span class="mc-meta"><span>{LI("people", 16)}{a}</span><span>{LI(k["icon"], 16)}{k["short"]}</span></span>{go("View Course")}</span></span>')
    return "<li>" + ext(C(c)["url"], inner, f"mc-card mc-fc t-{t}") + "</li>"
sec("popular", head("Course highlights", f"Popular corporate training courses in {COUNTRY}", None,
        side=f'<a class="mc-link" href="{CAT}">Browse all {N} courses {LI("down", 16)}</a>')
    + '<ul class="mc-g3 mc-fcs">' + "".join(fcard(*f) for f in pop) + "</ul>")

# ================================================================ §5 CATALOGUE: the product's directory (CORPORATE-PAGE.md → About the categories)
# Tweaks 1 (user, 2026-12-16: "In the course directory, use Nigeria's design."): Nigeria's corporate mother page's directory
# (countries/Nigeria/motherpages-corporate, live 120), drawn in this page's colours and icons: the search field with its button
# beside the heading; All + the 14 categories as a list on the left (icon, name, count pill, the chosen one solid maroon);
# every course once, A–Z, as compact numbered cards (number | name | arrow), 3 columns × ROWS rows paged sideways, as tall as
# the category list; the count + pager (arrows, dots up to 9 pages, "Page n of N" beyond) under the course column; phones:
# the categories one scrolling row. Old hub links keep working: #tab-<id> / #fusion-tab-<id> open their category.
ROWS = max(8, round((NC + 1) * 0.75))       # the category list sets the list's height (Nigeria: 15 buttons = 11 rows)
side = (f'<li><button type="button" class="mc-fb is-on" data-cat="all" aria-pressed="true">{LI("layers", 20)}<span>All courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="mc-fb" data-cat="{k["key"]}" data-tab="{k["tab"]}" aria-pressed="false">'
                  f'{LI(k["icon"], 20)}<span>{k["name"].replace("&", "&amp;")}</span><b>{len(k["courses"])}</b></button></li>' for k in CATS))
crows = []
for c in sorted(BY_URL.values(), key=lambda c: c["name"].lower()):
    a_ = ext(c["url"], f'<span class="mc-n"></span><span class="mc-t">{c["name"]}</span><i aria-hidden="true"></i>', "mc-c")   # arrow drawn in CSS (276 inline svgs ≈ 80 KB)
    crows.append(f'<li data-cat="{" ".join(c["cats"])}">' + a_.replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
SFORM = (f'<form class="mc-sform" role="search"><label class="mc-sr" for="mc-dq">Search the {N} courses</label>{LI("magnifier", 20, g2=VARS["gold"])}'
         f'<input id="mc-dq" class="mc-q" type="search" placeholder="Search courses…" autocomplete="off" spellcheck="false"><button type="submit">Search</button></form>')
sec("catalogue", head("Our complete course list", f"All {N} corporate training courses",
        f"Every corporate training course we run in {COUNTRY}, A to Z. Choose a category or search, then open any course to see its objectives, outline and delivery options.",
        side=SFORM)
    + f'''<div class="mc-dir"><ul class="mc-side" aria-label="Course categories">{side}</ul>
<div class="mc-listwrap"><ol class="mc-list" tabindex="0" aria-label="Corporate training courses" data-rows="{ROWS}">{"".join(crows)}</ol>
<p class="mc-empty" hidden>No course matches your search. <button type="button" class="mc-reset">Show all {N} courses</button></p></div>
<div class="mc-pager"><p class="mc-status" aria-live="polite">Showing <b class="mc-dcount">{N}</b> of {N} courses</p><div class="mc-arr"><button type="button" class="mc-pgprev" aria-label="Previous courses" disabled>{LI("left", 22)}</button><span class="mc-dots" role="group" aria-label="Pages of courses"></span><button type="button" class="mc-pgnext" aria-label="Next courses">{LI("arrow", 22)}</button></div></div></div>''',
    "mc-section mc-band-grey")

# ================================================================ §6 PATHWAYS (the audience cards with three numbered courses; no photo, no level legend) + the band
paths = [("id-badge", "maroon", "Core skills", "Every employee", "Strong everyday foundations.",
          "For new starters, support staff and specialists in every function.", ["Active Listening", "Business Etiquette", "Goal Setting Skills"]),
         ("people", "blue", "Team skills", "Teams & front-line staff", "Better teamwork and service.",
          "For teams in the office, on the floor or online, and the people who serve customers.", ["Team Building", "Resolving Team Conflict", "Delivering Service Excellence"]),
         ("crown", "green", "Leadership", "Managers & leaders", "Lead people and steer change.",
          "For supervisors, managers and heads of department who lead people and performance.", ["Transforming a Manager to Leader", "Performance Management", "Leading Effective Change"])]
def path(i, t, lv, nm, pr, d, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="mc-num">{k + 1}</span><span>{c}</span>{catchip(c)}') + "</li>" for k, c in enumerate(cs))
    return (f'<li class="mc-card mc-path{tc(t)}"><span class="mc-path__top">{tile(i, t, 24)}<span class="mc-tag t-{t}">{lv}</span></span>'
            f'<h3>{nm}</h3><p class="mc-path__pr">{pr}</p><p>{d}</p><p class="mc-path__h">Start with</p><ol>{ol}</ol></li>')
sec("pathways", head("Training for every role", "Who it’s for and where to start",
        "Every group in your organisation has a clear place to begin, with three real courses to start from. Leaders and managers also have a page of their own: "
        + ext(LEAD, f"Leadership Training Courses in {COUNTRY}", "mc-link mc-inl") + ".")
    + f'<ul class="mc-g3 mc-paths">{"".join(path(*p) for p in paths)}</ul>'
    + band("compass", "Not sure where to start?", "Tell us about your people, their roles and your goals, and we’ll recommend a starting point for each group.", "Get a Recommendation", CONTACT))

# ================================================================ §7 COMPARE (navy table head, category chips; phones: 4 stacked cards)
cmp = [("Business Writing", "pen", "maroon", "Reports, emails and proposals are long or unclear.", "Write clear, concise documents that get read and acted on.", "Anyone who writes at work."),
       ("Delivering Service Excellence", "headset", "blue", "Service is uneven or complaints are rising.", "Set service standards customers notice and remember.", "Front-line and customer-facing teams."),
       ("Time Management", "hourglass", "green", "Deadlines slip and priorities blur.", "Plan, prioritise and protect time for the work that matters.", "Busy professionals at any level."),
       ("Creative Problem Solving Skills", "bulb", "purple", "The usual fixes no longer work.", "Generate and test fresh ideas to solve stubborn problems.", "Teams facing recurring problems.")]
RQ = [("layers", "Category"), ("target", "When to choose"), ("compass", "Main purpose"), ("people", "Best for")]
thead = '<tr><th scope="col" class="mc-cmp__corner">Compare</th>' + "".join(
    f'<th scope="col">{ext(C(c)["url"], f"{tile(i, t, 20)}<span>{c}</span>")}</th>' for c, i, t, *_ in cmp) + "</tr>"
tbody = "".join(f'<tr><th scope="row">{I(ri, 18)}{rk}</th>' + "".join(
    f'<td>{catchip(c) if k == 0 else v[k - 1]}</td>' for c, i, t, *v in cmp) + "</tr>" for k, (ri, rk) in enumerate(RQ))
cards = "".join(f'<li class="mc-card{tc(t)}">' + ext(C(c)["url"], f'{tile(i, t, 20)}<b>{c}</b>', "mc-cmpc__h") + "<dl>"
                + "".join(f"<div><dt>{rk}</dt><dd>{catchip(c) if k == 0 else v[k - 1]}</dd></div>" for k, (ri, rk) in enumerate(RQ)) + "</dl></li>"
                for c, i, t, *v in cmp)
sec("compare", head("Shortlist with confidence", "Compare popular courses", "Four of our most requested courses side by side, so you can match the course to the need.")
    + f'<div class="mc-cmp"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="mc-cmpc">{cards}</ul>', "mc-section mc-band-grey")

# ================================================================ §8 JOURNEY (tinted circles on a dashed line) + the outcomes panel
steps = [("magnifier", "maroon", "Assess", "Find the skills your teams need most and where the gaps are."),
         ("id-badge", "blue", "Build", "Strengthen core skills: communication, productivity and focus."),
         ("people", "green", "Collaborate", "Work better together across teams, functions and with customers."),
         ("gears", "amber", "Apply", "Use the new tools on real work, with practice, feedback and follow-up."),
         ("rocket", "purple", "Sustain", "Turn new skills into habits that keep improving after the course.")]
# Tweaks 4 (user, 2026-12-16: "Each check item must only have 2 lines"): shortened to two lines at the 1440 column
aims = ["Clearer, more confident communication", "More consistent customer service",
        "Better planning and on-time delivery", "Stronger teamwork across departments",
        "Sounder decisions based on evidence", "Skills that keep growing with practice"]
sec("journey", head("From everyday skills to organisational capability", "Capability development journey",
        "People grow step by step, from strong everyday skills to lasting improvement across the organisation.", center=True)
    + '<ol class="mc-journey">' + "".join(f'<li class="t-{t}"><span class="mc-jc">{I(i, 30, t=t)}<span class="mc-jn">{k + 1}</span></span><h3>{a}</h3><p>{b}</p></li>'
                                        for k, (i, t, a, b) in enumerate(steps)) + "</ol>"
    + f'<div class="mc-outc"><p class="mc-outc__h">{tile("target", "maroon", 22)}<span><b>Your people become better able to</b>The outcomes each course is designed around</span></p><ul>'
    + "".join(f'<li>{I("tick", 20)}<span>{o}</span></li>' for o in aims) + "</ul></div>")

# ================================================================ §9 SKILLS (navy band, 6 translucent cards) + the band
GT = {"Core skills": "maroon", "Team skills": "blue", "Leadership": "green"}
skills = [("chat", "Core skills", "Communication", "Speak, write and present with clarity, and listen so people feel heard."),
          ("clock", "Core skills", "Productivity", "Plan, prioritise and manage time and energy for the work that matters."),
          ("people", "Team skills", "Collaboration", "Build trust, share information and solve problems together across teams."),
          ("heart", "Team skills", "Customer focus", "Understand customer needs, handle complaints and serve with consistency."),
          ("bulb", "Leadership", "Problem solving", "Analyse problems, weigh options and make sound decisions with confidence."),
          ("crown", "Leadership", "Leading people", "Lead and motivate teams, give feedback and steer change at every level.")]
sec("skills", head("The capabilities behind high-performing teams", "Skills & capabilities",
        f"Six capabilities run through our courses, the everyday skills {COUNTRY} organisations rely on to serve customers, work well together and deliver results.")
    + '<ul class="mc-g3 mc-skills">' + "".join(f'<li class="mc-skill t-{ROT[k]}">{tile(i, ROT[k], 22, "mc-ic mc-ic--solid")}{chip(lv, GT[lv])}<h3>{a}</h3><p>{b}</p></li>'
                                             for k, (i, lv, a, b) in enumerate(skills)) + "</ul>"
    + band("chart", "From knowledge to capability", "Every course is built around practice, so new skills carry into the working week.", f"Explore All {N} Courses", CAT, dark=True),
    "mc-section mc-navy")

# ================================================================ §10 APPLICATIONS (department cards with tinted heads; no photo) + the band
apps = [("gears", "maroon", "Operations", ["Run meetings and processes that work", "Solve problems with structured tools", "Improve productivity and quality", "Write clear procedures and reports"]),
        ("chart", "blue", "Sales & marketing", ["Build a repeatable sales process", "Negotiate and close with confidence", "Plan campaigns and market online", "Present and persuade clearly"]),
        ("headset", "green", "Customer service", ["Deliver consistent service standards", "Handle complaints and difficult customers", "Listen and respond with empathy", "Build loyalty and repeat business"]),
        ("heart", "amber", "HR & people teams", ["Onboard and develop new staff", "Manage performance and feedback", "Build inclusive, respectful workplaces", "Train the trainers in-house"]),
        ("org-chart", "purple", "Project teams", ["Plan and deliver projects on time", "Collaborate across functions", "Manage stakeholders and risks", "Keep teams aligned and productive"]),
        ("crown", "cyan", "Management", ["Lead and motivate teams", "Coach and give feedback", "Make sound decisions", "Lead change and strategy"])]
sec("applications", head("Training where work actually happens", "Workplace applications",
        "New skills show up in every function. Here is how they apply in the teams our clients most often train.")
    + f'''<ul class="mc-g3 mc-apps">{"".join(f'<li class="mc-card mc-app{tc(t)}"><span class="mc-app__h t-{t}">{I(i, 22, t=t)}<h3>{nm}</h3></span><ul>' + "".join(f"<li>{I('tick', 16)}{x}</li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps)}</ul>'''
    + band("briefcase", "Discuss your use cases", "Tell us which teams you want to develop, and we’ll suggest the courses that fit.", "Discuss Your Use Cases", CONTACT))

# ================================================================ §11 IN QATAR (copy + 4 cards left; the place panel right: the Qatar outline, its 4 places, 2 fact cards)
CITIES4 = ["Doha", "Al Rayyan", "Al Wakrah", "Al Khor"]
QMAP = json.load(open(os.path.join(os.path.dirname(HERE), "map", "qatar-map.json"), encoding="utf-8"))
QK = 380.0; QKX = QK * 0.90408                                   # cos(25.3°): the leadership page's projection
qx = lambda lon: (lon - 50.70) * QKX
qy = lambda lat: (26.22 - lat) * QK
def _qdp(pts, tol):
    if len(pts) < 3: return pts
    (ax, ay), (bx, by) = pts[0], pts[-1]; dx, dy = bx - ax, by - ay; L = (dx * dx + dy * dy) ** .5
    dmax, idx = 0, 0
    for i in range(1, len(pts) - 1):
        px, py = pts[i]
        d = abs(dy * px - dx * py + bx * ay - by * ax) / L if L else ((px - ax) ** 2 + (py - ay) ** 2) ** .5
        if d > dmax: dmax, idx = d, i
    return _qdp(pts[:idx + 1], tol)[:-1] + _qdp(pts[idx:], tol) if dmax > tol else [pts[0], pts[-1]]
def qmap():
    land = []
    for r in QMAP["country"]:
        p = _qdp([(qx(a), qy(b)) for a, b in r], 0.9)
        xs, ys = [a for a, _ in p], [b for _, b in p]
        if len(p) < 4 or (max(xs) - min(xs)) * (max(ys) - min(ys)) < 12: continue
        land.append("M" + " ".join(f"{a:.1f} {b:.1f}" for a, b in p[:-1]) + "Z")
    lbl = {"Doha": (20, 11, "start"), "Al Rayyan": (-16, 10, "end"), "Al Wakrah": (16, 22, "start"), "Al Khor": (16, 10, "start")}
    mk = []
    for c in CITIES4:
        x, y = qx(QMAP["places"][c][0]), qy(QMAP["places"][c][1]); dx, dy, an = lbl[c]
        main = c == "Doha"
        dots = ('<circle class="mc-mk__halo" r="24"/><circle class="mc-mk__pulse" r="12"/><circle class="mc-mk__dot" r="12"/><circle class="mc-mk__in" r="4.5"/>'
                if main else '<circle class="mc-mk__hit" r="18"/><circle class="mc-mk__dot" r="8"/>')
        mk.append(f'<g class="mc-mk{" mc-mk--main" if main else ""}" data-city="{c}" transform="translate({x:.1f} {y:.1f})" tabindex="0" role="button" aria-label="{c}">'
                  f'{dots}<text class="mc-mk__l" x="{dx}" y="{dy}" text-anchor="{an}">{c}</text></g>')
    return (f'<svg class="mc-qmap" viewBox="0 0 560 680" role="group" aria-label="Map of {COUNTRY}: we deliver onsite in {", ".join(CITIES4[:-1])} and {CITIES4[-1]}">'
            f'<path class="mc-qmap__land" d="{"".join(land)}"/>{"".join(mk)}</svg>')
kways = [("briefcase", "maroon", "Industry-relevant examples", "Scenarios matched to your sector and your teams’ daily work."),
         ("globe", "blue", "Working across cultures", f"Practical tools for the multicultural teams of {COUNTRY}’s workplaces."),
         ("bank", "green", "Local workplace context", "Examples and activities shaped around your organisation and its ways of working."),
         ("map-pin", "amber", "Regional reach", f"Onsite in {COUNTRY}’s main cities, or live online wherever your teams are.")]
sec("local", f'''<div class="mc-local"><div class="mc-local__l">{head(f"Built for {COUNTRY} workplaces", f"Corporate training in {COUNTRY}",
        f"Corporate training courses for organisations across {COUNTRY}, delivered onsite at your premises or live online, with examples that fit the way your teams work.")}
<ul class="mc-g2 mc-kways">{"".join(f'<li class="mc-card mc-kway{tc(t)}">{tile(i, t)}<span><h3>{a}</h3><p>{b}</p></span></li>' for i, t, a, b in kways)}</ul></div>
<div class="mc-place"><p class="mc-place__h">Across {COUNTRY}, onsite or online</p>
<ul class="mc-place__f"><li><b>{N}</b><span>courses in {NC} categories</span></li><li><b>2 ways</b><span>onsite across {COUNTRY} or live online</span></li></ul>
<div class="mc-place__geo">{qmap()}
<ul class="mc-place__c" aria-label="Cities">{"".join(f'<li data-city="{c}">{I("map-pin", 14, d="#1A2352", g2="#fff")}{c}</li>' for c in CITIES4)}</ul></div>
<p class="mc-place__note">{I("monitor", 16, d="#1A2352", g2="#fff")}<span>Live online: wherever your teams work in {COUNTRY}</span></p></div></div>''', "mc-section mc-band-grey")

# ================================================================ §12 DELIVERY (the step row with hairlines; the ticks)
dsteps = [("magnifier", "maroon", "Understand", "We learn about your goals, your people and the challenges they face."),
          ("pen", "blue", "Contextualise", "We shape examples and activities around your industry and workplace."),
          ("lectern", "green", "Learn", "Participants gain practical tools and frameworks from an experienced facilitator."),
          ("dialogue", "amber", "Practise", "Role plays, discussions and exercises let everyone try the skills safely."),
          ("clipboard", "purple", "Apply", "Each participant leaves with an action plan for their own work.")]
# Tweaks 4 (user, 2026-12-16: "Each check item must only 1 lines"): shorter items, two columns of four, one line each from a 768px column
# Tweaks 5 (user: "Lengthen each but do not wrap each item"): longer again, still one line each (two columns from a 900px column)
expect = ["Expert-led, facilitated group discussion", "Practical exercises, tools and templates", "Peer learning across teams and functions",
          "Course materials and tools to keep", "Realistic scenarios from your workplace", "Reflection on personal and team growth",
          "A personal action plan for the workplace", "A reply to enquiries within 1 working day"]
sec("delivery", head("A practical learning experience", "How training is delivered",
        "Every course follows the same five steps, so learning turns into action back at work.")
    + '<ol class="mc-dsteps">' + "".join(f'<li class="t-{t}"><span class="mc-ds__top">{tile(i, t)}<small>Step {k + 1}</small></span><h3>{a}</h3><p>{b}</p>'
                                       + (f'<span class="mc-ds__arr" aria-hidden="true">{I("arrow", 14)}</span>' if k < 4 else "") + "</li>"
                                       for k, (i, t, a, b) in enumerate(dsteps)) + "</ol>"
    + f'<div class="mc-expect"><p class="mc-expect__h">{I("clipboard", 28)}<b>What you can expect</b></p><ul>'
    + "".join(f'<li>{I("tick", 20)}<span>{x}</span></li>' for x in expect) + "</ul></div>")

# ================================================================ §13 FORMATS (big figure + unit, delivery bar, legend) + the band
fmts = [("45–90", "minutes", "maroon", "Lunch and learn", "Short, focused talks for busy teams.", "ov", "Minimal time away from work."),
        ("3–4", "hours", "blue", "Half-day", "One focused skill and practical tools.", "ov", "One skill, practised in depth."),
        ("1", "day", "green", "1-day", "Core skills for a team, in 6–7 hours.", "ovb", "Balanced depth and practice."),
        ("2", "days", "amber", "2-day", "In-depth learning, practice and action planning.", "ovb", "Practise, get feedback, plan."),
        ("3–8", "sessions", "purple", "Multi-session", "Several courses or one topic over weeks.", "ovb", "Reinforced between real work."),
        ("Your", "programme", "cyan", "Custom programme", "Unique organisational needs and priorities.", "ovb", "Courses built around your goals.")]
DEL = [("o", "Onsite"), ("v", "Virtual"), ("b", "Blended")]
FMT_CLOCK = ('<svg class="mc-fmt__ic" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" role="presentation" focusable="false">' + CLOCK + "</svg>")
def fmt(fig, unit, t, nm, bf, dl, kb_):
    bar = "".join(f'<i class="{"on" if k in dl else "off"}"></i>' for k, _ in DEL)
    lg = "".join(f'<li class="on c{n + 1}"><i></i>{w}</li>' for n, (k, w) in enumerate(DEL) if k in dl)
    return (f'<li class="mc-card mc-fmt{tc(t)}"><span class="mc-fmt__top"><span class="mc-fig{" mc-fig--w" if len(fig) > 2 else ""}"><b>{fig}</b>{unit}{FMT_CLOCK}</span></span>'
            f'<h3>{nm}</h3><p>{bf}</p><span class="mc-fbar">{bar}</span><ul class="mc-flg">{lg}</ul><p class="mc-fmt__k">{LI("star", 16, g2=VARS["maroon"])}<span>{kb_}</span></p></li>')
sec("formats", head("Match the format to the outcome", "Programme formats & duration",
        "Choose a format that fits your goals, timeline and team availability, from a lunch-time talk to a programme over several weeks.",
        side=f'<p class="mc-sidefact">{LI("clock", 20)}<span>45 minutes to several weeks</span></p>')
    + '<ul class="mc-g3 mc-fmts">' + "".join(fmt(*f) for f in fmts) + "</ul>"
    + band("calendar", "Help me choose the right format", "Tell us about your goals, audience and timeline, and we’ll recommend the format that fits.", "Get a Recommendation", CONTACT),
    "mc-section mc-band-grey")

# ================================================================ §14 STANDARD VS CUSTOMISED (two lists + 5 ways) + the band
std = ["Research-based content and proven frameworks", "A structured learning journey", "Interactive, practical activities", "Quality course materials and tools", "A focus on workplace application"]
cus = ["Case studies and examples from your industry", "Role plays based on your real situations", "Your terminology, policies and values",
       "Focus areas aligned to your strategic goals", f"Session length, format and location in {COUNTRY}"]
ways = [("funnel", "maroon", "Contextualise", "Your business context and challenges"), ("id-badge", "blue", "Personalise", "Your people, roles and experience"),
        ("map-pin", "green", "Localise", f"{COUNTRY}’s workplaces and culture"), ("target", "amber", "Align", "Your strategy and current initiatives"),
        ("column-chart", "purple", "Measure", "The outcomes and measures you choose")]
# Tweaks 7–8 (user, 2026-12-16: "Find me a diff design (Give me 3 options)", then "I can't see the options in the draft"): the three
# options stacked on the draft, each with a temporary label, until the user picks one (then only that one stays, unlabelled)
TICK = I("tick", 20)
def _opt(k, name, body):
    return f'<div class="mc-sxopt"><p class="mc-sxlbl">Option {k} · {name}</p>{body}</div>'
# Tweaks 9 (user, 2026-12-16: "I don't like all 3"): three new directions D/E/F, none a pair of ticked lists
STD_IC = ["book", "signpost", "people", "clipboard", "briefcase"]          # one library icon per standard item
CUS_IC = ["bank", "dialogue", "pen", "target", "calendar"]                 # one per customised item
def _tiles(items, icons, t):
    return "".join(f'<li>{tile(ic, t, 26)}<span>{x}</span></li>' for x, ic in zip(items, icons))
MATRIX = [(std[0], 1, 1), (std[1], 1, 1), (std[2], 1, 1), (std[3], 1, 1), (std[4], 1, 1),
          (cus[0], 0, 1), (cus[1], 0, 1), (cus[2], 0, 1), (cus[3], 0, 1), (cus[4], 0, 1)]
YES = f'<span class="mc-sxe__y">{I("tick", 22)}<span class="mc-sr">Included</span></span>'
NO = '<span class="mc-sxe__n" aria-label="Not included">–</span>'
STD_OPTIONS = (
    _opt("D", "Icon tiles in two rows",
         '<div class="mc-sxd">'
         f'<div class="mc-sxd__row t-blue"><p class="mc-sxd__lbl"><small>The frame</small><b>What stays standard</b><span>Every course, every time</span></p><ul>{_tiles(std, STD_IC, "blue")}</ul></div>'
         f'<div class="mc-sxd__row t-maroon"><p class="mc-sxd__lbl"><small>Your version</small><b>What we customise</b><span>Shaped around your organisation</span></p><ul>{_tiles(cus, CUS_IC, "maroon")}</ul></div></div>')
    + _opt("E", "Comparison table",
           '<div class="mc-sxe"><table><thead><tr><th scope="col"><span class="mc-sr">What you get</span></th><th scope="col">Standard course</th>'
           '<th scope="col" class="mc-sxe__hi">Customised programme<small>Built around your organisation</small></th></tr></thead><tbody>'
           + "".join(f'<tr><th scope="row">{x}</th><td>{YES if s else NO}</td><td class="mc-sxe__hi">{YES if c else NO}</td></tr>' for x, s, c in MATRIX)
           + "</tbody></table></div>")
    + _opt("F", "Two statement cards with chips",
           '<div class="mc-sxf">'
           f'<div class="mc-sxf__c mc-sxf__c--std"><p class="mc-sxf__k"><b>5</b><span>things that stay<br>the same</span></p><ul>{"".join(f"<li>{x}</li>" for x in std)}</ul></div>'
           f'<div class="mc-sxf__c mc-sxf__c--cus"><p class="mc-sxf__k"><b>5</b><span>things we tailor<br>to you</span></p><ul>{"".join(f"<li>{x}</li>" for x in cus)}</ul></div></div>'))
def stdbox(title, icon, t, items):
    return (f'<div class="mc-card mc-std{tc(t)}"><p class="mc-std__h">{tile(icon, t, 24)}<b>{title}</b></p><ul>'
            + "".join(f'<li>{I("tick", 20)}<span>{x}</span></li>' for x in items) + "</ul></div>")
sec("custom", head("Programme design", "Standard or customised training?",
        "Proven frameworks stay the same; the examples, activities and focus change to fit your organisation.", center=True)
    + STD_OPTIONS
    + '<ul class="mc-ways">' + "".join(f'<li class="t-{t}">{I(i, 26)}<b>{a}</b><span>{b}</span></li>' for i, t, a, b in ways) + "</ul>"
    + band("toggle", "Need a programme built around your organisation?", f"See how we customise corporate training for teams across {COUNTRY}.", "Discuss Customised Training", CUSTOM))

# ================================================================ §15 FACILITATORS (3 × 2 cards) + the band
crit = [("cap", "maroon", "Subject expertise", "Deep knowledge of the course topic, its models and good practice."),
        ("briefcase", "blue", "Workplace experience", "Real experience of the work your people do."),
        ("people", "green", "Audience fit", "Matched to your participants’ level and function."),
        ("bank", "amber", "Industry relevance", "Experience in your sector or similar environments."),
        ("lectern", "purple", "Delivery capability", "Engaging facilitation, onsite or live online."),
        ("clipboard", "cyan", "Programme requirements", "Matched to your goals, format and customisation needs.")]
sec("facilitators", head("Expert facilitators", "The right expertise for the requirement",
        "We match each programme with an experienced facilitator who has the right subject knowledge, workplace experience and industry background.")
    + '<ul class="mc-g3 mc-facs">' + "".join(f'<li class="mc-card mc-fac{tc(t)}">{tile(i, t)}<span><h3>{a}</h3><p>{b}</p></span></li>' for i, t, a, b in crit) + "</ul>"
    + band("medal", "Matched to your organisational goals", "We match facilitators to your objectives, audience and context for a relevant, engaging programme.", "Find the Right Facilitator", CONTACT),
    "mc-section mc-band-grey")

# ================================================================ §16 TESTIMONIALS (navy band, 3 white quote cards; the leadership page's 3 real reviews, word for word)
revs = [("Singapore Institute of Management", "2023/05/Singapore-Institute-of-Management-Group-Limited-200x96-1.png", 200, 96,
         "Good if can also tailor to the level of participants in the workshop (similar to how it was conducted today). The trainer is very flexible!"),
        ("Global PSA", "2023/05/Global-PSA-Singapore.png", 168, 81,
         "It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills."),
        ("FrieslandCampina Development Centre AMEA Pte Ltd", "2023/05/Friesland.png", 200, 132,
         "I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.")]
sec("testimonials", head("Client feedback", "What participants say", None,
        side=ext(REVIEWS, f'Read All Reviews {LI("upright", 16, d="#1A2352")}', "mc-link mc-link--light"))
    + '<ul class="mc-g3 mc-revs">' + "".join(f'<li class="mc-rev"><span class="mc-rev__q">{I_line(QUOTE, 26, 0)}</span><blockquote>“{q}”</blockquote>'
                                           f'<p class="mc-rev__by"><span class="mc-rev__logo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span><b>{nm}</b></p></li>'
                                           for nm, f, w, h, q in revs) + "</ul>", "mc-section mc-navy")

# ================================================================ §17 TRAINING IN PRACTICE (tinted-head cards, a 4-row table; example programmes, no results) + the band
prac = [("truck", "maroon", "Manufacturing", "Teams that solve problems together",
         "Production, quality and logistics teams work in silos, so problems pass between them.", "Supervisors and team members from each function, trained together.",
         "Teamwork Communication, then Creative Problem Solving Skills.", "Designed so mixed teams solve a real cross-functional problem and agree how they will work together."),
        ("bank", "blue", "Financial services", "Clearer writing, faster decisions",
         "Long reports and unclear emails slow approvals and create rework.", "Analysts, team leaders and managers who write for clients and decision-makers.",
         "Business Writing with Writing Effective Emails.", "Designed so participants rewrite live documents and use shared templates for reports and emails."),
        ("house", "green", "Tourism & hospitality", "One service standard for every guest",
         "Guest experience differs from shift to shift, and complaints take too long to close.", "Front-office, guest-relations and service staff with their supervisors.",
         "Delivering Service Excellence, then Handling Difficult Customers.", "Designed so staff practise real complaint cases and agree one service standard.")]
for c in ["Teamwork Communication", "Creative Problem Solving Skills", "Business Writing", "Writing Effective Emails", "Delivering Service Excellence", "Handling Difficult Customers"]:
    assert c in BY_NAME, c   # the courses the example programmes name
def case(i, t, sector, title, *vals):
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in zip(["Challenge", "Audience", "Solution", "Application"], vals))
    return (f'<li class="mc-card mc-case{tc(t)}"><span class="mc-case__h t-{t}">{I(i, 24, t=t)}<b>{sector}</b></span>'
            f'<h3>{title}</h3><dl>{dl}</dl></li>')
sec("practice", head("Illustrative examples", "Training in practice",
        "Example programmes showing how corporate training is shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")
    + '<ul class="mc-g3 mc-cases">' + "".join(case(*p) for p in prac) + "</ul>"
    + band("briefcase", "Plan a programme like these", "Tell us about your challenge and your people, and we’ll suggest the courses and format to start with.", "Plan Your Programme", CONTACT))

# ================================================================ §18 INSIGHTS: the head across the top, the 5 ideas as a row of cards (no photo, no links)
# Tweaks 3 (user, 2026-12-16: "Restructure the section layout"): the head-left / stacked-cards-right layout left the left column
# empty under the head; now the head spans the content width and the ideas sit in one row of five (tinted number tile, title,
# line; the lines start level), two columns with the fifth across below a 1000px column, one on phones
ins = [("Skills fade without practice", "Learning sticks when people use it at work within days of the course."),
       ("Focused beats general", "A practical course on one clear skill does more than a broad overview."),
       ("Teams learn faster together", "Training a whole team builds a shared language and shared habits."),
       ("Managers make it stick", "When managers follow up, new skills become everyday practice."),
       ("Context changes application", f"Good practice holds, but how it is applied depends on {COUNTRY}’s workplaces and teams.")]
sec("insights", head("Corporate training insights", "Ideas that shape our programmes",
        "Five ideas we design every course around, whatever the topic, the team or the format.")
    + f'''<ol class="mc-ideas">{"".join(f'<li class="mc-card mc-idea t-{ROT[k]}"><span class="mc-idea__n">{k + 1:02d}</span><h3>{a}</h3><p>{b}</p></li>' for k, (a, b) in enumerate(ins))}</ol>''',
    "mc-section mc-band-grey")

# ================================================================ §19 MORE WAYS TO TRAIN (the leadership related cards with their banners → the site's 3 other hubs)
def _dots(x0, y0, nx, ny, step, r=2):
    return "".join(f'<circle class="k2" cx="{x0 + i * step}" cy="{y0 + j * step}" r="{r}"/>' for i in range(nx) for j in range(ny))
REL_ART = [
    '<path class="k1" d="M0 50C60 28 120 70 200 46S330 24 400 42V84H0z"/><path class="k2" d="M0 66C70 50 140 82 220 62S340 46 400 58V84H0z"/>'
    '<path class="kg" d="M0 38C70 18 130 56 210 34S330 14 400 28"/><circle class="km" cx="318" cy="22" r="4.5"/><circle class="k2" cx="342" cy="31" r="3"/>',
    '<g class="kl"><circle cx="360" cy="98" r="34"/><circle cx="360" cy="98" r="58"/><circle cx="360" cy="98" r="82"/><circle cx="360" cy="98" r="106"/></g>'
    '<circle class="k1" cx="360" cy="98" r="34"/><path class="kg" d="M254 98A106 106 0 0 1 300 11"/>' + _dots(28, 20, 6, 3, 16) + '<circle class="km" cx="300" cy="11" r="4.5"/>',
    '<path class="k1" d="M0 84V68H70V56H140V44H210V32H280V20H400V84z"/><path class="k2" d="M0 84V76H90V66H180V56H270V46H400V84z"/>'
    '<circle class="k0 kring" cx="346" cy="22" r="13"/><path class="kg" d="M20 60C110 58 220 40 330 24"/><circle class="km" cx="330" cy="24" r="4.5"/>']
def rel_art(k):
    # Tweaks 4 (user, 2026-12-16: "Enlarge the banner for each card"): 76 → 120px; the art drawn 1.25× in a 400 × 120 box
    # (inner group: the hover's CSS transform on .mv would replace a transform attribute on the same element)
    return (f'<span class="mc-rel__art" aria-hidden="true"><svg viewBox="0 0 400 120" preserveAspectRatio="xMidYMid slice" focusable="false">'
            f'<rect class="k0" width="400" height="120"/><g class="mv"><g transform="translate(-50 15) scale(1.25)">{REL_ART[k]}</g></g></svg></span>')
rel = [("crown", "maroon", f"Leadership Training Courses in {COUNTRY}", LEAD),
       ("toggle", "blue", f"Customized Corporate Training in {COUNTRY}", CUSTOM),
       ("lectern", "green", f"Lunch &amp; Learn Talks in {COUNTRY}", LUNCH)]
sec("related", head("More ways to train", f"Explore more training in {COUNTRY}",
        "Leadership courses in one place, programmes built around your organisation, and short talks for busy teams.")
    + '<ul class="mc-g3 mc-rels">' + "".join("<li>" + ext(u, f'{rel_art(k)}<span class="mc-rel__row">{tile(i, t)}<b>{a}</b><span class="mc-rel__go">{LI("arrow", 18)}</span></span>', f"mc-card mc-rel t-{t}") + "</li>"
                                           for k, (i, t, a, u) in enumerate(rel)) + "</ul>")

# ================================================================ §20 FAQ: exactly 10, two columns of five, the leadership page's 4 group heads + the band
GROUPS = [("book", "maroon", "Definition", [
    ("What is corporate training?", "Corporate training is practical learning for employees, delivered for an organisation, that builds the skills people use at work: communication, customer service, teamwork, problem solving, leadership and more."),
    ("Which courses do you offer?", f"{N} courses in {NC} categories, from career and communication skills to sales, strategy tools and leadership. Use the course directory above to browse a category or search for a topic."),
    ("Who is corporate training for?", "Anyone in your organisation: new starters, front-line and support staff, specialists, team leaders and senior managers. Courses can run for one team or for groups from several departments.")]),
    ("funnel", "blue", "Selection", [
    ("How do I choose the right course?", "Start with the problem you want to solve and the people involved. Tell us about them through our Contact page and we will recommend the courses and format that fit."),
    ("Can several courses be combined into one programme?", "Yes. Courses from different categories can be combined into one programme over several sessions, for example communication, teamwork and customer service for a front-line team.")]),
    ("scales", "green", "Comparison", [
    ("Can you customise a course?", "Yes. Every course can be contextualised to your organisation’s training needs, with examples, scenarios and activities from your industry, and aligned to your goals."),
    ("Is live online training as effective as onsite?", "Both are live and interactive. Onsite training suits teams who can meet in one place; live online training suits teams spread across locations, with breakout exercises and practice. Blended programmes combine the two."),
    ("What is the difference between a lunch talk and a course?", "A lunch and learn talk is a short, focused session of 45 to 90 minutes for busy teams; a course runs from half a day to several days, with more depth, practice and action planning.")]),
    ("calendar", "amber", "Commercial & logistics", [
    (f"Where do you deliver corporate training in {COUNTRY}?", f"Onsite at your premises or a venue of your choice across {COUNTRY}, including {', '.join(CITIES4[:-1])} and {CITIES4[-1]}, or live online wherever your teams work."),
    ("How long are the courses, and how do we get a quotation?", "Courses run from half a day to five days, and programmes can run over several weeks. Send us your requirements through our Contact page and we will get back to you in less than 1 working day with a tailored proposal.")])]
assert sum(len(g[3]) for g in GROUPS) == 10
n_ = 0
# Tweaks 4 (user, 2026-12-16: "Ungroup and go back to 5 row per each columns of 2"): no group heads; two cards of five questions
def fgroup(t, qs):
    global n_
    out = f'<div class="mc-fg mc-fg--plain t-{t}">'
    for q, a in qs:
        n_ += 1
        out += (f'<details class="mc-faq" name="mc-faq"><summary><span class="mc-faq__n">{n_:02d}</span><span class="mc-faq__q">{q}</span>'
                f'<span class="mc-pm" aria-hidden="true"></span></summary><div class="mc-faq__a"><p>{a}</p></div></details>')
    return out + "</div>"
cols = [q for g in GROUPS[:2] for q in g[3]], [q for g in GROUPS[2:] for q in g[3]]
assert [len(c) for c in cols] == [5, 5]
sec("faq", head("Frequently asked questions", f"Common questions about corporate training in {COUNTRY}")
    + '<div class="mc-faqs">' + "".join('<div class="mc-faqcol">' + fgroup("maroon", col) + "</div>" for col in cols) + "</div>"
    + band("chat", "Still have a question?", "Our team will help you choose the right course and format, and reply within 1 working day.", "Ask Us Anything", CONTACT),
    "mc-section mc-band-grey")

# ================================================================ §21 CTA (maroon band, BG-01 faint under it + the pattern; centred)
pts = [("book", f"{N} courses in {NC} categories"), ("target", "Practical and relevant"), ("medal", "Experienced facilitators"),
       ("map-pin", f"Onsite or online in {COUNTRY}")]   # the 4th: Tweaks 8 (user: "Add one more")
H.append(f'''<section id="mc-cta" class="mc-cta"><div class="mc-cta__bg" data-img="BG-01">{pic("BG-01", "mc-cta__img")}</div>
<div class="mc-wrap mc-cta__in"><p class="mc-eye">Corporate training in {COUNTRY}</p>
<h2 class="mc-h2">Build a more capable team across {COUNTRY}</h2>
<p class="mc-cta__p">Tell us what your people need to do better, and we’ll recommend the courses, format and duration that fit your team.</p>
<div class="mc-btns"><a class="mc-btn mc-btn--white" href="{CAT}">Explore All {N} Courses</a>{ext(CONTACT, "Get a Recommendation", "mc-btn mc-btn--wline")}</div>
</div>
<div class="mc-cta__bar"><ul class="mc-wrap mc-cta__pts">{"".join(f"<li>{I(i, 20, d=VARS['maroon'], g2='#fff')}{x}</li>" for i, x in pts)}</ul></div></section>''')   # Tweaks 8: the bar spans the page width, its cells the content width   # the service strip removed (Tweaks 5, user 2026-12-16: "Remove this")  # Tweaks 7: the points moved under the buttons, a strip on the band's bottom edge

# ================================================================ §22 FOOTER: the KTI global footer in the page (Avada), the home page's details (DOMAIN.md → Footer details)
FCATS = [(c, f"{SITE}/{s}-training-courses-in-qatar/") for c, s in [
         ("Leadership Training", "leadership"), ("Management Training", "management"),
         ("Corporate Communication", "corporate-communication"), ("Sales Training", "sales"),
         ("Negotiation Skills", "negotiation-skills"), ("Customer Service", "customer-service"),
         ("Soft Skills", "soft-skills"), ("HR Management", "human-resource-management")]]
_FT = ks.site_footer(X, S, FCATS, spelling="UK")
_FI = kb.icons(ks.FOOT_ICONS, ks.FOOT_FILLED)
for _n, _lib in {"mail": "envelope", "globe": "globe", "pin": "map-pin", "clock": "clock", "arrow": "arrow"}.items():
    assert _FI(_n) in _FT, f"footer icon {_n} not found"
    _FT = _FT.replace(_FI(_n), LI(_lib, 18))
for _a, _b in [(">Contact Us</a></li></ul>", f">Contact Us</a></li><li>{ext(SITE + '/download-2021-brochure/', 'Download Course Brochure')}</li></ul>"),
               ("<h3>Contact Us</h3><ul>", f'<h3>Contact Us</h3><ul><li>{LI("smartphone", 18)}<a href="tel:+6567146663">+65 6714 6663</a></li>')]:
    assert _FT.count(_a) == 1, _a
    _FT = _FT.replace(_a, _b)
_FT, _n = re.subn(r'<div class="mc-fbar">.*?</div>', '<div class="mc-fbar">' + "".join([
    f"<span>Copyright © {ks.YEARS}</span>", ext(SITE + "/", "Knowles Training Institute Qatar"), "<span>All Rights Reserved</span>",
    ext("https://knowlesti.sg/privacy-policy/", "Privacy Policy"), ext("https://knowlesti.sg/terms-conditions/", "Terms and Conditions"),
    ext("https://knowlesti.sg/cookies/", "Cookies")]) + "</div>", _FT)
assert _n == 1
H.append(_FT)

ORDER = ["hero", "what", "problems", "popular", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
assert re.findall(r'<section id="mc-([a-z]+)"', "".join(H)) == ORDER, "the checklist's order (section-map.md)"

# the CTA photo's fade (Tweaks 4, U27): smootherstep t³(6t²−15t+10), 14 stops, solid at 55% of the photo's width
MASK_CTA = "linear-gradient(90deg," + ",".join(f"rgba(0,0,0,{(x := k / 13) ** 3 * (6 * x * x - 15 * x + 10):.3f}) {55 * x:.1f}%" for k in range(14)) + ")"
# ================================================================ this page's own layer (what the leadership page has no part for)
OWN = r"""
/* ---------------------------------------------------------------- Qatar corporate mother page (2026-12-16): only what the leadership page has no part for */
.mc-page section[id]{scroll-margin-top:16px}
.admin-bar .mc-page section[id]{scroll-margin-top:48px}
.mc-page .mc-inl{display:inline;font-size:inherit;text-decoration:underline;text-underline-offset:3px}
/* §5 the course directory: Nigeria's (Tweaks 1, user 2026-12-16) in this page's colours: the search beside the heading, the
   category list left (it sets the height), compact numbered cards paged sideways, the count + pager under the course column */
.mc-page #mc-catalogue .mc-headrow{align-items:flex-end}
.mc-page #mc-catalogue .mc-headside{flex:0 1 440px;min-width:0;padding-bottom:0}
.mc-page .mc-sform{display:flex;align-items:center;gap:10px;height:56px;box-sizing:border-box;margin:0;padding:0 6px 0 16px;border:1px solid #DCDDE5;border-radius:12px;background:#fff;box-shadow:0 10px 24px -18px rgba(20,27,63,.45);transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mc-page .mc-sform>svg{flex:none;color:var(--maroon)}
.mc-page .mc-sform input[type=search]{-webkit-appearance:none;appearance:none;flex:1;min-width:0;width:auto!important;height:44px!important;margin:0!important;padding:0 4px!important;border:0!important;border-radius:0!important;background:transparent!important;box-shadow:none!important;font-family:var(--bf)!important;font-size:16px!important;line-height:normal!important;color:var(--n)!important;outline:0}
.mc-page .mc-sform input[type=search]::placeholder{color:#7A7F90;opacity:1}
.mc-page .mc-sform input[type=search]::-webkit-search-cancel-button{-webkit-appearance:none;display:none}
.mc-page .mc-sform:focus-within{border-color:var(--maroon);box-shadow:0 0 0 4px rgba(122,23,55,.14)}
.mc-page .mc-sform button{flex:none;height:44px;margin:0;padding:0 24px;border:0;border-radius:9px;background:var(--maroon);color:#fff;font:700 15px/1 var(--bf);cursor:pointer;transition:background-color .2s var(--ease)}
.mc-page .mc-sform button:hover{background:var(--maroon2)}
.mc-page .mc-sform button:focus-visible{outline:2px solid var(--maroon);outline-offset:2px}
.mc-page .mc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.mc-page .mc-dir{display:grid;grid-template-columns:280px minmax(0,1fr);gap:22px;align-items:stretch;margin-top:28px}
.mc-page .mc-side{align-self:start;display:grid;gap:8px;margin:0;padding:12px;list-style:none;border:1px solid var(--line);border-radius:16px;background:#fff;box-shadow:0 12px 26px -20px rgba(20,27,63,.45)}
.mc-page .mc-side>li{margin:0;padding:0}
.mc-page .mc-fb{display:grid;grid-template-columns:22px minmax(0,1fr) auto;align-items:center;gap:12px;width:100%;margin:0;padding:10px 12px;border:0;border-radius:10px;background:transparent;color:var(--n);font:600 14px/1.3 var(--bf);text-align:left;cursor:pointer;transition:background-color .2s var(--ease),color .2s var(--ease)}
.mc-page .mc-fb svg{color:var(--maroon)}
.mc-page .mc-fb b{min-width:30px;padding:2px 8px;border-radius:999px;background:var(--band);font-size:12.5px;font-weight:700;text-align:center;color:var(--mut)}
.mc-page .mc-fb:hover{background:var(--band)}
.mc-page .mc-fb.is-on{background:var(--maroon);color:#fff}
.mc-page .mc-fb.is-on svg{color:#fff}
.mc-page .mc-fb.is-on svg [fill="#fff"]{fill:var(--maroon)}
.mc-page .mc-fb.is-on svg [stroke="#fff"]{stroke:var(--maroon)}
.mc-page .mc-fb.is-on b{background:rgba(255,255,255,.16);color:#fff}
.mc-page .mc-fb:focus-visible{outline:2px solid var(--maroon);outline-offset:2px}
.mc-page .mc-fb[data-cat]{scroll-margin-left:12px}
.mc-page .mc-listwrap{display:flex;flex-direction:column;min-width:0;min-height:0;contain:size}
.mc-page .mc-list{flex:1 1 0%;min-height:0;display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 20px) / 3);grid-template-rows:repeat(11,minmax(0,1fr));gap:10px;align-content:stretch;margin:0;padding:4px 2px;list-style:none;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-padding-left:2px;scrollbar-width:none}
.mc-page .mc-list::-webkit-scrollbar{display:none}
.mc-page .mc-list:focus-visible{outline:2px solid var(--maroon);outline-offset:2px}
.mc-page .mc-list>li{min-height:0;margin:0;padding:0;scroll-snap-align:start}
.mc-page .mc-list>li[hidden]{display:none}
.mc-page .mc-c{display:grid;grid-template-columns:40px minmax(0,1fr) 16px;align-items:center;gap:10px;height:100%;box-sizing:border-box;padding:8px 14px;border:1px solid var(--line);border-radius:12px;background:#fff;color:var(--n)!important;font:600 14.5px/1.35 var(--bf);text-decoration:none!important;transition:transform .2s var(--ease),box-shadow .2s var(--ease),border-color .2s var(--ease)}
.mc-page .mc-c:hover{transform:translateY(-3px);border-color:color-mix(in srgb,var(--maroon) 30%,#fff);box-shadow:0 12px 22px -14px rgba(122,23,55,.45)}
.mc-page .mc-c:focus-visible{outline:2px solid var(--maroon);outline-offset:2px}
.mc-page .mc-n{padding-right:10px;border-right:1px solid var(--line);font-size:15px;font-weight:800;color:#9C7316;font-variant-numeric:tabular-nums}
/* a long name never takes a third line: the full name stays in the link text and its title */
.mc-page .mc-t{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;line-clamp:2;overflow:hidden}
.mc-page .mc-c>i{width:16px;height:16px;background:#9C7316;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 5l7 7-7 7'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 5l7 7-7 7'/%3E%3C/svg%3E") center/contain no-repeat;transition:transform .2s var(--ease)}
.mc-page .mc-c:hover>i{transform:translateX(3px)}
.mc-page .mc-empty{margin:12px 0 0;font-size:15px;color:var(--ink)}
.mc-page .mc-empty[hidden]{display:none}
.mc-page .mc-reset{display:inline;margin:0;padding:0;border:0;background:none;font:inherit;font-weight:700;color:var(--maroon);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.mc-page .mc-dir>.mc-pager{grid-column:2;margin-top:-10px}
.mc-page .mc-pager{display:flex;align-items:center;justify-content:space-between;gap:16px}
.mc-page .mc-status{margin:0;font-size:14px;color:var(--mut)}
.mc-page .mc-status b{color:var(--n)}
.mc-page .mc-arr{display:flex;align-items:center;gap:14px}
.mc-page .mc-pager.is-one .mc-arr{visibility:hidden}
.mc-page .mc-pgprev,.mc-page .mc-pgnext{display:grid;place-items:center;width:42px;height:42px;margin:0;padding:0;border:1px solid #DCDDE5;border-radius:10px;background:#fff;color:var(--maroon);cursor:pointer;transition:border-color .2s var(--ease),background-color .2s var(--ease)}
.mc-page .mc-pgprev:hover:not(:disabled),.mc-page .mc-pgnext:hover:not(:disabled){border-color:var(--maroon);background:var(--tMaroon)}
.mc-page .mc-pgprev:disabled,.mc-page .mc-pgnext:disabled{opacity:.4;cursor:default}
.mc-page .mc-pgprev:focus-visible,.mc-page .mc-pgnext:focus-visible{outline:2px solid var(--maroon);outline-offset:2px}
.mc-page .mc-dots{display:flex;align-items:center;gap:8px}
.mc-page .mc-dots button{width:9px;height:9px;margin:0;padding:0;border:0;border-radius:99px;background:#D5D6DE;cursor:pointer;transition:background-color .2s var(--ease)}
.mc-page .mc-dots button.is-on{width:30px;background:var(--maroon)}
.mc-page .mc-dots button:focus-visible{outline:2px solid var(--maroon);outline-offset:2px}
.mc-page .mc-pg{min-width:110px;font:700 14px/1.2 var(--bf);text-align:center;color:var(--n)}
@container (max-width:1150px){.mc-page .mc-list{grid-auto-columns:calc((100% - 10px) / 2)}}
@container (max-width:900px){
 .mc-page #mc-catalogue .mc-headside{flex:1 1 100%}
 .mc-page .mc-dir{grid-template-columns:minmax(0,1fr)}
 .mc-page .mc-dir>.mc-pager{grid-column:auto;margin-top:0}
 .mc-page .mc-listwrap{contain:none}
 .mc-page .mc-side{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* phones and small tablets: the categories are one row that scrolls sideways */
@container (max-width:767px){
 .mc-page .mc-side{display:flex;flex-wrap:nowrap;gap:8px;padding:8px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin}
 .mc-page .mc-side>li{flex:none;scroll-snap-align:start}
 .mc-page .mc-fb{width:auto;white-space:nowrap;grid-template-columns:20px auto auto;border:1px solid var(--line)}
 .mc-page .mc-fb.is-on{border-color:transparent}}
@container (max-width:640px){
 .mc-page .mc-list{grid-auto-columns:100%}
 .mc-page .mc-pager{flex-direction:column;gap:6px}
 .mc-page .mc-status{text-align:center}}
/* a category chip in the compare table wraps inside its cell (1280: "Personal Development" ran out of its column) */
.mc-page .mc-cmp td .mc-lv{white-space:normal;max-width:100%}
/* §21 CTA left-aligned (Tweaks 2, user 2026-12-16: "let's try to left align instead of centered"): copy, points, buttons and the
   service strip start at the content edge; the strip's line runs the content width */
.mc-page .mc-cta{text-align:left}
.mc-page .mc-cta .mc-h2{margin:0}
.mc-page .mc-cta__p{margin:16px 0 0}
.mc-page .mc-cta__pts{justify-content:flex-start}
/* §18 the ideas (Tweaks 3): one row of five cards under the head, the titles on shared rows so every line starts level (U14);
   below a 1000px column two columns (number tile left), the fifth across; phones one column */
.mc-page .mc-ideas{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px 16px;margin:32px 0 0;padding:0;list-style:none}
.mc-page .mc-idea{display:grid;grid-row:span 3;grid-template-rows:subgrid;align-content:start;row-gap:12px;margin:0;padding:22px 20px 24px}
.mc-page .mc-idea__n{display:grid;place-items:center;width:46px;height:46px;border-radius:12px;background:var(--ct);color:var(--c);font-family:var(--hf);font-size:18px;font-weight:800;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.mc-page .mc-idea h3{align-self:end;margin:4px 0 0;font-size:18px;font-weight:800;line-height:1.25;color:var(--n);text-wrap:balance}
.mc-page .mc-idea p{margin:0;font-size:15px;line-height:1.55;color:var(--mut)}
@container (max-width:999px){
 .mc-page .mc-ideas{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mc-page .mc-idea{grid-row:auto;grid-template-rows:auto 1fr;grid-template-columns:46px minmax(0,1fr);column-gap:16px;row-gap:4px}
 .mc-page .mc-idea__n{grid-row:span 2}
 .mc-page .mc-idea h3{align-self:start;margin:0}
 .mc-page .mc-idea:last-child{grid-column:1/-1}}
@container (max-width:600px){.mc-page .mc-ideas{grid-template-columns:minmax(0,1fr)}}
/* Tweaks 4 (user, 2026-12-16) */
/* §12 what you can expect: two columns of four, every item on one line (from a 768px column) */
@container (min-width:900px){.mc-page .mc-expect ul{grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(4,auto)}}
@container (min-width:600px){.mc-page .mc-expect li{white-space:nowrap}}
@container (max-width:1200px){.mc-page .mc-expect{grid-template-columns:minmax(0,1fr)}}
/* §13 the delivery bar spans the card: the footer's copyright-bar rule (.mc-fbar: 32px side padding, a top line, centred)
   also matched the formats bar, which has the same class name (footer.md: x-fbar is a reserved footer name) */
.mc-page .mc-fmt .mc-fbar{margin-top:18px;padding:0;border-top:0;text-align:left}
/* §19 the related cards' banners: 76 → 120px */
.mc-page .mc-rel__art{height:120px}
/* §20 ungrouped: two plain lists of five questions, no card (Tweaks 5, user: "Don't encase them in a card"), a line above,
   between and below the questions */
.mc-page .mc-fg--plain{overflow:visible;border:0;border-radius:0;background:none;box-shadow:none}
.mc-page .mc-fg--plain>.mc-faq{margin:0;border-top:1px solid #DCDDE5}
.mc-page .mc-fg--plain>.mc-faq:last-child{border-bottom:1px solid #DCDDE5}
/* §14 the five ways: every description on two lines (Tweaks 5, user: "2 line description only on each"): a 20ch measure, balanced */
.mc-page .mc-ways span{max-width:20ch;text-wrap:balance}
/* Tweaks 6 (user, 2026-12-16): §4 "View Course" on the right of the card foot; §5 the count in the status line as its text
   (it had the leadership area-count pill's class .mc-count: 13px, padded, hidden on phones → own name .mc-dcount); §6 the
   pathway promises on one line (shortened) */
.mc-page .mc-fc .mc-fc__f .mc-go{align-self:flex-end}
/* Tweaks 7 (user, 2026-12-16) */
/* §8 the journey's descriptions on three lines ("Description must wrap to 3 lines"): one 186px measure at every width */
.mc-page .mc-journey p{max-width:186px;margin-left:auto;margin-right:auto}
/* §8 outcomes on two lines each ("Wrap to 2 lines"): one 200px measure */
.mc-page .mc-outc li span{max-width:200px}
/* §21 the three points as a strip on the band's bottom edge, the content width, three equal cells ("Put to bottom edge in one
   row and span to content width with each have equal width"); frosted maroon so it reads over the photo; phones stacked */
.mc-page .mc-cta{padding-bottom:0}
.mc-page .mc-cta .mc-cta__in>.mc-cta__pts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;max-width:none;margin:48px 0 0;padding:0;border:1px solid rgba(255,255,255,.18);border-bottom:0;border-radius:14px 14px 0 0;background:rgba(74,14,36,.62);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.mc-page .mc-cta .mc-cta__pts li{display:flex;align-items:center;justify-content:center;gap:12px;padding:20px 16px;font-size:16px;font-weight:600;color:#fff;text-align:center;text-shadow:0 1px 2px rgba(0,0,0,.35)}
.mc-page .mc-cta .mc-cta__pts li+li{border-left:1px solid rgba(255,255,255,.18)}
@container (max-width:767px){.mc-page .mc-cta .mc-cta__in>.mc-cta__pts{grid-template-columns:minmax(0,1fr)}.mc-page .mc-cta .mc-cta__pts li{justify-content:flex-start;padding:14px 18px}.mc-page .mc-cta .mc-cta__pts li+li{border-left:0;border-top:1px solid rgba(255,255,255,.18)}}
/* Tweaks 8 (user, 2026-12-16) */
/* §21 four points; the bar spans the page width on the band's bottom edge, the cells keep to the content width */
.mc-page .mc-cta__bar{position:relative;margin-top:48px;border-top:1px solid rgba(255,255,255,.18);background:rgba(74,14,36,.62);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.mc-page .mc-cta .mc-cta__bar>.mc-cta__pts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin:0 auto;padding-top:0;padding-bottom:0;list-style:none;border:0;border-radius:0;background:none;-webkit-backdrop-filter:none;backdrop-filter:none}
.mc-page .mc-cta .mc-cta__bar li{flex-direction:column;gap:8px;padding:18px 8px;font-size:15.5px;white-space:nowrap}
.mc-page .mc-cta .mc-cta__bar li+li{border-left:1px solid rgba(255,255,255,.18)}
@container (max-width:1060px){.mc-page .mc-cta .mc-cta__bar li{flex-direction:row;gap:12px;padding:18px 12px}.mc-page .mc-cta .mc-cta__bar>.mc-cta__pts{grid-template-columns:repeat(2,minmax(0,1fr))}.mc-page .mc-cta .mc-cta__bar li:nth-child(3){border-left:0}.mc-page .mc-cta .mc-cta__bar li:nth-child(n+3){border-top:1px solid rgba(255,255,255,.18)}}
@container (max-width:600px){.mc-page .mc-cta .mc-cta__bar>.mc-cta__pts{grid-template-columns:minmax(0,1fr)}.mc-page .mc-cta .mc-cta__bar li{justify-content:flex-start;padding:14px 0}.mc-page .mc-cta .mc-cta__bar li+li{border-left:0;border-top:1px solid rgba(255,255,255,.18)}}
/* §20 FAQ, a new look ("Change the look"): each question its own white card, the number in a tinted tile, the plus in a round
   button; the open one in maroon */
.mc-page .mc-fg--plain{display:grid;gap:12px}
.mc-page .mc-fg--plain>.mc-faq,.mc-page .mc-fg--plain>.mc-faq:last-child{margin:0;border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:var(--sh);transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mc-page .mc-fg--plain>.mc-faq:hover{border-color:color-mix(in srgb,var(--maroon) 25%,#fff)}
.mc-page .mc-fg--plain>.mc-faq summary{min-height:0;padding:12px 14px 12px 12px}
.mc-page .mc-fg--plain .mc-faq__n{display:grid;place-items:center;width:36px;height:36px;border-radius:10px;background:var(--tMaroon);color:var(--maroon);transition:background-color .2s var(--ease),color .2s var(--ease)}
.mc-page .mc-fg--plain .mc-pm{width:32px;height:32px;border-radius:50%;background:var(--band);transition:background-color .2s var(--ease),color .2s var(--ease)}
.mc-page .mc-fg--plain .mc-pm::before,.mc-page .mc-fg--plain .mc-pm::after{left:9px;right:9px;top:15px}
.mc-page .mc-fg--plain>.mc-faq[open]{border-color:color-mix(in srgb,var(--maroon) 40%,#fff);box-shadow:0 16px 30px -20px rgba(122,23,55,.5)}
.mc-page .mc-fg--plain>.mc-faq[open] .mc-faq__n,.mc-page .mc-fg--plain>.mc-faq[open] .mc-pm{background:var(--maroon);color:#fff}
.mc-page .mc-fg--plain .mc-faq__a{padding:0 20px 18px 62px}
@container (max-width:600px){.mc-page .mc-fg--plain .mc-faq__a{padding:0 16px 16px}}
/* §14 the three options D/E/F (Tweaks 9; temporary, until the user picks one) */
.mc-page .mc-sxopt{margin-top:40px}
.mc-page .mc-sxlbl{display:inline-block;margin:0 0 -16px;padding:4px 12px;border:1px dashed var(--maroon);border-radius:99px;background:#fff;font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--maroon)}
.mc-page .mc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
/* D: two rows, a label column + five icon tiles */
.mc-page .mc-sxd{display:grid;gap:16px;margin-top:32px}
.mc-page .mc-sxd__row{display:grid;grid-template-columns:230px minmax(0,1fr);gap:16px;align-items:stretch;padding:16px;border-radius:18px;background:var(--ct)}
.mc-page .mc-sxd__lbl{display:flex;flex-direction:column;justify-content:center;margin:0;padding:8px 10px}
.mc-page .mc-sxd__lbl small{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--c)}
.mc-page .mc-sxd__lbl b{margin-top:4px;font-family:var(--hf);font-size:21px;font-weight:800;line-height:1.2;color:var(--n)}
.mc-page .mc-sxd__lbl span{margin-top:6px;font-size:14.5px;color:var(--mut)}
.mc-page .mc-sxd ul{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}
.mc-page .mc-sxd li{display:flex;flex-direction:column;align-items:flex-start;gap:12px;padding:18px 16px;border-radius:14px;background:#fff;box-shadow:var(--sh);font-size:15px;font-weight:600;line-height:1.4;color:var(--n)}
.mc-page .mc-sxd li .mc-ic{width:48px;height:48px;border-radius:12px}
@container (max-width:1060px){.mc-page .mc-sxd__row{grid-template-columns:minmax(0,1fr)}.mc-page .mc-sxd ul{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container (max-width:640px){.mc-page .mc-sxd ul{grid-template-columns:minmax(0,1fr)}.mc-page .mc-sxd li{flex-direction:row;align-items:center}}
/* E: a comparison table, the customised column highlighted */
.mc-page .mc-sxe{margin-top:32px;overflow-x:auto}
.mc-page .mc-sxe table{width:100%;border-collapse:separate;border-spacing:0;font-size:15.5px}
.mc-page .mc-sxe th,.mc-page .mc-sxe td{padding:14px 20px;border-bottom:1px solid var(--line);text-align:center;color:var(--n)}
.mc-page .mc-sxe tbody th{font-weight:600;text-align:left}
.mc-page .mc-sxe thead th{padding:18px 20px;border-bottom:2px solid var(--line);font-family:var(--hf);font-size:17px;font-weight:800;vertical-align:bottom}
.mc-page .mc-sxe thead th:first-child{width:46%}
.mc-page .mc-sxe .mc-sxe__hi{background:var(--tMaroon)}
.mc-page .mc-sxe thead .mc-sxe__hi{border-radius:16px 16px 0 0;background:var(--maroon);color:#fff}
.mc-page .mc-sxe thead .mc-sxe__hi small{display:block;margin-top:2px;font-family:var(--bf);font-size:13px;font-weight:500;color:#F3E3E9}
.mc-page .mc-sxe tbody tr:last-child td.mc-sxe__hi{border-radius:0 0 16px 16px}
.mc-page .mc-sxe__y{display:inline-grid;color:var(--green)}
.mc-page .mc-sxe__hi .mc-sxe__y{color:var(--maroon)}
.mc-page .mc-sxe__n{font-size:20px;font-weight:700;color:#B5B8C5}
@container (max-width:640px){.mc-page .mc-sxe th,.mc-page .mc-sxe td{padding:12px 10px;font-size:14.5px}.mc-page .mc-sxe thead th{font-size:15px}}
/* F: two statement cards, a big number and the items as chips */
.mc-page .mc-sxf{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:32px}
.mc-page .mc-sxf__c{display:grid;grid-template-columns:150px minmax(0,1fr);gap:20px;align-items:center;padding:28px;border-radius:18px}
.mc-page .mc-sxf__c--std{background:linear-gradient(160deg,#141B3F,#1E295B)}
.mc-page .mc-sxf__c--cus{background:linear-gradient(160deg,#7A1737,#62203B)}
.mc-page .mc-sxf__k{margin:0;color:#fff}
.mc-page .mc-sxf__k b{display:block;font-family:var(--hf);font-size:64px;font-weight:800;line-height:1;color:var(--gold)}
.mc-page .mc-sxf__k span{display:block;margin-top:6px;font-family:var(--hf);font-size:18px;font-weight:700;line-height:1.3}
.mc-page .mc-sxf ul{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.mc-page .mc-sxf li{padding:8px 14px;border:1px solid rgba(255,255,255,.22);border-radius:99px;background:rgba(255,255,255,.08);font-size:14.5px;font-weight:500;line-height:1.35;color:#fff}
@container (max-width:1100px){.mc-page .mc-sxf{grid-template-columns:minmax(0,1fr)}}
@container (max-width:600px){.mc-page .mc-sxf__c{grid-template-columns:minmax(0,1fr)}}
.mc-page .mc-dcount{font-weight:700;color:var(--n)}
@container (max-width:480px){.mc-page .mc-ways{grid-template-columns:minmax(0,1fr)}.mc-page .mc-ways li,.mc-page .mc-ways li:nth-child(n){border-left:0}.mc-page .mc-ways li+li{padding-top:16px;border-top:1px solid var(--line)}}
/* §21 the 8-point star pattern fades out before the photo (Tweaks 5, user: "should fade out to the image") */
.mc-page .mc-cta::before{-webkit-mask-image:linear-gradient(90deg,#000 0,#000 30%,rgba(0,0,0,.6) 38%,rgba(0,0,0,.2) 46%,transparent 54%);mask-image:linear-gradient(90deg,#000 0,#000 30%,rgba(0,0,0,.6) 38%,rgba(0,0,0,.2) 46%,transparent 54%)}
@container (max-width:767px){.mc-page .mc-cta::before{-webkit-mask-image:none;mask-image:none}}
/* §21 the photo on the right, visible, fading into the maroon from its left edge (U27: a smootherstep over 55% of its width,
   a whole-pixel box); the copy keeps to the left half */
.mc-page .mc-cta .mc-cta__bg{left:auto;right:0;width:round(down,58%,1px)}
.mc-page .mc-cta .mc-cta__img{opacity:1;mix-blend-mode:normal;-webkit-mask-image:@MASK@;mask-image:@MASK@}
.mc-page .mc-cta .mc-cta__in>*{max-width:min(600px,54%)}
@container (max-width:767px){.mc-page .mc-cta .mc-cta__in>*{max-width:none}}
""".replace("@MASK@", "@@MASK@@")

OWN = OWN.replace("@@MASK@@", MASK_CTA)
JS = r"""<script>
(function(){
if(window.mcDirInit)return;window.mcDirInit=1;
/* the course directory: Nigeria's script (countries/Nigeria/motherpages-corporate/build-page.py) on this page's classes:
   categories that overlap (a course in two), search over every course (typing goes back to All), numbers per view, ROWS rows
   on wide screens, dots up to 9 pages and "Page n of N" beyond, the old hub's Avada tab links */
var sec=document.getElementById('mc-catalogue'),list=sec&&sec.querySelector('.mc-list');if(!list)return;
var ROWS=+list.getAttribute('data-rows')||8,GAP=10;
var items=[].slice.call(list.children),btns=[].slice.call(sec.querySelectorAll('.mc-fb')),q=sec.querySelector('.mc-q'),
 cnt=sec.querySelector('.mc-dcount'),empty=sec.querySelector('.mc-empty'),dots=sec.querySelector('.mc-dots'),pager=sec.querySelector('.mc-pager'),
 lp=sec.querySelector('.mc-pgprev'),ln=sec.querySelector('.mc-pgnext'),cat='all',shown=0;
/* pages by ceiling and the last page at the scroll end: a last page of one column (Communication, 33 = 22 + 11) was
   rounded away by Nigeria's Math.round (Tweaks 1 check) */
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
/* the old hub's Avada tab links (#tab-<id> / #fusion-tab-<id>, on the leadership page and elsewhere) open their category */
function fromHash(){var m=/^#(?:fusion-)?tab-([0-9a-f]+)$/.exec(location.hash);if(!m)return;var b=btns.filter(function(x){return x.getAttribute('data-tab')===m[1];})[0];if(!b)return;
 pick(b.getAttribute('data-cat'));setTimeout(function(){var bar=document.getElementById('wpadminbar');window.scrollTo({top:sec.getBoundingClientRect().top+window.pageYOffset-(bar?bar.offsetHeight:0)-10,behavior:'smooth'});},60);}
window.addEventListener('hashchange',fromHash);
apply();fromHash();
})();
</script>"""

# ---------------------------------------------------------------- write (Avada: one Code Block, one wrapper, the in-page footer)
CSS = REFCSS.strip() + "\n" + OWN
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", "".join(H[:-1]), flags=re.S)   # the page without the footer
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != COUNTRY and os.path.isdir(os.path.join(ROOT, "countries", d))]
assert not [o for o in OTHERS if re.search(rf"\b{re.escape(o)}\b", body, re.I)], [o for o in OTHERS if re.search(rf"\b{re.escape(o)}\b", body, re.I)]
assert not re.search(r"\d{2,3}[+%]|\b\d{1,3},\d{3}\+", re.sub(r"<[^>]+>", " ", body)), "a statistic (none published)"
assert not re.search(r"\bml-|\[forminator_form|mc-enquire|Lorem|\bTBD\b", body), "a leadership id, a form or a placeholder left"
ids = re.findall(r'\sid="([^"]+)"', "".join(H))
assert len(ids) == len(set(ids)), "duplicate ids"
for h in re.findall(r'href="(#[^"]+)"', "".join(H)):
    assert h[1:] in ids, h
assert len(re.findall(r'class="mc-c"', body)) == N
assert not re.search(r"[\w.]+@(?!knowlesti\.sg)[\w-]+\.\w+", body), "only contact@knowlesti.sg"
ks.write_page(OUT, X, CSS, H, REFJS + "\n" + JS, FONTS)
print(f"{OUT}: {os.path.getsize(OUT)} bytes · {N} courses in {NC} categories · look from {os.path.relpath(REF, ROOT)} · {len(H)} blocks ({', '.join(ORDER)} + footer)")
