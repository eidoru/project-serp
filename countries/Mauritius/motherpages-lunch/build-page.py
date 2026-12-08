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
# Tweaks 1 (user, 2026-12-08: "You don't have to follow all 18 categories. They're just a guide. Please reduce. It's too
# many"): the catalogue's 16 areas shown as 8 groups (talk-catalogue.md keeps its 16 as the source; DESIGN.md → Areas)
GROUPS = [("Leadership & Management", "Leadership", "people", "#1D5FD0", ["leadership"]),
          ("Communication & Relationships", "Communication", "chat", "#924FFB", ["communication", "feedback", "networking"]),
          ("Productivity & Time", "Productivity", "calendar", "#2FA84F", ["productivity"]),
          ("Business, Projects & Technology", "Business & Tech", "clipboard", "#FE820F", ["project", "technology", "finance"]),
          ("Learning, Thinking & Creativity", "Learning", "bulb", "#2B83F5", ["learning", "creativity"]),
          ("Mindset & Well-being", "Well-being", "heart", "#FD337D", ["mindset", "wellbeing"]),
          ("Workplace, HR & Compliance", "Workplace & HR", "shield-check", "#10B39A", ["hr", "compliance"]),
          ("Sales & Customer Service", "Sales & Service", "headset", "#F2A900", ["sales", "customer"])]
SUB = {a["k"]: a for a in AREAS}
assert sorted(k for g in GROUPS for k in g[4]) == sorted(SUB)
AREAS = [dict(key=f"a{i + 1}", name=n, card=n, chip=c, tone=tn, icon=icn,
              talks=sorted((tk for k in keys for tk in SUB[k]["talks"]), key=lambda tk: tk["name"].lower()))
         for i, (n, c, icn, tn, keys) in enumerate(GROUPS)]
assert sum(len(a["talks"]) for a in AREAS) == N
K = len(AREAS)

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
# Tweaks 1 (user, 2026-12-08: "Add search suggestions on the hero search bar"): a suggestion list under the field (areas,
# talks, "see all results"; on focus the suggested searches below), arrow keys, Enter and Escape; the "Try:" row
TRY = ["Leadership", "Time management", "Stress", "Presentation", "Teamwork", "Customer service"]
for s_ in TRY:
    assert any(s_.lower() in tk["name"].lower() for a_ in AREAS for tk in a_["talks"]), s_
TRYB = "".join(f'<button type="button" data-q="{s_}">{s_}</button>' for s_ in TRY[:4])
sec("hero", f'''<div class="{x}-wrap {x}-hero__grid">
<div class="{x}-hero__copy">
<p class="{x}-pill">Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <span>in {COUNTRY}</span></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__intro">Choose from {N}{NB}practical lunch &amp; learn topics, 30 to 120{NB}minutes each, that inform, inspire and give your team ideas they can use straight away.</p>
<div class="{x}-hs"><form class="{x}-hsearch" role="search"><label class="{x}-sr" for="{x}-hq">Search all {N} lunch talks</label>{ic("search", 20, x + "-hsearch__ic")}<input id="{x}-hq" type="search" placeholder="Search topics, keywords or categories…" autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="{x}-hsug"><button type="submit" aria-label="Search the topics">{ic("search", 22)}</button></form>
<div class="{x}-sug" id="{x}-hsug" role="listbox" aria-label="Search suggestions" hidden></div></div>
<p class="{x}-try"><span>Try:</span>{TRYB}</p>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a><a class="{x}-btn {x}-btn--line" href="#{x}-enquire">Request a Proposal</a></div>
</div></div>
{pic("IMG-01", x + "-hero__img", "60% 40%", hero=True, sizes="(max-width:767px) 1px, 50vw")}''')

# ================================================================ 2 AREA STRIP (lead: the icon row)
tiles = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" '
                f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics">{art(a["icon"], a["tone"], 40)}<span>{e(a["chip"])}</span></button></li>'
                for a in AREAS)
sec("areas", f'<div class="{x}-wrap"><div class="{x}-box {x}-strip__box"><h2 class="{x}-sr">Lunch talk areas</h2><ul class="{x}-strip">{tiles}</ul></div></div>')

# ================================================================ 3 THE LIBRARY (lead: the H2, then the topics)
# Tweaks 1 (user, 2026-12-08: "I am not interested in all of the directory suggestions. Can you try creating a spin off
# of Nigeria's directory in their leadership page?"): Nigeria's course list (countries/Nigeria/motherpages-leadership,
# §5: the areas down the left, numbered cards in columns of 8, arrows + dots) in this page's look: an area colour edge
# on each card, orange numbers counted in the current view, a page at a time (no sideways scroll)
def opt(k, lab):
    return f'<p class="{x}-opt">Option {k} · {lab}</p>'
ds = lambda t, a: f'{ea(t["name"].lower().replace(chr(8217), chr(39)))} {ea(a["chip"].lower())} {ea(a["name"].lower())}'
EMPTY = f'<p class="{x}-empty" hidden>No topic matches your search. <button type="button" class="{x}-reset">Show all {N}{NB}topics</button></p>'
side = (f'<li><button type="button" class="{x}-dir__fb is-on" data-area="all" aria-pressed="true">{art("layers", "#0A3A73", 22)}<span>All topics</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="{x}-dir__fb" data-area="{a["key"]}" aria-pressed="false" style="--tone:{a["tone"]}">{art(a["icon"], a["tone"], 22)}'
                  f'<span>{e(a["name"])}</span><b>{len(a["talks"])}</b></button></li>' for a in AREAS))
rows = "".join(f'<li data-area="{a["key"]}" data-s="{ds(tk, a)}" style="--tone:{a["tone"]}">'
               + kb.ext(tk["url"], f'<span class="{x}-dn">00</span><span class="{x}-dt">{e(tk["name"])}</span>{ic("arrow", 16)}') + '</li>'
               for a in AREAS for tk in a["talks"])
promo = (f'<aside class="{x}-promo">{STAR}<div class="{x}-promo__txt"><p class="{x}-promo__h">{NPLUS}{NB}Topics.<br>Countless Learning Possibilities.</p>'
         f'<p class="{x}-promo__p">Short sessions. Practical ideas. Flexible delivery.</p></div>{WAVE}</aside>')
sec("topics", f'''<div class="{x}-wrap">
<div class="{x}-libhead"><div><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics ({N})</h2>
<p class="{x}-lead">Choose an area or search, then open any talk to see what it covers and how it runs.</p></div>
<label class="{x}-lsearch {x}-dir__search" role="search">{ic("search", 18)}<span class="{x}-sr">Search the {N} topics</span><input class="{x}-dir__q" type="search" placeholder="Search within topics…" autocomplete="off"></label></div>
<div class="{x}-dir"><ul class="{x}-dir__side" aria-label="Talk areas">{side}</ul>
<div class="{x}-dir__main"><ol class="{x}-dir__list" aria-label="Lunch talks">{rows}</ol>{EMPTY}
<div class="{x}-dir__foot"><p class="{x}-dir__count" aria-live="polite"></p><div class="{x}-dir__pager"><button type="button" class="{x}-pg" data-go="-1" aria-label="Previous page">{ic("arrow", 18)}</button><span class="{x}-dir__dots" role="group" aria-label="Pages of topics"></span><button type="button" class="{x}-pg" data-go="1" aria-label="Next page">{ic("arrow", 18)}</button></div></div></div></div>
{promo}
</div>''', f"{x}-panel {x}-panel--aqua")

# ================================================================ 4 HELP CARDS (a full-width aqua band: D8, U29, C6)
HELP = [("magnifier", "#E0560A", "Can’t find the right topic?", "Tell us what you’re looking for, and we’ll recommend suitable options.", True),
        ("gears", "#7533F0", "Need a customised topic?", "We can tailor topics to your industry, team needs and business goals.", False),
        ("calendar", "#23913F", "Ready to bring learning to your team?", "Let’s plan a lunch &amp; learn session that fits your team’s week.", True)]
# Tweaks 1 (user, 2026-12-08): "Redesign the side cards. Don't follow the mock-ups" → options A–E; then "Can you find a
# better version of Option B - Tinted Top Cards where the middle card is more prominent": two versions of B. The middle
# card carries the Explore Customised Training button (centred at its foot); the side cards lead to Get in Touch
GO = ["Get a recommendation", None, "Plan a session"]
def hside(i, tn, h, p):
    return (f'<li style="--tone:{tn}">' + f'<a class="{x}-hx__card {x}-box {x}-lift" href="#{x}-enquire"><span class="{x}-hx__top">{art(i, tn, 56)}</span>'
            f'<span class="{x}-hx__t"><b>{h}</b><span class="{x}-hx__p">{p}</span><span class="{x}-hx__go">{GO[[r[2] for r in HELP].index(h)]}{ic("arrow", 18)}</span></span></a></li>')
def hmain(btn):
    i, tn, h, p, _ = HELP[1]
    return (f'<li style="--tone:{tn}"><div class="{x}-hx__main"><span class="{x}-hx__mtop"><span class="{x}-hx__mic">{art(i, tn, 56)}</span></span>'
            f'<div class="{x}-hx__mt"><span class="{x}-hx__tag">Tailored to your team</span><b>{h}</b><p>{p}</p>'
            f'{kb.ext(CUSTOM, "Explore Customised Training " + ic("arrow", 20), f"{x}-btn {btn}")}</div></div></li>')
side1, side3 = hside(*HELP[0][:4]), hside(*HELP[2][:4])
HELP_B1 = f'<ul class="{x}-hx {x}-hB1">{side1}{hmain(x + "-btn--white")}{side3}</ul>'
HELP_B2 = f'<ul class="{x}-hx {x}-hB2">{side1}{hmain(x + "-btn--fill")}{side3}</ul>'
sec("help", f'''<div class="{x}-wrap"><h2 class="{x}-sr">How we can help</h2>
{opt("B1", "the middle card raised and dark")}{HELP_B1}
{opt("B2", "the middle card wider, a gradient edge")}{HELP_B2}</div>''')

# ================================================================ 5 FACTS STRIP (published figures only: section-map.md)
# Tweaks 1 (user, 2026-12-08: "Fix the stats strip. It looks odd"): the four figures and the three phrases no longer
# share one row of seven circles; a deep navy band (the page's dark section), three options in it
FIGS = [("book", "#4DE3DF", NPLUS, "Engaging topics"), ("clock", "#FCB441", f"30–120", "Minutes a session"),
        ("bank", "#FF8A5B", "500+", "Organisations trained"), ("map-pin", "#7EE08A", "10+", f"Locations across {COUNTRY}")]
PHR = [("monitor", "Onsite, virtual or blended"), ("people", "Presented by industry experts"), ("target", "Practical and relevant")]
LINE["check"] = '<path d="M5 12.5l4.5 4.5L19 7.5"/>'
phr = lambda cls: f'<ul class="{cls}">' + "".join(f'<li>{ic("check", 18)}{p}</li>' for _, p in PHR) + '</ul>'
# Tweaks 1 (user, 2026-12-08: "Let's do Option D - Bento Tiles", of six options)
# D · bento: the topic count as one big gradient tile, the other figures and the phrases as smaller tiles round it
FACT_D = (f'<ul class="{x}-fD"><li class="{x}-fD__big"><span class="{x}-fD__ic">{art("book", "#4DE3DF", 56)}</span><b>{NPLUS}</b>'
          f'<span>Lunch &amp; learn topics in {K}{NB}areas</span></li>'
          + "".join(f'<li style="--tone:{t}"><span class="{x}-fD__dot">{art(i, "#07082C", 24)}</span><b>{big}</b><span>{lb}</span></li>' for i, t, big, lb in FIGS[1:])
          + f'<li class="{x}-fD__phr">{phr(x + "-fD__list")}</li></ul>')
sec("facts", f'''<div class="{x}-wrap"><h2 class="{x}-sr">Lunch talks at a glance</h2>
{FACT_D}</div>''', f"{x}-panel {x}-panel--navy")

# ================================================================ GET IN TOUCH (the form: the shortcode widget)
# Tweaks 1 (user, 2026-12-08): "Remove the unnecessary details in the enquiry form such as Fast Response, No Obligation"
# → the three badges are gone (the privacy note under the form stays); "Redesign the card beside the enquiry form" →
# three options: A in place beside the form, B and C under it at the same width, for comparison
CONTACT = [("smartphone", "Call us", f'<a href="tel:{TEL}">{PHONE.replace(" ", NB)}</a>'),
           ("envelope", "Email us", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'),
           ("globe", "Website", kb.ext(SITE + "/", DOMAIN_TEXT))]
HP_P = "Questions about topics, formats or tailoring a talk? Our team will gladly help."
STEPS = [("Tell us about your team", "Your goals, the group and the dates you have in mind."),
         ("Get suitable topics", "We reply within 1 working day with talks that fit."),
         ("Plan the session", "We agree the format, length and venue with you.")]
# A · navy card: contact tiles, then the next steps; the lagoon wave at its foot
HP_A = (f'<div class="{x}-hpA"><p class="{x}-eyebrow">Talk to us</p><h3>We’re here to help</h3><p>{HP_P}</p>'
        f'<ul class="{x}-hpA__ct">' + "".join(f'<li><span class="{x}-ci">{art(i, "#4DE3DF", 24)}</span><span><small>{lb}</small>{a}</span></li>' for i, lb, a in CONTACT)
        + f'</ul><p class="{x}-hpA__h">What happens next</p><ol class="{x}-steps">' + "".join(f'<li><span><b>{h}.</b> {p}</span></li>' for h, p in STEPS)
        + f'</ol>{WAVE}</div>')
# B · photo card: the Port Louis photo with the words and contacts over its darkened foot
HP_B = (f'<div class="{x}-hpB">{pic("IMG-02", x + "-hpB__img", "50% 60%", sizes="(max-width:767px) 1px, 560px")}'
        f'<span class="{x}-hpB__mark"><img src="{LOGO}" alt="" width="32" height="32" loading="lazy" decoding="async">Knowles Training Institute</span>'
        f'<div class="{x}-hpB__box"><h3>We’re here to help</h3><p>{HP_P}</p><ul class="{x}-hpB__ct">'
        + "".join(f'<li><span class="{x}-ci">{art(i, "#FFFFFF", 22)}</span>{a}</li>' for i, lb, a in CONTACT) + '</ul></div></div>')
# C · light card: three numbered steps on a line, three round contact buttons, the KTI mark
CB = [("smartphone", "Call", f"tel:{TEL}"), ("envelope", "Email", "mailto:contact@knowlesti.sg"), ("globe", "Website", SITE + "/")]
HP_C = (f'<div class="{x}-hpC {x}-box"><h3>We’re here to help</h3><p>{HP_P}</p><ol class="{x}-hpC__steps">'
        + "".join(f'<li style="--tone:{tn}"><span>{n + 1}</span><div><b>{h}</b><p>{p}</p></div></li>' for n, ((h, p), tn) in enumerate(zip(STEPS, ["#C2410C", "#6D28D9", "#15803D"])))
        + f'</ol><div class="{x}-hpC__btns">'
        + "".join((kb.ext(u, f'{art(i, "#1554C9", 28)}{lb}') if u.startswith("http") else f'<a href="{u}">{art(i, "#1554C9", 28)}{lb}</a>') for i, lb, u in CB)
        + f'</div><div class="{x}-brand"><span class="{x}-mark"><img src="{LOGO}" alt="" width="48" height="48" loading="lazy" decoding="async"><span><b>Knowles</b><b>Training</b><b>Institute</b></span></span>'
        f'<em>Empowering Potential.<br>Elevating Performance.</em></div></div>')
ENQ = f"""<section id="{x}-enquire" class="{x}-section {x}-enquire {x}-panel {x}-panel--sand"><div class="{x}-wrap {x}-enq__grid">
<div class="{x}-box {x}-ecard"><h2 class="{x}-h2 {x}-h2--xl">Get in Touch</h2>
<div class="{x}-form">[forminator_form id="{FORM_ID}"]</div>
<p class="{x}-note">We reply within 1{NB}working day and use your details only to answer this enquiry.</p></div>
<aside class="{x}-hp">{opt("A", "navy card with next steps")}{HP_A}</aside>
</div><div class="{x}-wrap {x}-hpalt"><div>{opt("B", "photo card")}{HP_B}</div><div>{opt("C", "light card with steps and buttons")}{HP_C}</div></div></section>"""

# ================================================================ the global KTI footer (user, 2026-12-08: "Apply the global KTI footer. If the live
# domain does not have it, import it from the other domain"): the site's footer is one line, so the page carries the
# global footer itself (shared/rules/footer.md, kti_starter.footer, as Nigeria's site footer) and hides the site's line
HUB = S.url("corporate training courses hub")
FCATS = [("Leadership Training", "4956"), ("Communication Skills", "4952"), ("Customer Service", "4954"), ("Soft Skills", "4951"),
         ("Problem Solving", "49511"), ("Teamwork and Collaboration", "49514"), ("Personal Development", "49510"), ("Conflict Resolution", "4953")]
FOOT = ks.site_footer(x, S, [(n, f"{HUB}#elementor-tab-title-{k}") for n, k in FCATS])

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
.mlt-page .mlt-panel--navy .mlt-eyebrow{color:var(--sky)}
/* option labels (a redesign round: the user picks one, the next round removes the others) */
.mlt-page .mlt-opt{margin:48px 0 16px;font-size:13px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#C2410C}
.mlt-page .mlt-sr+.mlt-opt,.mlt-page .mlt-libhead+.mlt-opt{margin-top:0}
.mlt-page .mlt-panel--navy .mlt-opt{color:var(--sky)}
/* library: the shared head, each option's own search box */
.mlt-page .mlt-lsearch{height:50px;display:flex;align-items:center;gap:8px;background:#fff;border:1px solid #C3CCDA;border-radius:var(--rc);padding:0 16px;color:var(--muted);cursor:text;transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-reset{border:0;background:none;padding:0;font:700 16px/1.5 var(--bf);color:var(--blue);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.mlt-page .mlt-empty{margin:16px 0 0;padding:16px 24px;background:#fff;border:1px dashed var(--line);border-radius:var(--r);font-weight:600}
.mlt-page .mlt-promo{position:relative;overflow:hidden;margin-top:48px;border-radius:var(--r);background:var(--deep);color:#fff;display:flex;align-items:center;gap:32px;padding:32px 48px;min-height:176px}
.mlt-page .mlt-promo__star{flex:none}
.mlt-page .mlt-promo__txt{position:relative;z-index:1;min-width:0;border-left:2px solid rgba(255,255,255,.7);padding-left:32px}
.mlt-page .mlt-promo__h{font-family:var(--hf);font-weight:800;font-size:clamp(28px,2.6cqi,36px);line-height:1.1;letter-spacing:-.02em;color:#fff;margin:0 0 8px;text-wrap:balance}
.mlt-page .mlt-promo__p{font-size:17px;color:#DCE6F5;margin:0}
.mlt-page .mlt-wave{position:absolute;right:0;bottom:0;width:42%;height:62%;z-index:0}
.mlt-page .mlt-help{padding:48px 0}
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
/* hero search suggestions (Tweaks 1, user 2026-12-08: "Add search suggestions on the hero search bar"); the hero sits
   above the next sections so the list can hang over them */
.mlt-page .mlt-hero{z-index:3}
.mlt-page .mlt-hs{position:relative;max-width:540px;margin:0 0 12px}
.mlt-page .mlt-hs .mlt-hsearch{margin:0}
.mlt-page .mlt-sug{position:absolute;left:0;right:0;top:calc(100% + 8px);z-index:20;max-height:min(440px,60vh);overflow-y:auto;padding:8px;background:#fff;border:1px solid var(--edge);border-radius:var(--r);box-shadow:0 1px 2px rgba(7,8,44,.06),0 24px 48px -12px rgba(7,8,44,.3)}
.mlt-page .mlt-sug__h{margin:8px 12px 4px;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.mlt-page .mlt-sug__o{display:flex;align-items:center;gap:12px;min-height:44px;padding:8px 12px;border-radius:var(--rc);font-size:15px;line-height:1.35;color:var(--ink);cursor:pointer;transition:background-color .2s var(--ease)}
.mlt-page .mlt-sug__o>span{flex:1;min-width:0}
.mlt-page .mlt-sug__o small{flex:none;max-width:45%;font-size:13px;color:var(--muted);text-align:right}
.mlt-page .mlt-sug__o svg{flex:none;color:var(--muted)}
.mlt-page .mlt-sug__o i{flex:none;width:10px;height:10px;border-radius:50%;background:var(--tone)}
.mlt-page .mlt-sug__o mark{background:color-mix(in srgb,var(--sky) 45%,#fff);color:inherit;padding:0 1px;border-radius:3px}
.mlt-page .mlt-sug__o b{color:var(--blue)}
.mlt-page .mlt-sug__o:hover,.mlt-page .mlt-sug__o[aria-selected=true]{background:var(--band)}
.mlt-page .mlt-try{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 24px;font-size:14px;color:var(--muted)}
.mlt-page .mlt-try button{min-height:36px;padding:4px 14px;border:1px solid #C3CCDA;border-radius:999px;background:#fff;font:600 14px/1.2 var(--bf);color:var(--deep);cursor:pointer;transition:border-color .2s var(--ease),background-color .2s var(--ease)}
.mlt-page .mlt-try button:hover{border-color:var(--navy);background:var(--aqua)}
/* the directory (Tweaks 1, user 2026-12-08: a spin-off of Nigeria's leadership course list): the areas down the left,
   numbered cards in columns of 8, a page at a time */
.mlt-page .mlt-libhead{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex-wrap:wrap;margin:0 0 32px}
.mlt-page .mlt-libhead>div{flex:1 1 480px;min-width:0}
.mlt-page .mlt-dir__search{flex:0 1 400px;min-width:0}
.mlt-page .mlt-dir{display:grid;grid-template-columns:288px minmax(0,1fr);gap:24px;align-items:start}
/* not sticky (Tweaks 4, user 2026-12-08): the sidebar is as tall as the list, so sticky only slid it 60px against the list */
.mlt-page .mlt-dir__side{display:flex;flex-direction:column;gap:4px;padding:12px;background:#fff;border:1px solid var(--edge);border-radius:var(--r);box-shadow:var(--sh)}
.mlt-page .mlt-dir__fb{width:100%;display:grid;grid-template-columns:24px minmax(0,1fr) auto;align-items:center;gap:12px;min-height:48px;padding:8px 12px;border:0;border-radius:var(--rc);background:transparent;font:600 15px/1.3 var(--bf);color:var(--deep);text-align:left;cursor:pointer;transition:background-color .2s var(--ease),color .2s var(--ease)}
.mlt-page .mlt-dir__fb svg{width:24px;height:24px}
.mlt-page .mlt-dir__fb b{min-width:32px;padding:2px 8px;border-radius:999px;background:var(--band);font-size:13px;font-weight:700;text-align:center;color:var(--muted)}
.mlt-page .mlt-dir__fb:hover{background:var(--band)}
.mlt-page .mlt-dir__fb.is-on{background:var(--navy);color:#fff}
.mlt-page .mlt-dir__fb.is-on b{background:rgba(255,255,255,.16);color:#fff}
.mlt-page .mlt-dir__main{min-width:0}
.mlt-page .mlt-dir__list{--cols:3;display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));grid-template-rows:repeat(8,minmax(56px,auto));grid-auto-flow:column;gap:8px 12px}
.mlt-page .mlt-dir__list li{min-width:0}
.mlt-page .mlt-dir__list a{position:relative;overflow:hidden;display:grid;grid-template-columns:48px minmax(0,1fr) 16px;align-items:center;gap:12px;height:100%;padding:8px 12px 8px 16px;background:#fff;border:1px solid var(--edge);border-radius:12px;font-size:15px;font-weight:600;line-height:1.35;color:var(--deep)!important;transition:transform .2s var(--ease),box-shadow .2s var(--ease),border-color .2s var(--ease)}
.mlt-page .mlt-dir__list a::before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--tone)}
.mlt-page .mlt-dn{padding-right:12px;border-right:1px solid var(--rule);font-family:var(--hf);font-size:15px;font-weight:800;color:#C2410C;font-variant-numeric:tabular-nums}
.mlt-page .mlt-dt{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.mlt-page .mlt-dir__list a svg{color:var(--navy);opacity:.4;transition:transform .2s var(--ease),opacity .2s var(--ease)}
.mlt-page .mlt-dir__list a:hover{transform:translateY(-2px);border-color:color-mix(in srgb,var(--tone) 45%,#fff);box-shadow:0 12px 22px -14px color-mix(in srgb,var(--tone) 60%,transparent)}
.mlt-page .mlt-dir__list a:hover svg{opacity:1;transform:translateX(3px)}
.mlt-page .mlt-dir__foot{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:16px}
.mlt-page .mlt-dir__count{margin:0;font-weight:600;color:var(--deep)}
.mlt-page .mlt-dir__pager{display:flex;align-items:center;gap:8px}
.mlt-page .mlt-dir__foot.is-one .mlt-dir__pager{visibility:hidden}
.mlt-page .mlt-dir__dots{display:flex;align-items:center}
.mlt-page .mlt-dot{box-sizing:content-box;width:10px;height:10px;padding:8px 3px;border:0;border-radius:5px;background:#B8C2D3;background-clip:content-box;cursor:pointer;transition:width .2s var(--ease),background-color .2s var(--ease)}
.mlt-page .mlt-dot.is-on{width:24px;background-color:var(--navy)}
.mlt-page .mlt-dot.is-small{width:6px;height:6px}
.mlt-page .mlt-pg{width:44px;height:44px;border-radius:50%;border:0;padding:0;background:var(--navy);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;transition:background-color .2s var(--ease)}
.mlt-page .mlt-pg:hover{background:var(--deep)}
.mlt-page .mlt-pg[data-go="-1"] svg{transform:rotate(180deg)}
.mlt-page .mlt-pg:disabled{background:#C3CCDA;cursor:default}
/* help (Tweaks 1: option B kept, "the middle card more prominent": two versions; the side cards lead to Get in Touch) */
.mlt-page .mlt-btn--white{background:#fff;color:var(--deep)!important}
.mlt-page .mlt-btn--white:hover{background:var(--sky);transform:translateY(-2px)}
.mlt-page .mlt-hx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr) minmax(0,1fr);gap:24px;align-items:center}
.mlt-page .mlt-hx>li{min-width:0;display:flex}
.mlt-page .mlt-hx__card{flex:1;display:flex;flex-direction:column;overflow:hidden;color:var(--ink)!important}
.mlt-page .mlt-hx__top{height:120px;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 130%,color-mix(in srgb,var(--tone) 22%,#fff) 0 44%,transparent 45%),color-mix(in srgb,var(--tone) 10%,#fff)}
.mlt-page .mlt-hx__top svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-hx__card:hover .mlt-hx__top svg{transform:scale(1.06)}
.mlt-page .mlt-hx__t{flex:1;display:flex;flex-direction:column;padding:24px}
.mlt-page .mlt-hx__t b{font-family:var(--hf);font-weight:800;font-size:20px;line-height:1.25;color:var(--deep);margin:0 0 8px}
.mlt-page .mlt-hx__p{font-size:16px;line-height:1.55}
.mlt-page .mlt-hx__go{margin-top:auto;padding-top:16px;display:inline-flex;align-items:center;gap:8px;font-weight:700;color:color-mix(in srgb,var(--tone) 72%,#000)}
.mlt-page .mlt-hx__go svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-hx__card:hover .mlt-hx__go svg{transform:translateX(4px)}
.mlt-page .mlt-hx__main{flex:1;position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:stretch;text-align:center;border-radius:20px}
.mlt-page .mlt-hx__mtop{height:168px;display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-hx__mic{width:96px;height:96px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-hx__mt{flex:1;display:flex;flex-direction:column;align-items:center;gap:8px;padding:24px 32px 32px}
.mlt-page .mlt-hx__tag{display:inline-block;padding:4px 12px;border-radius:999px;font-size:13px;font-weight:700;letter-spacing:.04em}
.mlt-page .mlt-hx__main b{font-family:var(--hf);font-weight:800;font-size:26px;line-height:1.2}
.mlt-page .mlt-hx__main p{margin:0 0 16px;font-size:16px;line-height:1.55;max-width:34ch}
.mlt-page .mlt-hx__main .mlt-btn{margin-top:auto}
/* B1 · the middle card raised and dark */
.mlt-page .mlt-hB1 .mlt-hx__main{background:var(--deep);color:#DCE6F5;box-shadow:0 30px 60px -28px rgba(7,8,44,.7)}
.mlt-page .mlt-hB1 .mlt-hx__mtop{background:radial-gradient(circle at 15% 0,rgba(255,255,255,.18) 0 64px,transparent 65px),linear-gradient(135deg,#0A3A73 0%,#0B5E8E 55%,#00A3AE 100%)}
.mlt-page .mlt-hB1 .mlt-hx__mic{box-shadow:0 0 0 10px rgba(255,255,255,.18)}
.mlt-page .mlt-hB1 .mlt-hx__tag{background:rgba(77,227,223,.16);color:var(--sky)}
.mlt-page .mlt-hB1 .mlt-hx__main b{color:#fff}
/* B2 · the middle card wider, light, with a gradient edge */
.mlt-page .mlt-hB2{grid-template-columns:minmax(0,1fr) minmax(0,1.45fr) minmax(0,1fr);align-items:stretch}
.mlt-page .mlt-hB2 .mlt-hx__main{border:2px solid transparent;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(135deg,#00BFC6,#1554C9 60%,#7533F0) border-box;color:var(--ink);box-shadow:0 30px 50px -28px rgba(21,84,201,.55);transform:translateY(-12px)}
.mlt-page .mlt-hB2 .mlt-hx__mtop{background:radial-gradient(circle at 50% 135%,color-mix(in srgb,var(--tone) 24%,#fff) 0 46%,transparent 47%),color-mix(in srgb,var(--tone) 10%,#fff)}
.mlt-page .mlt-hB2 .mlt-hx__mic{box-shadow:0 0 0 10px color-mix(in srgb,var(--tone) 8%,#fff)}
.mlt-page .mlt-hB2 .mlt-hx__tag{background:color-mix(in srgb,var(--tone) 12%,#fff);color:#5B21B6}
.mlt-page .mlt-hB2 .mlt-hx__main b{color:var(--deep)}
/* the card beside the form (Tweaks 1: "Redesign the card beside the enquiry form"): A beside it, B and C under it */
.mlt-page .mlt-hp{min-width:0;display:flex;flex-direction:column}
.mlt-page .mlt-hp>.mlt-opt,.mlt-page .mlt-hpalt .mlt-opt{margin:0 0 12px}
.mlt-page .mlt-hpalt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:32px}
.mlt-page .mlt-hpalt>div{min-width:0;display:flex;flex-direction:column}
.mlt-page .mlt-hpA h3,.mlt-page .mlt-hpB h3,.mlt-page .mlt-hpC h3{font-size:clamp(28px,2.6cqi,36px)!important;line-height:1.1;margin:0 0 12px}
.mlt-page .mlt-ci{flex:none;width:44px;height:44px;border-radius:12px;background:rgba(77,227,223,.14);display:flex;align-items:center;justify-content:center}
/* A · navy card */
.mlt-page .mlt-hpA{flex:1;position:relative;overflow:hidden;display:flex;flex-direction:column;padding:32px 32px 112px;border-radius:var(--r);background:radial-gradient(70% 50% at 100% 0,rgba(0,191,198,.25),transparent 70%),var(--deep);color:#DCE6F5}
.mlt-page .mlt-hpA>*:not(.mlt-wave){position:relative;z-index:1}
.mlt-page .mlt-hpA .mlt-eyebrow{color:var(--sky)}
.mlt-page .mlt-hpA h3{color:#fff}
.mlt-page .mlt-hpA>p:not([class]){margin:0 0 24px;font-size:16px;line-height:1.55}
.mlt-page .mlt-hpA__ct{display:flex;flex-direction:column;gap:8px;margin:0 0 24px}
.mlt-page .mlt-hpA__ct li{display:flex;align-items:center;gap:12px;padding:12px;border-radius:12px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1)}
.mlt-page .mlt-hpA__ct li>span:last-child{min-width:0}
.mlt-page .mlt-hpA__ct small{display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#9FB3CF}
.mlt-page .mlt-hpA__ct a,.mlt-page .mlt-hpB__ct a{font-weight:700;font-size:17px;color:#fff!important;overflow-wrap:anywhere;transition:color .2s var(--ease)}
.mlt-page .mlt-hpA__ct a:hover,.mlt-page .mlt-hpB__ct a:hover{color:var(--sky)!important}
.mlt-page .mlt-hpA__h{margin:0 0 12px;font-family:var(--hf);font-weight:800;font-size:18px;color:#fff}
.mlt-page .mlt-steps{counter-reset:s;display:flex;flex-direction:column;gap:12px}
.mlt-page .mlt-steps li{counter-increment:s;display:grid;grid-template-columns:32px minmax(0,1fr);gap:12px;align-items:start;font-size:15px;line-height:1.5}
.mlt-page .mlt-steps li::before{content:counter(s);width:32px;height:32px;border-radius:50%;background:var(--sky);color:var(--deep);font-weight:800;font-size:15px;display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-steps b{color:#fff}
.mlt-page .mlt-hpA .mlt-wave{width:62%;height:96px}
/* B · photo card */
.mlt-page .mlt-hpB{flex:1;position:relative;overflow:hidden;min-height:560px;display:flex;flex-direction:column;justify-content:space-between;gap:24px;padding:24px;border-radius:var(--r);background:var(--deep);color:#fff}
.mlt-page .mlt-hpB__img{position:absolute;top:0;right:0;bottom:0;left:0;margin:0!important;z-index:0}
.mlt-page .mlt-hpB::after{content:"";position:absolute;top:0;right:0;bottom:0;left:0;background:linear-gradient(180deg,rgba(7,8,44,.1) 0%,rgba(7,8,44,.05) 30%,rgba(7,8,44,.82) 62%,#07082C 100%);z-index:0}
.mlt-page .mlt-hpB>*:not(.mlt-hpB__img){position:relative;z-index:1}
.mlt-page .mlt-hpB__mark{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;padding:6px 14px 6px 6px;border-radius:999px;background:rgba(255,255,255,.92);color:var(--deep);font-weight:700;font-size:14px}
.mlt-page .mlt-hpB__mark img{width:32px;height:32px;border-radius:50%;object-fit:cover}
.mlt-page .mlt-hpB h3{color:#fff}
.mlt-page .mlt-hpB__box>p{margin:0 0 16px;font-size:16px;line-height:1.55;color:#E3EAF5}
.mlt-page .mlt-hpB__ct{display:flex;flex-direction:column;gap:8px}
.mlt-page .mlt-hpB__ct li{display:flex;align-items:center;gap:12px;min-width:0}
.mlt-page .mlt-hpB .mlt-ci{background:rgba(255,255,255,.16)}
/* C · light card: steps on a line, round contact buttons, the KTI mark */
.mlt-page .mlt-hpC{flex:1;display:flex;flex-direction:column;padding:32px}
.mlt-page .mlt-hpC>p{margin:0 0 24px;font-size:16px;line-height:1.55}
.mlt-page .mlt-hpC__steps{position:relative;display:flex;flex-direction:column;gap:20px;margin:0 0 24px}
.mlt-page .mlt-hpC__steps::before{content:"";position:absolute;left:19px;top:20px;bottom:20px;width:2px;background:var(--rule)}
.mlt-page .mlt-hpC__steps li{position:relative;display:grid;grid-template-columns:40px minmax(0,1fr);gap:16px;align-items:start}
.mlt-page .mlt-hpC__steps li>span{width:40px;height:40px;border-radius:50%;background:var(--tone);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #fff}
.mlt-page .mlt-hpC__steps b{display:block;font-family:var(--hf);font-weight:800;font-size:17px;line-height:1.3;color:var(--deep)}
.mlt-page .mlt-hpC__steps p{margin:2px 0 0;font-size:15px;line-height:1.5;color:var(--muted)}
.mlt-page .mlt-hpC__btns{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:0 0 8px}
.mlt-page .mlt-hpC__btns a{display:flex;flex-direction:column;align-items:center;gap:8px;padding:16px 8px;border-radius:12px;background:var(--band);font-size:14px;font-weight:700;color:var(--deep)!important;text-align:center;transition:background-color .2s var(--ease),transform .2s var(--ease)}
.mlt-page .mlt-hpC__btns a:hover{background:var(--band2);transform:translateY(-2px)}
.mlt-page .mlt-hpC .mlt-brand{margin-top:auto}
/* get in touch (badges: icon above the title, so one wrapped title never drops its line below the others: U14) */
.mlt-page .mlt-enquire{padding:32px 0 48px}
.mlt-page .mlt-enq__grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:24px;align-items:stretch}
.mlt-page .mlt-ecard{min-width:0;padding:32px}
.mlt-page .mlt-h2--xl{font-size:clamp(38px,3.6cqi,50px)!important;line-height:1.1;margin:0 0 24px}
.mlt-page .mlt-note{font-size:14px;color:var(--muted);text-align:center;margin:16px auto 0;max-width:52ch}
.mlt-page .mlt-brand{display:flex;align-items:center;gap:24px;border-top:1px solid #B9DDE8;margin-top:16px;padding:16px 0 24px}
.mlt-page .mlt-mark{display:flex;align-items:center;gap:12px;padding-right:24px;border-right:1px solid #B9DDE8}
.mlt-page .mlt-mark img{width:48px;height:48px;border-radius:50%;object-fit:cover;flex:none}
.mlt-page .mlt-mark>span{display:flex;flex-direction:column}
.mlt-page .mlt-mark b{font-family:var(--hf);font-size:20px;font-weight:800;line-height:1.05;letter-spacing:-.02em;color:var(--deep)}
.mlt-page .mlt-brand em{font-size:16px;line-height:1.4;color:var(--deep)}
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
 .mlt-page .mlt-dir{grid-template-columns:240px minmax(0,1fr)}
 .mlt-page .mlt-dir__list{--cols:2}
 .mlt-page .mlt-hx{gap:16px}
 .mlt-page .mlt-hx__mt{padding:24px}
 .mlt-page .mlt-fD{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-fD>li.mlt-fD__big{grid-row:auto;min-height:280px}
 .mlt-page .mlt-strip{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:8px}
 .mlt-page .mlt-hero__grid{grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr)}
 .mlt-page .mlt-hero__img{width:42%}
 .mlt-page .mlt-btn{padding:12px 16px;font-size:16px}
 .mlt-page .mlt-btns{gap:12px}
}
@container (max-width:960px){
 .mlt-page .mlt-hpalt{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-hx,.mlt-page .mlt-hB2{grid-template-columns:minmax(0,1fr);gap:16px}
 .mlt-page .mlt-hB2 .mlt-hx__main{transform:none}
 .mlt-page .mlt-enq__grid{grid-template-columns:1fr}
}
/* phones (photos hidden ≤767px: D11) */
@container (max-width:767px){
 .mlt-page .mlt-libhead>div,.mlt-page .mlt-dir__search{flex:1 1 100%}
 .mlt-page .mlt-dir{grid-template-columns:minmax(0,1fr);gap:16px}
 .mlt-page .mlt-dir__side{position:static;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));padding:8px}
 .mlt-page .mlt-dir__side li{min-width:0}
 .mlt-page .mlt-dir__fb{grid-template-columns:20px minmax(0,1fr) auto;gap:8px;min-height:44px;padding:6px 8px;font-size:14px}
 .mlt-page .mlt-dir__fb svg{width:20px;height:20px}
 .mlt-page .mlt-dir__fb b{min-width:0;padding:2px 6px;font-size:12px}
 .mlt-page .mlt-dir__list{--cols:1}
 .mlt-page .mlt-hx__top{height:96px}
 .mlt-page .mlt-hx__mtop{height:136px}
 .mlt-page .mlt-hpA{padding:24px 24px 96px}
 .mlt-page .mlt-hpB{min-height:0}
 .mlt-page .mlt-hpC{padding:24px 16px}
 .mlt-page .mlt-fD>li{padding:16px}
 .mlt-page .mlt-fD>li.mlt-fD__big{padding:24px;min-height:240px}
 .mlt-page .mlt-fD__ic{top:16px;right:16px;width:72px;height:72px}
 .mlt-page .mlt-fD__ic svg{width:44px;height:44px}
 .mlt-page .mlt-fD>li.mlt-fD__phr{grid-column:1/-1}
 .mlt-page .mlt-fD>li:not(.mlt-fD__big) b{font-size:32px}
 .mlt-page .mlt-section{padding:16px 0}
 .mlt-page .mlt-hero{padding:32px 0}
 .mlt-page .mlt-panel{margin:8px;border-radius:22px;padding:32px 0}
 .mlt-page .mlt-help{padding:32px 0}
 .mlt-page .mlt-enquire{padding:24px 0 32px}
 .mlt-page .mlt-opt{margin-top:32px}
 .mlt-page .mlt-hero__grid{grid-template-columns:1fr}
 .mlt-page .mlt-hero__copy{padding-right:0}
 .mlt-page .mlt-hero__img,.mlt-page .mlt-hpB__img{display:none}
 .mlt-page .mlt-strip{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-atile{min-height:80px}
 .mlt-page .mlt-promo{flex-direction:column;align-items:flex-start;gap:16px;padding:24px 24px 64px}
 .mlt-page .mlt-promo__star{width:56px;height:56px}
 .mlt-page .mlt-promo__txt{border-left:0;padding-left:0}
 .mlt-page .mlt-wave{width:70%;height:40%}
 .mlt-page .mlt-ecard{padding:24px 16px}
 .mlt-page .mlt-btns .mlt-btn{flex:1 1 200px}
}
@container (max-width:420px){
 .mlt-page .mlt-hx__main .mlt-btn{font-size:15px;padding:12px 14px}
 .mlt-page .mlt-hx__main .mlt-btn svg{display:none}
 .mlt-page .mlt-hx__mt{padding:24px 16px}
 .mlt-page .mlt-hpA{padding-left:16px;padding-right:16px}
 .mlt-page .mlt-hpB{padding:16px}
 .mlt-page .mlt-dir__foot{flex-direction:column;align-items:flex-start}
 .mlt-page .mlt-fD{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-fD__big b{font-size:64px}
 .mlt-page .mlt-strip__box{padding:8px}
 .mlt-page .mlt-atile{font-size:14px;padding:8px 4px;gap:4px}
 .mlt-page .mlt-promo{padding-left:16px;padding-right:16px}
 .mlt-page .mlt-brand{flex-direction:column;align-items:flex-start;gap:12px}
 .mlt-page .mlt-mark{border-right:0;padding-right:0}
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
/* the directory (Tweaks 1: a spin-off of Nigeria's leadership course list): the areas down the left (a row on phones);
   the talks as numbered cards in columns of 8, a page at a time (3 columns at desktop, 2 on tablets, 1 on phones), the
   numbers counted in the current view; arrows and at most 9 dots sliding with the page; a search goes back to All */
var top=document.getElementById('mlt-topics'),hq=document.getElementById('mlt-hq');
function norm(s){return (s||'').toLowerCase().replace(/[’]/g,"'").replace(/&/g,'and').replace(/\s+/g,' ').trim();}
var dir=root.querySelector('.mlt-dir'),list=dir.querySelector('.mlt-dir__list'),items=[].slice.call(list.children),fbs=[].slice.call(dir.querySelectorAll('.mlt-dir__fb')),
 q=top.querySelector('.mlt-dir__q'),count=dir.querySelector('.mlt-dir__count'),foot=dir.querySelector('.mlt-dir__foot'),dots=dir.querySelector('.mlt-dir__dots'),
 prev=dir.querySelector('[data-go="-1"]'),next=dir.querySelector('[data-go="1"]'),empty=dir.querySelector('.mlt-empty'),area='all',page=0,shown=[],cols=0;
function per(){return (parseInt(getComputedStyle(list).getPropertyValue('--cols'),10)||3)*8;}   /* the explicit columns: the resolved value counts implicit ones too */
function apply(keep){var t=norm(q.value);shown=items.filter(function(li){return (area==='all'||li.getAttribute('data-area')===area)&&(!t||norm(li.getAttribute('data-s')).indexOf(t)!==-1);});
 var pp=per(),P=Math.max(1,Math.ceil(shown.length/pp));if(!keep)page=0;page=Math.min(page,P-1);
 items.forEach(function(li){li.hidden=true;});
 shown.forEach(function(li,i){li.querySelector('.mlt-dn').textContent=(i<9?'0':'')+(i+1);});
 shown.slice(page*pp,page*pp+pp).forEach(function(li){li.hidden=false;});
 fbs.forEach(function(b){var on=b.getAttribute('data-area')===area;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});
 empty.hidden=shown.length>0;foot.hidden=!shown.length;list.hidden=!shown.length;
 count.textContent='Showing '+(page*pp+1)+'–'+Math.min(shown.length,page*pp+pp)+' of '+shown.length+(shown.length===1?' topic':' topics')+(t?' for “'+q.value.trim()+'”':'');
 prev.disabled=page===0;next.disabled=page>=P-1;foot.classList.toggle('is-one',P===1);
 var s=Math.max(0,Math.min(page-4,P-9)),h='';for(var i=s;i<Math.min(P,s+9);i++){var sm=(i===s&&s>0)||(i===s+8&&s+9<P);
  h+='<button type="button" class="mlt-dot'+(i===page?' is-on':'')+(sm?' is-small':'')+'" data-p="'+i+'" aria-label="Page '+(i+1)+' of '+P+'"'+(i===page?' aria-current="true"':'')+'></button>';}
 dots.innerHTML=P>1?h:'';}
function turn(n){page=n;apply(true);var r=dir.getBoundingClientRect();if(r.top<0)go(dir);}
fbs.forEach(function(b){b.addEventListener('click',function(){area=b.getAttribute('data-area');q.value='';apply();});});
q.addEventListener('input',function(){area='all';apply();});
prev.addEventListener('click',function(){turn(page-1);});next.addEventListener('click',function(){turn(page+1);});
dots.addEventListener('click',function(e){var d=e.target.closest('.mlt-dot');if(d)turn(+d.getAttribute('data-p'));});
[].forEach.call(dir.querySelectorAll('.mlt-reset'),function(b){b.addEventListener('click',function(){q.value='';area='all';apply();});});
window.addEventListener('resize',function(){var c=per();if(c!==cols){cols=c;apply(true);}});cols=per();
[].forEach.call(root.querySelectorAll('.mlt-atile'),function(b){b.addEventListener('click',function(){q.value='';area=b.getAttribute('data-area');apply();go(top);});});
apply();
/* hero search suggestions: on focus the suggested searches; while typing up to 2 areas and 6 talks (names starting with
   the words first) and "See all n results"; arrow keys move, Enter picks, Escape closes; a talk opens in a new tab */
var sug=document.getElementById('mlt-hsug'),TRY=@@TRY@@,opts=[],act=-1,
 SVG='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
 talks=items.map(function(li){return {n:li.querySelector('.mlt-dt').textContent,s:norm(li.getAttribute('data-s')),u:li.querySelector('a').href,a:li.getAttribute('data-area')};}),
 areas=fbs.filter(function(b){return b.getAttribute('data-area')!=='all';}).map(function(b){return {k:b.getAttribute('data-area'),n:b.querySelector('span').textContent,c:b.querySelector('b').textContent,t:b.style.getPropertyValue('--tone')};}),
 aname={};areas.forEach(function(a){aname[a.k]=a.n;});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function hl(n,raw){var i=n.toLowerCase().indexOf(raw.toLowerCase());return i<0?esc(n):esc(n.slice(0,i))+'<mark>'+esc(n.slice(i,i+raw.length))+'</mark>'+esc(n.slice(i+raw.length));}
function row(i,inner){return '<div class="mlt-sug__o" role="option" id="mlt-hsug-'+i+'" data-i="'+i+'" aria-selected="false">'+inner+'</div>';}
function close(){sug.hidden=true;hq.setAttribute('aria-expanded','false');hq.removeAttribute('aria-activedescendant');act=-1;}
function render(){var raw=hq.value.trim(),t=norm(raw),h='',o=[];
 if(!t){h+='<p class="mlt-sug__h">Suggested searches</p>';TRY.forEach(function(s){o.push({k:'q',v:s});h+=row(o.length-1,SVG+'<span>'+esc(s)+'</span>');});}
 else{var as=areas.filter(function(a){return norm(a.n).indexOf(t)!==-1;}).slice(0,2),
   ts=talks.filter(function(x){return x.s.indexOf(t)!==-1;}).sort(function(a,b){return (norm(a.n).indexOf(t)===0?0:1)-(norm(b.n).indexOf(t)===0?0:1);});
  if(as.length){h+='<p class="mlt-sug__h">Areas</p>';as.forEach(function(a){o.push({k:'a',v:a.k});h+=row(o.length-1,'<i style="--tone:'+esc(a.t)+'"></i><span>'+hl(a.n,raw)+'</span><small>'+esc(a.c)+' topics</small>');});}
  if(ts.length){h+='<p class="mlt-sug__h">Talks</p>';ts.slice(0,6).forEach(function(x){o.push({k:'u',v:x.u});h+=row(o.length-1,'<span>'+hl(x.n,raw)+'</span><small>'+esc(aname[x.a])+'</small>');});
   o.push({k:'all',v:raw});h+=row(o.length-1,SVG+'<span><b>See all '+ts.length+(ts.length===1?' result':' results')+' for “'+esc(raw)+'”</b></span>');}
  else{o.push({k:'ask'});h+=row(o.length-1,'<span>No talk matches “'+esc(raw)+'”. <b>Ask us about this topic</b></span>');}}
 opts=o;act=-1;sug.innerHTML=h;sug.hidden=false;hq.setAttribute('aria-expanded','true');hq.removeAttribute('aria-activedescendant');}
function pick(i){var o=opts[i];if(!o)return;close();
 if(o.k==='u'){window.open(o.v,'_blank','noopener');return;}
 if(o.k==='a'){q.value='';area=o.v;apply();go(top);return;}
 if(o.k==='ask'){go(document.getElementById('mlt-enquire'));return;}
 if(o.k==='q')hq.value=o.v;q.value=o.v;area='all';apply();go(top);}
function move(d){if(!opts.length)return;act=(act+d+opts.length)%opts.length;
 [].forEach.call(sug.querySelectorAll('.mlt-sug__o'),function(el,i){el.setAttribute('aria-selected',i===act?'true':'false');if(i===act&&el.scrollIntoView)el.scrollIntoView({block:'nearest'});});
 hq.setAttribute('aria-activedescendant','mlt-hsug-'+act);}
hq.addEventListener('input',render);hq.addEventListener('focus',render);hq.addEventListener('click',function(){if(sug.hidden)render();});
hq.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){e.preventDefault();if(sug.hidden)render();move(1);}else if(e.key==='ArrowUp'){e.preventDefault();move(-1);}
 else if(e.key==='Escape'){close();}else if(e.key==='Enter'&&act>-1&&!sug.hidden){e.preventDefault();pick(act);}});
sug.addEventListener('mousedown',function(e){e.preventDefault();});
sug.addEventListener('click',function(e){var el=e.target.closest('.mlt-sug__o');if(el)pick(+el.getAttribute('data-i'));});
hq.addEventListener('blur',function(){setTimeout(close,150);});
hq.form.addEventListener('submit',function(e){e.preventDefault();close();q.value=hq.value;area='all';apply();go(top);});
[].forEach.call(root.querySelectorAll('.mlt-try button'),function(b){b.addEventListener('click',function(){hq.value=b.getAttribute('data-q');q.value=hq.value;area='all';apply();go(top);});});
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

JS = JS.replace('@@TRY@@', json.dumps(TRY))
CSS = (ks.base_css(x, V, [], fonts=("Inter", "Plus Jakarta Sans")) + OWN + ks.footer_css(x, accent="#1554C9")
       + "body:has(.mlt-page) #colophon{display:none!important}\n")   # the site's one-line footer: the page has the global one
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@700;800&amp;display=swap">\n')

# three Elementor widgets (ks.write_el_page's layout), with data-faq="0" on the first wrapper (no FAQ: the mock-ups)
assert "@@" not in CSS
assert "transition:all" not in OWN and "100vw" not in OWN, "craft rules C8 / C12"
wrap = lambda secs, a="": f'<div class="{x}-page"{a}>\n' + "\n".join(secs) + "\n</div>"
page = (FONTS + f"<style>{CSS.strip()}</style>\n" + wrap(SEC, ' data-faq="0"')
        + "\n<!--kti:el:shortcode-->\n" + wrap([ENQ]) + "\n<!--kti:el:html-->\n" + wrap([FOOT]) + "\n" + JS + "\n")
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", page)
assert len(parts) == 3 and parts[1].count("[forminator_form") == 1 and "[forminator_form" not in parts[0] + parts[2]
size = ks._guard_write(OUT, page)
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert not re.search(r"USD|\$\d|knowlesti\.sg/(?!\")|www\.knowlesti|knowlessti|50,000", body), "a price, another domain or a mock-up slip"
assert not re.search(r"\bml-|kaf-|klw-", page), "no leadership classes"
# content-rules.md → Words that read as machine-made: only the checklist's fixed KTI tagline and the global footer's
# fixed words (shared/rules/footer.md) may carry them
words = re.findall(r"\b(elevat\w*|unlock|unleash|empower\w*|seamless|effortless|cutting-edge|world-class|transformative|holistic|synergy|leverage|robust)\b",
                   body.replace("Empowering Potential.<br>Elevating Performance.", "").replace(FOOT, ""), re.I)
assert not words, words
print(f"{OUT}: {size} bytes · {N} talks in {K} areas · form {FORM_ID} · {len(SEC) + 1} sections "
      f"({', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', page))})")
