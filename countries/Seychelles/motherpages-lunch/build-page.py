#!/usr/bin/env python3
"""Seychelles · Lunch mother page ("Lunch & Learn Talks in Seychelles", products/motherpages-lunch). Stage 2, 2026-12-04:
a copy of products/motherpages-lunch/tools/starter-build.py with only this domain's own changed (the guide → Stage 2):

  python3 -I countries/Seychelles/motherpages-lunch/build-page.py [out.html]
  default out: shared/tools/.bridge/out/seychelles-motherpages-lunch.html (the first paste only: after it, the site is the copy)

  * STRUCTURE: the user's reference, the live Seychelles leadership mother page (10624, built outside this project): its
    19 sections in its order (section-map.md), i.e. the starter's less PRACTICE and INSIGHTS. NO ENQUIRY SECTION and no
    form since Tweaks 2 (user, 2026-12-04): every enquiry button opens the site's Contact page (CONTACT, same tab), as the
    leadership and corporate mother pages; the page is ONE HTML widget. The markup and stylesheet come from the leadership starter through kti_mother (ml- → mlt-).
  * LOCAL (#mlt-local): NO MAP (section-map.md → open question 6): 4 cards beside a photo (IMG-03) and the places line,
    like the Seychelles leadership page's "in the Seychelles context" section. No kb.country_map / ks.map_css.
  * THEME: palette A (DESIGN.md → Theme): plum, hibiscus and mango on warm sand; theme() hue rules below.
  * LEAD: the leadership page's URL is set here (DOMAIN.md has no leadership part: no leadership job on this site).
  * Photos: stand-ins 12317 (hero), 12318 (CTA), 12301 (local). Reviews: the leadership page's three (logos 12267–12269).
"""
import colorsys, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
if os.path.basename(HERE) == "tools":                      # the starter itself: build for the country named first
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    HERE = os.path.join(ROOT, "countries", sys.argv.pop(1).replace(" ", "-"), "motherpages-lunch")
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_mother as km
import kti_cardart as ca

S = kb.site(HERE)
D = kb.design(HERE)
V = D["VARS"]
_TH = {k.lower(): v for k, v in D["THEME"].items()}


def theme(h):
    """Palette A over the leadership page's colours (DESIGN.md → THEME): its named colours from the table, every other
    colour by hue: greens → plum (pale greens → warm sand), dark ambers → hibiscus, light ambers → mango."""
    h = h.lower()
    if len(h) == 4:
        h = "#" + "".join(c * 2 for c in h[1:])
    if h in _TH:
        return _TH[h]
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    hue, light, sat = colorsys.rgb_to_hls(r, g, b)
    hue *= 360
    hls = lambda H, L, S_: "#" + "".join(f"{max(0, min(255, round(v * 255))):02x}" for v in colorsys.hls_to_rgb(H / 360, L, S_))
    if sat < .05:
        return h
    if 140 <= hue <= 185:
        return hls(30, light, min(sat, .75)) if light > .85 else hls(271, light, min(sat, .40))
    if 25 <= hue <= 50:
        return hls(334, light, max(sat, .58)) if light < .5 else hls(36, light, sat)
    return h


M = km.Mother(os.path.dirname(HERE), "mlt", recolour=theme)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
LEAD = SITE + "/leadership-training-courses-in-seychelles/"   # page 10624 (DOMAIN.md: no leadership part on this site)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
CITIES = [c.strip() for c in re.sub(r"\(\d+\).*", "", S.field("cities")).split(":", 1)[1].split(",")]
DEMONYM = "Seychellois"                                       # the domain's own word for its people and organisations
H1_LEAD = "Lunch &amp; Learn Talks"   # the H1 is "<H1_LEAD> in <Country>" (user, 2026-12-04: every domain)
ext = kb.ext
I, two, head = M.I, M.two, M.head
def cv(t):                     # this page's area colours (CSS variables in OWN), not the leadership tone names
    return f' style="--c:var(--{t})"'
def gic(icon, t, size=24):
    return f'<span class="klw-gic"{cv(t)}>{I(icon, size)}</span>'
def tag(text, t):
    return f'<span class="klw-tag"{cv(t)}>{text}</span>'
def gband(icon, title, line, text, href):
    return M.gband(icon, title, line, text, href, ext)
# Tweaks 2 (user, 2026-12-04): "The button labeled 'Help Me Choose a Talk' in the hero now redirects to Seychelles's Contact
# Us webpage. Because of this, we will remove the enquiry section entirely." → every enquiry link opens /contact/ (same tab,
# as the corporate hub 15057); there is no #mlt-enquire.
# Tweaks 3 (user, 2026-12-04): "Instead of redirecting to the Contact Us webpage, just open a new tab." → every /contact/
# link (hero, bands, CTA, FAQ) opens in a new tab (NEWTAB, as kb.ext); the reader keeps this page.
CONTACT, TOP = SITE + "/contact/", "#mlt-topics"
ENQ = CONTACT
NEWTAB = ' target="_blank" rel="noopener"'

# ---------------------------------------------------------------- talks (talk-catalogue.md: the only source)
# area: short label, card art (kti_cardart), line icon; colours rotate through DESIGN.md → ROT
AREA_META = {"Communication & Presentation": ("Communication", "mic", "msg"),
             "Leadership & People Management": ("Leadership", "crown", "crown"),
             "Productivity & Time": ("Productivity", "hourglass", "clock"),
             "Well-being & Resilience": ("Well-being", "lifebuoy", "heart"),
             "Thinking & Problem-Solving": ("Thinking", "puzzle", "bulb"),
             "Mindset & Personal Growth": ("Mindset", "mindset", "sprout"),
             "Teamwork & Workplace Relationships": ("Teamwork", "people", "users"),
             "Customers, Sales & Marketing": ("Customers &amp; Sales", "headset", "trend"),
             "Diversity, Respect & Safety": ("Diversity &amp; Safety", "shield-check", "checkc"),
             "Career & Workplace Skills": ("Career Skills", "briefcase", "doc")}
ROT = D["ROT"]
AREAS, BY_URL = [], {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "talk-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    line = next(l for l in lines if l.strip())
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    k = len(AREAS)
    short, art, licon = AREA_META[m.group(1)]
    a = dict(key=f"a{k + 1}", name=m.group(1).replace("&", "&amp;"), short=short, art=art, icon=licon, tone=ROT[k % len(ROT)],
             line=line.strip(), talks=[])
    for r in rows:
        url = SITE + r[1].strip("`")
        assert url not in BY_URL, url
        t = BY_URL[url] = dict(name=r[0].replace("&", "&amp;"), url=url, hub=r[3], area=a)
        a["talks"].append(t)
    assert len(a["talks"]) == int(m.group(2)), head_
    AREAS.append(a)
N, K = len(BY_URL), len(AREAS)
assert N and K == len(AREA_META), (N, K)
BY_NAME = {t["name"]: t for t in BY_URL.values()}
def T(name):
    return BY_NAME[name.replace("&", "&amp;")]

# ---------------------------------------------------------------- photos (stand-ins: section-map.md → Photos)
PHOTOS = {"IMG-01": ("2026/11/fear-of-networking-lunch-talk-seychelles-delivery.webp", 12317, 1448, 1086),   # hero
          "IMG-02": ("2026/11/fear-of-networking-lunch-talk-seychelles-cta.webp", 12318, 1913, 822),        # CTA band
          "IMG-03": ("2026/11/21st-century-skills-seychelles-victoria-clock-tower.webp", 12301, 1254, 1254)}  # local
# Stage 4: a final photo is (file, media id, width, height, alt) and gets data-media; a stand-in (no alt) gets data-standin
STRIP = [("2026/11/frieslandcampina-logo.webp", 200, 150, "FrieslandCampina Development Centre AMEA Pte Ltd"),       # 12267
         ("2026/11/itol-asia-logo.webp", 200, 150, "ITOL ASIA"), ("2026/11/nanyang-polytechnic-logo.webp", 200, 150, "Nanyang Polytechnic")]  # 12268, 12269


def pic(slot, pos="center", hero=False):
    """A photo slot (a 1×1 GIF on phones, so it is not downloaded there). Stand-in: data-standin."""
    src, mid, w, h, *alt = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    img = (f'<img data-media="{mid}" class="klw-img" src="{UP}{src}" alt="{alt[0]}"' if alt
           else f'<img class="klw-img" src="{UP}{src}" alt="" data-standin="{mid}"')
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}">{img} '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


# the featured strip (Tweaks 1, user 2026-12-04: "icon sets … similar in design to … Seychelles's leadership icons"): the
# leadership page's featured banner in this theme: the area's LINE icon in white with a mango spark, flat hills at the foot
# (area colour · hibiscus · deep hibiscus); the filled card art (kti_cardart) is no longer used on this page
HILLS = ('<svg class="mlt-hills" viewBox="0 0 300 60" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
         '<path class="mlt-h1" d="M0 30C50 14 95 16 140 27s100 17 160-5V60H0z"/><path class="mlt-h2" d="M0 42C60 30 120 32 170 40s90 11 130-2V60H0z"/>'
         '<path class="mlt-h3" d="M0 51C70 45 140 46 200 51s70 4 100 0V60H0z"/></svg>')


H1, H2 = [], []
H = H1
def sec(sid, body, cls="klw-sec", wrap=True):
    H.append(f'<section id="mlt-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ 1 HERO (the leadership hero, in the theme)
# Tweaks 3 (user, 2026-12-04): "Add a description to the facts strip in the hero" → a title and a short line under it, as
# the Seychelles leadership hero's facts ("44 Courses" / "Across 6 capability areas"). Lengths: the hub's own fact.
hfacts = [("clock", "60-Minute Talks", "Fits a working lunch hour"), ("cal", "Longer Sessions", "2, 3 or 4 hours on request"),
          ("layers", f"{N} Talks", f"Across {K} topic areas"), ("pin", "Onsite or Online", f"Anywhere in {COUNTRY}")]
sec("hero", f'''<div class="klw-hero__bg" data-img="IMG-01">{pic("IMG-01", "55% 40%", hero=True)}</div>
<div class="klw-wrap klw-hero__in">
<div class="klw-hero__copy"><p class="klw-hero__eye">Corporate lunchtime talks</p>
<h1 id="mlt-h1"><span class="mlt-l">{H1_LEAD}</span> <span class="mlt-l"><span>in {COUNTRY}</span></span></h1>
<p class="klw-hero__sub">Practical lunchtime learning for {DEMONYM} organisations</p>
<p class="klw-hero__p">Sixty-minute talks on {N} workplace topics, from communication and well-being to leadership and customer service. Delivered onsite at your office or live online, and short enough to fit the working day.</p>
<div class="klw-hero__ctas"><a class="klw-hbtn klw-hbtn--fill" href="{TOP}">Browse All Talks {I("arrow", 18)}</a><a class="klw-hbtn klw-hbtn--line" href="{ENQ}"{NEWTAB}>Help Me Choose a Talk</a></div></div>
<ul class="klw-hfacts">{"".join(f'<li>{I(i)}<span class="mlt-hf"><b>{t}</b><small>{d}</small></span></li>' for i, t, d in hfacts)}</ul></div>''', "klw-hero kaf-hero", wrap=False)

# ================================================================ 2 FEATURED (picture cards, strip on top)
feat = [("Presentation Skills", "Plan, structure and deliver a talk with confidence, and keep the room with you."),
        ("Change Management", "Help people understand change at work, accept it and move through it together."),
        ("Time Management", "Plan the day, set priorities and protect time for the work that matters most."),
        ("Stress Management", "Spot the signs of stress early and use simple, practical ways to manage it."),
        ("Emotional Intelligence", "Understand your own emotions and other people’s, and respond with care."),
        ("Customer Service", "Deliver service customers notice, from the first hello to the follow-up.")]
assert len({T(n)["area"]["key"] for n, _ in feat}) == 6, "six areas"
def fcard(name, line):
    t = T(name); a = t["area"]
    inner = (f'<span class="mlt-fc__top"><span class="mlt-pill"><span class="mlt-pdot">{I(a["icon"], 13)}</span>{a["short"]}</span>'
             f'<span class="mlt-fc__art">{I(a["icon"], 54)}<span class="mlt-spark">{I("spark", 20)}</span></span>{HILLS}</span>'
             f'<span class="mlt-fc__b"><b>{t["name"]}</b><small>{line}</small><em>View talk {I("arrow", 16)}</em></span>')
    return "<li>" + ext(t["url"], inner, "mlt-fc").replace("<a ", f"<a{cv(a['tone'])} ", 1) + "</li>"
sec("featured", head("Featured topics", two("Start with these", "lunch talks"),
        "Six popular talks from six areas: a good first choice for any team. Each one opens its own page with the outline and delivery options.")
    + '<ul class="mlt-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ 3 TOPIC DIRECTORY (chips + search + paged tiles)
# Tweaks 2 (user, 2026-12-04): "Reduce the number of mlt-chips such that the entire chips span the content width … the chips
# width combined fills in the content width." → All + the CHIPS largest areas (ties: catalogue order), one row at 1180 that
# stretches to the row's width (LOOK); every tile keeps its area label, and search and All still reach every talk.
CHIPS = 6
CHIP_AREAS = [a for a in AREAS if a in sorted(AREAS, key=lambda a: -len(a["talks"]))[:CHIPS]]
chips = (f'<li><button type="button" class="mlt-chip is-on" data-area="all" aria-pressed="true">All topics <b>{N}</b></button></li>'
         + "".join(f'<li><button type="button" class="mlt-chip" data-area="{a["key"]}" aria-pressed="false"{cv(a["tone"])}><i></i>{a["short"]} <b>{len(a["talks"])}</b></button></li>'
                   for a in CHIP_AREAS))
def tile(t):
    a = t["area"]
    s = (re.sub(r"&amp;", "&", t["name"]) + " " + t["hub"]).lower().replace("’", "'")
    inner = f'<span class="mlt-tile__ar">{a["short"]}</span><b>{t["name"]}</b><em>View talk {I("arrow", 15)}</em>'
    link = ext(t["url"], inner, "mlt-tile").replace("<a ", f'<a title="{t["name"]} Lunch Talk in {COUNTRY}"{cv(a["tone"])} ', 1)
    return f'<li data-area="{a["key"]}" data-s="{s.replace(chr(34), "")}">{link}</li>'
tiles = "".join(tile(t) for t in sorted(BY_URL.values(), key=lambda t: t["name"].lower()))
sec("topics", f'''<div class="kaf-headrow kaf-headrow--search">{head("Topic directory", two(f"Browse all {N}", "lunch talk topics"),
        f"Every lunch talk we run in {COUNTRY}, A to Z. Choose an area or search by name, then open any talk to see its outline and delivery options.")}
<div class="kaf-search kaf-search--sm"><form class="kaf-sform" role="search"><label class="kaf-sr" for="mlt-q">Search the {N} lunch talks</label><span class="kaf-sform__ic">{I("search", 18)}</span><input id="mlt-q" class="kaf-q mlt-q" type="search" placeholder="Search talks…" autocomplete="off"><button type="submit">Search</button></form></div></div>
<div class="mlt-dir"><ul class="mlt-chips" aria-label="Talk areas">{chips}</ul>
<ul class="mlt-tiles" aria-label="Lunch talks">{tiles}</ul>
<div class="mlt-pg"><p class="mlt-status" aria-live="polite">Showing <b class="mlt-count">{N}</b> of {N} talks</p><div class="mlt-nav"><button type="button" class="mlt-pgprev" aria-label="Previous talks" disabled>{I("chevl", 18)}</button><span class="mlt-dots" role="group" aria-label="Pages of talks"></span><button type="button" class="mlt-pgnext" aria-label="Next talks">{I("chevr", 18)}</button></div></div>
<p class="mlt-empty" hidden>No talk matches your search. <button type="button" class="mlt-reset">Show all {N} talks</button></p></div>''', "klw-sec klw-sec--tint")

# ================================================================ 4 WHAT IS (intro + four cards + glass strip)
caps = [("clock", "tangerine", "Fits the lunch hour", "A focused session that ends in time for the afternoon’s work."),
        ("msgs", "teal", "Relaxed and open", "An informal setting where people feel free to ask and share."),
        ("users", "berry", "Learn together", "Colleagues from different teams learn side by side."),
        ("trend", "indigo", "Use it the same week", "Practical ideas people can try straight after the talk.")]
facts = [("clock", "tangerine", "Length", "60 minutes, longer on request"), ("cal", "teal", "When", "The lunch hour, or a time that suits you"),
         ("pin", "berry", "Where", "Your office, online or a venue"), ("users", "indigo", "Who attends", "Any team, any level"),
         ("coffee", "gold", "Lunch", "Provided by you or brought by staff"), ("gear", "tangerine", "Tailoring", "Examples from your workplace")]
sec("what", f'''<div class="klw-achieve"><div class="klw-intro"><p class="klw-eyebrow">Learning that fits the working day</p>
<h2 class="klw-intro__h">{two("What is a lunch", "&amp; learn talk?")}</h2><span class="klw-intro__rule"></span>
<p>A lunch &amp; learn talk is a short, focused training session held over the lunch hour. Your team learns something useful while they eat, without taking a day out of the diary.</p>
<p>Talks usually run for 60 to 90 minutes in a relaxed, less formal setting: a cafeteria, a conference room or an auditorium. Lunch can be provided by the organisation or brought by each person.</p>
<p>Each talk centres on one practical topic, with time for questions and discussion, so people go back to work with ideas they can use straight away.</p></div>
<ul class="klw-cats2 mlt-caps">{"".join(f"<li class='mlt-cap'{cv(t)}><span class='mlt-cap__top'>{gic(i, t)}<span class='mlt-cap__n'>{k + 1:02d}</span></span><h3>{a}</h3><p>{b}</p></li>" for k, (i, t, a, b) in enumerate(caps))}</ul></div>
<ul class="klw-strip klw-glass">{"".join(f"<li{cv(t)}>{I(i)}<b>{a}</b>{b}</li>" for i, t, a, b in facts)}</ul>
<p class="mlt-avail"><a href="{TOP}">{I("book", 24)}<span>Available talks: {N} talks across {K} topic areas</span></a></p>''')
# Tweaks 3 follow-up (user, 2026-12-04: "Can you add the 'Available courses: ...'"): the leadership page's .sl-avail line
# under its "What is" strip ("Available courses: 44 courses across 6 capability areas" → #sl-browse), for talks → the directory

# 5 BENEFITS removed 2026-12-04 (user, All mother pages · Tweaks 2: not in the mock-ups); ben() stays for the tailored cards
def ben(i, t, a, b, cls="mlt-ben"):
    return f"<li class='{cls}'{cv(t)}><span class='mlt-ben__ic'>{I(i, 24)}</span><span><h3>{a}</h3><p>{b}</p></span></li>"

# ================================================================ 6 PROBLEMS (a need → one real talk each, six areas)
probs = [("Meetings run long and decisions drift.", "Run focused meetings with a clear purpose, agenda and outcome.", "Meeting Management"),
         ("Feedback is avoided, or it lands badly.", "Give and receive feedback that is honest, useful and respectful.", "Giving and Receiving Feedback"),
         ("People are stretched and running on empty.", "Build the habits that help people cope with pressure and recover.", "Building Resilience"),
         ("Small disagreements turn into conflict.", "Handle disagreement early and fairly, before it escalates.", "Conflict Resolution"),
         ("Customers are getting harder to handle.", "Stay calm, listen and turn a difficult conversation around.", "Handling a Difficult Customer"),
         ("New managers are finding their feet.", "Help first-time managers delegate, give feedback and lead a team.", "Developing New Managers")]
assert len({T(c)["area"]["key"] for _, _, c in probs}) == 6, "six areas"
def prob(p, l, c):
    t = T(c); a = t["area"]
    return (f'<li class="klw-card mlt-prob"{cv(a["tone"])}><span class="mlt-prob__top">{gic(a["icon"], a["tone"], 22)}{tag(a["short"], a["tone"])}</span><h3>{p}</h3><p>{l}</p>'
            f'<span class="mlt-prob__rec"><span class="klw-rec">Recommended talk</span>' + ext(t["url"], f'{t["name"]} {I("arrow", 16)}', "klw-link") + "</span></li>")
sec("problems", head("Start with the need", two("What does your team need", "to talk about?"),
        "Six common workplace challenges, each with a lunch talk that tackles it.")
    + '<ul class="klw-g3">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("compass", "Not sure which talk fits?", "Tell us about your team and what you want to change, and we’ll suggest the right talks.", "Get a recommendation", ENQ),
    "klw-sec klw-sec--tint")

# ================================================================ 7 PATHWAYS (three audiences, three real talks each)
paths = [("user", "tangerine", "Everyone", "All employees", "Everyday skills that make work calmer, clearer and more productive.",
          ["Active Listening", "Avoiding Procrastination", "Work-Life Balance"]),
         ("users", "teal", "Teams", "Teams &amp; front-line staff", "Work well together and handle customers and colleagues with confidence.",
          ["Teamwork and Team Building", "Dealing with Difficult People", "Telephone Etiquette"]),
         ("crown", "indigo", "Managers", "Managers &amp; leaders", "Coach, motivate and get the best from the people you lead.",
          ["Coaching and Mentoring", "Performance Management", "Employee Motivation"])]
def path(i, t, lv, nm, d, cs):
    ol = "".join("<li>" + ext(T(c)["url"], f'<span class="klw-num">{k + 1}</span>{T(c)["name"]}') + "</li>" for k, c in enumerate(cs))
    return (f'<li class="klw-card klw-path"{cv(t)}><div class="klw-path__top"><span class="klw-path__ic">{I(i, 34)}</span><div>{tag(lv, t)}<h3>{nm}</h3><p>{d}</p></div></div>'
            f'<p class="klw-path__h">Start with</p><ol>{ol}</ol></li>')
sec("pathways", head("Who it’s for", two("Talks for", "every team"), "Whoever your audience, there is a clear place to begin.")
    + '<ul class="klw-g3">' + "".join(path(*p) for p in paths) + "</ul>"
    + gband("layers", "Planning a series?", "Combine several talks into a programme for one team or the whole organisation, over weeks or months.", "Plan a series", ENQ))

# ================================================================ 8 TAILORED (three round-icon cards + a pill line)
tail = [("target", "tangerine", "Choose the right topic", "We help you pick the talk that fits what your team needs right now."),
        ("doc", "teal", "Use examples from your workplace", "Scenarios and examples drawn from your sector and the way your team works."),
        ("spark", "berry", "Make it practical", "Activities, discussion and takeaways that people can use the same week.")]
sec("tailored", head("Tailored to your team", two("A lunch talk shaped around", "your team’s goals"),
        "Every talk can be adjusted to your people, your sector and the challenges they face.")
    + '<ul class="mlt-bens mlt-bens--3">' + "".join(ben(*b, cls="mlt-ben mlt-ben--card") for b in tail) + "</ul>"
    + f'<p class="mlt-pline">{I("pin", 20)}<span>Available onsite at your office, live online, or at a venue arranged for your team</span></p>',
    "klw-sec")

# ================================================================ 9 HOW A TALK RUNS (the steps panel + what your team gets)
dsteps = [("search", "tangerine", "Choose", "You pick a topic, or we recommend one from your team’s needs."),
          ("doc", "teal", "Tailor", "We adapt the examples and activities to your workplace and audience."),
          ("msg", "berry", "Talk", "A facilitator delivers a focused, engaging talk over lunch."),
          ("msgs", "indigo", "Discuss", "Your team asks questions and shares experience in open discussion."),
          ("checkc", "gold", "Take away", "Everyone leaves with practical ideas to use the same week.")]
gets = ["A focused 60-minute talk on one topic", "Examples from their own work", "Time to discuss and share experience", "Questions answered",
        "Practical takeaways", "A facilitator who keeps it moving", "Ideas to use the same week"]
def dstep(k, i, t, nm, d):
    chev = f'<span class="klw-step__chev" aria-hidden="true">{I("chevr", 16)}</span>' if k < 4 else ""
    return (f'<li{cv(t)}><div class="klw-step__top"><span class="klw-tile3d">{I(i, 24)}</span><span><small>Step {k + 1}</small><b>{nm}</b></span></div>'
            f'<span class="klw-step__d">{d}</span>{chev}</li>')
sec("how", head("How it works", two("How a lunch talk", "runs"), "A simple process, from the first conversation to ideas your team uses at work.")
    + '<ol class="klw-steps">' + "".join(dstep(k, *s) for k, s in enumerate(dsteps)) + "</ol>"
    + f'<div class="klw-expect">{I("checkc", 40)}<b>What your team gets</b><ul>' + "".join(f"<li>{I('check', 18)}{x}</li>" for x in gets) + "</ul></div>")

# ================================================================ 10 SESSION LENGTHS (the formats table, no prices)
fmts = [("coffee", "60-minute lunch talk", "60 minutes", "Busy teams and one focused topic", "Learning that fits the lunch hour.", True),
        ("clock", "2-hour session", "2 hours", "A topic with more practice and discussion", "More time for questions and activities.", False),
        ("cal", "3-hour session", "3 hours", "Building one skill in more depth", "Room for practice and group exercises.", False),
        ("cal", "4-hour session", "4 hours", "A half-day workshop on one topic", "Depth, practice and action planning.", False),
        ("layers", "A series of talks", "Several talks over weeks", "An ongoing learning programme", "Builds a habit of learning over time.", False)]
fh = [("users", "tangerine", "Format"), ("clock", "teal", "Duration"), ("target", "berry", "Best for"), ("monitor", "indigo", "Delivery"), ("star", "gold", "Key benefit")]
def frow(i, nm, du, bf, kb_, std):
    chips_ = "".join(f'<span class="klw-chip klw-chip--on">{x}</span>' for x in ("Onsite", "Live online"))
    s = ' <small class="mlt-std">Standard</small>' if std else ""
    return (f'<tr><th><span>{I(i, 20)}{nm}{s}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips_}</td><td data-l="Key benefit"><ul><li>{kb_}</li></ul></td></tr>')
sec("formats", head("Session lengths", two("From a lunch hour", "to half a day"),
        "Most talks run for 60 minutes over lunch. Need more time? The same topics can run as longer sessions of 2, 3 or even 4 hours.")
    + '<div class="klw-cmp klw-fmt"><table><thead><tr>' + "".join(f'<th><span><span class="klw-gic"{cv(t)}>{I(i, 20)}</span>{x}</span></th>' for i, t, x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("compass", "Help me choose the right length", "Tell us about your team, your topic and your timetable, and we’ll suggest the best format.", "Get a recommendation", ENQ),
    "klw-sec klw-sec--tint")

# ================================================================ 11 MORE WAYS TO TRAIN (the domain's other KTI pages, real)
rel = [("crown", "tangerine", f"Leadership Training Courses in {COUNTRY}", LEAD, "Every leadership course in one place, from first-time managers to senior leaders."),
       ("layers", "teal", f"Corporate Training Courses in {COUNTRY}", HUB, "Full courses in every skill area, from half a day to several days."),
       ("gear", "indigo", f"Customized Corporate Training in {COUNTRY}", CUSTOM, "A programme designed around your organisation, your people and your goals.")]
sec("related", head("More ways to train", two("More ways to train", "with us"),
        "Looking for something longer? Explore our leadership courses, our full course list and fully customised training.")
    + '<ul class="klw-g3">' + "".join("<li>" + ext(u, f'{gic(i, t)}<span class="mlt-relt"><h3>{a}</h3><p>{b}</p></span><span class="mlt-relgo">{I("arrow", 18)}</span>', "klw-card klw-rel").replace("<a ", f"<a{cv(t)} ", 1) + "</li>"
                                    for i, t, a, u, b in rel) + "</ul>")

# ================================================================ 12–13 TESTIMONIALS (the leadership page's three real reviews) + logo strip
revs = [("FrieslandCampina Development Centre AMEA Pte Ltd", "Yes, because it helped me learn the basics of critical thinking to generate new ideas, analyze articles, and make arguments."),
        ("ITOL ASIA", "Yes definitely, since it teaches a fresh, highly constructive approach to problem-solving and team collaboration."),
        ("Nanyang Polytechnic", "Yes, the strategic frameworks shared are highly practical and worth learning for career growth.")]
LOGO = {nm: (f, w, h) for f, w, h, nm in STRIP}
sec("testimonials", head("What our clients say", two("Real feedback.", "Real impact."))
    + '<ul class="kaf-rv3">' + "".join(f'<li class="kaf-rv mlt-rv"><span class="mlt-rvq">{I("quote", 22)}</span><blockquote>“{q}”</blockquote>'
                                    f'<p class="mlt-rvby"><span class="mlt-rvlogo"><img src="{UP}{LOGO[nm][0]}" alt="{nm} logo" width="{LOGO[nm][1]}" height="{LOGO[nm][2]}" loading="lazy" decoding="async"></span>'
                                    f'<span><b>{nm}</b><small>Course participant</small></span></p></li>' for nm, q in revs) + "</ul>",
    "klw-sec kaf-sec--cream")
# the organisations' logo strip (trust) removed 2026-12-04 (user, All mother pages · Tweaks 2: not in the mock-ups)

# ================================================================ NEW 2026-12-04 (user, All mother pages · Tweaks 2: "If there are missing sections
# we did not include in the templates, please include them for all the web pages"): the leadership mock-ups' 07 compare ·
# 08 journey · 09 skills · 10 applications · 15 facilitators · 17 practice · 18 insights, in this page's words and theme
# 07 COMPARE (the leadership compare cards; first row = the talk's area)
cmp = [("Active Listening", "Conversations go in circles and people talk past each other",
        "Listen fully, check understanding and respond with care", "Every team, at any level"),
       ("Building Resilience", "People are stretched and the pressure keeps building",
        "Practical habits for coping with pressure and recovering", "Busy, high-pressure teams"),
       ("Critical Thinking", "Decisions rest on assumptions rather than evidence",
        "Question assumptions and weigh the evidence before acting", "Specialists, analysts and managers"),
       ("Change Management", "A new system, structure or way of working is unsettling people",
        "Help people understand change, accept it and move through it together", "Teams facing a reorganisation or new system")]
assert len({T(c)["area"]["key"] for c, *_ in cmp}) == 4, "four areas"
def crow(icon, k, v):
    return f'<span class="klw-ccard__r">{I(icon, 18)}<span><strong>{k}</strong>{v}</span></span>'
def ccard(c, w, pu, b):
    t = T(c); a = t["area"]
    inner = (f'<span class="klw-ccard__h">{gic(a["icon"], a["tone"], 22)}<b>{t["name"]}</b></span><span class="klw-ccard__b">'
             + crow("layers", "Area", a["short"]) + crow("target", "When to choose", w) + crow("compass", "Main purpose", pu) + crow("users", "Best for", b) + "</span>")
    return "<li>" + ext(t["url"], inner, "klw-ccard").replace("<a ", f"<a{cv(a['tone'])} ", 1) + "</li>"
sec("compare", head("Shortlist with confidence", two("Compare popular", "talks"),
        "See how four of our most requested lunch talks differ, so you can pick the right one for your team and your goals.")
    + '<ul class="klw-ccards">' + "".join(ccard(*c) for c in cmp) + "</ul>", "klw-sec klw-sec--tint")

# 08 JOURNEY (the leadership journey steps + outcomes)
jsteps = [("target", "tangerine", "Start", "Pick one talk on the need your team feels most right now."),
          ("msgs", "teal", "Discuss", "Questions and open discussion turn the ideas into your team’s own."),
          ("checkc", "berry", "Try", "People use one idea at work in the same week."),
          ("cal", "indigo", "Repeat", "A regular series, monthly for example, keeps the learning going."),
          ("sprout", "gold", "Embed", "Learning becomes part of how your organisation works.")]
outcomes = ["Practical ideas people use the same week", "More open conversations across teams and levels",
            "Stronger everyday skills, one topic at a time", "Colleagues from different teams who know each other better",
            "A visible sign that you invest in your people", "A steady habit of learning, without time away from work"]
st = [f'<li class="klw-card"{cv(t)}><span class="mlt-jic">{I(i, 26)}<span class="mlt-jn">{k + 1}</span></span><span class="mlt-jt"><h3>{nm}</h3><p>{d}</p></span></li>'
      for k, (i, t, nm, d) in enumerate(jsteps)]
sec("journey", head("From one talk to a learning habit", two("Lunch talk", "journey"),
        "Most organisations start with a single talk. This is how one lunch hour grows into a habit of learning.")
    + f'<div class="klw-journey"><ol class="mlt-jsteps">{"".join(st)}</ol><div class="klw-card klw-outc"><h3>{I("target", 24)}Outcomes</h3><ul>'
    + "".join(f'<li><span class="klw-tick">{I("check", 14)}</span>{o}</li>' for o in outcomes) + "</ul></div></div>")

# 09 SKILLS (the leadership skill cards; the tag is a talk area, in its colour)
AREA = {a["short"]: a for a in AREAS}
skills = [("Communication", "Communication", "Listen well, speak clearly and handle difficult conversations with confidence."),
          ("Well-being", "Resilience", "Manage pressure, look after well-being and recover from setbacks."),
          ("Productivity", "Productivity", "Plan the day, set priorities and get past procrastination."),
          ("Teamwork", "Collaboration", "Work well with colleagues, resolve friction early and build trust."),
          ("Thinking", "Problem solving", "Think critically, weigh the options and solve problems creatively."),
          ("Customers &amp; Sales", "Customer focus", "Serve customers well and handle difficult ones calmly.")]
def skill(ar, nm, d):
    a = AREA[ar]
    return f"<li class='klw-cat klw-skill'{cv(a['tone'])}>{gic(a['icon'], a['tone'])}<div>{tag(a['short'], a['tone'])}<h3>{nm}</h3><p>{d}</p></div></li>"
sec("skills", head("What your team takes away", two("Skills &amp;", "capabilities"),
        f"Our lunch talks build the everyday capabilities {DEMONYM} teams use at work, one practical topic at a time.")
    + '<ul class="klw-g3">' + "".join(skill(*x) for x in skills) + "</ul>"
    + f'<div class="klw-k2c">{I("chart", 30)}<b>From knowledge to capability</b><span>Short, practical talks people can use the same week, for their team and your organisation.</span>'
      f'<a class="klw-btn" href="{TOP}">Browse all {N} topics {I("arrow", 18)}</a></div>', "klw-sec klw-sec--tint")

# 10 APPLICATIONS (the leadership function cards)
apps = [("gear", "tangerine", "Operations", ["Run shorter, sharper meetings", "Plan and prioritise the working week", "Work safely and look out for each other", "Solve everyday problems together"]),
        ("trend", "teal", "Sales &amp; marketing", ["Open and close conversations with confidence", "Handle objections calmly", "Negotiate agreements both sides accept", "Keep motivation high all quarter"]),
        ("phone", "berry", "Customer service", ["Handle difficult customers calmly", "Use professional phone and email etiquette", "Listen and respond with empathy", "Recover well when things go wrong"]),
        ("heart", "indigo", "HR &amp; people teams", ["Support well-being and resilience", "Build respect and inclusion at work", "Introduce new policies and changes", "Encourage a habit of learning"]),
        ("tree", "gold", "Project teams", ["Take on new tasks with a clear plan", "Communicate clearly across functions", "Give and receive useful feedback", "Keep the team aligned and motivated"]),
        ("crown", "tangerine", "Management", ["Coach and motivate the team", "Delegate and give feedback well", "Lead people through change", "Manage performance fairly"])]
sec("applications", head("Lunch talks where work actually happens", two("Workplace", "applications"),
        "Lunch talks help every function work on its own everyday challenges, one focused topic at a time.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-fn'{cv(t)}><div class='klw-fn__h'>{gic(i, t)}<h3>{nm}</h3></div><ul>" + "".join(f"<li>{x}</li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps) + "</ul>"
    + gband("msgs", "Discuss your use cases", "Talk to our team about your departments’ challenges and the talks that would help them most.", "Discuss your use cases", ENQ),
    "klw-sec klw-sec--work")

# 15 FACILITATORS (the leadership criteria cards)
crit = [("cap", "tangerine", "Subject expertise", "Sound knowledge of the topic, its models and good practice."),
        ("msg", "teal", "Engaging delivery", "A lively, interactive style that holds attention over lunch."),
        ("user", "berry", "Audience fit", "Matched to your team’s level, function and learning needs."),
        ("building", "indigo", "Workplace relevance", "Experience of workplaces like yours, and examples to match."),
        ("monitor", "gold", "Onsite or online", "At ease leading a talk in the room or live online."),
        ("gear", "tangerine", "Your requirements", "Matched to your goals, your timetable and your format.")]
sec("facilitators", head("The right speaker for your team", two("Expert", "facilitators"),
        "We match every talk with a facilitator who knows the topic, engages a lunchtime audience and suits your team.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-card klw-fac'{cv(t)}>{I(i, 30)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in crit) + "</ul>"
    + gband("users", "Matched to your team", "We match facilitators to your topic, audience and setting for a relevant, engaging talk.", "Find the right facilitator", ENQ),
    "klw-sec klw-sec--tint")

# 17 PRACTICE and 18 INSIGHTS: not built (the Seychelles leadership page has neither; section-map.md)

# ================================================================ 14 ACROSS <COUNTRY>: 4 cards beside a photo + the places line, NO MAP
# (section-map.md → open question 6; the Seychelles leadership page's "in the Seychelles context" section)
kways = [("users", "tangerine", "Onsite at your office", "We come to your workplace on Mahé, Praslin or La Digue."),
         ("monitor", "teal", "Live online", "Interactive talks for teams wherever they work."),
         ("building", "berry", "A venue arranged for your team", "A suitable venue near your team, arranged for your group."),
         ("cal", "indigo", "One point of contact", "One enquiry covers the topic, the date, the format and the details.")]
sec("local", head(f"Delivered across {COUNTRY}", two("Lunch talks", f"across {COUNTRY}"),
        f"We run lunch talks across {COUNTRY}, on Mahé, Praslin and La Digue, onsite at your office, at a venue near your team or live online.")
    + f'''<div class="mlt-loc"><ul class="mlt-ways">{"".join(f"<li class='klw-card kaf-way'{cv(t)}>{gic(i, t)}<span><h3>{a}</h3><p>{b}</p></span></li>" for i, t, a, b in kways)}</ul>
<div class="mlt-lph" data-img="IMG-03">{pic("IMG-03", "50% 45%")}</div></div>
<p class="mlt-places">{I("pin", 20)}<span><b>Also available in</b> {", ".join(CITIES)}</span></p>''',
    "klw-sec klw-sec--soft")

# ================================================================ 15 CTA band (photo right, a chip row under the buttons)
cchips = [("clock", "Quick response"), ("monitor", "Flexible delivery"), ("bulb", "Practical topics"), ("target", "Tailored recommendations")]
sec("cta", f'''<div class="kaf-cta__ph" data-img="IMG-02">{pic("IMG-02", "50% 40%")}</div><div class="klw-wrap kaf-cta__in"><p class="klw-hero__eye">Invest in your people</p>
<h2>Bring practical learning <span>into your next lunch hour</span></h2>
<p>Give your team a focused, practical talk that fits the working day. Choose from {N} topics, or tell us what your team needs and we’ll recommend the right one.</p>
<div class="klw-hero__ctas"><a class="klw-hbtn klw-hbtn--fill" href="{ENQ}"{NEWTAB}>Request a proposal</a><a class="klw-hbtn klw-hbtn--line" href="{TOP}">Browse all {N} topics</a></div>
<ul class="mlt-cchips">{"".join(f"<li>{I(i, 18)}<span>{x}</span></li>" for i, x in cchips)}</ul></div>''',
    "kaf-cta kaf-range", wrap=False)

# ================================================================ 16 FAQ: exactly 10, two columns of five
QA = [
 ("What is a lunch &amp; learn talk?", "A short, practical training session held over the lunch hour. A facilitator talks about one workplace topic, with time for questions and discussion, while your team has lunch."),
 ("How long is a lunch talk?", "A standard talk runs for 60 minutes. If you need more time, the same topics can run as longer sessions of 2, 3 or even 4 hours."),
 ("Who are lunch talks for?", "Any team at any level: new starters, front-line and support staff, specialists, managers and leaders. A talk can be run for one team or for people from across the organisation."),
 ("Can you tailor a talk to our organisation?", "Yes. Tell us about your team, your sector and what you want to change, and we adapt the examples, scenarios and activities to fit."),
 ("Do you run talks onsite and online?", f"Yes. Talks can run onsite at your office anywhere in {COUNTRY}, at a venue near your team, or live online for people working in different locations."),
 ("How many people can attend?", "Lunch talks work for small teams and larger groups. Tell us your numbers when you enquire and we’ll suggest the best format for your group."),
 ("Can you help us choose a topic?", "Yes. Describe your team and the challenge you want to address, and we will recommend the talks that fit, or a series of talks over several weeks."),
 ("What do you need from us for a proposal?", "The topic or the challenge, who will attend and how many, onsite or online, the length you have in mind and your preferred dates."),
 ("Which topics can we choose from?", f"{N} lunch talk topics in {K} areas, from communication and productivity to well-being, leadership, customer service and workplace safety. Browse or search them all in the topic directory above."),
 ("How do we book a lunch talk?", f"Send us an enquiry through our <a href=\"{CONTACT}\"{NEWTAB}>Contact page</a> or email contact@knowlesti.sg: we reply within 1 working day with questions or a first recommendation, then send a tailored proposal.")]
assert len(QA) == 10
def faq(k, q, a):
    return (f'<details class="klw-faq mlt-faq" name="mlt-faq"><summary><span class="mlt-qn">{k:02d}</span><span>{q}</span><span class="mlt-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Frequently asked questions", two("Common questions about", "lunch talks"))
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>",
    "klw-sec klw-sec--tint mlt-faqsec")

# ENQUIRY removed (Tweaks 2, user 2026-12-04): no form on this page; the buttons open CONTACT.

# ---------------------------------------------------------------- order: the Seychelles leadership page's 19 (section-map.md; was the leadership mock-ups' 01–21 (user, 2026-12-04, All mother pages ·
# Tweaks 2: "we did not follow the template's order of sections"): topics = 05, tailored = 14 (custom), how = 12 (delivery);
# no enquiry section since Tweaks 2
ORDER = ["hero", "what", "problems", "featured", "topics", "pathways", "compare", "journey", "skills", "applications", "local",
         "how", "formats", "tailored", "facilitators", "testimonials", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="mlt-([a-z]+)"', h).group(1)
assert sorted(map(_id, H1)) == sorted(ORDER)
H1.sort(key=lambda h: ORDER.index(_id(h)))


# ================================================================ CSS: the leadership structure in the theme (kti_mother) + this page's own layer
SKY = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 60' preserveAspectRatio='none'%3E%3Cpath fill='%23fff' "
       "d='M0 60V44h14V30h10v-8h8v8h10v14h12V20h6V8h4v12h6v24h14V34h18v26h8V26h20v18h10V14h12v30h10V36h16v-8h10v32h6V22h8v-6h6v6h8v38h12V40h16v20h10V30h14v-6h10v36h8V18h16v42h12V34h10v-8h6v8h12v26h10V28h18v32h14V38h12v22z'/%3E%3C/svg%3E")
OWN = r"""
/* ---------------------------------------------------------------- lunch mother page layer (2026-12-03): palette A + its own cards */
.mlt-page.klw{--tangerine:@tangerine@;--teal:@teal@;--berry:@berry@;--indigo:@indigo@;--gold:@gold@;
  --green:@teal@;--orange:@tangerine@;--purple:@indigo@;--red:@accent@;--pink:@berry@}
/* featured: picture cards with the strip on top (deep colour, a soft skyline, the card art, the area pill) */
.mlt-page .mlt-fcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-fcs>li{min-width:0}
.mlt-page .mlt-fc{display:flex;flex-direction:column;height:100%;border:1px solid @line@;border-radius:20px;overflow:hidden;background:#fff;color:inherit;text-decoration:none;
  box-shadow:0 16px 34px -26px rgba(27,36,64,.55);transition:transform .2s,box-shadow .2s}
.mlt-page .mlt-fc:hover{transform:translateY(-4px);box-shadow:0 24px 44px -26px color-mix(in srgb,var(--c) 70%,transparent)}
.mlt-page .mlt-fc__top{position:relative;display:grid;place-items:center;height:156px;overflow:hidden;
  background:radial-gradient(60% 85% at 50% 118%,color-mix(in srgb,var(--c) 85%,transparent) 0,transparent 72%),linear-gradient(165deg,@deep@ 0,@deep2@ 100%)}
.mlt-page .mlt-fc__top::after{content:"";position:absolute;left:0;right:0;bottom:0;height:46px;background:url("@SKY@") bottom/100% 100% no-repeat;opacity:.13}
.mlt-page .mlt-fc__top svg{position:relative;z-index:1;width:72px;height:72px;filter:drop-shadow(0 8px 12px rgba(0,0,0,.3));transition:transform .25s}
.mlt-page .mlt-fc:hover .mlt-fc__top svg{transform:translateY(-3px) scale(1.04)}
.mlt-page .mlt-pill{position:absolute;z-index:2;top:12px;left:12px;display:inline-flex;align-items:center;gap:7px;padding:5px 11px 5px 9px;border-radius:999px;
  background:#fff;color:@navy@;font-size:12px;font-weight:700;line-height:1.2;white-space:nowrap}
.mlt-page .mlt-pill i,.mlt-page .mlt-chip i{display:inline-block;flex:none;width:9px;height:9px;border-radius:50%;background:var(--c)}
.mlt-page .mlt-fc__b{display:flex;flex-direction:column;flex:1;padding:18px 22px 20px}
.mlt-page .mlt-fc__b b{font-family:"Plus Jakarta Sans","Inter",sans-serif;font-size:19px;font-weight:800;line-height:1.25;color:@navy@}
.mlt-page .mlt-fc__b small{margin-top:7px;font-size:14.5px;line-height:1.55;color:@mut@}
.mlt-page .mlt-fc__b em,.mlt-page .mlt-tile em{display:inline-flex;align-items:center;gap:6px;margin-top:auto;padding-top:14px;font-style:normal;font-size:14.5px;font-weight:800;color:@accent@}
.mlt-page .mlt-fc__b em svg,.mlt-page .mlt-tile em svg{transition:transform .2s}
.mlt-page .mlt-fc:hover em svg,.mlt-page .mlt-tile:hover em svg{transform:translateX(3px)}
/* topic directory: area chips (wrapping; one scrolling row on phones), talk tiles 3 × 4 a page, a pager */
.mlt-page .mlt-dir{margin-top:6px}
.mlt-page .mlt-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px;padding:0;list-style:none}
.mlt-page .mlt-chip{display:inline-flex;align-items:center;gap:7px;padding:8px 14px;border:1px solid @line@;border-radius:999px;background:#fff;color:@navy@;
  font:700 13.5px/1.2 "Inter",sans-serif;cursor:pointer;transition:background .2s,color .2s,border-color .2s,transform .2s}
.mlt-page .mlt-chip b{font-weight:700;color:@mut@}
.mlt-page .mlt-chip:hover{transform:translateY(-2px);border-color:@primary@}
.mlt-page .mlt-chip.is-on{background:@deep@;border-color:@deep@;color:#fff}
.mlt-page .mlt-chip.is-on b{color:@sun@}
.mlt-page .mlt-chip.is-on i{box-shadow:0 0 0 2px #fff}
.mlt-page .mlt-chip:focus-visible,.mlt-page .mlt-tile:focus-visible,.mlt-page .mlt-fc:focus-visible{outline:3px solid @primary@;outline-offset:2px}
.mlt-page .mlt-tiles{--th:124px;--rows:4;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:var(--th);gap:14px;align-content:start;margin:0;padding:0;list-style:none}
.mlt-page .mlt-tiles.is-full{min-height:calc(var(--rows) * var(--th) + (var(--rows) - 1) * 14px)}
.mlt-page .mlt-tiles>li{min-width:0}
.mlt-page .mlt-tiles>li[hidden]{display:none!important}
.mlt-page .mlt-tile{position:relative;display:flex;flex-direction:column;height:100%;padding:14px 18px 14px 22px;border:1px solid @line@;border-radius:14px;background:#fff;
  color:inherit;text-decoration:none;overflow:hidden;transition:transform .2s,box-shadow .2s,border-color .2s}
.mlt-page .mlt-tile::before{content:"";position:absolute;left:0;top:0;bottom:0;width:5px;background:var(--c)}
.mlt-page .mlt-tile:hover{transform:translateY(-3px);border-color:color-mix(in srgb,var(--c) 45%,#fff);box-shadow:0 16px 30px -24px color-mix(in srgb,var(--c) 80%,transparent)}
.mlt-page .mlt-tile__ar{font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--c);line-height:1.3}
.mlt-page .mlt-tile b{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;line-clamp:2;overflow:hidden;flex-shrink:0;margin-top:5px;
  font-family:"Plus Jakarta Sans","Inter",sans-serif;font-size:16.5px;font-weight:800;line-height:1.28;color:@navy@}
.mlt-page .mlt-tile em{padding-top:6px;font-size:13.5px}
.mlt-page .mlt-pg{display:flex;align-items:center;justify-content:space-between;gap:12px 20px;flex-wrap:wrap;margin-top:18px}
.mlt-page .mlt-status{margin:0;font-size:14.5px;color:@mut@}
.mlt-page .mlt-status b{color:@navy@}
.mlt-page .mlt-nav{display:flex;align-items:center;gap:10px}
.mlt-page .mlt-pgprev,.mlt-page .mlt-pgnext{display:grid;place-items:center;width:42px;height:42px;padding:0;border:1px solid @line@;border-radius:50%;background:#fff;color:@navy@;cursor:pointer;transition:background .2s,color .2s}
.mlt-page .mlt-pgprev:hover:not(:disabled),.mlt-page .mlt-pgnext:hover:not(:disabled){background:@primary@;border-color:@primary@;color:#fff}
.mlt-page .mlt-pgprev:disabled,.mlt-page .mlt-pgnext:disabled{opacity:.4;cursor:default}
.mlt-page .mlt-dots{display:flex;align-items:center;gap:6px}
.mlt-page .mlt-dots button{width:10px;height:10px;padding:0;border:0;border-radius:999px;background:@line@;cursor:pointer;transition:width .2s,background .2s}
.mlt-page .mlt-dots button.is-on{width:26px;background:@primary@}
/* dots on every view (user, 2026-12-04, Lunch Mother · Tweaks 3: "All" showed "Page 1 of N"); the gap beats the leadership
   layer's .mlt-dots{gap:0!important} (its dots are spaced by padding), which left these dots touching */
.mlt-page .mlt-pg .mlt-dots{gap:6px!important}
.mlt-page .mlt-dots button.is-end{width:6px;height:6px;opacity:.7}
.mlt-page .mlt-pg.is-one .mlt-nav{visibility:hidden}
.mlt-page .mlt-empty{margin:14px 0 0;padding:16px 18px;border:1px dashed @line@;border-radius:12px;background:#fff;color:@ink@}
.mlt-page .mlt-reset{margin-left:6px;padding:0;border:0;background:none;color:@accent@;font-weight:800;text-decoration:underline;cursor:pointer}
/* tailored cards: a round tinted icon beside the title and line */
.mlt-page .mlt-bens{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-ben{display:flex;gap:16px;align-items:flex-start;padding:22px;border:1px solid @line@;border-radius:18px;background:#fff;box-shadow:0 14px 30px -26px rgba(27,36,64,.5)}
.mlt-page .mlt-ben__ic{display:grid;place-items:center;flex:none;width:54px;height:54px;border-radius:50%;background:color-mix(in srgb,var(--c) 13%,#fff);color:var(--c)}
.mlt-page .mlt-ben h3{margin:2px 0 0;font-size:17.5px;font-weight:800;line-height:1.25;color:@navy@}
.mlt-page .mlt-ben p{margin:6px 0 0;font-size:14.5px;line-height:1.55;color:@mut@}
.mlt-page .mlt-ben--card{flex-direction:column;padding:26px}
.mlt-page .mlt-ben--card .mlt-ben__ic{width:60px;height:60px}
.mlt-page .mlt-pline{display:flex;align-items:center;justify-content:center;gap:12px;width:fit-content;max-width:100%;margin:22px auto 0;padding:12px 24px;border:1px solid @line@;
  border-radius:999px;background:@tint@;color:@navy@;font-size:15.5px;font-weight:700;text-align:center}
.mlt-page .mlt-pline svg{flex:none;color:@primary@}
/* session lengths: the standard row's mark */
.mlt-page .mlt-std{display:inline-block;margin-left:8px;padding:2px 9px;border-radius:999px;background:@sun@;color:@navy@;font-size:12px;font-weight:800;vertical-align:middle}
/* CTA band: four feature chips under the buttons */
.mlt-page .mlt-cchips{display:flex;flex-wrap:wrap;gap:10px;margin:24px 0 0;padding:0;list-style:none}
.mlt-page .mlt-cchips li{display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border:1px solid rgba(255,255,255,.24);border-radius:999px;background:rgba(255,255,255,.08);color:#fff;font-size:14px;font-weight:600}
.mlt-page .mlt-cchips svg{color:@sun@}
.mlt-page #mlt-related .klw-rel h3{font-size:17px}
/* local (no map, 2026-12-04 Seychelles): 2×2 delivery cards beside a photo, the places line under both */
.mlt-page .mlt-loc{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:24px;align-items:stretch}
.mlt-page .mlt-ways{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;gap:14px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-ways>li{margin:0}
.mlt-page .mlt-lph{position:relative;min-height:300px;border-radius:20px;overflow:hidden;background:@tint@;box-shadow:0 18px 38px -28px rgba(45,27,61,.6)}
.mlt-page .mlt-lph picture,.mlt-page .mlt-lph img.klw-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.mlt-page .mlt-places{display:flex;gap:12px;align-items:flex-start;margin:22px 0 0;padding:16px 22px;border:1px solid @line@;border-radius:16px;background:#fff;color:@ink@;font-size:14.5px;line-height:1.65}
.mlt-page .mlt-places svg{flex:none;margin-top:2px;color:@primary@}
.mlt-page .mlt-places b{margin-right:6px;color:@navy@}
@container klw (max-width:1023px){
 .mlt-page .mlt-fcs,.mlt-page .mlt-bens{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-loc{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-lph{min-height:0;aspect-ratio:16/9}
 .mlt-page .mlt-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-ben h3{min-height:2.5em}
}
@container klw (max-width:767px){
 .mlt-page .mlt-fcs,.mlt-page .mlt-bens{grid-template-columns:minmax(0,1fr);gap:14px}
 .mlt-page .mlt-fc__top{height:124px}
 .mlt-page .mlt-chips{flex-wrap:nowrap;overflow-x:auto;margin:0 -4px 14px;padding:2px 4px 6px;scroll-snap-type:x proximity;scrollbar-width:thin}
 .mlt-page .mlt-chips>li{flex:none;scroll-snap-align:start}
 .mlt-page .mlt-chip{white-space:nowrap}
 .mlt-page .mlt-tiles{--th:118px;grid-template-columns:minmax(0,1fr);gap:10px}
 .mlt-page .mlt-tiles.is-full{min-height:calc(var(--rows) * var(--th) + (var(--rows) - 1) * 10px)}
 .mlt-page .mlt-tile{padding:12px 16px 12px 20px}
 .mlt-page .mlt-tile b{font-size:15.5px}
 .mlt-page .mlt-pg{justify-content:center}
 .mlt-page .mlt-status{width:100%;text-align:center}
 .mlt-page .mlt-ben{padding:18px}
 .mlt-page .mlt-ben h3{min-height:0}
 .mlt-page .mlt-pline{border-radius:16px;padding:12px 16px;font-size:14.5px}
 .mlt-page .mlt-ways{grid-template-columns:minmax(0,1fr);grid-auto-rows:auto;gap:10px}
 .mlt-page .mlt-places{padding:14px 16px;font-size:14px}
}
@media (max-width:767px){.mlt-page .mlt-lph{display:none}}   /* the photo is a 1×1 GIF on phones (pic()) */
"""
OWN = OWN.replace("@SKY@", SKY)
for k, v in V.items():
    OWN = OWN.replace(f"@{k}@", v)
assert "@" not in re.sub(r"@container|@media", "", OWN), "a colour in the layer has no VARS value"

JS = r"""<script>
(function(){
if(window.mltInit)return;window.mltInit=1;
var faqs=document.querySelectorAll('.mlt-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
function go(t){var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.mlt-page a[href^="#mlt-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();go(t);});
/* the topic directory: area chips + search over every talk (typing goes back to All) + pages of tiles (3 × 4, 2 × 4, 1 × 8);
   every view keeps one tile size and one start position; dots on every view, at most 9 at a time, sliding with the page (smaller end dots when more lie beyond) */
var dir=document.querySelector('.mlt-page .mlt-dir');if(!dir)return;
var grid=dir.querySelector('.mlt-tiles'),items=[].slice.call(grid.children),chips=[].slice.call(dir.querySelectorAll('.mlt-chip')),q=document.getElementById('mlt-q'),
 cnt=dir.querySelector('.mlt-count'),empty=dir.querySelector('.mlt-empty'),dots=dir.querySelector('.mlt-dots'),pg=dir.querySelector('.mlt-pg'),
 prev=dir.querySelector('.mlt-pgprev'),next=dir.querySelector('.mlt-pgnext'),area='all',page=0,vis=items.slice(),lastCols=0;
function cols(){return getComputedStyle(grid).gridTemplateColumns.split(' ').filter(Boolean).length||1;}
function draw(){var c=cols(),n=c>=3?12:8,tot=Math.max(1,Math.ceil(vis.length/n));lastCols=c;if(page>tot-1)page=tot-1;
 items.forEach(function(li){li.hidden=true;});vis.slice(page*n,page*n+n).forEach(function(li){li.hidden=false;});
 grid.classList.toggle('is-full',tot>1);grid.style.setProperty('--rows',Math.ceil(n/c));
 var s=tot>9?Math.min(Math.max(0,page-4),tot-9):0,e=Math.min(tot,s+9);dots.innerHTML='';
 for(var i=s;i<e;i++){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Page '+(i+1)+' of '+tot);b.setAttribute('data-p',i);
  if(i===page){b.className='is-on';b.setAttribute('aria-current','true');}else if((i===s&&s>0)||(i===e-1&&e<tot))b.className='is-end';dots.appendChild(b);}
 prev.disabled=page===0;next.disabled=page>=tot-1;pg.classList.toggle('is-one',tot===1);}
function turn(p){page=p;draw();var r=dir.getBoundingClientRect();if(r.top<0)go(dir);}
function apply(){var t=(q.value||'').toLowerCase().replace(/[’]/g,"'").trim();
 vis=items.filter(function(li){return (area==='all'||li.getAttribute('data-area')===area)&&(!t||li.getAttribute('data-s').indexOf(t)!==-1);});
 page=0;cnt.textContent=vis.length;empty.hidden=vis.length!==0;
 chips.forEach(function(b){var on=b.getAttribute('data-area')===area;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');
  var row=b.closest('.mlt-chips');if(on&&row.scrollWidth>row.clientWidth+4)row.scrollTo({left:b.parentNode.offsetLeft-row.offsetLeft-8,behavior:'smooth'});});draw();}
chips.forEach(function(b){b.addEventListener('click',function(){area=b.getAttribute('data-area');q.value='';apply();});});
function srch(){if((q.value||'').trim())area='all';apply();}
q.addEventListener('input',srch);q.form.addEventListener('submit',function(e){e.preventDefault();srch();});
prev.addEventListener('click',function(){turn(page-1);});next.addEventListener('click',function(){turn(page+1);});
dots.addEventListener('click',function(e){var b=e.target.closest('button');if(b)turn(+b.getAttribute('data-p'));});
dir.querySelector('.mlt-reset').addEventListener('click',function(){q.value='';area='all';apply();});
window.addEventListener('resize',function(){if(cols()!==lastCols)draw();});
apply();
})();
</script>"""

# ================================================================ THE SEYCHELLES LEADERSHIP LOOK (Tweaks 1, user 2026-12-04)
# "I want you to match Seychelles's design but with a different color palette. When I mean design, I mean the overall vibe.
# But keep our current structure. Like currently, we have elements where we use gradients whereas leadership doesn't."
# So, over the structure and the theme above: (1) no colour gradients: every gradient background becomes one flat colour (its
# base layer's first stop), except the fades that blend a photo in (__bg, __ph, ::after overlays); (2) the leadership page
# 10624's parts in palette A: rounded-square icon tiles with a tinted fill and a line icon in the area colour, white cards
# with a thin line and a soft shadow that lift 3px, 7px-radius buttons (solid hibiscus + navy-outline style in plum), pale
# table heads, the featured banner (line icon, spark, flat hills), plain plum panels.
_KEEP = re.compile(r"__bg|__ph|klw-ph|::after|mask")
def flat(css):
    def rule(m):
        sel, body = m.group(1), m.group(2)
        if "gradient" not in body or _KEEP.search(sel):
            return m.group(0)
        def solid(d):
            base = re.split(r",(?=\s*(?:repeating-)?(?:linear|radial|conic)-gradient)", d.group(2))[-1]
            stops = re.findall(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)|var\(--[\w-]+\)|color-mix\((?:[^()]|\([^()]*\))*\)", base)
            imp = "!important" if "!important" in d.group(2) else ""
            return f"{d.group(1)}:{stops[0] if stops else 'transparent'}{imp}"
        return sel + "{" + re.sub(r"(background(?:-image)?)\s*:\s*([^;}]*gradient[^;}]*)", solid, body) + "}"
    return re.sub(r"([^{}]*)\{([^{}]*)\}", rule, css)

LOOK = r"""
/* ---------------------------------------------------------------- the Seychelles leadership look, palette A (Tweaks 1) */
.mlt-page.klw .klw-gic,.mlt-page.klw .klw-tile3d,.mlt-page.klw .mlt-ben__ic{border-radius:14px;background:color-mix(in srgb,var(--c,@primary@) 13%,#fff);color:var(--c,@primary@);box-shadow:none}
.mlt-page.klw .klw-gic svg,.mlt-page.klw .klw-tile3d svg,.mlt-page.klw .mlt-ben__ic svg{width:56%;height:56%}
.mlt-page.klw .klw-tick2{background:var(--c);box-shadow:none}
.mlt-page.klw .klw-gband__ic{border-radius:14px;background:rgba(255,255,255,.14);color:#fff;box-shadow:none}
.mlt-page.klw .klw-card,.mlt-page.klw .klw-path,.mlt-page.klw .mlt-ben,.mlt-page.klw .mlt-tile,.mlt-page.klw .klw-glass,.mlt-page.klw .klw-glass>li{-webkit-backdrop-filter:none;backdrop-filter:none}
.mlt-page.klw .klw-card,.mlt-page.klw .klw-path,.mlt-page.klw .mlt-ben{border:1px solid @line@;border-radius:14px;background:#fff;box-shadow:0 6px 18px rgba(45,27,61,.06)}
.mlt-page.klw .klw-path__top{margin:0;border-radius:0;background:color-mix(in srgb,var(--c) 8%,#fff)}
@media (hover:hover) and (prefers-reduced-motion:no-preference){
 .mlt-page.klw .klw-card,.mlt-page.klw .klw-path,.mlt-page.klw .mlt-ben{transition:transform .15s,box-shadow .15s}
 .mlt-page.klw :is(.klw-card,.klw-path,.mlt-ben):hover{transform:translateY(-3px);box-shadow:0 16px 30px -14px color-mix(in srgb,var(--c,@primary@) 45%,transparent)}
}
.mlt-page.klw .klw-glass{border:1px solid @line@;background:#fff;box-shadow:0 10px 24px -16px rgba(45,27,61,.3)}
/* buttons: the leadership .btn (7px radius, 600 weight); solid hibiscus + plum outline on light, white outline on plum */
.mlt-page.klw .klw-hbtn{height:auto;padding:14px 22px;border-radius:7px;font-size:15.5px;font-weight:600;line-height:1.3;gap:10px}
.mlt-page.klw .klw-hbtn--fill{background:@primary@;color:#fff!important;box-shadow:0 8px 18px color-mix(in srgb,@primary@ 25%,transparent)}
.mlt-page.klw .klw-hbtn--fill:hover{background:@accent@;transform:translateY(-1px)}
.mlt-page.klw .klw-hero .klw-hbtn--line{border:1.5px solid @navy@;background:#fff;color:@navy@!important}
.mlt-page.klw .klw-hero .klw-hbtn--line:hover{background:@tint@}
.mlt-page.klw .klw-gband__btn,.mlt-page.klw .klw-btn{border-radius:7px;font-weight:600}
.mlt-page.klw .klw-gband,.mlt-page.klw .klw-gband__in{border-radius:16px;box-shadow:none}
.mlt-page.klw .klw-gband__in{border:0;background:@deep@}
/* hero: light, as the leadership hero (the photo on the right, a warm-sand fade behind the copy, a floating white facts bar) */
.mlt-page.klw .klw-hero{background:@bg@}
.mlt-page.klw .klw-hero__bg::after{background:linear-gradient(90deg,rgba(252,247,242,.97) 0,rgba(252,247,242,.93) 34%,rgba(252,247,242,.6) 48%,rgba(252,247,242,0) 62%)}
/* the photo's fade sits close to the copy (user, 2026-12-04, Tweaks 1 follow-up: "move the hero image blur bit further to
   the left, closer to the contents"): the photo box stays where it starts (54%, just after the copy's text) and fades in
   over its first quarter instead of ~60%, so the photo is clear ~240px sooner at 1440. (Moving the box under the text
   instead was tried: kti.layoutAt flags headingOverPhoto.) */
@container klw (min-width:1024px){
 .mlt-page.klw .klw-hero__bg{-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.45) 8%,rgba(0,0,0,.85) 16%,#000 24%)!important;
  mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.45) 8%,rgba(0,0,0,.85) 16%,#000 24%)!important}
 .mlt-page.klw .klw-hero__bg::after{background:linear-gradient(90deg,rgba(252,247,242,.7) 0,rgba(252,247,242,0) 14%)}
}
.mlt-page.klw .klw-hero__eye{color:@accent@!important;border-color:@accent@}
.mlt-page.klw .klw-hero #mlt-h1{color:@navy@!important}
.mlt-page.klw .klw-hero #mlt-h1 .mlt-l>span{color:@primary@!important}
.mlt-page.klw .klw-hero__sub{color:@accent@!important}
.mlt-page.klw .klw-hero__p{color:@ink@!important}
.mlt-page.klw .klw-hfacts{padding:8px 6px;border:1px solid @line@;border-radius:18px;background:rgba(255,255,255,.97);box-shadow:0 18px 40px -22px rgba(45,27,61,.5);gap:0!important}
.mlt-page.klw .klw-hfacts li{position:relative;border:0!important;background:none!important;box-shadow:none!important;color:@navy@!important;font-weight:700;-webkit-backdrop-filter:none;backdrop-filter:none}
.mlt-page.klw .klw-hfacts li+li::before{content:"";position:absolute;left:0;top:18%;bottom:18%;width:1px;background:@line@}
.mlt-page.klw .klw-hfacts svg{width:30px;height:30px;stroke-width:1.9;color:@primary@}
.mlt-page.klw .klw-hfacts li:nth-child(2) svg{color:@teal@}
.mlt-page.klw .klw-hfacts li:nth-child(3) svg{color:@berry@}
.mlt-page.klw .klw-hfacts li:nth-child(4) svg{color:@indigo@}
/* the CTA photo fades into plain plum (the leadership layer's fade began in its green) */
.mlt-page.klw .kaf-cta__ph::after{background:linear-gradient(90deg,@deep@ 0,rgba(45,27,61,.88) 14%,rgba(45,27,61,.5) 34%,rgba(45,27,61,0) 62%)}
/* pale table heads, as the leadership formats table */
.mlt-page.klw .klw-fmt thead th{background:@tint@!important;color:@navy@!important}
.mlt-page.klw .klw-fmt thead th *{color:@navy@}
/* featured: the leadership banner in plum (line icon + spark, flat hills, a white pill with the area icon) */
.mlt-page .mlt-fc{border-radius:16px;box-shadow:0 10px 24px -16px rgba(45,27,61,.3)}
.mlt-page .mlt-fc:hover{transform:translateY(-3px);box-shadow:0 16px 30px -14px color-mix(in srgb,var(--c) 50%,transparent)}
.mlt-page .mlt-fc__top{height:148px;background:@deep@}
.mlt-page .mlt-fc__top::after{content:none}
.mlt-page .mlt-fc__art{position:relative;z-index:1;margin-top:-14px;color:#fff;line-height:0}
.mlt-page .mlt-fc__art>svg{width:54px;height:54px;stroke-width:1.8;filter:none}
.mlt-page .mlt-fc:hover .mlt-fc__art>svg{transform:none}
.mlt-page .mlt-spark{position:absolute;right:-22px;top:-8px;color:@sun@;transform:scaleX(-1)}
.mlt-page .mlt-spark svg{width:20px;height:20px;stroke-width:2.4;filter:none}
.mlt-page .mlt-fc__top svg.mlt-hills{position:absolute;z-index:0;left:0;right:0;bottom:0;width:100%;height:46px;filter:none}
.mlt-page .mlt-h1{fill:var(--c);fill-opacity:.85}
.mlt-page .mlt-h2{fill:@primary@}
.mlt-page .mlt-h3{fill:@accent@}
.mlt-page .mlt-pill{top:10px;left:10px;gap:7px;padding:3px 11px 3px 3px;border:1px solid rgba(255,255,255,.5);background:rgba(255,255,255,.9)}
.mlt-page .mlt-pdot{display:grid;place-items:center;flex:none;width:22px;height:22px;border-radius:50%;background:color-mix(in srgb,var(--c) 16%,#fff);color:var(--c)}
.mlt-page .mlt-pdot svg{width:13px;height:13px;stroke-width:2.4}
/* Tweaks 3 (user, 2026-12-04): "The check list in the Outcomes card … should fill in the whitespace": the card stretches
   to the steps beside it, so its list takes the card's height, the items spread evenly from the heading to the bottom */
.mlt-page.klw .klw-outc{display:flex;flex-direction:column}
.mlt-page.klw .klw-outc ul{flex:1 1 auto;align-content:space-between;row-gap:10px}
/* Tweaks 3: hero facts with a line under each title, as the leadership hero's .sl-fact */
.mlt-page.klw .klw-hfacts .mlt-hf{display:grid;gap:3px;min-width:0}
.mlt-page.klw .klw-hfacts .mlt-hf b{font-family:"Plus Jakarta Sans","Inter",sans-serif;font-size:16px;font-weight:700;line-height:1.25;color:@navy@}
.mlt-page.klw .klw-hfacts .mlt-hf small{font-size:13px;font-weight:400;line-height:1.35;color:@mut@}
/* Tweaks 3 (user, 2026-12-04): "The typography size should be similar to leadership and corporate mother pages": their
   scale, measured on 10624 and 15057 at 375 / 768 / 1440: Inter text, Plus Jakarta Sans 800 for H1/H2 and 700 for titles;
   H1 clamp(34px,4.6vw,54px)/1.08 · H2 28→42px/1.12 · lead 18px/1.6 · hero sub 19px · eyebrow 12px 600 .24em · card
   titles 16–20px · FAQ question 15px, answer 14.5px */
.mlt-page.klw{font-family:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.mlt-page.klw .klw-hero #mlt-h1{font-size:clamp(34px,4.6vw,54px);line-height:1.08;letter-spacing:-.02em}
.mlt-page.klw .klw-head>h2,.mlt-page.klw .klw-intro__h,.mlt-page.klw .kaf-cta h2,.mlt-page.klw .klw-cta h2{font-size:clamp(28px,3.3cqw,42px);line-height:1.12;letter-spacing:-.02em}
.mlt-page.klw .klw-lead,.mlt-page.klw .klw-hero__p,.mlt-page.klw .klw-intro>p:not(.klw-eyebrow),.mlt-page.klw .kaf-cta__in>p:not(.klw-hero__eye){font-size:18px;line-height:1.6}
.mlt-page.klw .klw-hero__sub{font-family:"Inter",sans-serif;font-size:19px;line-height:1.35}
.mlt-page.klw .klw-eyebrow,.mlt-page.klw .klw-hero__eye{font-size:12px;font-weight:600;letter-spacing:.24em}
.mlt-page.klw h3,.mlt-page.klw .mlt-fc__b b,.mlt-page.klw .mlt-tile b,.mlt-page.klw .klw-gband__t b,.mlt-page.klw .klw-ccard__h b,
.mlt-page.klw .klw-expect>b,.mlt-page.klw .klw-k2c b,.mlt-page.klw .klw-ways b,.mlt-page.klw .klw-cmp thead th{font-family:"Plus Jakarta Sans","Inter",sans-serif;font-weight:700}
.mlt-page.klw .klw-gband__t b,.mlt-page.klw .klw-expect>b,.mlt-page.klw .klw-k2c b,.mlt-page.klw .klw-ccard__h b,.mlt-page.klw .klw-fn__h h3{font-size:20px}
.mlt-page.klw .mlt-fc__b b{font-size:18px}
.mlt-page.klw .mlt-tile b{font-size:16px}
.mlt-page.klw .klw-gband__btn{font-size:15.5px}
.mlt-page.klw .klw-faq summary,.mlt-page.klw .klw-faq summary span:not(.mlt-qn){font-family:"Plus Jakarta Sans","Inter",sans-serif;font-size:15px;font-weight:700}
.mlt-page.klw .klw-faq__a,.mlt-page.klw .klw-faq__a p{font-size:14.5px;line-height:1.55}
.mlt-page.klw :is(.klw-tag,.mlt-tile__ar,.klw-path__h,.klw-rec,.mlt-std,.mlt-fc__b em,.mlt-tile em){font-weight:700}
/* Tweaks 3 follow-up: "Available talks: …" under the What-is strip, as the leadership page's .sl-avail */
.mlt-page.klw .mlt-avail{margin:16px 0 0;text-align:center}
.mlt-page.klw .mlt-avail a{display:inline-flex;align-items:center;gap:10px;font-family:"Plus Jakarta Sans","Inter",sans-serif;font-size:17px;font-weight:700;font-style:italic;color:@navy@;border-bottom:2px solid @primary@;text-decoration:none}
.mlt-page.klw .mlt-avail a:hover{color:@primary@}
.mlt-page.klw .mlt-avail svg{width:24px;height:24px;color:@primary@;flex:none}
/* Tweaks 2: the area chips (All + CHIPS areas) in one row that fills the content width; phones keep the scrolling row */
@container klw (min-width:768px){
 .mlt-page .mlt-chips>li{flex:1 1 auto;display:flex}
 .mlt-page .mlt-chip{width:100%;justify-content:center}
}
/* Tweaks 4 (user, 2026-12-04: "the top padding in the hero section should match with the other mother pages"): the
   eyebrow 50px from the hero top (leadership 10624 / corporate 28: 50 from 1280px), 66px on tablets (they: 58–72),
   24px on phones (they: 24); the starter's 16px gave 40px at every width */
.mlt-page.klw .kaf-hero .klw-hero__copy{padding-top:26px}
@container klw (max-width:1023px){.mlt-page.klw .kaf-hero .klw-hero__copy{padding-top:42px}}
@container klw (max-width:479px){.mlt-page.klw .kaf-hero .klw-hero__copy{padding-top:0}}
/* Site header (Knowles nav bar) on the content width (All mother pages Tweaks 1, user 2026-12-04) */
#masthead #ast-desktop-header .site-primary-header-wrap,#masthead #ast-mobile-header .ast-primary-header-bar{padding-left:24px;padding-right:24px}
#masthead #ast-desktop-header .ast-builder-grid-row{max-width:1192px;margin-left:auto;margin-right:auto}
@media(max-width:640px){#masthead #ast-mobile-header .ast-primary-header-bar{padding-left:16px;padding-right:16px}}
"""
for k, v in V.items():
    LOOK = LOOK.replace(f"@{k}@", v)
assert "@" not in re.sub(r"@container|@media", "", LOOK), "a colour in the look layer has no VARS value"

CSS = flat(M.css + OWN) + LOOK
assert not re.search(r"background(?:-image)?\s*:[^;}]*gradient", re.sub(r"[^{}]*(?:__bg|__ph|klw-ph|::after|mask)[^{}]*\{[^{}]*\}", "", CSS)), "a colour gradient is left"
assert not re.search(r"#0(34836|65c40|b5640)|#e3a21a|#f9fbfa", CSS, re.I), "a leadership colour reached the page"

# ---------------------------------------------------------------- write: three widget parts joined by the markers
part1 = M.FONTS + f"<style>{CSS.strip()}</style>\n" + '<div class="mlt-page klw kaf" data-site-footer>\n' + "\n".join(H1) + "\n</div>"
part3 = JS
page = f"{part1}\n{part3}\n"              # ONE HTML widget: no form, no markers (kti.elEncode, 2026-12-04a)

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|Afghanistan|\bml-|\bmc-|USD|\$\d", body), "placeholder, reference text, another page's id or a price left"
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in page and "<!--kti:el:" not in page and "mlt-enquire" not in page
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {N} talks in {K} areas · look from {os.path.relpath(M.source, ROOT)} · "
      f"{len(H1)} sections ({', '.join(map(_id, H1))})")
