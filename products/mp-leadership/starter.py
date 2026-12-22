#!/usr/bin/env python3
"""STARTER builder: Leadership mother page ("Leadership Training Courses in <Country>", products/mp-leadership).

  python3 -I countries/<Country>/mp-leadership/build-page.py [out.html]       (the copy a job uses, Stage 2)
  python3 -I products/mp-leadership/starter.py <Country> [out.html]           (a test build of the starter)
  default out: shared/tools/.bridge/out/<country>-mp-leadership.html

What comes from where:
  * the LOOK: shared/mother/ (kti_mother: base.html's stylesheet, the mother pages' layer, icons, markup helpers), in the
    domain's own colours: P/DESIGN.md → Build values → VARS (every role of kti_mother.BASE);
  * the COURSES: P/course-catalogue.md, the only source;
  * the FACTS: C/DOMAIN.md (URLs, Contact page, cities, Demonym) and the country's map (C/map).
  An empty row or a missing colour stops the build and says which one.

On a new domain copy this file to P/build-page.py and set what is under "THIS DOMAIN'S OWN" (photos, review logos, the hub's
tab numbers); then the courses named in feat, probs, paths and cmp if the catalogue lacks one (C() says which), and
ORDER (the mock-ups' order). Where the mock-ups draw a section differently, redraw it here: its CSS goes in LAYER, more icons in
P. The corporate mother page reads both from this file.
No enquiry form on this page: every enquiry button opens the Contact page.
Output: one HTML widget (Elementor: the site's own footer is the global one) or one Code Block with the in-page footer (Avada).
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = next(d for d in (os.path.normpath(os.path.join(HERE, *[".."] * n)) for n in (2, 3)) if os.path.isdir(os.path.join(d, "shared", "tools")))   # from products/<product>/ or countries/<Country>/<product>/
if os.path.basename(os.path.dirname(HERE)) == "products":                      # the starter itself: build for the country named first
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    HERE = os.path.join(ROOT, "countries", sys.argv.pop(1).replace(" ", "-"), "mp-leadership")
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_mother as km
import kti_starter as ks

# ================================================================ THIS DOMAIN'S OWN
# photos, slot → (path under uploads, Media ID, width, height): DOMAIN.md → Stand-in images. ks.STAND = not chosen yet
PHOTOS = {"IMG-01": ks.STAND, "IMG-06": ks.STAND}          # hero · CTA band
# the reviews' logos on this site, company → (path under uploads, width, height); None = not uploaded yet (the name shows alone)
LOGO = {"FrieslandCampina Development Centre AMEA Pte Ltd": None, "ITOL ASIA": None, "Nanyang Polytechnic": None}
# the hub's tab numbers for the related topics, category → "2017" (…#elementor-tab-title-2017); None = the hub itself
HUB_TAB = {"Mentoring & Coaching": None, "Communication Skills": None, "Teamwork and Collaboration": None,
           "Problem Solving & Decision Making": None, "Conflict Resolution": None, "Personal Development": None}
# the look: read by kti_mother, here and for the corporate mother page (plain values only, no expressions)
LOOK = "shared"
P = {}                    # more line icons: name → the 24×24 paths
LAYER = r"""
"""                       # this page's own CSS (.ml-page …), in the domain's own colours

S = kb.site(HERE)
V = kb.design(HERE)["VARS"]
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
DEMONYM = S.text("demonym")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
CONTACT = S.contact()
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
CITIES = S.cities()
ext = kb.ext
M = km.Mother(os.path.dirname(HERE), "ml", colours=V, source=os.path.abspath(__file__))
I, BIGI, cv, gic, two, head, tag = M.I, M.BIGI, M.cv, M.gic, M.two, M.head, M.tag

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
def C(name):
    if name not in COURSES:
        raise KeyError(f"course-catalogue.md has no course {name!r}: name another one in this section")
    return COURSES[name]

# ---------------------------------------------------------------- photos
def pic(slot, pos="center", hero=False):
    """A photo slot (D11: a 1×1 GIF on phones, so it is not downloaded there). Stand-in: data-standin."""
    src, mid, w, h = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="klw-img" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


def link(href, text, cls, tone=None):
    a = ext(href, text, cls)
    return a.replace("<a ", f"<a{cv(tone)} ", 1) if tone else a
def gband(icon, title, line, text, href):
    return M.gband(icon, title, line, text, href, ext)

H = []
def sec(sid, body, cls="klw-sec", wrap=True):
    H.append(f'<section id="ml-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ §1 HERO (the reference's hero)
hfacts = [("users", "Emerging to senior leaders"), ("monitor", "Onsite, virtual or blended"), ("pin", f"Delivered across {COUNTRY}"),
          ("spark", "Customised to your organisation")]
sec("hero", f'''<div class="klw-hero__bg" data-img="IMG-01">{pic("IMG-01", "60% 30%", hero=True)}</div>
<div class="klw-wrap klw-hero__in">
<div class="klw-hero__copy"><p class="klw-hero__eye">Leadership development for {DEMONYM} organisations</p>
<h1 id="ml-h1"><span class="ml-l">Leadership Training</span> <span class="ml-l">Courses <span>in {COUNTRY}</span></span></h1>
<p class="klw-hero__sub">Build better leaders. Drive real business results.</p>
<p class="klw-hero__p">Develop leadership capability from emerging supervisors to senior leaders through practical corporate training in communication, coaching, team leadership, strategy, change and performance. Explore {N} leadership courses for organisations in {COUNTRY}, onsite or virtually.</p>
<div class="klw-hero__ctas"><a class="klw-hbtn klw-hbtn--fill" href="#ml-catalogue">Browse all {N} courses</a>{ext(CONTACT, "Request a proposal", "klw-hbtn klw-hbtn--line")}</div></div>
<ul class="klw-hfacts">{"".join(f"<li>{I(i)}<span>{t}</span></li>" for i, t in hfacts)}</ul></div>''', "klw-hero kaf-hero", wrap=False)

# ================================================================ §4 FEATURED → "Popular" picture cards (the reference)
feat = [("chart", "green", "Foundations", "Foundations of Leadership", "Core leadership skills, mindset and confidence to lead well.", "Emerging leaders"),
        ("users", "amber", "Foundations", "Leadership Skills for New Managers", "Essential skills to lead people and deliver results.", "New managers"),
        ("msg", "indigo", "Communication", "Leadership Communication", "Communicate with clarity, influence and confidence.", "All leaders"),
        ("sprout", "coral", "People & teams", "Coaching and Mentoring Skills", "Coaching skills that unlock potential in your team.", "Managers"),
        ("cycle", "teal", "Change & crisis", "Change Management and Leadership", "Help your team navigate change with confidence.", "All leaders"),
        ("crown", "amber", "Strategy", "Strategic Leadership", "Strategic thinking, decisions and executive presence.", "Senior leaders")]
FEAT_PIC = {"Foundations of Leadership": "found", "Leadership Skills for New Managers": "mgr", "Leadership Communication": "comm",
            "Coaching and Mentoring Skills": "coach", "Change Management and Leadership": "change", "Strategic Leadership": "strat"}
def fcard(i, t, g, c, l, a):
    inner = (f'<span class="klw-pcard__img"><span class="klw-ban ml-ban">{BIGI(FEAT_PIC[c], 60)}</span></span>'
             f'<span class="kaf-fc__b"><span class="ml-fcg">{g}</span><b>{c}</b><small>{l}</small><span class="kaf-meta"><span>{I("users", 15)}{a}</span><span>{I("chart", 15)}{C(c)["level"]}</span></span>'
             f'<span class="ml-fcgo" aria-hidden="true">{I("arrow", 18)}</span></span>')
    return "<li>" + link(C(c)["url"], inner, "klw-pcard kaf-fc", t) + "</li>"
sec("featured", head("Featured leadership courses", two("Popular Leadership Courses", f"in {COUNTRY}"),
        "Six courses organisations ask for most, from a first leadership role to the executive table.")
    + '<ul class="kaf-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ §5 CATALOGUE → area list + numbered list (the reference)
AREA_IC = [("book", "green"), ("user", "amber"), ("users", "coral"), ("msg", "indigo"), ("heart", "teal"), ("compass", "amber"), ("cycle", "coral"),
           ("gear", "teal"), ("building", "indigo")]   # one per area of course-catalogue.md, in its order
AREA_IC = [AREA_IC[k % len(AREA_IC)] for k in range(len(AREAS))]
side = (f'<li><button type="button" class="kaf-fb is-on" data-cat="all" aria-pressed="true">{I("list", 18)}<span>All leadership courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="kaf-fb" data-cat="a{k + 1}" aria-pressed="false"{cv(AREA_IC[k][1])}>{I(AREA_IC[k][0], 18)}<span>{a["name"]}</span><b>{len(a["courses"])}</b></button></li>'
                  for k, a in enumerate(AREAS)))
rows, n = [], 0
for k, a in enumerate(AREAS):
    for c in a["courses"]:
        n += 1
        rows.append(f'<li data-cat="a{k + 1}">' + ext(c["url"], f'<span class="kaf-n">{n:02d}</span><span class="kaf-t">{c["name"]}</span>{I("arrow", 16)}')
                    .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
sec("catalogue", f'''<div class="kaf-headrow kaf-headrow--search">{head("Our complete leadership course list", two(f"All {N}", "Leadership Courses"),
        f"Explore every leadership course we run in {COUNTRY}. Choose a capability area or search, then open any course to see its objectives, outline and delivery options.")}
<div class="kaf-search kaf-search--sm"><form class="kaf-sform" role="search"><label class="kaf-sr" for="ml-q">Search the {N} leadership courses</label><span class="kaf-sform__ic">{I("search", 18)}</span><input id="ml-q" class="kaf-q" type="search" placeholder="Search courses…" autocomplete="off"><button type="submit">Search</button></form></div></div>
<div class="kaf-all"><ul class="kaf-side" aria-label="Capability areas">{side}</ul>
<div class="kaf-listwrap"><ol class="kaf-list" tabindex="0" aria-label="Leadership courses">{"".join(rows)}</ol>
<div class="ml-pager"><p class="kaf-status" aria-live="polite">Showing <b class="kaf-count">{N}</b> of {N} courses</p><div class="kaf-arrows ml-arr"><button type="button" class="kaf-lprev" aria-label="Previous courses" disabled>{I("chevl", 18)}</button><span class="ml-dots" role="group" aria-label="Pages of courses"></span><button type="button" class="kaf-lnext" aria-label="Next courses">{I("chevr", 18)}</button></div></div>
<p class="kaf-empty" hidden>No course matches your search. <button type="button" class="kaf-reset">Show all {N} courses</button></p></div></div>''', "klw-sec klw-sec--tint")

# ================================================================ §2 WHAT IS (intro + category cards + glass strip)
caps = [("user", "green", "Lead yourself", "Build self-awareness, discipline and personal effectiveness."),
        ("users", "amber", "Lead a team", "Communicate, delegate and create high-performing teams."),
        ("sprout", "teal", "Develop others", "Coach, give feedback and grow future leaders."),
        ("trend", "coral", "Lead change", "Inspire, align and sustain change in a complex environment.")]
facts = [("target", "green", "Best for", "Organisations of all sizes"), ("chart", "indigo", "Common goals", "Stronger leaders, better performance"),
         ("users", "amber", "Learning levels", "Emerging to senior leaders"), ("clock", "teal", "Typical duration", "Half a day to 5 days"),
         ("monitor", "coral", "Delivery options", "Onsite, virtual or blended"), ("gear", "indigo", "Customisation", "Tailored to your industry and goals")]
sec("what", f'''<div class="klw-achieve"><div class="klw-intro"><p class="klw-eyebrow">Build capability, not just knowledge</p>
<h2 class="klw-intro__h">{two("What is leadership training", "for organisations?")}</h2><span class="klw-intro__rule"></span>
<p>Leadership training helps organisations develop the judgement, communication and people skills needed to lead effectively in today’s complex business environment.</p>
<p>It builds practical skills in delegation, coaching, team leadership, decision-making and change leadership, so leaders at all levels can drive stronger performance.</p>
<p>Our courses are designed for real workplace challenges, equipping {DEMONYM} organisations with leaders who can build high-performing teams and deliver sustainable results.</p></div>
<ul class="klw-cats2 ml-caps">{"".join(f"<li class='ml-cap'{cv(t)}><span class='ml-cap__top'>{gic(i, t)}<span class='ml-cap__n'>{k + 1:02d}</span></span><h3>{a}</h3><p>{b}</p></li>" for k, (i, t, a, b) in enumerate(caps))}</ul></div>
<ul class="klw-strip klw-glass">{"".join(f"<li{cv(t)}>{I(i)}<b>{a}</b>{b}</li>" for i, t, a, b in facts)}</ul>''')

# ================================================================ §3 PROBLEMS (stage cards → a real course each)
probs = [("users", "green", "New leaders", "Our specialists were promoted but were never taught how to lead.", "Build confidence in delegation, communication and team leadership from the first day.", "Foundations of Leadership"),
         ("chart", "amber", "Team performance", "Managers are doing the work instead of leading the people.", "Improve delegation, accountability and performance management across the team.", "Delegation and Empowerment"),
         ("msg", "indigo", "Communication", "Managers avoid the difficult conversations their teams need.", "Strengthen clarity, feedback and confidence in challenging situations.", "Leadership Communication"),
         ("sprout", "coral", "Talent development", "Our managers need to coach instead of constantly solving problems.", "Build the confidence and skills to develop people through coaching.", "Coaching and Mentoring Skills"),
         ("cycle", "teal", "Change", "People understand the strategy but struggle to lead the change.", "Strengthen change communication, judgement and alignment across teams.", "Change Management and Leadership"),
         ("crown", "amber", "Senior leadership", "Experienced managers need broader strategic leadership capability.", "Build the influence, judgement and presence that leading at executive level needs.", "Strategic Leadership")]
def prob(i, t, g, p, l, c):   # Tweaks 4: header · problem · line · recommended course, each a row shared across the cards of a row
    return (f'<li class="klw-card ml-prob"{cv(t)}><span class="ml-prob__top">{gic(i, t, 22)}{tag(g, t)}</span><h3>{p}</h3><p>{l}</p>'
            f'<span class="ml-prob__rec"><span class="klw-rec">Recommended course</span>' + ext(C(c)["url"], f'{c} {I("arrow", 16)}', "klw-link") + "</span></li>")
sec("problems", head("Start with the leadership problem", two("What are you trying to fix", "in your team?"))
    + '<ul class="klw-g3">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("compass", "Not sure which course is right?", "Tell us about your team’s goals and challenges, and we’ll recommend the best courses for your organisation.", "Get a recommendation", CONTACT),
    "klw-sec klw-sec--tint")

# ================================================================ §6 PATHWAYS (glass cards, matching heads)
paths = [("user", "green", "Foundation", "Emerging leaders", "New to leadership? Build core skills, confidence and the right mindset early in your career.",
          ["Foundations of Leadership", "Transitioning to Leadership", "Building Your Leadership Identity"]),
         ("users", "amber", "Intermediate", "Managers & team leaders", "Lead people, not just work: people leadership, coaching and communication for higher performance.",
          ["Leadership Skills for New Managers", "Coaching and Mentoring Skills", "Leading High-Performance Teams"]),
         ("crown", "coral", "Advanced", "Senior leaders", "Drive strategic impact: shape strategy, influence at the highest levels and lead organisational change.",
          ["Strategic Leadership", "Transformational Leadership", "Leadership and Influence"])]
legend = [("green", 1, "Foundation", "core skills and essential knowledge"), ("amber", 2, "Intermediate", "build and apply your skills"),
          ("coral", 3, "Advanced", "senior leaders and complex challenges")]
def path(i, t, lv, nm, d, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="klw-num">{k + 1}</span>{c}') + "</li>" for k, c in enumerate(cs))
    return (f'<li class="klw-card klw-path"{cv(t)}><div class="klw-path__top"><span class="klw-path__ic">{I(i, 34)}</span><div>{tag(lv, t)}<h3>{nm}</h3><p>{d}</p></div></div>'
            f'<p class="klw-path__h">Start with</p><ol>{ol}</ol></li>')
sec("pathways", head("A path for every leadership stage", two("Who it’s for and", "where to start"),
        "Whether you’re an emerging leader, an experienced manager or a senior executive, there is a clear learning pathway to the right capabilities.")
    + '<ul class="klw-g3">' + "".join(path(*p) for p in paths) + "</ul>"
    + '<p class="klw-legend klw-card"><b>Course levels</b>' + "".join(
        f'<span><span class="klw-bars klw-bars--{b}"{cv(t)}><i></i><i></i><i></i></span><span><strong>{a}</strong> · {x}</span></span>' for t, b, a, x in legend) + "</p>"
    + gband("compass", "Not sure where to start?", "Tell us about your role, experience and goals, and we’ll recommend the best learning pathway for you or your team.", "Get a recommendation", CONTACT))

# ================================================================ §7 COMPARE (cards with dark heads, rows shared)
cmp = [("users", "green", "Foundations of Leadership", "Ideal for new and emerging leaders.", "Build core leadership knowledge, mindset and practical skills.", "Emerging leaders, new managers and high-potential talent."),
       ("chart", "amber", "Leadership Skills for New Managers", "Best for people stepping up from doing the work to leading it.", "Shift from managing tasks to leading people and performance.", "New and recently promoted managers."),
       ("sprout", "coral", "Coaching and Mentoring Skills", "Choose this if you want to build coaching skills to develop others.", "Develop coaching capability to unlock individual and team potential.", "Leaders, managers and HR professionals who coach others."),
       ("crown", "indigo", "Strategic Leadership", "Designed for experienced leaders driving strategic change.", "Strengthen strategic thinking, influence and organisational impact.", "Senior leaders and executives shaping the future of their organisations.")]
def crow(icon, k, v):
    return f'<span class="klw-ccard__r">{I(icon, 18)}<span><strong>{k}</strong>{v}</span></span>'
def ccard(i, t, c, w, pu, b):
    inner = (f'<span class="klw-ccard__h">{gic(i, t, 22)}<b>{c}</b></span><span class="klw-ccard__b">'
             + crow("chart", "Level", C(c)["level"]) + crow("target", "When to choose", w) + crow("compass", "Main purpose", pu) + crow("users", "Best for", b) + "</span>")
    return "<li>" + ext(C(c)["url"], inner, "klw-ccard") + "</li>"
sec("compare", head("Shortlist with confidence", two("Compare popular", "courses"),
        "See how our most popular leadership courses differ, so you can choose the best fit for your goals, your team and your organisation.")
    + '<ul class="klw-ccards">' + "".join(ccard(*c) for c in cmp) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §8 JOURNEY (steps on cards + outcomes)
steps = [("user", "green", "Prepare", "Build self-awareness, understand your leadership style and set clear goals."),
         ("users", "amber", "Lead", "Apply core leadership skills to lead your team effectively."),
         ("sprout", "indigo", "Develop", "Grow others through coaching, feedback and development conversations."),
         ("msgs", "coral", "Influence", "Build influence, collaborate across teams and lead positive change."),
         ("trend", "teal", "Transform", "Drive strategic impact and create a high-performing, future-ready organisation.")]
outcomes = ["Greater leadership confidence in complex, high-pressure situations", "Clearer team direction, shared priorities and higher performance",
            "Stronger accountability for results across teams and functions", "Better coaching conversations and steadier people development",
            "More consistent, higher-quality decisions at every level", "Greater organisational alignment to strategy and long-term goals"]
st = [f'<li class="klw-card"{cv(t)}><span class="ml-jic">{I(i, 26)}<span class="ml-jn">{k + 1}</span></span><span class="ml-jt"><h3>{nm}</h3><p>{d}</p></span></li>'
      for k, (i, t, nm, d) in enumerate(steps)]
sec("journey", head("From individual contributor to organisational leader", two("Leadership development", "journey"),
        "Our leadership training helps you grow step by step, from building self-awareness to creating sustained organisational impact.")
    + f'<div class="klw-journey"><ol class="ml-jsteps">{"".join(st)}</ol><div class="klw-card klw-outc"><h3>{I("target", 24)}Outcomes</h3><ul>'
    + "".join(f'<li><span class="klw-tick">{I("check", 14)}</span>{o}</li>' for o in outcomes) + "</ul></div></div>")

# ================================================================ §9 SKILLS (category-style cards + the knowledge-to-capability strip)
skills = [("compass", "green", "Foundation", "Direction", "Set a clear vision, prioritise effectively and align your team to what matters most."),
          ("msg", "green", "Foundation", "Communication", "Communicate with clarity, listen actively and build trust across your organisation."),
          ("users", "amber", "Intermediate", "Delegation", "Empower others, delegate effectively and create accountability for results."),
          ("sprout", "amber", "Intermediate", "Coaching", "Use coaching skills to develop talent and unlock higher performance in your team."),
          ("share", "coral", "Advanced", "Influence", "Build influence, strengthen stakeholder relationships and lead change."),
          ("chart", "coral", "Advanced", "Strategic judgement", "Think strategically, make better decisions and navigate complexity with confidence.")]
sec("skills", head("The capabilities behind effective leadership", two("Skills &", "capabilities"),
        f"Our courses develop the key skills and capabilities {DEMONYM} leaders need to build high-performing teams and deliver lasting impact.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-cat klw-skill'{cv(t)}>{gic(i, t)}<div>{tag(lv, t)}<h3>{nm}</h3><p>{d}</p></div></li>" for i, t, lv, nm, d in skills) + "</ul>"
    + f'<div class="klw-k2c">{I("chart", 30)}<b>From knowledge to capability</b><span>Practical, hands-on leadership training that helps you apply learning in the real world, for your team and your organisation.</span>'
      f'<a class="klw-btn" href="#ml-catalogue">Explore leadership courses {I("arrow", 18)}</a></div>', "klw-sec klw-sec--tint")

# ================================================================ §10 APPLICATIONS (light glass cards)
apps = [("gear", "green", "Operations", ["Improve operational decision-making", "Build stronger team coordination", "Drive continuous improvement", "Lead change and new initiatives"]),
        ("chart", "indigo", "Sales", ["Inspire and motivate sales teams", "Build customer-focused leadership", "Improve performance conversations", "Drive a culture of accountability"]),
        ("users", "amber", "Customer service", ["Lead high-performing service teams", "Improve customer experience", "Handle difficult conversations", "Build resilience and service excellence"]),
        ("heart", "coral", "HR & people teams", ["Strengthen people leadership capability", "Lead organisational change", "Improve stakeholder management", "Build inclusive, high-trust workplaces"]),
        ("tree", "teal", "Project teams", ["Lead cross-functional teams", "Manage complex projects and stakeholders", "Improve communication and collaboration", "Drive successful project delivery"]),
        ("crown", "indigo", "Senior management", ["Strengthen strategic leadership", "Lead organisational transformation", "Improve executive communication", "Build high-performing leadership teams"])]
sec("applications", head("Leadership where work actually happens", two("Workplace", "applications"),
        "Our leadership training helps teams apply new skills to real workplace challenges, improving performance and collaboration across functions.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-fn'{cv(t)}><div class='klw-fn__h'>{gic(i, t)}<h3>{nm}</h3></div><ul>" + "".join(f"<li>{x}</li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps) + "</ul>"
    + gband("msgs", "Discuss your use cases", "Talk to our team about your departments’ challenges and how a leadership programme can be tailored to your organisation.", "Discuss your use cases", CONTACT),
    "klw-sec klw-sec--work")

# ================================================================ §12 DELIVERY (the steps panel + what you can expect)
dsteps = [("search", "green", "Understand", "We learn about your organisation’s goals, challenges and team needs."),
          ("doc", "indigo", "Contextualise", "We tailor the content to your industry, context and real workplace scenarios."),
          ("users", "amber", "Learn", "Participants gain new knowledge, tools and frameworks from experienced facilitators."),
          ("gear", "coral", "Practise", "Through discussions, exercises and simulations, participants apply what they learn in a safe environment."),
          ("chart", "teal", "Apply", "Participants create action plans to use their new skills in the workplace.")]
expect = ["Expert-led, facilitated discussion", "Realistic leadership scenarios", "Practical exercises and tools", "Peer learning and experience sharing",
          "Guided reflection on personal and team growth", "Action planning for immediate impact", "Workplace application with follow-up guidance", "Learning materials and tools to keep"]
def dstep(k, i, t, nm, d):
    chev = f'<span class="klw-step__chev" aria-hidden="true">{I("chevr", 16)}</span>' if k < 4 else ""
    return (f'<li{cv(t)}><div class="klw-step__top"><span class="klw-tile3d">{I(i, 24)}</span><span><small>Step {k + 1}</small><b>{nm}</b></span></div>'
            f'<span class="klw-step__d">{d}</span>{chev}</li>')
sec("delivery", head("A practical learning experience", two("How training is", "delivered"),
        "Our training combines expert facilitation, real-world examples and interactive learning, so participants gain practical skills they can apply immediately.")
    + '<ol class="klw-steps">' + "".join(dstep(k, *s) for k, s in enumerate(dsteps)) + "</ol>"
    + f'<div class="klw-expect">{I("checkc", 40)}<b>What you can expect</b><ul>' + "".join(f"<li>{I('check', 18)}{x}</li>" for x in expect) + "</ul></div>")

# ================================================================ §13 FORMATS (table with a dark head)
fmts = [("coffee", "Lunch & learn", "1–2 hours", "Busy teams, awareness and quick learning", "ov", "High-impact, bite-sized learning with minimal disruption."),
        ("users", "Half-day", "3–4 hours", "Focused skill development and practical tools", "ovb", "Builds specific skills with interactive learning."),
        ("cal", "1-day", "1 day", "Core leadership capabilities and team development", "ovb", "Balanced depth and practical application."),
        ("cal", "2-day", "2 days", "In-depth learning, behaviour change and action planning", "ovb", "Greater depth, practice and sustained impact."),
        ("layers", "Multi-session", "Weeks to months", "Ongoing development and leadership programmes", "ovb", "Reinforces learning over time with real-world application."),
        ("gear", "Custom pathway", "Tailored", "Unique organisational needs and strategic priorities", "ovb", "A fully tailored experience aligned to your goals.")]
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
    + gband("compass", "Help me choose the right format", "Tell us about your goals, audience and timeline, and we’ll recommend the best format for your team.", "Get a recommendation", CONTACT),
    "klw-sec klw-sec--tint")

# ================================================================ §14 STANDARD VS CUSTOMISED
std = ["Research-based content and proven frameworks", "A structured learning journey and facilitation approach", "Interactive, practical, adult-learning methods",
       "High-quality learning materials and tools", "A focus on real-world application and clear outcomes"]
cus = ["Case studies and examples relevant to your industry", "Scenarios, role plays and discussions based on your context", "Language, terminology and organisational policies",
       "Focus areas aligned to your strategic goals", "Links to your current initiatives and challenges"]
ways = [("target", "green", "Contextualise", "Use your real business context and challenges."), ("user", "indigo", "Personalise", "Tailor to your people, roles and maturity level."),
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

# ================================================================ §15 FACILITATORS
crit = [("cap", "green", "Subject expertise", "Deep knowledge of leadership topics, models and best practice."),
        ("users", "indigo", "Leadership experience", "Real-world leadership experience across diverse organisations."),
        ("user", "amber", "Audience fit", "Facilitators matched to your team’s level, function and learning needs."),
        ("building", "coral", "Industry relevance", "Experience in your industry or similar environments."),
        ("monitor", "teal", "Delivery capability", "Skilled in engaging, interactive and inclusive facilitation."),
        ("gear", "indigo", "Programme requirements", "Carefully matched to your goals, format and customisation needs.")]
sec("facilitators", head("The right expertise for the requirement", two("Expert", "facilitators"),
        "We match your programme with facilitators who have the right blend of subject expertise, leadership experience and industry knowledge.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-card klw-fac'{cv(t)}>{I(i, 30)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in crit) + "</ul>"
    + gband("users", "Matched to your organisational goals", "We match facilitators to your objectives, audience and context for a relevant, engaging learning experience.", "Find the right facilitator", CONTACT),
    "klw-sec klw-sec--tint")

# ================================================================ §17 TRAINING IN PRACTICE (example programmes, no results claimed: Q4)
prac = [("trend", "green", "From functional expert to people leader", "Manufacturing organisation",   # each line 3 lines at 1440
         "Newly promoted managers lack people-management skills, so team performance is uneven.",
         "New and emerging managers across operations, from first-line supervisors upwards.",
         "A blended programme on core management skills, communication and teamwork.",
         "Managers practise new techniques on live team projects to lift engagement."),
        ("users", "indigo", "Building a stronger leadership pipeline", "Financial services organisation",
         "A thin internal pipeline for senior roles and strong competition for key talent.",
         "High-potential employees across several business units, nominated by their managers.",
         "A multi-level leadership journey of training, coaching and stretch assignments.",
         "Participants lead real projects and build networks for broader leadership roles."),
        ("target", "amber", "Improving cross-functional collaboration", "Energy company",
         "Siloed teams and slow decision-making hold back the delivery of strategic projects.",
         "Mid- to senior managers from every function involved in the strategic projects.",
         "A customised programme on influence, stakeholder management and collaboration.",
         "Managers put new collaboration practices to work for faster decisions and delivery.")]
PROWS = [("alert", "Challenge"), ("users", "Audience"), ("bulb", "Solution"), ("gear", "Application")]
def case(i, t, nm, s, *vals):
    dl = "".join(f"<div><dt>{I(ri, 24)}{rk}</dt><dd>{v}</dd></div>" for (ri, rk), v in zip(PROWS, vals))
    return f'<li class="klw-card klw-case"{cv(t)}><div class="klw-case__h">{I(i, 44)}<span><small>{s}</small><b>{nm}</b></span></div><dl>{dl}</dl></li>'
sec("practice", head("From learning need to workplace action", two("Training in", "practice"),
        "Example programmes showing how leadership training is shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")
    + '<ul class="klw-g3">' + "".join(case(*p) for p in prac) + "</ul>")

# ================================================================ §18 INSIGHTS
ins = [("users", "green", "Promotion is not preparation", "Moving into a management role requires new skills, mindsets and support."),
       ("trend", "indigo", "Pathways beat one-off courses", "A structured learning journey builds deeper capability and lasting impact."),
       ("user", "amber", "Managers learn through practice", "Real progress happens when learning is applied to real workplace challenges."),
       ("layers", "coral", "Different levels need different depth", "Emerging, mid-level and senior leaders need different focuses to be effective."),
       ("gear", "teal", "Context changes application", f"Leadership principles stay constant, but how they are applied must reflect {COUNTRY}’s business environment.")]
sec("insights", head("Leadership development insights", two("Ideas that shape", "our programmes"))
    + '<ul class="klw-g3 ml-g5">' + "".join(f"<li class='klw-card klw-ins'{cv(t)}>{gic(i, t)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in ins) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §19 RELATED TOPICS → the hub's tabs (DOMAIN.md)
rel = [("users", "green", "Mentoring & Coaching", "Develop people through structured coaching and mentoring approaches."),
       ("msg", "indigo", "Communication Skills", "Communicate with clarity, confidence and impact across your organisation."),
       ("users", "coral", "Teamwork and Collaboration", "Build stronger, more collaborative teams that deliver results."),
       ("gear", "teal", "Problem Solving & Decision Making", "Use structured thinking to solve problems and make better decisions."),
       ("swap", "amber", "Conflict Resolution", "Handle disagreement constructively and keep teams working together."),
       ("user", "indigo", "Personal Development", "Grow the self-management and personal effectiveness every leader relies on.")]
sec("related", head("Build the capabilities around leadership", two("Related", "topics"),
        "Explore related training categories to build complementary capabilities across your organisation.")
    + '<ul class="klw-g3">' + "".join("<li>" + link(HUB + (f"#elementor-tab-title-{HUB_TAB[a]}" if HUB_TAB[a] else ""), f'{gic(i, t)}<span class="ml-relt"><h3>{a}</h3><p>{b}</p></span><span class="ml-relgo">{I("arrow", 18)}</span>', "klw-card klw-rel", t) + "</li>"
                                    for i, t, a, b in rel) + "</ul>")

# ================================================================ §16 TESTIMONIALS (the reference's "real feedback")
# Source: knowlesti.sg's reviews page, word for word. Record only: Critical Thinking · Appreciative Inquiry · Strategic Thinking courses.
revs = [("FrieslandCampina Development Centre AMEA Pte Ltd", "Yes, because it helped me learn the basics of critical thinking to generate new ideas, analyze articles, and make arguments."),
        ("ITOL ASIA", "Yes definitely, since it teaches a fresh, highly constructive approach to problem-solving and team collaboration."),
        ("Nanyang Polytechnic", "Yes, the strategic frameworks shared are highly practical and worth learning for career growth.")]
def logo(nm):
    if not LOGO[nm]:
        return ""
    f, w, h = LOGO[nm]
    return f'<span class="ml-rvlogo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
sec("testimonials", head("What our clients say", two("Real feedback.", "Real impact."))
    + '<ul class="kaf-rv3">' + "".join(f'<li class="kaf-rv ml-rv"><span class="ml-rvq">{I("quote", 22)}</span><blockquote>“{q}”</blockquote>'
                                    f'<p class="ml-rvby">{logo(nm)}'
                                    f'<span><b>{nm}</b><small>Course participant</small></span></p></li>' for nm, q in revs) + "</ul>",
    "klw-sec kaf-sec--cream")

# ================================================================ §11 IN THE COUNTRY → the reference's flexible-delivery block with the country map
MAP = kb.country_map(os.path.dirname(HERE))
ZONE = ["green", "amber", "indigo", "coral", "teal", "green"]
kways = [("users", "green", "Face-to-face training", f"At your premises or a suitable venue across {COUNTRY}."),
         ("monitor", "indigo", "Online training", "Live, interactive sessions for teams wherever they work."),
         ("clock", "amber", "Half a day to five days", "From short half-day workshops to an intensive five-day programme."),
         ("spark", "coral", "Customised programmes", "Industry-relevant examples for your organisation and your teams’ cultures.")]
lg = "".join(f'<li{cv(ZONE[k])}><span class="kaf-lg__pin">{I("pin", 18)}</span><span><b>{cs[0]}</b><small>Training in {cs[0]} and the {z}</small></span></li>'
             for k, (z, cs) in enumerate(MAP.regions))
sec("local", f'''<div class="kaf-del2"><div class="kaf-del__l">{head("Built for real organisational contexts", two("Leadership training", f"in {COUNTRY}"),
        f"We deliver these courses across {COUNTRY}, including {', '.join(CITIES[:3])} and {CITIES[3] if len(CITIES) > 3 else CITIES[-1]}, in {len(CITIES)} cities in all, onsite or live online, with experienced facilitators who understand your context.")}
<ul class="kaf-ways">{"".join(f"<li class='klw-card kaf-way'{cv(t)}>{gic(i, t)}<span><h3>{a}</h3><p>{b}</p></span></li>" for i, t, a, b in kways)}</ul></div>
<div class="kaf-del__map kaf-del__map--r3"><div class="kaf-mapbox">{MAP.svg()}</div><ul class="kaf-legend kaf-legend--v" aria-label="Map legend">{lg}</ul></div></div>''',
    "klw-sec klw-sec--soft")

# ================================================================ §21 CTA → the reference's range band (photo right)
sec("cta", f'''<div class="kaf-cta__ph" data-img="IMG-06">{pic("IMG-06", "50% 40%")}</div><div class="klw-wrap kaf-cta__in"><p class="klw-hero__eye">Invest in people. Build a stronger {COUNTRY}.</p>
<h2>Build better leaders <span>across your organisation</span></h2>
<p>Equip your people with the skills, confidence and mindset to lead, inspire and deliver sustainable results. Beyond leadership, we offer corporate training in many other areas, each tailored to your organisation.</p>
<div class="klw-hero__ctas">{ext(CONTACT, "Request a proposal", "klw-hbtn klw-hbtn--fill")}{ext(HUB, "Explore our corporate training courses", "klw-hbtn klw-hbtn--line")}</div></div>''',
    "kaf-cta kaf-range", wrap=False)

# ================================================================ §20 FAQ: exactly 10, two columns of five (the reference)
QA = [
 ("What is leadership training?", "Leadership training helps people develop the skills, behaviours and mindset to lead effectively, influence others and deliver better results in today’s complex work environment."),
 ("Who is leadership training for?", "Anyone who leads people or work: emerging leaders and new supervisors, experienced managers and team leaders, and senior leaders and executives. Our courses are grouped by level so each group gets the right depth."),
 ("What are the main benefits?", "Leaders who communicate clearly, delegate and coach well, make sound decisions and lead change. For the organisation, that means stronger teams, better performance and a pipeline of future leaders."),
 ("How do I choose the right course?", "Start with your goals, your team’s current capability and the skills you want to strengthen. Tell us about them on our Contact page and we will recommend the courses that fit."),
 ("Can you customise a course?", "Yes. Every course can be tailored with examples, scenarios and activities from your industry and organisation, and aligned to your strategic goals."),
 ("Do you offer different levels?", "Yes. Courses are marked Foundation (emerging leaders), Intermediate (managers and team leaders) or Advanced (senior leaders), so you can build a pathway from one level to the next."),
 ("Leadership or management training: what’s the difference?", "Leadership training focuses on influence, strategic thinking and inspiring others, while management training is more about planning, organising and day-to-day execution. Most managers need both."),
 ("Is live online training as effective as onsite?", "Live online training is interactive, with facilitated discussion, breakout exercises and practice, and suits teams spread across locations. Onsite training suits teams who can meet in one place; blended programmes combine both."),
 (f"Where and how is training delivered in {COUNTRY}?", f"Onsite at your premises, virtually (live online) or blended. We deliver across {COUNTRY}, including {', '.join(CITIES[:-1])} and {CITIES[-1]}."),
 ("How long are the courses, and what affects the cost?", "Courses run from half a day to 5 days, and longer programmes can run over several weeks. The cost depends on the format, the number of participants and how much customisation you need: send us your requirements and we will reply with a tailored quote within 1 working day.")]
assert len(QA) == 10
def faq(k, q, a):
    return (f'<details class="klw-faq" name="ml-faq"><summary><span class="ml-qn">{k:02d}</span><span>{q}</span><span class="ml-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Frequently asked questions", two("Common questions about our", "leadership training courses"))
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>",
    "klw-sec klw-sec--tint ml-faqsec")

# ---------------------------------------------------------------- order: the mock-ups' numbers 01–21 ("for new countries,
# always follow their respective mock-up's section order", shared/rules/core/fidelity.md → Section order). A domain with its own
# mock-ups: put its sections in their order here (its section map).
ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="ml-([a-z]+)"', h).group(1)
assert sorted(map(_id, H)) == sorted(ORDER)
H.sort(key=lambda h: ORDER.index(_id(h)))


JS = r"""<script>
(function(){
if(window.mlInit)return;window.mlInit=1;
var faqs=document.querySelectorAll('.ml-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.ml-page a[href^="#ml-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});});
/* wide (the list box is as tall as the area list): every area keeps the All-courses grid, 8 equal rows, so each course is the same
   size and in the same slots; narrow (the list takes its own height): only as many equal rows as the courses shown need, so
   the pager follows straight after them (user, 2026-12-02) */
var list=document.querySelector('.ml-page .kaf-list');if(!list)return;
var items=[].slice.call(list.children),btns=[].slice.call(document.querySelectorAll('.ml-page .kaf-fb')),q=document.querySelector('.ml-page .kaf-q'),
 cnt=document.querySelector('.ml-page .kaf-count'),empty=document.querySelector('.ml-page .kaf-empty'),dots=document.querySelector('.ml-page .ml-dots'),pager=document.querySelector('.ml-page .ml-pager'),
 lp=document.querySelector('.ml-page .kaf-lprev'),ln=document.querySelector('.ml-page .kaf-lnext'),cat='all';
/* pages by ceiling and the last page at the scroll end: Math.round dropped a last page under half a page wide
   (2026-12-16) */
function pages(){var w=list.clientWidth;if(!w)return;var max=list.scrollWidth-w,tot=Math.max(1,Math.ceil((list.scrollWidth-6)/(w+10))),cur=max>2&&list.scrollLeft>=max-2?tot:Math.min(tot,Math.round(list.scrollLeft/(w+10))+1);if(dots.children.length!==tot){dots.innerHTML='';for(var i=0;i<tot;i++){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Page '+(i+1));b.setAttribute('data-p',i);
 b.addEventListener('click',function(){list.scrollTo({left:+this.getAttribute('data-p')*(list.clientWidth+10),behavior:'smooth'});});dots.appendChild(b);}}
 [].forEach.call(dots.children,function(b,i){var on=i===cur-1;b.classList.toggle('is-on',on);b.setAttribute('aria-current',on?'true':'false');});
 lp.disabled=cur===1;ln.disabled=cur===tot;pager.classList.toggle('is-one',tot===1);}
function step(d){list.scrollBy({left:d*(list.clientWidth+10),behavior:'smooth'});}
var shown=0;
function rows(){var wide=list.closest('.klw').clientWidth>900,r=8;if(!wide){var li=items.filter(function(x){return !x.hidden;})[0],cols=li?Math.max(1,Math.round((list.clientWidth+10)/(li.offsetWidth+10))):1;r=Math.min(8,Math.max(1,Math.ceil(shown/cols)));}list.style.gridTemplateRows=wide?'repeat(8,minmax(0,1fr))':'repeat('+r+',minmax(57px,1fr))';}
function apply(){var t=(q.value||'').toLowerCase().trim(),n=0;items.forEach(function(li){var ok=(cat==='all'||li.getAttribute('data-cat')===cat)&&(!t||li.textContent.toLowerCase().indexOf(t)!==-1);li.hidden=!ok;if(ok)n++;});
 shown=n;rows();list.scrollLeft=0;cnt.textContent=n;empty.hidden=n!==0;
 btns.forEach(function(b){var on=b.getAttribute('data-cat')===cat;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});pages();}
lp.addEventListener('click',function(){step(-1);});ln.addEventListener('click',function(){step(1);});list.addEventListener('scroll',pages);window.addEventListener('resize',function(){rows();pages();});
btns.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');apply();});});
q.addEventListener('input',apply);q.form.addEventListener('submit',function(e){e.preventDefault();apply();});
document.querySelector('.ml-page .kaf-reset').addEventListener('click',function(){q.value='';cat='all';apply();});
apply();
})();
</script>"""

# few categories make a short column beside the list: keep its 8 rows tall enough for names of two lines
ROWS = "@container klw (min-width:768px){.ml-page .kaf-side{min-height:580px;align-content:start}}\n"
CSS = M.css + ROWS + ks.map_css("ml", ZONE, land=M.paint("#E3EFE8"), edge=M.paint("#8FBBA5"), text=V["navy"])
for k, ref in {"green": "#5c7a34", "amber": "#c98a26", "indigo": "#6d4c6e", "coral": "#a8432f", "teal": "#2f7d6d"}.items():
    CSS = CSS.replace(f"var(--{k})", M.colour(ref).upper())       # map_css's region colours = the icons' tones

# ---------------------------------------------------------------- write: one HTML widget / Code Block (no form on this page)
attrs = " data-site-footer"                                # Elementor: the site's own footer is the global one
if not ks.is_elementor(S):                                 # Avada: the global footer in-page (shared/rules/core/footer.md)
    attrs = ""
    CATS = [(name, HUB) for name in ks.FOOT_CATEGORIES]    # replace each URL with its page or hub tab (DOMAIN.md)
    H.append(ks.site_footer("ml", S, CATS))
    CSS += (ks.footer_css("ml", accent=V["green"])
            + f".ml-page .ml-footer{{--bf:Inter,sans-serif;--hf:'Plus Jakarta Sans',Inter,sans-serif;--n:{V['navy']};border-top:1px solid {V['line']}}}\n"
            + ".ml-page .ml-wrap{width:100%;max-width:1240px;margin:0 auto;padding:0 24px}\n@container klw (max-width:767px){.ml-page .ml-wrap{padding:0 16px}}\n")
page = M.FONTS + f"<style>{km.strip_comments(CSS).strip()}</style>\n" + f'<div class="ml-page klw kaf"{attrs}>\n' + "\n".join(H) + "\n</div>\n" + JS + "\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert "[forminator_form" not in page and "ml-enquire" not in body, "no form on the leadership page (user, 2026-12-14)"
for h in re.findall(r'href="(#[^"]+)"', body):
    assert f'id="{h[1:]}"' in body, f"no section {h}"
n = ks._guard_write(OUT, page)
print(f"{OUT}: {n} bytes · {len(ORDER)} sections ({', '.join(ORDER)})")
ks.open_items(page, LOGO, HUB_TAB)
