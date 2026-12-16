#!/usr/bin/env python3
"""Columbia · Lunch mother page ("Lunch & Learn Talks in Columbia") · Stage 2 builder (2026-12-16).

Section map question 1, layout **A** (user, 2026-12-16: "Start the next session" after the Intake checkpoint, the
defaults): the signed-off lunch layout of Mauritius (live 49, sha 731fe20b7fd8877a, saved as
products/motherpages-lunch/reference/mauritius-lunch-signed-off.html) in the Colombian mock-ups' colours (DESIGN.md →
Build values), with no country layer (question 2: the mock-ups' green hill swooshes only, no drawn landmarks, U22).
Written on Greece's build-page.py (Greece Build, 2026-12-14), the pattern LUNCH-MOTHER-PAGE.md names for layout A.
  * markup: written here, from section-map.md (words) and talk-catalogue.md (the build's only source of talks)
  * CSS and script: read from the reference at build time, so the signed-off layout (Mauritius Tweaks 1–4, saved on the
    site only) comes through whole; RECOLOUR maps every Mauritius colour to this page's, the base CSS comes from
    kti_starter with this page's VARS, the Mauritius in-page footer CSS is dropped (Columbia's theme footer already is
    the global KTI footer: data-site-footer), COL adds this page's own differences (green pill, amber rules, hills)
  * Elementor: three widgets (HTML · shortcode with form 12858 · HTML with the script); the first wrapper carries
    data-faq="0" (the mock-ups have no FAQ) and data-site-footer
  * the library (user, 2026-12-16: "Library must be based on Qatar Lunch Talks Topics"; then "17 areas, whole page" and
    "B · minimal numbers"): Qatar's family catalogue (countries/Qatar/motherpages-lunch/build-page.py §3, as signed: search,
    area pills in one scrolling row with arrows, fixed-size talk cards, Pager B) in Columbia's colours; its markup, CSS and
    script are written here, the reference's directory list and its CSS are dropped; the 17 areas on the hero strip (the
    mock-up's own strip), the library pills and the facts rows
  * spelling (question 3): the H1 and SEO say "Columbia" (the domain's hub and leadership page); running text says
    "Colombia" (the country), as the leadership draft 12713
Writes the first paste only (shared/tools/.bridge/out/columbia-motherpages-lunch.html): after the first save the
website is the only copy (shared/PIPELINE.md → Saving).

  python3 -I countries/Columbia/motherpages-lunch/build-page.py [out.html]
"""
import html as _h
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_cardart as ca

S = kb.site(HERE)
D = kb.design(HERE)
V, AREA_TONE = D["VARS"], D["AREA"]
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country          # "Columbia": the H1 (the domain's spelling)
PLACE = "Colombia"                       # running text (the country's spelling)
assert COUNTRY == "Columbia", COUNTRY
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
CUSTOM = S.url("customized page")
assert CUSTOM.rstrip("/").endswith("/customized-corporate-training-in-colombia"), CUSTOM
PHONE, TEL = "+65 6714 6663", "+6567146663"      # the hub's number (section-map.md → Get in Touch)
DOMAIN_TEXT = S.field("footer domain link text")
FORM_ID = S.number("enquiry form id")
assert FORM_ID == 12858, FORM_ID
REF = os.path.join(ROOT, "products", "motherpages-lunch", "reference", "mauritius-lunch-signed-off.html")
x = "mlt"
NB = "&nbsp;"
e = lambda s: _h.escape(s, quote=False)
ea = lambda s: _h.escape(s, quote=True)

# ---------------------------------------------------------------- the talks (talk-catalogue.md: 17 areas, all shown)
AREAS, ANAME = {}, {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "talk-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    k = re.search(r"Key (\w+) · Chip", blk).group(1)
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    ANAME[k] = m.group(1)
    AREAS[k] = [dict(name=r[0], url=SITE + r[1].strip("`").rstrip("/") + "/") for r in rows]
    assert len(AREAS[k]) == int(m.group(2)), head_
N = sum(len(v) for v in AREAS.values())
NPLUS = f"{N // 10 * 10}+"
assert (N, len(AREAS)) == (232, 17), (N, len(AREAS))
assert len({t["url"] for v in AREAS.values() for t in v}) == N, "a talk twice"
# DESIGN.md → AREAS (user, 2026-12-16: "17 areas, whole page", as Qatar): catalogue key, label, Style D icon, icon colour
AR = [dict(key=f"a{i + 1}", ck=k, name=lab, full=ANAME[k], icon=icn, tone=col,
           talks=sorted(AREAS[k], key=lambda t: t["name"].lower()))
      for i, (k, lab, icn, col) in enumerate(D["AREAS"])]
assert sorted(a["ck"] for a in AR) == sorted(AREAS) and len(AR) == 17
assert sum(len(a["talks"]) for a in AR) == N
ALL = {t["name"]: t["url"] for a in AR for t in a["talks"]}

# ---------------------------------------------------------------- icons (Style D for meaning, one line family for UI)
def art(name, tone, size=44):
    g, g2, d = tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF"
    return (f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, d)}</svg>')

LINE = {"search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>', "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>'}
def ic(name, size=20, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{LINE[name]}</svg>')

# the mock-ups' green hill swoosh (the Andes as a soft curve; the reference's wave, decoration only, U24)
def hills(cls, back, front):
    return (f'<svg class="{x}-wave {cls}" viewBox="0 0 400 160" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            f'<path d="M0 160C90 150 150 92 236 84c70-6 118 18 164-10v86z" fill="{back}"/>'
            f'<path d="M60 160c80-6 140-46 214-52 56-5 94 10 126 0v52z" fill="{front}" opacity=".85"/></svg>')
RULE = f'<span class="{x}-arule" aria-hidden="true"></span>'

# ---------------------------------------------------------------- photos (section-map.md → Photo slots; stand-ins)
PH = {"IMG-01": (9865, "2026/11/fear-of-networking-lunch-talk-colombia-santa-marta-lunch-talk", ".webp", 1913, 822,
                 [(768, 330), (1024, 440), (1536, 660)]),
      "BG-02": (9915, "2026/12/cocora-valley-wax-palms", ".webp", 1344, 896, [(768, 512), (1024, 683)])}
def srcset(slot):
    mid, base, ext, w, h, sizes = PH[slot]
    return ", ".join([f"{UP}{base}-{a}x{b}{ext} {a}w" for a, b in sizes] + [f"{UP}{base}{ext} {w}w"])
def hero_pic():
    mid, base, ext, w, h, _ = PH["IMG-01"]
    return (f'<figure class="{x}-img {x}-hero__img" data-img="IMG-01"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{base}{ext}" srcset="{srcset("IMG-01")}" sizes="(max-width:767px) 1px, 50vw" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" fetchpriority="high" decoding="async" style="width:100%;height:100%;object-fit:cover;object-position:50% 45%"></picture></figure>')
def bg_pic():
    mid, base, ext, w, h, _ = PH["BG-02"]
    return (f'<figure class="{x}-gfd__bg" data-img="BG-02" aria-hidden="true"><img src="{UP}{base}{ext}" srcset="{srcset("BG-02")}" '
            f'sizes="100vw" alt="" data-standin="{mid}" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>')

SEC = []
def sec(sid, body, cls=""):
    SEC.append(f'<section id="{x}-{sid}" class="{x}-section {x}-{sid}{" " + cls if cls else ""}">{body}</section>')

# ================================================================ 1 HERO + 2 AREA CARDS (one section, as Mauritius Tweaks 3)
acards = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" aria-pressed="false" '
                 f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics"><span class="{x}-aic">{art(a["icon"], a["tone"], 36)}</span>'
                 f'<span class="{x}-atl">{e(a["name"])}</span></button></li>' for a in AR)
sec("hero", f'''<div class="{x}-hero__top"><div class="{x}-wrap {x}-hero__grid">
<div class="{x}-hero__copy">
<p class="{x}-pill">Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <span>in {COUNTRY}</span></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__intro">Teams across {PLACE} can choose from a library of {N}{NB}practical lunch &amp; learn topics: 60-minute talks (longer on request) that inform, engage and give your people ideas they can use straight away.</p>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a><a class="{x}-btn {x}-btn--line" href="#{x}-enquire">Request a Proposal</a></div>
</div></div>
{hero_pic()}{hills(x + "-wave--hero", V["green2"], V["hill"])}</div>
<div id="{x}-areas" class="{x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2><ul class="{x}-cats">{acards}</ul></div></div>''')

# ================================================================ 3 THE LIBRARY (Qatar's family catalogue, user 2026-12-16)
# every talk as a plain list (the links for search engines, and the list itself where script does not run); the script
# draws the cards, the pills and Pager B from it
def talk_li(t, a):
    s_ = ea(f'{t["name"]} {a["name"]} {a["full"]}'.lower().replace(chr(8217), chr(39)))
    return f'<li data-area="{a["key"]}" data-s="{s_}"><a href="{t["url"]}" target="_blank" rel="noopener"><span class="{x}-tt">{e(t["name"])}</span></a></li>'
SRC = "".join(talk_li(t, a) for a in AR for t in a["talks"])
CHEV = lambda d: (f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                  f'stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="{d}"/></svg>')
LIB = (f'<div class="{x}-lvM">\n<div class="{x}-lvM__bar"><label class="{x}-field" role="search">{ic("search", 20)}<span class="{x}-sr">Search the {N} topics</span>'
       f'<input class="{x}-mq" type="search" placeholder="Search within topics (e.g. leadership, communication, productivity)…" autocomplete="off"></label>'
       f'<p class="{x}-lvM__show" aria-live="polite"></p></div>\n'
       f'<div class="{x}-lvM__row"><button type="button" class="{x}-lvM__arr" data-dir="-1" aria-label="Scroll the areas left">{CHEV("m15 18-6-6 6-6")}</button>'
       f'<div class="{x}-lvM__chips" role="group" aria-label="Talk areas"></div>'
       f'<button type="button" class="{x}-lvM__arr" data-dir="1" aria-label="Scroll the areas right">{CHEV("m9 18 6-6-6-6")}</button></div>'
       f'<ul class="{x}-lvM__grid" aria-label="Lunch talks"></ul><div class="{x}-lvM__pager"></div>\n'
       f'<ol class="{x}-src" aria-label="All {N} lunch talks">{SRC}</ol></div>')
sec("topics", f'''<div class="{x}-wrap">
<div class="{x}-libhead"><div><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics <em>({N})</em></h2>{RULE}
<p class="{x}-lead">Browse topics by capability, business challenge or workplace need, then open any talk to see what it covers.</p></div></div>
{LIB}
</div>''', f"{x}-panel {x}-panel--aqua")

# ================================================================ 4 HELP CARDS (B2: the middle card wider; the mock-up's icons and colours)
HELP = [("magnifier", V["green"], "Can’t find the right topic?", f"We can help your team in {PLACE} shortlist the Lunch &amp; Learn topics that fit.", "Get a recommendation"),
        ("gears", V["amber"], "Need a customised topic?", "We can tailor a topic to your business needs, industry context or audience.", None),
        ("people", AREA_TONE["hr"], "Ready to bring learning to your team?", f"We can arrange a practical session for your team in {PLACE}, onsite or online.", "Plan a session")]
def hside(i, tn, h, p, go):
    return (f'<li style="--tone:{tn}"><a class="{x}-hx__card {x}-box" href="#{x}-enquire"><span class="{x}-hx__top">{art(i, tn, 56)}</span>'
            f'<span class="{x}-hx__t"><b>{h}</b><span class="{x}-hx__p">{p}</span><span class="{x}-hx__go">{go}{ic("arrow", 18)}</span></span></a></li>')
i_, tn_, h_, p_, _ = HELP[1]
hmain = (f'<li style="--tone:{tn_}"><div class="{x}-hx__main"><span class="{x}-hx__mtop"><span class="{x}-hx__mic">{art(i_, tn_, 56)}</span></span>'
         f'<div class="{x}-hx__mt"><b>{h_}</b><p>{p_}</p>'
         + kb.ext(CUSTOM, f'<span>Explore Customised <span class="{x}-wide">Corporate </span>Training</span>' + ic("arrow", 20), f"{x}-btn {x}-btn--fill")
         + '</div></div></li>')
sec("help", f'<div class="{x}-wrap"><h2 class="{x}-sr">How we can help</h2><ul class="{x}-hx {x}-hB2">{hside(*HELP[0])}{hmain}{hside(*HELP[2])}</ul></div>')

# ================================================================ 5 FACTS (Mauritius "E": the navy band, photo faded in from the right)
# published figures only (section-map.md row 5, question 6): the hub's 60 minutes, the home page's "onsite or online" and
# "1 working day", the leadership page's 38 cities; "Practical & Relevant" joins the topics row, so the profile grid keeps
# its six even cells (as Greece: review-notes.md, differs on purpose)
FACTS = [("book", V["green"], "Topics", f"{N} practical, relevant talks"), ("clock", V["amber"], "Session length", f"60{NB}minutes, longer on request"),
         ("monitor", AREA_TONE["productivity"], "Delivery", "Onsite or online"), ("cap", AREA_TONE["hr"], "Presented by", "Industry experts"),
         ("map-pin", AREA_TONE["learning"], "Locations", f"38 cities across {PLACE}"), ("chat", AREA_TONE["sales"], "Reply time", f"Within 1{NB}working day")]
grid = "".join(f'<div style="--tone:{t}"><span class="{x}-gl__ic">{art(i, t, 26)}</span><dt>{dt}</dt><dd>{dd}</dd></div>' for i, t, dt, dd in FACTS)
# the topic list under the profile grid (user, 2026-12-16: "Can you replace Topic Areas with something else? It's too
# much."): three options were shown; the user kept A, how a lunch talk works ("In At a Glance, choose Option A")
STEPS_A = [("Pick a topic", "Browse the library above or ask us for a shortlist."), ("Tell us about your team", "The group, the goals and the dates you have in mind."),
           ("We tailor the talk", "Examples and activities fitted to your industry and audience."), ("Your team meets", f"A 60-minute session, onsite or online, anywhere in {PLACE}.")]
OPT_A = (f'<p class="{x}-gl__sub {x}-gl__sub--steps">How a lunch talk works</p><ol class="{x}-gsteps">'
         + "".join(f'<li><b>{h}</b><span>{p}</span></li>' for h, p in STEPS_A) + '</ol>')
sec("facts", f'''{bg_pic()}<div class="{x}-wrap"><div class="{x}-gfd__in"><p class="{x}-pill">At a Glance</p><h2 class="{x}-h2">{NPLUS}{NB}Topics. Countless Learning Possibilities.</h2>
<p class="{x}-gfd__p">Short sessions. Practical ideas. Flexible delivery.</p><span class="{x}-gl__rule"></span><dl class="{x}-gl__grid">{grid}</dl>
{OPT_A}</div></div>''', f"{x}-gfd")

# ================================================================ GET IN TOUCH (the form: the shortcode widget)
# the side card beside the form (Tweaks 2, user 2026-12-16: "Redesign the layout. Make sure that there is no
# whitespace."; two sets of options turned down: "Start from scratch", "I meant the contents included"): new contents,
# three options in the aside, one shown at a time by the switch above the form while the user picks (PIPELINE.md →
# Stage 3); each fills the form's height (rows spread evenly, or a photo that takes the rest)
# A · quick answers: the hub's and the home page's published facts only (Honesty)
QA = [("clock", V["amber"], "How long is a talk?", "60 minutes. Longer sessions of 2, 3 or 4 hours on request."),
      ("monitor", AREA_TONE["productivity"], "Onsite or online?", f"Either, for teams anywhere in {PLACE}."),
      ("gears", V["green"], "Can you tailor a topic?", "Yes: examples and activities fitted to your industry and audience."),
      ("book", AREA_TONE["hr"], "How many topics are there?", f"{N}, in {len(AR)} areas, from leadership to AI &amp; Digital."),
      ("chat", AREA_TONE["sales"], "How soon will we hear back?", f"Within 1{NB}working day.")]
SC_A = (f'<div class="{x}-sc {x}-sc--a"><div class="{x}-sc__head"><p class="{x}-eyebrow">Good to know</p><h3>Quick answers</h3></div><dl class="{x}-qa">'
        + "".join(f'<div style="--tone:{t}"><span class="{x}-qa__ic">{art(i, t, 26)}</span><dt>{q}</dt><dd>{a}</dd></div>' for i, t, q, a in QA)
        + '</dl>' + hills(x + "-wave--sc", V["hill"], ca.mix(V["hill"], "#FFFFFF", .3)) + '</div>')
# B · what to put in the message: a checklist for the form beside it
TELL = [("people", "Your team", "How many people, and their roles."), ("calendar", "Dates", "When you would like the session."),
        ("map-pin", "Format and place", f"Onsite or online, and the city in {PLACE}."), ("bulb", "Topics", "Any talks or areas you have in mind."),
        ("target", "Goals", "What you would like your team to take away.")]
SC_B = (f'<div class="{x}-sc {x}-sc--b"><div class="{x}-sc__head"><p class="{x}-eyebrow">Plan your enquiry</p><h3>What to include in your message</h3>'
        f'<p>A few details help us suggest the right talks.</p></div><ul class="{x}-tell">'
        + "".join(f'<li><span class="{x}-tell__ic">{art(i, V["sky"], 24)}</span><span><b>{h}</b>{t}</span></li>' for i, h, t in TELL)
        + f'</ul><p class="{x}-sc__badge">{ic("arrow", 16)}We reply within 1{NB}working day</p></div>')
# C · a photo (stand-in 9908: five colleagues at a round-table discussion; slot IMG-03) that takes the rest of the height,
# then a navy foot with one line and the contact details
PH3 = (9908, "2026/12/about-us-who-we-are-colombia", ".webp", 1344, 896, [(768, 512), (1024, 683)])
SC_C = (f'<div class="{x}-sc {x}-sc--c"><figure class="{x}-sc__ph" data-img="IMG-03"><img src="{UP}{PH3[1]}{PH3[2]}" '
        f'srcset="{", ".join([f"{UP}{PH3[1]}-{a}x{b}{PH3[2]} {a}w" for a, b in PH3[5]] + [f"{UP}{PH3[1]}{PH3[2]} {PH3[3]}w"])}" sizes="(max-width:960px) 100vw, 40vw" '
        f'alt="" data-standin="{PH3[0]}" width="{PH3[3]}" height="{PH3[4]}" loading="lazy" decoding="async"></figure>'
        f'<div class="{x}-sc__foot"><p class="{x}-eyebrow">Lunch &amp; Learn in {PLACE}</p><h3>Talks that fit into your team’s day</h3>'
        f'<p>A 60-minute session over lunch, onsite or online.</p><ul class="{x}-sc__ct">'
        f'<li><a href="tel:{TEL}">{PHONE.replace(" ", NB)}</a></li><li><a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li></ul></div></div>')
OPTSW = (f'<div class="{x}-optsw" role="group" aria-label="Side card options"><span>Pick a side card:</span>'
         + "".join(f'<button type="button" data-o="{o}" aria-pressed="{"true" if o == "a" else "false"}">Option {o.upper()} · {n}</button>'
                   for o, n in (("a", "Quick answers"), ("b", "What to include"), ("c", "Photo"))) + '</div>')
ENQ = f"""<section id="{x}-enquire" class="{x}-section {x}-enquire {x}-panel {x}-panel--aqua"><div class="{x}-wrap">{OPTSW}</div><div class="{x}-wrap {x}-enq__grid">
<div class="{x}-box {x}-ecard"><h2 class="{x}-h2 {x}-h2--xl">Get in Touch</h2>{RULE}
<p class="{x}-ecard__p">Let’s talk about Lunch &amp; Learn sessions for your team in {PLACE} and how we can support its growth.</p>
<div class="{x}-form">[forminator_form id="{FORM_ID}"]</div>
<p class="{x}-note">We reply within 1{NB}working day and use your details only to answer this enquiry.</p></div>
<aside class="{x}-hp" data-o="a">{SC_A}{SC_B}{SC_C}</aside>
</div></section>"""

# ---------------------------------------------------------------- CSS and script: the signed-off reference, recoloured
ref = open(REF, encoding="utf-8").read()
rcss = re.search(r"<style>(.*?)</style>", ref, re.S).group(1)
OWN = rcss[rcss.index(".mlt-page{background"):]
f0 = OWN.index(".mlt-page .mlt-footer{")
f1 = OWN.index("@container (max-width:560px){.mlt-page .mlt-fgrid{grid-template-columns:1fr}}\n", f0)
OWN = OWN[:f0] + OWN[f1:].split("\n", 1)[1]                     # the Mauritius in-page footer: Columbia uses its theme footer
OWN = OWN.replace("body:has(.mlt-page) #colophon{display:none!important}\n", "")
RECOLOUR = [  # Mauritius → Columbia (DESIGN.md → Build values); every pair must be found
    ("--edge:#E3E8F0;", "--edge:#E7E2D7;"), ("--rule:#DDE3EC", "--rule:#E2DED4"),
    ("rgba(7,8,44,", "rgba(6,30,60,"), ("rgba(2,39,84,.8)", "rgba(6,30,60,.8)"),
    ("#0379A8", V["green"]),                                            # eyebrows on light grounds (6.7:1 on cream)
    ("#D3EEF3", V["line"]), ("#E3F5FA", V["band"]), ("#EEFBFD", "#F6F4ED"), ("#F6FCFE", "#FAF8F4"),   # the warm band
    ("#5B21B6", V["amber2"]), ("rgba(77,227,223,.14)", "rgba(228,144,0,.16)"), ("rgba(0,191,198,.25)", "rgba(18,114,84,.4)"),
    ("#151A45", V["navy"]), ("#0E3550", V["navy2"]), ("rgba(21,84,201,.15)", "rgba(12,102,66,.18)"),
]
for a, b in RECOLOUR:
    assert a in OWN, a
    OWN = OWN.replace(a, b)
assert not re.search(r"#1554C9|#07082C|#022754|#4DE3DF|#00BFC6|#0379A8|#5B21B6|#151A45|#0E3550|rgba\((7,8,44|2,39,84|77,227|0,191|21,84),", OWN), "a Mauritius colour left"
# the reference's directory list and its 8 area cards: replaced by Qatar's catalogue and the 17-tile strip (2026-12-16)
DROP = re.compile(r"mlt-dir|mlt-dn\b|mlt-dt\b|mlt-dot|\.mlt-pg(?![\w-])|mlt-empty|\.mlt-ac\b|mlt-atx")
DROPPED = []
def _drop(m):
    if DROP.search(m.group(1)):
        DROPPED.append(m.group(1).strip()[-60:])
        return ""
    return m.group(0)
OWN = re.sub(r"([^{}]+)\{([^{}]*)\}", _drop, OWN)
OWN = re.sub(r"@(?:container|media)[^{}]*\{\s*\}", "", OWN)
assert len(DROPPED) > 20 and not DROP.search(OWN), len(DROPPED)

def smoother(n=14, solid=34):
    """U27: a smootherstep fade, transparent at 0, solid at `solid` % of the photo's width."""
    st = []
    for i in range(n + 1):
        t = i / n
        st.append(f"rgba(0,0,0,{t ** 3 * (t * (6 * t - 15) + 10):.3f}) {t * solid:.1f}%")
    return ",".join(st)
COL = f"""
/* Columbia (build-page.py): the mock-ups' green pill with white text (7.0:1) */
.mlt-page .mlt-pill{{background:var(--green);color:#fff}}
/* hero photo: square, fading into the page on its left (the mock-up's soft curved edge, U27) and at its foot (the area
   cards); the green hill swoosh across its foot */
.mlt-page .mlt-hero__img{{clip-path:none;-webkit-mask-image:linear-gradient(90deg,{smoother()}),linear-gradient(180deg,#000 calc(100% - 160px),transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,{smoother()}),linear-gradient(180deg,#000 calc(100% - 160px),transparent);mask-composite:intersect}}
.mlt-page .mlt-wave--hero{{left:auto;right:0;bottom:96px;width:50%;height:120px;opacity:.55;pointer-events:none}}
@container (max-width:767px){{.mlt-page .mlt-wave--hero{{display:none}}}}
/* the mock-ups' short amber rule under the library and Get in Touch headings (decoration: 2.4:1 is fine) */
.mlt-page .mlt-arule{{display:block;width:64px;height:4px;border-radius:2px;background:var(--amber);margin:4px 0 16px}}
.mlt-page .mlt-gl__rule{{background:var(--amber)}}
/* facts: the promo line as the head (section-map.md row 5) */
.mlt-page .mlt-gfd__p{{margin:8px 0 0;font-size:17px;line-height:1.5;color:#DCE6F5}}
.mlt-page .mlt-gfd .mlt-h2{{text-wrap:balance}}
/* Get in Touch: the intro under the heading; the hills along the navy card's foot (in the flow, so the card's content
   reaches its foot: formSide; it tucks 28px under the last row, below the hill's 34px crest; the side margins run
   past the card and are clipped) */
.mlt-page .mlt-ecard .mlt-h2--xl{{margin-bottom:8px}}
.mlt-page .mlt-ecard__p{{margin:0 0 24px;color:var(--muted);font-size:17px;max-width:60ch}}
.mlt-page .mlt-hpA{{padding-bottom:0}}
.mlt-page .mlt-hpA .mlt-wave--card{{position:relative;flex:none;display:block;width:auto;height:64px;margin:-66px -64px 0;opacity:1}}
/* the side card (Tweaks 2, user 2026-12-16: new contents, three options; one shown at a time) */
.mlt-page .mlt-hp[data-o=a] .mlt-sc:not(.mlt-sc--a),.mlt-page .mlt-hp[data-o=b] .mlt-sc:not(.mlt-sc--b),.mlt-page .mlt-hp[data-o=c] .mlt-sc:not(.mlt-sc--c){{display:none}}
.mlt-page .mlt-sc{{flex:1;position:relative;overflow:hidden;display:flex;flex-direction:column;border-radius:var(--r)}}
.mlt-page .mlt-sc h3{{font-size:clamp(26px,2.4cqi,32px)!important;line-height:1.15;margin:0}}
.mlt-page .mlt-sc__head h3::after{{content:"";display:block;width:64px;height:4px;border-radius:2px;background:var(--amber);margin-top:14px}}
/* A · quick answers: white like the form card, five answers spread over the height, green hills at the foot */
.mlt-page .mlt-sc--a{{padding:32px 32px 0;background:#fff;border:1px solid var(--edge);box-shadow:var(--sh);color:var(--muted)}}
.mlt-page .mlt-sc--a .mlt-eyebrow{{color:var(--green)}}
.mlt-page .mlt-sc--a h3{{color:var(--deep)}}
.mlt-page dl.mlt-qa{{flex:1;display:flex;flex-direction:column;justify-content:space-between;margin:20px 0 0}}
.mlt-page .mlt-qa>div{{display:grid;grid-template-columns:48px minmax(0,1fr);column-gap:16px;padding:18px 0 14px;border-top:1px solid var(--line)}}
.mlt-page .mlt-qa>div:first-child{{border-top:0;padding-top:0}}
.mlt-page .mlt-qa__ic{{grid-row:1 / 3;display:flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:50%;background:color-mix(in srgb,var(--tone) 12%,#fff)}}
.mlt-page .mlt-qa dt{{font:800 18px/1.3 var(--hf);color:var(--deep)}}
.mlt-page .mlt-qa dd{{margin:4px 0 0;font-size:16px;line-height:1.5}}
.mlt-page .mlt-wave--sc{{position:relative;flex:none;display:block;width:auto;height:56px;margin:-32px -64px 0}}   /* tucked under the last answer, below the hill's crest */
/* B · what to include: navy, five checklist rows spread over the height, the reply badge at the foot */
.mlt-page .mlt-sc--b{{padding:32px;background:radial-gradient(70% 50% at 100% 0,rgba(18,114,84,.4),transparent 70%),var(--deep);color:#DCE6F5}}
.mlt-page .mlt-sc--b .mlt-eyebrow{{color:var(--sky)}}
.mlt-page .mlt-sc--b h3{{color:#fff}}
.mlt-page .mlt-sc--b .mlt-sc__head p{{margin:16px 0 0;font-size:16px}}
.mlt-page ul.mlt-tell{{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;gap:10px;margin:20px 0}}
.mlt-page .mlt-tell li{{display:flex;align-items:center;gap:14px;padding:14px;border-radius:12px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);font-size:15px;line-height:1.45}}
.mlt-page .mlt-tell__ic{{flex:none;display:flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:12px;background:rgba(228,144,0,.16)}}
.mlt-page .mlt-tell b{{display:block;font:700 16px/1.3 var(--hf);color:#fff}}
.mlt-page .mlt-sc__badge{{display:inline-flex;align-self:flex-start;align-items:center;gap:8px;margin:0;padding:8px 16px;border-radius:999px;background:var(--amber);color:var(--deep);font:700 15px/1.3 var(--bf)}}
/* C · photo: the photo takes the rest of the height (cover), a navy foot below it (no heading over the photo) */
.mlt-page .mlt-sc--c{{background:var(--deep);box-shadow:var(--sh)}}
.mlt-page .mlt-sc__ph{{flex:1;min-height:240px;margin:0;position:relative}}
.mlt-page .mlt-sc__ph img{{position:absolute;inset:0;width:100%;height:100%!important;max-width:none;object-fit:cover;object-position:50% 40%}}
.mlt-page .mlt-sc__foot{{padding:28px 32px 32px;color:#DCE6F5}}
.mlt-page .mlt-sc__foot .mlt-eyebrow{{color:var(--sky)}}
.mlt-page .mlt-sc__foot h3{{color:#fff}}
.mlt-page .mlt-sc__foot>p:not([class]){{margin:10px 0 18px;font-size:16px}}
.mlt-page ul.mlt-sc__ct{{display:flex;flex-wrap:wrap;gap:8px 24px;margin:0}}
.mlt-page .mlt-sc__ct a{{font:700 17px/1.3 var(--bf);color:#fff!important;border-bottom:2px solid var(--amber)}}
.mlt-page .mlt-sc__ct a:hover{{color:var(--sky)!important}}
@container (max-width:767px){{.mlt-page .mlt-sc--a{{padding:24px 18px 0}}.mlt-page .mlt-sc--b{{padding:24px 18px}}.mlt-page .mlt-sc__foot{{padding:24px 18px}}.mlt-page .mlt-qa>div{{grid-template-columns:40px minmax(0,1fr);column-gap:12px}}.mlt-page .mlt-qa__ic{{width:40px;height:40px}}}}
/* the option switch above the form (temporary: removed with the pick) */
.mlt-page .mlt-optsw{{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px;margin:0 0 24px;padding:14px 16px;border:2px dashed var(--amber);border-radius:14px;background:#fff}}
.mlt-page .mlt-optsw span{{font:800 15px/1.3 var(--hf);color:var(--amber2)}}
.mlt-page .mlt-optsw button{{min-height:44px;padding:8px 20px;border:1.5px solid var(--navy);border-radius:999px;background:#fff;font:700 15px/1.2 var(--bf);color:var(--navy);cursor:pointer}}
.mlt-page .mlt-optsw button[aria-pressed=true]{{background:var(--navy);color:#fff}}
@container (max-width:480px){{.mlt-page .mlt-wide{{display:none}}}}
/* the hero's area strip: the mock-up's 17 tiles (an icon on a tint square, the label), centred rows of 9 (6 under 1100px
   of page, 4 under 768, 3 under 480), as Qatar's strip; the chosen area keeps a tint and a foot line. A page-width white
   band under the hero, a 3px green-and-amber rule on top (user, 2026-12-16: "Turn this into page width, not card"; was a
   card over the photo's foot) */
.mlt-page .mlt-hero{{padding-bottom:0}}
.mlt-page .mlt-hero__top{{padding-bottom:48px}}
.mlt-page .mlt-wave--hero{{bottom:0}}
.mlt-page .mlt-areas{{position:relative;margin-top:0!important;background:#fff;border-bottom:1px solid var(--line)}}
.mlt-page .mlt-areas::before{{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,var(--green) 0 62%,var(--amber) 62% 100%)}}
.mlt-page ul.mlt-cats{{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 0;margin:0;padding:28px 0 24px;list-style:none}}
/* the hero without its search (user, 2026-12-16): the buttons under the intro */
.mlt-page .mlt-hero__copy .mlt-btns{{margin-top:28px}}
/* facts: how a lunch talk works, four numbered glass steps under the profile grid (option A of three, user 2026-12-16;
   it replaces the 17-area topic list) */
.mlt-page .mlt-gl__sub--steps{{margin-top:32px}}
.mlt-page ol.mlt-gsteps{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;counter-reset:g}}
.mlt-page .mlt-gsteps li{{counter-increment:g;display:grid;grid-template-columns:32px minmax(0,1fr);column-gap:12px;row-gap:2px;margin:0;padding:12px 14px 12px 10px;border:1px solid rgba(255,255,255,.18);border-radius:10px;background:rgba(255,255,255,.07)}}
.mlt-page .mlt-gsteps li::before{{content:counter(g);grid-row:1 / 3;width:32px;height:32px;border-radius:50%;background:var(--amber);color:var(--deep);font:800 15px/32px var(--hf);text-align:center}}
.mlt-page .mlt-gsteps b{{font:700 15px/1.3 var(--hf);color:#fff}}
.mlt-page .mlt-gsteps span{{font-size:14px;line-height:1.45;color:#DCE6F5}}
@container (max-width:560px){{.mlt-page ol.mlt-gsteps{{grid-template-columns:minmax(0,1fr)}}}}
.mlt-page .mlt-cats>li{{flex:none;width:calc(100% / 9);margin:0}}
.mlt-page .mlt-cats .mlt-atile{{min-height:112px;gap:10px;padding:10px 4px;font:600 14px/1.25 var(--bf);color:var(--deep);text-align:center}}
.mlt-page .mlt-cats .mlt-aic{{width:60px;height:60px;border-radius:14px}}
.mlt-page .mlt-cats .mlt-atile[aria-pressed=true]{{background:color-mix(in srgb,var(--tone) 10%,#fff);box-shadow:inset 0 -3px 0 var(--tone)}}
@container (max-width:1100px){{.mlt-page .mlt-cats>li{{width:calc(100% / 6)}}}}
@container (max-width:767px){{.mlt-page .mlt-cats>li{{width:25%}}.mlt-page .mlt-cats .mlt-atile{{min-height:96px;font-size:13px}}.mlt-page .mlt-cats .mlt-aic{{width:48px;height:48px}}}}
@container (max-width:480px){{.mlt-page .mlt-cats>li{{width:calc(100% / 3)}}.mlt-page .mlt-cats .mlt-atile{{font-size:12px;overflow-wrap:anywhere}}}}
/* the library: Qatar's family catalogue (countries/Qatar/motherpages-lunch/build-page.py §3, user 2026-12-16) in this
   page's colours: green magnifier and focus ring, mint badges and hovers, navy for the chosen pill and page */
.mlt-page .mlt-libhead{{margin-bottom:24px}}
.mlt-page .mlt-h2 em{{font-style:normal;color:var(--green)}}
.mlt-page .mlt-field{{display:flex;align-items:center;gap:10px;min-width:0;cursor:text}}
.mlt-page .mlt-field input{{flex:1;min-width:0;height:100%;border:0!important;outline:0;background:none!important;box-shadow:none!important;padding:0!important;font:16px var(--bf);color:var(--ink)}}
.mlt-page .mlt-field input::placeholder{{color:#6A7488}}
.mlt-page .mlt-lvM__bar{{display:flex;flex-direction:column;gap:8px}}
.mlt-page .mlt-lvM__bar .mlt-field{{flex:none;height:56px;padding:0 20px;border:1.5px solid var(--line);border-radius:14px;background:#fff;color:var(--green);box-shadow:0 6px 22px rgba(6,30,60,.06),0 1px 3px rgba(6,30,60,.04);transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}}
.mlt-page .mlt-lvM__bar .mlt-field:focus-within{{border-color:var(--green);box-shadow:0 0 0 4px rgba(12,102,66,.14),0 6px 22px rgba(6,30,60,.06)}}
.mlt-page .mlt-lvM__show{{margin:0;font-size:13px;color:var(--navy);text-align:right}}
.mlt-page .mlt-lvM__show b{{font-weight:700;color:var(--navy)}}
.mlt-page .mlt-lvM__chips{{display:flex;flex-wrap:wrap;gap:8px}}
.mlt-page .mlt-lvM__chips button{{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:6px 8px 6px 14px;border:1px solid var(--line);border-radius:999px;background:#fff;font:600 14px/1.2 var(--bf);color:var(--navy);cursor:pointer;transition:border-color .2s var(--ease),background-color .2s var(--ease),color .2s var(--ease)}}
.mlt-page .mlt-lvM__chips i{{width:8px;height:8px;border-radius:50%;background:var(--tone)}}
.mlt-page .mlt-lvM__chips b{{min-width:26px;padding:3px 8px;border-radius:999px;background:var(--mint);color:var(--green);font:700 12px/1.2 var(--bf);text-align:center}}
.mlt-page .mlt-lvM__chips button:hover{{background:var(--mint);border-color:#C6E0D2}}
.mlt-page .mlt-lvM__chips button:hover b{{background:#fff}}
.mlt-page .mlt-lvM__chips button.is-on{{background:var(--navy);border-color:var(--navy);color:#fff}}
.mlt-page .mlt-lvM__chips button.is-on b{{background:rgba(255,255,255,.2);color:#fff}}
.mlt-page .mlt-lvM__chips button.is-on i{{background:#fff}}
.mlt-page .mlt-lvM__chips button:focus-visible,.mlt-page .mlt-lvM__arr:focus-visible{{outline:2px solid var(--green);outline-offset:2px}}
.mlt-page .mlt-lvM__row{{display:flex;align-items:center;gap:8px;margin:14px 0 22px}}
.mlt-page .mlt-lvM__row .mlt-lvM__chips{{flex:1;min-width:0;margin:0;padding:2px 0;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 36px,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,transparent 0,#000 36px,#000 calc(100% - 36px),transparent)}}
.mlt-page .mlt-lvM__row.is-start .mlt-lvM__chips{{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent)}}
.mlt-page .mlt-lvM__row.is-end .mlt-lvM__chips{{-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 36px);mask-image:linear-gradient(90deg,transparent 0,#000 36px)}}
.mlt-page .mlt-lvM__row.is-start.is-end .mlt-lvM__chips{{-webkit-mask-image:none;mask-image:none}}
.mlt-page .mlt-lvM__row .mlt-lvM__chips::-webkit-scrollbar{{display:none}}
.mlt-page .mlt-lvM__row .mlt-lvM__chips button{{flex:none}}
.mlt-page .mlt-lvM__arr{{flex:none;display:grid;place-items:center;width:40px;height:40px;padding:0;border:1px solid var(--line);border-radius:50%;background:#fff;color:var(--navy);box-shadow:0 4px 12px rgba(6,30,60,.06);cursor:pointer;transition:background-color .2s var(--ease),opacity .2s var(--ease)}}
.mlt-page .mlt-lvM__arr:hover{{background:var(--mint)}}
.mlt-page .mlt-lvM__arr:disabled{{opacity:.35;cursor:default;background:#fff}}
.mlt-page ol.mlt-src{{columns:3 260px;column-gap:32px;margin:0;padding:0 0 0 1.4em}}
.mlt-page.mlt-js ol.mlt-src{{display:none}}
.mlt-page ul.mlt-lvM__grid{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:216px;gap:18px}}
.mlt-page .mlt-lvM__grid li{{min-width:0;margin:0}}
.mlt-page .mlt-mc{{display:flex;flex-direction:column;height:100%;overflow:hidden;background:#fff;border:1px solid var(--edge);border-radius:14px;box-shadow:var(--sh);color:var(--navy)!important;transition:transform .2s var(--ease),box-shadow .2s var(--ease)}}
.mlt-page .mlt-mc:hover{{transform:translateY(-3px);box-shadow:0 18px 30px -18px color-mix(in srgb,var(--tone) 60%,#000)}}
.mlt-page .mlt-mc__hd{{position:relative;flex:none;display:grid;grid-template-columns:minmax(0,1fr) 44px;align-items:center;gap:12px;height:116px;padding:14px 16px;background:linear-gradient(135deg,var(--bbg),color-mix(in srgb,var(--bbg) 40%,#fff))}}
.mlt-page .mlt-mc__t{{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;font:800 16.5px/1.3 var(--hf);color:var(--deep)}}
.mlt-page .mlt-mc__sh svg{{display:block;width:40px;height:40px}}
.mlt-page .mlt-mc__bd{{display:flex;flex-direction:column;gap:6px;flex:1;padding:12px 16px 16px}}
.mlt-page .mlt-mc__a{{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--blab);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.mlt-page .mlt-mc__btn{{display:flex;align-items:center;justify-content:center;gap:6px;margin-top:auto;padding:9px 12px;border:1px solid var(--line);border-radius:10px;font-size:14px;font-weight:700;color:var(--navy);transition:border-color .2s var(--ease),background-color .2s var(--ease),color .2s var(--ease)}}
.mlt-page .mlt-mc:hover .mlt-mc__btn{{background:var(--navy);border-color:var(--navy);color:#fff}}
.mlt-page .mlt-lvM__none{{grid-column:1 / -1;padding:24px;background:#fff;border:1px dashed var(--line);border-radius:var(--r);font-weight:600;color:var(--navy)}}
.mlt-page .mlt-lvM__none .mlt-reset{{margin-left:6px}}
/* Pager B (Qatar, user 2026-12-16): arrows and minimal numbers, the current page a navy disc; never "Page n of N"
   (LUNCH-MOTHER-PAGE.md §3); one width on every page: always 7 number slots (first, last, the current page and its
   neighbours, gaps as slots) */
.mlt-page .mlt-lvM__pager{{--slot:40px;display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:nowrap;margin-top:30px}}
.mlt-page .mlt-lvM__pager button{{display:inline-grid;place-items:center;margin:0;padding:0;border:0;background:none;cursor:pointer;font:700 14px/1 var(--hf);color:var(--navy);transition:background-color .2s var(--ease),color .2s var(--ease)}}
.mlt-page .mlt-lvM__pager button:disabled{{opacity:.35;cursor:default}}
.mlt-page .mlt-lvM__pager button:focus-visible{{outline:2px solid var(--green);outline-offset:2px}}
.mlt-page .mlt-lvM__pager .mlt-pg__arr{{width:44px;height:44px;border:1px solid var(--line);border-radius:50%;background:#fff;color:var(--navy);box-shadow:0 4px 12px rgba(6,30,60,.06)}}
.mlt-page .mlt-lvM__pager .mlt-pg__arr:not(:disabled):hover{{background:var(--mint)}}
.mlt-page .mlt-lvM__pager .mlt-pg__row{{display:inline-flex;align-items:center;justify-content:center;gap:4px;width:calc(7 * var(--slot) + 24px)}}
.mlt-page .mlt-lvM__pager .mlt-pg__row button,.mlt-page .mlt-lvM__pager .mlt-pg__gap{{flex:none;width:var(--slot);height:40px;border-radius:50%}}
.mlt-page .mlt-lvM__pager .mlt-pg__gap{{display:inline-grid;place-items:center;color:var(--muted);font-weight:700}}
.mlt-page .mlt-lvM__pager .mlt-pg__row button:hover{{background:var(--mint);color:var(--green)}}
.mlt-page .mlt-lvM__pager .mlt-pg__row button.is-on{{background:var(--navy);color:#fff}}
@container (max-width:1150px){{.mlt-page ul.mlt-lvM__grid{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
@container (max-width:960px){{.mlt-page ul.mlt-lvM__grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@container (max-width:767px){{.mlt-page ul.mlt-lvM__grid{{grid-template-columns:minmax(0,1fr)}}.mlt-page .mlt-lvM__row .mlt-lvM__chips{{padding-bottom:2px}}}}
@container (max-width:480px){{.mlt-page .mlt-lvM__pager{{--slot:26px;gap:6px}}.mlt-page .mlt-lvM__pager button{{font-size:13px}}.mlt-page .mlt-lvM__pager .mlt-pg__arr{{width:36px;height:36px}}.mlt-page .mlt-lvM__pager .mlt-pg__row{{gap:2px;width:calc(7 * var(--slot) + 12px)}}.mlt-page .mlt-lvM__pager .mlt-pg__row button,.mlt-page .mlt-lvM__pager .mlt-pg__gap{{height:34px}}}}
@media (prefers-reduced-motion:reduce){{.mlt-page .mlt-mc,.mlt-page .mlt-lvM__chips button{{transition:none}}.mlt-page .mlt-mc:hover{{transform:none}}}}
"""
FONTS = ref[:ref.index("<style>")]
assert "Plus+Jakarta+Sans" in FONTS
CSS = ks.base_css(x, V, [], fonts=("Inter", "Plus Jakarta Sans")) + OWN + COL
# the script: the reference's same-page scroll, Qatar's library (its cards, pills and Pager B), one
# area for the whole page (the hero strip, the facts rows, the pills); the reference's phone dial code kept as it is
RJS = ref[ref.index("<script>"):]
DIAL = RJS[RJS.index("(function(){\n/* the phone's dial code"):RJS.rindex("</script>")].strip()
SHAPES = [ca.ICONS[n] for n in ("target", "star", "chart", "cube", "puzzle", "bulb")]
# the talk cards' banners in the site palette, not the area colours (as Qatar): icon green / navy / amber in turn, the
# banner mint or pale navy in turn; the area label green or navy (both >= 6.7:1 on white; titles deep navy on the tints)
PNAVY = "#E8EEF6"
BAN = [(V["green"], V["mint"], V["green"]), (V["navy"], PNAVY, V["navy"]), (V["amber"], V["mint"], V["green"]),
       (V["green"], PNAVY, V["green"]), (V["navy"], V["mint"], V["navy"]), (V["amber"], PNAVY, V["navy"]),
       (V["green2"], V["mint"], V["green2"]), (V["navy"], PNAVY, V["navy"])]
SHAPES_JS = json.dumps([[f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{f(b[0], ca.mix(b[0], "#FFFFFF", .42), "#FFFFFF")}</svg>'
                         for f in SHAPES] for b in BAN])
AREAS_JS = json.dumps([dict(k=a["key"], n=a["name"], t=a["tone"], b=i % 8, bt=BAN[i % 8][0], bb=BAN[i % 8][1], bl=BAN[i % 8][2]) for i, a in enumerate(AR)])
JS = """<script>
(function(){
if(window.mltInit)return;window.mltInit=1;
var root=document.querySelector('.mlt-page');if(!root)return;root.classList.add('mlt-js');
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(t){var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+12;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:still?'auto':'smooth'});}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.mlt-page a[href^="#mlt-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();go(t);});
var AREAS=@@AREAS@@,AK={};AREAS.forEach(function(a){AK[a.k]=a;});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/[\\u2019]/g,"'").replace(/&/g,'and').replace(/\\s+/g,' ').trim();}
var ARW='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
var CHL='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m15 18-6-6 6-6"/></svg>',CHR=CHL.replace('m15 18-6-6 6-6','m9 18 6-6-6-6');
var TALKS=[].map.call(root.querySelectorAll('.mlt-src li'),function(li){var a=li.querySelector('a');return {n:li.querySelector('.mlt-tt').textContent,u:a.href,k:li.getAttribute('data-area'),s:norm(li.getAttribute('data-s'))};});
var N=TALKS.length,lib=document.getElementById('mlt-topics');
/* the library: Qatar's family catalogue: fixed-size cards, the area pills in one scrolling row, Pager B */
var SHAPES=@@SHAPES@@,mArea='all',LIBS=[];
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;return h;}
function cnt(k){return k==='all'?N:TALKS.filter(function(x){return x.k===k;}).length;}
var LIST=[{k:'all',n:'All topics',t:'@@NAVY@@'}].concat(AREAS);
function Lib(M){var mq=M.querySelector('.mlt-mq'),mChips=M.querySelector('.mlt-lvM__chips'),mRow=M.querySelector('.mlt-lvM__row'),mGrid=M.querySelector('.mlt-lvM__grid'),mPager=M.querySelector('.mlt-lvM__pager'),mShow=M.querySelector('.mlt-lvM__show'),mPage=0;
 mChips.innerHTML=LIST.map(function(a){return '<button type="button" data-area="'+a.k+'" style="--tone:'+a.t+'" aria-pressed="false"><i></i>'+esc(a.n)+' <b>'+cnt(a.k)+'</b></button>';}).join('');
 function arrows(){var m=mChips.scrollWidth-mChips.clientWidth,x=mChips.scrollLeft,st=x<=2,en=x>=m-2;mRow.classList.toggle('is-start',st);mRow.classList.toggle('is-end',en);
  [].forEach.call(mRow.querySelectorAll('.mlt-lvM__arr'),function(b){b.disabled=b.getAttribute('data-dir')==='-1'?st:en;});}
 function glide(x){x=Math.max(0,Math.min(x,mChips.scrollWidth-mChips.clientWidth));var s0=mChips.scrollLeft;if(Math.abs(x-s0)<2)return;mChips.scrollTo({left:x,behavior:still?'auto':'smooth'});
  setTimeout(function(){if(Math.abs(mChips.scrollLeft-s0)<2)mChips.scrollTo({left:x,behavior:'instant'});arrows();},450);}
 function render(keep){var t=norm(mq.value),sh=TALKS.filter(function(x){return (mArea==='all'||x.k===mArea)&&(!t||x.s.indexOf(t)!==-1);}),pp=M.clientWidth<700?6:12,P=Math.max(1,Math.ceil(sh.length/pp));
  if(!keep)mPage=0;mPage=Math.min(mPage,P-1);
  [].forEach.call(mChips.children,function(b){var on=b.getAttribute('data-area')===mArea;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});
  if(!keep){var on=mChips.querySelector('.is-on');if(on){var l=on.offsetLeft-mChips.offsetLeft,r=l+on.offsetWidth;if(l<mChips.scrollLeft||r>mChips.scrollLeft+mChips.clientWidth)glide(l-(mChips.clientWidth-on.offsetWidth)/2);}}
  mShow.innerHTML=sh.length?'Showing <b>'+(mPage*pp+1)+'–'+Math.min(sh.length,mPage*pp+pp)+'</b> of '+sh.length+(sh.length===1?' topic':' topics'):'No topic matches';
  mGrid.innerHTML=sh.length?sh.slice(mPage*pp,mPage*pp+pp).map(function(x){var a=AK[x.k],s=SHAPES[a.b][hash(x.n)%6];
   return '<li><a class="mlt-mc" href="'+esc(x.u)+'" target="_blank" rel="noopener" style="--tone:'+a.bt+';--bbg:'+a.bb+';--blab:'+a.bl+'"><span class="mlt-mc__hd"><span class="mlt-mc__t">'+esc(x.n)+'</span><span class="mlt-mc__sh">'+s+'</span></span>'+
   '<span class="mlt-mc__bd"><span class="mlt-mc__a">'+esc(a.n)+'</span><span class="mlt-mc__btn">View Talk '+ARW+'</span></span></a></li>';}).join('')
   :'<li class="mlt-lvM__none">No topic matches your search. <button type="button" class="mlt-reset">Show all '+N+' topics</button></li>';
  var SL=P<=7?Array.apply(null,Array(P)).map(function(_,k){return k;}):mPage<4?[0,1,2,3,4,-1,P-1]:mPage>P-5?[0,-1,P-5,P-4,P-3,P-2,P-1]:[0,-1,mPage-1,mPage,mPage+1,-1,P-1];
  function arr(dd){var p=mPage+dd,dis=dd<0?mPage===0:mPage>=P-1;return '<button type="button" class="mlt-pg__arr" data-p="'+p+'"'+(dis?' disabled':'')+' aria-label="'+(dd<0?'Previous':'Next')+' page">'+(dd<0?CHL:CHR)+'</button>';}
  function nums(){return SL.map(function(p){return p<0?'<span class="mlt-pg__gap">…</span>':'<button type="button" data-p="'+p+'"'+(p===mPage?' class="is-on" aria-current="page"':'')+' aria-label="Page '+(p+1)+' of '+P+'">'+(p+1)+'</button>';}).join('');}
  mPager.innerHTML=P>1?arr(-1)+'<span class="mlt-pg__row">'+nums()+'</span>'+arr(1):'';arrows();}
 mChips.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;setArea(b.getAttribute('data-area'),false);});mChips.addEventListener('scroll',arrows,{passive:true});
 mRow.addEventListener('click',function(e){var b=e.target.closest('.mlt-lvM__arr');if(!b||b.disabled)return;glide(mChips.scrollLeft+(+b.getAttribute('data-dir'))*Math.max(160,mChips.clientWidth*.7));});
 mq.addEventListener('input',function(){mArea='all';strip.forEach(function(b){b.setAttribute('aria-pressed','false');});render();});
 M.addEventListener('click',function(e){var b=e.target.closest('.mlt-lvM__pager button');if(!b||b.disabled)return;mPage=+b.getAttribute('data-p');render(true);if(M.getBoundingClientRect().top<0)go(M);});
 mGrid.addEventListener('click',function(e){if(e.target.closest('.mlt-reset'))setArea('all',false);});
 var rw=M.clientWidth;window.addEventListener('resize',function(){if(M.clientWidth!==rw){rw=M.clientWidth;render(true);}else arrows();});
 return {M:M,render:render,clear:function(){mq.value='';}};}
/* one area for the whole page: the hero strip, the facts rows and the library's pills */
var strip=[].slice.call(root.querySelectorAll('.mlt-cats .mlt-atile'));
function setArea(k,scroll){mArea=k;LIBS.forEach(function(l){l.clear();});
 strip.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-area')===k?'true':'false');});
 LIBS.forEach(function(l){l.render();});if(scroll)go(lib);}
root.addEventListener('click',function(e){var t=e.target.closest('.mlt-atile');if(!t)return;setArea(t.getAttribute('aria-pressed')==='true'?'all':t.getAttribute('data-area'),true);});
[].forEach.call(root.querySelectorAll('.mlt-lvM'),function(M){LIBS.push(Lib(M));});
LIBS.forEach(function(l){l.render();});
/* the side card's option switch (Tweaks 2, while the user picks) */
var sw=document.querySelector('.mlt-optsw'),hp=document.querySelector('.mlt-hp');
if(sw&&hp)sw.addEventListener('click',function(e){var b=e.target.closest('button[data-o]');if(!b)return;hp.setAttribute('data-o',b.getAttribute('data-o'));
 [].forEach.call(sw.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});});
})();
@@DIAL@@
</script>""".replace("@@AREAS@@", AREAS_JS).replace("@@SHAPES@@", SHAPES_JS).replace("@@NAVY@@", V["navy"]).replace("@@DIAL@@", DIAL)
assert "@@" not in JS

# ---------------------------------------------------------------- the page: three Elementor widgets
assert "transition:all" not in COL and "100vw" not in CSS.replace("sizes=\"100vw\"", ""), "craft rules C8 / C12"
wrap = lambda secs, a="": f'<div class="{x}-page"{a}>\n' + "\n".join(secs) + "\n</div>"
page = (FONTS + f"<style>{CSS.strip()}</style>\n" + wrap(SEC, ' data-faq="0" data-site-footer')
        + "\n<!--kti:el:shortcode-->\n" + wrap([ENQ]) + "\n<!--kti:el:html-->\n" + JS + "\n")
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", page)
assert len(parts) == 3 and parts[1].count("[forminator_form") == 1 and "[forminator_form" not in parts[0] + parts[2]
size = ks._guard_write(OUT, page)
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert not re.search(r"(?i)mauritius|port louis|greece|athens|USD|\$\d|knowlesti\.sg/(?!\")|www\.knowlesti|50,000|500\+", page), "another country, a price or a mock-up slip"
text = re.sub(r"<[^>]+>", " ", body)
assert re.findall(r"Columbia", text) == ["Columbia"], "Columbia only in the H1; running text says Colombia"
assert not re.search(r"\bml-|kaf-|klw-", page), "no leadership classes"
words = re.findall(r"\b(elevat\w*|unlock|unleash|empower\w*|seamless|effortless|cutting-edge|world-class|transformative|holistic|synergy|leverage|robust)\b", body, re.I)
assert not words, words
print(f"{OUT}: {size} bytes · {N} talks in {len(AR)} areas · form {FORM_ID} · sections "
      f"{', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', page))}")
