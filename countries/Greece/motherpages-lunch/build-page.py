#!/usr/bin/env python3
"""Greece · Lunch mother page ("Lunch & Learn Talks in Greece") · Stage 2 builder (2026-12-14).

Section map question 1, layout **A** (user, 2026-12-14: "Approve the defaults"): the signed-off lunch layout of
Mauritius (live 49, sha 731fe20b7fd8877a, saved as products/motherpages-lunch/reference/mauritius-lunch-signed-off.html)
in the Greek mock-ups' colours (DESIGN.md → Build values) with a light Greek layer (question 2: meander lines, olive
sprigs; no drawn landmarks, U22).
  * markup: written here, from section-map.md (words) and talk-catalogue.md (the build's only source of talks)
  * CSS and script: read from the reference at build time, so the signed-off layout (Mauritius Tweaks 1–4, saved on the
    site only) comes through whole; RECOLOUR maps every Mauritius colour to this page's, the base CSS comes from
    kti_starter with this page's VARS, the Mauritius in-page footer CSS is dropped (Greece's theme footer already is the
    global KTI footer: data-site-footer), GREEK adds the Greek layer and this page's own differences
  * Elementor: three widgets (HTML · shortcode with form 9435 · HTML with the script); the first wrapper carries
    data-faq="0" (the mock-ups have no FAQ) and data-site-footer
Writes the first paste only (shared/tools/.bridge/out/greece-motherpages-lunch.html): after the first save the website
is the only copy (shared/PIPELINE.md → Saving).

  python3 -I countries/Greece/motherpages-lunch/build-page.py [out.html]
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
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
CUSTOM = S.url("customized page")
PHONE, TEL = "+65 6714 6663", "+6567146663"      # the hub's number (section-map.md → Get in Touch)
DOMAIN_TEXT = S.field("footer domain link text")
FORM_ID = S.number("enquiry form id")
assert FORM_ID == 9435, FORM_ID
REF = os.path.join(ROOT, "products", "motherpages-lunch", "reference", "mauritius-lunch-signed-off.html")
x = "mlt"
NB = "&nbsp;"
e = lambda s: _h.escape(s, quote=False)
ea = lambda s: _h.escape(s, quote=True)

# ---------------------------------------------------------------- the talks (talk-catalogue.md: 16 areas, shown as 8)
AREAS = {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "talk-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    k = re.search(r"Key (\w+) · Chip", blk).group(1)
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    AREAS[k] = [dict(name=r[0], url=SITE + r[1].strip("`").rstrip("/") + "/") for r in rows]
    assert len(AREAS[k]) == int(m.group(2)), head_
N = sum(len(v) for v in AREAS.values())
NPLUS = f"{N // 10 * 10}+"
assert (N, len(AREAS)) == (232, 16), (N, len(AREAS))
assert len({t["url"] for v in AREAS.values() for t in v}) == N, "a talk twice"
# DESIGN.md → Areas (as Mauritius's GROUPS, user 2026-12-08: "Please reduce. It's too many"): name, chip, icon, tone key, keys
GROUPS = [("Leadership & Management", "Leadership", "people", "leadership", ["leadership"]),
          ("Communication & Relationships", "Communication", "chat", "communication", ["communication", "feedback", "networking"]),
          ("Productivity & Time", "Productivity", "calendar", "productivity", ["productivity"]),
          ("Business, Projects & Technology", "Business & Tech", "clipboard", "project", ["project", "technology", "finance"]),
          ("Learning, Thinking & Creativity", "Learning", "bulb", "learning", ["learning", "creativity"]),
          ("Mindset & Well-being", "Well-being", "heart", "wellbeing", ["mindset", "wellbeing"]),
          ("Workplace, HR & Compliance", "Workplace & HR", "shield-check", "hr", ["hr", "compliance"]),
          ("Sales & Customer Service", "Sales & Service", "headset", "sales", ["sales", "customer"])]
assert sorted(k for g in GROUPS for k in g[4]) == sorted(AREAS)
AR = [dict(key=f"a{i + 1}", name=n, chip=c, icon=icn, tone=AREA_TONE[tk],
           talks=sorted((t for k in keys for t in AREAS[k]), key=lambda t: t["name"].lower()))
      for i, (n, c, icn, tk, keys) in enumerate(GROUPS)]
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

# the Greek layer (DESIGN.md → Greek layer): a meander line (CSS, GREEK) and an olive sprig, decoration only (U24)
SPRIG = ('<svg class="mlt-sprig{c}" viewBox="0 0 64 32" width="64" height="32" aria-hidden="true" focusable="false">'
         '<path d="M4 27C20 24 40 16 60 5" fill="none" stroke="#546C0A" stroke-width="2" stroke-linecap="round"/>'
         '<g fill="#546C0A"><ellipse cx="15" cy="20" rx="6.5" ry="2.6" transform="rotate(-48 15 20)"/>'
         '<ellipse cx="21" cy="28" rx="6.5" ry="2.6" transform="rotate(8 21 28)"/>'
         '<ellipse cx="30" cy="14" rx="6.5" ry="2.6" transform="rotate(-55 30 14)"/>'
         '<ellipse cx="37" cy="22" rx="6.5" ry="2.6" transform="rotate(0 37 22)"/>'
         '<ellipse cx="45" cy="8" rx="6.5" ry="2.6" transform="rotate(-60 45 8)"/>'
         '<ellipse cx="52" cy="15" rx="6.5" ry="2.6" transform="rotate(-8 52 15)"/>'
         '<ellipse cx="61" cy="4" rx="5" ry="2.4" transform="rotate(-25 61 4)"/></g></svg>')
MEANDER = lambda cls: f'<span class="mlt-meander {cls}" aria-hidden="true"></span>'

# ---------------------------------------------------------------- photos (section-map.md → Photo slots; stand-ins)
PH = {"IMG-01": (62, "2024/04/Corporate-Lunch-and-Learn-Lunch-Time-Talks-Greece", ".png", 2560, 1707,
                 [(768, 512), (1024, 683), (1536, 1024), (2048, 1366)]),
      "BG-02": (7006, "2026/11/customized-corporate-training-greece-athens-golden-hour", ".webp", 1915, 821,
                [(768, 329), (1024, 439), (1536, 659)])}
def srcset(slot):
    mid, base, ext, w, h, sizes = PH[slot]
    return ", ".join([f"{UP}{base}-{a}x{b}{ext} {a}w" for a, b in sizes] + [f"{UP}{base}{ext} {w}w"])
def hero_pic():
    mid, base, ext, w, h, _ = PH["IMG-01"]
    return (f'<figure class="{x}-img {x}-hero__img" data-img="IMG-01"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{base}{ext}" srcset="{srcset("IMG-01")}" sizes="(max-width:767px) 1px, 50vw" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" fetchpriority="high" decoding="async" style="width:100%;height:100%;object-fit:cover;object-position:55% 45%"></picture></figure>')
def bg_pic():
    mid, base, ext, w, h, _ = PH["BG-02"]
    return (f'<figure class="{x}-gfd__bg" data-img="BG-02" aria-hidden="true"><img src="{UP}{base}{ext}" srcset="{srcset("BG-02")}" '
            f'sizes="100vw" alt="" data-standin="{mid}" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>')

SEC = []
def sec(sid, body, cls=""):
    SEC.append(f'<section id="{x}-{sid}" class="{x}-section {x}-{sid}{" " + cls if cls else ""}">{body}</section>')

# ================================================================ 1 HERO + 2 AREA CARDS (one section, as Mauritius Tweaks 3)
TRY = ["Leadership", "Time management", "Stress", "Presentation", "Teamwork", "Customer service"]
for s_ in TRY:
    assert any(s_.lower() in n.lower() for n in ALL), s_
TRYB = "".join(f'<button type="button" data-q="{s_}">{s_}</button>' for s_ in TRY[:4])
acards = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" '
                 f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics"><span class="{x}-aic">{art(a["icon"], a["tone"], 36)}</span>'
                 f'<span class="{x}-atx"><b>{e(a["name"])}</b><small>{len(a["talks"])}{NB}topics</small></span>{ic("arrow", 18)}</button></li>'
                 for a in AR)
sec("hero", f'''<div class="{x}-hero__top"><div class="{x}-wrap {x}-hero__grid">
<div class="{x}-hero__copy">
<p class="{x}-pill">Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <span>in {COUNTRY}</span></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__intro">Teams in {COUNTRY} can choose from a library of {N}{NB}practical lunch &amp; learn topics, 30 to 120{NB}minutes each, that inform, inspire and give your people ideas they can use straight away.</p>
<div class="{x}-hs"><form class="{x}-hsearch" role="search"><label class="{x}-sr" for="{x}-hq">Search all {N} lunch talks</label>{ic("search", 20, x + "-hsearch__ic")}<input id="{x}-hq" type="search" placeholder="Search topics, keywords or categories…" autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="{x}-hsug"><button type="submit" aria-label="Search the topics">{ic("search", 22)}</button></form>
<div class="{x}-sug" id="{x}-hsug" role="listbox" aria-label="Search suggestions" hidden></div></div>
<p class="{x}-try"><span>Try:</span>{TRYB}</p>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a><a class="{x}-btn {x}-btn--line" href="#{x}-enquire">Request a Proposal</a></div>
</div></div>
{hero_pic()}</div>
<div id="{x}-areas" class="{x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2><ul class="{x}-ac">{acards}</ul></div></div>''')

# ================================================================ 3 THE LIBRARY (the directory list: areas left, 8 rows a page)
ds = lambda t, a: f'{ea(t["name"].lower().replace(chr(8217), chr(39)))} {ea(a["chip"].lower())} {ea(a["name"].lower())}'
side = (f'<li><button type="button" class="{x}-dir__fb is-on" data-area="all" aria-pressed="true">{art("layers", V["navy"], 22)}<span>All topics</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="{x}-dir__fb" data-area="{a["key"]}" aria-pressed="false" style="--tone:{a["tone"]}">{art(a["icon"], a["tone"], 22)}'
                  f'<span>{e(a["name"])}</span><b>{len(a["talks"])}</b></button></li>' for a in AR))
rows = "".join(f'<li data-area="{a["key"]}" data-s="{ds(t, a)}" style="--tone:{a["tone"]}">'
               + kb.ext(t["url"], f'<span class="{x}-dn">00</span><span class="{x}-dt">{e(t["name"])}</span>{ic("arrow", 16)}') + '</li>'
               for a in AR for t in a["talks"])
sec("topics", f'''<div class="{x}-wrap">
<div class="{x}-libhead"><div><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics</h2>{MEANDER("mlt-meander--rule")}
<p class="{x}-lead">Browse topics by capability, business challenge or workplace need, then open any talk to see what it covers.</p></div>
<label class="{x}-lsearch {x}-dir__search" role="search">{ic("search", 18)}<span class="{x}-sr">Search the {N} topics</span><input class="{x}-dir__q" type="search" placeholder="Search within topics (e.g. leadership)…" autocomplete="off"></label></div>
<div class="{x}-dir"><ul class="{x}-dir__side" aria-label="Talk areas">{side}</ul>
<div class="{x}-dir__main"><ol class="{x}-dir__list" aria-label="Lunch talks">{rows}</ol><p class="{x}-empty" hidden>No topic matches your search. <button type="button" class="{x}-reset">Show all {N}{NB}topics</button></p>
<div class="{x}-dir__foot"><p class="{x}-dir__count" aria-live="polite"></p><div class="{x}-dir__pager"><button type="button" class="{x}-pg" data-go="-1" aria-label="Previous page">{ic("arrow", 18)}</button><span class="{x}-dir__dots" role="group" aria-label="Pages of topics"></span><button type="button" class="{x}-pg" data-go="1" aria-label="Next page">{ic("arrow", 18)}</button></div></div></div></div>
</div>''', f"{x}-panel {x}-panel--aqua")

# ================================================================ 4 HELP CARDS (B2: the middle card wider; the mock-up's icons and colours)
HELP = [("magnifier", "#007890", "Can’t find the right topic?", "Tell us what you have in mind and we’ll help you find a suitable option.", "Get a recommendation"),
        ("gears", V["orange"], "Need a customised topic?", "We can tailor and adapt topics to your team’s goals, industry and existing initiatives.", None),
        ("people", "#546C0A", "Ready to bring learning to your team?", "Let’s explore the best topics and format (onsite, virtual or blended) for your organisation.", "Plan a session")]
def hside(i, tn, h, p, go):
    return (f'<li style="--tone:{tn}"><a class="{x}-hx__card {x}-box" href="#{x}-enquire"><span class="{x}-hx__top">{art(i, tn, 56)}</span>'
            f'<span class="{x}-hx__t"><b>{h}</b><span class="{x}-hx__p">{p}</span><span class="{x}-hx__go">{go}{ic("arrow", 18)}</span></span></a></li>')
i_, tn_, h_, p_, _ = HELP[1]
hmain = (f'<li style="--tone:{tn_}"><div class="{x}-hx__main"><span class="{x}-hx__mtop">{SPRIG.format(c="")}<span class="{x}-hx__mic">{art(i_, tn_, 56)}</span>{SPRIG.format(c=" mlt-sprig--r")}</span>'
         f'<div class="{x}-hx__mt"><span class="{x}-hx__tag">Tailored to your team</span><b>{h_}</b><p>{p_}</p>'
         + kb.ext(CUSTOM, f'<span>Explore Customised <span class="{x}-wide">Corporate </span>Training</span>' + ic("arrow", 20), f"{x}-btn {x}-btn--fill")
         + '</div></div></li>')
sec("help", f'<div class="{x}-wrap"><h2 class="{x}-sr">How we can help</h2><ul class="{x}-hx {x}-hB2">{hside(*HELP[0])}{hmain}{hside(*HELP[2])}</ul></div>')

# ================================================================ 5 FACTS (Mauritius "E": the navy band, photo faded in from the right)
# published figures only (section-map.md row 5, question 6): "Practical & Relevant" joins the topics row, so the profile
# grid keeps its six even cells (review-notes.md: differs on purpose)
FACTS = [("book", "#007890", "Topics", f"{N} practical, relevant talks"), ("clock", V["orange2"], "Session length", f"30 to 120{NB}minutes"),
         ("monitor", "#546C0A", "Delivery", "Onsite, virtual or blended"), ("map-pin", "#8F6400", "Locations", f"20+ across {COUNTRY}"),
         ("cap", "#C63A20", "Presented by", "Industry experts"), ("bank", V["blue"], "Organisations trained", "500+")]
grid = "".join(f'<div style="--tone:{t}"><span class="{x}-gl__ic">{art(i, t, 26)}</span><dt>{dt}</dt><dd>{dd}</dd></div>' for i, t, dt, dd in FACTS)
glass = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" aria-label="{ea(a["name"])}: {len(a["talks"])} topics">'
                f'<span class="{x}-gfd__ic">{art(a["icon"], a["tone"], 24)}</span><b>{e(a["name"])}</b><small>{len(a["talks"])}</small></button></li>' for a in AR)
sec("facts", f'''{bg_pic()}{MEANDER("mlt-meander--band")}<div class="{x}-wrap"><div class="{x}-gfd__in"><p class="{x}-pill">At a Glance</p><h2 class="{x}-h2">{NPLUS}{NB}Topics. Countless Learning Possibilities.</h2>
<p class="{x}-gfd__p">Short sessions. Practical ideas. Flexible delivery.</p><span class="{x}-gl__rule"></span><dl class="{x}-gl__grid">{grid}</dl>
<p class="{x}-gl__sub">Topic areas</p><ul class="{x}-gglass">{glass}</ul></div></div>''', f"{x}-gfd")

# ================================================================ GET IN TOUCH (the form: the shortcode widget)
CONTACT = [("smartphone", "Call us", f'<a href="tel:{TEL}">{PHONE.replace(" ", NB)}</a>'),
           ("envelope", "Email us", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'),
           ("globe", "Website", kb.ext(SITE + "/", DOMAIN_TEXT))]
STEPS = [("Tell us about your team", "Your goals, the group and the dates you have in mind."),
         ("Get suitable topics", "We reply within 1 working day with talks that fit."),
         ("Plan the session", "We agree the format, length and venue with you.")]
CHIPS = ["Leadership and Influence", "Time Management", "Stress Management", "Presentation Skills"]
HP = (f'<div class="{x}-hpA">{MEANDER("mlt-meander--edge")}<p class="{x}-eyebrow">Talk to us</p><h3>We’re here to help</h3>'
      f'<p>Whether you’re exploring topic options, customising a session or planning training for a larger team, our team is here to provide guidance and practical recommendations.</p>'
      f'<ul class="{x}-hpA__ct">' + "".join(f'<li><span class="{x}-ci">{art(i, V["sky"], 24)}</span><span><small>{lb}</small>{a}</span></li>' for i, lb, a in CONTACT)
      + f'</ul><p class="{x}-hpA__h">What happens next</p><ol class="{x}-steps">' + "".join(f'<li><span><b>{h}.</b> {p}</span></li>' for h, p in STEPS)
      + f'</ol><div class="{x}-hpA__pick"><p class="{x}-hpA__h">Or start with a topic</p><ul class="{x}-hpA__chips">'
      + "".join(f'<li>{kb.ext(ALL[c], e(c) + " " + ic("arrow", 16))}</li>' for c in CHIPS) + '</ul></div></div>')
ENQ = f"""<section id="{x}-enquire" class="{x}-section {x}-enquire {x}-panel {x}-panel--aqua"><div class="{x}-wrap {x}-enq__grid">
<div class="{x}-box {x}-ecard"><h2 class="{x}-h2 {x}-h2--xl">Get in Touch</h2>
<p class="{x}-ecard__p">Have a question or interested in bringing a Lunch &amp; Learn to your team? Send us an enquiry and we’ll be happy to help.</p>
<div class="{x}-form">[forminator_form id="{FORM_ID}"]</div>
<p class="{x}-note">We reply within 1{NB}working day and use your details only to answer this enquiry.</p></div>
<aside class="{x}-hp">{HP}</aside>
</div></section>"""

# ---------------------------------------------------------------- CSS and script: the signed-off reference, recoloured
ref = open(REF, encoding="utf-8").read()
rcss = re.search(r"<style>(.*?)</style>", ref, re.S).group(1)
OWN = rcss[rcss.index(".mlt-page{background"):]
f0 = OWN.index(".mlt-page .mlt-footer{")
f1 = OWN.index("@container (max-width:560px){.mlt-page .mlt-fgrid{grid-template-columns:1fr}}\n", f0)
OWN = OWN[:f0] + OWN[f1:].split("\n", 1)[1]                     # the Mauritius in-page footer: Greece uses its theme footer
OWN = OWN.replace("body:has(.mlt-page) #colophon{display:none!important}\n", "")
RECOLOUR = [  # Mauritius → Greece (DESIGN.md → Build values); every pair must be found
    ("--edge:#E3E8F0;", "--edge:#E3E8F0;--night:#002040;"),      # the dark bands: a deep Aegean navy
    ("rgba(7,8,44,", "rgba(0,32,64,"), ("rgba(2,39,84,.8)", "rgba(0,48,90,.8)"),
    ("#0379A8", "#007890"), ("#D3EEF3", "#CFE4F5"), ("#E3F5FA", "#E3F2FC"), ("#EEFBFD", "#EDF6FD"), ("#F6FCFE", "#F6FAFE"),
    ("#5B21B6", V["orange2"]), ("rgba(77,227,223,.14)", "rgba(180,216,246,.14)"), ("rgba(0,191,198,.25)", "rgba(11,92,148,.5)"),
    ("#151A45", "#0A2E57"), ("#0E3550", "#0B4377"), ("rgba(21,84,201,.15)", "rgba(11,92,148,.18)"),
    ("background:var(--deep);color:#DCE6F5", "background:var(--night);color:#DCE6F5"),
    ("transparent 70%),var(--deep);color:#DCE6F5", "transparent 70%),var(--night);color:#DCE6F5"),
]
for a, b in RECOLOUR:
    assert a in OWN, a
    OWN = OWN.replace(a, b)
assert not re.search(r"#1554C9|#07082C|#022754|#4DE3DF|#00BFC6", OWN), "a Mauritius colour left"

def smoother(n=14, solid=40):
    """U27: a smootherstep fade, transparent at 0, solid at `solid` % of the photo's width."""
    st = []
    for i in range(n + 1):
        t = i / n
        st.append(f"rgba(0,0,0,{t ** 3 * (t * (6 * t - 15) + 10):.3f}) {t * solid:.1f}%")
    return ",".join(st)
KEY = lambda col: ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 14'%3E%3Cpath d='M0 13H20M3 13V1.5H16V10H7.5V5.5H12' "
                   f"fill='none' stroke='{col}' stroke-width='2'/%3E%3C/svg%3E\")")
GREEK = f"""
/* Greece (build-page.py): the H1's country line in the mock-up's orange (large bold text: 3:1) */
.mlt-page .mlt-h1 span{{color:var(--orange)}}
/* hero photo: square, fading into the page on its left (the mock-up's soft edge, U27) and at its foot (the area cards) */
.mlt-page .mlt-hero__img{{clip-path:none;-webkit-mask-image:linear-gradient(90deg,{smoother()}),linear-gradient(180deg,#000 calc(100% - 160px),transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,{smoother()}),linear-gradient(180deg,#000 calc(100% - 160px),transparent);mask-composite:intersect}}
/* the Greek key: a thin meander line (decoration only, U24) */
.mlt-page .mlt-meander{{display:block;height:14px;background:{KEY('%2300305A')} repeat-x 0 50%/20px 14px;pointer-events:none}}
.mlt-page .mlt-meander--rule{{width:120px;margin:12px 0 16px;opacity:.5}}
.mlt-page .mlt-meander--band,.mlt-page .mlt-meander--edge{{position:absolute;left:0;right:0;top:20px;background-image:{KEY('%23FFFFFF')};opacity:.3;z-index:0}}
.mlt-page .mlt-meander--edge{{top:12px;left:32px;right:32px}}
.mlt-page .mlt-hpA>.mlt-meander{{position:absolute;z-index:0}}
/* facts: the promo line as the head (section-map.md row 3) */
.mlt-page .mlt-gfd__p{{margin:8px 0 0;font-size:17px;line-height:1.5;color:#DCE6F5}}
.mlt-page .mlt-gfd .mlt-h2{{text-wrap:balance}}
/* olive sprigs either side of the middle help card's icon */
.mlt-page .mlt-hx__mtop{{position:relative;gap:16px}}
.mlt-page .mlt-sprig{{flex:none;width:64px;height:32px;opacity:.55;transform:translateY(8px)}}
.mlt-page .mlt-sprig--r{{transform:translateY(8px) scaleX(-1)}}
.mlt-page .mlt-hx__mic{{flex:none}}
/* Get in Touch: the intro under the heading */
.mlt-page .mlt-ecard .mlt-h2--xl{{margin-bottom:8px}}
.mlt-page .mlt-ecard__p{{margin:0 0 24px;color:var(--muted);font-size:17px;max-width:60ch}}
@container (max-width:480px){{.mlt-page .mlt-wide{{display:none}}.mlt-page .mlt-sprig{{width:48px;height:24px}}}}
"""
FONTS = ref[:ref.index("<style>")]
assert "Plus+Jakarta+Sans" in FONTS
CSS = ks.base_css(x, V, [], fonts=("Inter", "Plus Jakarta Sans")) + OWN + GREEK
JS = ref[ref.index("<script>"):].strip()
old_try = re.search(r"TRY=\[[^\]]*\]", JS).group(0)
JS = JS.replace(old_try, "TRY=" + json.dumps(TRY))

# ---------------------------------------------------------------- the page: three Elementor widgets
assert "transition:all" not in GREEK and "100vw" not in CSS.replace("sizes=\"100vw\"", ""), "craft rules C8 / C12"
wrap = lambda secs, a="": f'<div class="{x}-page"{a}>\n' + "\n".join(secs) + "\n</div>"
page = (FONTS + f"<style>{CSS.strip()}</style>\n" + wrap(SEC, ' data-faq="0" data-site-footer')
        + "\n<!--kti:el:shortcode-->\n" + wrap([ENQ]) + "\n<!--kti:el:html-->\n" + JS + "\n")
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", page)
assert len(parts) == 3 and parts[1].count("[forminator_form") == 1 and "[forminator_form" not in parts[0] + parts[2]
size = ks._guard_write(OUT, page)
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert not re.search(r"(?i)mauritius|port louis|USD|\$\d|knowlesti\.sg/(?!\")|www\.knowlesti|50,000", page), "another country, a price or a mock-up slip"
assert not re.search(r"\bml-|kaf-|klw-", page), "no leadership classes"
words = re.findall(r"\b(elevat\w*|unlock|unleash|empower\w*|seamless|effortless|cutting-edge|world-class|transformative|holistic|synergy|leverage|robust)\b", body, re.I)
assert not words, words
print(f"{OUT}: {size} bytes · {N} talks in {len(AR)} areas · form {FORM_ID} · sections "
      f"{', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', page))}")
