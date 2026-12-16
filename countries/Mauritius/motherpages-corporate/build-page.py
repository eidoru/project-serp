#!/usr/bin/env python3
"""Mauritius · Corporate mother page ("Corporate Training Courses in Mauritius", products/motherpages-corporate).

  python3 -I countries/Mauritius/motherpages-corporate/build-page.py [out.html]
  default out: shared/tools/.bridge/out/mauritius-motherpages-corporate.html

Stage 2, 2026-12-08. The section map (approved 2026-12-08, user: "Approve, build next") and DESIGN.md:
- the LOOK is the Mauritius leadership mother page draft 31314 (user, 2026-12-08: "copy the style of leadership draft for
  mauritius"), section by section, in that page's own parts and classes (its mu- parts, its ml- parts as mc-). Nothing of
  its CSS is copied here: shared/tools/kti_mother.py reads it at build time from
  countries/Mauritius/motherpages-leadership/build-page.py (Mother(C, "mc"));
- the WORDS, the catalogue logic and the order: products/motherpages-corporate/tools/starter-build.py, the checklist, the
  live hub 44's facts (280 courses, 14 categories, 33 places, a reply in less than 1 working day, courses contextualised)
  and the leadership draft's wording where a section is the same;
- this page's own layer (OWN) holds only what the leadership draft has no part for: the 280-course directory (the product's
  list + paged layout drawn in the leadership accordion's finish), the category chips, section scroll offsets;
- NO form, no enquiry section, no map (as the leadership draft): every enquiry button opens /contact/ in a new tab.
  Elementor: ONE HTML widget (no markers); the global KTI footer in the page, #colophon hidden; check-page.py --no-form.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_mother as km

S = kb.site(HERE)
D = kb.design(HERE)
V = D["VARS"]
ROT = D["ROT"]
M = km.Mother(os.path.dirname(HERE), "mc")
assert M.source.name == "build-page.py" and "Mauritius" in str(M.source), M.source
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
LUNCH = S.url("lunch talks hub")
_lead = kb._rows(S.parts.get("Leadership Mother Page", ""))
LEAD = kb.Site._first_url(_lead["live page url"])
CONTACT = SITE + "/contact/"   # every enquiry button: the Contact page, new tab (no form on this page)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
CITIES = [c.strip() for c in re.search(r":\s*(.+?)\s*\(\d+;", S.field("cities")).group(1).split(",")]
assert len(CITIES) == 33, CITIES
DEMONYM = "Mauritian"
ext = kb.ext
I, cv, gic, head, tag = M.I, M.cv, M.gic, M.head, M.tag
CAT = "#mc-catalogue"


def gband(icon, title, line, text, href):
    return M.gband(icon, title, line, text, href, ext)
def link(href, text, cls, tone=None):
    a = ext(href, text, cls)
    return a.replace("<a ", f"<a{cv(tone)} ", 1) if tone else a
def act(title, line, text, href):
    """the leadership draft's plain centred row (bold lead-in, line, navy outline button), no card"""
    return f'<div class="mc-act"><p><b>{title}</b> {line}</p>{ext(href, text + " " + I("arrow", 18), "mu-btn mu-btn--line")}</div>'
def mic(icon, t, size=24):
    """the leadership draft's icon tile: the glyph in its colour on a soft tint of it"""
    return f'<span class="mu-ic" style="--c:var(--{M.TV[t]});--s:{round(size * 1.9)}px">{I(icon, size)}</span>'


# ---------------------------------------------------------------- courses (course-catalogue.md: the only source)
CATS, BY_URL = [], {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "course-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    t = re.match(r"Tab (\d+)\. (.+)", next(l for l in lines if l.strip()))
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
BY_NAME = {c["name"]: c for c in BY_URL.values()}
C = BY_NAME.__getitem__
KEY = {k["name"]: k for k in CATS}
# category icons (the leadership draft's line icons) and tones (DESIGN.md → ROT, in turn)
CAT_ICON = {"Career Skills": "briefcase", "Communication Skills": "msg", "Conflict Resolution & Mediation": "swap",
            "Customer Service": "headset", "Facilitation, Teaching & Learning": "cap", "Leadership": "crown",
            "Mentoring & Coaching": "sprout", "Marketing": "share", "Organisational Skills": "tree",
            "Personal Development": "bulb", "Problem Solving & Decision Making": "gear", "Sales": "trend",
            "Strategy Tools": "compass", "Teamwork & Collaboration": "users"}
SHORT = {"Career Skills": "Career skills", "Communication Skills": "Communication", "Conflict Resolution & Mediation": "Conflict resolution",
         "Customer Service": "Customer service", "Facilitation, Teaching & Learning": "Facilitation", "Leadership": "Leadership",
         "Mentoring & Coaching": "Coaching", "Marketing": "Marketing", "Organisational Skills": "Organisational",
         "Personal Development": "Personal development", "Problem Solving & Decision Making": "Problem solving", "Sales": "Sales",
         "Strategy Tools": "Strategy", "Teamwork & Collaboration": "Teamwork"}
for k, cat in enumerate(CATS):
    cat["icon"], cat["tone"] = CAT_ICON[cat["name"]], ROT[k % len(ROT)]
def cat_of(c):
    return next(k for k in CATS if k["key"] == C(c)["cats"][0])
def catchip(c, short=True):
    k = cat_of(c)
    return f'<span class="mu-lv mc-lv"{cv(k["tone"])}>{SHORT[k["name"]] if short else k["name"]}</span>'

# ---------------------------------------------------------------- photos (stand-ins: section-map.md → Photos)
PHOTOS = {"IMG-01": ("2026/11/mauritius_standing_team_1920x1080.webp", 22279, 1920, 1080),         # §1 hero (Tweaks 1: was 22288, then 22292)
          "IMG-02": ("2026/11/mauritius_collaborating_people_1920x1080.webp", 22277, 1920, 1080),     # §11 local
          "BG-01": ("2026/11/tropical_lagoon_beneath_rugged_mountain.webp", 22285, 1672, 941)}        # §21 CTA
# §16: the knowlesti.sg reviewers' logos (as the leadership draft), 200×200
LOGO = {"Singapore Institute of Management": ("2026/11/singapore-institute-of-management_Logo.webp", 22276),
        "Global PSA": ("2026/11/Global-PSA_Logo.webp", 22275), "FrieslandCampina": ("2026/11/FrieslandCampina_Logo.webp", 22274)}


def pic(slot, pos="center", hero=False):
    """A photo slot (a 1×1 GIF on phones, so it is not downloaded there). Stand-in: data-standin."""
    src, mid, w, h = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="klw-img" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


H1 = []
def sec(sid, body, cls="klw-sec", wrap=True):
    H1.append(f'<section id="mc-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ §1 HERO: the leadership draft's light hero (copy left, photo right, 4 tiles below)
htiles = [("cap", "teal", f"{N} courses", "every course, A to Z"), ("layers", "indigo", f"{NC} categories", "from career skills to strategy"),
          ("monitor", "sky", "3 formats", "Onsite / Virtual / Blended"), ("users", "green", "Customised", "to your organisation")]
sec("hero", f'''<div class="klw-wrap"><div class="mu-hero__top"><div class="mu-hero__ph" data-img="IMG-01">{pic("IMG-01", "50% 50%", hero=True)}</div>
<div class="mu-hero__copy"><p class="klw-eyebrow">Corporate training for {DEMONYM} organisations</p>
<h1 id="mc-h1"><span class="mc-l">Corporate Training</span> <span class="mc-l">Courses in {COUNTRY}</span></h1><span class="mu-line5" aria-hidden="true"></span>
<p class="mu-hero__sub">Build skilled teams. Drive real business results.</p>
<p class="mu-hero__p">Practical corporate training for every level of your organisation, from communication and customer service to leadership, sales and strategy. Explore {N} courses in {NC} categories, available both online and face to face across {COUNTRY}.</p>
<div class="mu-btns"><a class="mu-btn mu-btn--fill" href="{CAT}">Browse all {N} courses</a>{ext(CONTACT, "Help me choose a course", "mu-btn mu-btn--line")}</div></div></div>
<ul class="mu-htiles">{"".join(f'<li{cv(t)}><span class="mu-htiles__ic">{I(i, 26)}</span><span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in htiles)}</ul></div>''',
    "klw-sec mu-hero", wrap=False)

# ================================================================ §2 WHAT IS: copy left · 2×2 capability cards right · the 6 facts as one strip · the course-count link
caps = [("user", "teal", "Build core skills", "Communication, writing, productivity and the everyday skills of effective work."),
        ("users", "coral", "Work better together", "Teamwork, collaboration and handling conflict constructively."),
        ("headset", "indigo", "Serve customers", "Service, sales and marketing skills that win and keep customers."),
        ("trend", "green", "Lead and improve", "Leadership, strategy, projects and the tools that improve how work gets done.")]
facts = [("target", "coral", "Best for", "Every team, from new starters to managers."),
         ("trophy", "orange", "Common goals", "Skilled people, better service and stronger performance."),
         ("users", "teal", "Who attends", "Front-line staff, specialists, team leaders and managers."),
         ("cal", "indigo", "Typical duration", "Half a day to 5 days, depending on the course."),
         ("monitor", "sky", "Delivery options", f"Onsite in {COUNTRY}, virtual (live online) or blended."),
         ("gear", "green", "Customisation", "Tailored to your industry, goals and team’s needs.")]
sec("what", head("Build capability, not just knowledge", "What is corporate training for organisations?")
    + f'''<div class="mu-what"><div class="mu-what__txt">
<p>Corporate training develops the skills your people use every day: how they communicate, serve customers, work in teams, solve problems and lead.</p>
<p>Each course is practical and interactive, built around realistic workplace situations, so participants leave with tools they can use the next working day.</p>
<p>Training also builds shared ways of working. When a team learns the same tools and language together, people apply them more consistently, support each other back at work and keep improving long after the course ends.</p>
<p>The courses cover the whole range of workplace skills, from communication and productivity to customer service, sales, management, projects and strategy, so you can train a single team or build a programme for the whole organisation.</p>
<p>Our courses are designed for the realities of organisations in {COUNTRY}, and every course can be contextualised to meet your organisation’s training needs.</p></div>
<ul class="mu-caps">{"".join(f'<li class="klw-card"{cv(t)}><span class="mu-caps__top">{mic(i, t, 24)}<span class="mu-caps__n">{k + 1:02d}</span></span><h3>{a}</h3><p>{b}</p></li>' for k, (i, t, a, b) in enumerate(caps))}</ul></div>
<ul class="mu-facts klw-card">{"".join(f'<li{cv(t)}>{mic(i, t, 20)}<b>{a}</b><span>{b}</span></li>' for i, t, a, b in facts)}</ul>
<p class="mu-avail"><a href="{CAT}">{I("book", 20)}<span><b>Available courses:</b> {N} courses across {NC} categories</span>{I("arrow", 18)}</a></p>''')

# ================================================================ §3 PROBLEMS: 6 horizontal cards (icon tile · tag · problem · line · a real course) + card band
probs = [("msg", "teal", "Communication", "Our emails and reports are long, and nobody acts on them.", "Write clear, concise messages that get read, understood and acted on.", "Writing Effective Emails"),
         ("headset", "coral", "Customer service", "Complaints are rising and front-line staff don’t know how to respond.", "Give front-line teams the words and the calm to turn complaints around.", "Handling Difficult Customers"),
         ("users", "indigo", "Teamwork", "Teams work in silos and pass problems between departments.", "Improve how teams share information, plan together and solve problems.", "Teamwork Communication"),
         ("clock", "orange", "Productivity", "Everyone is busy, yet deadlines still slip and priorities blur.", "Build habits for planning, prioritising and finishing what matters.", "Personal Productivity"),
         ("swap", "sky", "Conflict", "Tension between colleagues is draining the team’s energy.", "Handle disagreement early, fairly and constructively, before it escalates.", "Dealing with Workplace Conflict"),
         ("crown", "green", "New managers", "Strong performers were promoted but have never managed people.", "Build the confidence to delegate, give feedback and lead a team.", "Learning to Lead")]
def prob(i, t, g, p, l, c):
    return (f'<li class="klw-card mu-prob"{cv(t)}>{mic(i, t, 30)}{tag(g, t)}<h3>{p}</h3><p>{l}</p>'
            + ext(C(c)["url"], f'{c} {I("arrow", 16)}', "klw-link mu-prob__go") + "</li>")
sec("problems", head("Start with the problem", "What are you trying to improve in your team?")
    + '<ul class="klw-g3 mu-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("compass", "Not sure which course is right?", "Tell us your goals, team challenges and priorities, and we’ll recommend the best courses for your organisation.", "Get a recommendation", CONTACT),
    "klw-sec klw-sec--tint")

# ================================================================ §4 POPULAR: the leadership draft's light featured cards (audience | category under a rule)
pop = [("doc", "teal", "Business writing", "Business Writing", "Clear, concise writing that gets read and acted on.", "All staff"),
       ("headset", "coral", "Service excellence", "Delivering Service Excellence", "Service standards customers notice and remember.", "Front-line teams"),
       ("clock", "green", "Productivity", "Time Management", "Plan, prioritise and protect time for the work that matters.", "All staff"),
       ("list", "indigo", "Projects", "Project Management Skills", "Plan, run and deliver projects on time and on budget.", "Project teams"),
       ("users", "sky", "Teamwork", "Team Building", "Build trust and stronger working relationships in a team.", "Whole teams"),
       ("trend", "orange", "Sales", "Sales Skills", "Prospect, present and close with a proven sales process.", "Sales teams")]
def fcard(i, t, g, c, l, a):
    inner = (f'{mic(i, t, 34)}<span class="klw-tag"{cv(t)}>{g}</span><b class="mu-fc__t">{c}</b><small class="mu-fc__l">{l}</small>'
             f'<span class="mu-fc__m"><span>{I("users", 17)}{a}</span><span>{I("layers", 17)}{SHORT[cat_of(c)["name"]]}</span></span>'
             f'<span class="mu-fc__go">View course {I("arrow", 16)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card mu-fc", t) + "</li>"
sec("popular", head("Popular with organisations", "Popular corporate training courses",
        "Six courses organisations ask for most, across communication, service, productivity, projects, teamwork and sales.")
    + '<ul class="mu-fcs">' + "".join(fcard(*p) for p in pop) + "</ul>")

# ================================================================ §5 CATALOGUE: the product's directory (categories left with counts, every course once A–Z,
# numbered per view, paged sideways, search) drawn in the leadership accordion's finish (DESIGN.md → The course directory)
# the count + pager row is the .mc-dir grid's second row, under the course column (user, 2026-12-16, Tweaks 7)
ROWS = max(8, round((NC + 1) * 0.75))       # the category list sets the list's height (15 buttons = 11 rows)
side = (f'<li><button type="button" class="mc-fb is-on" data-cat="all" aria-pressed="true"{cv("teal")}>{mic("list", "teal", 18)}<span class="mc-fb__t">All courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="mc-fb" data-cat="{k["key"]}" data-tab="{k["tab"]}" aria-pressed="false"{cv(k["tone"])}>'
                  f'{mic(k["icon"], k["tone"], 18)}<span class="mc-fb__t">{k["name"]}</span><b>{len(k["courses"])}</b></button></li>' for k in CATS))
crows = []
for c in sorted(BY_URL.values(), key=lambda c: c["name"].lower()):
    a = ext(c["url"], f'<span class="mc-n"></span><span class="mc-t">{c["name"]}</span><i aria-hidden="true"></i>', "mc-c")   # arrow drawn in CSS
    crows.append(f'<li data-cat="{" ".join(c["cats"])}">' + a.replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
sec("catalogue", f'''<div class="mc-headrow"><div>{head("Our complete course list", "Browse all corporate training courses",
        f"Every corporate training course we run in {COUNTRY}, A to Z. Choose a category or search, then open any course to see its objectives, outline and delivery options.")}</div>
<form class="mc-search" role="search"><label class="mc-sr" for="mc-q">Search the {N} courses</label><span class="mc-search__ic">{I("search", 18)}</span><input id="mc-q" class="mc-q" type="search" placeholder="Search courses…" autocomplete="off"><button type="submit">Search</button></form></div>
<div class="mc-dir"><ul class="mc-side" aria-label="Course categories">{side}</ul>
<div class="mc-listwrap"><ol class="mc-list" tabindex="0" aria-label="Corporate training courses" data-rows="{ROWS}">{"".join(crows)}</ol>
<p class="mc-empty" hidden>No course matches your search. <button type="button" class="mc-reset">Show all {N} courses</button></p></div>
<div class="mc-pager"><p class="mc-status" aria-live="polite">Showing <b class="mc-count">{N}</b> of {N} courses</p><div class="mc-arr"><button type="button" class="mc-pv mc-pgprev" aria-label="Previous courses" disabled>{I("chevl", 18)}</button><span class="mc-dots" role="group" aria-label="Pages of courses"></span><button type="button" class="mc-pv mc-pgnext" aria-label="Next courses">{I("chevr", 18)}</button></div></div></div>''',
    "klw-sec klw-sec--tint")

# ================================================================ §6 PATHWAYS: 3 paths, 3 numbered real courses each, category chips (no levels on this hub)
paths = [("user", "teal", "Core skills", "Every employee", "Strong foundations: the everyday skills that make work clearer, faster and more professional.",
          ["Active Listening", "Business Etiquette", "Goal Setting Skills"]),
         ("users", "coral", "Team skills", "Teams & front-line staff", "Work better together and serve customers well, in the office, on the floor or online.",
          ["Team Building", "Resolving Team Conflict", "Delivering Service Excellence"]),
         ("crown", "indigo", "Leadership", "Managers & leaders", "Lead people, manage performance and steer change across the organisation.",
          ["Transforming a Manager to Leader", "Performance Management", "Leading Effective Change"])]
def path(i, t, tg, nm, d, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="klw-num">{k + 1}</span><span class="mu-pc">{c}</span>{catchip(c)}') + "</li>" for k, c in enumerate(cs))
    return (f'<li class="klw-card klw-path"{cv(t)}><div class="klw-path__top"><span class="klw-path__ic">{I(i, 34)}</span><div>{tag(tg, t)}<h3>{nm}</h3><p>{d}</p></div></div>'
            f'<p class="klw-path__h">Start with these 3 courses</p><ol>{ol}</ol></li>')
sec("pathways", head("Training for every role", "Who it’s for and where to start",
        "From new starters to senior managers, every group has a clear place to begin. Leaders and managers also have their own page: "
        + ext(LEAD, f"Leadership Training Courses in {COUNTRY}", "mc-inl") + ".")
    + '<ul class="klw-g3">' + "".join(path(*p) for p in paths) + "</ul>"
    + act("Not sure where to start?", "Tell us about your people, their roles and your goals, and we’ll recommend the right starting point for each group.", "Get a recommendation", CONTACT))

# ================================================================ §7 COMPARE: option A, four course cards side by side (category chip + name in the tinted head)
cmp = [("teal", "Business Writing", "When reports, emails and proposals are long or unclear.",
        "Write clear, concise documents that get read and acted on.", "Anyone who writes at work, from new starters to managers."),
       ("coral", "Delivering Service Excellence", "When service is uneven or complaints are rising.",
        "Set service standards customers notice and remember.", "Front-line and customer-facing teams."),
       ("indigo", "Time Management", "When deadlines slip and priorities blur.",
        "Plan, prioritise and protect time for the work that matters.", "Busy professionals at any level."),
       ("green", "Creative Problem Solving Skills", "When the usual fixes no longer work.",
        "Generate and test fresh ideas to solve stubborn problems.", "Teams facing recurring problems.")]
CQ = ["When to choose", "Main purpose", "Best for"]
def cA(t, c, w, pu, b):
    blocks = "".join(f'<span class="mu-cA__q"><small>{q}</small>{v}</span>' for q, v in zip(CQ, (w, pu, b)))
    inner = f'<span class="mu-cA__h">{catchip(c, short=False)}<b>{c}</b></span>{blocks}<span class="mu-cA__go">View course {I("arrow", 16)}</span>'
    return "<li>" + link(C(c)["url"], inner, "klw-card mu-cA", t) + "</li>"
sec("compare", head("Shortlist with confidence", "Compare popular courses",
        "See how four of our most requested courses differ, so you can choose the best fit for your goals, your team and your organisation.")
    + '<ul class="mu-cAs">' + "".join(cA(*c) for c in cmp) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §8 JOURNEY: five numbered step cards across (chevrons) + the outcomes card
steps = [("search", "teal", "Assess", "Find the skills your teams need most and where the gaps are."),
         ("user", "coral", "Build", "Strengthen core skills: communication, productivity and professional effectiveness."),
         ("users", "indigo", "Collaborate", "Work better together across teams, functions and with customers."),
         ("gear", "green", "Apply", "Use the new tools on real work, with practice, feedback and follow-up."),
         ("trend", "sky", "Sustain", "Turn new skills into habits that keep improving after the course.")]
outcomes = ["Clearer, more confident communication across teams", "More consistent service for customers and colleagues",
            "Better planning, prioritising and on-time delivery", "Stronger teamwork and fewer problems passed between teams",
            "Sounder decisions, based on evidence rather than habit", "Skills that keep growing through practice and feedback"]
st = [f'<li class="klw-card mu-jy"{cv(t)}><span class="mu-jy__n">{k + 1}</span>{mic(i, t, 30)}<h3>{nm}</h3><p>{d}</p>'
      + (f'<span class="mu-jy__chev" aria-hidden="true">{I("chevr", 18)}</span>' if k < len(steps) - 1 else "") + "</li>"
      for k, (i, t, nm, d) in enumerate(steps)]
sec("journey", head("From everyday skills to organisational capability", "A practical capability development journey",
        "Our corporate training helps people grow step by step, from strong everyday skills to lasting improvement across the organisation.")
    + f'<ol class="mu-jys">{"".join(st)}</ol><div class="klw-card mu-jo"><div class="mu-jo__h">{mic("target", "teal", 26)}<span><h3>Outcomes</h3><p>What the training aims for</p></span></div><ul>'
    + "".join(f'<li><span class="klw-tick">{I("check", 14)}</span>{o}</li>' for o in outcomes) + "</ul></div>")

# ================================================================ §9 SKILLS: 6 cards in a row (chip · icon · title · line · link to its category) + card band
skills = [("msg", "teal", "Core skills", "Communication", "Speak, write and present with clarity, and listen so people feel heard.", "Communication Skills"),
          ("clock", "coral", "Core skills", "Productivity", "Plan, prioritise and manage time and energy for the work that matters.", "Personal Development"),
          ("users", "indigo", "Team skills", "Collaboration", "Build trust, share information and solve problems together across teams.", "Teamwork & Collaboration"),
          ("headset", "green", "Team skills", "Customer focus", "Understand customer needs, handle complaints and serve with consistency.", "Customer Service"),
          ("bulb", "sky", "Leadership", "Problem solving", "Analyse problems, weigh options and make sound decisions with confidence.", "Problem Solving & Decision Making"),
          ("crown", "orange", "Leadership", "Leading people", "Lead and motivate teams, give feedback and steer change at every level.", "Leadership")]
sec("skills", head("The capabilities behind high-performing teams", "Key skills & capabilities",
        f"Our courses develop the everyday capabilities {DEMONYM} organisations rely on to serve customers, work well together and deliver results.")
    + '<ul class="mu-skills">' + "".join(f'<li class="klw-card mu-skill"{cv(t)}><span class="mu-lv mc-lv"{cv(t)}>{lv}</span>{mic(i, t, 30)}<h3>{nm}</h3><p>{d}</p>'
                                       f'<a class="klw-link" href="{CAT}" data-pick="{KEY[k]["key"]}">View courses {I("arrow", 16)}</a></li>'
                                       for i, t, lv, nm, d, k in skills) + "</ul>"
    + gband("chart", "From knowledge to capability.", f"Practical training that builds skills and strengthens performance in {COUNTRY}.", f"Explore all {N} courses", CAT),
    "klw-sec klw-sec--tint")

# ================================================================ §10 APPLICATIONS: 6 cards, a tinted head and 4 ticks each; plain centred row
apps = [("gear", "teal", "Operations", ["Run meetings and processes that work", "Solve problems with structured tools", "Improve productivity and quality", "Write clear procedures and reports"]),
        ("chart", "coral", "Sales & marketing", ["Build a repeatable sales process", "Negotiate and close with confidence", "Plan campaigns and market online", "Present and persuade clearly"]),
        ("headset", "indigo", "Customer service", ["Deliver consistent service standards", "Handle complaints and difficult customers", "Listen and respond with empathy", "Build loyalty and repeat business"]),
        ("heart", "green", "HR & people teams", ["Onboard and develop new staff", "Manage performance and feedback", "Build inclusive, respectful workplaces", "Train the trainers in-house"]),
        ("tree", "sky", "Project teams", ["Plan and deliver projects on time", "Collaborate across functions", "Manage stakeholders and risks", "Keep teams aligned and productive"]),
        ("crown", "orange", "Management", ["Lead and motivate teams", "Coach and give feedback", "Make sound decisions", "Lead change and strategy"])]
sec("applications", head("Training where work actually happens", "Workplace applications: practical impact across your organisation",
        "Our courses help every function apply new skills to its own challenges, improving performance and collaboration across the organisation.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-fn mu-fn'{cv(t)}><div class='klw-fn__h'>{mic(i, t, 26)}<h3>{nm}</h3></div><ul>"
                                    + "".join(f"<li>{I('check', 16)}<span>{x}</span></li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps) + "</ul>"
    + act("Discuss your use cases.", "Tell us which teams you want to develop, and we’ll show how the training applies to their work.", "Discuss your use cases", CONTACT))

# ================================================================ §11 LOCAL: heading + photo left · 4 delivery cards + 2 fact tiles right · 10 town chips (no map)
local = [("building", "teal", "Onsite at your premises", f"Face-to-face training at your offices or a suitable venue across {COUNTRY}."),
         ("monitor", "coral", "Live online", "Interactive virtual sessions for teams wherever they work."),
         ("layers", "indigo", "Blended programmes", "Onsite and online sessions combined, with practice in between."),
         ("pin", "green", "Regional reach", f"Across {COUNTRY} ({', '.join(['Port Louis', 'Curepipe', 'Quatre Bornes', 'Grand Baie'])} and more).")]
assert all(x in CITIES for x in ["Port Louis", "Curepipe", "Quatre Bornes", "Grand Baie"])
ltiles = [("layers", "teal", str(N), "corporate training courses"), ("pin", "indigo", str(len(CITIES)), f"places across {COUNTRY}")]
PLACES = ["Port Louis", "Beau Bassin-Rose Hill", "Vacoas-Phoenix", "Curepipe", "Quatre Bornes", "Mahebourg", "Grand Baie", "Centre de Flacq",
          "Goodlands", "Flic-en-Flac"]   # as the leadership draft: the 10 main towns + the count
assert all(x in CITIES for x in PLACES)
sec("local", f'''<div class="mu-local__head">{head(f"Corporate training in {COUNTRY}", f"Built for the {COUNTRY} business context",
        f"Corporate training delivered across {COUNTRY}, onsite or live online, by experienced facilitators who tailor every course to your context.")}</div>
<div class="mu-local"><div class="mu-local__ph" data-img="IMG-02">{pic("IMG-02", "50% 45%")}</div>
<div class="mu-local__r"><ul class="mu-lcards">{"".join(f'<li class="klw-card"{cv(t)}>{mic(i, t, 26)}<span><h3>{a}</h3><p>{b}</p></span></li>' for i, t, a, b in local)}</ul>
<ul class="mu-ltiles">{"".join(f'<li{cv(t)}>{mic(i, t, 26)}<span><b>{a}</b>{b}</span></li>' for i, t, a, b in ltiles)}</ul></div></div>
<div class="mu-places klw-card">{mic("pin", "coral", 20)}<b>Also available in</b><ul>{"".join(f"<li>{x}</li>" for x in PLACES)}<li class="mu-places__more">+ {len(CITIES) - len(PLACES)} more places</li></ul></div>''',
    "klw-sec klw-sec--tint")

# ================================================================ §12 DELIVERY: the open timeline on the five-colour line + what you can expect
dsteps = [("search", "teal", "Understand", "We learn about your organisation’s goals, challenges and team needs."),
          ("doc", "coral", "Contextualise", "We tailor the content to your industry, context and real workplace scenarios."),
          ("users", "indigo", "Learn", "Participants gain new knowledge, tools and frameworks from experienced facilitators."),
          ("gear", "orange", "Practise", "Discussions, exercises and role plays to use what they learn in a safe setting."),
          ("trend", "green", "Apply", "Participants create action plans to use their new skills at work.")]
expect = [("Practical and relevant learning", "skills you can apply straight away"), ("Interactive sessions", "discussions, activities and real workplace examples"),
          ("Flexible delivery", f"onsite in {COUNTRY}, virtual or blended"), ("Focus on application", "action plans for the next working day"),
          ("Learning materials", "tools and templates to keep"), ("A quick reply", "we get back to you in less than 1 working day")]
def dstep(k, i, t, nm, d):
    return f'<li class="mu-tl"{cv(t)}><span class="mu-tl__dot">{I(i, 26)}</span><small>Step {k + 1}</small><h3>{nm}</h3><p>{d}</p></li>'
sec("delivery", head("A practical learning experience", "How the training is delivered",
        "Expert facilitation, real-world examples and interactive learning, so participants gain practical skills they can apply immediately.")
    + '<ol class="mu-tls">' + "".join(dstep(k, *s) for k, s in enumerate(dsteps)) + "</ol>"
    + f'<div class="klw-expect">{I("checkc", 40)}<b>What you can expect</b><ul>' + "".join(f"<li>{I('check', 18)}<span><strong>{a}</strong> – {b}</span></li>" for a, b in expect) + "</ul></div>")

# ================================================================ §13 FORMATS: the formats table, header option B (colour-coded column heads), no prices + card band
fmts = [("coffee", "teal", "Lunch & learn", "60–90 minutes", "Busy teams, awareness and quick learning", "ov", "Bite-sized learning with minimal disruption"),
        ("clock", "indigo", "Half-day", "~3–4 hours", "One focused skill and practical tools", "ovb", "Practical, focused and easy to schedule"),
        ("cal", "coral", "1-day", "~7 hours", "Core skills and team development", "ovb", "A balanced, practical and immersive learning experience"),
        ("cal", "sky", "2-day", "~14 hours<small>2 consecutive days</small>", "In-depth learning, practice and action planning", "ovb", "More time for practice and real-world scenarios"),
        ("layers", "green", "Multi-session", "e.g. 3–6 × 2–3 hours<small>over weeks</small>", "Ongoing development and several courses combined", "vb", "Reinforces learning over time with real-world application"),
        ("gear", "orange", "Custom programme", "Flexible<small>e.g. 1 day to multi-phase</small>", "Unique organisational needs and strategic priorities", "ovb", "Fully tailored to your context, priorities and team needs")]
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
fh = [("users", "teal", "Programme format"), ("clock", "coral", "Duration"), ("target", "indigo", "Best for"), ("monitor", "sky", "Delivery options"), ("star", "green", "Key benefits")]
def frow(i, t, nm, du, bf, dl, kb_):
    chips = "".join(f'<span class="klw-chip mu-chip mu-chip--{x}">{DEL[x]}</span>' for x in dl)
    return (f'<tr><th><span class="mu-fmt"{cv(t)}>{I(i, 20)}{nm}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips}</td><td data-l="Key benefit"><span class="mu-kb">{I("check", 18)}{kb_}</span></td></tr>')
sec("formats", head("Match the format to the outcome", "Programme formats & duration",
        f"Choose a format that fits your goals, timeline and team availability in {COUNTRY}. Every programme can be tailored to your context.")
    + '<div class="klw-cmp klw-fmt mc-fhb"><table><thead><tr>' + "".join(f'<th{cv(t)}><span>{I(i, 20)}{x}</span></th>' for i, t, x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("compass", "Help me choose the right format.", "Tell us about your goals, audience and timeline, and we’ll recommend the best format for your team.", "Get a format recommendation", CONTACT),
    "klw-sec klw-sec--tint")

# ================================================================ §14 STANDARD VS CUSTOMISED: 2 lists of 5 · 5 customisation chips; plain centred row
std = ["Research-based content and proven frameworks", "A structured learning journey and facilitation approach", "Interactive, practical, adult-learning methods",
       "High-quality learning materials and tools", "A focus on real-world application and clear outcomes"]
cus = ["Case studies and examples relevant to your industry", f"Scenarios, role plays and discussions from your {COUNTRY} context", "Language, terminology and organisational policies",
       "Focus areas aligned to your strategic goals", "Links to your current initiatives and challenges"]
ways = [("target", "teal", "Contextualise", "Use your real business context and challenges."), ("users", "coral", "Personalise", "Tailor to your people, roles and experience."),
        ("pin", "indigo", "Localise", f"Reflect the {DEMONYM} operating environment."), ("share", "green", "Align", "Link to your strategic goals and initiatives."),
        ("chart", "sky", "Measure", "Define relevant outcomes and success measures.")]
def stdbox(title, icon, t, items):
    return (f'<div class="klw-card klw-std__box"{cv(t)}><div class="klw-std__h"><span class="klw-ic">{I(icon, 24)}</span><h3>{title}</h3></div><ul>'
            + "".join(f"<li>{I('check', 20)}{x}</li>" for x in items) + "</ul></div>")
sec("custom", head("Consistency where it matters", "Standard vs customised: which is right for you?",
        "We combine proven frameworks with the flexibility to tailor content, examples and activities to your organisation’s context, industry and goals.")
    + f'<div class="klw-std">{stdbox("What stays standard", "layers", "teal", std)}{stdbox("What we customise", "gear", "coral", cus)}</div>'
    + '<ul class="klw-ways klw-card">' + "".join(f"<li{cv(t)}>{mic(i, t, 24)}<b>{nm}</b>{d}</li>" for i, t, nm, d in ways) + "</ul>"
    + act("Need a programme built around your organisation?", f"See how we customise corporate training for teams across {COUNTRY}.", "Discuss customised training", CUSTOM))

# ================================================================ §15 FACILITATORS: 6 criteria; plain centred row
crit = [("cap", "teal", "Subject expertise", "Deep knowledge of the course topic, its models and good practice."),
        ("briefcase", "indigo", "Workplace experience", "Real-world experience of the work your people do."),
        ("users", "coral", "Audience fit", "Facilitators matched to your team’s level, function and learning needs."),
        ("building", "green", "Industry relevance", "Experience in your industry or similar environments."),
        ("monitor", "sky", "Delivery capability", "Skilled in engaging, interactive and inclusive facilitation, onsite or online."),
        ("target", "orange", "Right fit for your programme", "Matched to your goals, format and customisation needs.")]
sec("facilitators", head("The right expertise for the requirement", "Experienced facilitators for practical learning",
        "We match your programme with experienced facilitators who bring the right blend of subject expertise, workplace experience and industry knowledge.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-card klw-fac'{cv(t)}>{mic(i, t, 28)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in crit) + "</ul>"
    + act("Matched to your goals.", "We match the right facilitators to your objectives, audience and context.", "Find the right facilitator", CONTACT),
    "klw-sec klw-sec--tint")

# ================================================================ §16 TESTIMONIALS: the leadership draft's 3 real knowlesti.sg reviews, word for word
revs = [("Singapore Institute of Management", "Good if can also tailor to the level of participants in the workshop (similar to how it was conducted today). The trainer is very flexible!"),
        ("Global PSA", "It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills."),
        ("FrieslandCampina", "I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.")]
sec("testimonials", head("Real feedback", "What our clients say", "Real feedback from organisations that have trained with Knowles Training Institute.")
    + '<ul class="kaf-rv3">' + "".join(f'<li class="kaf-rv mc-rv"><span class="mc-rvq">{I("quote", 22)}</span><blockquote>“{q}”</blockquote>'
                                    f'<p class="mc-rvby"><span class="mc-rvlogo"><img src="{UP}{LOGO[nm][0]}" alt="{nm} logo" width="200" height="200" loading="lazy" decoding="async"></span>'
                                    f'<span><b>{nm}</b><small>Course participant</small></span></p></li>' for nm, q in revs) + "</ul>"
    + f'<p class="mu-more">{ext(REVIEWS, "Read all reviews " + I("arrow", 18), "klw-link")}</p>')

# ================================================================ §17 TRAINING IN PRACTICE: 3 example programmes, a tinted SVG icon head each (no results claimed)
prac = [("building", "teal", "Manufacturing",
         "Production, quality and logistics teams work in silos, so the same problems pass between them.",
         "Supervisors and team members from each function, trained together in mixed groups.",
         "A teamwork and problem-solving programme with structured tools for joint decisions.",
         "Mixed teams work on real cross-functional problems and agree how they hand work over."),
        ("layers", "indigo", "Financial services",
         "Long reports and unclear emails slow approvals and create rework between departments.",
         "Analysts, team leaders and managers who write for clients and internal decision-makers.",
         "Business writing and report writing workshops built on the organisation’s own documents.",
         "Participants rewrite live documents and use shared templates for reports and emails."),
        ("headset", "green", "Hospitality & tourism",
         "Guest experience differs from shift to shift, and complaints take too long to resolve.",
         "Front-desk, food and beverage and guest-relations staff, with their supervisors.",
         "A customer service programme on service mindset, listening and handling difficult guests.",
         "Staff practise real complaint cases and agree one service standard for every shift.")]
PROWS = [("alert", "Challenge"), ("users", "Audience"), ("gear", "Solution"), ("trend", "Application")]
def case(i, t, s, *vals):
    dl = "".join(f"<div><dt>{I(ri, 22)}{rk}</dt><dd>{v}</dd></div>" for (ri, rk), v in zip(PROWS, vals))
    return (f'<li class="klw-card klw-case mu-case"{cv(t)}><div class="mu-case__hd">{mic(i, t, 30)}'
            f'<span class="mu-case__tag">{s}</span></div><dl>{dl}</dl></li>')
sec("practice", head("From learning need to workplace action", "Training in practice",
        "Example programmes showing how corporate training can be shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")
    + '<ul class="klw-g3">' + "".join(case(*p) for p in prac) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §18 INSIGHTS: 5 idea cards, no links + card band
ins = [("gear", "teal", "Skills fade without practice", "Learning sticks when people use it at work within days of the course."),
       ("target", "coral", "Focused beats general", "A practical course on one clear skill does more than a broad overview."),
       ("users", "indigo", "Teams learn faster together", "Training a whole team builds a shared language and shared habits."),
       ("crown", "green", "Managers make it stick", "When managers follow up, new skills become everyday practice."),
       ("pin", "sky", "Context changes application", f"Good practice travels, but how it is applied must reflect {COUNTRY}’s workplaces.")]
sec("insights", head("Ideas that shape our programmes", "Corporate training insights",
        f"Practical ideas behind how we design and deliver corporate training for organisations in {COUNTRY}.")
    + '<ul class="klw-g3 mc-g5">' + "".join(f"<li class='klw-card klw-ins mu-ins'{cv(t)}>{mic(i, t, 30)}<h3>{a}</h3><p>{b}</p></li>" for i, t, a, b in ins) + "</ul>"
    + gband("msg", "Still have a question?", "Ask us about courses, formats or customisation, and we’ll get back to you in less than 1 working day.", "Ask us anything", CONTACT))   # card band moved here from §20 FAQ (Tweaks 1 follow-up, 2026-12-08)


# ================================================================ §19 RELATED: the leadership draft's related-topic cards → the site's other KTI pages (3)
rel = [("crown", "teal", f"Leadership Training Courses in {COUNTRY}", LEAD, "Every leadership course in one place, from first-time managers to senior leaders.", "View leadership courses"),
       ("gear", "coral", f"Customized Corporate Training in {COUNTRY}", CUSTOM, "A programme designed around your organisation, your people and your goals.", "See customised training"),
       ("coffee", "indigo", f"Lunch Talks in {COUNTRY}", LUNCH, "Short, high-impact talks for busy teams, delivered over lunch.", "Explore lunch talks")]
sec("related", head("More ways to train with us", "Related training pages",
        "Explore our other training pages for leadership, fully customised programmes and short lunch talks.")
    + '<ul class="klw-g3">' + "".join("<li>" + link(u, f'{mic(i, t, 28)}<span class="mc-relt"><h3>{a}</h3><p>{b}</p><em>{x} {I("arrow", 16)}</em></span>', "klw-card klw-rel mu-rel", t) + "</li>"
                                    for i, t, a, u, b, x in rel) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §20 FAQ: exactly 10, two columns of five (its card band moved to §18, 2026-12-08)
QA = [
 ("What is corporate training?", "Corporate training is practical learning for employees, delivered for an organisation, that builds the skills people use at work: communication, customer service, teamwork, problem solving, leadership and more."),
 ("Which courses do you offer?", f"{N} courses in {NC} categories, from career and communication skills to sales, strategy tools and leadership. Use the course list above to browse a category or search for a topic."),
 ("Who is corporate training for?", "Anyone in your organisation: new starters, front-line and support staff, specialists, team leaders and senior managers. Courses can be run for one team or for groups from several departments."),
 ("How do I choose the right course?", "Start with the problem you want to solve and the people involved. Tell us about them through our Contact page and we will get back to you in less than 1 working day with the courses and format that fit."),
 ("Can you customise a course?", "Yes. Every course can be contextualised to meet your organisation’s training needs, with examples, scenarios and activities from your industry, and aligned to your goals."),
 ("Can several courses be combined into one programme?", "Yes. Courses from different categories can be combined into one programme over several sessions, for example communication, teamwork and customer service for a front-line team."),
 ("Is live online training as effective as onsite?", "Live online training is interactive, with facilitated discussion, breakout exercises and practice, and suits teams spread across locations. Onsite training suits teams who can meet in one place; blended programmes combine both."),
 (f"Where and how is training delivered in {COUNTRY}?", f"Onsite at your premises, virtually (live online) or blended. Our courses are available both online and face to face in {len(CITIES)} places across {COUNTRY}, from Port Louis, Curepipe and Quatre Bornes to Grand Baie, Mahebourg and Flic-en-Flac."),
 ("What happens after I contact you?", "We get back to you in less than 1 working day with questions or a first recommendation, then send a tailored proposal with the courses, format, duration and a quote for your team."),
 ("How long are the courses, and what affects the cost?", "Courses run from half a day to five full days, and longer programmes can run over several weeks. The cost depends on the format, the number of participants and how much customisation you need: send us your requirements and we will get back to you with a tailored quote in less than 1 working day.")]
assert len(QA) == 10
assert all(c in CITIES for c in ["Mahebourg", "Flic-en-Flac"])
def faq(k, q, a):
    return (f'<details class="klw-faq mc-faq" name="mc-faq"><summary><span class="mc-qn">{k:02d}</span><span>{q}</span><span class="mc-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Your questions answered", "Frequently asked questions")
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>",
    "klw-sec mc-faqsec")

# ================================================================ §21 CTA: the leadership draft's navy band over a landscape, two buttons on one line, no service points
sec("cta", f'''<div class="kaf-cta__ph" data-img="BG-01">{pic("BG-01", "50% 45%")}</div><div class="klw-wrap kaf-cta__in">
<h2>Build a more capable team <span>across {COUNTRY}</span></h2>
<p>Equip your people with the skills, confidence and habits to communicate, collaborate, serve customers and lead. Choose from {N} courses, or let us build a programme around your goals.</p>
<div class="klw-hero__ctas mu-ctas"><a class="klw-hbtn klw-hbtn--line" href="{CAT}">Explore all {N} courses</a>{ext(CONTACT, "Get a recommendation", "klw-hbtn klw-hbtn--fill")}</div>
</div>''',
    "kaf-cta kaf-range", wrap=False)

# ================================================================ the global KTI footer (as the leadership draft): the site's footer is one line, so the
# page carries the global footer and hides the site's line (#colophon) on this page only
FCATS = [("Leadership Training", "4956"), ("Communication Skills", "4952"), ("Customer Service", "4954"), ("Soft Skills", "4951"),
         ("Problem Solving", "49511"), ("Teamwork and Collaboration", "49514"), ("Personal Development", "49510"), ("Conflict Resolution", "4953")]
FOOT = ks.site_footer("mc", S, [(n, f"{HUB}#elementor-tab-title-{k}") for n, k in FCATS])

# ---------------------------------------------------------------- order: the leadership draft's 01–21 (section-map.md); no enquiry section
ORDER = ["hero", "what", "problems", "popular", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="mc-([a-z]+)"', h).group(1)
assert [_id(h) for h in H1] == ORDER, [_id(h) for h in H1]


# ================================================================ this page's own layer (what the leadership draft has no part for)
ARROW = ('url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' stroke=\'%23000\' '
         'stroke-width=\'2\' stroke-linecap=\'round\' stroke-linejoin=\'round\'%3E%3Cpath d=\'M5 12h14M13 5l7 7-7 7\'/%3E%3C/svg%3E") center/contain no-repeat')
OWN = r"""
/* ---------------------------------------------------------------- corporate mother page (Mauritius, 2026-12-08): only what the leadership draft has no part for */
.mc-page section[id]{scroll-margin-top:16px}
.admin-bar .mc-page section[id]{scroll-margin-top:48px}
/* category chips where the leadership draft shows level chips: the leadership chip's shape, the category's tone */
.mc-page .mc-lv{background:color-mix(in srgb,var(--c) 14%,#fff);color:color-mix(in srgb,var(--c) 68%,#0a1a33)}
.mc-page .mc-inl{font-weight:700;color:@deep@!important;text-decoration:underline;text-underline-offset:3px}
/* the course directory: the product's layout (categories left with counts, an A-Z numbered list paged sideways, search beside
   the heading) in the leadership accordion's finish (white rounded panels, tinted icon tiles, count badges, course cards) */
.mc-page .mc-headrow{display:flex;align-items:flex-end;justify-content:space-between;gap:12px 30px;margin-bottom:26px}
.mc-page .mc-headrow>div{flex:1 1 auto;max-width:760px}
.mc-page .mc-headrow .klw-head{margin-bottom:0}
.mc-page .mc-search{position:relative;display:flex;flex:0 1 420px;gap:8px;margin:0;padding:6px;border:1px solid @line@;border-radius:14px;background:#fff;box-shadow:0 10px 26px -22px rgba(7,35,70,.45)}
.mc-page .mc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.mc-page .mc-search__ic{position:absolute;left:18px;top:50%;transform:translateY(-50%);display:grid;color:@mut@;pointer-events:none}
.mc-page .mc-search{min-width:0;max-width:100%}
/* the theme's search input keeps its own width (268px at 320: the box ran 94px past the column, Stage 2 check) */
.mc-page .mc-search input.mc-q{flex:1 1 0%!important;width:auto!important;min-width:0!important;height:44px;margin:0;padding:0 12px 0 40px;border:0!important;border-radius:10px;background:transparent;box-shadow:none!important;font:500 15px/1 Inter,sans-serif;color:@ink@;outline:0}
.mc-page .mc-search:focus-within{border-color:@teal@;box-shadow:0 0 0 3px color-mix(in srgb,@teal@ 22%,transparent)}
.mc-page .mc-search button{flex:none;height:44px;margin:0;padding:0 20px;border:0;border-radius:10px;background:@amber@;color:#fff;font:700 15px/1 Inter,sans-serif;cursor:pointer;box-shadow:none;transition:background .2s}
.mc-page .mc-search button:hover{background:#a8361f}
.mc-page .mc-dir{display:grid;grid-template-columns:310px minmax(0,1fr);gap:22px;align-items:stretch}
.mc-page .mc-side{align-self:start;display:grid;gap:4px;margin:0;padding:10px;list-style:none;border:1px solid @line@;border-radius:16px;background:#fff;box-shadow:0 10px 26px -22px rgba(7,35,70,.45)}
.mc-page .mc-side>li{margin:0;padding:0}
.mc-page .mc-fb{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:12px;width:100%;margin:0;padding:6px 10px 6px 6px;border:0;border-radius:12px;background:none;box-shadow:none;color:#0a1a33;font:700 14.5px/1.3 "Plus Jakarta Sans",Inter,sans-serif;text-align:left;text-transform:none;letter-spacing:0;cursor:pointer;transition:background .2s,color .2s}
.mc-page .mc-fb .mu-ic{border-radius:10px}
.mc-page .mc-fb b{min-width:34px;padding:3px 10px;border-radius:99px;background:color-mix(in srgb,var(--c) 14%,#fff);color:color-mix(in srgb,var(--c) 70%,#0a1a33);font-size:12.5px;font-weight:700;text-align:center}
.mc-page .mc-fb:hover,.mc-page .mc-fb:focus{background:color-mix(in srgb,var(--c) 7%,#fff);color:#0a1a33}
.mc-page .mc-fb.is-on,.mc-page .mc-fb.is-on:hover,.mc-page .mc-fb.is-on:focus{background:@deep@;color:#fff}
.mc-page .mc-fb.is-on .mu-ic{background:rgba(255,255,255,.14);border-color:transparent;color:#fff}
.mc-page .mc-fb.is-on b{background:rgba(255,255,255,.18);color:#fff}
.mc-page .mc-fb:focus-visible{outline:2px solid @teal@;outline-offset:2px}
/* the course cards span the category card's height (user, 2026-12-16, Tweaks 7): the list box adds no height of its own
   (contain:size), stretches to the row the category card sets and the rows share it (1fr, set by the script); the count +
   pager row is the grid's second row, 12px under the list (22px gap - 10px) */
.mc-page .mc-listwrap{display:flex;flex-direction:column;min-width:0;height:auto;min-height:0;contain:size}
.mc-page .mc-dir>.mc-pager{grid-column:2;margin-top:-10px}
.mc-page .mc-list{flex:1 1 0%;min-height:0;display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 24px) / 3);grid-template-rows:repeat(8,minmax(0,1fr));gap:10px 12px;align-content:stretch;margin:0;padding:4px 2px;list-style:none;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-padding-left:2px;scrollbar-width:none}
.mc-page .mc-list::-webkit-scrollbar{display:none}
.mc-page .mc-list>li{min-height:0;margin:0;padding:0;scroll-snap-align:start}
.mc-page .mc-list>li[hidden]{display:none}
.mc-page .mc-c{display:grid;grid-template-columns:auto minmax(0,1fr) 16px;align-items:center;gap:12px;height:100%;padding:8px 14px;border:1px solid @line@;border-radius:14px;background:#fff;box-shadow:0 10px 26px -22px rgba(7,35,70,.45);color:#0a1a33!important;font:700 14.5px/1.35 "Plus Jakarta Sans",Inter,sans-serif;text-decoration:none!important;transition:transform .25s ease,box-shadow .25s ease,border-color .25s}
.mc-page .mc-c:hover{transform:translateY(-3px);border-color:color-mix(in srgb,@teal@ 45%,#fff);box-shadow:0 14px 28px color-mix(in srgb,@teal@ 22%,transparent)}
.mc-page .mc-n{min-width:34px;padding-right:12px;border-right:1px solid @line@;font:800 15px/1 "Plus Jakarta Sans",Inter,sans-serif;color:@amber@;font-variant-numeric:tabular-nums}
/* a long name never takes a third line: the full name stays in the link text and its title */
.mc-page .mc-t{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;line-clamp:2;overflow:hidden}
.mc-page .mc-c>i{width:16px;height:16px;background:@amber@;-webkit-mask:@ARROW@;mask:@ARROW@}
.mc-page .mc-status{margin:0;font-size:14.5px;color:@mut@}
.mc-page .mc-status b{color:#0a1a33}
.mc-page .mu-hero .mu-hero__top{position:static}
.mc-page .mu-hero .mu-hero__ph{top:0;bottom:0}
.mc-page .mu-hero .mu-hero__copy,.mc-page .mu-hero .mu-htiles{position:relative;z-index:1}
.mc-page .mc-pv{display:grid;place-items:center;width:42px;height:42px;margin:0;padding:0;border:1px solid @line@;border-radius:50%;background:#fff;color:@deep@;box-shadow:0 8px 18px -14px rgba(7,35,70,.5);cursor:pointer;transition:background .2s,color .2s}
.mc-page .mc-pv:hover:not(:disabled){background:@deep@;color:#fff}
.mc-page .mc-pv:disabled{opacity:.4;cursor:default}
.mc-page .mc-pgtxt{min-width:110px;font-size:14px;font-weight:700;text-align:center;color:@deep@}
.mc-page .mc-empty{margin:14px 0 0;font-size:15px;color:@ink@}
.mc-page .mc-reset{margin:0 0 0 6px;padding:0;border:0;background:none;box-shadow:none;color:@amber@;font:700 15px/1.4 Inter,sans-serif;text-decoration:underline;cursor:pointer}
.mc-page .mc-fb[data-cat]{scroll-margin-left:12px}
@container klw (max-width:1150px){.mc-page .mc-list{grid-auto-columns:calc((100% - 12px) / 2)}.mc-page .mc-dir{grid-template-columns:280px minmax(0,1fr)}}
@container klw (max-width:900px){
 .mc-page .mc-headrow{flex-wrap:wrap}
 .mc-page .mc-search{flex:1 1 100%}
 .mc-page .mc-dir{grid-template-columns:minmax(0,1fr)}
 .mc-page .mc-side{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mc-page .mc-listwrap{contain:none}
 .mc-page .mc-dir>.mc-pager{grid-column:auto}}
/* phones and small tablets: the categories are one row that scrolls sideways */
@container klw (max-width:767px){
 .mc-page .mc-side{display:flex;flex-wrap:nowrap;gap:8px;padding:8px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin}
 .mc-page .mc-side>li{flex:none;scroll-snap-align:start}
 .mc-page .mc-fb{width:auto;white-space:nowrap;border:1px solid @line@}
 .mc-page .mc-fb.is-on{border-color:transparent}}
@container klw (max-width:640px){
 .mc-page .mc-list{grid-auto-columns:100%}
 .mc-page .mc-pager{flex-direction:column;gap:6px}
 .mc-page .mc-pager .mc-status{text-align:center}}
"""
for k, v in V.items():
    OWN = OWN.replace(f"@{k}@", v)
OWN = OWN.replace("@ARROW@", ARROW)
assert "@" not in re.sub(r"@container|@media", "", OWN), "a colour in the layer has no VARS value"

JS = r"""<script>
(function(){
if(window.mcInit)return;window.mcInit=1;
var faqs=document.querySelectorAll('.mc-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
function go(t){var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});}
var pick=function(){};
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.mc-page a[href^="#mc-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();if(a.hasAttribute('data-pick'))pick(a.getAttribute('data-pick'));go(t);});
/* the course directory: the product's (categories that overlap, search over every course, numbers per view, ROWS rows on wide
   screens, a page counter past 9 pages, the old hub's tab links) on this page's classes */
var sec=document.getElementById('mc-catalogue'),list=sec&&sec.querySelector('.mc-list');if(!list)return;
var ROWS=+list.getAttribute('data-rows')||8,GAP=12;
var items=[].slice.call(list.children),btns=[].slice.call(sec.querySelectorAll('.mc-fb')),q=sec.querySelector('.mc-q'),
 cnt=sec.querySelector('.mc-count'),empty=sec.querySelector('.mc-empty'),dots=sec.querySelector('.mc-dots'),pager=sec.querySelector('.mc-pager'),
 lp=sec.querySelector('.mc-pgprev'),ln=sec.querySelector('.mc-pgnext'),cat='all',shown=0;
/* pages by ceiling and the last page at the scroll end: Math.round dropped a last page under half a page wide
   (Organisational Skills 1 of 2 at 1440/1920; four categories at 1024), Tweaks 8, 2026-12-16 */
function pages(){var w=list.clientWidth;if(!w)return;var max=list.scrollWidth-w,tot=Math.max(1,Math.ceil((list.scrollWidth-6)/(w+GAP))),cur=max>2&&list.scrollLeft>=max-2?tot:Math.min(tot,Math.round(list.scrollLeft/(w+GAP))+1);
 if(tot>9){var s=dots.querySelector('.mc-pgtxt');if(!s){dots.innerHTML='<span class="mc-pgtxt"></span>';s=dots.firstChild;}s.textContent='Page '+cur+' of '+tot;}
 else{if(dots.children.length!==tot||dots.querySelector('.mc-pgtxt')){dots.innerHTML='';for(var i=0;i<tot;i++){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Page '+(i+1));b.setAttribute('data-p',i);
  b.addEventListener('click',function(){list.scrollTo({left:+this.getAttribute('data-p')*(list.clientWidth+GAP),behavior:'smooth'});});dots.appendChild(b);}}
  [].forEach.call(dots.children,function(b,i){var on=i===cur-1;b.classList.toggle('is-on',on);b.setAttribute('aria-current',on?'true':'false');});}
 lp.disabled=cur===1;ln.disabled=cur===tot;pager.classList.toggle('is-one',tot===1);}
function step(d){list.scrollBy({left:d*(list.clientWidth+GAP),behavior:'smooth'});}
/* narrow screens: rows from the courses shown (at most 8), every view keeping the full list's row height */
var hAll=0,hW=0;
function rows(){if(list.closest('.klw').clientWidth>900){list.style.gridTemplateRows='repeat('+ROWS+',minmax(0,1fr))';return;}
 var li=items.filter(function(x){return !x.hidden;})[0],cols=li?Math.max(1,Math.round((list.clientWidth+GAP)/(li.offsetWidth+GAP))):1,r=Math.min(8,Math.max(1,Math.ceil(shown/cols)));
 if(cat==='all'&&!(q.value||'').trim()){list.style.gridTemplateRows='repeat('+r+',minmax(57px,1fr))';if(items[0]){hAll=items[0].offsetHeight;hW=list.clientWidth;}}
 list.style.gridTemplateRows='repeat('+r+',minmax('+(hW===list.clientWidth?Math.max(57,hAll):57)+'px,1fr))';}
function apply(){var t=(q.value||'').toLowerCase().trim(),vis=[];items.forEach(function(li){var ok=(cat==='all'||(' '+li.getAttribute('data-cat')+' ').indexOf(' '+cat+' ')!==-1)&&(!t||li.textContent.toLowerCase().indexOf(t)!==-1);li.hidden=!ok;if(ok)vis.push(li);});
 var w=vis.length>99?3:2;vis.forEach(function(li,i){var s=String(i+1);while(s.length<w)s='0'+s;li.querySelector('.mc-n').textContent=s;});
 shown=vis.length;rows();list.scrollLeft=0;cnt.textContent=shown;empty.hidden=shown!==0;
 btns.forEach(function(b){var on=b.getAttribute('data-cat')===cat,side=b.closest('.mc-side');b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');
  if(on&&side.scrollWidth>side.clientWidth+4)side.scrollTo({left:b.parentNode.offsetLeft-side.offsetLeft-8,behavior:'smooth'});});pages();}
pick=function(c){if(!btns.some(function(b){return b.getAttribute('data-cat')===c;}))return;cat=c;q.value='';apply();};
lp.addEventListener('click',function(){step(-1);});ln.addEventListener('click',function(){step(1);});list.addEventListener('scroll',pages);window.addEventListener('resize',function(){rows();pages();});
btns.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');apply();});});
/* search covers every course: typing goes back to All */
function srch(){if((q.value||'').trim()&&cat!=='all')cat='all';apply();}
q.addEventListener('input',srch);q.form.addEventListener('submit',function(e){e.preventDefault();srch();});
sec.querySelector('.mc-reset').addEventListener('click',function(){q.value='';cat='all';apply();});
/* the old hub's tab links (#elementor-tab-title-<tab>, in the site footer and on other pages) open their category */
function fromHash(){var m=/^#elementor-tab-(?:title|content)-(\d+)$/.exec(location.hash);if(!m)return;var b=btns.filter(function(x){return x.getAttribute('data-tab')===m[1];})[0];if(!b)return;
 pick(b.getAttribute('data-cat'));setTimeout(function(){go(sec);},60);}
window.addEventListener('hashchange',fromHash);
apply();fromHash();
})();
</script>"""

CSS = (M.css + ks.footer_css("mc", accent="#1554C9")
       + ".mc-page .mc-footer{--bf:Inter,sans-serif;--hf:'Plus Jakarta Sans',Inter,sans-serif;--n:#072346;border-top:1px solid #d4d7e0}\n"
       + ".mc-page .mc-wrap{width:100%;max-width:1240px;margin:0 auto;padding:0 24px}\n@container klw (max-width:767px){.mc-page .mc-wrap{padding:0 16px}}\n"
       + "body:has(.mc-page) #colophon{display:none!important}\n" + OWN)

# ---------------------------------------------------------------- write: ONE html widget (no form: kti.elEncode takes a page without markers as one HTML widget)
page = M.FONTS + f"<style>{CSS.strip()}</style>\n" + '<div class="mc-page klw kaf">\n' + "\n".join(H1) + "\n" + FOOT + "\n</div>\n" + JS + "\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|Afghanistan|Denmark|\bml-", body), "placeholder, reference text or a leadership id left"
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != COUNTRY]
assert not [o for o in OTHERS if re.search(r"\b" + re.escape(o.lower()) + r"\b", body.lower())], [o for o in OTHERS if o.lower() in body.lower()]
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in page and "<!--kti:el:" not in page and "mc-enquire" not in page
for a in re.findall(r'<a\b[^>]*href="' + re.escape(CONTACT) + r'"[^>]*>', body):
    assert 'target="_blank"' in a, a
for h in re.findall(r'href="(#[^"]+)"', body):
    assert h[1:] in ids, h
assert len(re.findall(r'class="mc-c"', body)) == N
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {N} courses in {NC} categories · look from {os.path.relpath(M.source, ROOT)} · "
      f"{len(H1)} sections ({', '.join(map(_id, H1))})")
