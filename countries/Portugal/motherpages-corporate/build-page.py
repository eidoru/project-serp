#!/usr/bin/env python3
"""Portugal · Corporate mother page ("Corporate Training Courses in Portugal", products/motherpages-corporate).

  python3 -I countries/Portugal/motherpages-corporate/build-page.py [out.html]
  default out: shared/tools/.bridge/out/portugal-motherpages-corporate.html

Stage 2, 2026-12-08. The section map (approved 2026-12-08, user: "Approve, build next") and DESIGN.md:
- the LOOK is the Portugal leadership mother page draft 9267 (user, 2026-12-08: "Just copy the style and look of the
  leadership page draft for Portugal."), section by section, in that page's own parts and classes (its pt- / klw- parts,
  its ml- names as mc-). Nothing of its CSS is copied here: shared/tools/kti_mother.py reads it at build time from
  countries/Portugal/motherpages-leadership/build-page.py (Mother(C, "mc")); the values kti_mother does not read (the
  Style D icon map SD, TONE, INK, the section panels PANEL, the azulejo TILE_SVG, the photo fade MASK, the footer
  categories FCATS, the review logos LOGO) are read from the same file the same way (`lit`), never retyped;
- the WORDS, the catalogue logic and the order: the corporate starter's words, the checklist, the
  live hub 59's facts (280 courses, 14 categories, 42 places, a reply in less than 1 working day, courses contextualised)
  and the leadership draft's wording where a section is the same;
- this page's own layer (OWN) holds only what the leadership draft has no part for: the 280-course directory's extras
  (15 category buttons, 8 rows a page, overlapping categories, numbers per view, "Page n of N" past 9 pages, the categories
  as one scrolling row on phones), the category chips where the leadership page shows level chips, scroll offsets;
- NO form, no enquiry section, no map (as the leadership draft): every enquiry button opens /contact-us/ in a new tab
  (/contact/ redirects to a lunch talk on this site). Elementor: ONE HTML widget (no markers); the global KTI footer in
  the page, the theme's footer hidden on this page; check-page.py --no-form.
"""
import ast, os, re, sys
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_mother as km
import kti_cardart as ca

S = kb.site(HERE)
D = kb.design(HERE)
V = D["VARS"]
ROT = D["ROT"]
M = km.Mother(os.path.dirname(HERE), "mc")
assert M.source.name == "build-page.py" and "Portugal" in str(M.source), M.source


def lit(*names):
    """literal values of the leadership builder that kti_mother does not read (read with ast, nothing of it runs)"""
    out = {}
    for node in ast.parse(M.source.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in names:
            out[node.targets[0].id] = ast.literal_eval(node.value)
    assert set(out) == set(names), set(names) - set(out)
    return out
L = lit("SD", "TONE", "INK", "PANEL", "TILE_SVG", "MASK", "FCATS", "LOGO")
SD, TONE, INK = L["SD"], L["TONE"], L["INK"]
assert all(TONE[k] == v for k, v in D["TONE"].items()), "DESIGN.md → TONE differs from the leadership builder's"

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
LUNCH = S.url("lunch talks hub")
LEAD = kb.Site._first_url(kb._rows(S.parts.get("Leadership Mother Page", ""))["live page url"])
CONTACT = SITE + "/contact-us/"   # every enquiry button: the Contact page, new tab (no form; /contact/ redirects to a lunch talk here)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
CITIES = [re.sub(r"\s*\(.*?\)", "", c).strip() for c in S.field("cities").split("): ", 1)[1].split(",")]
assert len(CITIES) == 42, CITIES
DEMONYM = "Portuguese"
ext = kb.ext
CAT = "#mc-catalogue"


# ---------------------------------------------------------------- the leadership draft's markup helpers (its parts, this page's prefix)
cv = M.cv
def tint(t):
    return ca.mix(TONE[t], "#FFFFFF", 0.88)
def sd(icon, size, g, g2, d, cls="pt-sd"):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[SD.get(icon, icon)](g, g2, d)}</svg>')
def bic(icon, t, size=26):
    """a Style D icon on its tinted tile (the leadership draft's content icon)"""
    return f'<span class="pt-ic" style="--c:var(--{M.TV[t]});--tile:{tint(t)}">{sd(icon, size, INK, TONE[t], tint(t))}</span>'
def dic(icon, size=28, d="#06294A"):
    """a Style D icon on a navy ground: white glyph, gold second tone"""
    return sd(icon, size, "#FFFFFF", "#F2B94B", d, "pt-sd pt-sd--dk")
def I(name, size=22):
    """line icons for arrows, chevrons and small meta glyphs; the two-tone tick (as the leadership draft)"""
    if name == "check":
        return (f'<svg class="pt-tk" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
                '<circle cx="12" cy="12" r="11" fill="currentColor" opacity=".16"/><path d="M7 12.4l3.2 3.2L17.2 9" fill="none" '
                'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return M.I(name, size)
def two(a, b):
    return f'{a} <span class="klw-grad">{b}</span>'
def head(eye, h2, lead=None):
    return f'<div class="klw-head pt-head"><p class="klw-eyebrow">{eye}</p><h2>{h2}</h2>' + (f'<p class="klw-lead">{lead}</p>' if lead else "") + "</div>"
def tag(text, t, up=False):
    return f'<span class="pt-tag{" pt-tag--up" if up else ""}"{cv(t)}>{text}</span>'
def link(href, text, cls, tone=None):
    a = ext(href, text, cls)
    return a.replace("<a ", f"<a{cv(tone)} ", 1) if tone else a
def gband(icon, title, line, text, href):
    """the leadership draft's navy card band"""
    label = f'{text} {I("arrow", 18)}'
    a = f'<a class="klw-gband__btn" href="{href}">{label}</a>' if href.startswith("#") else ext(href, label, "klw-gband__btn")
    return (f'<div class="klw-gband pt-band"><div class="klw-gband__in"><span class="klw-gband__ic">{dic(icon, 48, "#04274A")}</span>'
            f'<span class="klw-gband__t"><b>{title}</b>{line}</span>{a}</div></div>')
def act(title, line, text, href):
    """U39 (Tweaks 1, 2026-12-08: card bands 2-3 sections apart): a band's words and button as a plain centred row, no card"""
    return f'<div class="mc-act"><p><b>{title}</b> {line}</p>{ext(href, text + " " + I("arrow", 18), "pt-btn mc-act__btn")}</div>'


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
# category icons (Style D, shared/icons) and tones (DESIGN.md → ROT, in turn)
CAT_ICON = {"Career Skills": "briefcase", "Communication Skills": "chat", "Conflict Resolution & Mediation": "scales",
            "Customer Service": "headset", "Facilitation, Teaching & Learning": "lectern", "Leadership": "crown",
            "Mentoring & Coaching": "plant", "Marketing": "megaphone", "Organisational Skills": "org-chart",
            "Personal Development": "mindset", "Problem Solving & Decision Making": "puzzle", "Sales": "price-tag",
            "Strategy Tools": "compass", "Teamwork & Collaboration": "people"}
SHORT = {"Career Skills": "Career skills", "Communication Skills": "Communication", "Conflict Resolution & Mediation": "Conflict resolution",
         "Customer Service": "Customer service", "Facilitation, Teaching & Learning": "Facilitation", "Leadership": "Leadership",
         "Mentoring & Coaching": "Coaching", "Marketing": "Marketing", "Organisational Skills": "Organisational",
         "Personal Development": "Personal development", "Problem Solving & Decision Making": "Problem solving", "Sales": "Sales",
         "Strategy Tools": "Strategy", "Teamwork & Collaboration": "Teamwork"}
for k, cat in enumerate(CATS):
    cat["icon"], cat["tone"] = CAT_ICON[cat["name"]], ROT[k % len(ROT)]
CK = {k["key"]: k for k in CATS}
def cat_of(c):
    return CK[C(c)["cats"][0]]
def chip(text, t):
    """a category chip in the shape of the leadership draft's level chip"""
    return f'<span class="pt-lv mc-cat"{cv(t)}>{text}</span>'
def catchip(c, short=True):
    k = cat_of(c)
    return chip(SHORT[k["name"]] if short else k["name"], k["tone"])

# ---------------------------------------------------------------- photos (stand-ins: section-map.md → Photos; DOMAIN.md → Stand-in images)
PHOTOS = {"IMG-01": ("2026/11/lisbon_waterfront_business_meeting.webp", 6642, 1672, 941),                 # §1 hero
          "IMG-02": ("2026/11/porto_riverside_panorama_with_dom_luis_i_bridge.webp", 6644, 1672, 941),    # §11 Portugal context
          "BG-01": ("2026/11/porto_riverside_executive_meeting.webp", 6643, 1672, 941)}                   # §21 CTA, right
LOGO = L["LOGO"]   # §16: the knowlesti.sg reviewers' logos, as the leadership draft shows them


def pic(slot, pos="center", hero=False, cls="klw-img"):
    """A photo slot (a 1×1 GIF on phones, so it is not downloaded there). Stand-in: data-standin."""
    src, mid, w, h = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


H1 = []
def sec(sid, body, cls="klw-sec", wrap=True):
    H1.append(f'<section id="mc-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ §1 HERO: the leadership draft's navy hero (copy left, photo right fading into the navy, 4 glass tiles) · photo focus 80% 40% (Tweaks 1: the people further left)
htiles = [("book", f"{N}", "courses"), ("layers", f"{NC}", "categories"), ("monitor", "3 formats", "Onsite / Virtual / Blended"), ("users", "Customised to", "your organisation")]
sec("hero", f'''<div class="pt-hero__ph" data-img="IMG-01">{pic("IMG-01", "80% 40%", hero=True)}</div>
<div class="klw-wrap pt-hero__in"><div class="pt-hero__copy">
<p class="klw-eyebrow">Corporate training for {DEMONYM} organisations</p>
<h1 id="mc-h1"><span class="mc-l">Corporate Training</span> <span class="mc-l">Courses <span>in {COUNTRY}</span></span></h1>
<p class="pt-hero__sub">Build skilled teams. Drive real business results.</p>
<p class="pt-hero__p">Practical corporate training for every level of your organisation, from communication and customer service to leadership, sales and strategy. Explore {N} courses in {NC} categories, available both online and face to face across {COUNTRY}.</p>
<div class="pt-btns"><a class="pt-btn pt-btn--fill" href="{CAT}">Browse all {N} courses</a>{ext(CONTACT, "Help me choose a course", "pt-btn pt-btn--light")}</div></div>
<ul class="pt-htiles">{"".join(f'<li>{dic(i, 44, "#0A2B4A")}<span><b>{a}</b><small>{b}</small></span></li>' for i, a, b in htiles)}</ul></div>''',
    "klw-sec pt-hero", wrap=False)

# ================================================================ §2 WHAT IS: copy left · 2 × 2 compact capability cards · the 6 facts as a 3 × 2 strip · the course-count link
caps = [("user", "coral", "Build core skills", "Communication, writing, productivity and everyday effectiveness."),
        ("users", "sky", "Work together", "Teamwork, collaboration and handling conflict constructively."),
        ("headset", "olive", "Serve customers", "Service, sales and marketing skills that win and keep customers."),
        ("spark", "gold", "Lead and improve", "Leadership, strategy and projects that improve how work gets done.")]
capA = ('<ul class="pt-capa">' + "".join(f'<li class="klw-card"{cv(t)}>{bic(i, t, 36)}<span><small>{k + 1:02d}</small><h3>{a}</h3><p>{d}</p></span></li>'
                                        for k, (i, t, a, d) in enumerate(caps)) + "</ul>")
facts = [("target", "coral", "Best for", "Every team, from new starters and specialists to team leaders and managers."),
         ("flag", "gold", "Common goals", "Skilled people, better service, stronger teamwork and higher performance."),
         ("users", "teal", "Who attends", "Front-line staff, specialists, team leaders and managers across functions."),
         ("cal", "sky", "Typical duration", "Half a day to 5 days, with flexible options to fit your schedule."),
         ("monitor", "teal", "Delivery options", f"Onsite in {COUNTRY}, virtual (live online) or blended."),
         ("sliders", "navy", "Customisation", "Tailored to your organisation’s goals, industry and team’s needs.")]
sec("what", f'''<div class="pt-what"><div class="pt-what__txt">{head("Build capability, not just knowledge", two("What is corporate training", "for organisations?"))}
<p class="pt-what__p1">Corporate training develops the skills your people use every day: how they communicate, serve customers, work in teams, solve problems and lead.</p>
<p>At Knowles Training Institute, our corporate training courses in {COUNTRY} are practical and interactive, built around real workplace situations, and every course can be contextualised to meet your organisation’s training needs.</p></div>
<div class="pt-capsx">{capA}</div></div>
<ul class="pt-facts klw-card">{"".join(f'<li{cv(t)}>{bic(i, t, 32)}<span><b>{a}</b>{b}</span></li>' for i, t, a, b in facts)}</ul>
<p class="pt-avail"><a href="{CAT}">{sd("layers", 28, INK, TONE["coral"], "#FFFFFF")}<span>Explore our {N} corporate training courses in {COUNTRY} across {NC} categories</span>{I("arrow", 18)}</a></p>''')

# ================================================================ §3 PROBLEMS: 6 cards (icon · tag · problem · line · a real course) + card band
probs = [("msg", "sky", "Communication", "Our emails and reports are long, and nobody acts on them.", "Write clear, concise messages that get read, understood and acted on.", "Writing Effective Emails"),
         ("headset", "coral", "Customer service", "Complaints are rising and front-line staff don’t know how to respond.", "Give front-line teams the words and the calm to turn complaints around.", "Handling Difficult Customers"),
         ("users", "olive", "Teamwork", "Teams work in silos and pass problems between departments.", "Improve how teams share information, plan together and solve problems.", "Teamwork Communication"),
         ("clock", "gold", "Productivity", "Everyone is busy, yet deadlines still slip and priorities blur.", "Build habits for planning, prioritising and finishing what matters.", "Personal Productivity"),
         ("scales", "teal", "Conflict", "Tension between colleagues is draining the team’s energy.", "Handle disagreement early, fairly and constructively, before it escalates.", "Dealing with Workplace Conflict"),
         ("crown", "sky", "New managers", "Strong performers were promoted but have never managed people.", "Build the confidence to delegate, give feedback and lead a team.", "Learning to Lead")]
def prob(i, t, g, p, l, c):
    return (f'<li class="klw-card pt-prob"{cv(t)}>{bic(i, t, 34)}{tag(g, t, up=True)}<h3>{p}</h3><p>{l}</p>'
            + ext(C(c)["url"], f'View {c} course {I("arrow", 16)}', "pt-go pt-prob__go") + "</li>")
sec("problems", head("Start with the problem", two("What are you trying to improve", "in your team?"))
    + '<ul class="pt-g3 pt-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("signpost", "Not sure which course is right?", f"Tell us about your goals, team and challenges, and we’ll recommend the best corporate training courses for your organisation in {COUNTRY}.", "Get a recommendation", CONTACT))

# ================================================================ §4 FEATURED: 6 cards (icon · tag · course · line; audience | category; View course)
feat = [("doc", "sky", "Business writing", "Business Writing", "Clear, concise writing that gets read and acted on, from emails to reports.", "All staff"),
        ("headset", "coral", "Service excellence", "Delivering Service Excellence", "Service standards customers notice, remember and come back for.", "Front-line teams"),
        ("clock", "olive", "Productivity", "Time Management", "Plan, prioritise and protect time for the work that matters most.", "All staff"),
        ("kanban", "teal", "Projects", "Project Management Skills", "Plan, run and deliver projects on time, on budget and to scope.", "Project teams"),
        ("users", "gold", "Teamwork", "Team Building", "Build trust and stronger working relationships across the team.", "Whole teams"),
        ("chart", "sky", "Sales", "Sales Skills", "Prospect, present and close with a clear, repeatable sales process.", "Sales teams")]
FC2 = {"Business Writing": ("Business", "Writing"), "Delivering Service Excellence": ("Delivering Service", "Excellence"),   # Tweaks 1: every title on two lines
       "Time Management": ("Time", "Management"), "Project Management Skills": ("Project Management", "Skills"),
       "Team Building": ("Team", "Building"), "Sales Skills": ("Sales", "Skills")}
def fcard(i, t, g, c, l, a):
    t2 = "".join(f'<span class="mc-fl">{x}</span>' for x in FC2[c])
    inner = (f'{bic(i, t, 40)}{tag(g, t)}<b class="pt-fc__t">{t2}</b><small class="pt-fc__l">{l}</small>'
             f'<span class="pt-fc__m"><span>{I("users", 17)}{a}</span><span>{I("layers", 17)}{SHORT[cat_of(c)["name"]]}</span></span>'
             f'<span class="pt-go pt-fc__go">View course {I("arrow", 16)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card pt-fc", t) + "</li>"
sec("featured", head("Popular with organisations", two("Popular corporate", "training courses"))
    + '<ul class="pt-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ §5 CATALOGUE: the leadership draft's directory (search · the category list left · numbered
# 2-column cards as tall as the list · count and pager under it), scaled to 14 categories and 280 courses (DESIGN.md → The course directory)
side = (f'<li><button type="button" class="pt-dir__a is-on" data-cat="all" aria-pressed="true">{bic("layers", "navy", 26)}<span>All courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="pt-dir__a" data-cat="{k["key"]}" data-tab="{k["tab"]}" aria-pressed="false"{cv(k["tone"])}>'
                  f'{bic(k["icon"], k["tone"], 26)}<span>{k["name"]}</span><b>{len(k["courses"])}</b></button></li>' for k in CATS))
crows = []
for c in sorted(BY_URL.values(), key=lambda c: c["name"].lower()):
    k0 = CK[c["cats"][0]]
    inner = (f'<span class="pt-dir__n"></span><span class="pt-dir__b"><span class="pt-dir__m"><small>{k0["name"]}</small></span><b>{c["name"]}</b></span>'
             f'<span class="pt-dir__go">{I("arrow", 16)}</span>')
    crows.append(f'<li data-cat="{" ".join(c["cats"])}" data-cn="{"|".join(CK[x]["name"] for x in c["cats"])}"{cv(k0["tone"])}>'
                 + ext(c["url"], inner, "pt-dir__c pt-dir__c--a").replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
sec("catalogue", head("Our complete course list", two(f"Browse all {N}", "corporate training courses"),
                      f"Every corporate training course we run in {COUNTRY}, A to Z, in {NC} categories. Choose a category or search by name, then open a course for its outline and delivery options.")
    + f'''<div class="pt-dir mc-dir"><div class="pt-dir__bar"><form class="pt-dir__s" role="search"><label class="pt-sr" for="mc-q">Search the {N} corporate training courses</label>{I("search", 20)}<input id="mc-q" class="pt-dir__q" type="search" placeholder="Search {N} courses…" autocomplete="off"></form></div>
<div class="pt-dir__body"><ul class="pt-dir__areas" aria-label="Course categories">{side}</ul>
<ol class="pt-dir__list" aria-label="Corporate training courses">{"".join(crows)}</ol>
<p class="pt-dir__empty" hidden>No course matches. <button type="button" class="pt-dir__reset">Show all {N} courses</button></p>
<div class="pt-dir__ft"><p class="pt-dir__st" aria-live="polite">Showing <b class="pt-dir__cnt">{N}</b> of {N} courses</p>
<nav class="pt-dir__pg" aria-label="Pages of courses"><button type="button" class="pt-dir__prev" aria-label="Previous page">{I("chevl", 18)}</button><span class="pt-dir__pp"></span><button type="button" class="pt-dir__next" aria-label="Next page">{I("chevr", 18)}</button></nav></div></div></div>''')

# ================================================================ §6 PATHWAYS: 3 tinted columns (icon · title · line · pill · 3 numbered real courses), category chips (no levels on this hub) + card band (Tweaks 1)
paths = [("user", "sky", "f", "Every employee", "The everyday skills that make work clearer, faster and more professional.", "Core skills",
          ["Active Listening", "Business Etiquette", "Goal Setting Skills"]),
         ("users", "olive", "i", "Teams & front-line staff", "Work better together and serve customers well, in the office, on the floor or online.", "Team skills",
          ["Team Building", "Resolving Team Conflict", "Delivering Service Excellence"]),
         ("crown", "coral", "a", "Managers & leaders", "Lead people, manage performance and steer change across the organisation.", "Leadership",
          ["Transforming a Manager to Leader", "Performance Management", "Leading Effective Change"])]
def path(i, t, k_, nm, d, pill, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="pt-num">{n + 1}</span><span class="pt-pc">{c}</span>{catchip(c)}') + "</li>" for n, c in enumerate(cs))
    return (f'<li class="klw-card pt-path pt-path--{k_}"{cv(t)}><div class="pt-path__top">{bic(i, t, 40)}<h3>{nm}</h3></div><p class="pt-path__d">{d}</p>'
            f'<p class="pt-path__lv">{chip(pill, t)}</p><ol>{ol}</ol></li>')
sec("pathways", head("Training for every role", two("Who it’s for and", "where to start"),
                     "From new starters to senior managers, every group has a clear place to begin. Leaders and managers also have their own page: "
                     + ext(LEAD, f"Leadership Training Courses in {COUNTRY}", "mc-inl") + ".")
    + '<ul class="pt-g3 pt-paths">' + "".join(path(*p) for p in paths) + "</ul>"
    + gband("msgs", "Training for every team.", "Tell us which teams you want to develop, and we’ll show how the training applies to their work.", "Discuss your use cases", CONTACT))

# ================================================================ §7 COMPARE: the leadership draft's table, a navy head row (icon + course), category chips in row 1; phones: 4 stacked cards
cmp = [("doc", "Business Writing", "When reports, emails and proposals are long or unclear.", "Write clear, concise documents that get read and acted on.", "Anyone who writes at work, from new starters to managers."),
       ("headset", "Delivering Service Excellence", "When service is uneven or complaints are rising.", "Set service standards customers notice and remember.", "Front-line and customer-facing teams."),
       ("clock", "Time Management", "When deadlines slip and priorities blur.", "Plan, prioritise and protect time for the work that matters.", "Busy professionals at any level."),
       ("bulb", "Creative Problem Solving Skills", "When the usual fixes no longer work.", "Generate and test fresh ideas to solve stubborn problems.", "Teams facing recurring problems.")]
RQ = ["When to choose", "Main purpose", "Best for"]
thead = '<tr><th scope="col">Aspect</th>' + "".join(f'<th scope="col">' + ext(C(c)["url"], f'{dic(i, 32, "#0B3459")}<span>{c}</span>') + "</th>" for i, c, *_ in cmp) + "</tr>"
tbody = ('<tr><th scope="row">Category</th>' + "".join(f"<td>{catchip(c)}</td>" for _, c, *_ in cmp) + "</tr>"
         + "".join(f'<tr><th scope="row">{q}</th>' + "".join(f"<td>{row[2 + k]}</td>" for row in cmp) + "</tr>" for k, q in enumerate(RQ)))
ccards = "".join("<li>" + ext(C(c)["url"], f'<span class="pt-ccard__h">{dic(i, 30, "#0B3459")}<b>{c}</b></span><span class="pt-ccard__b"><span><small>Category</small>{catchip(c)}</span>'
                              + "".join(f"<span><small>{q}</small>{v}</span>" for q, v in zip(RQ, (w, pu, b))) + "</span>", "klw-card pt-ccard") + "</li>"
                 for i, c, w, pu, b in cmp)
sec("compare", head("Shortlist with confidence", two("Compare popular", "courses"),
                    "See how four of our most requested courses differ, so you can choose the best fit for your goals and your team.")
    + f'<div class="pt-cmp klw-card"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="pt-ccards">{ccards}</ul>')

# ================================================================ §8 JOURNEY: 5 steps on the coloured line through numbered circles (blue → coral) + the Outcomes card
steps = [("binoc", "sky", "Assess", "Find the skills your teams need most and where the gaps are."),
         ("user", "teal", "Build", "Strengthen core skills: communication, productivity and professional effectiveness."),
         ("users", "olive", "Collaborate", "Work better together across teams, functions and with customers."),
         ("tools", "gold", "Apply", "Use the new tools on real work, with practice, feedback and follow-up."),
         ("chart", "coral", "Sustain", "Turn new skills into habits that keep improving after the course.")]
outcomes = ["Clearer, more confident communication across teams", "More consistent service for customers and colleagues",
            "Better planning, prioritising and on-time delivery", "Stronger teamwork and fewer problems passed between teams",
            "Sounder decisions, based on evidence rather than habit", "Skills that keep growing through practice and feedback"]
st = "".join(f'<li class="klw-card pt-jy"{cv(t)}><span class="pt-jy__n">{k + 1}</span>{bic(i, t, 34)}<h3>{nm}</h3><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(steps))
sec("journey", head("From everyday skills to organisational capability", two("Capability development", "journey"))
    + f'<div class="pt-journey"><ol class="pt-jys">{st}</ol><div class="klw-card pt-outc"><div class="pt-outc__h">{bic("target", "coral", 30)}<span><h3>Outcomes</h3><p class="pt-outc__p">What the training aims for</p></span></div><ul>'
    + "".join(f'<li>{I("check", 20)}<span>{o}</span></li>' for o in outcomes) + "</ul></div></div>")

# ================================================================ §9 SKILLS: 6 tall cards (icon · title · line · category chip) + card band
skills = [("msg", "sky", "Core skills", "Communication", "Speak, write and present with clarity, and listen so people feel heard."),
          ("clock", "teal", "Core skills", "Productivity", "Plan, prioritise and manage time and energy for the work that matters."),
          ("users", "olive", "Team skills", "Collaboration", "Build trust, share information and solve problems together across teams."),
          ("headset", "gold", "Team skills", "Customer focus", "Understand customer needs, handle complaints and serve with consistency."),
          ("bulb", "coral", "Leadership", "Problem solving", "Analyse problems, weigh options and make sound decisions with confidence."),
          ("crown", "sky", "Leadership", "Leading people", "Lead and motivate teams, give feedback and steer change at every level.")]
sec("skills", head("The capabilities behind high-performing teams", two("Skills and capabilities", "developed"))
    + '<ul class="pt-skills">' + "".join(f'<li class="klw-card pt-skill"{cv(t)}>{bic(i, t, 40)}<h3>{nm}</h3><p>{d}</p>{chip(lv, t)}</li>' for i, t, lv, nm, d in skills) + "</ul>"
    + gband("book", "From knowledge to capability.", f"Build practical skills, apply them in real work, and strengthen performance across your teams in {COUNTRY}.",
            "Explore all courses", CAT))

# ================================================================ §10 APPLICATIONS: 6 function cards (tinted header, four numbered uses, two lines each) (its card band moved to §6, Tweaks 1: U39)
apps = [("gears", "sky", "Operations", ["Run meetings, processes and handovers that work smoothly from one shift to the next", "Solve recurring operational problems with structured, practical tools",
                                         "Improve productivity, quality and consistency across teams and sites", "Write clear procedures, reports and instructions people can follow"]),
        ("megaphone", "teal", "Sales & marketing", ["Build a repeatable sales process from the first call to the signed deal", "Negotiate and close with confidence, protecting margin and relationships",
                                                    "Plan campaigns, build the brand and market effectively online", "Present and persuade clearly to clients, partners and colleagues"]),
        ("headset", "coral", "Customer service", ["Deliver consistent service standards across every team and channel", "Handle complaints and difficult customers calmly and constructively",
                                                  "Listen and respond with empathy, so customers feel understood", "Build loyalty and repeat business through every interaction"]),
        ("heart", "olive", "HR & people", ["Onboard and develop new staff so they become productive faster", "Manage performance and feedback conversations with fairness and clarity",
                                           "Build inclusive, respectful workplaces where people do their best work", "Train in-house trainers and mentors to pass skills on across the business"]),
        ("kanban", "gold", "Project teams", ["Plan and deliver projects on time, on budget and to the agreed scope", "Collaborate across functions and keep every stakeholder informed",
                                             "Manage risks, issues and changes before they derail the project", "Keep project teams aligned, motivated and productive to the end"]),
        ("crown", "sky", "Management", ["Lead and motivate teams through busy periods, growth and change", "Coach and give feedback that improves performance and builds confidence",
                                        "Make sound decisions based on evidence, options and clear priorities", "Turn strategy into clear goals and plans your teams can act on"])]
appA = ('<ul class="pt-g3 pt-appa">' + "".join(f'<li class="klw-card"{cv(t)}><div class="pt-appa__h">{bic(i, t, 44)}<span><small>Training for</small><h3>{nm}</h3></span></div><ol>'
                                              + "".join(f'<li><span class="pt-appa__n">{k + 1:02d}</span><span>{x}</span></li>' for k, x in enumerate(bs)) + "</ol></li>"
                                              for i, t, nm, bs in apps) + "</ul>")
sec("applications", head("Training where work actually happens", two("Workplace", "applications"), "See how corporate training creates real impact across different teams and functions in your organisation.")
    + appA)

# ================================================================ §11 PORTUGAL CONTEXT: the photo with the places on it left · 4 cards + 2 fact tiles right (the leadership draft's option B); no map
local = [("factory", "olive", "Industry-relevant examples", "Scenarios drawn from Portuguese workplaces and business contexts."),
         ("users", "teal", "Working across cultures", "Build the skills to work well in diverse and multicultural teams."),
         ("network", "teal", "Experienced facilitators", "Facilitators who understand the Portuguese business context."),
         ("pin", "gold", "Regional reach", f"Training in Lisbon, Porto and across {COUNTRY}, onsite or live online.")]
ltiles = [("sky", str(N), "corporate training courses"), ("olive", str(len(CITIES)), f"places across {COUNTRY}")]
PLACES = ["Lisbon", "Porto", "Braga", "Coimbra", "Funchal", "Faro", "Aveiro", "Setúbal", "Évora", "Ponta Delgada"]   # as the leadership draft
assert all(x in CITIES for x in PLACES), [x for x in PLACES if x not in CITIES]
lcards = "".join(f'<li class="klw-card pt-lc"{cv(t)}>{bic(i, t, 40)}<h3>{a}</h3><p>{b}</p></li>' for i, t, a, b in local)
lt = "".join(f'<li{cv(t)}><b>{a}</b><span>{b}</span></li>' for t, a, b in ltiles)
pl = "".join(f"<li>{x}</li>" for x in PLACES) + f'<li class="pt-places__more">+ {len(CITIES) - len(PLACES)} more places</li>'
sec("local", head("Built for real organisational contexts", two("Corporate training in the", f"{COUNTRY} context"),
                  f"Practical, relevant corporate training, designed for organisations and teams operating in {COUNTRY}.")
    + f'<div class="pt-locb"><div class="pt-locb__ph" data-img="IMG-02">{pic("IMG-02", "50% 55%")}<div class="pt-locb__pl">{dic("pin", 34, "#0A2B4A")}<b>Onsite across {COUNTRY}</b><ul>{pl}</ul></div></div>'
      f'<div class="pt-locb__r"><ul class="pt-locb__cards">{lcards}</ul><ul class="pt-locb__tiles">{lt}</ul></div></div>')

# ================================================================ §12 DELIVERY: the timeline of 5 numbered stops + "What you can expect" in the navy panel (6 points, two lines each)
dsteps = [("binoc", "sky", "Understand", "We learn about your organisation’s goals, challenges and team needs."),
          ("doc", "teal", "Contextualise", "We tailor the content to your industry and real workplace scenarios."),
          ("book", "gold", "Learn", "Participants gain new knowledge, tools and frameworks from experienced facilitators."),
          ("tools", "teal", "Practise", "Discussions, exercises and role plays to use what they learn in a safe setting."),
          ("target", "olive", "Apply", "Participants create action plans to use their new skills back at work.")]
expect = ["Practical, business-focused learning built around real workplace situations", "Interactive sessions with discussion, group work and hands-on practice",
          "Real examples, tools and templates your team can use straight away at work", "A clear action plan to apply, sustain and build on what you learn",
          f"Online or face to face, onsite at your premises across {COUNTRY}", "A reply within 1 working day, with recommendations for your team"]
xt = "".join(f"<li>{I('check', 22)}<span>{x}</span></li>" for x in expect)
sec("delivery", head("A practical learning experience", two("How this training is", "delivered"),
                     "Expert facilitation, real-world examples and interactive learning, so participants gain practical skills they can apply immediately.")
    + '<ol class="pt-dla">' + "".join(f'<li{cv(t)}><span class="pt-dla__n">{k + 1}</span><div class="klw-card pt-dla__c">{bic(i, t, 40)}<h3>{nm}</h3><p>{d}</p></div></li>'
                                      for k, (i, t, nm, d) in enumerate(dsteps)) + "</ol>"
    + f'<div class="pt-dlx"><div class="pt-dlx__h">{dic("doc", 56, "#05284A")}<h3>What you can expect</h3></div><ul>{xt}</ul></div>')

# ================================================================ §13 FORMATS: the leadership draft's table (navy head row with icons), delivery chips; no prices + card band
fmts = [("coffee", "gold", "Lunch and learn", "30–60 minutes", "Busy teams, awareness and quick, focused learning.", "ov", ["High impact, low time commitment.", "Minimal disruption to the working day."]),
        ("clock", "gold", "Half-day", "3–4 hours", "One focused skill with practical tools.", "ovb", ["Focused, practical and interactive.", "Easy to schedule around core work."]),
        ("cal", "gold", "1-day", "6–7 hours", "Core skills and team development.", "ovb", ["Deeper understanding and practice.", "Visible, real-world application."]),
        ("cal", "gold", "2-day", "2 × 6–7 hours", "In-depth learning, practice and action planning.", "ovb", ["More time for practice and feedback.", "Stronger, more lasting impact."]),
        ("layers", "gold", "Multi-session", "3–6 sessions<small>over weeks</small>", "Ongoing development and several courses combined.", "vb", ["Build, apply and reinforce learning.", "Drives meaningful, lasting change."]),
        ("sliders", "gold", "Custom programme", "Flexible<small>e.g. 1 day to multi-phase</small>", "Unique organisational needs and priorities.", "ovb", ["Fully aligned to your context and goals.", "Maximum relevance and business impact."])]
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
fh = [("cal", "Programme format"), ("clock", "Duration"), ("users", "Best for"), ("monitor", "Delivery options"), ("star", "Key benefits")]
def frow(i, t, nm, du, bf, dl, kbs):
    chips = "".join(f'<span class="pt-chip pt-chip--{x}">{DEL[x]}</span>' for x in dl)
    return (f'<tr><th scope="row"><span class="pt-fmt">{bic(i, t, 24)}{nm}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips}</td><td data-l="Key benefits"><ul>' + "".join(f"<li>{I('check', 16)}<span>{x}</span></li>" for x in kbs) + "</ul></td></tr>")
sec("formats", head("Match the format to the outcome", two("Programme formats", "and duration"),
                    f"Choose a format that fits your goals, timeline and team availability in {COUNTRY}. Every programme can be tailored to your context.")
    + '<div class="klw-cmp klw-fmt pt-fmtt"><table><thead><tr>' + "".join(f'<th scope="col"><span>{dic(i, 26, "#0B3459")}{x}</span></th>' for i, x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("signpost", "Help me choose the right format.", "Tell us about your goals, audience and timeline, and we’ll recommend the best format for your team.", "Help me choose a format", CONTACT))

# ================================================================ §14 STANDARD VS CUSTOMISED: 2 panels (pale blue · pale cream) + the five ways as the stepper, the coral button under
std = ["Research-based content and proven frameworks.", "A structured learning journey and facilitation approach.", "Interactive, practical, adult-learning methods.",
       "High-quality learning materials, tools and templates.", "A focus on real-world application and clear outcomes."]
cus = ["Case studies and examples relevant to your industry.", f"Scenarios, role plays and discussions from your {COUNTRY} context.", "Language, terminology and organisational policies.",
       "Focus areas aligned to your strategic goals.", "Links to your current initiatives and challenges."]
ways = [("target", "coral", "Contextualise", "Examples and scenarios from your industry and workplace."),
        ("user", "sky", "Personalise", "Matched to your participants’ roles, experience and needs."),
        ("pin", "olive", "Localise", f"Set in the {COUNTRY} business context and culture."),
        ("share", "gold", "Align", "Linked to your organisation’s goals and priorities."),
        ("chart", "teal", "Measure", "Clear objectives agreed up front and reviewed afterwards.")]
def stdbox(title, icon, t, k, items):
    return (f'<div class="klw-card pt-std__box pt-std__box--{k}"{cv(t)}><div class="pt-std__h">{bic(icon, t, 40)}<h3>{title}</h3></div><ul>'
            + "".join(f"<li>{I('check', 20)}<span>{x}</span></li>" for x in items) + "</ul></div>")
sec("custom", head("Consistency where it matters", two("Standard vs", "customised"),
                   "Proven frameworks, with the flexibility to tailor content, examples and activities to your organisation’s context, industry and goals.")
    + f'<div class="pt-std">{stdbox("What stays standard", "layers", "sky", "s", std)}{stdbox("What we customise", "sliders", "olive", "c", cus)}</div>'
    + ('<div class="pt-wb klw-card"><p class="pt-wb__t">How we tailor every course</p><ol class="pt-wb__l">'
       + "".join(f'<li{cv(t)}><span class="pt-wb__c">{dic(i, 30, "#05284A")}<i>{k + 1}</i></span><h4>{nm}</h4><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(ways))
       + f'</ol><p class="pt-wb__b">{ext(CUSTOM, "Discuss customised training " + I("arrow", 18), "klw-gband__btn pt-wb__btn")}</p></div>'))

# ================================================================ §15 FACILITATORS: 6 cards 3 × 2 (icon left · title · line) + the band's words as a plain row (U39, Tweaks 1)
crit = [("cap", "sky", "Subject expertise", "Deep knowledge of the course topic, its models and good practice."),
        ("briefcase", "olive", "Workplace experience", "Real-world experience of the work your people do every day."),
        ("msgs", "coral", "Skilled at creating impact", "Engaging, inclusive and practical facilitation, onsite or online."),
        ("users", "gold", "Business context", "Experienced facilitators who understand the Portuguese business context."),
        ("layers", "teal", "Audience fit", "Matched to your team’s level, function, sector and learning needs."),
        ("sprout", "olive", "A collaborative partner", "Working with you on relevance, engagement and lasting results.")]
sec("facilitators", head("The right expertise for the requirement", two("Expert", "facilitators"),
                         "We match your programme with experienced facilitators who bring the right blend of subject expertise, workplace experience and industry knowledge.")
    + '<ul class="pt-g3 pt-facs">' + "".join(f"<li class='klw-card pt-fac'{cv(t)}>{bic(i, t, 38)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in crit) + "</ul>"
    + act("We match the right facilitators to your goals.", "Tell us about your team and objectives, and we’ll recommend the best facilitators for your programme.", "Find the right facilitator", CONTACT))

# ================================================================ §16 TESTIMONIALS: the leadership draft's 3 real knowlesti.sg reviews, word for word
revs = [("sky", "Singapore Institute of Management", "Good if can also tailor to the level of participants in the workshop (similar to how it was conducted today). The trainer is very flexible!"),
        ("olive", "Global PSA", "It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills."),
        ("coral", "FrieslandCampina Development Centre AMEA Pte Ltd", "I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.")]
def rev(t, nm, q):
    f, _, w, h = LOGO[nm]
    return (f'<li class="klw-card pt-rv"{cv(t)}><span class="pt-rv__q" aria-hidden="true">“</span><blockquote>{q}</blockquote>'
            f'<p class="pt-rv__by"><span class="pt-rv__logo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
            f'<span><b>{nm}</b><small>Course participant</small></span></p></li>')
sec("testimonials", head("What our clients say", two("Client", "testimonials"), "Real feedback from organisations that have trained with Knowles Training Institute.")
    + '<ul class="pt-g3 pt-rvs">' + "".join(rev(*r) for r in revs) + "</ul>"
    + f'<p class="pt-more">{ext(REVIEWS, "Read all reviews " + I("arrow", 18), "pt-go")}</p>')

# ================================================================ §17 TRAINING IN PRACTICE: 3 example programmes, a Style D banner head each (no results claimed) + card band (Tweaks 1)
prac = [("factory", "Manufacturing: joining up production teams",
         "Production, quality and logistics teams work in silos, so the same problems pass between them.",
         "Supervisors and team members from each function, trained together in mixed groups.",
         "A teamwork and problem-solving programme with structured tools for joint decisions.",
         "Mixed teams work on real cross-functional problems and agree how they hand work over."),
        ("coins", "Financial services: clearer reports and emails",
         "Long reports and unclear emails slow approvals and create rework between departments.",
         "Analysts, team leaders and managers who write for clients and internal decision-makers.",
         "Business writing and report writing workshops built on the organisation’s own documents.",
         "Participants rewrite live documents and use shared templates for reports and emails."),
        ("headset", "Tourism & hospitality: one service standard",
         "Guest experience differs from shift to shift, and complaints take too long to resolve.",
         "Front-desk, food and beverage and guest-relations staff, with their supervisors.",
         "A customer service programme on service mindset, listening and handling difficult guests.",
         "Staff practise real complaint cases and agree one service standard for every shift.")]
PROWS = [("target", "coral", "Challenge"), ("users", "sky", "Audience"), ("gear", "olive", "Solution"), ("chart", "teal", "Application")]
CASE_PAL = ca.palette("#0B3459", "#C4542C")   # the leadership draft's banner palette (DESIGN.md → Where the look comes from)
def case(icon, nm, *vals):
    rows_ = "".join(f'<div class="pt-cs__r"><b>{bic(ri, rt, 26)}{rk}</b><p>{v}</p></div>' for (ri, rt, rk), v in zip(PROWS, vals))
    return f'<li class="klw-card pt-cs">{ca.banner(icon, CASE_PAL, "city", tag="Example programme")}<h3>{nm}</h3>{rows_}</li>'
sec("practice", head("From learning need to workplace action", two("Training in", "practice"),
                     "Examples of how a corporate training programme can be shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")
    + '<ul class="pt-css">' + "".join(case(*p) for p in prac) + "</ul>"
    + gband("target", "Plan a programme like these.", "Tell us about your challenge, your team and your workplace, and we’ll shape a corporate training programme around them.", "Plan your programme", CONTACT))

# ================================================================ §18 INSIGHTS: 5 cards (icon · title · line), no links
ins = [("tools", "gold", "Skills fade without practice", "Learning sticks when people use it at work within days of the course."),
       ("target", "sky", "Focused beats general", "A practical course on one clear skill does more than a broad overview."),
       ("users", "olive", "Teams learn faster together", "Training a whole team builds a shared language and shared habits."),
       ("crown", "teal", "Managers make it stick", "When managers follow up, new skills become everyday practice."),
       ("pin", "coral", "Context changes application", f"Good practice travels, but how it is applied must reflect workplaces in {COUNTRY}.")]
sec("insights", head("Ideas that shape our programmes", two("Corporate training", "insights"),
                     f"Practical ideas behind how we design and deliver corporate training for organisations in {COUNTRY}.")
    + '<ul class="pt-ins5">' + "".join(f"<li class='klw-card pt-ins'{cv(t)}>{bic(i, t, 38)}<h3>{a}</h3><p>{b}</p></li>" for i, t, a, b in ins) + "</ul>")

# ================================================================ §19 RELATED: the leadership draft's related-topic cards → the site's other KTI pages (3, one row)
rel = [("crown", "sky", f"Leadership Training Courses in {COUNTRY}", LEAD, "Every leadership course in one place, from first-time managers to senior leaders.", "View leadership courses"),
       ("sliders", "olive", f"Customized Corporate Training in {COUNTRY}", CUSTOM, "A programme designed around your organisation, your people and your goals.", "See customised training"),
       ("coffee", "coral", f"Lunch Talks in {COUNTRY}", LUNCH, "Short, high-impact talks for busy teams, delivered over lunch.", "Explore lunch talks")]
sec("related", head("More ways to train", two("Related training", "pages"), "Explore our other training pages for leadership, fully customised programmes and short lunch talks.")
    + '<ul class="pt-g3 pt-rels">' + "".join("<li>" + link(u, f'{bic(i, t, 38)}<span class="pt-rel__t"><h3>{a}</h3><p>{b}</p><em>{x} {I("arrow", 16)}</em></span>', "klw-card pt-rel", t) + "</li>"
                                           for i, t, a, u, b, x in rel) + "</ul>")

# ================================================================ §20 FAQ: exactly 10, two columns of five, no card band (as the leadership draft)
QA = [
 ("What is corporate training?", "Corporate training is practical learning for employees, delivered for an organisation, that builds the skills people use at work: communication, customer service, teamwork, problem solving, leadership and more."),
 ("Which courses do you offer?", f"{N} courses in {NC} categories, from career and communication skills to sales, strategy tools and leadership. Use the course list above to browse a category or search for a topic."),
 ("Who is corporate training for?", "Anyone in your organisation: new starters, front-line and support staff, specialists, team leaders and senior managers. Courses can be run for one team or for groups from several departments."),
 ("How do I choose the right course?", "Start with the problem you want to solve and the people involved. Tell us about them through our Contact page and we will get back to you in less than 1 working day with the courses and format that fit."),
 ("Can you customise a course?", "Yes. Every course can be contextualised to meet your organisation’s training needs, with examples, scenarios and activities from your industry, and aligned to your goals. For a programme built entirely around your organisation, see our customised corporate training."),
 ("Can several courses be combined into one programme?", "Yes. Courses from different categories can be combined into one programme over several sessions, for example communication, teamwork and customer service for a front-line team."),
 ("Is live online training as effective as onsite?", "Live online training is interactive, with facilitated discussion, breakout exercises and practice, and suits teams spread across locations. Onsite training suits teams who can meet in one place; blended programmes combine both."),
 (f"Where and how is training delivered in {COUNTRY}?", f"Onsite at your premises, virtually (live online) or blended. Our courses are available both online and face to face in {len(CITIES)} places across {COUNTRY}, from Lisbon, Porto and Braga to Coimbra, Faro and Funchal."),
 ("What happens after I contact you?", "We get back to you in less than 1 working day with questions or a first recommendation, then send a tailored proposal with the courses, format, duration and a quote for your team."),
 ("How long are the courses, and what affects the cost?", "Courses run from half a day to 5 days, and longer programmes can run over several weeks. The cost depends on the format, the number of participants and how much customisation you need: send us your requirements and we will get back to you with a tailored quote.")]
assert len(QA) == 10
def faq(k, q, a):
    return (f'<details class="klw-faq mc-faq" name="mc-faq"><summary><span class="mc-qn">{k:02d}</span><span>{q}</span><span class="mc-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Answers before you enquire", two("Frequently asked", "questions"),
                f"Quick answers to common questions about our corporate training courses in {COUNTRY}, from choosing a course to delivery options and onsite training.")
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>",
    "klw-sec mc-faqsec")

# ================================================================ §21 CTA: the leadership draft's navy band, left-aligned, the photo on the right only; coral + glass-outline buttons; 4 service chips
serv = [("zap", "Fast response"), ("check", "Tailored recommendations"), ("monitor", "Flexible delivery"), ("headset", "End-to-end support")]
sec("cta", f'''<div class="pt-cta__ph pt-cta__ph--r" data-img="BG-01">{pic("BG-01", "65% 55%")}</div>
<div class="klw-wrap pt-cta__in"><p class="klw-eyebrow">Start the conversation</p><h2>Build a more capable team <span>across {COUNTRY}</span></h2>
<p>Equip your people with the skills, confidence and habits to communicate, collaborate, serve customers and lead. Choose from {N} courses, or let us build a programme around your goals.</p>
<div class="pt-btns pt-ctas"><a class="pt-btn pt-btn--fill" href="{CAT}">Explore all {N} courses</a>{ext(CONTACT, "Get a recommendation", "pt-btn pt-btn--light")}</div>
<ul class="pt-serv">{"".join(f"<li>{dic(i, 28, '#03203D')}<span>{x}</span></li>" for i, x in serv)}</ul></div>''',
    "klw-sec pt-cta", wrap=False)

# ================================================================ the global KTI footer (as the leadership draft): the site's footer is one © line, so the page
# carries the global footer and hides the theme's footer on this page only
FOOT = ks.site_footer("mc", S, [(n_, f"{HUB}#elementor-tab-title-{k_}") for n_, k_ in L["FCATS"]]).replace('class="mc-wrap"', 'class="klw-wrap"')

# ---------------------------------------------------------------- order: the leadership draft's 01–21 (section-map.md); no enquiry section
ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="mc-([a-z]+)"', h).group(1)
assert [_id(h) for h in H1] == ORDER, [_id(h) for h in H1]
# the leadership draft's panels (U37): plain and tinted by turns, never two of a kind in a row
PANEL = L["PANEL"]
H1[:] = [h.replace('class="klw-sec', f'class="klw-sec pt-panel pt-panel--{PANEL[_id(h)]}', 1) if _id(h) in PANEL else h for h in H1]
_k = [PANEL.get(i, "n" if i in ("hero", "cta") else "p") for i in ORDER]
assert all(a != b for a, b in zip(_k, _k[1:])), _k


# ================================================================ this page's own layer (what the leadership draft has no part for)
OWN = r"""
/* ---------------------------------------------------------------- corporate mother page (Portugal, 2026-12-08): only what the leadership draft has no part for */
.mc-page section[id]{scroll-margin-top:16px}
.admin-bar .mc-page section[id]{scroll-margin-top:48px}
/* category chips where the leadership draft shows level chips: its chip's shape, the category's tone */
.mc-page .mc-cat{background:color-mix(in srgb,var(--c) 15%,#fff);color:color-mix(in srgb,var(--c) 70%,#000)}
.mc-page .mc-inl{font-weight:700;color:@deep@!important;text-decoration:underline;text-underline-offset:3px}
/* the directory at 280 courses: 15 category buttons set the list's height, 8 rows of cards a page (2 columns), 9 in one column */
.mc-page .mc-dir .pt-dir__list{--rows:8;grid-template-rows:repeat(8,minmax(0,1fr))}
.mc-page td .mc-cat{white-space:normal}
.mc-page .mc-dir .pt-dir__n{width:46px;font-size:20px}
.mc-page .mc-dir .pt-dir__c b{font-size:17px}
.mc-page .mc-dir .pt-dir__pgt{display:grid;place-items:center;min-width:128px;height:42px;padding:0 12px;border:1px solid #cfdbe7;border-radius:10px;background:#fff;font-size:15px;font-weight:700;color:@deep@;white-space:nowrap}
.mc-page .pt-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@container klw (max-width:1100px){.mc-page .mc-dir .pt-dir__list{--rows:9;grid-template-rows:repeat(9,minmax(0,1fr))}}
@container klw (max-width:820px){.mc-page .mc-dir .pt-dir__list{--rows:8;grid-template-rows:none;grid-auto-rows:96px}}
/* phones: the categories as one row of chips that scrolls sideways */
@container klw (max-width:767px){
 .mc-page .mc-dir .pt-dir__areas{display:flex;flex-wrap:nowrap;gap:8px;padding:2px 2px 8px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin}
 .mc-page .mc-dir .pt-dir__areas>li{flex:none;scroll-snap-align:start}
 .mc-page .mc-dir .pt-dir__a{width:auto;height:auto;grid-template-columns:auto auto;white-space:nowrap}
 .mc-page .mc-dir .pt-dir__c b{font-size:16.5px}}
@container klw (max-width:420px){.mc-page .mc-dir .pt-dir__list{grid-auto-rows:104px}}
/* Tweaks 1 (user, 2026-12-08) */
/* §4 popular: larger course titles, every one on two lines */
.mc-page .pt-fc__t{font-size:22px;line-height:1.22}
.mc-page .pt-fc__t .mc-fl{display:block}
/* U39: a band's words + button as a plain centred row (§15), the bands 2-3 sections apart (§3 · §6 · §9 · §13 · §17) */
.mc-page .mc-act{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:14px 24px;max-width:980px;margin:32px auto 0;text-align:center}
.mc-page .mc-act p{margin:0;font-size:16.5px;line-height:1.55;color:@ink@}
.mc-page .mc-act b{color:@deep@;font-family:"Bricolage Grotesque",Inter,system-ui,sans-serif;font-weight:800}
.mc-page .mc-act__btn{gap:8px;border:2px solid @deep@;background:transparent;color:@deep@!important}
.mc-page .mc-act__btn:hover{background:@deep@;color:#fff!important}
.mc-page .mc-act__btn:focus-visible{outline:2px solid @coral@;outline-offset:2px}
@container klw (max-width:420px){.mc-page .mc-act__btn{width:100%}}
/* §21 CTA: the photo starts 56px lower (the people further down), its top edge fading into the navy */
.mc-page .pt-cta__ph{top:56px}
.mc-page .pt-cta__ph img{-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 72px);mask-image:linear-gradient(180deg,transparent 0,#000 72px)}
"""
for k, v in V.items():
    OWN = OWN.replace(f"@{k}@", v)
assert "@" not in re.sub(r"@container|@media", "", OWN), "a colour in the layer has no VARS value"

JS = r"""<script>
(function(){
if(window.mcInit)return;window.mcInit=1;
var faqs=document.querySelectorAll('.mc-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
function to(t){var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.mc-page a[href^="#mc-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();to(t);});
/* the course directory: the leadership draft's (categories · search · pages), at 280 courses: overlapping categories, search over
   every course, numbers per view, the leadership's numbered pages up to 9, "Page n of N" beyond, the old hub's tab links */
var sec=document.getElementById('mc-catalogue'),dir=sec&&sec.querySelector('.pt-dir');if(!dir)return;
var list=dir.querySelector('.pt-dir__list'),items=[].slice.call(list.children),as=[].slice.call(dir.querySelectorAll('.pt-dir__a')),
 q=dir.querySelector('.pt-dir__q'),cnt=dir.querySelector('.pt-dir__cnt'),empty=dir.querySelector('.pt-dir__empty'),pp=dir.querySelector('.pt-dir__pp'),pg=dir.querySelector('.pt-dir__pg'),
 pv=dir.querySelector('.pt-dir__prev'),nx=dir.querySelector('.pt-dir__next'),cat='all',page=0,hits=items;
var names={};as.forEach(function(b){names[b.getAttribute('data-cat')]=b.querySelector('span:not(.pt-ic)').textContent;});
/* rows a page from the layer's --rows (the computed grid rows also list the implicit ones) */
function per(){var cs=getComputedStyle(list);return cs.gridTemplateColumns.split(' ').length*(parseInt(cs.getPropertyValue('--rows'),10)||8);}
function show(){var n=per(),tot=Math.max(1,Math.ceil(hits.length/n));page=Math.max(0,Math.min(page,tot-1));
 items.forEach(function(li){li.hidden=true;});hits.slice(page*n,page*n+n).forEach(function(li){li.hidden=false;});
 pp.innerHTML='';
 if(tot>9){var s=document.createElement('span');s.className='pt-dir__pgt';s.textContent='Page '+(page+1)+' of '+tot;pp.appendChild(s);}
 else for(var i=0;i<tot;i++){var b=document.createElement('button');b.type='button';b.textContent=i+1;b.setAttribute('aria-label','Page '+(i+1));
  if(i===page){b.className='is-on';b.setAttribute('aria-current','page');}b.setAttribute('data-p',i);b.addEventListener('click',function(){go(+this.getAttribute('data-p'));});pp.appendChild(b);}
 pv.disabled=page===0;nx.disabled=page>=tot-1;pg.hidden=tot<2;}
function go(i){page=i;show();var top=dir.getBoundingClientRect().top;if(top<0){var bar=document.getElementById('wpadminbar');window.scrollTo({top:top+window.pageYOffset-(bar?bar.offsetHeight:0)-16,behavior:'smooth'});}}
function apply(){var t=(q.value||'').toLowerCase().trim();
 hits=items.filter(function(li){return (cat==='all'||(' '+li.getAttribute('data-cat')+' ').indexOf(' '+cat+' ')!==-1)&&(!t||li.textContent.toLowerCase().indexOf(t)!==-1);});
 var w=hits.length>99?3:2;hits.forEach(function(li,i){var s=String(i+1);while(s.length<w)s='0'+s;li.querySelector('.pt-dir__n').textContent=s;
  var ks=li.getAttribute('data-cat').split(' '),cn=li.getAttribute('data-cn').split('|'),j=cat==='all'?0:Math.max(0,ks.indexOf(cat));li.querySelector('.pt-dir__m small').textContent=cn[j];});
 page=0;cnt.textContent=hits.length;empty.hidden=hits.length!==0;
 as.forEach(function(b){var on=b.getAttribute('data-cat')===cat,side=b.closest('.pt-dir__areas');b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');
  if(on&&side.scrollWidth>side.clientWidth+4)side.scrollTo({left:b.parentNode.offsetLeft-side.offsetLeft-8,behavior:'smooth'});});show();}
function pick(c){if(!as.some(function(b){return b.getAttribute('data-cat')===c;}))return;cat=c;q.value='';apply();}
as.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');apply();});});
/* search covers every course: typing goes back to All */
function srch(){if((q.value||'').trim()&&cat!=='all')cat='all';apply();}
q.addEventListener('input',srch);q.form.addEventListener('submit',function(e){e.preventDefault();srch();});
dir.querySelector('.pt-dir__reset').addEventListener('click',function(){q.value='';cat='all';apply();});
pv.addEventListener('click',function(){go(page-1);});nx.addEventListener('click',function(){go(page+1);});
var lastPer=per();window.addEventListener('resize',function(){var p=per();if(p!==lastPer){lastPer=p;page=0;show();}});
/* the old hub's tab links (#elementor-tab-title-<tab> / -content-<tab>, in the site footer and on other pages) open their category */
function fromHash(){var m=/^#elementor-tab-(?:title|content)-(\d+)$/.exec(location.hash);if(!m)return;var b=as.filter(function(x){return x.getAttribute('data-tab')===m[1];})[0];if(!b)return;
 pick(b.getAttribute('data-cat'));setTimeout(function(){to(sec);},60);}
window.addEventListener('hashchange',fromHash);
apply();fromHash();
})();
</script>"""

TILE = 'url("data:image/svg+xml,' + quote(L["TILE_SVG"], safe=" =:/'.,-()") + '")'   # the leadership draft's azulejo, as it encodes it
CSS = (M.css + ca.css(".mc-page") + ks.footer_css("mc", accent="#C4542C")
       + "body:has(.mc-page) #colophon{display:none!important}\n" + OWN).replace("__TILE__", TILE).replace("__MASK__", L["MASK"])
assert "__TILE__" not in CSS and "__MASK__" not in CSS, "a placeholder left in the CSS"

# ---------------------------------------------------------------- write: ONE html widget (no form: kti.elEncode takes a page without markers as one HTML widget)
page = M.FONTS + f"<style>{CSS.strip()}</style>\n" + '<div class="mc-page klw kaf">\n' + "\n".join(H1) + "\n" + FOOT + "\n</div>\n" + JS + "\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|Afghanistan|\bml-", body), "placeholder, reference text or a leadership id left"
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != COUNTRY]
assert not [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", body, re.I)], [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", body, re.I)]
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in page and "<!--kti:el:" not in page and "mc-enquire" not in page
assert "/contact/" not in body, "the site's /contact/ redirects to a lunch talk page: link /contact-us/"
for a in re.findall(r'<a\b[^>]*href="' + re.escape(CONTACT) + r'"[^>]*>', body):
    assert 'target="_blank"' in a, a
for h in re.findall(r'href="(#[^"]+)"', body):
    assert h[1:] in ids, h
assert len(re.findall(r'class="pt-dir__c pt-dir__c--a"', body)) == N
assert sorted(int(k["tab"]) for k in CATS) == sorted(int(f"191{n}") for n in range(1, 15))
assert "hand" not in re.findall(r'class="[^"]*"', body).__str__(), "no handwritten lines"
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {N} courses in {NC} categories · look from {os.path.relpath(M.source, ROOT)} · "
      f"{len(H1)} sections ({', '.join(map(_id, H1))})")
