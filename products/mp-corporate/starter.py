#!/usr/bin/env python3
"""STARTER builder: Corporate mother page ("Corporate Training Courses in <Country>", products/mp-corporate).

  python3 -I countries/<Country>/mp-corporate/build-page.py [out.html]       (the copy a job uses, Stage 2)
  python3 -I products/mp-corporate/starter.py <Country> [out.html]   (a test build of the starter)
  default out: shared/tools/.bridge/out/<country>-mp-corporate.html

What comes from where:
  * the LOOK is not copied here: shared/tools/kti_mother.py reads it from the domain's leadership builder (else
    shared/mother/look.py): the reference stylesheet recoloured to the domain, the leadership CSS layer (ml- → mc-), the
    icons and the markup helpers. This file adds only a small layer for the parts the leadership page does not have;
  * the WORDS and the COURSES: the live hub's courses and categories (P/course-catalogue.md, the build's only source),
    the leadership page's section set re-written for corporate training as a whole (checklist.md);
  * the CATEGORIES (~14, ~280 courses): category cards under the hero (each opens its category in the catalogue), then
    the leadership catalogue scaled up (All + every category on the left, an A–Z list paged sideways on the right, search
    over every course, numbered per view); old hub links #elementor-tab-title-<tab> open their category.
The enquiry form: only if DOMAIN.md → Enquiry form ID holds a number. "none": the buttons open the Contact page.
Elementor sites: with a form, three widget parts joined by markers (kti.elCreate / kti.elPut), else one HTML widget; the first
wrapper carries data-site-footer (the site's own footer is the global KTI footer). Avada sites: one wrapper, no markers,
the in-page global footer (kti_starter.site_footer) and kti.put, as the leadership starter says.
  * the FACTS: C/DOMAIN.md (URLs, cities, Demonym, form ID) and the country's map; the colours: P/DESIGN.md → Build values →
    VARS (the leadership page's: every role of kti_mother.BASE, plus the names OWN uses). An empty row or a missing colour
    stops the build and says which one.
On a new domain copy this file to P/build-page.py and set what is under "THIS DOMAIN'S OWN" (photos, review logos), then the
category icons (CAT_ICON) if its hub has other categories, and the courses named in the sections if the hub lacks one.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = next(d for d in (os.path.normpath(os.path.join(HERE, *[".."] * n)) for n in (2, 3)) if os.path.isdir(os.path.join(d, "shared", "tools")))   # from products/<product>/ or countries/<Country>/<product>/
if os.path.basename(os.path.dirname(HERE)) == "products":                      # the starter itself: build for the country named first
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    HERE = os.path.join(ROOT, "countries", sys.argv.pop(1).replace(" ", "-"), "mp-corporate")
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_mother as km
import kti_cardart as ca

# ================================================================ THIS DOMAIN'S OWN
# photos, slot → (path under uploads, Media ID, width, height): DOMAIN.md → Stand-in images. ks.STAND = not chosen yet
PHOTOS = {"IMG-01": ks.STAND, "IMG-02": ks.STAND}          # hero · CTA band
# the reviews' logos on this site, company → (path under uploads, width, height); None = not uploaded yet (the name shows alone)
LOGO = {"FrieslandCampina Development Centre AMEA Pte Ltd": None, "ITOL ASIA": None, "Nanyang Polytechnic": None}

S = kb.site(HERE)
D = kb.design(HERE)
V = D["VARS"]
if "amber" in V:
    V.setdefault("amber2", ca.mix(V["amber"], "#000000", .3))          # the course rows' arrows
M = km.Mother(os.path.dirname(HERE), "mc", colours=V)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
LUNCH = S.url("lunch talks hub")
_lead = kb._rows(S.parts.get("Leadership Mother Page", ""))
LEAD = kb.Site._first_url(_lead["live page url"]) if "live page url" in _lead else None
FORM_ID = S.form()                                         # None: no form on this page, the enquiry buttons open the Contact page
CONTACT = S.contact()
if FORM_ID == 0:                                           # Stage 0–1 test builds
    print("STILL TO SET before saving: the enquiry form ID in DOMAIN.md, or \"none\" (forms.md)")
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
CITIES = S.cities()
DEMONYM = S.text("demonym")
ext = kb.ext
I, cv, gic, two, head, tag = M.I, M.cv, M.gic, M.two, M.head, M.tag
def gband(icon, title, line, text, href):
    return M.gband(icon, title, line, text, href, ext)
ENQ, CAT = "#mc-enquire" if FORM_ID is not None else CONTACT, "#mc-catalogue"
def ask(cls):
    return f'<a class="{cls}" href="{ENQ}">Request a proposal</a>' if FORM_ID is not None else ext(CONTACT, "Request a proposal", cls)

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
        c = BY_URL.setdefault(url, dict(name=r[0], url=url, line=r[2], cats=[]))
        c["cats"].append(key)
        cs.append(c)
    assert len(cs) == int(m.group(2)), head_
    CATS.append(dict(key=key, name=m.group(1), tab=t.group(1) if t else "", line=t.group(2) if t else "", courses=cs))
N, NC = len(BY_URL), len(CATS)
BY_NAME = {c["name"]: c for c in BY_URL.values()}
def C(name):
    if name not in BY_NAME:
        raise KeyError(f"course-catalogue.md has no course {name!r}: name another one in this section")
    return BY_NAME[name]

# ---------------------------------------------------------------- photos
def pic(slot, pos="center", hero=False):
    """A photo slot (a 1×1 GIF on phones, so it is not downloaded there). Stand-in: data-standin."""
    src, mid, w, h = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="klw-img" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


# card icons: kti_cardart's library glyphs, white + amber on the deep strip (as the leadership cards' duotone icons)
G = D.get("ICONS", {"g": "#FFFFFF", "g2": V["amber"], "d": V["deep"]})
def ART(name, size=60):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](G["g"], G["g2"], G["d"])}</svg>')
CAT_ICON = {"Career Skills": ("briefcase", "green"), "Communication Skills": ("chat", "indigo"),
            "Conflict Resolution & Mediation": ("scales", "coral"), "Customer Service": ("headset", "teal"),
            "Facilitation, Teaching & Learning": ("lectern", "amber"), "Leadership": ("crown", "green"),
            "Mentoring & Coaching": ("watering-can", "teal"), "Marketing": ("megaphone", "coral"),
            "Organisational Skills": ("org-chart", "indigo"), "Personal Development": ("mindset", "amber"),
            "Problem Solving & Decision Making": ("puzzle", "coral"), "Sales": ("price-tag", "green"),
            "Strategy Tools": ("chess", "indigo"), "Teamwork & Collaboration": ("people", "teal")}
LINE_ICON = {"briefcase": "doc", "chat": "msg", "scales": "swap", "headset": "phone", "lectern": "cap", "crown": "crown",
             "watering-can": "sprout", "megaphone": "share", "org-chart": "tree", "mindset": "bulb", "puzzle": "gear",
             "price-tag": "trend", "chess": "compass", "people": "users"}
for k in CATS:
    k["icon"], k["tone"] = CAT_ICON.get(k["name"]) or (ca.pick_icon(k["name"]), "green")

H1, H2 = [], []
H = H1
def sec(sid, body, cls="klw-sec", wrap=True):
    H.append(f'<section id="mc-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ HERO (the leadership hero)
hfacts = [("layers", f"{N} courses in {NC} categories"), ("monitor", "Onsite, virtual or blended"), ("pin", f"Delivered across {COUNTRY}"),
          ("spark", "Customised to your organisation")]
sec("hero", f'''<div class="klw-hero__bg" data-img="IMG-01">{pic("IMG-01", "60% 35%", hero=True)}</div>
<div class="klw-wrap klw-hero__in">
<div class="klw-hero__copy"><p class="klw-hero__eye">Corporate training for {DEMONYM} organisations</p>
<h1 id="mc-h1"><span class="mc-l">Corporate Training</span> <span class="mc-l">Courses <span>in {COUNTRY}</span></span></h1>
<p class="klw-hero__sub">Build skilled teams. Drive real business results.</p>
<p class="klw-hero__p">Practical corporate training for every level of your organisation, from communication and customer service to leadership, sales and strategy. Explore {N} courses in {NC} categories, delivered onsite across {COUNTRY} or live online.</p>
<div class="klw-hero__ctas"><a class="klw-hbtn klw-hbtn--fill" href="{CAT}">Browse all {N} courses</a>{ask("klw-hbtn klw-hbtn--line")}</div></div>
<ul class="klw-hfacts">{"".join(f"<li>{I(i)}<span>{t}</span></li>" for i, t in hfacts)}</ul></div>''', "klw-hero kaf-hero", wrap=False)

# CATEGORIES (one card per hub category) removed  (user, All mother pages · Tweaks 2: not in the mock-ups); the catalogue's
# category list still opens each category

# ================================================================ CATALOGUE (the leadership area list + paged list, scaled up)
ROWS = max(8, round((NC + 1) * 0.75))       # the area list sets the list's height (leadership: 10 buttons = 8 rows)
side = (f'<li><button type="button" class="kaf-fb is-on" data-cat="all" aria-pressed="true">{I("list", 18)}<span>All courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="kaf-fb" data-cat="{k["key"]}" data-tab="{k["tab"]}" aria-pressed="false"{cv(k["tone"])}>'
                  f'{I(LINE_ICON.get(k["icon"], "book"), 18)}<span>{k["name"]}</span><b>{len(k["courses"])}</b></button></li>' for k in CATS))
rows = []
for c in sorted(BY_URL.values(), key=lambda c: c["name"].lower()):
    a = ext(c["url"], f'<span class="kaf-n"></span><span class="kaf-t">{c["name"]}</span><i aria-hidden="true"></i>')   # arrow drawn in CSS (281× an inline svg = 65 KB)
    rows.append(f'<li data-cat="{" ".join(c["cats"])}">' + a.replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
sec("catalogue", f'''<div class="kaf-headrow kaf-headrow--search">{head("Our complete course list", two(f"All {N}", "Corporate Training Courses"),
        f"Every corporate training course we run in {COUNTRY}, A to Z. Choose a category or search, then open any course to see its objectives, outline and delivery options.")}
<div class="kaf-search kaf-search--sm"><form class="kaf-sform" role="search"><label class="kaf-sr" for="mc-q">Search the {N} courses</label><span class="kaf-sform__ic">{I("search", 18)}</span><input id="mc-q" class="kaf-q" type="search" placeholder="Search courses…" autocomplete="off"><button type="submit">Search</button></form></div></div>
<div class="kaf-all"><ul class="kaf-side" aria-label="Course categories">{side}</ul>
<div class="kaf-listwrap"><ol class="kaf-list" tabindex="0" aria-label="Corporate training courses" data-rows="{ROWS}">{"".join(rows)}</ol>
<div class="mc-pager"><p class="kaf-status" aria-live="polite">Showing <b class="kaf-count">{N}</b> of {N} courses</p><div class="kaf-arrows mc-arr"><button type="button" class="kaf-lprev" aria-label="Previous courses" disabled>{I("chevl", 18)}</button><span class="mc-dots" role="group" aria-label="Pages of courses"></span><button type="button" class="kaf-lnext" aria-label="Next courses">{I("chevr", 18)}</button></div></div>
<p class="kaf-empty" hidden>No course matches your search. <button type="button" class="kaf-reset">Show all {N} courses</button></p></div></div>''', "klw-sec klw-sec--tint")

# ================================================================ POPULAR (the leadership featured cards, real courses)
pop = [("pen", "indigo", "Communication Skills", "Business Writing", "Clear, concise writing that gets read and acted on.", "All staff"),
       ("headset", "teal", "Customer Service", "Delivering Service Excellence", "Service standards customers notice and remember.", "Front-line teams"),
       ("hourglass", "amber", "Personal Development", "Time Management", "Plan, prioritise and protect time for the work that matters.", "All staff"),
       ("kanban", "green", "Organisational Skills", "Project Management Skills", "Plan, run and deliver projects on time and on budget.", "Project teams"),
       ("network", "coral", "Teamwork & Collaboration", "Team Building", "Build trust and stronger working relationships in a team.", "Whole teams"),
       ("handshake", "indigo", "Sales", "Sales Skills", "Prospect, present and close with a proven sales process.", "Sales teams")]
def popcard(icon, t, g, c, l, a):
    inner = (f'<span class="klw-pcard__img"><span class="klw-ban mc-ban">{ART(icon)}</span></span>'
             f'<span class="kaf-fc__b"><span class="mc-fcg">{g}</span><b>{c}</b><small>{l}</small><span class="kaf-meta"><span>{I("users", 15)}{a}</span></span>'
             f'<span class="mc-fcgo" aria-hidden="true">{I("arrow", 18)}</span></span>')
    return "<li>" + ext(C(c)["url"], inner, "klw-pcard kaf-fc").replace("<a ", f"<a{cv(t)} ", 1) + "</li>"
sec("popular", head("Popular courses", two("Popular corporate training", f"in {COUNTRY}"),
        "Six courses organisations ask for most, across communication, service, productivity, projects, teamwork and sales.")
    + '<ul class="kaf-fcs">' + "".join(popcard(*p) for p in pop) + "</ul>")

# ================================================================ WHAT IS (intro + four cards + glass strip)
caps = [("user", "green", "Build core skills", "Communication, writing, productivity and the everyday skills of effective work."),
        ("users", "amber", "Work better together", "Teamwork, collaboration and handling conflict constructively."),
        ("heart", "teal", "Serve customers", "Service, sales and marketing skills that win and keep customers."),
        ("trend", "coral", "Lead and improve", "Leadership, strategy, projects and the tools that improve how work gets done.")]
facts = [("target", "green", "Best for", "Organisations of all sizes"), ("chart", "indigo", "Common goals", "Skilled people, better performance"),
         ("users", "amber", "Who attends", "New starters to senior leaders"), ("clock", "teal", "Typical duration", "Short workshops to multi-day programmes"),
         ("monitor", "coral", "Delivery options", "Onsite, virtual or blended"), ("gear", "indigo", "Customisation", "Tailored to your industry and goals")]
sec("what", f'''<div class="klw-achieve"><div class="klw-intro"><p class="klw-eyebrow">Build capability, not just knowledge</p>
<h2 class="klw-intro__h">{two("What is corporate training", "for organisations?")}</h2><span class="klw-intro__rule"></span>
<p>Corporate training develops the skills your people use every day: how they communicate, serve customers, work in teams, solve problems and lead.</p>
<p>Each course is practical and interactive, built around realistic workplace situations, so participants leave with tools they can use the next working day.</p>
<p>Our courses are designed for real workplace challenges, helping {DEMONYM} organisations build capable teams that deliver consistent results.</p></div>
<ul class="klw-cats2 mc-caps">{"".join(f"<li class='mc-cap'{cv(t)}><span class='mc-cap__top'>{gic(i, t)}<span class='mc-cap__n'>{k + 1:02d}</span></span><h3>{a}</h3><p>{b}</p></li>" for k, (i, t, a, b) in enumerate(caps))}</ul></div>
<ul class="klw-strip klw-glass">{"".join(f"<li{cv(t)}>{I(i)}<b>{a}</b>{b}</li>" for i, t, a, b in facts)}</ul>''')

# ================================================================ PROBLEMS (stage cards → a real course each)
probs = [("msg", "indigo", "Communication", "Our emails and reports are long, and nobody acts on them.", "Write clear, concise messages that get read, understood and acted on.", "Writing Effective Emails"),
         ("heart", "teal", "Customer service", "Complaints are rising and front-line staff don’t know how to respond.", "Give front-line teams the words and the calm to turn complaints around.", "Handling Difficult Customers"),
         ("users", "green", "Teamwork", "Teams work in silos and pass problems between departments.", "Improve how teams share information, plan together and solve problems.", "Teamwork Communication"),
         ("clock", "amber", "Productivity", "Everyone is busy, yet deadlines still slip and priorities blur.", "Build habits for planning, prioritising and finishing what matters.", "Personal Productivity"),
         ("swap", "coral", "Conflict", "Tension between colleagues is draining the team’s energy.", "Handle disagreement early, fairly and constructively, before it escalates.", "Dealing with Workplace Conflict"),
         ("crown", "indigo", "New managers", "Strong performers were promoted but have never managed people.", "Build the confidence to delegate, give feedback and lead a team.", "Learning to Lead")]
def prob(i, t, g, p, l, c):
    return (f'<li class="klw-card mc-prob"{cv(t)}><span class="mc-prob__top">{gic(i, t, 22)}{tag(g, t)}</span><h3>{p}</h3><p>{l}</p>'
            f'<span class="mc-prob__rec"><span class="klw-rec">Recommended course</span>' + ext(C(c)["url"], f'{c} {I("arrow", 16)}', "klw-link") + "</span></li>")
sec("problems", head("Start with the problem", two("What are you trying to improve", "in your team?"))
    + '<ul class="klw-g3">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("compass", "Not sure which course is right?", "Tell us about your team’s goals and challenges, and we’ll recommend the best courses for your organisation.", "Get a recommendation", ENQ),
    "klw-sec klw-sec--tint")

# ================================================================ PATHWAYS (who it's for: three audiences, three real courses each)
paths = [("user", "green", "Core skills", "Every employee", "Strong foundations: the everyday skills that make work clearer, faster and more professional.",
          ["Active Listening", "Business Etiquette", "Goal Setting Skills"]),
         ("users", "amber", "Team skills", "Teams & front-line staff", "Work better together and serve customers well, in the office, on the floor or online.",
          ["Team Building", "Resolving Team Conflict", "Delivering Service Excellence"]),
         ("crown", "coral", "Leadership", "Managers & leaders", "Lead people, manage performance and steer change across the organisation.",
          ["Transforming a Manager to Leader", "Performance Management", "Leading Effective Change"])]
def path(i, t, lv, nm, d, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="klw-num">{k + 1}</span>{c}') + "</li>" for k, c in enumerate(cs))
    return (f'<li class="klw-card klw-path"{cv(t)}><div class="klw-path__top"><span class="klw-path__ic">{I(i, 34)}</span><div>{tag(lv, t)}<h3>{nm}</h3><p>{d}</p></div></div>'
            f'<p class="klw-path__h">Start with</p><ol>{ol}</ol></li>')
lead_line = (f" Leaders and managers also have their own page: " + ext(LEAD, f"Leadership Training Courses in {COUNTRY} {I('arrow', 14)}", "kaf-inl") + ".") if LEAD else ""
sec("pathways", head("Training for every role", two("Who it’s for and", "where to start"),
        "From new starters to senior managers, every group has a clear place to begin." + lead_line)
    + '<ul class="klw-g3">' + "".join(path(*p) for p in paths) + "</ul>"
    + gband("compass", "Not sure where to start?", "Tell us about your people, their roles and your goals, and we’ll recommend the right starting point for each group.", "Get a recommendation", ENQ))

# ================================================================ APPLICATIONS (light glass cards)
apps = [("gear", "green", "Operations", ["Run meetings and processes that work", "Solve problems with structured tools", "Improve productivity and quality", "Write clear procedures and reports"]),
        ("chart", "indigo", "Sales & marketing", ["Build a repeatable sales process", "Negotiate and close with confidence", "Plan campaigns and market online", "Present and persuade clearly"]),
        ("users", "amber", "Customer service", ["Deliver consistent service standards", "Handle complaints and difficult customers", "Listen and respond with empathy", "Build loyalty and repeat business"]),
        ("heart", "coral", "HR & people teams", ["Onboard and develop new staff", "Manage performance and feedback", "Build inclusive, respectful workplaces", "Train the trainers in-house"]),
        ("tree", "teal", "Project teams", ["Plan and deliver projects on time", "Collaborate across functions", "Manage stakeholders and risks", "Keep teams aligned and productive"]),
        ("crown", "indigo", "Management", ["Lead and motivate teams", "Coach and give feedback", "Make sound decisions", "Lead change and strategy"])]
sec("applications", head("Training where work actually happens", two("Workplace", "applications"),
        "Our courses help every function apply new skills to its own challenges, improving performance and collaboration across the organisation.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-fn'{cv(t)}><div class='klw-fn__h'>{gic(i, t)}<h3>{nm}</h3></div><ul>" + "".join(f"<li>{x}</li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps) + "</ul>"
    + gband("msgs", "Discuss your use cases", "Talk to our team about your departments’ challenges and how a training programme can be tailored to your organisation.", "Discuss your use cases", ENQ),
    "klw-sec klw-sec--work")

# ================================================================ DELIVERY (the steps panel + what you can expect)
dsteps = [("search", "green", "Understand", "We learn about your organisation’s goals, challenges and team needs."),
          ("doc", "indigo", "Contextualise", "We tailor the content to your industry, context and real workplace scenarios."),
          ("users", "amber", "Learn", "Participants gain new knowledge, tools and frameworks from experienced facilitators."),
          ("gear", "coral", "Practise", "Through discussions, exercises and role plays, participants apply what they learn in a safe environment."),
          ("chart", "teal", "Apply", "Participants create action plans to use their new skills in the workplace.")]
expect = ["Expert-led, facilitated discussion", "Realistic workplace scenarios", "Practical exercises and tools", "Peer learning and experience sharing",
          "Guided reflection on personal and team growth", "Action planning for immediate impact", "Workplace application with follow-up guidance", "Learning materials and tools to keep"]
def dstep(k, i, t, nm, d):
    chev = f'<span class="klw-step__chev" aria-hidden="true">{I("chevr", 16)}</span>' if k < 4 else ""
    return (f'<li{cv(t)}><div class="klw-step__top"><span class="klw-tile3d">{I(i, 24)}</span><span><small>Step {k + 1}</small><b>{nm}</b></span></div>'
            f'<span class="klw-step__d">{d}</span>{chev}</li>')
sec("delivery", head("A practical learning experience", two("How training is", "delivered"),
        "Our training combines expert facilitation, real-world examples and interactive learning, so participants gain practical skills they can apply immediately.")
    + '<ol class="klw-steps">' + "".join(dstep(k, *s) for k, s in enumerate(dsteps)) + "</ol>"
    + f'<div class="klw-expect">{I("checkc", 40)}<b>What you can expect</b><ul>' + "".join(f"<li>{I('check', 18)}{x}</li>" for x in expect) + "</ul></div>")

# ================================================================ FORMATS (table with a dark head)
fmts = [("coffee", "Lunch & learn", "1–2 hours", "Busy teams, awareness and quick learning", "ov", "High-impact, bite-sized learning with minimal disruption."),
        ("users", "Half-day", "3–4 hours", "One focused skill and practical tools", "ovb", "Builds a specific skill with interactive learning."),
        ("cal", "1-day", "1 day", "Core skills and team development", "ovb", "Balanced depth and practical application."),
        ("cal", "2-day", "2 days", "In-depth learning, practice and action planning", "ovb", "Greater depth, practice and sustained impact."),
        ("layers", "Multi-session", "Weeks to months", "Ongoing development and several courses combined", "ovb", "Reinforces learning over time with real-world application."),
        ("gear", "Custom programme", "Tailored", "Unique organisational needs and strategic priorities", "ovb", "A fully tailored experience aligned to your goals.")]
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
fh = [("users", "green", "Programme format"), ("clock", "amber", "Duration"), ("target", "indigo", "Best for"), ("monitor", "teal", "Delivery options"), ("star", "coral", "Key benefits")]
def frow(i, nm, du, bf, dl, kb_):
    chips = "".join(f'<span class="klw-chip klw-chip--on">{DEL[x]}</span>' for x in dl)
    return (f'<tr><th><span>{I(i, 20)}{nm}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips}</td><td data-l="Key benefit"><ul><li>{kb_}</li></ul></td></tr>')
sec("formats", head("Match the format to the outcome", two("Programme formats", "& duration"),
        "Choose a format that fits your goals, timeline and team availability. Every programme can run onsite, virtually or blended, and be tailored to your context.")
    + '<div class="klw-cmp klw-fmt"><table><thead><tr>' + "".join(f'<th><span><span class="klw-gic"{cv(t)}>{I(i, 20)}</span>{x}</span></th>' for i, t, x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("compass", "Help me choose the right format", "Tell us about your goals, audience and timeline, and we’ll recommend the best format for your team.", "Get a recommendation", ENQ),
    "klw-sec klw-sec--tint")

# ================================================================ STANDARD VS CUSTOMISED
std = ["Research-based content and proven frameworks", "A structured learning journey and facilitation approach", "Interactive, practical, adult-learning methods",
       "High-quality learning materials and tools", "A focus on real-world application and clear outcomes"]
cus = ["Case studies and examples relevant to your industry", "Scenarios, role plays and discussions based on your context", "Language, terminology and organisational policies",
       "Focus areas aligned to your strategic goals", "Links to your current initiatives and challenges"]
ways = [("target", "green", "Contextualise", "Use your real business context and challenges."), ("user", "indigo", "Personalise", "Tailor to your people, roles and experience."),
        ("pin", "amber", "Localise", f"Reflect the {DEMONYM} operating environment."), ("trend", "coral", "Align", "Link to your strategic goals and initiatives."),
        ("trophy", "teal", "Measure", "Define relevant outcomes and success measures.")]
def stdbox(title, icon, t, items):
    return (f'<div class="klw-card klw-std__box"{cv(t)}><div class="klw-std__h"><span class="klw-ic">{I(icon, 24)}</span><h3>{title}</h3></div><ul>'
            + "".join(f"<li>{I('checkc', 20)}{x}</li>" for x in items) + "</ul></div>")
sec("custom", head("Consistency where it matters", two("Standard vs", "customised"),
        "We combine proven frameworks with the flexibility to tailor content, examples and activities to your organisation’s context, industry and goals.")
    + f'<div class="klw-std">{stdbox("What stays standard", "gear", "green", std)}{stdbox("What we customise", "spark", "amber", cus)}</div>'
    + '<ul class="klw-ways klw-card">' + "".join(f"<li{cv(t)}>{I(i, 26)}<b>{nm}</b>{d}</li>" for i, t, nm, d in ways) + "</ul>"
    + gband("gear", "Need a programme built around your organisation?", f"See how we customise corporate training for teams across {COUNTRY}.", "Discuss customised training", CUSTOM))

# ================================================================ FACILITATORS
crit = [("cap", "green", "Subject expertise", "Deep knowledge of the course topic, its models and best practice."),
        ("users", "indigo", "Workplace experience", "Real-world experience of the work your people do."),
        ("user", "amber", "Audience fit", "Facilitators matched to your team’s level, function and learning needs."),
        ("building", "coral", "Industry relevance", "Experience in your industry or similar environments."),
        ("monitor", "teal", "Delivery capability", "Skilled in engaging, interactive and inclusive facilitation."),
        ("gear", "indigo", "Programme requirements", "Carefully matched to your goals, format and customisation needs.")]
sec("facilitators", head("The right expertise for the requirement", two("Expert", "facilitators"),
        "We match your programme with facilitators who have the right blend of subject expertise, workplace experience and industry knowledge.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-card klw-fac'{cv(t)}>{I(i, 30)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in crit) + "</ul>"
    + gband("users", "Matched to your organisational goals", "We match facilitators to your objectives, audience and context for a relevant, engaging learning experience.", "Find the right facilitator", ENQ),
    "klw-sec klw-sec--tint")

# ================================================================ TRAINING IN PRACTICE (example programmes, no results claimed)
prac = [("heart", "green", "Lifting service standards across branches", "Retail banking organisation",
         "Customer experience differs from branch to branch, and complaints take too long to close.",
         "Front-line and branch staff, with their supervisors, across several regions of the country.",
         "A customer service programme on service mindset, listening and handling difficult customers.",
         "Staff practise real complaint cases and agree one service standard for every branch."),
        ("doc", "indigo", "Clearer writing, faster decisions", "Professional services firm",
         "Long reports and unclear emails slow approvals and create rework between departments.",
         "Analysts, team leaders and managers who write for clients and internal decision-makers.",
         "Business writing and report writing workshops built on the firm’s own documents.",
         "Participants rewrite live documents and use shared templates for reports and emails."),
        ("users", "amber", "Teams that work across functions", "Manufacturing company",
         "Production, quality and logistics teams work in silos, so problems pass between them.",
         "Supervisors and team members from each function, trained together in mixed groups.",
         "A teamwork and problem-solving programme with structured tools for joint decisions.",
         "Mixed teams solve real cross-functional problems and agree how they will work together.")]
PROWS = [("alert", "Challenge"), ("users", "Audience"), ("bulb", "Solution"), ("gear", "Application")]
def case(i, t, nm, s, *vals):
    dl = "".join(f"<div><dt>{I(ri, 24)}{rk}</dt><dd>{v}</dd></div>" for (ri, rk), v in zip(PROWS, vals))
    return f'<li class="klw-card klw-case"{cv(t)}><div class="klw-case__h">{I(i, 44)}<span><small>{s}</small><b>{nm}</b></span></div><dl>{dl}</dl></li>'
sec("practice", head("From learning need to workplace action", two("Training in", "practice"),
        "Example programmes showing how corporate training is shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")
    + '<ul class="klw-g3">' + "".join(case(*p) for p in prac) + "</ul>")

# ================================================================ MORE WAYS TO TRAIN (the leadership related-topic cards → the domain's other KTI pages)
rel = ([("crown", "green", f"Leadership Training Courses in {COUNTRY}", LEAD, "Every leadership course in one place, from first-time managers to senior leaders.")] if LEAD else []) + [
       ("gear", "amber", f"Customized Corporate Training in {COUNTRY}", CUSTOM, "A programme designed around your organisation, your people and your goals."),
       ("coffee", "indigo", f"Lunch Talks in {COUNTRY}", LUNCH, "Short, high-impact talks for busy teams, delivered over lunch.")]
sec("related", head("More ways to train with us", two("Beyond the course", "list"),
        "Explore our other training pages for leadership, fully customised programmes and short lunch talks.")
    + '<ul class="klw-g3">' + "".join("<li>" + ext(u, f'{gic(i, t)}<span class="mc-relt"><h3>{a}</h3><p>{b}</p></span><span class="mc-relgo">{I("arrow", 18)}</span>', "klw-card klw-rel").replace("<a ", f"<a{cv(t)} ", 1) + "</li>"
                                    for i, t, a, u, b in rel) + "</ul>")

# ================================================================ TESTIMONIALS (real feedback)
# Source: knowlesti.sg's reviews page, word for word (the leadership page's three).
revs = [("FrieslandCampina Development Centre AMEA Pte Ltd", "Yes, because it helped me learn the basics of critical thinking to generate new ideas, analyze articles, and make arguments."),
        ("ITOL ASIA", "Yes definitely, since it teaches a fresh, highly constructive approach to problem-solving and team collaboration."),
        ("Nanyang Polytechnic", "Yes, the strategic frameworks shared are highly practical and worth learning for career growth.")]
def logo(nm):
    if not LOGO[nm]:
        return ""
    f, w, h = LOGO[nm]
    return f'<span class="mc-rvlogo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
sec("testimonials", head("What our clients say", two("Real feedback.", "Real impact."))
    + '<ul class="kaf-rv3">' + "".join(f'<li class="kaf-rv mc-rv"><span class="mc-rvq">{I("quote", 22)}</span><blockquote>“{q}”</blockquote>'
                                    f'<p class="mc-rvby">{logo(nm)}'
                                    f'<span><b>{nm}</b><small>Course participant</small></span></p></li>' for nm, q in revs) + "</ul>",
    "klw-sec kaf-sec--cream")
# the organisations' logo strip (trust) removed  (user, All mother pages · Tweaks 2: not in the mock-ups)

# ================================================================ COMPARE (mock-up 07: the leadership compare cards; the hub has no levels, so the
# first row is the course's category).
CATNAME = {k["key"]: k["name"] for k in CATS}
cmp = [("doc", "indigo", "Business Writing", "Reports, emails and proposals are long or unclear",
        "Write clear, concise documents that get read and acted on", "Anyone who writes at work"),
       ("heart", "teal", "Delivering Service Excellence", "Service is uneven or complaints are rising",
        "Set service standards customers notice and remember", "Front-line and customer-facing teams"),
       ("clock", "amber", "Time Management", "Deadlines slip and priorities blur",
        "Plan, prioritise and protect time for the work that matters", "Busy professionals at any level"),
       ("bulb", "coral", "Creative Problem Solving Skills", "The usual fixes no longer work",
        "Generate and test fresh ideas to solve stubborn problems", "Teams facing recurring problems")]
def crow(icon, k, v):
    return f'<span class="klw-ccard__r">{I(icon, 18)}<span><strong>{k}</strong>{v}</span></span>'
def ccard(i, t, c, w, pu, b):
    inner = (f'<span class="klw-ccard__h">{gic(i, t, 22)}<b>{c}</b></span><span class="klw-ccard__b">'
             + crow("layers", "Category", CATNAME[C(c)["cats"][0]]) + crow("target", "When to choose", w) + crow("compass", "Main purpose", pu)
             + crow("users", "Best for", b) + "</span>")
    return "<li>" + ext(C(c)["url"], inner, "klw-ccard") + "</li>"
sec("compare", head("Shortlist with confidence", two("Compare popular", "courses"),
        "See how four of our most requested courses differ, so you can choose the best fit for your goals, your team and your organisation.")
    + '<ul class="klw-ccards">' + "".join(ccard(*c) for c in cmp) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ JOURNEY (mock-up 08: the leadership journey steps + outcomes)
jsteps = [("search", "green", "Assess", "Find the skills your teams need most and where the gaps are."),
          ("user", "amber", "Build", "Strengthen core skills: communication, productivity and professional effectiveness."),
          ("users", "indigo", "Collaborate", "Work better together across teams, functions and with customers."),
          ("gear", "coral", "Apply", "Use the new tools on real work, with practice, feedback and follow-up."),
          ("trend", "teal", "Sustain", "Turn new skills into habits that keep improving after the course.")]
outcomes = ["Clearer, more confident communication across teams", "More consistent service for customers and colleagues",
            "Better planning, prioritising and on-time delivery", "Stronger teamwork and fewer problems passed between teams",
            "Sounder decisions, based on evidence rather than habit", "Skills that keep growing through practice and feedback"]
st = [f'<li class="klw-card"{cv(t)}><span class="mc-jic">{I(i, 26)}<span class="mc-jn">{k + 1}</span></span><span class="mc-jt"><h3>{nm}</h3><p>{d}</p></span></li>'
      for k, (i, t, nm, d) in enumerate(jsteps)]
sec("journey", head("From everyday skills to organisational capability", two("Capability development", "journey"),
        "Our corporate training helps people grow step by step, from strong everyday skills to lasting improvement across the organisation.")
    + f'<div class="klw-journey"><ol class="mc-jsteps">{"".join(st)}</ol><div class="klw-card klw-outc"><h3>{I("target", 24)}Outcomes</h3><ul>'
    + "".join(f'<li><span class="klw-tick">{I("check", 14)}</span>{o}</li>' for o in outcomes) + "</ul></div></div>")

# ================================================================ SKILLS (mock-up 09: the leadership skill cards; tags = the pathways' three groups)
skills = [("msg", "green", "Core skills", "Communication", "Speak, write and present with clarity, and listen so people feel heard."),
          ("clock", "green", "Core skills", "Productivity", "Plan, prioritise and manage time and energy for the work that matters."),
          ("users", "amber", "Team skills", "Collaboration", "Build trust, share information and solve problems together across teams."),
          ("heart", "amber", "Team skills", "Customer focus", "Understand customer needs, handle complaints and serve with consistency."),
          ("bulb", "coral", "Leadership", "Problem solving", "Analyse problems, weigh options and make sound decisions with confidence."),
          ("crown", "coral", "Leadership", "Leading people", "Lead and motivate teams, give feedback and steer change at every level.")]
sec("skills", head("The capabilities behind high-performing teams", two("Skills &", "capabilities"),
        f"Our courses develop the everyday capabilities {DEMONYM} organisations rely on to serve customers, work well together and deliver results.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-cat klw-skill'{cv(t)}>{gic(i, t)}<div>{tag(lv, t)}<h3>{nm}</h3><p>{d}</p></div></li>" for i, t, lv, nm, d in skills) + "</ul>"
    + f'<div class="klw-k2c">{I("chart", 30)}<b>From knowledge to capability</b><span>Practical, hands-on training that helps people apply what they learn at work, for their team and your organisation.</span>'
      f'<a class="klw-btn" href="{CAT}">Explore all {N} courses {I("arrow", 18)}</a></div>', "klw-sec klw-sec--tint")

# ================================================================ INSIGHTS (mock-up 18: the leadership idea cards, no links)
ins = [("gear", "green", "Skills fade without practice", "Learning sticks when people use it at work within days of the course."),
       ("target", "indigo", "Focused beats general", "A practical course on one clear skill does more than a broad overview."),
       ("users", "amber", "Teams learn faster together", "Training a whole team builds a shared language and shared habits."),
       ("crown", "coral", "Managers make it stick", "When managers follow up, new skills become everyday practice."),
       ("pin", "teal", "Context changes application", f"Good practice travels, but how it is applied must reflect {COUNTRY}’s workplaces.")]
sec("insights", head("Corporate training insights", two("Ideas that shape", "our programmes"))
    + '<ul class="klw-g3 mc-g5">' + "".join(f"<li class='klw-card klw-ins'{cv(t)}>{gic(i, t)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in ins) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ IN <COUNTRY> → the flexible-delivery block with the country map
MAP = kb.country_map(os.path.dirname(HERE))
ZONE = D.get("ZONE", ["green", "amber", "indigo", "coral", "teal"])
kways = [("users", "green", "Face-to-face training", f"At your premises or a suitable venue across {COUNTRY}."),
         ("monitor", "indigo", "Online training", "Live, interactive sessions for teams wherever they work."),
         ("clock", "amber", "Flexible duration", "From a one-hour session to a multi-day programme."),
         ("spark", "coral", "Customised programmes", "Industry-relevant examples for your organisation and your teams.")]
lg = "".join(f'<li{cv(ZONE[k])}><span class="kaf-lg__pin">{I("pin", 18)}</span><span><b>{cs[0]}</b><small>Training in {cs[0]} and the {z}</small></span></li>'
             for k, (z, cs) in enumerate(MAP.regions))
sec("local", f'''<div class="kaf-del2"><div class="kaf-del__l">{head("Built for real organisational contexts", two("Corporate training", f"in {COUNTRY}"),
        f"We deliver these courses across {COUNTRY}, including {', '.join(CITIES[:3])} and {CITIES[3] if len(CITIES) > 3 else CITIES[-1]}, in {len(CITIES)} cities in all, onsite or live online, with experienced facilitators who understand your context.")}
<ul class="kaf-ways">{"".join(f"<li class='klw-card kaf-way'{cv(t)}>{gic(i, t)}<span><h3>{a}</h3><p>{b}</p></span></li>" for i, t, a, b in kways)}</ul></div>
<div class="kaf-del__map kaf-del__map--r3"><div class="kaf-mapbox">{MAP.svg()}</div><ul class="kaf-legend kaf-legend--v" aria-label="Map legend">{lg}</ul></div></div>''',
    "klw-sec klw-sec--soft")

# ================================================================ CTA → the range band (photo right)
sec("cta", f'''<div class="kaf-cta__ph" data-img="IMG-02">{pic("IMG-02", "50% 40%")}</div><div class="klw-wrap kaf-cta__in"><p class="klw-hero__eye">Invest in people. Build stronger teams.</p>
<h2>Build a more capable team <span>across your organisation</span></h2>
<p>Equip your people with the skills, confidence and habits to communicate, collaborate, serve customers and lead. Choose from {N} courses, or let us build a programme around your goals.</p>
<div class="klw-hero__ctas">{ask("klw-hbtn klw-hbtn--fill")}<a class="klw-hbtn klw-hbtn--line" href="{CAT}">Browse all {N} courses</a></div></div>''',
    "kaf-cta kaf-range", wrap=False)

# ================================================================ FAQ: exactly 10, two columns of five
QA = [
 ("What is corporate training?", "Corporate training is practical learning for employees, delivered for an organisation, that builds the skills people use at work: communication, customer service, teamwork, problem solving, leadership and more."),
 ("Which courses do you offer?", f"{N} courses in {NC} categories, from career and communication skills to sales, strategy tools and leadership. Use the course list above to browse a category or search for a topic."),
 ("Who is corporate training for?", "Anyone in your organisation: new starters, front-line and support staff, specialists, team leaders and senior managers. Courses can be run for one team or for groups from several departments."),
 ("How do I choose the right course?", f"Start with the problem you want to solve and the people involved. Tell us about them {'in the enquiry form' if FORM_ID is not None else 'on our Contact page'} and we will recommend the courses and format that fit."),
 ("Can you customise a course?", "Yes. Every course can be tailored with examples, scenarios and activities from your industry and organisation, and aligned to your goals."),
 ("Can several courses be combined into one programme?", "Yes. Courses from different categories can be combined into one programme over several sessions, for example communication, teamwork and customer service for a front-line team."),
 ("Is live online training as effective as onsite?", "Live online training is interactive, with facilitated discussion, breakout exercises and practice, and suits teams spread across locations. Onsite training suits teams who can meet in one place; blended programmes combine both."),
 (f"Where and how is training delivered in {COUNTRY}?", f"Onsite at your premises, virtually (live online) or blended. We deliver across {COUNTRY}, including {', '.join(CITIES[:-1])} and {CITIES[-1]}."),
 ("What happens after I send an enquiry?", "We reply within 1 working day with questions or a first recommendation, then send a tailored proposal with the courses, format, duration and a quote for your team."),
 ("How long are the courses, and what affects the cost?", "Formats run from a lunch-time session or half-day workshop to programmes over several days or weeks. The cost depends on the format, the number of participants and how much customisation you need: send us your requirements and we will reply with a tailored quote within 1 working day.")]
assert len(QA) == 10
def faq(k, q, a):
    return (f'<details class="klw-faq" name="mc-faq"><summary><span class="mc-qn">{k:02d}</span><span>{q}</span><span class="mc-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Frequently asked questions", two("Common questions about our", "corporate training courses"))
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>",
    "klw-sec klw-sec--tint mc-faqsec")

# ================================================================ ENQUIRY (the shortcode widget): the leadership page's request-a-proposal block
H = H2
contacts = [("mail", "green", "Email us", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'), ("clock", "teal", "Quick reply", "In less than 1 working day")]
rfacts = [(str(N), "corporate training courses"), (str(NC), "course categories"), ("3", "ways to train: onsite, online, blended")]
panel = "".join(f"<li><span class='klw-gic'{cv(t)}>{I(i, 20)}</span><span><b>{a}</b>{b}</span></li>" for i, t, a, b in contacts)
nxt = [("Send your enquiry", "Your goals, team size and preferred format."), ("We reply within 1 working day", "With questions or a first recommendation."),
       ("Receive a tailored proposal", "Courses, format, duration and a quote for your team."),
       ("Training delivered", f"Onsite, online or blended, anywhere in {COUNTRY}.")]
nxt_ = "".join(f"<li><span class='mc-nn'>{k + 1}</span><span><b>{a}</b>{b}</span></li>" for k, (a, b) in enumerate(nxt))
sec("enquire", f'''<div class="klw-wrap"><div class="kaf-req__grid"><div class="kaf-req__card klw-card"><p class="kw-eye">Request a proposal</p><h2 class="kw-h2">Send us an enquiry</h2>
<p class="kw-sub">Fill in the form and we’ll get back to you in less than 1 working day.</p>
<div class="mc-form">[forminator_form id="{FORM_ID}"]</div><p class="mc-formnote">Your information will only be used to respond to your enquiry.</p></div>
<div class="kaf-req__side kaf-req__panel"><p class="kaf-req__eye">Get a recommendation</p>
<h3>Tell us about <span>your team</span></h3>
<p class="mc-reqp">One short form is all it takes. We’ll reply with the courses, format and duration that fit your people.</p>
<ul class="mc-reqf">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in rfacts)}</ul>
<p class="mc-reqnh">What happens next</p><ol class="mc-next">{nxt_}</ol>
<ul class="mc-reqc">{panel}</ul></div></div></div>''', "kaf-req", wrap=False)

# ---------------------------------------------------------------- order: the leadership mock-ups' 01–21 (All mother pages ·
# Tweaks 2: "we did not follow the template's order of sections"); popular courses take 04 (featured); the enquiry (H2) after the CTA
ORDER = ["hero", "what", "problems", "popular", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="mc-([a-z]+)"', h).group(1)
assert sorted(map(_id, H1)) == sorted(ORDER)
H1.sort(key=lambda h: ORDER.index(_id(h)))


# ================================================================ CSS: the leadership look (kti_mother) + this page's own layer
OWN = r"""
/* ---------------------------------------------------------------- corporate mother page layer (2026-12-03) */
/* the card strip takes the card art icon (popular courses) */
.mc-page .mc-ban svg{width:62px;height:62px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.22))}
/* the catalogue for a few hundred courses: rows from data-rows (JS), numbers per view, a page counter past 9 pages */
.mc-page .kaf-list a{grid-template-columns:40px minmax(0,1fr) 16px}
.mc-page .kaf-n{font-variant-numeric:tabular-nums}
/* a long name never takes a third line (11 rows of 60px at 1440: two names spilled out of their row, 2026-12-03); the full
   name stays in the link text (search, screen readers) and its title */
.mc-page .kaf-list .kaf-t{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;line-clamp:2;overflow:hidden}
.mc-page .kaf-list a>i{width:16px;height:16px;background:@amber2@;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 5l7 7-7 7'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 5l7 7-7 7'/%3E%3C/svg%3E") center/contain no-repeat}
.mc-page .mc-pgtxt{min-width:110px;font-size:14px;font-weight:700;text-align:center;color:@navy@}
.mc-page .kaf-fb[data-cat]{scroll-margin-left:12px}
@container klw (max-width:767px){
 .mc-page .kaf-side{display:flex!important;flex-wrap:nowrap;gap:8px!important;overflow-x:auto;padding:8px!important;scroll-snap-type:x proximity;scrollbar-width:thin}
 .mc-page .kaf-side>li{flex:none;scroll-snap-align:start}
 .mc-page .kaf-side .kaf-fb{width:auto;white-space:nowrap;grid-template-columns:18px auto auto;border:1px solid @line@}
 .mc-page .kaf-side .kaf-fb.is-on{border-color:transparent}
}
/* more ways to train: three cards in one row */
.mc-page #mc-related .klw-rel h3{font-size:17px}
"""
for k, v in V.items():
    OWN = OWN.replace(f"@{k}@", v)
assert "@" not in re.sub(r"@container|@media", "", OWN), "a colour in the layer has no VARS value"

JS = r"""<script>
(function(){
if(window.mcInit)return;window.mcInit=1;
var faqs=document.querySelectorAll('.mc-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
function go(t){var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.mc-page a[href^="#mc-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();if(a.hasAttribute('data-pick'))pick(a.getAttribute('data-pick'));go(t);});
/* the course list: as the leadership page's, with as many rows as data-rows on wide screens (the category list sets the
   height), numbers per view, and a page counter instead of dots past 9 pages (a few hundred courses) */
var list=document.querySelector('.mc-page .kaf-list');if(!list)return;
var ROWS=+list.getAttribute('data-rows')||8;
var items=[].slice.call(list.children),btns=[].slice.call(document.querySelectorAll('.mc-page .kaf-fb')),q=document.querySelector('.mc-page .kaf-q'),
 cnt=document.querySelector('.mc-page .kaf-count'),empty=document.querySelector('.mc-page .kaf-empty'),dots=document.querySelector('.mc-page .mc-dots'),pager=document.querySelector('.mc-page .mc-pager'),
 lp=document.querySelector('.mc-page .kaf-lprev'),ln=document.querySelector('.mc-page .kaf-lnext'),cat='all',shown=0;
/* pages by ceiling and the last page at the scroll end: Math.round dropped a last page under half a page wide
   (2026-12-16) */
function pages(){var w=list.clientWidth;if(!w)return;var max=list.scrollWidth-w,tot=Math.max(1,Math.ceil((list.scrollWidth-6)/(w+10))),cur=max>2&&list.scrollLeft>=max-2?tot:Math.min(tot,Math.round(list.scrollLeft/(w+10))+1);
 if(tot>9){var s=dots.querySelector('.mc-pgtxt');if(!s){dots.innerHTML='<span class="mc-pgtxt"></span>';s=dots.firstChild;}s.textContent='Page '+cur+' of '+tot;}
 else{if(dots.children.length!==tot||dots.querySelector('.mc-pgtxt')){dots.innerHTML='';for(var i=0;i<tot;i++){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Page '+(i+1));b.setAttribute('data-p',i);
  b.addEventListener('click',function(){list.scrollTo({left:+this.getAttribute('data-p')*(list.clientWidth+10),behavior:'smooth'});});dots.appendChild(b);}}
  [].forEach.call(dots.children,function(b,i){var on=i===cur-1;b.classList.toggle('is-on',on);b.setAttribute('aria-current',on?'true':'false');});}
 lp.disabled=cur===1;ln.disabled=cur===tot;pager.classList.toggle('is-one',tot===1);}
function step(d){list.scrollBy({left:d*(list.clientWidth+10),behavior:'smooth'});}
/* phones: every view keeps the row height of the full list (its tallest name), so rows don't change size between
   categories (320px: 57 vs 77px, 2026-12-03) */
var hAll=0,hW=0;
function rows(){var wide=list.closest('.klw').clientWidth>900,r=ROWS;if(wide){list.style.gridTemplateRows='repeat('+ROWS+',minmax(0,1fr))';return;}
 var li=items.filter(function(x){return !x.hidden;})[0],cols=li?Math.max(1,Math.round((list.clientWidth+10)/(li.offsetWidth+10))):1;r=Math.min(8,Math.max(1,Math.ceil(shown/cols)));
 if(cat==='all'&&!(q.value||'').trim()){list.style.gridTemplateRows='repeat('+r+',minmax(57px,1fr))';if(items[0]){hAll=items[0].offsetHeight;hW=list.clientWidth;}}
 list.style.gridTemplateRows='repeat('+r+',minmax('+(hW===list.clientWidth?Math.max(57,hAll):57)+'px,1fr))';}
function apply(){var t=(q.value||'').toLowerCase().trim(),vis=[];items.forEach(function(li){var ok=(cat==='all'||(' '+li.getAttribute('data-cat')+' ').indexOf(' '+cat+' ')!==-1)&&(!t||li.textContent.toLowerCase().indexOf(t)!==-1);li.hidden=!ok;if(ok)vis.push(li);});
 var w=vis.length>99?3:2;vis.forEach(function(li,i){var s=String(i+1);while(s.length<w)s='0'+s;li.querySelector('.kaf-n').textContent=s;});
 shown=vis.length;rows();list.scrollLeft=0;cnt.textContent=shown;empty.hidden=shown!==0;
 btns.forEach(function(b){var on=b.getAttribute('data-cat')===cat,side=b.closest('.kaf-side');b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');
  if(on&&side.scrollWidth>side.clientWidth+4)side.scrollTo({left:b.parentNode.offsetLeft-side.offsetLeft-8,behavior:'smooth'});});pages();}
function pick(c){if(!btns.some(function(b){return b.getAttribute('data-cat')===c;}))return;cat=c;q.value='';apply();}
window.mcPick=pick;
lp.addEventListener('click',function(){step(-1);});ln.addEventListener('click',function(){step(1);});list.addEventListener('scroll',pages);window.addEventListener('resize',function(){rows();pages();});
btns.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');apply();});});
/* search covers every course: typing goes back to All (Stage 2 hand check, 2026-12-03: inside a category it missed the rest) */
function srch(){if((q.value||'').trim()&&cat!=='all')cat='all';apply();}
q.addEventListener('input',srch);q.form.addEventListener('submit',function(e){e.preventDefault();srch();});
document.querySelector('.mc-page .kaf-reset').addEventListener('click',function(){q.value='';cat='all';apply();});
/* the old hub's tab links (#elementor-tab-title-<tab>, in the site footer and on other pages) open their category */
function fromHash(){var m=/^#elementor-tab-(?:title|content)-(\d+)$/.exec(location.hash);if(!m)return;var b=btns.filter(function(x){return x.getAttribute('data-tab')===m[1];})[0];if(!b)return;
 pick(b.getAttribute('data-cat'));var t=document.getElementById('mc-catalogue');setTimeout(function(){go(t);},60);}
window.addEventListener('hashchange',fromHash);
apply();fromHash();
})();
(function(){
if(window.mcDialInit)return;window.mcDialInit=1;
function fit(){document.querySelectorAll('.mc-page .mc-form .iti').forEach(function(it){var dc=it.querySelector('.iti__selected-dial-code');if(!dc)return;var o=it.querySelector('input.mc-dial');if(!o){o=document.createElement('input');o.type='text';o.className='mc-dial';o.readOnly=true;o.tabIndex=-1;o.setAttribute('aria-hidden','true');it.appendChild(o);it.classList.add('mc-dialx');new MutationObserver(fit).observe(dc,{childList:true,characterData:true,subtree:true});}
o.value=dc.textContent.trim();var ir=it.getBoundingClientRect(),r=dc.getBoundingClientRect();o.style.left=(r.left-ir.left)+'px';o.style.width=(r.width+4)+'px';});}
var n=0,iv=setInterval(function(){fit();if(document.querySelector('.mc-page .mc-form input.mc-dial')||++n>60)clearInterval(iv);},250);
window.addEventListener('load',fit);window.addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
})();
</script>"""

# few categories make a short column beside the list: keep its 8 rows tall enough for names of two lines
ROWS = "@container klw (min-width:768px){.mc-page .kaf-side{min-height:580px;align-content:start}}\n"
CSS = M.css + ROWS + OWN + ks.map_css("mc", ZONE, land=M.paint("#E3EFE8"), edge=M.paint("#8FBBA5"), text=V["navy"])
for k in ("green", "amber", "indigo", "coral", "teal"):
    CSS = CSS.replace(f"var(--{k})", M.colour({"green": "#5c7a34", "amber": "#c98a26", "indigo": "#6d4c6e", "coral": "#a8432f", "teal": "#2f7d6d"}[k]).upper())

# ---------------------------------------------------------------- write: Elementor: one HTML widget, or three parts joined by markers with a form; Avada: one Code Block
MARK_SC, MARK_HTML = "<!--kti:el:shortcode-->", "<!--kti:el:html-->"
EL = ks.is_elementor(S)
if not EL:                                                 # Avada: the global footer in-page (shared/rules/core/footer.md)
    CATS_F = [(name, HUB) for name in ks.FOOT_CATEGORIES]  # replace each URL with its page or hub tab (DOMAIN.md)
    CSS += (ks.footer_css("mc", accent=V["green"])
            + f".mc-page .mc-footer{{--bf:Inter,sans-serif;--hf:'Plus Jakarta Sans',Inter,sans-serif;--n:{V['navy']};border-top:1px solid {V['line']}}}\n"
            + ".mc-page .mc-wrap{width:100%;max-width:1240px;margin:0 auto;padding:0 24px}\n@container klw (max-width:767px){.mc-page .mc-wrap{padding:0 16px}}\n")
CSS = km.strip_comments(CSS)
wrapped = lambda parts, attrs="": f'<div class="mc-page klw kaf"{attrs}>\n' + "\n".join(parts) + "\n</div>"
part1 = M.FONTS + f"<style>{CSS.strip()}</style>\n" + wrapped(H1, " data-site-footer")
part2 = wrapped(H2)
part3 = JS
if FORM_ID is None:                                        # no form: one HTML widget, no enquiry section
    H2, part2 = [], ""
    page = f"{part1}\n{part3}\n"
if not EL:                                                 # one Code Block: sections, form and footer in one wrapper
    page = M.FONTS + f"<style>{CSS.strip()}</style>\n" + wrapped(H1 + H2 + [ks.site_footer("mc", S, CATS_F)]) + f"\n{part3}\n"
elif FORM_ID is not None:
    page = f"{part1}\n{MARK_SC}\n{part2}\n{MARK_HTML}\n{part3}\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|\bml-", body), "placeholder, reference text or a leadership id left"
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in part1 + part3 and part2.count("[forminator_form") == (FORM_ID is not None)
assert FORM_ID is not None or "mc-enquire" not in body
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {N} courses in {NC} categories · look from {os.path.relpath(M.source, ROOT)} · "
      f"{len(H1) + len(H2)} sections ({', '.join(map(_id, H1 + H2))})")
ks.open_items(page, LOGO)
