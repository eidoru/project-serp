#!/usr/bin/env python3
"""Mauritius · Lunch mother page ("Lunch & Learn Talks in Mauritius") · Stage 2 builder (second build, 2026-12-08).

Built from the page's OWN mock-ups (user, 2026-12-08): templates/template-1.png, template-2.png (slices in
templates/sections/) give the structure and the look; the checklist is
products/motherpages-lunch/rules/lunch-mother-checklist.md. No kti_mother, no leadership page.
  * words: section-map.md (approved 2026-12-08, the defaults) · talks: talk-catalogue.md (the build's only source)
  * look: DESIGN.md → Build values (VARS, AREA, PILL) · site facts: ../DOMAIN.md
  * finish: shared/rules/design-rules.md → Craft rules C1–C15 (user, 2026-12-08: "rebuild the entire page from the
    ground up", after the craft rules were added). The tokens below hold them in one place: the spacing scale (C4),
    one radius per nesting level and one resting / one hover shadow (C5), one easing and named transitions (C8, C9),
    focus rings (C8), balanced headings and pretty paragraphs (C3), 50px controls with unwrapped labels (C7, C14)
  * base CSS from shared/tools/kti_starter.py; icons SVG Style D from shared/tools/kti_cardart.py (shared/icons/), UI
    glyphs (search, arrow, chevron, funnel) as one 2px line family (C11)
  * the form: Forminator "Lunch Talk Enquiry (Mauritius)" (DOMAIN.md → Lunch Mother Page → Enquiry form ID) in Get in
    Touch. Elementor: three widgets (HTML · shortcode with the form · HTML), each with its own .mlt-page wrapper; the
    first carries data-site-footer (the site's own footer) and data-faq="0" (the mock-ups have no FAQ).
Writes the first paste only (shared/tools/.bridge/out/mauritius-motherpages-lunch.html): after the first save the
website is the only copy (shared/PIPELINE.md → Saving).

  python3 -I countries/Mauritius/motherpages-lunch/build-page.py [out.html]
"""
import html as _h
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
V, AREA_TONE, PILL = D["VARS"], D["AREA"], D["PILL"]
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
CUSTOM = S.url("customized page")
LOGO = re.search(r"https://\S+?\.(?:jpg|png|webp)", S.field("site logo")).group(0)
PHONE, TEL = "+65 6714 6663", "+6567146663"      # the hub's number (section-map.md → Get in Touch)
DOMAIN_TEXT = S.field("footer domain link text")
FORM_ID = S.number("enquiry form id")
assert FORM_ID == 31355, FORM_ID
x = "mlt"
NB = "&nbsp;"

# ---------------------------------------------------------------- the talks (talk-catalogue.md)
ICON = {"leadership": "people", "communication": "chat", "feedback": "thumbs-up", "networking": "network",
        "productivity": "calendar", "learning": "book", "mindset": "mindset", "wellbeing": "heart", "hr": "org-chart",
        "project": "clipboard", "sales": "chart", "compliance": "shield-check", "creativity": "bulb",
        "technology": "monitor", "customer": "headset", "finance": "coins"}
# card titles shortened where the full name takes a third line beside its row's two-line titles (design rule U14)
CARD_NAME = {"feedback": "Feedback & Hard Conversations", "project": "Projects & Business Skills"}
AREAS = []
for blk in re.split(r"^## ", open(os.path.join(HERE, "talk-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    km = re.search(r'Key (\w+) · Chip "([^"]+)"', blk)
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    talks = [dict(name=r[0], url=SITE + r[1].strip("`").rstrip("/") + "/") for r in rows]
    assert len(talks) == int(m.group(2)), head_
    talks.sort(key=lambda t: t["name"].lower())
    k = km.group(1)
    AREAS.append(dict(key=f"a{len(AREAS) + 1}", k=k, name=m.group(1), card=CARD_NAME.get(k, m.group(1)),
                      chip=km.group(2), tone=AREA_TONE[k], pill=PILL[len(AREAS) % len(PILL)], icon=ICON[k], talks=talks))
N, K = sum(len(a["talks"]) for a in AREAS), len(AREAS)
NPLUS = f"{N // 10 * 10}+"
assert (N, K) == (232, 16), (N, K)
assert len({t["url"] for a in AREAS for t in a["talks"]}) == N, "a talk twice"

e = lambda s: _h.escape(s, quote=False)
ea = lambda s: _h.escape(s, quote=True)

# ---------------------------------------------------------------- icons (C11: Style D for meaning, one line family for UI)
def art(name, tone, size=44, cls="", white=False):
    """A library icon (SVG Style D). white=False: drawn in the tone (a lighter tint second); white=True: a white glyph
    for a solid tile of that tone (U35)."""
    g, g2, d = (("#FFFFFF", ca.mix(tone, "#FFFFFF", .55), tone) if white else (tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF"))
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, d)}</svg>')

LINE = {
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chev": '<path d="M6 9l6 6 6-6"/>',
    "filter": '<path d="M4 5h16l-6 7.5V19l-4 1.5v-8z"/>',
}
def ic(name, size=20, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{LINE[name]}</svg>')

STAR = ('<svg class="mlt-promo__star" viewBox="0 0 100 100" width="80" height="80" aria-hidden="true" focusable="false">'
        '<path d="M50 6l13 27 30 4-22 21 5 30-26-14-26 14 5-30L7 37l30-4z" fill="#FCB441" stroke="#FCB441" stroke-width="6" stroke-linejoin="round"/></svg>')
WAVE = ('<svg class="mlt-wave" viewBox="0 0 400 160" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
        '<path d="M0 160C90 150 150 92 236 84c70-6 118 18 164-10v86z" fill="#00BFC6"/>'
        '<path d="M60 160c80-6 140-46 214-52 56-5 94 10 126 0v52z" fill="#4DE3DF" opacity=".85"/></svg>')
BARS = ('<svg class="mlt-bars" viewBox="0 0 260 150" aria-hidden="true" focusable="false"><defs>'
        '<linearGradient id="mltBar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1554C9"/><stop offset="1" stop-color="#2BB8F0"/></linearGradient>'
        '<linearGradient id="mltBar2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2BB8F0"/><stop offset="1" stop-color="#7FE0F5"/></linearGradient></defs>'
        '<ellipse cx="140" cy="143" rx="118" ry="5" fill="#BFE7F2"/>'
        '<rect x="50" y="104" width="34" height="38" rx="3" fill="url(#mltBar2)"/><rect x="100" y="84" width="34" height="58" rx="3" fill="url(#mltBar2)"/>'
        '<rect x="150" y="58" width="34" height="84" rx="3" fill="url(#mltBar)"/><rect x="200" y="30" width="34" height="112" rx="3" fill="url(#mltBar)"/>'
        '<path d="M44 92C110 84 168 58 222 12" fill="none" stroke="#FCB441" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M206 10l20-2-4 20" fill="none" stroke="#FCB441" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ---------------------------------------------------------------- photos (section-map.md → Photo slots; stand-ins)
PH = {"IMG-01": ("2026/11/mauritius_corporate_collaboration_right_aligned", 22378),
      "IMG-02": ("2026/11/golden_hour_waterfront_marina_in_port_louis", 22287)}
def pic(slot, cls, pos="center", hero=False, sizes="100vw"):
    base, mid = PH[slot]
    src = f"{UP}{base}.webp"
    srcset = ", ".join([f"{UP}{base}-768x432.webp 768w", f"{UP}{base}-1024x576.webp 1024w",
                        f"{UP}{base}-1536x864.webp 1536w", f"{src} 1672w"])
    load = 'fetchpriority="high" decoding="async"' if hero else 'loading="lazy" decoding="async"'
    return (f'<figure class="{x}-img {cls}" data-img="{slot}"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{src}" srcset="{srcset}" sizes="{sizes}" alt="" data-standin="{mid}" width="1672" height="941" {load} '
            f'style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></picture></figure>')

SEC = []
def sec(sid, body, cls=""):
    SEC.append(f'<section id="{x}-{sid}" class="{x}-section {x}-{sid}{" " + cls if cls else ""}">{body}</section>')

# ================================================================ 1 HERO (lead: the H1)
sec("hero", f'''<div class="{x}-wrap {x}-hero__grid">
<div class="{x}-hero__copy">
<p class="{x}-pill">Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <span>in {COUNTRY}</span></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__intro">Choose from {N}{NB}practical lunch &amp; learn topics, 30 to 120{NB}minutes each, that inform, inspire and give your team ideas they can use straight away.</p>
<form class="{x}-hsearch" role="search"><label class="{x}-sr" for="{x}-hq">Search all {N} lunch talks</label>{ic("search", 20, x + "-hsearch__ic")}<input id="{x}-hq" type="search" placeholder="Search topics, keywords or categories…" autocomplete="off"><button type="submit" aria-label="Search the topics">{ic("search", 22)}</button></form>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a><a class="{x}-btn {x}-btn--line" href="#{x}-enquire">Request a Proposal</a></div>
</div></div>
{pic("IMG-01", x + "-hero__img", "60% 40%", hero=True, sizes="(max-width:767px) 1px, 50vw")}''')

# ================================================================ 2 AREA STRIP (lead: the icon row)
tiles = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" '
                f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics">{art(a["icon"], a["tone"], 40)}<span>{e(a["chip"])}</span></button></li>'
                for a in AREAS)
sec("areas", f'<div class="{x}-wrap"><div class="{x}-box {x}-strip__box"><h2 class="{x}-sr">Lunch talk areas</h2><ul class="{x}-strip">{tiles}</ul></div></div>')

# ================================================================ 3 THE LIBRARY (lead: the H2, then the topics)
# Tweaks 1 (user, 2026-12-08: "Redesign the mlt-lib … completely different … 2-3 designs for me to choose"): the 16 area
# cards go; three options, one under the other (shared/PIPELINE.md → A redesign item). No ids inside the options (lint):
# each has its own search box (an input wrapped in its label); the hero search and the area strip drive all three.
def opt(k, lab):
    return f'<p class="{x}-opt">Option {k} · {lab}</p>'
ds = lambda t, a: f'{ea(t["name"].lower().replace(chr(8217), chr(39)))} {ea(a["chip"].lower())}'
def lsearch(ph="Search within topics…"):
    return (f'<div class="{x}-lo__bar"><label class="{x}-lsearch" role="search">{ic("search", 18)}<span class="{x}-sr">Search the {N} topics</span>'
            f'<input type="search" placeholder="{ph}" autocomplete="off"></label></div>')
EMPTY = f'<p class="{x}-empty" hidden>No topic matches your search. <button type="button" class="{x}-reset">Show all {N}{NB}topics</button></p>'
talk = lambda t, cls="": kb.ext(t["url"], f'<span>{e(t["name"])}</span>{ic("arrow", 16)}', cls)

# Follow-up (user, 2026-12-08: "I don't like the suggested designs for the directory. Can you add more?"): A–C go;
# three new options D–F
alltalks = sorted(((t, a) for a in AREAS for t in a["talks"]), key=lambda p: p[0]["name"].lower())
LINE["x"] = '<path d="M6 6l12 12M18 6L6 18"/>'
# D · A–Z index: a letter bar over every talk in a book-style index (letter groups in columns), clamped until
# "Show the full index"; a dot in the talk's area colour
groups = {}
for t, a in alltalks:
    L = t["name"][0].upper()
    groups.setdefault(L if L.isalpha() else "0–9", []).append((t, a))
ORDER = (["0–9"] if "0–9" in groups else []) + list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
abc = "".join(f'<button type="button" class="{x}-loD__l" data-l="{L}" aria-pressed="false"{"" if L in groups else " disabled"}>{L}</button>' for L in ORDER)
grp = "".join(f'<div class="{x}-loD__g" data-l="{L}"><p class="{x}-loD__L">{L}</p><ul>'
              + "".join(f'<li data-area="{a["key"]}" data-s="{ds(t, a)}" style="--tone:{a["tone"]}">{kb.ext(t["url"], e(t["name"]))}</li>' for t, a in groups[L])
              + '</ul></div>' for L in ORDER if L in groups)
LIB_D = (f'<div class="{x}-lo {x}-loD">{lsearch()}<div class="{x}-loD__abc" role="group" aria-label="Topics by first letter">{abc}</div>'
         f'<p class="{x}-loD__stat" hidden><span></span> <button type="button" class="{x}-reset">Show all {N}{NB}topics</button></p>'
         f'<div class="{x}-loD__body {x}-box is-clamped"><div class="{x}-loD__cols">{grp}</div></div>'
         f'<div class="{x}-loD__foot"><button type="button" class="{x}-btn {x}-btn--line {x}-loD__more">Show the full index ({N}{NB}topics)</button></div>{EMPTY}</div>')

# E · area mosaic: 16 big tinted area tiles; a tile opens its talks in a drawer under its row (a caret joins them)
cellsE = "".join(f'<li class="{x}-loE__cell"><button type="button" class="{x}-loE__tile" data-area="{a["key"]}" aria-expanded="false" style="--tone:{a["tone"]}">'
                 f'{art(a["icon"], a["tone"], 48)}<b>{e(a["name"])}</b><span>{len(a["talks"])}{NB}topics</span></button></li>' for a in AREAS)
drawE = "".join(f'<li class="{x}-loE__drawer" data-area="{a["key"]}" style="--tone:{a["tone"]}" hidden><div class="{x}-loE__dh">'
                f'<p><b>{e(a["name"])}</b> · {len(a["talks"])}{NB}topics</p><button type="button" class="{x}-loE__x" aria-label="Close {ea(a["name"])}">{ic("x", 20)}</button></div>'
                f'<ul class="{x}-tlist">' + "".join(f'<li data-s="{ds(t, a)}">{talk(t)}</li>' for t in a["talks"]) + '</ul></li>' for a in AREAS)
LIB_E = f'<div class="{x}-lo {x}-loE">{lsearch()}<ul class="{x}-loE__grid">{cellsE}{drawE}</ul>{EMPTY}</div>'

# F · topic carousel: area chips over one sideways track of talk cards (a coloured top with the area), arrows
chipsF = (f'<button type="button" class="{x}-chip" data-area="all" aria-pressed="true">All <b>{N}</b></button>'
          + "".join(f'<button type="button" class="{x}-chip" data-area="{a["key"]}" aria-pressed="false" style="--tone:{a["tone"]}">{e(a["chip"])} <b>{len(a["talks"])}</b></button>' for a in AREAS))
cardsF = "".join(f'<li data-area="{a["key"]}" data-s="{ds(t, a)}" style="--tone:{a["tone"]}">'
                 + kb.ext(t["url"], f'<span class="{x}-loF__top"><small>{e(a["chip"])}</small></span><span class="{x}-loF__name">{e(t["name"])}</span>'
                          f'<span class="{x}-loF__go">View talk{ic("arrow", 16)}</span>', f"{x}-loF__card") + '</li>' for t, a in alltalks)
LIB_F = (f'<div class="{x}-lo {x}-loF">{lsearch()}<div class="{x}-chips" role="group" aria-label="Show one area">{chipsF}</div>'
         f'<ul class="{x}-loF__track">{cardsF}</ul>{EMPTY}<div class="{x}-loF__nav"><p class="{x}-loF__count" aria-live="polite"></p>'
         f'<div class="{x}-loF__arrows"><button type="button" class="{x}-pg" data-go="-1" aria-label="Previous topics">{ic("arrow", 18)}</button>'
         f'<button type="button" class="{x}-pg" data-go="1" aria-label="Next topics">{ic("arrow", 18)}</button></div></div></div>')

promo = (f'<aside class="{x}-promo">{STAR}<div class="{x}-promo__txt"><p class="{x}-promo__h">{NPLUS}{NB}Topics.<br>Countless Learning Possibilities.</p>'
         f'<p class="{x}-promo__p">Short sessions. Practical ideas. Flexible delivery.</p></div>{WAVE}</aside>')
sec("topics", f'''<div class="{x}-wrap">
<div class="{x}-libhead"><div><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics ({N})</h2>
<p class="{x}-lead">Browse topics by capability, business challenge or workplace need.</p></div></div>
{opt("D", "A–Z index")}{LIB_D}
{opt("E", "area mosaic")}{LIB_E}
{opt("F", "topic carousel")}{LIB_F}
{promo}
</div>''', f"{x}-panel {x}-panel--aqua")

# ================================================================ 4 HELP CARDS (a full-width aqua band: D8, U29, C6)
HELP = [("magnifier", "#E0560A", "Can’t find the right topic?", "Tell us what you’re looking for, and we’ll recommend suitable options.", True),
        ("gears", "#7533F0", "Need a customised topic?", "We can tailor topics to your industry, team needs and business goals.", False),
        ("calendar", "#23913F", "Ready to bring learning to your team?", "Let’s plan a lunch &amp; learn session that fits your team’s week.", True)]
# Tweaks 1 (user, 2026-12-08: "Redesign the side cards. Don't follow the mock-ups"): three options; each card now leads
# somewhere (the second to the Customized page, which the old centred button did)
GO = [("Get a recommendation", f"#{x}-enquire"), ("Explore customised training", CUSTOM), ("Plan a session", f"#{x}-enquire")]
def hlink(href, inner, cls):
    return kb.ext(href, inner, cls) if href.startswith("http") else f'<a class="{cls}" href="{href}">{inner}</a>'
TONE_C = ["#C2410C", "#6D28D9", "#15803D"]      # option C's card fills: white text ≥ 5:1
# A · split panel: a navy lead with the button | the three needs as rows
rows_a = "".join(f'<li style="--tone:{t}">' + hlink(g[1], f'<span class="{x}-hA__ic">{art(i, t, 32)}</span><span class="{x}-hA__t"><b>{h}</b><span>{p}</span></span>{ic("arrow", 20, x + "-hA__go")}', f"{x}-hA__row") + '</li>'
                 for (i, t, h, p, _), g in zip(HELP, GO))
HELP_A = (f'<div class="{x}-hA {x}-box"><div class="{x}-hA__lead"><p class="{x}-eyebrow">We can help</p><h3>Not sure where to start?</h3>'
          f'<p>Tell us about your team and we’ll help you choose, adapt or plan the right session.</p>'
          f'{kb.ext(CUSTOM, "Explore Customised Training " + ic("arrow", 20), f"{x}-btn {x}-btn--white")}{WAVE}</div><ul class="{x}-hA__rows">{rows_a}</ul></div>')
# B · tinted-top cards: a big icon on a tinted band across the card's top, the words, an action line
HELP_B = f'<ul class="{x}-hB">' + "".join(f'<li style="--tone:{t}">' + hlink(g[1], f'<span class="{x}-hB__top">{art(i, t, 64)}</span><span class="{x}-hB__t"><b>{h}</b><span>{p}</span>'
                                                       f'<span class="{x}-hB__go">{g[0]}{ic("arrow", 18)}</span></span>', f"{x}-hB__card {x}-box {x}-lift") + '</li>'
                                                       for (i, t, h, p, _), g in zip(HELP, GO)) + '</ul>'
# C · colour cards: solid fills, white words, the icon large and faint in the corner
HELP_C = f'<ul class="{x}-hC">' + "".join(f'<li style="--c:{c}">' + hlink(g[1], f'{art(i, c, 120, x + "-hC__art", white=True)}<span class="{x}-hC__ic">{art(i, c, 36, white=True)}</span><b>{h}</b><span>{p}</span>'
                                                       f'<span class="{x}-hC__go">{g[0]}{ic("arrow", 18)}</span>', f"{x}-hC__card") + '</li>'
                                                       for (i, _, h, p, _), g, c in zip(HELP, GO, TONE_C)) + '</ul>'
# Follow-up (user, 2026-12-08: "Find a design that puts the Explore Customized Training at the center bottom"): D, E.
# Cards 1 and 3 lead to Get in Touch; card 2's action is the centred button
BTN_C = kb.ext(CUSTOM, "Explore Customised Training " + ic("arrow", 20), f"{x}-btn {x}-btn--fill")
def hitem(i, t, h, p, link, go, cls):
    inner = f'<span class="{cls}__ic">{art(i, t, 40)}</span><b>{h}</b><span class="{cls}__p">{p}</span>'
    if link:
        inner += f'<span class="{cls}__go">{go}{ic("arrow", 16)}</span>'
    return (f'<li style="--tone:{t}">' + (f'<a class="{cls}__item" href="#{x}-enquire">{inner}</a>' if link else f'<div class="{cls}__item">{inner}</div>') + '</li>')
# D · open columns: no boxes, a big icon disc over each, rules between them, the button centred under a rule
HELP_D = (f'<div class="{x}-hD"><ul class="{x}-hD__cols">' + "".join(hitem(*h, g[0], x + "-hD") for h, g in zip(HELP, GO))
          + f'</ul><div class="{x}-hD__foot">{BTN_C}</div></div>')
# E · one card in three parts, the button sitting on the card's bottom edge
HELP_E = (f'<div class="{x}-hE"><ul class="{x}-hE__card {x}-box">' + "".join(hitem(*h, g[0], x + "-hE") for h, g in zip(HELP, GO))
          + f'</ul><div class="{x}-hE__btn">{BTN_C}</div></div>')
sec("help", f'''<div class="{x}-wrap"><h2 class="{x}-sr">How we can help</h2>
{opt("A", "split panel")}{HELP_A}
{opt("B", "tinted-top cards")}{HELP_B}
{opt("C", "colour cards")}{HELP_C}
{opt("D", "open columns, button centred")}{HELP_D}
{opt("E", "one card, button on its edge")}{HELP_E}</div>''')

# ================================================================ 5 FACTS STRIP (published figures only: section-map.md)
# Tweaks 1 (user, 2026-12-08: "Fix the stats strip. It looks odd"): the four figures and the three phrases no longer
# share one row of seven circles; a deep navy band (the page's dark section), three options in it
FIGS = [("book", "#4DE3DF", NPLUS, "Engaging topics"), ("clock", "#FCB441", f"30–120", "Minutes a session"),
        ("bank", "#FF8A5B", "500+", "Organisations trained"), ("map-pin", "#7EE08A", "10+", f"Locations across {COUNTRY}")]
PHR = [("monitor", "Onsite, virtual or blended"), ("people", "Presented by industry experts"), ("target", "Practical and relevant")]
LINE["check"] = '<path d="M5 12.5l4.5 4.5L19 7.5"/>'
phr = lambda cls: f'<ul class="{cls}">' + "".join(f'<li>{ic("check", 18)}{p}</li>' for _, p in PHR) + '</ul>'
# A · big figures: a coloured rule over each figure, the phrases as one line of ticks under them
FACT_A = (f'<div class="{x}-fA"><ul class="{x}-fA__figs">' + "".join(f'<li style="--tone:{t}"><b>{big}</b><span>{lb}</span></li>' for _, t, big, lb in FIGS)
          + f'</ul>{phr(x + "-fA__phr")}</div>')
# B · heading and tiles: the heading and the phrases left, the figures as four glass tiles right
FACT_B = (f'<div class="{x}-fB"><div class="{x}-fB__intro"><p class="{x}-eyebrow">At a glance</p><h3>Lunch &amp; learn talks in {COUNTRY}</h3>{phr(x + "-fB__phr")}</div>'
          f'<ul class="{x}-fB__tiles">' + "".join(f'<li style="--tone:{t}"><span class="{x}-fB__ic">{art(i, "#07082C", 26)}</span><b>{big}</b><span>{lb}</span></li>' for i, t, big, lb in FIGS)
          + '</ul></div>')
# C · one sentence: the figures inside a sentence in large type, the phrases as outlined pills
FACT_C = (f'<div class="{x}-fC"><p class="{x}-fC__line"><b>{NPLUS}</b> topics, <b>30–120</b>{NB}minute sessions, <b>500+</b> organisations trained and '
          f'<b>10+</b> locations across {COUNTRY}.</p><ul class="{x}-fC__pills">' + "".join(f'<li>{art(i, "#4DE3DF", 22)}{p}</li>' for i, p in PHR) + '</ul></div>')
# Follow-up (user, 2026-12-08: "Suggest more designs for mlt-facts"): D, E, F
# D · bento: the topic count as one big gradient tile, the other figures and the phrases as smaller tiles round it
FACT_D = (f'<ul class="{x}-fD"><li class="{x}-fD__big"><span class="{x}-fD__ic">{art("book", "#4DE3DF", 56)}</span><b>{NPLUS}</b>'
          f'<span>Lunch &amp; learn topics in {K}{NB}areas</span></li>'
          + "".join(f'<li style="--tone:{t}"><span class="{x}-fD__dot">{art(i, "#07082C", 24)}</span><b>{big}</b><span>{lb}</span></li>' for i, t, big, lb in FIGS[1:])
          + f'<li class="{x}-fD__phr">{phr(x + "-fD__list")}</li></ul>')
# E · white cards on the navy: an icon disc over each card's top edge, the phrases as one line with dots
FACT_E = (f'<div class="{x}-fE"><ul class="{x}-fE__cards">' + "".join(f'<li style="--tone:{t}"><span class="{x}-fE__ic">{art(i, "#07082C", 28)}</span><b>{big}</b><span>{lb}</span></li>' for i, t, big, lb in FIGS)
          + f'</ul><ul class="{x}-fE__phr">' + "".join(f'<li>{p}</li>' for _, p in PHR) + '</ul></div>')
# F · outlined figures: four outlined numbers in a 2 × 2 grid with crossing rules, the phrases in a turquoise-edged card
FACT_F = (f'<div class="{x}-fF"><ul class="{x}-fF__figs">' + "".join(f'<li><b>{big}</b><span>{lb}</span></li>' for _, _, big, lb in FIGS)
          + f'</ul><div class="{x}-fF__card"><p class="{x}-fF__h">Every session is</p>{phr(x + "-fF__list")}</div></div>')
sec("facts", f'''<div class="{x}-wrap"><h2 class="{x}-sr">Lunch talks at a glance</h2>
{opt("A", "big figures")}{FACT_A}
{opt("B", "heading and tiles")}{FACT_B}
{opt("C", "one sentence")}{FACT_C}
{opt("D", "bento tiles")}{FACT_D}
{opt("E", "white cards")}{FACT_E}
{opt("F", "outlined figures")}{FACT_F}</div>''', f"{x}-panel {x}-panel--navy")

# ================================================================ GET IN TOUCH (the form: the shortcode widget)
BADGES = [(art("paper-plane", "#E0A21A", 32), "Fast Response", "We’ll get back to you promptly."),
          (art("handshake", "#E0A21A", 32), "No Obligation", "Explore options with no commitment."),
          (art("target", "#E0560A", 32), "Tailored Solutions", "Recommendations based on your team’s needs.")]
bd = "".join(f'<li>{i}<span><b>{h}</b>{p}</span></li>' for i, h, p in BADGES)
CONTACT = [("smartphone", f'<a href="tel:{TEL}">{PHONE.replace(" ", NB)}</a>'),
           ("envelope", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'),
           ("globe", kb.ext(SITE + "/", DOMAIN_TEXT))]
ct = "".join(f'<li><span class="{x}-disc">{art(i, "#1F9D55", 22, white=True)}</span>{a}</li>' for i, a in CONTACT)
ENQ = f'''<section id="{x}-enquire" class="{x}-section {x}-enquire {x}-panel {x}-panel--sand"><div class="{x}-wrap {x}-enq__grid">
<div class="{x}-box {x}-ecard"><h2 class="{x}-h2 {x}-h2--xl">Get in Touch</h2><ul class="{x}-badges">{bd}</ul>
<div class="{x}-form">[forminator_form id="{FORM_ID}"]</div>
<p class="{x}-note">We reply within 1{NB}working day and use your details only to answer this enquiry.</p></div>
<aside class="{x}-box {x}-hpanel"><h3>We’re Here to Help</h3>
<p>Have a question about our lunch &amp; learn topics, formats or customisation options? Reach out and our team will be happy to help.</p>
<ul class="{x}-contact">{ct}</ul>
{BARS}
<div class="{x}-brand"><span class="{x}-mark"><img src="{LOGO}" alt="" width="48" height="48" loading="lazy" decoding="async"><span><b>Knowles</b><b>Training</b><b>Institute</b></span></span>
<em>Empowering Potential.<br>Elevating Performance.</em></div>
{pic("IMG-02", x + "-hpanel__img", "50% 62%", sizes="(max-width:767px) 1px, 560px")}</aside>
</div></section>'''

# ---------------------------------------------------------------- CSS
# Tokens (craft rules): spacing 4·8·12·16·24·32·48·64 (C4) · radius: box 16, control 8, pill 6 (C5) · one resting and
# one hover shadow (C5) · one easing, 200ms in (C9) · focus ring 2px blue, 2px offset (C8)
OWN = r"""
.mlt-page{background:var(--bg);color:var(--ink);--n:var(--deep);--r:16px;--rc:8px;--ease:cubic-bezier(.2,.7,.2,1);
 --sh:0 1px 2px rgba(7,8,44,.06),0 8px 24px rgba(7,8,44,.08);--edge:#E3E8F0;--rule:#DDE3EC;font-size:16px;line-height:1.6}
.mlt-page [hidden]{display:none!important}
.mlt-page .mlt-sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:0;padding:0}
.mlt-page .mlt-section{padding:24px 0}
.mlt-page .mlt-wrap{max-width:1240px;position:relative;z-index:1}
.mlt-page h1,.mlt-page h2,.mlt-page h3{color:var(--deep);font-weight:800;letter-spacing:-.02em;text-wrap:balance}
.mlt-page p{text-wrap:pretty}
/* states (C8): every link, button and linked card */
.mlt-page a,.mlt-page button,.mlt-page select{-webkit-tap-highlight-color:transparent}
.mlt-page a:focus-visible,.mlt-page button:focus-visible,.mlt-page select:focus-visible{outline:2px solid var(--blue);outline-offset:2px;border-radius:var(--rc)}
.mlt-page .mlt-list a{transition:color .2s var(--ease)}
.mlt-page .mlt-box{background:#fff;border:1px solid var(--edge);border-radius:var(--r);box-shadow:var(--sh)}
.mlt-page .mlt-lift{transition:transform .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-lift:hover{transform:translateY(-3px);box-shadow:0 1px 2px rgba(7,8,44,.06),0 14px 28px color-mix(in srgb,var(--tone) 28%,transparent)}
.mlt-page .mlt-eyebrow{color:#0379A8;font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:13px;line-height:1.4;margin:0 0 8px}
.mlt-page .mlt-h2{font-size:clamp(30px,2.8cqi,40px)!important;line-height:1.15;margin:0 0 8px}
.mlt-page .mlt-lead{color:var(--muted);font-size:17px;margin:0;max-width:65ch}
/* buttons (C7): 52px, one filled style, the second outlined; labels never wrap */
.mlt-page .mlt-btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:52px;padding:12px 24px;border-radius:var(--rc);font-weight:700;font-size:17px;line-height:1.2;white-space:nowrap;cursor:pointer;transition:background-color .2s var(--ease),color .2s var(--ease),transform .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-btn--fill{background:var(--navy);color:#fff!important;box-shadow:0 8px 20px -12px rgba(2,39,84,.8)}
.mlt-page .mlt-btn--fill:hover{background:var(--deep);transform:translateY(-2px)}
.mlt-page .mlt-btn--line{background:#fff;color:var(--navy)!important;box-shadow:inset 0 0 0 2px var(--navy)}
.mlt-page .mlt-btn--line:hover{background:var(--aqua);transform:translateY(-2px)}
.mlt-page .mlt-btn:active{transform:translateY(1px)}
.mlt-page .mlt-btn svg{flex:none}
/* hero: copy left, the photo to the page's right edge with a slanted left edge */
.mlt-page .mlt-hero{position:relative;overflow-x:clip;background:linear-gradient(180deg,#fff 0%,var(--bg) 100%);padding:48px 0}
.mlt-page .mlt-hero__grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.mlt-page .mlt-hero__copy{min-width:0;padding-right:32px}
.mlt-page .mlt-pill{display:inline-block;background:var(--sky);color:var(--deep);font-weight:700;font-size:15px;line-height:1.4;padding:4px 16px;border-radius:999px;margin:0 0 16px}
.mlt-page .mlt-h1{font-size:clamp(36px,3.8cqi,54px)!important;line-height:1.05;margin:0 0 8px}
.mlt-page .mlt-h1 span{display:block}
.mlt-page .mlt-tag{font-family:var(--hf);font-weight:800;color:var(--orange);font-size:clamp(24px,2cqi,28px);letter-spacing:-.01em;margin:0 0 16px;line-height:1.2}
.mlt-page .mlt-hero__intro{font-size:17px;max-width:52ch;margin:0 0 24px}
.mlt-page .mlt-hsearch{display:flex;align-items:center;gap:12px;max-width:540px;height:52px;background:#fff;border:1px solid #C3CCDA;border-radius:var(--rc);padding:0 0 0 16px;overflow:hidden;box-shadow:var(--sh);margin:0 0 24px;transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-hsearch__ic{color:var(--navy);flex:none}
.mlt-page .mlt-hsearch input,.mlt-page .mlt-lsearch input{flex:1;min-width:0;border:0!important;outline:0;background:transparent!important;font:400 16px/1.4 var(--bf);color:var(--ink);padding:12px 0!important;box-shadow:none!important;height:auto;margin:0}
.mlt-page .mlt-hsearch button{flex:none;align-self:stretch;width:56px;border:0;border-radius:0;background:var(--navy);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;transition:background-color .2s var(--ease);padding:0}
.mlt-page .mlt-hsearch button:hover{background:var(--deep)}
.mlt-page .mlt-hsearch button:focus-visible{outline-offset:-4px;outline-color:#fff}
.mlt-page .mlt-hsearch:focus-within,.mlt-page .mlt-lsearch:focus-within{border-color:var(--blue);box-shadow:0 0 0 3px color-mix(in srgb,var(--blue) 18%,transparent)}
.mlt-page .mlt-btns{display:flex;gap:16px;flex-wrap:wrap}
.mlt-page .mlt-hero__img{position:absolute;top:0;right:0;bottom:0;width:50%;margin:0;clip-path:polygon(16% 0,100% 0,100% 100%,0 100%);z-index:0}
/* area strip */
.mlt-page .mlt-strip__box{padding:16px}
.mlt-page .mlt-strip{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:4px}
.mlt-page .mlt-strip li{min-width:0}
.mlt-page .mlt-atile{width:100%;height:100%;min-height:96px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;padding:12px 4px;background:transparent;border:0;border-radius:var(--rc);font:500 15px/1.25 var(--bf);color:var(--deep);cursor:pointer;text-align:center;transition:transform .2s var(--ease),background-color .2s var(--ease)}
.mlt-page .mlt-atile:hover{transform:translateY(-3px);background:color-mix(in srgb,var(--tone) 8%,#fff)}
.mlt-page .mlt-atile:active{transform:translateY(1px)}
.mlt-page .mlt-atile svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-atile:hover svg{transform:scale(1.06)}
/* sections (Tweaks 1, user 2026-12-08: "Bring back the sectioning … Refer to the motherpages-leadership"): plain
   sections on the page colour alternate with floating rounded panels inset from the page's edges, as on the leadership
   page: the library on aqua, the facts on deep navy, Get in Touch on sand */
.mlt-page .mlt-panel{margin:24px;border-radius:32px;padding:48px 0}
.mlt-page .mlt-panel--aqua{border:1px solid #D3EEF3;background:linear-gradient(180deg,#E3F5FA 0,#EEFBFD 50%,#F6FCFE 100%);box-shadow:0 30px 60px -48px rgba(7,8,44,.45)}
.mlt-page .mlt-panel--navy{position:relative;overflow:hidden;background:radial-gradient(60% 80% at 100% 0,rgba(0,191,198,.22),transparent 70%),radial-gradient(50% 70% at 0 100%,rgba(21,84,201,.35),transparent 70%),var(--deep);color:#DCE6F5}
.mlt-page .mlt-panel--sand{border:1px solid #F1E4CA;background:linear-gradient(180deg,#FFF4DE 0,#FFF8EC 55%,#FFFCF6 100%);box-shadow:0 30px 60px -48px rgba(120,80,10,.35)}
.mlt-page .mlt-panel--navy .mlt-eyebrow,.mlt-page .mlt-hA__lead .mlt-eyebrow{color:var(--sky)}
/* option labels (a redesign round: the user picks one, the next round removes the others) */
.mlt-page .mlt-opt{margin:48px 0 16px;font-size:13px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#C2410C}
.mlt-page .mlt-sr+.mlt-opt,.mlt-page .mlt-libhead+.mlt-opt{margin-top:0}
.mlt-page .mlt-panel--navy .mlt-opt{color:var(--sky)}
/* library: the shared head, each option's own search box */
.mlt-page .mlt-libhead{margin:0 0 32px}
.mlt-page .mlt-lo__bar{max-width:520px;margin:0 0 16px}
.mlt-page .mlt-lsearch{height:50px;display:flex;align-items:center;gap:8px;background:#fff;border:1px solid #C3CCDA;border-radius:var(--rc);padding:0 16px;color:var(--muted);cursor:text;transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-reset{border:0;background:none;padding:0;font:700 16px/1.5 var(--bf);color:var(--blue);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.mlt-page .mlt-empty{margin:16px 0 0;padding:16px 24px;background:#fff;border:1px dashed var(--line);border-radius:var(--r);font-weight:600}
/* talk lists (E's drawers) */
.mlt-page .mlt-tlist{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:32px}
.mlt-page .mlt-tlist a{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:44px;padding:8px 0;border-bottom:1px solid #EEF1F6;color:var(--ink)!important;font-size:15px;line-height:1.4;transition:color .2s var(--ease)}
.mlt-page .mlt-tlist a svg{flex:none;color:var(--navy);opacity:.35;transition:transform .2s var(--ease),opacity .2s var(--ease)}
.mlt-page .mlt-tlist a:hover{color:var(--blue)!important}
.mlt-page .mlt-tlist a:hover svg{opacity:1;transform:translateX(3px)}
/* chips and round arrow buttons (F) */
.mlt-page .mlt-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 24px}
.mlt-page .mlt-chip{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:6px 14px;border:1px solid #C3CCDA;border-radius:999px;background:#fff;font:600 14px/1.2 var(--bf);color:var(--deep);cursor:pointer;white-space:nowrap;transition:background-color .2s var(--ease),border-color .2s var(--ease),color .2s var(--ease)}
.mlt-page .mlt-chip[style]::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--tone);flex:none}
.mlt-page .mlt-chip b{font-size:12px;font-weight:700;color:var(--muted)}
.mlt-page .mlt-chip:hover{border-color:var(--navy)}
.mlt-page .mlt-chip[aria-pressed=true]{background:var(--navy);border-color:var(--navy);color:#fff}
.mlt-page .mlt-chip[aria-pressed=true] b{color:#BFD3F2}
.mlt-page .mlt-pg{width:44px;height:44px;border-radius:50%;border:0;padding:0;background:var(--navy);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;transition:background-color .2s var(--ease)}
.mlt-page .mlt-pg:hover{background:var(--deep)}
.mlt-page .mlt-pg[data-go="-1"] svg{transform:rotate(180deg)}
.mlt-page .mlt-pg:disabled{background:#C3CCDA;cursor:default}
/* D · A–Z index */
.mlt-page .mlt-loD__abc{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 16px}
.mlt-page .mlt-loD__l{min-width:40px;height:40px;padding:0 8px;border:1px solid #C3CCDA;border-radius:var(--rc);background:#fff;font:800 15px/1 var(--hf);color:var(--deep);cursor:pointer;white-space:nowrap;transition:background-color .2s var(--ease),color .2s var(--ease),border-color .2s var(--ease)}
.mlt-page .mlt-loD__l:hover:not(:disabled){border-color:var(--navy)}
.mlt-page .mlt-loD__l[aria-pressed=true]{background:var(--navy);border-color:var(--navy);color:#fff}
.mlt-page .mlt-loD__l:disabled{opacity:.35;cursor:default}
.mlt-page .mlt-loD__stat{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:0 0 16px;font-weight:600;color:var(--deep)}
.mlt-page .mlt-loD__body{position:relative;padding:32px 32px 8px}
.mlt-page .mlt-loD__body.is-clamped{max-height:680px;overflow:hidden}
.mlt-page .mlt-loD__body.is-clamped::after{content:"";position:absolute;left:0;right:0;bottom:0;height:180px;background:linear-gradient(180deg,rgba(255,255,255,0),#fff 80%);border-radius:0 0 var(--r) var(--r)}
.mlt-page .mlt-loD__cols{columns:4 220px;column-gap:40px}
.mlt-page .mlt-loD__g{break-inside:avoid;margin:0 0 24px}
.mlt-page .mlt-loD__L{font-family:var(--hf);font-weight:800;font-size:28px;line-height:1;color:#C2410C;margin:0 0 8px;padding:0 0 8px;border-bottom:2px solid var(--rule)}
.mlt-page .mlt-loD__g li{position:relative;padding:4px 0 4px 16px;font-size:15px;line-height:1.45}
.mlt-page .mlt-loD__g li::before{content:"";position:absolute;left:0;top:12px;width:6px;height:6px;border-radius:50%;background:var(--tone)}
.mlt-page .mlt-loD__g a{color:var(--ink)!important;transition:color .2s var(--ease)}
.mlt-page .mlt-loD__g a:hover{color:var(--blue)!important;text-decoration:underline;text-underline-offset:3px}
.mlt-page .mlt-loD__foot{position:relative;z-index:1;display:flex;justify-content:center;margin-top:-32px}
/* E · area mosaic */
.mlt-page .mlt-loE__grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.mlt-page .mlt-loE__cell{min-width:0;display:flex}
.mlt-page .mlt-loE__tile{flex:1;position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:4px;min-height:176px;padding:24px;border:2px solid transparent;border-radius:var(--r);background:color-mix(in srgb,var(--tone) 12%,#fff);text-align:left;cursor:pointer;font:inherit;color:var(--deep);transition:border-color .2s var(--ease),transform .2s var(--ease),background-color .2s var(--ease)}
.mlt-page .mlt-loE__tile svg{flex:none;margin:0 0 16px;transition:transform .2s var(--ease)}
.mlt-page .mlt-loE__tile b{margin-top:auto;font-family:var(--hf);font-weight:800;font-size:18px;line-height:1.25;letter-spacing:-.01em}
.mlt-page .mlt-loE__tile span{font-size:14px;font-weight:600;color:var(--muted)}
.mlt-page .mlt-loE__tile:hover{transform:translateY(-3px);border-color:color-mix(in srgb,var(--tone) 50%,#fff)}
.mlt-page .mlt-loE__tile:hover svg{transform:scale(1.06)}
.mlt-page .mlt-loE__tile[aria-expanded=true]{z-index:2;background:#fff;border-color:var(--tone);transform:none}
.mlt-page .mlt-loE__tile[aria-expanded=true]::after{content:"";position:absolute;left:50%;bottom:-27px;width:16px;height:16px;background:#fff;border-left:2px solid var(--tone);border-top:2px solid var(--tone);transform:translateX(-50%) rotate(45deg)}
.mlt-page .mlt-loE__drawer{grid-column:1/-1;min-width:0;background:#fff;border:2px solid var(--tone);border-radius:var(--r);padding:24px 32px 16px;box-shadow:var(--sh)}
.mlt-page .mlt-loE__dh{display:flex;align-items:center;justify-content:space-between;gap:16px;margin:0 0 8px}
.mlt-page .mlt-loE__dh p{margin:0;font-size:15px;color:var(--muted)}
.mlt-page .mlt-loE__dh b{font-family:var(--hf);font-weight:800;font-size:21px;color:var(--deep)}
.mlt-page .mlt-loE__x{flex:none;width:44px;height:44px;border:0;border-radius:50%;padding:0;background:var(--band);color:var(--deep);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:background-color .2s var(--ease)}
.mlt-page .mlt-loE__x:hover{background:var(--band2)}
.mlt-page .mlt-loE.is-search .mlt-loE__cell,.mlt-page .mlt-loE.is-search .mlt-loE__x{display:none}
.mlt-page .mlt-loE.is-search .mlt-loE__drawer{margin-bottom:8px}
/* F · topic carousel */
.mlt-page .mlt-loF__track{display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 48px)/4);gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;overscroll-behavior-x:contain;padding:4px 4px 16px;margin:-4px -4px 0;scrollbar-width:thin}
.mlt-page .mlt-loF__track>li{min-width:0;display:flex;scroll-snap-align:start}
.mlt-page .mlt-loF__card{flex:1;display:flex;flex-direction:column;overflow:hidden;background:#fff;border:1px solid var(--edge);border-radius:var(--r);box-shadow:var(--sh);color:var(--deep)!important;transition:transform .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-loF__card:hover{transform:translateY(-3px);box-shadow:0 1px 2px rgba(7,8,44,.06),0 14px 28px color-mix(in srgb,var(--tone) 28%,transparent)}
.mlt-page .mlt-loF__top{height:96px;display:flex;align-items:flex-end;padding:12px 16px;background:radial-gradient(circle at 84% 26%,rgba(255,255,255,.24) 0 20px,transparent 21px),radial-gradient(circle at 66% 130%,rgba(255,255,255,.14) 0 60px,transparent 61px),color-mix(in srgb,var(--tone) 72%,#07082C)}
.mlt-page .mlt-loF__top small{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;line-height:1.3;color:#fff;background:rgba(7,8,44,.32);padding:4px 8px;border-radius:6px}
.mlt-page .mlt-loF__name{padding:16px 16px 0;font-family:var(--hf);font-weight:800;font-size:17px;line-height:1.3;letter-spacing:-.01em;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;min-height:calc(3.9em + 16px)}
.mlt-page .mlt-loF__go{margin-top:auto;padding:12px 16px 16px;display:inline-flex;align-items:center;gap:8px;font-size:15px;font-weight:700;color:var(--blue)}
.mlt-page .mlt-loF__go svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-loF__card:hover .mlt-loF__go svg{transform:translateX(4px)}
.mlt-page .mlt-loF__nav{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:16px}
.mlt-page .mlt-loF__count{margin:0;font-weight:600;color:var(--deep)}
.mlt-page .mlt-loF__arrows{display:flex;gap:12px}
.mlt-page .mlt-promo{position:relative;overflow:hidden;margin-top:48px;border-radius:var(--r);background:var(--deep);color:#fff;display:flex;align-items:center;gap:32px;padding:32px 48px;min-height:176px}
.mlt-page .mlt-promo__star{flex:none}
.mlt-page .mlt-promo__txt{position:relative;z-index:1;min-width:0;border-left:2px solid rgba(255,255,255,.7);padding-left:32px}
.mlt-page .mlt-promo__h{font-family:var(--hf);font-weight:800;font-size:clamp(28px,2.6cqi,36px);line-height:1.1;letter-spacing:-.02em;color:#fff;margin:0 0 8px;text-wrap:balance}
.mlt-page .mlt-promo__p{font-size:17px;color:#DCE6F5;margin:0}
.mlt-page .mlt-wave{position:absolute;right:0;bottom:0;width:42%;height:62%;z-index:0}
/* help: on the page colour (between the aqua and the navy panels) */
.mlt-page .mlt-help{padding:48px 0}
.mlt-page .mlt-btn--white{background:#fff;color:var(--deep)!important}
.mlt-page .mlt-btn--white:hover{background:var(--sky);transform:translateY(-2px)}
/* A · split panel */
.mlt-page .mlt-hA{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.6fr);overflow:hidden}
.mlt-page .mlt-hA__lead{position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:flex-start;background:var(--deep);color:#DCE6F5;padding:40px 40px 104px}
.mlt-page .mlt-hA__lead>*:not(.mlt-wave){position:relative;z-index:1}
.mlt-page .mlt-hA__lead h3{color:#fff;font-size:clamp(28px,2.6cqi,34px)!important;line-height:1.15;margin:0 0 12px}
.mlt-page .mlt-hA__lead p:not(.mlt-eyebrow){font-size:17px;margin:0 0 24px;max-width:40ch}
.mlt-page .mlt-hA__rows{display:flex;flex-direction:column}
.mlt-page .mlt-hA__rows li{flex:1;display:flex}
.mlt-page .mlt-hA__rows li+li{border-top:1px solid var(--rule)}
.mlt-page .mlt-hA__row{flex:1;display:grid;grid-template-columns:64px minmax(0,1fr) 24px;align-items:center;gap:24px;padding:24px 32px;color:var(--ink)!important;transition:background-color .2s var(--ease)}
.mlt-page .mlt-hA__row:hover{background:color-mix(in srgb,var(--tone) 6%,#fff)}
.mlt-page .mlt-hA__row:focus-visible{outline-offset:-3px}
.mlt-page .mlt-hA__ic{width:64px;height:64px;border-radius:16px;background:color-mix(in srgb,var(--tone) 12%,#fff);display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-hA__t b{display:block;font-family:var(--hf);font-weight:800;font-size:20px;line-height:1.25;color:var(--deep);margin:0 0 4px}
.mlt-page .mlt-hA__t span{display:block;font-size:16px;line-height:1.5}
.mlt-page .mlt-hA__go{color:var(--navy);transition:transform .2s var(--ease)}
.mlt-page .mlt-hA__row:hover .mlt-hA__go{transform:translateX(4px)}
/* B · tinted-top cards */
.mlt-page .mlt-hB{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.mlt-page .mlt-hB li{min-width:0;display:flex}
.mlt-page .mlt-hB__card{flex:1;display:flex;flex-direction:column;overflow:hidden;color:var(--ink)!important}
.mlt-page .mlt-hB__top{height:136px;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 130%,color-mix(in srgb,var(--tone) 22%,#fff) 0 44%,transparent 45%),color-mix(in srgb,var(--tone) 10%,#fff)}
.mlt-page .mlt-hB__top svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-hB__card:hover .mlt-hB__top svg{transform:scale(1.06)}
.mlt-page .mlt-hB__t{flex:1;display:flex;flex-direction:column;padding:24px}
.mlt-page .mlt-hB__t b{font-family:var(--hf);font-weight:800;font-size:20px;line-height:1.25;color:var(--deep);margin:0 0 8px}
.mlt-page .mlt-hB__t>span:not(.mlt-hB__go){font-size:16px;line-height:1.55}
.mlt-page .mlt-hB__go{margin-top:auto;padding-top:16px;display:inline-flex;align-items:center;gap:8px;font-weight:700;color:color-mix(in srgb,var(--tone) 72%,#000)}
.mlt-page .mlt-hB__go svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-hB__card:hover .mlt-hB__go svg{transform:translateX(4px)}
/* C · colour cards */
.mlt-page .mlt-hC{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.mlt-page .mlt-hC li{min-width:0;display:flex}
.mlt-page .mlt-hC__card{flex:1;position:relative;overflow:hidden;display:flex;flex-direction:column;gap:8px;min-height:288px;padding:32px;border-radius:var(--r);background:var(--c);color:#fff!important;transition:transform .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-hC__card:hover{transform:translateY(-3px);box-shadow:0 16px 32px -8px color-mix(in srgb,var(--c) 45%,transparent)}
.mlt-page .mlt-hC__art{position:absolute;right:-20px;bottom:-20px;width:160px;height:160px;opacity:.16}
.mlt-page .mlt-hC__ic{width:56px;height:56px;border-radius:16px;background:rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center;margin:0 0 16px}
.mlt-page .mlt-hC__card>b{font-family:var(--hf);font-weight:800;font-size:22px;line-height:1.2;color:#fff;position:relative}
.mlt-page .mlt-hC__card>span:not([class]){font-size:16px;line-height:1.55;color:rgba(255,255,255,.94);position:relative;max-width:34ch}
.mlt-page .mlt-hC__go{position:relative;margin-top:auto;padding-top:16px;display:inline-flex;align-items:center;gap:8px;font-weight:700;color:#fff}
.mlt-page .mlt-hC__go svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-hC__card:hover .mlt-hC__go svg{transform:translateX(4px)}
.mlt-page .mlt-hC__card:focus-visible{outline-color:var(--deep)}
/* facts on the navy panel: A · big figures */
.mlt-page .mlt-fA__figs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:32px}
.mlt-page .mlt-fA__figs li{min-width:0;position:relative;padding-top:20px}
.mlt-page .mlt-fA__figs li::before{content:"";position:absolute;top:0;left:0;width:56px;height:4px;border-radius:2px;background:var(--tone)}
.mlt-page .mlt-fA__figs b{display:block;font-family:var(--hf);font-weight:800;font-size:clamp(40px,4.2cqi,60px);line-height:1;letter-spacing:-.03em;color:#fff;white-space:nowrap}
.mlt-page .mlt-fA__figs span{display:block;margin-top:8px;font-size:17px;line-height:1.4;color:#C9D6EA}
.mlt-page .mlt-fA__phr{display:flex;flex-wrap:wrap;gap:12px 40px;margin:40px 0 0;padding:24px 0 0;border-top:1px solid rgba(255,255,255,.14)}
.mlt-page .mlt-fA__phr li,.mlt-page .mlt-fB__phr li{display:flex;align-items:center;gap:12px;font-size:16px;font-weight:600;color:#fff}
.mlt-page .mlt-fA__phr svg,.mlt-page .mlt-fB__phr svg{flex:none;color:var(--sky)}
/* B · heading and tiles */
.mlt-page .mlt-fB{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.3fr);gap:48px;align-items:center}
.mlt-page .mlt-fB h3{color:#fff;font-size:clamp(28px,2.6cqi,36px)!important;line-height:1.15;margin:0 0 24px}
.mlt-page .mlt-fB__phr li{padding:12px 0;border-top:1px solid rgba(255,255,255,.12)}
.mlt-page .mlt-fB__tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.mlt-page .mlt-fB__tiles li{min-width:0;display:flex;flex-direction:column;gap:4px;padding:24px;border-radius:var(--r);background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12)}
.mlt-page .mlt-fB__ic{width:48px;height:48px;border-radius:12px;background:var(--tone);display:flex;align-items:center;justify-content:center;margin:0 0 12px}
.mlt-page .mlt-fB__tiles b{font-family:var(--hf);font-weight:800;font-size:40px;line-height:1.05;letter-spacing:-.02em;color:#fff;white-space:nowrap}
.mlt-page .mlt-fB__tiles li>span:last-child{font-size:16px;line-height:1.4;color:#C9D6EA}
/* C · one sentence */
.mlt-page .mlt-fC{text-align:center}
.mlt-page .mlt-fC__line{font-family:var(--hf);font-weight:800;font-size:clamp(26px,3cqi,42px);line-height:1.3;letter-spacing:-.02em;color:#fff;max-width:30ch;margin:0 auto 32px;text-wrap:balance}
.mlt-page .mlt-fC__line b{color:var(--sky);white-space:nowrap}
.mlt-page .mlt-fC__pills{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.mlt-page .mlt-fC__pills li{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:8px 18px;border:1px solid rgba(255,255,255,.28);border-radius:999px;font-size:16px;font-weight:600;color:#fff}
.mlt-page .mlt-fC__pills svg{flex:none}
/* help D · open columns, the button centred under a rule */
.mlt-page .mlt-hD__cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.mlt-page .mlt-hD__cols>li{min-width:0;display:flex;padding:0 24px;border-left:1px solid var(--rule)}
.mlt-page .mlt-hD__cols>li:first-child{border-left:0}
.mlt-page .mlt-hD__item{flex:1;display:flex;flex-direction:column;align-items:center;gap:8px;padding:16px;border-radius:var(--r);text-align:center;color:var(--ink)!important;transition:background-color .2s var(--ease)}
.mlt-page a.mlt-hD__item:hover{background:color-mix(in srgb,var(--tone) 6%,#fff)}
.mlt-page .mlt-hD__ic{width:88px;height:88px;border-radius:50%;background:color-mix(in srgb,var(--tone) 12%,#fff);box-shadow:0 0 0 8px color-mix(in srgb,var(--tone) 5%,#fff);display:flex;align-items:center;justify-content:center;margin:0 0 16px}
.mlt-page .mlt-hD__item b{font-family:var(--hf);font-weight:800;font-size:21px;line-height:1.25;color:var(--deep);text-wrap:balance}
.mlt-page .mlt-hD__p,.mlt-page .mlt-hE__p{font-size:16px;line-height:1.55}
.mlt-page .mlt-hD__p{max-width:32ch}
.mlt-page .mlt-hD__go,.mlt-page .mlt-hE__go{display:inline-flex;align-items:center;gap:8px;padding-top:8px;font-weight:700;color:color-mix(in srgb,var(--tone) 72%,#000)}
.mlt-page .mlt-hD__go svg,.mlt-page .mlt-hE__go svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-hD__item:hover .mlt-hD__go svg,.mlt-page .mlt-hE__item:hover .mlt-hE__go svg{transform:translateX(4px)}
.mlt-page .mlt-hD__foot{display:flex;justify-content:center;margin-top:24px;padding-top:32px;border-top:1px solid var(--rule)}
/* help E · one card in three parts, the button on its bottom edge */
.mlt-page .mlt-hE{display:flex;flex-direction:column;align-items:center}
.mlt-page .mlt-hE__card{align-self:stretch;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));padding:24px 16px 56px}
.mlt-page .mlt-hE__card>li{min-width:0;display:flex;padding:0 8px;border-left:1px dashed #C9D3E0}
.mlt-page .mlt-hE__card>li:first-child{border-left:0}
.mlt-page .mlt-hE__item{flex:1;display:grid;grid-template-columns:56px minmax(0,1fr);column-gap:16px;align-content:start;padding:16px;border-radius:12px;color:var(--ink)!important;transition:background-color .2s var(--ease)}
.mlt-page a.mlt-hE__item:hover{background:color-mix(in srgb,var(--tone) 6%,#fff)}
.mlt-page .mlt-hE__ic{grid-row:1/span 3;width:56px;height:56px;border-radius:16px;background:color-mix(in srgb,var(--tone) 12%,#fff);display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-hE__ic svg{width:34px;height:34px}
.mlt-page .mlt-hE__item b{font-family:var(--hf);font-weight:800;font-size:19px;line-height:1.25;color:var(--deep);margin:0 0 6px}
.mlt-page .mlt-hE__go{grid-column:2;justify-self:start}
.mlt-page .mlt-hE__btn{position:relative;z-index:1;margin-top:-26px;padding:0 16px}
.mlt-page .mlt-hE__btn .mlt-btn{box-shadow:0 0 0 8px var(--bg),0 12px 24px -10px rgba(2,39,84,.8)}
/* facts D · bento tiles */
.mlt-page .mlt-fD{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.mlt-page .mlt-fD>li{min-width:0;display:flex;flex-direction:column;gap:4px;padding:24px;border-radius:var(--r);background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12)}
.mlt-page .mlt-fD>li.mlt-fD__big{position:relative;overflow:hidden;grid-column:span 2;grid-row:span 2;justify-content:flex-end;min-height:320px;padding:32px;border:0;background:radial-gradient(circle at 90% 110%,rgba(77,227,223,.35) 0 120px,transparent 121px),linear-gradient(135deg,#0A3A73 0%,#0B5E8E 55%,#00A3AE 100%)}
.mlt-page .mlt-fD__ic{position:absolute;top:24px;right:24px;width:96px;height:96px;border-radius:24px;background:rgba(255,255,255,.12);display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-fD__big b{font-family:var(--hf);font-weight:800;font-size:clamp(64px,7cqi,104px);line-height:.95;letter-spacing:-.04em;color:#fff}
.mlt-page .mlt-fD__big>span:last-child{margin-top:8px;max-width:24ch;font-size:19px;line-height:1.4;color:#E3F1FA}
.mlt-page .mlt-fD__dot{width:44px;height:44px;border-radius:12px;background:var(--tone);display:flex;align-items:center;justify-content:center;margin:0 0 12px}
.mlt-page .mlt-fD>li:not(.mlt-fD__big) b{font-family:var(--hf);font-weight:800;font-size:40px;line-height:1.05;letter-spacing:-.02em;color:#fff;white-space:nowrap}
.mlt-page .mlt-fD>li:not(.mlt-fD__big)>span:last-child{font-size:16px;line-height:1.4;color:#C9D6EA}
.mlt-page .mlt-fD>li.mlt-fD__phr{justify-content:center}
.mlt-page .mlt-fD__list li{display:flex;align-items:flex-start;gap:8px;padding:6px 0;font-size:15px;line-height:1.4;font-weight:600;color:#fff}
.mlt-page .mlt-fD__list svg{flex:none;color:var(--sky)}
/* facts E · white cards, an icon disc over each top edge */
.mlt-page .mlt-fE__cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;padding-top:28px}
.mlt-page .mlt-fE__cards>li{position:relative;min-width:0;display:flex;flex-direction:column;align-items:center;text-align:center;padding:44px 16px 24px;border-radius:var(--r);background:#fff;box-shadow:0 16px 32px -16px rgba(0,0,0,.5)}
.mlt-page .mlt-fE__ic{position:absolute;top:-28px;left:50%;transform:translateX(-50%);width:56px;height:56px;border-radius:50%;background:var(--tone);box-shadow:0 0 0 6px rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-fE__cards b{font-family:var(--hf);font-weight:800;font-size:clamp(34px,3.4cqi,44px);line-height:1.05;letter-spacing:-.02em;color:var(--deep);white-space:nowrap}
.mlt-page .mlt-fE__cards>li>span:last-child{margin-top:4px;font-size:16px;line-height:1.4;color:var(--muted)}
.mlt-page .mlt-fE__phr{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 0;margin:32px 0 0}
.mlt-page .mlt-fE__phr li{display:flex;align-items:center;font-size:16px;font-weight:600;color:#fff}
.mlt-page .mlt-fE__phr li+li::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--sky);margin:0 20px}
/* facts F · outlined figures */
.mlt-page .mlt-fF{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:48px;align-items:center}
.mlt-page .mlt-fF__figs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}
.mlt-page .mlt-fF__figs li{min-width:0;display:flex;flex-direction:column;gap:4px;padding:24px 24px 24px 0}
.mlt-page .mlt-fF__figs li:nth-child(even){padding-left:32px;border-left:1px solid rgba(255,255,255,.14)}
.mlt-page .mlt-fF__figs li:nth-child(n+3){border-top:1px solid rgba(255,255,255,.14)}
.mlt-page .mlt-fF__figs b{font-family:var(--hf);font-weight:800;font-size:clamp(56px,5.6cqi,80px);line-height:1;letter-spacing:-.03em;color:transparent;-webkit-text-stroke:2px var(--sky);white-space:nowrap}
.mlt-page .mlt-fF__figs span{font-size:17px;line-height:1.4;color:#C9D6EA}
.mlt-page .mlt-fF__card{padding:32px;border-radius:var(--r);border:1px solid rgba(77,227,223,.45);background:rgba(77,227,223,.06)}
.mlt-page .mlt-fF__h{margin:0 0 8px;font-family:var(--hf);font-weight:800;font-size:22px;color:#fff}
.mlt-page .mlt-fF__list li{display:flex;align-items:center;gap:12px;padding:10px 0;font-size:16px;font-weight:600;color:#fff}
.mlt-page .mlt-fF__list li+li{border-top:1px solid rgba(255,255,255,.12)}
.mlt-page .mlt-fF__list svg{flex:none;color:var(--sky)}
/* get in touch (badges: icon above the title, so one wrapped title never drops its line below the others: U14) */
.mlt-page .mlt-enquire{padding:32px 0 48px}
.mlt-page .mlt-enq__grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:24px;align-items:stretch}
.mlt-page .mlt-ecard{min-width:0;padding:32px}
.mlt-page .mlt-h2--xl{font-size:clamp(38px,3.6cqi,50px)!important;line-height:1.1;margin:0 0 24px}
.mlt-page .mlt-badges{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin:0 0 32px}
.mlt-page .mlt-badges li{min-width:0;display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:0 16px;border-left:1px solid var(--rule);font-size:14px;line-height:1.45;color:var(--muted)}
.mlt-page .mlt-badges li:first-child{border-left:0;padding-left:0}
.mlt-page .mlt-badges li svg{flex:none}
.mlt-page .mlt-badges b{display:block;color:var(--deep);font-size:16px;line-height:1.3;margin-bottom:4px}
.mlt-page .mlt-note{font-size:14px;color:var(--muted);text-align:center;margin:16px auto 0;max-width:52ch}
.mlt-page .mlt-hpanel{min-width:0;position:relative;overflow:hidden;display:flex;flex-direction:column;background:linear-gradient(180deg,var(--band2) 0%,var(--aqua) 100%);border-color:#CDEBF2;padding:32px 32px 0}
.mlt-page .mlt-hpanel h3{font-size:clamp(32px,2.9cqi,40px)!important;line-height:1.1;margin:0 0 16px}
.mlt-page .mlt-hpanel>p{font-size:17px;margin:0 0 24px;max-width:46ch}
.mlt-page .mlt-contact li{display:flex;align-items:center;gap:16px;margin:0 0 12px}
.mlt-page .mlt-disc{flex:none;width:44px;height:44px;border-radius:50%;background:#1F9D55;display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-contact a{font-weight:700;font-size:19px;color:var(--deep)!important;overflow-wrap:anywhere;transition:color .2s var(--ease)}
.mlt-page .mlt-contact a:hover{color:var(--blue)!important}
.mlt-page .mlt-bars{display:block;width:min(260px,70%);height:auto;margin:8px 0 0 auto}
.mlt-page .mlt-brand{display:flex;align-items:center;gap:24px;border-top:1px solid #B9DDE8;margin-top:16px;padding:16px 0 24px}
.mlt-page .mlt-mark{display:flex;align-items:center;gap:12px;padding-right:24px;border-right:1px solid #B9DDE8}
.mlt-page .mlt-mark img{width:48px;height:48px;border-radius:50%;object-fit:cover;flex:none}
.mlt-page .mlt-mark>span{display:flex;flex-direction:column}
.mlt-page .mlt-mark b{font-family:var(--hf);font-size:20px;font-weight:800;line-height:1.05;letter-spacing:-.02em;color:var(--deep)}
.mlt-page .mlt-brand em{font-size:16px;line-height:1.4;color:var(--deep)}
.mlt-page .mlt-hpanel__img{margin:auto -32px 0!important;width:calc(100% + 64px);aspect-ratio:4/1}   /* !important: the theme zeroes figure margins in the shortcode widget */
/* the form (Forminator, our fields: shared/rules/forms.md) in the mock-up's look; controls 50px, text 16px (C14).
   The size container is the form box, not the card: a named container on the card also answers the page's unnamed
   @container rules */
.mlt-page .mlt-form{container:mltf/inline-size}
.mlt-page .mlt-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.mlt-page .mlt-form .forminator-ui .forminator-row{margin-bottom:16px!important}
.mlt-page .mlt-form .forminator-ui .forminator-label{display:block!important;font-size:15px!important;font-weight:700!important;line-height:1.4!important;color:var(--deep)!important;margin:0 0 8px!important;font-family:var(--bf)!important}
.mlt-page .mlt-form .forminator-ui .forminator-required{color:#D92D20!important}
.mlt-page .mlt-form .forminator-ui input.forminator-input,.mlt-page .mlt-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:50px!important;border:1px solid #C3CCDA!important;border-radius:var(--rc)!important;background:#fff!important;padding:2px 16px 0!important;font-size:16px!important;color:var(--ink)!important;font-family:var(--bf)!important;box-shadow:none!important;transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:144px!important;padding:12px 16px!important}
.mlt-page .mlt-form .forminator-ui input.forminator-input:focus,.mlt-page .mlt-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--blue)!important;box-shadow:0 0 0 3px rgba(21,84,201,.15)!important;outline:0!important}
.mlt-page .mlt-form .forminator-ui .iti{display:block!important;width:100%!important}
.mlt-page .mlt-form .forminator-ui .iti input[type=text],.mlt-page .mlt-form .forminator-ui .iti input[type=tel]{padding-left:92px!important;padding-top:0!important}
.mlt-page .mlt-form .forminator-ui .iti .iti__selected-dial-code{font-family:var(--bf)!important;font-size:16px!important;color:var(--ink)!important}
.mlt-page .mlt-form .forminator-ui .iti.mlt-dialx .iti__selected-dial-code{color:transparent!important}
.mlt-page .mlt-form .forminator-ui .iti input.mlt-dial{position:absolute!important;top:0!important;bottom:auto!important;height:100%!important;min-height:0!important;margin:0!important;border:1px solid transparent!important;border-left:0!important;border-right:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;outline:0!important;color:var(--ink)!important;pointer-events:none!important;z-index:1!important}
.mlt-page .mlt-form .forminator-ui .forminator-checkbox-box{border-color:var(--navy)!important}
.mlt-page .mlt-form .forminator-ui .forminator-error-message{font-size:14px!important;margin-top:4px!important}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:52px!important;background:var(--navy)!important;color:#fff!important;border:0!important;border-radius:var(--rc)!important;font-size:17px!important;font-weight:700!important;font-family:var(--bf)!important;white-space:nowrap;box-shadow:0 8px 20px -12px rgba(2,39,84,.8);transition:background-color .2s var(--ease),transform .2s var(--ease)}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit:hover{background:var(--deep)!important}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit:active{transform:translateY(1px)}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit:focus-visible{outline:2px solid var(--blue)!important;outline-offset:2px}
.mlt-page .mlt-form .forminator-module-edit-link{display:none!important}
.mlt-page .mlt-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.mlt-page .mlt-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container mltf (max-width:303px){.mlt-page .mlt-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:243px!important;height:63px!important}}
/* tablets */
@container (max-width:1100px){
 .mlt-page .mlt-tlist{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-loF__track{grid-auto-columns:calc((100% - 32px)/3)}
 .mlt-page .mlt-fD{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-fD>li.mlt-fD__big{grid-row:auto;min-height:280px}
 .mlt-page .mlt-fE__cards{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:48px}
 .mlt-page .mlt-fF{grid-template-columns:minmax(0,1fr);gap:32px}
 .mlt-page .mlt-strip{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:8px}
 .mlt-page .mlt-hero__grid{grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr)}
 .mlt-page .mlt-hero__img{width:42%}
 .mlt-page .mlt-btn{padding:12px 16px;font-size:16px}
 .mlt-page .mlt-btns{gap:12px}
 .mlt-page .mlt-fA__figs{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-fB{grid-template-columns:minmax(0,1fr);gap:32px}
}
@container (max-width:960px){
 .mlt-page .mlt-loE__grid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-loF__track{grid-auto-columns:calc((100% - 16px)/2)}
 .mlt-page .mlt-hD__cols{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-hD__cols>li{padding:8px 0;border-left:0;border-top:1px solid var(--rule)}
 .mlt-page .mlt-hD__cols>li:first-child{border-top:0}
 .mlt-page .mlt-hE__card{grid-template-columns:minmax(0,1fr);padding:16px 8px 48px}
 .mlt-page .mlt-hE__card>li{padding:0;border-left:0;border-top:1px dashed #C9D3E0}
 .mlt-page .mlt-hE__card>li:first-child{border-top:0}
 .mlt-page .mlt-enq__grid{grid-template-columns:1fr}
 .mlt-page .mlt-hA{grid-template-columns:1fr}
 .mlt-page .mlt-hA__lead{padding:32px 32px 88px}
 .mlt-page .mlt-hB,.mlt-page .mlt-hC{grid-template-columns:1fr;gap:16px}
 .mlt-page .mlt-hB__card{flex-direction:row}
 .mlt-page .mlt-hB__top{flex:none;width:144px;height:auto}
 .mlt-page .mlt-hC__card{min-height:0}
}
/* phones (photos hidden ≤767px: D11) */
@container (max-width:767px){
 .mlt-page .mlt-loD__abc{flex-wrap:nowrap;overflow-x:auto;padding:0 0 8px;scrollbar-width:thin}
 .mlt-page .mlt-loD__body{padding:24px 16px 8px}
 .mlt-page .mlt-loD__body.is-clamped{max-height:560px}
 .mlt-page .mlt-tlist{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-loE__tile{min-height:144px;padding:16px}
 .mlt-page .mlt-loE__tile svg{width:40px;height:40px;margin-bottom:12px}
 .mlt-page .mlt-loE__drawer{padding:16px}
 .mlt-page .mlt-chips{flex-wrap:nowrap;overflow-x:auto;padding:0 0 8px;margin-bottom:16px;scrollbar-width:thin}
 .mlt-page .mlt-loF__track{grid-auto-columns:82%}
 .mlt-page .mlt-hD__ic{width:72px;height:72px}
 .mlt-page .mlt-fD>li{padding:16px}
 .mlt-page .mlt-fD>li.mlt-fD__big{padding:24px;min-height:240px}
 .mlt-page .mlt-fD__ic{top:16px;right:16px;width:72px;height:72px}
 .mlt-page .mlt-fD__ic svg{width:44px;height:44px}
 .mlt-page .mlt-fD>li.mlt-fD__phr{grid-column:1/-1}
 .mlt-page .mlt-fD>li:not(.mlt-fD__big) b{font-size:32px}
 .mlt-page .mlt-fE__cards{gap:16px;row-gap:44px}
 .mlt-page .mlt-fE__cards>li{padding:40px 12px 16px}
 .mlt-page .mlt-fE__phr{flex-direction:column;align-items:center;gap:8px}
 .mlt-page .mlt-fE__phr li+li::before{display:none}
 .mlt-page .mlt-fF__figs li{padding:16px 16px 16px 0}
 .mlt-page .mlt-fF__figs li:nth-child(even){padding-left:16px}
 .mlt-page .mlt-fF__card{padding:24px}
 .mlt-page .mlt-section{padding:16px 0}
 .mlt-page .mlt-hero{padding:32px 0}
 .mlt-page .mlt-panel{margin:8px;border-radius:22px;padding:32px 0}
 .mlt-page .mlt-help{padding:32px 0}
 .mlt-page .mlt-enquire{padding:24px 0 32px}
 .mlt-page .mlt-opt{margin-top:32px}
 .mlt-page .mlt-hero__grid{grid-template-columns:1fr}
 .mlt-page .mlt-hero__copy{padding-right:0}
 .mlt-page .mlt-hero__img,.mlt-page .mlt-hpanel__img{display:none}
 .mlt-page .mlt-strip{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-atile{min-height:80px}
 .mlt-page .mlt-promo{flex-direction:column;align-items:flex-start;gap:16px;padding:24px 24px 64px}
 .mlt-page .mlt-promo__star{width:56px;height:56px}
 .mlt-page .mlt-promo__txt{border-left:0;padding-left:0}
 .mlt-page .mlt-wave{width:70%;height:40%}
 .mlt-page .mlt-hA__lead{padding:24px 24px 80px}
 .mlt-page .mlt-hA__row{grid-template-columns:48px minmax(0,1fr) 20px;gap:16px;padding:16px}
 .mlt-page .mlt-hA__ic{width:48px;height:48px}
 .mlt-page .mlt-hB__card{flex-direction:column}
 .mlt-page .mlt-hB__top{width:auto;height:112px}
 .mlt-page .mlt-hB__t{padding:16px}
 .mlt-page .mlt-hC__card{padding:24px}
 .mlt-page .mlt-fA__figs{gap:24px}
 .mlt-page .mlt-fA__phr{flex-direction:column;gap:12px;margin-top:32px}
 .mlt-page .mlt-fB__tiles{gap:12px}
 .mlt-page .mlt-fB__tiles li{padding:16px}
 .mlt-page .mlt-fB__tiles b{font-size:32px}
 .mlt-page .mlt-hpanel{padding:24px 24px 8px}
 .mlt-page .mlt-ecard{padding:24px 16px}
 .mlt-page .mlt-badges{grid-template-columns:1fr;gap:16px;margin-bottom:24px}
 .mlt-page .mlt-badges li{flex-direction:row;gap:12px;border-left:0;padding:0}
 .mlt-page .mlt-btns .mlt-btn{flex:1 1 200px}
}
@container (max-width:420px){
 .mlt-page .mlt-loE__tile{padding:12px}
 .mlt-page .mlt-loE__tile b{font-size:16px}
 .mlt-page .mlt-loF__nav{flex-direction:column;align-items:flex-start}
 .mlt-page .mlt-fD{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-fD__big b{font-size:64px}
 .mlt-page .mlt-fE__cards{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-fF__figs b{font-size:44px}
 .mlt-page .mlt-fF__figs li:nth-child(even){padding-left:12px}
 .mlt-page .mlt-strip__box{padding:8px}
 .mlt-page .mlt-atile{font-size:14px;padding:8px 4px;gap:4px}
 .mlt-page .mlt-hpanel{padding-left:16px;padding-right:16px}
 .mlt-page .mlt-promo{padding-left:16px;padding-right:16px}
 .mlt-page .mlt-brand{flex-direction:column;align-items:flex-start;gap:12px}
 .mlt-page .mlt-mark{border-right:0;padding-right:0}
 .mlt-page .mlt-fA__figs b{font-size:36px}
 .mlt-page .mlt-fA__figs span{font-size:15px}
 .mlt-page .mlt-fB__tiles{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-hA__lead{padding-left:16px;padding-right:16px}
 .mlt-page .mlt-hA__lead .mlt-btn{font-size:15px;padding:12px 14px}
 .mlt-page .mlt-hA__lead .mlt-btn svg{display:none}   /* the label keeps one line at 320 (C7) */
}
@media (prefers-reduced-motion:reduce){.mlt-page *{scroll-behavior:auto!important}}
"""

JS = r"""<script>
(function(){
if(window.mltInit)return;window.mltInit=1;
var root=document.querySelector('.mlt-page');if(!root)return;
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(t){var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+12;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:still?'auto':'smooth'});}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.mlt-page a[href^="#mlt-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();go(t);});
/* the library (Tweaks 1: three options, the user picks one). Each option is self-contained (no ids: lint); the hero
   search and the area strip set every option at once, then scroll to the library */
var top=document.getElementById('mlt-topics'),hq=document.getElementById('mlt-hq'),los=[];
function norm(s){return (s||'').toLowerCase().replace(/[’]/g,"'").replace(/&/g,'and').replace(/\s+/g,' ').trim();}
function each(o,sel,f){[].forEach.call(o.querySelectorAll(sel),f);}
function match(li,t){var ok=!t||norm(li.getAttribute('data-s')).indexOf(t)!==-1;li.hidden=!ok;return ok;}
/* D · A–Z index: a letter (or the search, or an area from the strip) shows only its talks; else the index is clamped
   until "Show the full index" */
each(root,'.mlt-loD',function(o){var q=o.querySelector('input[type=search]'),empty=o.querySelector('.mlt-empty'),body=o.querySelector('.mlt-loD__body'),
 foot=o.querySelector('.mlt-loD__foot'),stat=o.querySelector('.mlt-loD__stat'),L='',area='',aname='',full=false;
 function apply(){var t=norm(q.value),total=0;
  each(o,'.mlt-loD__g',function(g){var n=0,lok=!L||g.getAttribute('data-l')===L;each(g,'li',function(li){var ok=lok&&(!area||li.getAttribute('data-area')===area)&&(!t||norm(li.getAttribute('data-s')).indexOf(t)!==-1);li.hidden=!ok;if(ok)n++;});g.hidden=!n;total+=n;});
  each(o,'.mlt-loD__l',function(b){b.setAttribute('aria-pressed',L&&b.getAttribute('data-l')===L?'true':'false');});
  var f=!!(t||L||area);body.classList.toggle('is-clamped',!f&&!full);foot.hidden=f||full;empty.hidden=total>0;body.hidden=!total;stat.hidden=!f||!total;
  if(f&&total)stat.firstChild.textContent='Showing '+total+(total===1?' topic':' topics')+(L?' under '+L:'')+(area?' in '+aname:'')+(t?' for “'+q.value.trim()+'”':'')+'.';}
 each(o,'.mlt-loD__l',function(b){b.addEventListener('click',function(){var l=b.getAttribute('data-l');L=L===l?'':l;q.value='';area='';apply();});});
 o.querySelector('.mlt-loD__more').addEventListener('click',function(){full=true;apply();});
 q.addEventListener('input',function(){L='';area='';apply();});
 each(o,'.mlt-reset',function(b){b.addEventListener('click',function(){q.value='';L='';area='';apply();});});
 los.push(function(t,a){q.value=t||'';L='';area=a||'';var s=a&&root.querySelector('.mlt-atile[data-area="'+a+'"] span');aname=s?s.textContent:'';apply();});apply();});
/* E · area mosaic: a tile opens its drawer under the tile's row (one at a time); a search hides the tiles and shows
   every drawer with a match */
each(root,'.mlt-loE',function(o){var q=o.querySelector('input[type=search]'),empty=o.querySelector('.mlt-empty'),grid=o.querySelector('.mlt-loE__grid'),
 cells=[].slice.call(o.querySelectorAll('.mlt-loE__cell')),drawers=[].slice.call(o.querySelectorAll('.mlt-loE__drawer')),cur='';
 function place(){var d=cur&&o.querySelector('.mlt-loE__drawer[data-area="'+cur+'"]');if(!d||norm(q.value))return;var c=o.querySelector('.mlt-loE__tile[data-area="'+cur+'"]').parentNode,top=c.offsetTop,last=c;
  cells.forEach(function(x){if(x.offsetTop===top)last=x;});last.parentNode.insertBefore(d,last.nextSibling);}
 function show(a){cur=a;drawers.forEach(function(d){d.hidden=d.getAttribute('data-area')!==a;});
  each(o,'.mlt-loE__tile',function(b){b.setAttribute('aria-expanded',b.getAttribute('data-area')===a?'true':'false');});place();}
 function apply(){var t=norm(q.value),total=0;o.classList.toggle('is-search',!!t);
  drawers.forEach(function(d){var n=0;each(d,'li',function(li){if(match(li,t))n++;});total+=n;if(t){grid.appendChild(d);d.hidden=!n;}});
  if(!t)show(cur);empty.hidden=!t||total>0;}
 each(o,'.mlt-loE__tile',function(b){b.addEventListener('click',function(){var a=b.getAttribute('data-area');show(cur===a?'':a);});});
 each(o,'.mlt-loE__x',function(b){b.addEventListener('click',function(){var a=cur;show('');var tl=o.querySelector('.mlt-loE__tile[data-area="'+a+'"]');if(tl)tl.focus();});});
 q.addEventListener('input',apply);each(o,'.mlt-reset',function(b){b.addEventListener('click',function(){q.value='';apply();});});
 window.addEventListener('resize',place);
 los.push(function(t,a){q.value=t||'';if(a)cur=a;apply();});apply();});
/* F · topic carousel: chips (All + each area), a search goes back to All; arrows move a screenful, "n–m of N" */
each(root,'.mlt-loF',function(o){var q=o.querySelector('input[type=search]'),empty=o.querySelector('.mlt-empty'),track=o.querySelector('.mlt-loF__track'),
 items=[].slice.call(track.children),count=o.querySelector('.mlt-loF__count'),nav=o.querySelector('.mlt-loF__nav'),prev=o.querySelector('[data-go="-1"]'),
 next=o.querySelector('[data-go="1"]'),area='all',list=items;
 function step(){var w=list[0];return w?w.getBoundingClientRect().width+16:1;}
 function vis(){return Math.max(1,Math.round((track.clientWidth+16)/step()));}
 function pos(at){var i=at==null?Math.round(track.scrollLeft/step()):at,v=vis(),last=Math.max(0,list.length-v);
  count.textContent=list.length?(Math.min(i+1,list.length)+'–'+Math.min(i+v,list.length)+' of '+list.length+(list.length===1?' topic':' topics')):'';
  prev.disabled=i<=0;next.disabled=i>=last;}
 function apply(){var t=norm(q.value);list=items.filter(function(li){var ok=(area==='all'||li.getAttribute('data-area')===area)&&(!t||norm(li.getAttribute('data-s')).indexOf(t)!==-1);li.hidden=!ok;return ok;});
  each(o,'.mlt-chip',function(b){b.setAttribute('aria-pressed',b.getAttribute('data-area')===area?'true':'false');});
  track.scrollTo({left:0,behavior:'instant'});empty.hidden=list.length>0;nav.hidden=!list.length;track.hidden=!list.length;pos(0);}
 each(o,'.mlt-chip',function(b){b.addEventListener('click',function(){area=b.getAttribute('data-area');q.value='';apply();});});
 q.addEventListener('input',function(){area='all';apply();});
 [prev,next].forEach(function(b){b.addEventListener('click',function(){var s=step(),v=vis(),i=Math.round(track.scrollLeft/s),n=Math.max(0,Math.min(list.length-v,i+(+b.getAttribute('data-go'))*v));
  track.scrollTo({left:n*s,behavior:still?'auto':'smooth'});pos(n);});});
 var tm;track.addEventListener('scroll',function(){clearTimeout(tm);tm=setTimeout(function(){pos();},150);});window.addEventListener('resize',function(){pos();});
 each(o,'.mlt-reset',function(b){b.addEventListener('click',function(){q.value='';area='all';apply();});});
 los.push(function(t,a){q.value=t||'';area=a||'all';apply();});apply();});
each(root,'.mlt-atile',function(b){b.addEventListener('click',function(){var a=b.getAttribute('data-area');los.forEach(function(f){f('',a);});go(top);});});
hq.form.addEventListener('submit',function(e){e.preventDefault();los.forEach(function(f){f(hq.value,null);});go(top);});
})();
(function(){
/* the phone's dial code drawn as an input on the number's baseline (shared/rules/forms.md): font, line box, padding and
   height copied from the number field at each fit; padding 0 inline (the phone plugin pads every input by the flag) */
if(window.mltDialInit)return;window.mltDialInit=1;
function fit(){document.querySelectorAll('.mlt-page .mlt-form .iti').forEach(function(it){var dc=it.querySelector('.iti__selected-dial-code'),num=it.querySelector('input.forminator-input');if(!dc||!num)return;var o=it.querySelector('input.mlt-dial');
 if(!o){o=document.createElement('input');o.type='text';o.className='mlt-dial';o.readOnly=true;o.tabIndex=-1;o.setAttribute('aria-hidden','true');it.appendChild(o);it.classList.add('mlt-dialx');new MutationObserver(fit).observe(dc,{childList:true,characterData:true,subtree:true});}
 var cs=getComputedStyle(num);['fontFamily','fontSize','fontWeight','lineHeight','letterSpacing'].forEach(function(k){o.style[k]=cs[k];});
 o.style.setProperty('padding-left','0','important');o.style.setProperty('padding-right','0','important');o.style.paddingTop=cs.paddingTop;o.style.paddingBottom=cs.paddingBottom;
 o.style.height=num.offsetHeight+'px';o.style.top=(num.getBoundingClientRect().top-it.getBoundingClientRect().top)+'px';
 o.value=dc.textContent.trim();var ir=it.getBoundingClientRect(),r=dc.getBoundingClientRect();o.style.left=(r.left-ir.left)+'px';o.style.width=(r.width+4)+'px';});}
var n=0,iv=setInterval(function(){fit();if(document.querySelector('.mlt-page .mlt-form input.mlt-dial')||++n>60)clearInterval(iv);},250);
window.addEventListener('load',fit);window.addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
})();
</script>"""

CSS = ks.base_css(x, V, [], fonts=("Inter", "Plus Jakarta Sans")) + OWN
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@700;800&amp;display=swap">\n')

# three Elementor widgets (ks.write_el_page's layout), with data-faq="0" on the first wrapper (no FAQ: the mock-ups)
assert "@@" not in CSS
assert "transition:all" not in OWN and "100vw" not in OWN, "craft rules C8 / C12"
wrap = lambda secs, a="": f'<div class="{x}-page"{a}>\n' + "\n".join(secs) + "\n</div>"
page = (FONTS + f"<style>{CSS.strip()}</style>\n" + wrap(SEC, ' data-site-footer data-faq="0"')
        + "\n<!--kti:el:shortcode-->\n" + wrap([ENQ]) + "\n<!--kti:el:html-->\n" + JS + "\n")
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", page)
assert len(parts) == 3 and parts[1].count("[forminator_form") == 1 and "[forminator_form" not in parts[0] + parts[2]
size = ks._guard_write(OUT, page)
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert not re.search(r"USD|\$\d|knowlesti\.sg/(?!\")|www\.knowlesti|knowlessti|50,000", body), "a price, another domain or a mock-up slip"
assert not re.search(r"\bml-|kaf-|klw-", page), "no leadership classes"
# content-rules.md → Words that read as machine-made: only the checklist's fixed KTI tagline may carry them
words = re.findall(r"\b(elevat\w*|unlock|unleash|empower\w*|seamless|effortless|cutting-edge|world-class|transformative|holistic|synergy|leverage|robust)\b",
                   body.replace("Empowering Potential.<br>Elevating Performance.", ""), re.I)
assert not words, words
print(f"{OUT}: {size} bytes · {N} talks in {K} areas · form {FORM_ID} · {len(SEC) + 1} sections "
      f"({', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', page))})")
