#!/usr/bin/env python3
"""Greece · Corporate mother page ("Corporate Training Courses in Greece", products/motherpages-corporate).

  python3 -I countries/Greece/motherpages-corporate/build-page.py [out.html]
  default out: shared/tools/.bridge/out/greece-motherpages-corporate.html

Stage 2, 2026-12-14 (user: "work on this as fast as you can" = go through to the build with the defaults). DESIGN.md:
- the LOOK is the Greece leadership mother page, live 5705 (pushed 2026-12-14), section by section, in that page's own
  final markup and classes (its Tweaks 2–6 picks; its ml- names as mc-). Nothing of its CSS is copied here: the fonts
  link and the stylesheet are read at build time from countries/Greece/motherpages-leadership/reference-5705.html (the
  live page as served, saved at Intake), ml- → mc-;
- the WORDS, the catalogue logic and the order: the corporate starter's words (as Portugal's corporate page, the same
  280-course set), the checklist, the live hub 47's facts (280 courses, 14 categories, 40 places, a reply in less than
  1 working day, courses contextualised) and the leadership page's wording where a section is the same;
- this page's own layer (OWN) holds only what the leadership page has no part for: the 280-course directory (the
  leadership page's earlier pt-dir parts, still in its stylesheet), category chips where it shows level chips, the
  related row of three, scroll offsets;
- NO form, no enquiry section (as the leadership page since its Tweaks 5): every enquiry button → the Contact page
  /contact/ (34). Elementor: ONE HTML widget (no markers); the site's own footer (data-site-footer).
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_cardart as ca
import kti_greek as kg

S = kb.site(HERE)
D = kb.design(HERE)
V, ROT, TONE = D["VARS"], D["ROT"], D["TONE"]
CDIR = os.path.dirname(HERE)

# ---------------------------------------------------------------- the look: the leadership page as served (DESIGN.md → Where the look comes from)
REF = os.path.join(CDIR, "motherpages-leadership", "reference-5705.html")
_ref = open(REF, encoding="utf-8").read()
FONTS = _ref[_ref.index('<link rel="preconnect"'):_ref.index("<style>")].strip() + "\n"
REFCSS = _ref[_ref.index("<style>") + 7:_ref.rindex("</style>")]
assert ".ml-page" in REFCSS and "pt-dir__list" in REFCSS and "gc-track" in REFCSS, "reference: the leadership stylesheet"
REFCSS = re.sub(r"\bml-", "mc-", REFCSS)

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
LUNCH = S.url("lunch talks hub")
LEAD = kb.Site._first_url(kb._rows(S.parts.get("Leadership Mother Page", ""))["live page url"])
ENQ = SITE + "/contact/"   # the site's Contact page (34), as the leadership page's buttons
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
_c = S.field("cities")
CITIES = [re.sub(r"\s*\(.*?\)", "", c).strip() for c in _c.split("): ", 1)[1].split(". (", 1)[0].rstrip(".").split(",")]
assert len(CITIES) == 40, CITIES
DEMONYM = "Greek"
ext = kb.ext
CAT = "#mc-catalogue"

# ---------------------------------------------------------------- the leadership page's markup helpers (its parts, this page's prefix)
P = {
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "chart": '<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
 "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "chevr": '<path d="M9 18l6-6-6-6"/>',
 "chevl": '<path d="M15 18l-6-6 6-6"/>',
 "search": '<circle cx="11" cy="11" r="8"/><path d="M21 21l-4.3-4.3"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "layers": '<path d="M12 2L2 7l10 5 10-5z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/>',
 "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 "compass": '<circle cx="12" cy="12" r="10"/><path d="M16.2 7.8l-2 6.4-6.4 2 2-6.4z"/>',
 "check": '<path d="M20 6L9 17l-5-5"/>',
}
def _LINE_I(name, size=22):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')
# Tweaks 1 (user, 2026-12-14: "Use Greek-inspired SVG icons we made"): a content glyph → its Greek icon in one colour
# (currentColor, cut-outs white: it sits on white), as the leadership page's Tweaks 7; arrows, chevrons, search and ticks stay
LINE_GREEK = {"users": "people", "user": "people", "target": "target", "pin": "map-pin", "chart": "chart", "layers": "layers",
              "compass": "compass"}
def I(name, size=22):
    if name in LINE_GREEK:
        return (f'<svg class="gr-mini" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
                f'{ca.ICONS[gname(LINE_GREEK[name])]("currentColor", "currentColor", "#FFFFFF")}</svg>')
    if name == "check":   # the two-tone tick
        return (f'<svg class="pt-tk" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
                '<circle cx="12" cy="12" r="11" fill="currentColor" opacity=".16"/><path d="M7 12.4l3.2 3.2L17.2 9" fill="none" '
                'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return _LINE_I(name, size)
TV = {"sky": "ptsky", "teal": "ptteal", "olive": "ptolive", "gold": "ptgold", "coral": "ptcoral", "navy": "ptnavy"}
def cv(t):
    return f' style="--c:var(--{TV[t]})"'
SD = {"users": "people", "user": "mindset", "chart": "chart", "msg": "chat", "msgs": "chat", "cycle": "cycle", "crown": "crown",
      "book": "book", "compass": "compass", "sprout": "plant", "target": "target", "clock": "clock", "monitor": "monitor",
      "gear": "gears", "building": "org-chart", "pin": "map-pin", "star": "star", "cal": "calendar", "coffee": "coffee",
      "layers": "layers", "trophy": "trophy", "bulb": "bulb", "doc": "clipboard", "trend": "summit", "cap": "cap",
      "share": "handshake", "network": "network", "factory": "factory", "megaphone": "megaphone", "headset": "headset",
      "tools": "tools", "sliders": "puzzle", "signpost": "signpost", "flag": "summit", "spark": "rocket", "zap": "paper-plane",
      "heart": "heart", "briefcase": "briefcase", "column": "bank", "medal": "medal", "scales": "scales", "globe": "globe",
      "link": "chain", "lectern": "lectern", "eye": "eye"}   # the leadership builder's icon names → shared/icons
INK = TONE["navy"]
def tint(t):
    return ca.mix(TONE[t], "#FFFFFF", 0.88)
# every content icon is drawn from the Greek set (Tweaks 1, user 2026-12-14: "Use Greek-inspired SVG icons we made";
# shared/tools/kti_greek.py, set 5): the leadership page's subject → Greek table (kg.SUBJECT) + this page's own subjects
GREEKMAP = dict(kg.SUBJECT, **{"tools": "lever", "rocket": "phoenix", "scales": "ostrakon", "coins": "drachma", "cap": "lyre"})
def gname(icon):
    n = SD.get(icon, icon)
    if n in kg.GREEK:
        return n
    assert n in GREEKMAP, f"no Greek icon for {n!r} (add it to GREEKMAP)"
    return GREEKMAP[n]
def sd(icon, size, g, g2, d, cls="pt-sd"):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[gname(icon)](g, g2, d)}</svg>')
def bic(icon, t, size=26):
    return f'<span class="pt-ic" style="--c:var(--{TV[t]});--tile:{tint(t)}">{sd(icon, size, INK, TONE[t], tint(t))}</span>'
def dic(icon, size=28, d="#072845"):
    return sd(icon, size, "#FFFFFF", "#F2B94B", d, "pt-sd pt-sd--dk")
def cvt(t):
    return f' style="--c:var(--{TV[t]});--tile:{tint(t)}"'
def two(a, b):
    return f'{a} <span class="klw-grad">{b}</span>'
def head(eye, h2, lead=None):
    return f'<div class="klw-head pt-head"><div><p class="klw-eyebrow">{eye}</p><h2>{h2}</h2>' + (f'<p class="klw-lead">{lead}</p>' if lead else "") + "</div></div>"
def tag(text, t, up=False):
    return f'<span class="pt-tag{" pt-tag--up" if up else ""}"{cv(t)}>{text}</span>'
def link(href, text, cls, tone=None):
    a = ext(href, text, cls)
    return a.replace("<a ", f"<a{cv(tone)} ", 1) if tone else a
def btn(href, text, cls):
    """same-tab for the page's own anchors and the Contact page (as the leadership page), new tab for other pages"""
    return f'<a class="{cls}" href="{href}">{text}</a>' if href.startswith("#") or href == ENQ else ext(href, text, cls)
A18 = I("arrow", 18)
def gband(icon, title, line, text, href):
    """the leadership page's navy card band (a Greek key on its foot)"""
    return (f'<div class="klw-gband pt-band gr-band"><div class="klw-gband__in"><span class="klw-gband__ic">{dic(icon, 48, "#072845")}</span>'
            f'<span class="klw-gband__t"><b>{title}</b>{line}</span>{btn(href, f"{text} {A18}", "klw-gband__btn")}</div></div>')
def crow_(lead, line, text, href):
    """the leadership page's centred row (§10): a bold lead-in, the line, an outline button"""
    return f'<div class="gr-row"><p><b>{lead}</b> {line}</p>{btn(href, f"{text} {A18}", "pt-btn gr-obtn")}</div>'
def laurel(text, cls="gr-line"):
    return f'<p class="{cls}"><span>{text}</span></p>'   # the olive sprigs were removed on the leadership page (its Tweaks 3)
def tk(n=20):
    return I("check", n)
ARR = I("arrow", 16)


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
CAT_ICON = {   # Tweaks 1: one Greek icon per category (kti_greek.MEANING), all different; on the category buttons and every catalogue card
            "Career Skills": "krepis", "Communication Skills": "dialogue", "Conflict Resolution & Mediation": "dexiosis",
            "Customer Service": "winged-sandal", "Facilitation, Teaching & Learning": "wax-tablet", "Leadership": "laurel",
            "Mentoring & Coaching": "torch", "Marketing": "salpinx", "Organisational Skills": "meander-tile",
            "Personal Development": "bronze-mirror", "Problem Solving & Decision Making": "labyrinth", "Sales": "caduceus",
            "Strategy Tools": "corinthian-helmet", "Teamwork & Collaboration": "trireme"}
assert len(set(CAT_ICON.values())) == len(CAT_ICON) and set(CAT_ICON.values()) <= set(kg.GREEK), CAT_ICON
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
    """a category chip in the shape of the leadership page's level chip"""
    return f'<span class="pt-lv mc-cat"{cv(t)}>{text}</span>'
def catchip(c):
    k = cat_of(c)
    return chip(SHORT[k["name"]], k["tone"])
def clink(c, inner, cls, t=None):
    a = ext(C(c)["url"], inner, cls).replace("<a ", f'<a title="{c} Training Course in {COUNTRY}" ', 1)
    return a.replace("<a ", f"<a{cv(t)} ", 1) if t else a

# ---------------------------------------------------------------- photos (stand-ins: section-map.md → Photos; none of them on the leadership or lunch pages)
PHOTOS = {"IMG-01": ("2026/11/corporate-skills-at-work-greece.webp", 7054, 1600, 900),   # §1 hero (Tweaks 1, user: 7059 is the lunch hub's picture; 7054 is on no page)
          "BG-01": ("2026/11/looking-for-corporate-training-courses-in-greece-1.webp", 7061, 1800, 900)}   # §21 CTA, right
LOGO = {"Alexandra Hospital": ("2026/11/alexandra-hospital-logo.webp", 6981, 200, 150),        # §16, as the leadership page
        "Singapore Police Force": ("2026/11/singapore-police-force-logo.webp", 6983, 200, 150),
        "Gammon Construction": ("2026/11/gammon-construction-logo.webp", 6982, 200, 150)}
def pic(slot, pos="center", hero=False, cls="klw-img"):
    src, mid, w, h = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


H1 = []
def sec(sid, body, cls="klw-sec", wrap=True):
    H1.append(f'<section id="mc-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ §1 HERO: light (cream), copy left, the photo right fading into the cream, 4 fact tiles in a white strip
htiles = [("layers", "sky", f"{N} courses", f"in {NC} categories"), ("users", "olive", "Every team", "From new starters to managers"),
          ("monitor", "teal", "3 formats", "Onsite / Virtual / Blended"), ("sliders", "gold", "Customised to", "your organisation")]
sec("hero", f'''<div class="pt-hero__ph" data-img="IMG-01">{pic("IMG-01", "60% 40%", hero=True)}</div>
<div class="klw-wrap pt-hero__in"><div class="pt-hero__copy">
<p class="klw-eyebrow">Corporate training for {DEMONYM} organisations</p>
<h1 id="mc-h1"><span class="mc-l">Corporate Training</span> <span class="mc-l">Courses <span>in {COUNTRY}</span></span></h1>
<p class="pt-hero__sub">Build skilled teams. Drive real business results.</p>
<p class="pt-hero__p">Practical corporate training for every level of your organisation, from communication and customer service to leadership, sales and strategy: {N} courses in {NC} categories, available both online and face to face across {COUNTRY}.</p>
<div class="pt-btns"><a class="pt-btn pt-btn--fill" href="{CAT}">Browse all {N} courses</a><a class="pt-btn pt-btn--light" href="{ENQ}">Help me choose a course</a></div></div>
<ul class="pt-htiles">{"".join(f'<li>{bic(i, t, 34)}<span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in htiles)}</ul></div>''',
    "klw-sec pt-hero", wrap=False)

# ================================================================ §2 WHAT IS (the leadership page's, Nigeria's): intro (eyebrow, H2, rule, 3 paragraphs) beside 4 numbered capability cards; the 6 facts in a glass strip; the available-courses line
caps = [("user", "coral", "Build core skills", "Communication, writing, productivity and everyday effectiveness."),
        ("users", "sky", "Work together", "Teamwork, collaboration and handling conflict constructively."),
        ("headset", "olive", "Serve customers", "Service, sales and marketing skills that win and keep customers."),
        ("spark", "teal", "Lead and improve", "Leadership, strategy and projects that improve how work gets done.")]
facts = [("target", "coral", "Best for", "Every team, from new starters and specialists to managers."),
         ("flag", "sky", "Common goals", "Skilled people, better service, stronger teamwork."),
         ("layers", "olive", "Course range", f"{N} courses in {NC} categories."),
         ("clock", "gold", "Typical duration", "Half a day to 5 days, depending on the course."),
         ("monitor", "teal", "Delivery options", f"Onsite in {COUNTRY}, virtual (live online) or blended."),
         ("sliders", "coral", "Customisation", "Tailored to your industry, people and business priorities.")]
P2 = ("<p><b>Corporate training</b> develops the skills your people use every day: how they communicate, serve customers, work in teams, solve problems and lead.</p>"
      f"<p><b>It matters</b> because skilled, confident teams deliver better service, work together better and get more done, in {COUNTRY}’s competitive, fast-changing market.</p>"
      "<p>Our courses are practical and interactive, built around real workplace situations, and every one can be contextualised to your organisation’s training needs.</p>")
CAPS2 = "".join(f'<li class="mc-cap"{cv(t)}><span class="mc-cap__top">{bic(i, t, 30)}<span class="mc-cap__n">{k + 1:02d}</span></span><h3>{a}</h3><p>{d}</p></li>'
                for k, (i, t, a, d) in enumerate(caps))
FACTS2 = "".join(f'<li{cv(t)}>{sd(i, 30, INK, TONE[t], "#FFFFFF")}<b>{a}</b>{b}</li>' for i, t, a, b in facts)
sec("what", f'<div class="klw-achieve"><div class="klw-intro"><p class="klw-eyebrow">Build capability, not just knowledge</p>'
            f'<h2 class="klw-intro__h">{two("What corporate training", "builds")}</h2><span class="klw-intro__rule"></span>{P2}</div>'
            f'<ul class="klw-cats2 mc-caps">{CAPS2}</ul></div><ul class="klw-strip klw-glass">{FACTS2}</ul>'
            f'<p class="klw-avail mc-avail"><a href="{CAT}">{sd("layers", 28, INK, TONE["coral"], "#FFFFFF")}<span>Available courses: {N} courses across {NC} categories</span></a></p>')

# ================================================================ §3 PROBLEMS: 6 cards (icon left · tag · problem · line · a real course) + the card band
probs = [("msg", "sky", "Communication", "Emails and reports are long, and nobody acts on them.", "Write clear, concise messages that get read, understood and acted on.", "Writing Effective Emails"),
         ("headset", "olive", "Customer service", "Complaints are rising and staff don’t know how to respond.", "Give front-line teams the words and the calm to turn complaints around.", "Handling Difficult Customers"),
         ("users", "gold", "Teamwork", "Teams work in silos and pass problems along.", "Improve how teams share information, plan together and solve problems.", "Teamwork Communication"),
         ("clock", "teal", "Productivity", "Everyone is busy, yet deadlines still slip.", "Build habits for planning, prioritising and finishing what matters most.", "Personal Productivity"),
         ("scales", "coral", "Conflict", "Tension between colleagues drains the team.", "Handle disagreement early, fairly and constructively, before it escalates.", "Dealing with Workplace Conflict"),
         ("crown", "teal", "New managers", "Strong performers were promoted but have never managed.", "Build the confidence to delegate, give feedback and lead a team.", "Learning to Lead")]
def prob(i, t, g, p, l, c):
    return (f'<li class="klw-card pt-prob"{cv(t)}>{bic(i, t, 34)}{tag(g, t, up=True)}<h3>{p}</h3><p>{l}</p>'
            + ext(C(c)["url"], f'View {c} {I("arrow", 16)}', "pt-go pt-prob__go") + "</li>")
sec("problems", head("Start with the problem", two("What are you trying to fix", "in your team?"))
    + '<ul class="pt-g3 pt-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("signpost", "Not sure which course is right?", f"Tell us about your goals, team and challenges, and we’ll recommend the most relevant corporate training courses for your organisation in {COUNTRY}.", "Get a recommendation", ENQ))

# ================================================================ §4 FEATURED (the leadership page's pick A): numbered index, 2 columns × 3 rows in one white panel
feat = [("doc", "sky", "Business writing", "Business Writing", "Clear, concise writing that gets read and acted on, from emails to reports.", "All staff"),
        ("headset", "olive", "Service excellence", "Delivering Service Excellence", "Service standards customers notice, remember and come back for.", "Front-line teams"),
        ("clock", "coral", "Productivity", "Time Management", "Plan, prioritise and protect time for the work that matters most.", "All staff"),
        ("layers", "teal", "Projects", "Project Management Skills", "Plan, run and deliver projects on time, on budget and to scope.", "Project teams"),
        ("users", "gold", "Teamwork", "Team Building", "Build trust and stronger working relationships across the team.", "Whole teams"),
        ("chart", "sky", "Sales", "Sales Skills", "Prospect, present and close with a clear, repeatable sales process.", "Sales teams")]
def fA(k, i, t, g, c, l, a):
    inner = (f'<span class="t2-fa__n">{k + 1:02d}</span><span class="t2-fa__b"><span class="t2-fa__tg">{g}</span><b>{c}</b><small>{l}</small>'
             f'<span class="t2-fa__m"><span>{I("users", 16)}{a}</span>{catchip(c)}</span></span><span class="t2-fa__go">{I("arrow", 18)}</span>')
    return "<li>" + clink(c, inner, "t2-fa__row", t) + "</li>"
sec("featured", head("Popular with organisations", two("Six corporate courses", "teams start with"),
                     f"Proven, practical courses that build everyday skills, improve team performance and create real business impact in {DEMONYM} organisations.")
    + '<ol class="t2-fa">' + "".join(fA(k, *f) for k, f in enumerate(feat)) + "</ol>")

# ================================================================ §5 CATALOGUE: the product's directory (CORPORATE-PAGE.md → About the categories) in the leadership page's pt-dir parts:
# search · the category list left · numbered 2-column cards as tall as the list · count and pager under it
side = (f'<li><button type="button" class="pt-dir__a is-on" data-cat="all" aria-pressed="true">{bic("layers", "navy", 26)}<span>All courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="pt-dir__a" data-cat="{k["key"]}" data-tab="{k["tab"]}" aria-pressed="false"{cv(k["tone"])}>'
                  f'{bic(k["icon"], k["tone"], 26)}<span>{k["name"]}</span><b>{len(k["courses"])}</b></button></li>' for k in CATS))
# Tweaks 1 (user, 2026-12-14: "Find a way to include our Greek SVG icons to the mc-catalogue cards"): every card shows its
# category's Greek icon on the category's tinted tile, between the number and the name. 14 tiles drawn ONCE in a hidden sprite
# (<symbol>), each card a <use> (280 inline icons would add ~400 KB); the script switches the <use> with the category label
# (a course in two categories shows the filtered one). The cards' label is the category's short name (the tile took its room).
SPRITE = ('<svg class="mc-sprite" width="0" height="0" aria-hidden="true" focusable="false">' + "".join(
    f'<symbol id="mc-gi-{k["key"]}" viewBox="0 0 100 100"><rect width="100" height="100" rx="26" fill="{tint(k["tone"])}"/>'
    f'<g transform="translate(15 15) scale(.7)">{ca.ICONS[k["icon"]](INK, TONE[k["tone"]], tint(k["tone"]))}</g></symbol>' for k in CATS) + "</svg>")
crows = []
for c in sorted(BY_URL.values(), key=lambda c: c["name"].lower()):
    k0 = CK[c["cats"][0]]
    inner = (f'<span class="pt-dir__n"></span><svg class="mc-dci" width="44" height="44" aria-hidden="true" focusable="false"><use href="#mc-gi-{k0["key"]}"/></svg>'
             f'<span class="pt-dir__b"><span class="pt-dir__m"><small>{SHORT[k0["name"]]}</small></span><b>{c["name"]}</b></span>'
             f'<span class="pt-dir__go">{I("arrow", 16)}</span>')
    crows.append(f'<li data-cat="{" ".join(c["cats"])}" data-cn="{"|".join(SHORT[CK[x]["name"]] for x in c["cats"])}"{cv(k0["tone"])}>'
                 + ext(c["url"], inner, "pt-dir__c pt-dir__c--a").replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
sec("catalogue", head("Course directory", two(f"Browse all {N}", "corporate training courses"),
                      f"Every corporate training course we run in {COUNTRY}, A to Z, in {NC} categories. Choose a category or search by name, then open a course for its outline and delivery options.")
    + f'''<div class="pt-dir mc-dir"><div class="pt-dir__bar"><form class="pt-dir__s" role="search"><label class="pt-sr" for="mc-q">Search the {N} corporate training courses</label>{I("search", 20)}<input id="mc-q" class="pt-dir__q" type="search" placeholder="Search {N} courses…" autocomplete="off"></form></div>
<div class="pt-dir__body"><ul class="pt-dir__areas" aria-label="Course categories">{side}</ul>
{SPRITE}<ol class="pt-dir__list" aria-label="Corporate training courses">{"".join(crows)}</ol>
<p class="pt-dir__empty" hidden>No course matches. <button type="button" class="pt-dir__reset">Show all {N} courses</button></p>
<div class="pt-dir__ft"><p class="pt-dir__st" aria-live="polite">Showing <b class="pt-dir__cnt">{N}</b> of {N} courses</p>
<nav class="pt-dir__pg" aria-label="Pages of courses"><button type="button" class="pt-dir__prev" aria-label="Previous page">{I("chevl", 18)}</button><span class="pt-dir__pp"></span><button type="button" class="pt-dir__next" aria-label="Next page">{I("chevr", 18)}</button></nav></div></div></div>''')

# ================================================================ §6 PATHWAYS (the leadership page's Tweaks 4 B): one road 1–9 in three coloured stretches, category chips where it has level chips
paths = [("user", "sky", "Every employee", "The everyday skills that make work clearer, faster and more professional.", "Core skills",
          ["Active Listening", "Business Etiquette", "Goal Setting Skills"]),
         ("users", "olive", "Teams & front-line staff", "Work better together and serve customers well, in the office, on the floor or online.", "Team skills",
          ["Team Building", "Resolving Team Conflict", "Delivering Service Excellence"]),
         ("crown", "coral", "Managers & leaders", "Lead people, manage performance and steer change across the organisation.", "Leadership",
          ["Transforming a Manager to Leader", "Performance Management", "Leading Effective Change"])]
p4B = ('<p class="t4-pr__cap">One road from new starter to manager: start at the step that fits. Leaders also have their own page: '
       + ext(LEAD, f"Leadership Training Courses in {COUNTRY}", "mc-inl") + '.</p><div class="t4-pr">' + "".join(
    f'<div class="t4-pr__seg"{cvt(t)}><div class="t4-pr__h">{bic(i, t, 36)}<span><h3>{nm}</h3>{chip(pill, t)}</span></div><p class="t4-pr__d">{d}</p>'
    '<ol class="t4-pr__road">' + "".join("<li>" + clink(c, f'<span class="t4-pr__n">{3 * k + n + 1}</span><b>{c}</b>', "t4-pr__c") + "</li>" for n, c in enumerate(cs)) + "</ol>"
    + ext(C(cs[0])["url"], f"Start at step {3 * k + 1} {ARR}", "pt-go t4-pr__go") + "</div>"
    for k, (i, t, nm, d, pill, cs) in enumerate(paths)) + "</div>")
sec("pathways", head("Training for every role", two("Who it’s for and", "where to start"),
                     "From new starters to senior managers, every group has a clear place to begin. Choose the pathway that fits your team and build its skills step by step.")
    + p4B)

# ================================================================ §7 COMPARE (the leadership page's, Nigeria's): 4 cards with navy heads, the rows category · when to choose · main purpose · best for
cmp = [("doc", "Business Writing", "When reports, emails and proposals are long or unclear.", "Write clear, concise documents that get read and acted on.", "Anyone who writes at work, from new starters to managers."),
       ("headset", "Delivering Service Excellence", "When service is uneven or complaints are rising.", "Set service standards customers notice and remember.", "Front-line and customer-facing teams."),
       ("clock", "Time Management", "When deadlines slip and priorities blur.", "Plan, prioritise and protect time for the work that matters.", "Busy professionals at any level."),
       ("bulb", "Creative Problem Solving Skills", "When the usual fixes no longer work.", "Generate and test fresh ideas to solve stubborn problems.", "Teams facing recurring problems.")]
CT = ["sky", "olive", "gold", "coral"]
def crow5(icon, k, v):
    return f'<span class="klw-ccard__r">{I(icon, 18)}<span><strong>{k}</strong>{v}</span></span>'
CC5 = "".join("<li>" + clink(c, f'<span class="klw-ccard__h">{bic(i, t, 24)}<b>{c}</b></span><span class="klw-ccard__b">'
                             + crow5("layers", "Category", cat_of(c)["name"]) + crow5("target", "When to choose", w) + crow5("compass", "Main purpose", pu) + crow5("users", "Best for", b) + "</span>",
                             "klw-ccard") + "</li>"
              for (i, c, w, pu, b), t in zip(cmp, CT))
sec("compare", head("Shortlist with confidence", two("Compare popular", "corporate courses"),
                    "See how four of our most requested courses differ, so you can choose the best fit for your goals, your team and your organisation.")
    + f'<ul class="klw-ccards">{CC5}</ul>')

# ================================================================ §8 JOURNEY (the leadership page's, Nigeria's): 5 one-row step cards (icon with its number · name · line) beside the outcomes card
steps = [("target", "sky", "Assess", "Find the skills your teams need most and where the gaps are."),
         ("user", "olive", "Build", "Strengthen core skills: communication, productivity and effectiveness."),
         ("users", "gold", "Collaborate", "Work better together across teams, functions and with customers."),
         ("tools", "teal", "Apply", "Use the new tools on real work, with practice, feedback and follow-up."),
         ("chart", "navy", "Sustain", "Turn new skills into habits that keep improving after the course.")]
outcomes = ["Communicate clearly and confidently across teams", "Serve customers and colleagues consistently well", "Plan, prioritise and deliver on time",
            "Work together and solve problems across teams", "Make sound decisions based on evidence", "Keep building skills through practice and feedback"]
ST5 = "".join(f'<li class="klw-card"{cv(t)}><span class="mc-jic" style="--tile:{tint(t)}">{sd(i, 32, INK, TONE[t], tint(t))}<span class="mc-jn">{k + 1}</span></span>'
              f'<span class="mc-jt"><h3>{nm}</h3><p>{d}</p></span></li>' for k, (i, t, nm, d) in enumerate(steps))
sec("journey", head("From everyday skills to organisational capability", two("From new starter to", "high-performing team"),
                    "Corporate training helps your people grow step by step, from core skills to lasting improvements across the organisation.")
    + f'<div class="klw-journey"><ol class="mc-jsteps">{ST5}</ol><div class="klw-card klw-outc"><h3>{I("target", 24)}Your people become better able to</h3><ul>'
    + "".join(f'<li><span class="klw-tick">{_LINE_I("check", 14)}</span>{o}</li>' for o in outcomes) + "</ul></div></div>")

# ================================================================ §9 SKILLS (the leadership page's pick B): tinted tiles 3 × 2 + the card band
skills = [("msg", "sky", "Core skills", "Communication", "Speak, write and present with clarity, and listen well."),
          ("clock", "teal", "Core skills", "Productivity", "Plan, prioritise and manage time for the work that matters."),
          ("users", "olive", "Team skills", "Collaboration", "Build trust and solve problems together across teams."),
          ("headset", "gold", "Team skills", "Customer focus", "Understand customer needs and serve them consistently."),
          ("bulb", "coral", "Leadership", "Problem solving", "Analyse problems, weigh options and decide with confidence."),
          ("crown", "teal", "Leadership", "Leading people", "Motivate teams, give feedback and steer change.")]
sec("skills", head("The capabilities behind high-performing teams", two("Six capabilities that", "strengthen teams"))
    + '<ul class="t2-sb">' + "".join(f'<li style="--c:var(--{TV[t]});--tile:{tint(t)}"><div class="t2-sb__top">{tag(lv, t, up=True)}{sd(i, 60, INK, TONE[t], tint(t))}</div><h3>{nm}</h3><p>{d}</p></li>' for i, t, lv, nm, d in skills) + "</ul>"
    + gband("book", "From knowledge to capability", f"Practical, structured learning that turns new skills into everyday performance across your teams in {COUNTRY}.",
            "Explore all courses", CAT))

# ================================================================ §10 APPLICATIONS (the leadership page's pick B): navy-headed cards 3 × 2, 4 ticked uses + the centred button row
apps = [("gear", "sky", "Operations", ["Run smoother meetings and handovers", "Solve recurring operational problems", "Improve quality and consistency", "Write clear procedures and reports"]),
        ("chart", "olive", "Sales & marketing", ["Build a repeatable sales process", "Negotiate and close with confidence", "Plan campaigns and build the brand", "Present and persuade clearly"]),
        ("headset", "gold", "Customer service", ["Deliver consistent service standards", "Handle complaints calmly", "Listen and respond with empathy", "Build loyalty and repeat business"]),
        ("users", "teal", "HR & people", ["Onboard and develop new staff", "Run fair feedback conversations", "Build an inclusive, respectful workplace", "Train in-house trainers and mentors"]),
        ("layers", "coral", "Project teams", ["Deliver on time and to scope", "Keep every stakeholder informed", "Manage risks and changes early", "Keep the team aligned to the end"]),
        ("crown", "sky", "Management", ["Lead teams through busy periods", "Coach for better performance", "Decide on evidence and priorities", "Turn strategy into clear plans"])]
sec("applications", head("Training where work actually happens", two("Corporate skills in", "everyday work"))
    + '<ul class="t2-ab">' + "".join(f'<li class="klw-card"{cv(t)}><div class="t2-ab__h">{dic(i, 32, "#093257")}<h3>{nm}</h3></div><ul>' + "".join(f"<li>{tk(18)}<span>{x}</span></li>" for x in bs) + "</ul></li>"
                                    for i, t, nm, bs in apps) + "</ul>"
    + crow_("Training for every team.", "Tell us which teams you want to develop, and we’ll show how the training applies to their work.", "Discuss your use cases", ENQ))

# ================================================================ §11 THE GREEK WORKPLACE (the leadership page's pick A): map-led, the 4 cities and the numbers; the 4 points in a white panel
MAP = kb.country_map(CDIR)
CITY4 = ["Athens", "Thessaloniki", "Patras", "Heraklion"]
assert sorted(MAP.cities) == sorted(CITY4), MAP.cities
local = [("factory", "sky", "Industry-relevant examples", "Realistic workplace scenarios from Greek industries and organisations."),
         ("users", "olive", "Working across cultures", "Practical skills to work well in diverse, multicultural teams."),
         ("briefcase", "coral", "Local workplace context", "Shaped to the realities of Greek businesses, teams and customers."),
         ("pin", "teal", "Regional reach", f"Training across {COUNTRY}, including Athens, Thessaloniki, Patras and Heraklion, onsite or live online.")]
ltiles = [(str(N), "corporate training courses"), (str(len(CITIES)), f"places across {COUNTRY}")]
PIN = I("pin", 16)
sec("local", head(f"Built for organisations in {COUNTRY}", two("Corporate training in the", "Greek workplace"))
    + f'<div class="t2-la"><div class="t2-la__map"><p class="t2-la__eye">Across {COUNTRY}</p>{MAP.svg("gr-map", label=f"Map of {COUNTRY} showing {MAP.sentence()}")}'
      f'<ul class="t2-la__cities">{"".join(f"<li>{PIN}{x}</li>" for x in CITY4)}</ul>'
      f'<div class="t2-la__nums">{"".join(f"<span><b>{a}</b>{b}</span>" for a, b in ltiles)}</div></div>'
      '<ol class="t2-la__pts">' + "".join(f'<li{cv(t)}>{bic(i, t, 36)}<span><h3>{a}</h3><p>{b}</p></span></li>' for i, t, a, b in local) + "</ol></div>")

# ================================================================ §12 DELIVERY (the leadership page's Tweaks 3 B): number tiles + the promises in a tinted card
dsteps = [("target", "sky", "Understand", "Clarify your goals, challenges and team needs."),
          ("sliders", "olive", "Contextualise", "Shape the course to your industry, roles and workplace."),
          ("book", "coral", "Learn", "New knowledge, tools and frameworks from experienced facilitators."),
          ("tools", "teal", "Practise", "Discussions, exercises and role plays in a safe setting."),
          ("chart", "gold", "Apply", "Turn learning into action at work, with a clear plan.")]
expect = ["Practical, hands-on exercises", "Real workplace scenarios and cases", "Ready-to-use tools and templates", f"Onsite across {COUNTRY} or live online",
          "Active participation and team discussion", "Action planning for real impact", "A reply within 1 working day", "Every course can be contextualised"]
sec("delivery", head("A practical learning experience", two("How corporate training", "is delivered"))
    + '<ol class="t3-dn">' + "".join(f'<li class="klw-card"{cv(t)}><span class="t3-dn__n" aria-hidden="true">{k + 1:02d}</span>{bic(i, t, 38)}<h3>{nm}</h3><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(dsteps)) + "</ol>"
    + f'<div class="t3-dc"><div class="t3-dc__h">{bic("doc", "coral", 40)}<h3>What you can expect</h3><p>In every course</p></div><ul>{"".join(f"<li>{tk(20)}<span>{x}</span></li>" for x in expect)}</ul></div>')

# ================================================================ §13 FORMATS (the leadership page's Tweaks 4 B): duration cards 3 × 2, the delivery pills at the foot, one key benefit (two lines) + the card band
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
def chips(dl):
    return "".join(f'<span class="pt-chip pt-chip--{x}">{DEL[x]}</span>' for x in dl)
fmts = [("coffee", "sky", "Lunch and learn", "45–90 minutes", "Quick, focused learning for busy teams.", "ov", "High-impact, time-efficient learning that sparks action."),
        ("clock", "olive", "Half-day", "3–4 hours", "One focused skill with practical tools.", "ovb", "Practical learning with immediate relevance at work."),
        ("cal", "sky", "1-day", "6–7 hours", "Core skills and team development.", "ovb", "Builds skills, confidence and a clear plan for action."),
        ("cal", "olive", "2-day", "2 consecutive days", "In-depth learning, practice and action planning.", "ob", "Greater depth, more practice and stronger habits."),
        ("layers", "sky", "Multi-session", "3–8 sessions<small>e.g. weekly</small>", "Several courses combined into one programme.", "ovb", "Builds momentum, reinforces new habits and drives results."),
        ("sliders", "coral", "Custom programme", "Flexible<small>by design</small>", "Specific organisational goals and teams.", "ovb", "Fully tailored to your context, priorities and outcomes.")]
sec("formats", head("Match the format to the outcome", two("Corporate training", "formats"))
    + '<ul class="t4-fb">' + "".join(
        f'<li class="klw-card"{cvt(t)}><div class="t4-fb__top"><p class="t4-fb__du">{du}</p>{bic(i, t, 36)}</div><h3>{nm}</h3><p class="t4-fb__bf"><small>Best for</small>{bf}</p>'
        f'<p class="t4-fb__dl">{chips(dl)}</p><p class="t4-fb__kb">{tk(18)}<span>{kb_}</span></p></li>' for i, t, nm, du, bf, dl, kb_ in fmts) + "</ul>"
    + gband("signpost", "Not sure which format fits?", "Tell us about your goals, time available and audience, and we’ll help you choose the most effective format.", "Help me choose a format", ENQ))

# ================================================================ §14 STANDARD VS CUSTOMISED (the leadership page's pick A): split card, a coral "+" between; the 5 ways as cards; the outline button
std = ["<b>Clearly defined learning objectives</b> for every course and every group.", "<b>A research-based core</b> of proven models, tools and good practice.",
       "<b>High quality standards</b> for design, delivery and the learning experience.", "<b>A practical, interactive method</b> that keeps people engaged and applying.",
       "<b>Quality materials</b>, templates and tools participants keep and use."]
cus = ["<b>Company scenarios</b> and real business situations from your workplace.", "<b>Terminology and language</b> to match your industry, culture and ways of working.",
       "<b>Emphasis and audience level</b>, from new starters to managers.", "<b>Exercises</b> such as cases, discussions and role plays from your reality.",
       f"<b>Examples</b>, including relevant {DEMONYM} and international practice."]
ways = [("target", "sky", "Contextualise", "for your business"), ("users", "olive", "Personalise", "for your people"),
        ("pin", "coral", "Localise", f"for the {DEMONYM} context"), ("link", "sky", "Align", "with your goals"), ("chart", "olive", "Measure", "the impact")]
SUB_S, SUB_C = "A proven foundation that ensures quality, consistency and impact in every course.", "Targeted adjustments that make the course relevant to your people, business and goals."
sec("custom", head("Standard or tailored", two("What stays standard and", "what we customise"))
    + f'<div class="t2-xa"><div class="t2-xa__s"><div class="t2-xa__hd">{dic("layers", 40, "#093257")}<span><h3>What stays standard</h3><p>{SUB_S}</p></span></div><ul>{"".join(f"<li>{tk(20)}<span>{x}</span></li>" for x in std)}</ul></div>'
      f'<span class="t2-xa__plus" aria-hidden="true">+</span>'
      f'<div class="t2-xa__c"><div class="t2-xa__hd">{bic("sliders", "olive", 40)}<span><h3>What we customise</h3><p>{SUB_C}</p></span></div><ul>{"".join(f"<li>{tk(20)}<span>{x}</span></li>" for x in cus)}</ul></div></div>'
      '<p class="t2-xa__wl">How we tailor every course</p><ol class="t2-xa__ways">'
    + "".join(f'<li class="klw-card"{cv(t)}>{bic(i, t, 34)}<b>{nm}</b><span>{d}</span></li>' for i, t, nm, d in ways)
    + f'</ol><p class="t2-xa__btn">{ext(CUSTOM, "Discuss customised training " + I("arrow", 18), "pt-btn gr-obtn")}</p>')

# ================================================================ §15 FACILITATORS: 6 small cards in one row (icon · title · line · coloured foot line) + the italic line
crit = [("cap", "coral", "Subject expertise", "Deep knowledge of the course topic and good practice."),
        ("briefcase", "sky", "Workplace experience", "Real experience of the work your people do."),
        ("factory", "olive", "Industry relevance", "Examples and context that fit your sector."),
        ("lectern", "sky", "Facilitation skill", "Engaging, interactive sessions that keep people involved."),
        ("gear", "gold", "Practical application", "Tools and exercises participants can use at work."),
        ("layers", "teal", "Audience fit", "Matched to your participants’ level and roles.")]
sec("facilitators", head("Matched to your goals", two("The right expertise for", "the course"))
    + '<ul class="gr-facs">' + "".join(f"<li class='klw-card gr-fac'{cv(t)}>{bic(i, t, 40)}<h3>{a}</h3><p>{b}</p></li>" for i, t, a, b in crit) + "</ul>"
    + laurel(f"<em>We match facilitator expertise to the course objectives, participant level and the {DEMONYM} business context.</em>", "gr-line gr-facline"))

# ================================================================ §16 TESTIMONIALS: the 3 real knowlesti.sg reviews the leadership page quotes, word for word
revs = [("sky", "Alexandra Hospital", "Yes, since it covers highly practical communication techniques that you can use immediately in your daily customer interactions."),
        ("olive", "Singapore Police Force", "Yes, I definitely would. The program teaches you exactly how to approach closing deals and handle tough discussions with confidence."),
        ("gold", "Gammon Construction", "Yes, the communication strategies are practical enough to be used immediately in our everyday project work.")]
def rev(t, nm, q):
    f, _, w, h = LOGO[nm]
    return (f'<li class="klw-card pt-rv"{cv(t)}><span class="pt-rv__q" aria-hidden="true">“</span><blockquote>{q}</blockquote>'
            f'<p class="pt-rv__by"><span class="pt-rv__logo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
            f'<span><b>{nm}</b><small>Post-course feedback</small></span></p></li>')
sec("testimonials", head("Results in participants’ own words", two("What participants", "say"), "Written feedback from Knowles Training Institute participants, published word for word on our reviews page.")
    + '<ul class="pt-g3 pt-rvs">' + "".join(rev(*r) for r in revs) + "</ul>"
    + f'<p class="pt-more gr-line gr-more">{ext(REVIEWS, "Read all reviews " + I("arrow", 18), "pt-go")}</p>')

# ================================================================ §17 TRAINING IN PRACTICE (the leadership page's pick A): icon-headed cards, 4 labelled rows; illustrations, no results claimed
prac = [("factory", "sky", "Manufacturing: joining up production teams",
         "Production, quality and logistics teams work in silos, so the same problems pass between them.",
         "Supervisors and team members from each function, trained together in mixed groups.",
         "A teamwork and problem-solving programme with structured tools for joint decisions.",
         "Designed to help mixed teams work on real problems and agree how they hand work over."),
        ("coins", "olive", "Financial services: clearer reports and emails",
         "Long reports and unclear emails slow approvals and create rework between departments.",
         "Analysts, team leaders and managers who write for clients and decision-makers.",
         "Business writing and report writing workshops built on the organisation’s own documents.",
         "Designed to help participants rewrite live documents and share one set of templates."),
        ("headset", "coral", "Tourism & hospitality: one service standard",
         "Guest experience differs from shift to shift, and complaints take too long to resolve.",
         "Front-desk, food and beverage and guest-relations staff, with their supervisors.",
         "A customer service programme on service mindset, listening and handling difficult guests.",
         "Designed to help staff practise real complaint cases and agree one standard for every shift.")]
PROWS = [("target", "coral", "Challenge"), ("users", "teal", "Audience"), ("layers", "olive", "Solution"), ("monitor", "sky", "Application")]
def pdl(vals):
    return "".join(f"<div><dt>{bic(ri, rt, 22)}{rk}</dt><dd>{v}</dd></div>" for (ri, rt, rk), v in zip(PROWS, vals))
sec("practice", head("From course to workplace", two("Corporate training", "in practice"), "Examples of how a corporate training programme can be shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")
    + '<ul class="t2-pa3">' + "".join(f'<li class="klw-card t2-pc"{cv(t)}><div class="t2-pc__h" style="--tile:{tint(t)}"><span class="t2-pc__pill">Example programme</span>{sd(i, 88, INK, TONE[t], tint(t))}</div><h3>{nm}</h3><dl>{pdl(v)}</dl></li>'
                                      for i, t, nm, *v in prac) + "</ul>")

# ================================================================ §18 INSIGHTS: 5 cards in a row (icon · title · line), no links (no real articles)
ins = [("tools", "sky", "Skills fade without practice", "Learning sticks when people use it at work within days of the course."),
       ("target", "olive", "Focused beats general", "A practical course on one clear skill does more than a broad overview."),
       ("users", "gold", "Teams learn faster together", "Training a whole team builds a shared language and shared habits."),
       ("crown", "teal", "Managers make it stick", "When managers follow up, new skills become everyday practice."),
       ("pin", "coral", "Context changes application", f"Good practice travels, but how it is applied must reflect workplaces in {COUNTRY}.")]
sec("insights", head("Think before you train", two("Corporate training", "insights"))
    + '<ul class="pt-ins5">' + "".join(f"<li class='klw-card pt-ins'{cv(t)}>{bic(i, t, 38)}<h3>{a}</h3><p>{b}</p></li>" for i, t, a, b in ins) + "</ul>")

# ================================================================ §19 RELATED (the leadership page's pick A, a link list): the site's other KTI pages, 3 in one row (own layer)
rel = [("crown", "sky", f"Leadership Training Courses in {COUNTRY}", LEAD, "Every leadership course in one place, from first-time managers to senior leaders."),
       ("sliders", "olive", f"Customized Corporate Training in {COUNTRY}", CUSTOM, "A programme designed around your organisation, your people and your goals."),
       ("coffee", "coral", f"Lunch & Learn Talks in {COUNTRY}", LUNCH, "Short, high-impact talks for busy teams, delivered over lunch.")]
sec("related", head("More ways to train", two("Related training", "pages"))
    + '<ul class="t2-ra mc-ra3">' + "".join("<li>" + link(u, f'{bic(i, t, 36)}<span><h3>{a}</h3><p>{b}</p></span><span class="t2-ra__go">{I("arrow", 18)}</span>', "t2-ra__r", t) + "</li>"
                                         for i, t, a, u, b in rel) + "</ul>")

# ================================================================ §20 FAQ: exactly 10, two columns of five (no "Still have a question?" row, as the leadership page)
QA = [
 ("What is corporate training?", "Practical learning for employees, delivered for an organisation, that builds the skills people use at work: communication, customer service, teamwork, problem solving, leadership and more."),
 ("Which courses do you offer?", f"{N} courses in {NC} categories, from career and communication skills to sales, strategy tools and leadership. Use the course directory above to browse a category or search for a topic."),
 ("Who is corporate training for?", "Anyone in your organisation: new starters, front-line and support staff, specialists, team leaders and managers. Courses can run for one team or for groups from several departments."),
 ("How do I choose the right course?", "Start with the problem you want to solve and the people involved. Tell us about both through our Contact page and we will get back to you in less than 1 working day with the courses and format that fit."),
 ("Can you customise a course?", "Yes. Every course can be contextualised to your organisation’s training needs, with examples, scenarios and activities from your industry, and aligned to your goals. For a programme built entirely around you, see our customised corporate training."),
 ("Can several courses be combined into one programme?", "Yes. Courses from different categories can be combined into one programme over several sessions, for example communication, teamwork and customer service for a front-line team."),
 ("Is live online training as effective as onsite?", "Live online training is interactive, with facilitated discussion, breakout exercises and practice, and suits teams spread across locations. Onsite suits teams who can meet in one place; blended programmes combine both."),
 (f"Where and how is training delivered in {COUNTRY}?", f"Onsite at your premises, virtually (live online) or blended. Our courses are available both online and face to face in {len(CITIES)} places across {COUNTRY}, including Athens, Thessaloniki, Patras and Heraklion."),
 ("What happens after I contact you?", "We get back to you in less than 1 working day with questions or a first recommendation, then send a tailored proposal with the courses, format, duration and a quote for your team."),
 ("How long are the courses, and what affects the cost?", "From a half-day session to 5 days; multi-session programmes can run over several weeks. The cost depends on the format, the number of participants and how much customisation you need: send us your requirements for a tailored quote.")]
assert len(QA) == 10
def faq(k, q, a):
    return (f'<details class="klw-faq mc-faq" name="mc-faq"><summary><span class="mc-qn">{k:02d}</span><span>{q}</span><span class="mc-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Common questions", two("Frequently asked", "questions"), f"Quick answers about our corporate training courses in {COUNTRY}, from choosing a course to cost, duration and onsite delivery.")
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>",
    "klw-sec mc-faqsec")

# ================================================================ §21 CTA: navy band, copy left, the photo right; white + white-outline buttons; 4 points across the content width
cpts = [("book", f"{N} corporate courses"), ("target", "Practical and relevant"), ("medal", "Experienced facilitators"), ("monitor", "Onsite or live online")]
sec("cta", f'''<div class="pt-cta__ph pt-cta__ph--r" data-img="BG-01">{pic("BG-01", "65% 50%")}</div>
<div class="klw-wrap pt-cta__in"><p class="klw-eyebrow">Start the conversation</p><h2>Build a more capable team <span>across {COUNTRY}</span></h2>
<p>Tell us what needs to improve and get the right courses, format and starting point for your team.</p>
<div class="pt-btns pt-ctas"><a class="pt-btn pt-btn--fill" href="{CAT}">Explore all {N} courses</a><a class="pt-btn pt-btn--light" href="{ENQ}">Get a recommendation</a></div>
<ul class="pt-cpts gr-cpts">{"".join(f"<li>{dic(i, 30, '#072845')}<span>{x}</span></li>" for i, x in cpts)}</ul></div>''',
    "klw-sec pt-cta", wrap=False)

# ---------------------------------------------------------------- order and panels: the leadership page's 01–21; no enquiry section
ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="mc-([a-z]+)"', h).group(1)
assert [_id(h) for h in H1] == ORDER, [_id(h) for h in H1]
PANEL = {"what": "s", "problems": "b", "catalogue": "s", "compare": "b", "skills": "s", "local": "b", "formats": "s", "facilitators": "b",
         "practice": "s", "related": "b"}   # as the leadership page (its per-section solid tones, read with its stylesheet, cover them)
H1[:] = [h.replace('class="klw-sec', f'class="klw-sec pt-panel pt-panel--{PANEL[_id(h)]}', 1) if _id(h) in PANEL else h for h in H1]
for sid in ORDER[1:-1]:
    assert f"#mc-{sid}{{background:" in REFCSS, f"no section tone for #mc-{sid} in the leadership stylesheet"
_bands = [i for i, h in enumerate(H1) if 'class="klw-gband ' in h]
assert all(b - a >= 2 for a, b in zip(_bands, _bands[1:])), _bands   # U39


# ================================================================ this page's own layer (what the leadership page has no part for)
OWN = r"""
/* ---------------------------------------------------------------- corporate mother page (Greece, 2026-12-14): only what the leadership page has no part for */
.mc-page section[id]{scroll-margin-top:16px}
.admin-bar .mc-page section[id]{scroll-margin-top:48px}
/* Tweaks 1 (user: "klw-ccards in mc-compare must have their headers wrap to 2 lines only"): the stylesheet's 180px measure
   broke "Delivering Service Excellence" into three; 196px holds "Delivering Service" (182px) and "Service Excellence" (188px)
   on a line, and the name is clamped at two lines (two lines' room kept, so the four heads stay one height) */
.mc-page #mc-compare .klw-ccard__h b{max-width:196px;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;min-height:2.4em}
/* the leadership page's Tweaks 7 §2 rule (its text column = its cards' height, from its own shortened paragraphs) stretched this
   page's capability cards to its longer text: 48px empty in each card at 1440+ → the cards keep their own height, centred (as before) */
.mc-page #mc-what .klw-achieve{align-items:center}
.mc-page #mc-what .mc-caps{grid-template-rows:none;align-content:start}
/* Tweaks 1: the catalogue cards' Greek category tile (number · tile · name · arrow; phones ≤420px: a 22px tile beside the
   category line, the name under both at full width: a 40px tile column cut 76 of the 280 names at 320px, this cuts the same 2 as
   before the round, Dealing with Sexual Harassment… and Intercultural Communication…, at 320 only) */
.mc-page .mc-sprite{position:absolute;width:0;height:0;overflow:hidden}
.mc-page .mc-dir .pt-dir__c{grid-template-columns:auto auto minmax(0,1fr) auto}
.mc-page .mc-dir .mc-dci{display:block;align-self:center;width:44px;height:44px}
@container klw (max-width:420px){.mc-page .mc-dir .pt-dir__c{grid-template-columns:22px minmax(0,1fr) auto;grid-template-areas:"ic m go" "nm nm go";column-gap:8px;row-gap:6px;align-content:center}
 .mc-page .mc-dir .pt-dir__b{display:contents}.mc-page .mc-dir .mc-dci{grid-area:ic;width:22px;height:22px}
 .mc-page .mc-dir .pt-dir__m{grid-area:m;align-self:center;margin:0}.mc-page .mc-dir .pt-dir__c b{grid-area:nm}.mc-page .mc-dir .pt-dir__go{grid-area:go}}
@container klw (max-width:340px){.mc-page .mc-dir .pt-dir__c b{font-size:15.5px}}
/* category chips where the leadership page shows level chips: its chip's shape, the category's tone */
.mc-page .mc-cat{background:color-mix(in srgb,var(--c) 15%,#fff);color:color-mix(in srgb,var(--c) 70%,#000)}
.mc-page .mc-inl{font-weight:700;color:@deep@!important;text-decoration:underline;text-underline-offset:3px}
/* the directory at 280 courses: 15 category buttons set the list's height, 8 rows of cards a page (2 columns), 9 in one column */
.mc-page .mc-dir .pt-dir__list{--rows:8;grid-template-rows:repeat(8,minmax(0,1fr))}
.mc-page .mc-dir .pt-dir__n{width:46px;font-size:20px}
.mc-page .mc-dir .pt-dir__c b{font-size:17px}
.mc-page .mc-dir .pt-dir__pgt{display:grid;place-items:center;min-width:128px;height:42px;padding:0 12px;border:1px solid #cfdbe7;border-radius:10px;background:#fff;font-size:15px;font-weight:700;color:@deep@;white-space:nowrap}
.mc-page .pt-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@container klw (max-width:1100px){.mc-page .mc-dir .pt-dir__list{--rows:9;grid-template-rows:repeat(9,minmax(0,1fr))}}
@container klw (max-width:820px){.mc-page .mc-dir .pt-dir__list{--rows:8;grid-template-rows:none;grid-auto-rows:96px}}
@container klw (max-width:767px){
 .mc-page .mc-dir .pt-dir__areas{display:flex;flex-wrap:nowrap;gap:8px;padding:2px 2px 8px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin}
 .mc-page .mc-dir .pt-dir__areas>li{flex:none;scroll-snap-align:start}
 .mc-page .mc-dir .pt-dir__a{width:auto;height:auto;grid-template-columns:auto auto;white-space:nowrap}
 .mc-page .mc-dir .pt-dir__c b{font-size:16.5px}}
@container klw (max-width:420px){.mc-page .mc-dir .pt-dir__list{grid-auto-rows:104px}}
/* §19: three related pages in one row (the leadership list has six in two columns) */
.mc-page .t2-ra.mc-ra3{grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:none;grid-auto-flow:row}
.mc-page .t2-ra.mc-ra3::before{display:none}
.mc-page .t2-ra.mc-ra3>li{border-top:0!important;margin:0;padding:0 24px}
.mc-page .t2-ra.mc-ra3>li+li{border-left:1px solid #efe7da}
@container klw (max-width:900px){.mc-page .t2-ra.mc-ra3{grid-template-columns:minmax(0,1fr)}
 .mc-page .t2-ra.mc-ra3>li{margin:0 22px;padding:0}
 .mc-page .t2-ra.mc-ra3>li+li{border-left:0;border-top:1px solid #efe7da!important}}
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
/* the course directory (categories · search · pages), at 280 courses: overlapping categories, search over every course, numbers per view,
   numbered pages up to 9, "Page n of N" beyond, the old hub's tab links */
var sec=document.getElementById('mc-catalogue'),dir=sec&&sec.querySelector('.pt-dir');if(!dir)return;
var list=dir.querySelector('.pt-dir__list'),items=[].slice.call(list.children),as=[].slice.call(dir.querySelectorAll('.pt-dir__a')),
 q=dir.querySelector('.pt-dir__q'),cnt=dir.querySelector('.pt-dir__cnt'),empty=dir.querySelector('.pt-dir__empty'),pp=dir.querySelector('.pt-dir__pp'),pg=dir.querySelector('.pt-dir__pg'),
 pv=dir.querySelector('.pt-dir__prev'),nx=dir.querySelector('.pt-dir__next'),cat='all',page=0,hits=items;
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
  var ks=li.getAttribute('data-cat').split(' '),cn=li.getAttribute('data-cn').split('|'),j=cat==='all'?0:Math.max(0,ks.indexOf(cat));li.querySelector('.pt-dir__m small').textContent=cn[j];var u=li.querySelector('.mc-dci use');if(u)u.setAttribute('href','#mc-gi-'+ks[j]);});
 page=0;cnt.textContent=hits.length;empty.hidden=hits.length!==0;
 as.forEach(function(b){var on=b.getAttribute('data-cat')===cat,side=b.closest('.pt-dir__areas');b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');
  if(on&&side.scrollWidth>side.clientWidth+4)side.scrollTo({left:b.parentNode.offsetLeft-side.offsetLeft-8,behavior:'smooth'});});show();}
function pick(c){if(!as.some(function(b){return b.getAttribute('data-cat')===c;}))return;cat=c;q.value='';apply();}
as.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');apply();});});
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

CSS = REFCSS.strip() + "\n" + OWN

# ---------------------------------------------------------------- write: ONE html widget (no form: kti.elEncode takes a page without markers as one HTML widget)
page = FONTS + f"<style>{CSS}</style>\n" + '<div class="mc-page klw kaf" data-site-footer>\n' + "\n".join(H1) + "\n</div>\n" + JS + "\n"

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
for h in re.findall(r'href="(#[^"]+)"', body):
    assert h[1:] in ids, h
assert len(re.findall(r'class="pt-dir__c pt-dir__c--a"', body)) == N
assert sorted(int(k["tab"]) for k in CATS) == sorted(int(f"192{n}") for n in range(1, 15))
assert not re.search(r"[\w.]+@(?!knowlesti\.sg)[\w-]+\.\w+", body), "only contact@knowlesti.sg"
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {N} courses in {NC} categories · look from {os.path.relpath(REF, ROOT)} · "
      f"{len(H1)} sections ({', '.join(map(_id, H1))})")
