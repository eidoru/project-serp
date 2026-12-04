#!/usr/bin/env python3
"""Seychelles · Corporate mother page ("Corporate Training Courses in Seychelles", products/motherpages-corporate).

  python3 -I countries/Seychelles/motherpages-corporate/build-page.py [out.html]
  default out: shared/tools/.bridge/out/seychelles-motherpages-corporate.html

Stage 2 redo, 2026-12-04. User, on the first build (the leadership starter's look recoloured): "This does not match the
look and feel of the Seychelles's leadership page at all. You overfitted Afghanistan's look and applied it to other
country pages. Can you retry again, but this time, you actually followed Seychelles's leadership page look and design?"
So this builder does NOT use kti_mother / the leadership starter. The LOOK is the live Seychelles leadership page itself
(post 10624, one Elementor HTML widget, root .sc2, classes sc2- / sl-), read at build time from
countries/Seychelles/motherpages-leadership/reference-10624.html: its two stylesheets, its icon sprite and its FAQ
script are taken from there as they are (never copied into this file), and every section below uses that page's own
markup for the same part (the hero, fact strip, tiles, challenge cards, featured cards, course directory, who-it's-for,
compare table, journey, skills, applications, local context, flow, formats table, standard vs customised, facilitators,
reviews, related cards, FAQ, CTA band) with the corporate words of section-map.md. The enquiry block is the same
family's "Get in touch" block (.ct-g: form card + side cards; its Forminator styles are in the same stylesheet).
This page's own layer (OWN) holds only what the leadership page has no part for: the 280-course directory (Nigeria's
layout in this page's parts, Tweaks 1), a scroll offset, the enquiry side and the phone field's dial code.
Elementor: three widget parts joined by markers (kti.elCreate / kti.elPut); each part has its own `mc-page sc2` wrapper,
the first with data-site-footer (the site's own footer).
"""
import html as H_, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks

S = kb.site(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
CUSTOM = S.url("customized page")
LUNCH = S.url("lunch talks hub")
LEAD = SITE + "/leadership-training-courses-in-seychelles/"     # page 10624 (DOMAIN.md has no leadership part on this site)
FORM_ID = S.number("enquiry form id")
CITIES = [c.strip() for c in re.sub(r"\(\d+\).*", "", S.field("cities")).split(":", 1)[1].split(",")]
ENQ, CAT = "#mc-enquire", "#mc-catalogue"

# ---------------------------------------------------------------- the leadership page (the look): read, never copied
REF = os.path.join(ROOT, "countries", "Seychelles", "motherpages-leadership", "reference-10624.html")
_ref = open(REF, encoding="utf-8").read()
_w0 = _ref.index('<div class="sc2">')
REF_CSS = re.findall(r"<style\b[^>]*>.*?</style>", _ref[:_w0], re.S)
assert len(REF_CSS) == 2 and ".sc2{" in REF_CSS[0].replace(" ", "") and 'id="sl-css"' in REF_CSS[1], "reference: the two stylesheets"
_sv = _ref.rindex('<svg width="0" height="0"', 0, _w0)
SPRITE = _ref[_sv:_ref.index("</svg>", _ref.rindex("</symbol>", 0, _w0)) + 6]
SYMBOLS = set(re.findall(r'<symbol id="([^"]+)"', SPRITE))
FAQ_JS = re.findall(r"<script>(.*?)</script>", _ref[_w0:], re.S)
FAQ_JS = next(s for s in FAQ_JS if "faq-g" in s)
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet">')

# the leadership page's six tones: --hc / --hd (rgb) and the t-<tone> class
TONE = {"teal": ("15,139,141", "11,111,115"), "coral": ("232,85,63", "196,61,40"), "amber": ("217,139,20", "163,99,4"),
        "violet": ("108,92,231", "84,68,200"), "blue": ("42,118,201", "30,92,165"), "green": ("47,145,80", "31,112,58")}


def I(name, cls="i"):
    assert name in SYMBOLS, f"no icon {name} in the leadership page's sprite"
    return f'<svg class="{cls}" aria-hidden="true"><use href="#{name}"/></svg>'


def hc(t, d=False):
    return f' style="--hc:{TONE[t][0]}' + (f';--hd:{TONE[t][1]}"' if d else '"')


def A(url, inner, cls="", style=""):
    c = f' class="{cls}"' if cls else ""
    if url.startswith("#"):
        return f'<a{c} href="{url}"{style}>{inner}</a>'
    return f'<a{c} href="{url}" target="_blank" rel="noopener"{style}>{inner}</a>'


def head(sid, kick, h2, lead=None, lead_cls="lead"):
    return (f'<div class="head"><span class="rule"></span><span class="kick">{kick}</span></div>\n<h2 id="mc-h-{sid}">{h2}</h2>\n'
            + (f'<p class="{lead_cls}">{lead}</p>\n' if lead else ""))


def band(icon, title, line, btn=None, href=None, cls="card sl-band"):
    b = A(href, f"{btn} {I('sc2-arrow')}", "btn p") if btn else ""
    return f'<div class="{cls}"><span class="it t-coral">{I(icon)}</span><div><h3>{title}</h3><p class="t">{line}</p></div>{b}</div>'


H1, H2 = [], []
H = H1
def sec(sid, cls, body, labelled=None):
    H.append(f'<section class="{cls}" id="mc-{sid}" aria-labelledby="{labelled or "mc-h-" + sid}">\n<div class="w">\n{body}\n</div>\n</section>')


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
    CATS.append(dict(key=key, name=m.group(1), tab=t.group(1) if t else "", line=t.group(2) if t else "", courses=cs))
N, NC = len(BY_URL), len(CATS)
BY_NAME = {c["name"]: c for c in BY_URL.values()}
def C(name):
    return BY_NAME[name]
def U(name):
    return C(name)["url"]

# each category: its tone and pill icon (the leadership directory's area chips and pills, one tone per area)
CAT_LOOK = {"Career Skills": ("teal", "sl-brief"), "Communication Skills": ("coral", "sc2-chat"),
            "Conflict Resolution & Mediation": ("violet", "sl-hand"), "Customer Service": ("amber", "sl-headset"),
            "Facilitation, Teaching & Learning": ("blue", "sl-pres"), "Leadership": ("green", "sl-mountain"),
            "Mentoring & Coaching": ("teal", "sl-sprout"), "Marketing": ("coral", "sc2-share"),
            "Organisational Skills": ("violet", "sl-clip"), "Personal Development": ("amber", "sc2-bulb"),
            "Problem Solving & Decision Making": ("blue", "sl-puzzle"), "Sales": ("green", "sc2-tag"),
            "Strategy Tools": ("teal", "sl-compass"), "Teamwork & Collaboration": ("coral", "sc2-users")}
for k in CATS:
    k["tone"], k["icon"] = CAT_LOOK[k["name"]]
CATBY = {k["key"]: k for k in CATS}

# ---------------------------------------------------------------- photos (stand-ins: section-map.md → Photos)
# Tweaks 1 (user, 2026-12-04): "Find a better hero image and fix the blur" → the 1254px square 12293 was stretched over a
# 1440–1920px wide hero; 12302 (2560 × 918, a facilitator leading a workshop) is wider than the hero at every width, with
# WordPress's own sizes as a srcset. "Find a better image in Local Relevance" → 12280 (two professionals, Mahé hills and
# the marina behind) instead of the La Digue beach. IMG-04: the photo of enquiry side Option B (Tweaks 1 options).
PHOTOS = {"IMG-01": ("2026/11/21st-century-skills-seychelles-hero-v2-scaled.webp", 12302, 2560, 918),                # hero
          "IMG-02": ("2026/11/customised-corporate-training-seychelles-tailoring-session.webp", 12281, 1254, 1254),  # CTA band
          "IMG-03": ("2026/11/customised-corporate-training-seychelles-programme-options.webp", 12280, 1536, 1024),  # local
          "IMG-04": ("2026/11/customised-corporate-training-seychelles-proposal-review.webp", 12282, 1536, 1024)}   # enquiry option B
SRCSET = {"IMG-01": ("2026/11/21st-century-skills-seychelles-hero-v2-1536x551.webp 1536w, 2026/11/21st-century-skills-seychelles-hero-v2-2048x735.webp 2048w, "
                     "2026/11/21st-century-skills-seychelles-hero-v2-scaled.webp 2560w", "100vw")}
# Stage 4: a final photo is (file, media id, width, height, alt) and gets data-media; a stand-in (no alt) gets data-standin
def img(slot, hero=False, pos=None):
    src, mid, w, h, *alt = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    st = f' style="object-position:{pos}"' if pos else ""
    a = f'alt="{alt[0]}" data-media="{mid}"' if alt else f'alt="" data-standin="{mid}"'
    ss = ""
    if slot in SRCSET:
        ss = ' srcset="' + ", ".join(UP + x.strip() for x in SRCSET[slot][0].split(",")) + f'" sizes="{SRCSET[slot][1]}"'
    return f'<img src="{UP}{src}"{ss} width="{w}" height="{h}" {a} {load} decoding="async"{st}>'
LOGOS = {"FrieslandCampina Development Centre AMEA Pte Ltd": "2026/11/frieslandcampina-logo.webp",    # 12267
         "ITOL ASIA": "2026/11/itol-asia-logo.webp", "Nanyang Polytechnic": "2026/11/nanyang-polytechnic-logo.webp"}  # 12268, 12269

# ================================================================ 1 HERO (the leadership hero + its fact strip)
facts = [("teal", "sc2-book", f"{N} Courses", f"Across {NC} categories"), ("coral", "sc2-users", "New Starters to Leaders", "Every level of your organisation"),
         ("teal", "sc2-laptop", "Online or Face to Face", "Short workshops to multi-day programmes"), ("amber", "sc2-target", "Customised to You", "Contextualised to your organisation")]
H.append(f'''<section class="hero sl-hero" id="mc-hero" aria-labelledby="mc-h1">
<div class="hero-pic sl-heropic" data-img="IMG-01">{img("IMG-01", hero=True, pos="70% 50%")}</div>
<div class="w">
<div class="hero-g">
<div>
<div class="head"><span class="rule"></span><span class="kick">Knowles Training Institute</span></div>
<h1 id="mc-h1">Corporate Training Courses in {COUNTRY}</h1>
<p class="sub">Build skilled teams. Drive real business results.</p>
<p class="lead">Practical corporate training for every level of your organisation, from communication and customer service to leadership, sales and strategy, delivered online or face to face in {COUNTRY}.</p>
<div class="btns">
{A(CAT, f"Browse All Courses {I('sc2-arrow')}", "btn p")}
{A(ENQ, "Request a Proposal", "btn o")}
</div>
</div>
</div>
</div>
<div class="w sl-factsw"><div class="sl-facts">
''' + "\n".join(f'<div class="sl-fact"{hc(t, True)}>{I(i)}<div><b>{a}</b><span>{b}</span></div></div>' for t, i, a, b in facts) + "\n</div></div>\n</section>")

# ================================================================ 2 WHAT IS (text + four tiles, the strip, the courses link)
tiles = [("teal", "sc2-book", "Core Skills", "Communication, writing and the everyday skills of work."),
         ("coral", "sc2-users", "Teamwork", "Collaboration and handling conflict in a constructive way."),
         ("amber", "sl-headset", "Customer Focus", "Service, sales and marketing that win and keep customers."),
         ("blue", "sc2-chart", "Lead &amp; Improve", "Leadership, strategy and projects that improve the work.")]
strip = [("teal", "sc2-target", "Best for", "Organisations of all sizes, from one team to every department."),
         ("amber", "sc2-chart", "Common goals", "Skilled people, better service and stronger performance."),
         ("violet", "sl-layers", "Course range", f"{N} courses in {NC} categories, from career skills to strategy tools."),
         ("coral", "sc2-clock", "Duration", "Short workshops to multi-day programmes."),
         ("blue", "sc2-laptop", "Delivery", f"Onsite in {COUNTRY}, at an arranged venue, or live online."),
         ("green", "sc2-gear", "Customisation", "Contextualised to your organisation&rsquo;s training needs.")]
sec("what", "sec pale", head("what", "About corporate training", "What is corporate training for organisations?") + f'''<div class="sl-what">
<div class="sl-what__t">
<p class="body">Corporate training develops the skills your people use every day: how they communicate, serve customers, work in teams, solve problems and lead.</p>
<p class="body">Each course is practical and interactive, built around realistic workplace situations, so participants leave with tools they can use the next working day.</p>
<p class="body">It supports every level of your organisation, from new starters and front-line teams to specialists, managers and senior leaders.</p>
</div>
<div class="sl-tiles">''' + "".join(f'<div class="card sl-tile sl-h"{hc(t)}><span class="it t-{t}">{I(i)}</span><div><h3>{a}</h3><p class="t">{b}</p></div></div>' for t, i, a, b in tiles)
    + "</div>\n</div>\n<ul class=\"card sl-strip\">" + "".join(f'<li><span class="it sm t-{t}">{I(i)}</span><div><b>{a}</b><span>{b}</span></div></li>' for t, i, a, b in strip)
    + f'</ul>\n<p class="sl-avail">{A(CAT, I("sc2-book") + f"<span>Available courses: {N} courses across {NC} categories</span>")}</p>')

# ================================================================ 3 CHALLENGES (the leadership "what are you trying to fix" cards → a real course each)
WAVE = ('<svg class="sl-xc__wv" viewBox="0 0 400 34" preserveAspectRatio="none" aria-hidden="true"><path d="M0 14C70 2 150 0 220 11s130 21 180 6V34H0z" fill="#fff" fill-opacity=".55"/>'
        '<path d="M0 22C80 9 160 9 240 19s120 13 160 2V34H0z" fill="#fff"/></svg>')
def xc(t, tag, icon, h3, line, btn, url):
    return (f'<div class="card sl-xc sl-h"{hc(t, True)}><div class="sl-xc__top"><span class="sl-xc__tag">{tag}</span><span class="sl-xc__art">{I(icon)}{I("sl-spark", "i sl-xc__sp")}</span>{WAVE}</div>'
            f'<div class="sl-xc__b"><h3>{h3}</h3><p class="t">{line}</p>' + A(url, f"<span>{btn}</span>{I('sc2-arrow')}", "sl-xc__btn") + "</div></div>")
probs = [("teal", "Communication", "sc2-doc", "Our emails and reports are long, and nobody acts on them.", "Write clear, concise messages that get read, understood and acted on.", "Writing Effective Emails"),
         ("amber", "Customer Service", "sl-headset", "Complaints are rising and staff don&rsquo;t know how to respond.", "Give front-line teams the words and the calm to turn complaints around.", "Handling Difficult Customers"),
         ("violet", "Teamwork", "sc2-users", "Teams work in silos and pass problems between departments.", "Improve how teams share information, plan together and solve problems.", "Teamwork Communication"),
         ("coral", "Productivity", "sc2-clock", "Everyone is busy, yet deadlines still slip and priorities blur.", "Build habits for planning, prioritising and finishing what matters.", "Personal Productivity"),
         ("blue", "Workplace Conflict", "sl-hand", "Tension between colleagues is draining the team&rsquo;s energy.", "Handle disagreement early, fairly and constructively, before it escalates.", "Dealing with Workplace Conflict"),
         ("green", "New Managers", "sl-mountain", "Your best people were promoted but have never managed.", "Build the confidence to delegate, give feedback and lead a team.", "Learning to Lead")]
sec("problems", "sec", head("problems", "Common workplace challenges", "What are you trying to improve in your team?",
        f"Common challenges we help organisations in {COUNTRY} solve, with practical, results-focused training.")
    + '<div class="g3 sl-fixes sl-xcs">' + "".join(xc(t, g, i, p, l, f"Take {c}", U(c)) for t, g, i, p, l, c in probs) + "</div>\n"
    + band("sl-compass", "Not sure which course is right?", "Tell us about your team&rsquo;s goals and challenges, and we&rsquo;ll recommend the most relevant courses for your organisation.", "Get a Recommendation", ENQ))

# ================================================================ 4 POPULAR (the leadership featured cards, real courses)
HILLS = ('<svg class="sl-fc__hills" viewBox="0 0 300 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30C50 14 95 16 140 27s100 17 160-5V60H0z" fill="#17a7a3" fill-opacity=".8"/>'
         '<path d="M0 42C60 30 120 32 170 40s90 11 130-2V60H0z" fill="#e8553f"/><path d="M0 51C70 45 140 46 200 51s70 4 100 0V60H0z" fill="#c9442f"/></svg>')
pop = [("coral", "Business Writing", "sc2-doc", "Clear, concise writing that gets read and acted on."),
       ("amber", "Delivering Service Excellence", "sl-headset", "Service standards customers notice and remember."),
       ("teal", "Time Management", "sc2-clock", "Plan, prioritise and protect time for the work that matters."),
       ("violet", "Project Management Skills", "sl-clip", "Plan, run and deliver projects on time and on budget."),
       ("blue", "Team Building", "sc2-users", "Build trust and stronger working relationships in a team."),
       ("green", "Sales Skills", "sl-hand", "Prospect, present and close with a proven sales process.")]
def fc(t, c, icon, d):
    k = CATBY[C(c)["cats"][0]]
    inner = (f'<span class="sl-fc__ban"><span class="sl-fc__pill"><span class="sl-fc__dot">{I(k["icon"])}</span>{k["name"]}</span>'
             f'<span class="sl-fc__art">{I(icon)}{I("sl-spark", "i sl-fc__sp")}</span>{HILLS}</span>'
             f'<span class="sl-fc__b"><h3>{c}</h3><span class="sl-fc__d">{d}</span><span class="sl-fc__meta">{I("sc2-laptop")}Online or face to face</span>'
             f'<span class="sl-fc__go">View Course {I("sc2-arrow")}</span></span>')
    return A(U(c), inner, "card sl-fc sl-h", hc(t, True))
sec("popular", "sec pale", head("popular", "Popular courses", "Popular Corporate Training Courses",
        f"Six courses organisations in {COUNTRY} ask for most, across writing, service, productivity, projects, teamwork and sales.")
    + '<div class="g3 sl-feats">' + "".join(fc(*p) for p in pop) + "</div>")

# ================================================================ 5 COURSE DIRECTORY
# Tweaks 1 (user, 2026-12-04): "Replace the course directory with the one in Nigeria's motherpages-corporate. The current
# pill implementation for the categories look cramped." → Nigeria's layout (countries/Nigeria/motherpages-corporate:
# the categories as a list on the left with their counts, every course once in an A–Z numbered list paged sideways,
# ROWS rows on wide screens, search beside the heading, dots up to 9 pages, "Page n of N" beyond; phones: the categories
# one scrolling row) drawn in this page's parts and colours (sl-search, sl-prev / sl-next, sl-pdot, sl-status, tones).
ROWS = max(8, round((NC + 1) * 0.75))       # the category list sets the list's height (Nigeria: 15 buttons = 11 rows)
side = (f'<li><button type="button" class="mc-fb is-on" data-g="all" aria-pressed="true"{hc("teal")}>{I("sl-layers")}<span>All courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="mc-fb" data-g="{k["key"]}" data-tab="{k["tab"]}" aria-pressed="false"{hc(k["tone"])}>'
                  f'{I(k["icon"])}<span>{k["name"]}</span><b>{len(k["courses"])}</b></button></li>' for k in CATS))
def crow(c):
    a = A(c["url"], f'<span class="mc-n"></span><span class="mc-t">{c["name"]}</span><i aria-hidden="true"></i>', "mc-c")   # arrow drawn in CSS (280 inline svgs = 65 KB)
    return f'<li data-g="{" ".join(c["cats"])}">' + a.replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>"
crows = "".join(crow(c) for c in sorted(BY_URL.values(), key=lambda c: c["name"].lower()))
sec("catalogue", "sec", '<div class="mc-headrow"><div>' + head("catalogue", "Course directory", "Browse All Corporate Training Courses",
        f"Every corporate training course we run in {COUNTRY}, A to Z. Choose a category or search, then open any course to see its objectives, outline and delivery options.")
    + f'''</div>
<form class="sl-search" role="search"><label class="sl-sr" for="mc-q">Search the {N} courses</label>{I("sc2-search")}<input id="mc-q" class="sl-q" type="search" placeholder="Search courses..." autocomplete="off"><button type="submit">Search</button></form></div>
<div class="mc-dir"><ul class="mc-side" aria-label="Course categories">{side}</ul>
<div class="mc-listwrap"><ol class="mc-list" tabindex="0" aria-label="Corporate training courses" data-rows="{ROWS}">{crows}</ol>
<div class="mc-pager"><p class="sl-status" aria-live="polite">Showing <b class="sl-count">{N}</b> of {N} courses</p><div class="mc-arr"><button type="button" class="sl-prev" aria-label="Previous courses" disabled>{I("sl-chevl")}</button><span class="mc-dots" role="group" aria-label="Pages of courses"></span><button type="button" class="sl-next" aria-label="Next courses">{I("sl-chevr")}</button></div></div>
<p class="sl-empty" hidden>No course matches your search. <button type="button" class="sl-reset">Show all {N} courses</button></p></div></div>''')

# ================================================================ 6 WHO IT'S FOR (three audiences, three real courses each)
whos = [("teal", "sc2-users", "For Every Employee", "Strong foundations: the everyday skills that make work clearer, faster and more professional.",
         ["Active Listening", "Business Etiquette", "Goal Setting Skills"]),
        ("amber", "sl-headset", "For Teams &amp; Front-Line Staff", "Work better together and serve customers well, in the office, on the floor or online.",
         ["Team Building", "Resolving Team Conflict", "Delivering Service Excellence"]),
        ("violet", "sc2-star", "For Managers &amp; Leaders", "Lead people, manage performance and steer change across the organisation.",
         ["Transforming a Manager to Leader", "Performance Management", "Leading Effective Change"])]
def who(t, i, h3, p, cs):
    ol = "".join(f"<li><span>{k + 1}</span>" + A(U(c), c) + "</li>" for k, c in enumerate(cs))
    return f'<div class="card sl-who sl-h"{hc(t)}><div class="sl-who__h t-{t}"><span class="it t-{t}">{I(i)}</span><div><h3>{h3}</h3><p class="t">{p}</p></div></div>\n<ol>{ol}</ol></div>'
sec("pathways", "sec pale", head("pathways", "Where to start", "Who It&rsquo;s For and Where to Start",
        "Find the right starting point for every group in your organisation, from new starters to senior managers. Leaders and managers also have their own page: "
        + A(LEAD, f"Leadership Training Courses in {COUNTRY}") + ".")
    + '<div class="g3 sl-whos">' + "".join(who(*w) for w in whos) + "</div>")

# ================================================================ 7 COMPARE (the leadership compare table; first row = the category)
cmp = [("teal", "sc2-doc", "Business Writing", "When reports, emails and proposals are long or unclear.", "Write clear, concise documents that get read and acted on.", "Anyone who writes at work."),
       ("amber", "sl-headset", "Delivering Service Excellence", "When service is uneven or complaints are rising.", "Set service standards customers notice and remember.", "Front-line and customer-facing teams."),
       ("violet", "sc2-clock", "Time Management", "When deadlines slip and priorities blur.", "Plan, prioritise and protect time for the work that matters.", "Busy professionals at any level."),
       ("coral", "sc2-bulb", "Creative Problem Solving Skills", "When the usual fixes no longer work.", "Generate and test fresh ideas to solve stubborn problems.", "Teams facing recurring problems.")]
rowsdef = [("teal", "sl-layers", "Category", [CATBY[C(c[2])["cats"][0]]["name"] for c in cmp]), ("coral", "sc2-cal", "When to choose", [c[3] for c in cmp]),
           ("violet", "sc2-target", "Main purpose", [c[4] for c in cmp]), ("amber", "sc2-users", "Best for", [c[5] for c in cmp])]
sec("compare", "sec", head("compare", "Compare", "Compare Popular Courses",
        "See how four of our most requested courses differ, so you can choose the best fit for your team&rsquo;s goals, challenges and experience.")
    + '<div class="card sl-cmp"><table>\n<thead><tr><td></td>' + "".join(f'<th scope="col" class="t-{t}">' + A(U(c), f"{I(i)}<span>{c}</span>") + "</th>" for t, i, c, *_ in cmp)
    + "</tr></thead>\n<tbody>" + "".join(f'<tr><th scope="row"><span class="sl-rh"><span class="it sm t-{t}">{I(i)}</span>{nm}</span></th>' + "".join(f"<td>{v}</td>" for v in vals) + "</tr>"
                                       for t, i, nm, vals in rowsdef) + "</tbody>\n</table></div>")

# ================================================================ 8 JOURNEY (the leadership steps + outcomes card)
jsteps = [("teal", "Assess", "Find the skills your teams need most and where the gaps are."),
          ("amber", "Build", "Strengthen core skills: communication, productivity and professional effectiveness."),
          ("coral", "Collaborate", "Work better together across teams, functions and with customers."),
          ("violet", "Apply", "Use the new tools on real work, with practice, feedback and follow-up."),
          ("green", "Sustain", "Turn new skills into habits that keep improving after the course.")]
outcomes = ["Clearer, more confident communication across teams.", "More consistent service for customers and colleagues.",
            "Better planning, prioritising and on-time delivery.", "Stronger teamwork and fewer problems passed between teams.",
            "Sounder decisions, based on evidence rather than habit.", "Skills that keep growing through practice and feedback."]
sec("journey", "sec pale", head("journey", "Step by step", "The Capability Development Journey",
        "A structured, practical journey that builds capability step by step, from strong everyday skills to lasting improvement across the organisation.")
    + '<div class="sl-jour">\n<ol class="sl-steps">' + "".join(f'<li{hc(t)}><span class="sl-dot t-{t}">{k + 1}</span><b class="t-{t}">{nm}</b><p>{d}</p></li>' for k, (t, nm, d) in enumerate(jsteps))
    + f'</ol>\n<div class="card sl-out"><h3><span class="it sm t-teal">{I("sc2-target")}</span>What organisations work towards</h3><ul>'
    + "".join(f"<li>{I('sc2-check')}{o}</li>" for o in outcomes) + "</ul></div>\n</div>")

# ================================================================ 9 SKILLS (the leadership skill cards; tags = the pathways' three groups)
skills = [("teal", "sc2-chat", "Core Skills", "Communication", "Speak, write and present with clarity, and listen so people feel heard."),
          ("teal", "sc2-clock", "Core Skills", "Productivity", "Plan, prioritise and manage time and energy for the work that matters."),
          ("amber", "sc2-users", "Team Skills", "Collaboration", "Build trust, share information and solve problems together across teams."),
          ("amber", "sl-heart", "Team Skills", "Customer Focus", "Understand customer needs, handle complaints and serve with consistency."),
          ("violet", "sl-puzzle", "Leadership", "Problem Solving", "Analyse problems, weigh options and make sound decisions with confidence."),
          ("violet", "sl-mountain", "Leadership", "Leading People", "Lead and motivate teams, give feedback and steer change at every level.")]
sec("skills", "sec", head("skills", "What participants build", "Skills &amp; Capabilities Developed")
    + '<div class="g3 sl-skills">' + "".join(f'<div class="card sl-skill sl-h"{hc(t)}><span class="it t-{t}">{I(i)}</span><div><span class="sl-tag t-{t}">{g}</span><h3>{nm}</h3><p class="t">{d}</p></div></div>' for t, i, g, nm, d in skills) + "</div>\n"
    + band("sl-rocket", "From Knowledge to Capability", "Practical, hands-on training that helps people apply what they learn at work, for their team and your organisation.",
           f"Explore All {N} Courses", CAT, "card sl-band sl-band--teal"))

# ================================================================ 10 APPLICATIONS (the leadership function cards, each with a real course)
apps = [("teal", "sc2-gear", "Operations", ["Run meetings and processes that work", "Solve problems with structured tools", "Improve productivity and quality", "Write clear procedures and reports"], "Writing a Standard Operating Procedure"),
        ("violet", "sc2-chart", "Sales &amp; Marketing", ["Build a repeatable sales process", "Negotiate and close with confidence", "Plan campaigns and market online", "Present and persuade clearly"], "Consultative Selling"),
        ("coral", "sl-headset", "Customer Service", ["Deliver consistent service standards", "Handle complaints and difficult customers", "Listen and respond with empathy", "Build loyalty and repeat business"], "Customer Service Skills"),
        ("amber", "sl-heart", "HR &amp; People Teams", ["Onboard and develop new staff", "Manage performance and feedback", "Build inclusive, respectful workplaces", "Train the trainers in-house"], "Employee Onboarding"),
        ("blue", "sl-clip", "Project Teams", ["Plan and deliver projects on time", "Collaborate across functions", "Manage stakeholders and risks", "Keep teams aligned and productive"], "Project Management Skills"),
        ("green", "sl-mountain", "Management", ["Lead and motivate teams", "Coach and give feedback", "Make sound decisions", "Lead change and strategy"], "Performance Management")]
sec("applications", "sec pale", head("applications", "Across your organisation", "Workplace Applications",
        "Our corporate training helps every function apply new skills to its own challenges, improving performance and collaboration across the organisation.")
    + '<div class="g3 sl-apps">' + "".join(f'<div class="card sl-app sl-h"{hc(t)}><h3 class="t-{t}"><span class="it sm t-{t}">{I(i)}</span>{nm}</h3><ul>' + "".join(f"<li>{I('sc2-check')}{x}</li>" for x in bs) + "</ul>"
                                         + A(U(c), f"{c} {I('sc2-arrow')}", "sl-lnk") + "</div>" for t, i, nm, bs, c in apps) + "</div>\n"
    + f'<div class="btns sl-center">{A(ENQ, "Discuss Your Use Cases " + I("sc2-arrow"), "btn p")}</div>')

# ================================================================ 11 LOCAL (the leadership "in the Seychelles context": 4 cards, places, photo; no map)
ctx = [("teal", "sc2-users", "Face-to-Face Training", "At your premises or a suitable venue on Mahé, Praslin or La Digue."),
       ("coral", "sc2-laptop", "Online Training", "Live, interactive sessions for teams wherever they work."),
       ("amber", "sc2-clock", "Flexible Duration", "From a one-hour session to a multi-day programme."),
       ("blue", "sc2-building", "Customised Programmes", "Industry-relevant examples for your organisation and your teams.")]
places = ", ".join(CITIES[:-1]) + " and " + CITIES[-1]
sec("local", "sec", head("local", "Local relevance", f"Corporate Training in the {COUNTRY} Context")
    + '<div class="sl-ctx">\n<div class="sl-ctx__l"><div class="g2">' + "".join(f'<div class="card sl-ctxc sl-h"{hc(t)}><span class="it sm t-{t}">{I(i)}</span><div><h3>{a}</h3><p class="t">{b}</p></div></div>' for t, i, a, b in ctx)
    + f'</div>\n<div class="card sl-places"><span class="it sm t-teal">{I("sc2-pin")}</span><div><b>Also available in</b><p class="t">{places}.</p></div></div></div>\n'
    + f'<div class="sl-ctx__r"><div class="sl-ctxpic" data-img="IMG-03">{img("IMG-03", pos="50% 30%")}</div><p class="sl-note">{I("sc2-shield")}Practical, relevant corporate training for organisations in {COUNTRY}.</p></div>\n</div>')

# ================================================================ 12 HOW DELIVERED (the leadership flow + what you can expect)
flow = [("teal", "sc2-search", "Understand", "We learn about your organisation&rsquo;s goals, challenges and team needs."),
        ("amber", "sc2-doc", "Contextualise", "We tailor the content to your industry, context and real workplace scenarios."),
        ("coral", "sc2-users", "Learn", "Participants gain new knowledge, tools and frameworks from experienced facilitators."),
        ("violet", "sl-pres", "Practise", "Discussions, exercises and role plays apply the learning in a safe environment."),
        ("green", "sc2-cycle", "Apply", "Participants create action plans to use their new skills in the workplace.")]
expect = ["Expert-led, facilitated discussion.", "Realistic workplace scenarios.", "Practical exercises and tools.", "Peer learning and experience sharing.",
          "Action planning for immediate impact.", "Learning materials and tools to keep."]
sec("delivery", "sec pale", head("delivery", "Our approach", "How Training Is Delivered",
        "Expert facilitation, real-world examples and interactive learning, so participants gain practical skills they can apply immediately.")
    + '<div class="sl-how">\n<ol class="sl-flow">' + "".join(f'<li class="card sl-h"{hc(t)}><span class="it t-{t}">{I(i)}</span><b>{nm}</b><p>{d}</p></li>' for t, i, nm, d in flow)
    + f'</ol>\n<div class="card sl-out"><h3><span class="it sm t-teal">{I("sc2-check")}</span>What You Can Expect</h3><ul>' + "".join(f"<li>{I('sc2-check')}{x}</li>" for x in expect) + "</ul></div>\n</div>")

# ================================================================ 13 FORMATS (the leadership formats table, no prices)
fmts = [("teal", "sc2-chat", "Lunch &amp; Learn", "A short talk over lunch", "1&ndash;2 hours", "Busy teams, awareness and quick learning", "High-impact, bite-sized learning with minimal disruption."),
        ("amber", "sl-sprout", "Half-Day Workshop", "One focused skill", "3&ndash;4 hours", "One focused skill and practical tools", "Builds a specific skill with interactive learning."),
        ("coral", "sc2-cal", "One-Day Course", "Most courses in the directory", "1 day", "Core skills and team development", "Balanced depth and practical application."),
        ("violet", "sc2-star", "Two-Day Course", "Deeper practice", "2 days", "In-depth learning, practice and action planning", "Greater depth, practice and sustained impact."),
        ("blue", "sl-layers", "Multi-Session Programme", "Several courses combined", "Weeks to months", "Ongoing development across several courses", "Reinforces learning over time with real-world application."),
        ("green", "sl-sliders", "Customised Programme", "Shaped around your organisation", "Shaped to your needs", "Unique organisational needs and role groups", "Contextualised to your goals, context and desired outcomes.")]
sec("formats", "sec", head("formats", "Choose a format", "Programme Formats &amp; Duration",
        "Choose a training format that fits your goals, team availability and the level of impact you need.")
    + f'<div class="card sl-fmt"><table>\n<thead><tr><th scope="col">{I("sl-layers")}Programme format</th><th scope="col">{I("sc2-cal")}Duration</th><th scope="col">{I("sc2-users")}Best for</th><th scope="col">{I("sc2-laptop")}Delivery options</th><th scope="col">{I("sc2-star")}Key benefits</th></tr></thead>\n<tbody>'
    + "".join(f'<tr><th scope="row"><span class="sl-rh"><span class="it sm t-{t}">{I(i)}</span><span>{nm}<small>{sm}</small></span></span></th><td>{du}</td><td>{bf}</td>'
              f'<td><span class="sl-chiplet t-teal">Onsite</span><span class="sl-chiplet t-violet">Online</span></td><td>{kb_}</td></tr>' for t, i, nm, sm, du, bf, kb_ in fmts)
    + "</tbody>\n</table></div>\n"
    + band("sl-compass", "Help Me Choose the Right Format", "Tell us your goals, team availability and desired outcomes, and we&rsquo;ll recommend the best training format for you.", "Help Me Choose", ENQ))

# ================================================================ 14 STANDARD VS CUSTOMISED
std = ["Research-based content and proven frameworks", "A structured learning design and facilitation approach", "Interactive, practical, adult-learning methods",
       "High-quality learning materials and tools", "A strong focus on real application"]
cus = ["Case studies and examples from your industry", "Scenarios, role plays and discussions based on your context", "Language, terminology and organisational policies",
       "Focus areas aligned to your strategic goals", "Links to your current initiatives and challenges"]
five = [("teal", "sc2-target", "Contextualise", "Use your real business context and challenges."), ("coral", "sc2-users", "Personalise", "Tailor to your people, roles and experience."),
        ("amber", "sc2-pin", "Localise", "Reflect the Seychellois operating environment."), ("violet", "sc2-share", "Align", "Link to your strategic goals and initiatives."),
        ("green", "sc2-chart", "Measure", "Define relevant outcomes and success measures.")]
sec("custom", "sec pale", head("custom", "Standard or customised", "Standard vs Customised",
        "Start with proven frameworks, then tailor the content, examples and activities to your organisation&rsquo;s context, industry and goals.")
    + '<div class="g2 sl-std">\n'
    + f'<div class="card sl-stdc sl-stdc--teal"><h3><span class="it sm t-teal">{I("sl-layers")}</span>What Stays Standard</h3><ul>' + "".join(f"<li>{I('sc2-check')}{x}</li>" for x in std) + "</ul></div>\n"
    + f'<div class="card sl-stdc sl-stdc--coral"><h3><span class="it sm t-coral">{I("sl-sliders")}</span>What We Customise</h3><ul>' + "".join(f"<li>{I('sc2-check')}{x}</li>" for x in cus) + "</ul></div>\n</div>\n"
    + '<ul class="card sl-five">' + "".join(f'<li{hc(t)}><span class="it sm t-{t}">{I(i)}</span><b>{nm}</b><span>{d}</span></li>' for t, i, nm, d in five) + "</ul>\n"
    + band("sl-sliders", "Need a programme built around your organisation?", f"See how we customise corporate training for teams across {COUNTRY}.", "Discuss Customised Training", CUSTOM))

# ================================================================ 15 FACILITATORS
facs = [("teal", "sc2-cert", "Subject expertise", "Deep knowledge of the course topic, its models and best practice."),
        ("coral", "sc2-building", "Workplace experience", "Real-world experience of the work your people do."),
        ("amber", "sc2-users", "Audience fit", "Facilitators matched to your team&rsquo;s level, function and needs."),
        ("violet", "sc2-globe", "Industry relevance", "Experience in your industry or similar environments."),
        ("blue", "sc2-chat", "Interactive delivery", "Engaging, interactive and inclusive facilitation, not lectures."),
        ("green", "sc2-target", "Outcome focus", "Matched to your goals, format and customisation needs.")]
sec("facilitators", "sec", head("facilitators", "Who delivers it", "Expert Facilitators",
        "We match your programme with experienced facilitators who bring the right blend of subject expertise, workplace experience and industry knowledge.")
    + '<div class="g3 sl-facs">' + "".join(f'<div class="card sl-fac sl-h"{hc(t)}><span class="it sm t-{t}">{I(i)}</span><div><h3>{a}</h3><p class="t">{b}</p></div></div>' for t, i, a, b in facs) + "</div>\n"
    + f'<p class="sl-note sl-center">{I("sc2-cert")}Leverage our large pool of professional trainers and consultants for your organisation&rsquo;s training needs.</p>')

# ================================================================ 16 TESTIMONIALS (the leadership page's three real reviews, word for word)
revs = [("FrieslandCampina Development Centre AMEA Pte Ltd", "Yes, because it helped me learn the basics of critical thinking to generate new ideas, analyze articles, and make arguments."),
        ("ITOL ASIA", "Yes definitely, since it teaches a fresh, highly constructive approach to problem-solving and team collaboration."),
        ("Nanyang Polytechnic", "Yes, the strategic frameworks shared are highly practical and worth learning for career growth.")]
sec("testimonials", "sec pale", head("testimonials", "Real feedback<br>Lasting impact", "What Our Participants Say",
        "Feedback from participants, published word for word on our " + A("https://knowlesti.sg/knowles-training-institute-reviews/", "Knowles Training Institute reviews page") + ".", "lead wide")
    + '<div class="revs">\n' + "\n".join(f'<div class="card rv"><svg class="rq" aria-hidden="true"><use href="#sc2-quote"/></svg><p class="rv-q">{q}</p><div class="rv-by"><span class="rv-logo">'
                                       f'<img loading="lazy" decoding="async" src="{UP}{LOGOS[nm]}" width="200" height="150" alt="{nm} logo"></span><div><b>{nm}</b></div></div></div>' for nm, q in revs) + "\n</div>")

# ================================================================ 17 MORE WAYS TO TRAIN (the leadership related cards → the site's other KTI pages)
rel = [("teal", "Leadership", "sl-mountain", "Leadership Training", f"Every leadership course in {COUNTRY} in one place, from first-time managers to senior leaders.", "Explore Leadership Training", LEAD),
       ("coral", "Customised", "sl-sliders", "Customised Training", f"A programme designed around your organisation, your people and your goals in {COUNTRY}.", "Explore Customised Training", CUSTOM),
       ("amber", "Lunch Talks", "sc2-chat", "Lunch &amp; Learn Talks", f"Short, high-impact talks for busy teams across {COUNTRY}, delivered over lunch.", "Explore Lunch Talks", LUNCH)]
sec("related", "sec", head("related", "Keep exploring", "More Ways to Train With Us",
        "Explore our other training pages for leadership, fully customised programmes and short lunch talks.")
    + '<div class="g3 sl-rels sl-xcs">' + "".join(xc(t, g, i, h3, p, b, u) for t, g, i, h3, p, b, u in rel) + "</div>")

# ================================================================ 18 FAQ: 10, two cards of five (the leadership FAQ)
QA1 = [("What is corporate training?", "Corporate training is practical learning for employees, delivered for an organisation, that builds the skills people use at work: communication, customer service, teamwork, problem solving, leadership and more."),
       ("Which courses do you offer?", f"{N} courses in {NC} categories, from career and communication skills to sales, strategy tools and leadership. Use the course directory above to browse a category or search for a topic."),
       ("Who is corporate training for?", "Anyone in your organisation: new starters, front-line and support staff, specialists, team leaders and senior managers. Courses can run for one team or for groups from several departments."),
       ("Can several courses be combined into one programme?", "Yes. Courses from different categories can be combined into one programme over several sessions, for example communication, teamwork and customer service for a front-line team."),
       ("Is live online training as effective as onsite?", "Live online training is interactive, with facilitated discussion, breakout exercises and practice, and suits teams spread across locations. Onsite training suits teams who can meet in one place; blended programmes combine both.")]
QA2 = [("How do I choose the right course?", "Start with the problem you want to solve and the people involved, then use the course directory or the &ldquo;Where to Start&rdquo; guide above. If you are unsure, send us your goals in the enquiry form and we will recommend the courses and format that fit."),
       ("Can you customise a course?", "Yes. Every course can be tailored with examples, scenarios and activities from your industry and organisation, and aligned to your goals."),
       (f"Can you deliver training at our premises in {COUNTRY}?", "Yes. We deliver onsite at your premises on Mahé, Praslin or La Digue, at an arranged venue, or live online for teams in any location."),
       ("What happens after I send an enquiry?", "We reply in less than 1 working day with questions or a first recommendation, then send a tailored proposal with the courses, format, duration and a quote for your team."),
       ("How long are the courses, and what affects the cost?", "Formats run from a lunch-time session or half-day workshop to programmes over several days or weeks. The cost depends on the format, the number of participants and how much customisation you need: send us your requirements and we will reply with a tailored quote.")]
def fq(q, a):
    return f'<details class="fqd"><summary>{q}</summary><div class="aw"><p class="a">{a}</p></div></details>'
sec("faq", "sec pale", head("faq", "Support and information", "Frequently Asked Questions (FAQ)",
        f"Find quick answers to common questions about our corporate training courses in {COUNTRY}.")
    + f'<div class="faq-g sl-faq"><div class="card sl-fg"{hc("teal")}><h3 class="t-teal">{I("sc2-book")}About Corporate Training</h3>\n' + "".join(fq(*x) for x in QA1)
    + f'</div><div class="card sl-fg"{hc("amber")}><h3 class="t-amber">{I("sl-clip")}Choosing &amp; Booking</h3>\n' + "".join(fq(*x) for x in QA2) + "</div></div>")

# ================================================================ 19 CTA (the leadership CTA band with its photo)
H.append(f'''<section class="sec cta sl-cta" id="mc-cta" aria-labelledby="mc-h-cta">
<div class="cta-pic sl-ctapic" aria-hidden="true" data-img="IMG-02">{img("IMG-02", pos="50% 40%")}</div>
<div class="w">
<div class="cta-g">
<div class="cta-t">
<div class="head"><span class="rule"></span><span class="kick">Build stronger teams</span></div>
<h2 id="mc-h-cta">Build a More Capable Team. Drive Real Business Results.</h2>
<p class="lead">Practical, hands-on corporate training for teams across {COUNTRY}. Choose from {N} courses, or let us build a programme around your goals.</p>
<div class="btns">
{A(ENQ, f"Request a Proposal {I('sc2-arrow')}", "btn p")}
{A(CAT, f"Browse All {N} Courses", "btn ow")}
</div>
</div>
</div>
</div>
</section>''')

# ================================================================ ENQUIRY (the shortcode widget): the page family's "Get in touch" block (.ct-g)
H = H2
minis = [("sc2-book", f"{N} Courses", f"In {NC} categories"), ("sc2-shield", "Flexible Delivery", "Onsite, online or a venue"), ("sc2-palm", "Tailored Proposal", "Courses, format and a quote")]
steps = [("Send your enquiry", "Your goals, team size and preferred format."), ("We reply in less than 1 working day", "With questions or a first recommendation."),
         ("Receive your proposal", "Courses, format, duration and a quote for your team."), ("Training is delivered", f"Onsite, online or blended in {COUNTRY}.")]
MAIL = '<a class="big" href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'
def stepol(cls="mc-steps"):
    return f'<ol class="{cls}">' + "".join(f"<li><span>{k + 1}</span><div><b>{t}</b><small>{d}</small></div></li>" for k, (t, d) in enumerate(steps)) + "</ol>"
# Tweaks 1 (user, 2026-12-04): "Find a better way of displaying the side card in the enquiry section" (the old side: an
# email card, a "What happens next" card stretched to the form's height with empty space, three mini cards) → three
# options on the draft (shared/PIPELINE.md → a redesign item), each as tall as the form (design-rules U28); B and C sit
# beside a placeholder of the form's height (OPT_JS); the next round keeps the pick and removes the others.
sideA = (f'<div class="ct-side mc-sa"><div class="card mc-panel"><div class="mc-panel__mail"><span class="it sm t-teal">{I("sc2-mail")}</span><div><small>Email us</small>{MAIL}</div></div>'
         f'<p class="mc-panel__h">What happens next</p>{stepol()}'
         '<ul class="mc-panel__facts">' + "".join(f"<li>{I(i)}<span><b>{x}</b>{y}</span></li>" for i, x, y in minis) + "</ul></div></div>")
sideB = (f'<div class="ct-side mc-sb"><div class="card"><span class="it t-teal">{I("sc2-mail")}</span><div><small>Email us</small>{MAIL}<p class="t">We reply in less than 1 working day.</p></div></div>'
         f'<div class="card mc-nextb"><small>What happens next</small>{stepol("mc-steps mc-steps--c")}</div>'
         f'<div class="card ct-pic" data-img="IMG-04">{img("IMG-04", pos="60% 40%")}<p class="mc-cap"><b>{N} courses in {NC} categories</b>Onsite, online or at a venue in {COUNTRY}</p></div></div>')
sideC = (f'<div class="ct-side mc-sc"><div class="card mc-dark"><p class="mc-dark__k">Prefer to write to us?</p>{MAIL}<p class="mc-dark__t">We reply in less than 1 working day with training options and next steps.</p>'
         '<ul class="mc-dark__f">' + "".join(f'<li><span class="it sm">{I(i)}</span><span><b>{x}</b>{y}</span></li>' for i, x, y in
                                            [("sc2-book", f"{N} courses", f"In {NC} categories, from career skills to strategy tools."),
                                             ("sc2-laptop", "Flexible delivery", f"Onsite in {COUNTRY}, at an arranged venue, or live online."),
                                             ("sc2-target", "A tailored proposal", "Courses, format, duration and a quote for your team.")])
         + f'</ul><p class="mc-dark__b">{I("sc2-clock")}Reply in less than 1 working day</p></div></div>')
ghost = '<div class="card mc-ghost" aria-hidden="true"><span>The enquiry form (Option A) sits here</span></div>'
def opt(k, name):
    return f'<p class="mc-opt"><b>Option {k}</b> {name}</p>'
sec("enquire", "sec pale", head("enquire", "Let&rsquo;s talk", "Request a Proposal",
        "Tell us about your team and your training needs, and we&rsquo;ll get back to you with tailored options and next steps.")
    + opt("A", "One panel: email, the four steps and the three facts in one card")
    + f'''<div class="ct-g">
<div class="card ct-form"><p class="fq-eye">Send us an enquiry</p><h3 class="fq-t">Tell us about your team</h3><p class="fq-sub">Fill in the form and we&rsquo;ll reply in less than 1 working day.</p>
<div class="mc-form">[forminator_form id="{FORM_ID}"]</div>
<p class="priv">{I("sc2-lock")}Your information will only be used to respond to your enquiry.</p></div>
{sideA}
</div>
''' + opt("B", "Cards and a photo: email, the steps, then a photo that fills the rest (the block&rsquo;s own ending)")
    + f'<div class="ct-g mc-og">{ghost}{sideB}</div>\n'
    + opt("C", "Dark panel: email first, then why teams choose us (the steps left to the FAQ)")
    + f'<div class="ct-g mc-og">{ghost}{sideC}</div>')

ORDER = ["hero", "what", "problems", "popular", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "related", "faq", "cta"]
_id = lambda h: re.search(r'<section [^>]*id="mc-([a-z]+)"', h).group(1)
assert list(map(_id, H1)) == ORDER, list(map(_id, H1))

# ================================================================ this page's own layer (what the leadership page has no part for)
ARROW = 'url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' stroke=\'%23000\' stroke-width=\'2\' stroke-linecap=\'round\' stroke-linejoin=\'round\'%3E%3Cpath d=\'M5 12h14M13 5l7 7-7 7\'/%3E%3C/svg%3E") center/contain no-repeat'
OWN = r"""<style id="mc-css">
/* corporate mother page (Seychelles, 2026-12-04): only what the leadership page has no part for */
.mc-page section[id]{scroll-margin-top:24px}
.admin-bar .mc-page section[id]{scroll-margin-top:56px}
/* the course directory (Tweaks 1: the sister hub's layout in this page's parts): categories on the left, an A-Z numbered list
   paged sideways on the right, as many rows as data-rows on wide screens (the category list sets the height) */
.mc-page .mc-headrow{display:flex;align-items:flex-end;justify-content:space-between;gap:12px 30px;margin-bottom:24px}
.mc-page .mc-headrow>div{flex:1 1 auto;max-width:720px}
.mc-page .mc-headrow .lead{margin-bottom:0}
.mc-page .mc-headrow .sl-search{order:0!important;flex:0 1 420px!important;width:auto!important;min-width:0!important;max-width:420px!important;margin:0!important}
.mc-page .mc-dir{display:grid;grid-template-columns:280px minmax(0,1fr);gap:22px;align-items:stretch}
.mc-page .mc-side{align-self:start;display:grid;gap:6px;margin:0;padding:12px;list-style:none;border:1px solid #d9e7ea;border-radius:16px;background:#fff;box-shadow:0 10px 24px -14px rgba(16,40,63,.28)}
.mc-page .mc-side>li{margin:0;padding:0}
.mc-page .mc-fb{display:grid;grid-template-columns:20px minmax(0,1fr) auto;align-items:center;gap:12px;width:100%;margin:0;padding:9px 12px;border:0;border-radius:10px;background:transparent;color:var(--navy);font:600 14px/1.3 Inter,sans-serif;text-align:left;cursor:pointer;transition:background .2s,color .2s}
.mc-page .mc-fb svg.i{font-size:20px;color:rgb(var(--hc))}
.mc-page .mc-fb b{min-width:30px;padding:2px 8px;border-radius:999px;background:var(--pale);font-size:12.5px;font-weight:700;text-align:center;color:var(--mut)}
.mc-page .mc-fb:hover{background:var(--pale)}
.mc-page .mc-fb.is-on{background:var(--teal);color:#fff}
.mc-page .mc-fb.is-on svg.i{color:#fff}
.mc-page .mc-fb.is-on b{background:rgba(255,255,255,.2);color:#fff}
.mc-page .mc-fb:focus-visible{outline:2px solid var(--teal);outline-offset:2px}
.mc-page .mc-listwrap{display:flex;flex-direction:column;min-width:0;height:0;min-height:100%}
.mc-page .mc-list{flex:1;min-height:0;display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 20px) / 3);grid-template-rows:repeat(8,minmax(0,1fr));gap:10px;align-content:start;margin:0;padding:4px 2px;list-style:none;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-padding-left:2px;scrollbar-width:none}
.mc-page .mc-list::-webkit-scrollbar{display:none}
.mc-page .mc-list>li{min-height:0;margin:0;padding:0;scroll-snap-align:start}
.mc-page .mc-list>li[hidden]{display:none}
.mc-page .mc-c{display:grid;grid-template-columns:40px minmax(0,1fr) 16px;align-items:center;gap:10px;height:100%;padding:8px 14px;border:1px solid #d9e7ea;border-radius:12px;background:#fff;color:var(--navy)!important;font:600 14.5px/1.35 Inter,sans-serif;text-decoration:none!important;transition:transform .2s ease,box-shadow .2s ease,border-color .2s}
.mc-page .mc-c:hover{transform:translateY(-3px);border-color:#b9dcdf;box-shadow:0 12px 22px -14px rgba(15,139,141,.6)}
.mc-page .mc-n{padding-right:10px;border-right:1px solid #d9e7ea;font-size:15px;font-weight:800;color:var(--coral);font-variant-numeric:tabular-nums}
/* a long name never takes a third line: the full name stays in the link text and its title */
.mc-page .mc-t{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;line-clamp:2;overflow:hidden}
.mc-page .mc-c>i{width:16px;height:16px;background:var(--teal);-webkit-mask:@ARROW@;mask:@ARROW@}
.mc-page .mc-pager{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:12px}
.mc-page .mc-pager .sl-status{margin:0}
.mc-page .mc-arr{display:flex;align-items:center;gap:14px}
.mc-page .mc-pager.is-one .mc-arr{visibility:hidden}
.mc-page .mc-dots{display:flex;align-items:center;gap:8px}
.mc-page .mc-pg{min-width:110px;font:700 14px/1.2 Inter,sans-serif;text-align:center;color:var(--navy)}
@media (max-width:1150px){.mc-page .mc-list{grid-auto-columns:calc((100% - 10px) / 2)}}
@media (max-width:900px){
 .mc-page .mc-headrow{flex-wrap:wrap}
 .mc-page .mc-headrow .sl-search{flex:1 1 100%!important;max-width:none!important}
 .mc-page .mc-dir{grid-template-columns:minmax(0,1fr)}
 .mc-page .mc-side{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mc-page .mc-listwrap{height:auto;min-height:0}}
/* phones and small tablets: the categories are one row that scrolls sideways */
@media (max-width:767px){
 .mc-page .mc-side{display:flex;flex-wrap:nowrap;gap:8px;padding:8px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin}
 .mc-page .mc-side>li{flex:none;scroll-snap-align:start}
 .mc-page .mc-fb{width:auto;white-space:nowrap;grid-template-columns:18px auto auto;border:1px solid #d9e7ea}
 .mc-page .mc-fb.is-on{border-color:transparent}
 .mc-page .mc-fb[data-g]{scroll-margin-left:12px}}
@media (max-width:640px){
 .mc-page .mc-list{grid-auto-columns:100%}
 .mc-page .mc-pager{flex-direction:column;gap:6px}
 .mc-page .mc-pager .sl-status{text-align:center}}
/* the enquiry block: the form's phone field. "+248" is drawn as an input over Forminator's own (shared/rules/forms.md →
   Phone dial code on the number's baseline; Tweaks 1: it was 16px beside a 14.5px number and sat off its baseline);
   the script copies the number field's font, line box and height onto it at every width and zoom */
.mc-page .mc-form{margin-top:8px}
.mc-page .mc-form .iti .iti__selected-dial-code{font-size:14.5px!important;line-height:1.3!important}
.mc-page .mc-form .iti.mc-dialx .iti__selected-dial-code{color:transparent!important}
.mc-page .mc-form .iti input.mc-dial{position:absolute!important;top:0!important;left:0;width:auto!important;height:42px!important;min-height:0!important;margin:0!important;padding:0!important;border:1px solid transparent!important;border-left:0!important;border-right:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;outline:0!important;pointer-events:none!important;z-index:1!important}
/* the enquiry side, Tweaks 1 options (one is kept next round) */
.mc-page .mc-opt{display:flex;align-items:baseline;gap:10px;margin:34px 0 0;font-size:14px;color:var(--mut)}
.mc-page .mc-opt b{flex:none;padding:3px 10px;border-radius:999px;background:var(--navy);color:#fff;font-size:12.5px;letter-spacing:.04em}
.mc-page .mc-opt+.ct-g{margin-top:12px}
.mc-page .ct-g{align-items:stretch}
.mc-page .ct-side{display:flex;flex-direction:column}
.mc-page .mc-ghost{display:grid;place-items:center;min-height:300px;border:2px dashed #c3dadf;background:rgba(255,255,255,.5);box-shadow:none;color:var(--mut);font-size:14px;text-align:center}
@media (max-width:860px){.mc-page .mc-ghost{display:none}}
/* A: one panel */
.mc-page .mc-sa .mc-panel{flex:1 1 auto;display:flex;flex-direction:column;align-items:stretch;gap:0;margin:0;padding:26px}
.mc-page .mc-panel__mail{display:flex;align-items:center;gap:14px;padding-bottom:20px;border-bottom:1px solid var(--line)}
.mc-page .mc-panel__mail small{display:block;font-weight:600;color:var(--mut);font-size:13px}
.mc-page .mc-panel__h{margin:20px 0 6px;font-size:11.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--navy)}
.mc-page .mc-steps{position:relative;display:flex;flex-direction:column;justify-content:space-around;flex:1 1 auto;gap:14px;margin:0;padding:8px 0;list-style:none}
.mc-page .mc-steps:before{content:"";position:absolute;left:15px;top:26px;bottom:26px;width:2px;background:linear-gradient(var(--pale2),#bfe3e5,var(--pale2))}
.mc-page .mc-steps>li{position:relative;display:flex;align-items:flex-start;gap:14px;margin:0}
.mc-page .mc-steps>li>span{flex:none;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--teal);color:#fff;font:800 14px/1 Inter,sans-serif;box-shadow:0 0 0 5px #fff}
.mc-page .mc-steps b{display:block;font-size:15px;color:var(--navy);line-height:1.35}
.mc-page .mc-steps small{display:block;margin-top:2px;font-size:13.5px;line-height:1.5;color:var(--mut)}
.mc-page .mc-panel__facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:18px 0 0;padding:18px 0 0;list-style:none;border-top:1px solid var(--line)}
.mc-page .mc-panel__facts li{display:flex;flex-direction:column;align-items:center;gap:6px;margin:0;text-align:center;font-size:12.5px;line-height:1.4;color:var(--mut)}
.mc-page .mc-panel__facts svg.i{font-size:22px;color:var(--teal)}
.mc-page .mc-panel__facts b{display:block;font-size:13.5px;color:var(--navy)}
/* B: cards and a photo (the block's own ending, .ct-pic) */
.mc-page .mc-sb>.card:not(.ct-pic){display:flex;gap:16px;align-items:center;padding:20px;margin:0 0 14px}
.mc-page .mc-sb .mc-nextb{display:block!important}
.mc-page .mc-sb .mc-nextb>small{display:block;margin-bottom:8px;font-weight:600;color:var(--navy);font-size:14px}
.mc-page .mc-steps--c{flex:none;justify-content:flex-start;gap:10px;padding:0}
.mc-page .mc-steps--c:before{left:12px;top:14px;bottom:14px}
.mc-page .mc-steps--c>li>span{width:26px;height:26px;font-size:12.5px}
.mc-page .mc-steps--c b{font-size:14px}
.mc-page .mc-steps--c small{font-size:13px}
.mc-page .mc-sb>.card.ct-pic{min-height:180px}
.mc-page .mc-sb .ct-pic .mc-cap{position:absolute;left:20px;right:20px;bottom:18px;z-index:1;margin:0;color:rgba(255,255,255,.9);font-size:13.5px;line-height:1.45}
.mc-page .mc-sb .ct-pic .mc-cap b{display:block;color:#fff;font-size:17px}
/* C: dark panel */
.mc-page .mc-sc .mc-dark{flex:1 1 auto;display:flex;flex-direction:column;align-items:stretch;gap:0;margin:0;padding:30px 28px;border:0;color:rgba(255,255,255,.82);background:radial-gradient(90% 60% at 100% 0,rgba(15,139,141,.45),transparent 70%),linear-gradient(160deg,#143654,var(--navy))}
.mc-page .mc-dark__k{margin:0 0 4px;font-size:11.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#8fd6d8}
.mc-page .mc-dark a.big{display:block;font-family:"Plus Jakarta Sans",sans-serif;font-weight:800;font-size:22px;color:#fff;word-break:break-word}
.mc-page .mc-dark a.big:hover{color:#bfeff0}
.mc-page .mc-dark__t{margin:6px 0 0;font-size:14px;line-height:1.55}
.mc-page .mc-dark__f{display:flex;flex-direction:column;justify-content:space-around;flex:1 1 auto;gap:16px;margin:22px 0;padding:0;list-style:none}
.mc-page .mc-dark__f li{display:flex;align-items:flex-start;gap:14px;margin:0;padding-top:16px;border-top:1px solid rgba(255,255,255,.14);font-size:14px;line-height:1.5}
.mc-page .mc-dark__f .it{background:rgba(255,255,255,.1);color:#8fd6d8}
.mc-page .mc-dark__f b{display:block;font-size:16px;color:#fff}
.mc-page .mc-dark__b{display:flex;align-items:center;gap:10px;margin:0;padding:12px 16px;border-radius:10px;background:rgba(255,255,255,.08);font-size:14px;font-weight:600;color:#fff}
.mc-page .mc-dark__b svg.i{font-size:18px;color:#8fd6d8}
/* 320: the info strip in one column (two did not fit "Customisation" beside its icon) */
@media (max-width:374.98px){.mc-page .mc-sa .mc-panel,.mc-page .mc-sc .mc-dark{padding:20px 18px}.mc-page .mc-panel__facts{grid-template-columns:minmax(0,1fr)}.mc-page .sl-strip{grid-template-columns:minmax(0,1fr)}}
</style>""".replace("@ARROW@", ARROW)

# the directory script: Nigeria's (countries/Nigeria/motherpages-corporate/build-page.py) on this page's classes, with
# categories that overlap (a course in two), the old hub's tab links, search over every course (typing goes back to All),
# numbers per view, ROWS rows on wide screens and a page counter past 9 pages; then the phone field's dial code
JS = r"""<script>
(function(){
if(window.mcInit)return;window.mcInit=1;
var sec=document.getElementById('mc-catalogue'),list=sec&&sec.querySelector('.mc-list');if(!list)return;
var ROWS=+list.getAttribute('data-rows')||8,GAP=10;
var items=[].slice.call(list.children),btns=[].slice.call(sec.querySelectorAll('.mc-fb')),q=sec.querySelector('.sl-q'),
 cnt=sec.querySelector('.sl-count'),empty=sec.querySelector('.sl-empty'),dots=sec.querySelector('.mc-dots'),pager=sec.querySelector('.mc-pager'),
 lp=sec.querySelector('.sl-prev'),ln=sec.querySelector('.sl-next'),cat='all',shown=0;
function pages(){var w=list.clientWidth;if(!w)return;var tot=Math.max(1,Math.round((list.scrollWidth+6)/(w+GAP))),cur=Math.min(tot,Math.round(list.scrollLeft/(w+GAP))+1);
 if(tot>9){var s=dots.querySelector('.mc-pg');if(!s){dots.innerHTML='<span class="mc-pg"></span>';s=dots.firstChild;}s.textContent='Page '+cur+' of '+tot;}
 else{if(dots.children.length!==tot||dots.querySelector('.mc-pg')){dots.innerHTML='';for(var i=0;i<tot;i++){var b=document.createElement('button');b.type='button';b.className='sl-pdot';b.setAttribute('aria-label','Page '+(i+1));b.setAttribute('data-p',i);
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
function apply(){var t=(q.value||'').toLowerCase().trim(),vis=[];items.forEach(function(li){var ok=(cat==='all'||(' '+li.getAttribute('data-g')+' ').indexOf(' '+cat+' ')!==-1)&&(!t||li.textContent.toLowerCase().indexOf(t)!==-1);li.hidden=!ok;if(ok)vis.push(li);});
 var w=vis.length>99?3:2;vis.forEach(function(li,i){var s=String(i+1);while(s.length<w)s='0'+s;li.querySelector('.mc-n').textContent=s;});
 shown=vis.length;rows();list.scrollLeft=0;cnt.textContent=shown;empty.hidden=shown!==0;
 btns.forEach(function(b){var on=b.getAttribute('data-g')===cat,side=b.closest('.mc-side');b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');
  if(on&&side.scrollWidth>side.clientWidth+4)side.scrollTo({left:b.parentNode.offsetLeft-side.offsetLeft-8,behavior:'smooth'});});pages();}
function pick(c){if(!btns.some(function(b){return b.getAttribute('data-g')===c;}))return;cat=c;q.value='';apply();}
lp.addEventListener('click',function(){step(-1);});ln.addEventListener('click',function(){step(1);});list.addEventListener('scroll',pages);window.addEventListener('resize',function(){rows();pages();});
btns.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-g');apply();});});
function srch(){if((q.value||'').trim()&&cat!=='all')cat='all';apply();}
q.addEventListener('input',srch);q.form.addEventListener('submit',function(e){e.preventDefault();srch();});
sec.querySelector('.sl-reset').addEventListener('click',function(){q.value='';cat='all';apply();});
/* the old hub's tab links (#elementor-tab-title-<tab>) open their category */
function fromHash(){var m=/^#elementor-tab-(?:title|content)-(\d+)$/.exec(location.hash);if(!m)return;var b=btns.filter(function(x){return x.getAttribute('data-tab')===m[1];})[0];if(!b)return;
 pick(b.getAttribute('data-g'));setTimeout(function(){var bar=document.getElementById('wpadminbar');window.scrollTo({top:sec.getBoundingClientRect().top+window.pageYOffset-(bar?bar.offsetHeight:0)-10,behavior:'smooth'});},60);}
window.addEventListener('hashchange',fromHash);
apply();fromHash();
})();
(function(){
if(window.mcDialInit)return;window.mcDialInit=1;
var P=['font-family','font-size','font-weight','line-height','letter-spacing','color','padding-top','padding-bottom','border-top-width','border-bottom-width'];
function fit(){document.querySelectorAll('.mc-page .mc-form .iti').forEach(function(it){var dc=it.querySelector('.iti__selected-dial-code'),tel=it.querySelector('input.iti__tel-input')||it.querySelector('input[type=tel]');if(!dc||!tel)return;
 var o=it.querySelector('input.mc-dial');if(!o){o=document.createElement('input');o.type='text';o.className='mc-dial';o.readOnly=true;o.tabIndex=-1;o.setAttribute('aria-hidden','true');it.appendChild(o);it.classList.add('mc-dialx');new MutationObserver(fit).observe(dc,{childList:true,characterData:true,subtree:true});}
 var cs=getComputedStyle(tel);P.forEach(function(p){o.style.setProperty(p,cs.getPropertyValue(p),'important');});
 /* the phone plugin pads every text input in the field by the flag's width: none on the copy */
 o.style.setProperty('padding-left','0px','important');o.style.setProperty('padding-right','0px','important');
 o.value=dc.textContent.trim();var ir=it.getBoundingClientRect(),r=dc.getBoundingClientRect(),tr=tel.getBoundingClientRect();
 o.style.setProperty('left',(r.left-ir.left)+'px','important');o.style.setProperty('width',(r.width+4)+'px','important');
 o.style.setProperty('top',(tr.top-ir.top)+'px','important');o.style.setProperty('height',tr.height+'px','important');});}
var n=0,iv=setInterval(function(){fit();if(document.querySelector('.mc-page .mc-form input.mc-dial')||++n>60)clearInterval(iv);},250);
window.addEventListener('load',fit);window.addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
})();
/* Tweaks 1 options: the placeholders beside enquiry Options B and C are as tall as the real form card */
(function(){
function sync(){var f=document.querySelector('.mc-page .ct-form');if(!f)return;document.querySelectorAll('.mc-page .mc-ghost').forEach(function(g){g.style.minHeight=f.offsetHeight+'px';});}
sync();window.addEventListener('load',sync);window.addEventListener('resize',sync);setTimeout(sync,1500);setTimeout(sync,4000);
})();
</script>"""
FAQ_LD = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": H_.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": H_.unescape(a)}} for q, a in QA1 + QA2]}, ensure_ascii=False)

# ---------------------------------------------------------------- write: three widget parts joined by the markers
MARK_SC, MARK_HTML = "<!--kti:el:shortcode-->", "<!--kti:el:html-->"
part1 = FONTS + "\n" + "\n".join(REF_CSS) + "\n" + OWN + "\n" + SPRITE + '\n<div class="mc-page sc2" data-site-footer>\n' + "\n".join(H1) + "\n</div>"
part2 = '<div class="mc-page sc2">\n' + "\n".join(H2) + "\n</div>"
part3 = f"<script>{FAQ_JS}</script>\n{JS}\n" + f'<script type="application/ld+json">{FAQ_LD}</script>'
page = f"{part1}\n{MARK_SC}\n{part2}\n{MARK_HTML}\n{part3}\n"

body = re.sub(r"<style\b.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|Afghanistan|Nigeria", body), "placeholder or another country left"
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in part1 + part3 and part2.count("[forminator_form") == 1
assert len(BY_URL) == 280 and len(CATS) == 14
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {N} courses in {NC} categories · look from {os.path.relpath(REF, ROOT)} · "
      f"{len(H1) + len(H2)} sections ({', '.join(map(_id, H1 + H2))})")
