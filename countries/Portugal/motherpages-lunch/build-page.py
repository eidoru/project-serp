#!/usr/bin/env python3
"""Portugal · Lunch mother page ("Lunch & Learn Talks in Portugal") · builder (Tweaks 1, 2026-12-08).

Built from the page's OWN mock-ups (user, 2026-12-08): templates/template-1.png, template-2.png (slices in
templates/sections/) give the structure and the look; the checklist is
products/motherpages-lunch/rules/lunch-mother-checklist.md. No kti_mother, no leadership page.
  * words: section-map.md (approved 2026-12-08) · talks: talk-catalogue.md (the build's only source of talks)
  * look: DESIGN.md → Build values (VARS) and Areas · site facts: ../DOMAIN.md
  * finish: shared/rules/design-rules.md → Craft rules C1–C15 (spacing scale, radii, one easing, focus rings, 52px
    buttons with unwrapped labels) and U37 (no two neighbouring sections share a background)
  * Tweaks 1 (user, 2026-12-08), review-notes.md: the hero without its tiles, the photo filling the hero's right half ·
    8 areas (the catalogue's 16 merged) · every section a full-width band with square edges (no floating panels) · the
    library, the customised-topic section, the facts and the card beside the form as options A/B/C · the enquiry
    FORM (Forminator 9336, the shortcode widget) · the global KTI footer in the page (the site's own footer is one line)
  * base CSS from shared/tools/kti_starter.py; meaning icons SVG Style D from shared/tools/kti_cardart.py
    (shared/icons/), UI glyphs one 2px line family (C11)
The page is three Elementor widgets: HTML (style + sections) · shortcode (Get in Touch with [forminator_form]) · HTML
(the footer + the script). Writes the paste (shared/tools/.bridge/out/portugal-motherpages-lunch.html): the website is
the only saved copy (shared/PIPELINE.md → Saving).

  python3 -I countries/Portugal/motherpages-lunch/build-page.py [out.html]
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
V = D["VARS"]
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
CUSTOM = S.url("customized page")
LOGO = S.field("site logo").strip().split()[0]
PHONE, TEL = "+65 6714 6663", "+6567146663"   # the hub's number, the only one on the site (DOMAIN.md → Contact details)
DOMAIN_TEXT = S.field("footer domain link text")
FORM_ID = S.number("enquiry form id")
ENQ = "#mlt-enquire"
NB = "&nbsp;"
x = "mlt"

# ---------------------------------------------------------------- the talks (talk-catalogue.md)
SRC = {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "talk-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    k = re.search(r'Key (\w+) · Chip "([^"]+)"', blk).group(1)
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    SRC[k] = [dict(name=r[0], url=SITE + r[1].strip("`").rstrip("/") + "/") for r in rows]   # the canonical URL
    assert len(SRC[k]) == int(m.group(2)), head_
N = sum(len(v) for v in SRC.values())
assert (N, len(SRC)) == (232, 16), (N, len(SRC))
NPLUS = f"{N // 10 * 10}+"
# Tweaks 1 (user, 2026-12-08: "Reduce the amount of categories. The mock-up categories are only a reference and guide"):
# the catalogue's 16 areas shown as 8 (products/motherpages-lunch/LUNCH-MOTHER-PAGE.md → 3a); talk-catalogue.md keeps
# its 16 as the source. (name, short label, icon, tone: icon fills and marks only, never text)
GROUPS = [("Leadership & Management", "Leadership", "people", "#E8A21A", ["leadership"]),
          ("Communication & Relationships", "Communication", "chat", "#14A3A0", ["communication", "feedback", "networking"]),
          ("Productivity & Time", "Productivity", "clock", "#E8571E", ["productivity"]),
          ("Business, Projects & Technology", "Business & Tech", "clipboard", "#1D4ED8", ["project", "technology", "finance"]),
          ("Learning, Thinking & Creativity", "Learning", "bulb", "#7C4DDB", ["learning", "creativity"]),
          ("Mindset & Well-being", "Well-being", "heart", "#D63A7A", ["mindset", "wellbeing"]),
          ("Workplace, HR & Compliance", "Workplace & HR", "shield-check", "#0F4B73", ["hr", "compliance"]),
          ("Sales & Customer Service", "Sales & Service", "headset", "#22A15A", ["sales", "customer"])]
assert sorted(k for g in GROUPS for k in g[4]) == sorted(SRC)
AREAS = [dict(key=f"a{i + 1}", name=n, chip=c, icon=icn, tone=tn,
              talks=sorted((t for k in keys for t in SRC[k]), key=lambda t: t["name"].lower()))
         for i, (n, c, icn, tn, keys) in enumerate(GROUPS)]
assert sum(len(a["talks"]) for a in AREAS) == N and len({t["url"] for a in AREAS for t in a["talks"]}) == N
K = len(AREAS)

e = lambda s: _h.escape(s, quote=False)
ea = lambda s: _h.escape(s, quote=True)

# ---------------------------------------------------------------- icons
def art(name, tone, size=44, cls="", white=False):
    """A meaning icon (SVG Style D) in the tone; white=True: a white glyph for a solid disc of that tone (U35)."""
    g, g2, d = (("#FFFFFF", ca.mix(tone, "#FFFFFF", .55), tone) if white else (tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF"))
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, d)}</svg>')

LINE = {   # UI glyphs only (C11): one 2px line family
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
}
def ic(name, size=20, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{LINE[name]}</svg>')

BARS = ('<svg class="mlt-bars" viewBox="0 0 120 90" aria-hidden="true" focusable="false">'
        '<rect x="6" y="62" width="18" height="24" rx="3" fill="#B9E1F5"/><rect x="32" y="50" width="18" height="36" rx="3" fill="#14A3A0"/>'
        '<rect x="58" y="36" width="18" height="50" rx="3" fill="#22A15A"/><rect x="84" y="20" width="18" height="66" rx="3" fill="#E8A21A"/>'
        '<path d="M8 48C40 44 72 30 104 8" fill="none" stroke="#053769" stroke-width="3.5" stroke-linecap="round"/>'
        '<path d="M92 6l13 1-6 11" fill="none" stroke="#053769" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ---------------------------------------------------------------- photos (section-map.md → Photo slots; stand-ins)
PH = {"IMG-01": ("2026/11/lisbon_office_meeting_with_castle_view", 6639),
      "IMG-02": ("2026/11/lisbon_panorama_with_castle_and_tagus_river", 6641),
      "IMG-04": ("2026/11/lisbon_office_presentation_with_river_views", 6640)}   # help option C (Tweaks 1)
def pic(slot, cls, pos, sizes, hero=False):
    base, mid = PH[slot]
    src = f"{UP}{base}.webp"
    srcset = ", ".join([f"{UP}{base}-768x432.webp 768w", f"{UP}{base}-1024x576.webp 1024w",
                        f"{UP}{base}-1536x864.webp 1536w", f"{src} 1672w"])
    load = 'fetchpriority="high" decoding="async"' if hero else 'loading="lazy" decoding="async"'
    return (f'<figure class="{x}-img {cls}" data-img="{slot}"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{src}" srcset="{srcset}" sizes="{sizes}" alt="" data-standin="{mid}" width="1672" height="941" {load} '
            f'style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></picture></figure>')

def opt(k, lab):
    return f'<p class="{x}-opt">Option {k} · {lab}</p>'

SEC = []
def sec(sid, body, bg):
    SEC.append(f'<section id="{x}-{sid}" class="{x}-section {x}-{sid} {x}-bg--{bg}">{body}</section>')

# ================================================================ 1 HERO (white; the photo fills the right half, edge to edge)
# Tweaks 1: "Remove the decorative background in the hero, resize the hero image to span the height … the width of the
# right section of the hero" → no azulejo tiles, no gradient; the photo is the right half of the band, top to bottom
sec("hero", f'''<div class="{x}-wrap {x}-hero__grid">
<div class="{x}-hero__copy">
<p class="{x}-pill">Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <span>in {COUNTRY}</span></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__intro">Choose from {N}{NB}practical lunch &amp; learn topics in {K}{NB}areas, 60{NB}to{NB}90{NB}minutes each, that inform, inspire and give your team ideas they can use at work.</p>
<form class="{x}-hsearch" role="search"><label class="{x}-sr" for="{x}-hq">Search all {N} lunch talks</label>{ic("search", 20, x + "-hsearch__ic")}<input id="{x}-hq" type="search" placeholder="Search topics or keywords…" autocomplete="off"><button type="submit" aria-label="Search the topics">{ic("search", 22)}</button></form>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a><a class="{x}-btn {x}-btn--line" href="{ENQ}">Request a Proposal</a></div>
</div></div>
{pic("IMG-01", x + "-hero__img", "50% 40%", "(max-width:767px) 1px, 50vw", hero=True)}''', "white")

# ================================================================ 2 AREA STRIP (a pale band; 8 areas)
tiles = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" '
                f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics">{art(a["icon"], a["tone"], 40)}<span>{e(a["chip"])}</span>'
                f'<small>{len(a["talks"])}{NB}topics</small></button></li>' for a in AREAS)
sec("areas", f'<div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2><ul class="{x}-strip">{tiles}</ul></div>', "pale")

# ================================================================ 3 THE LIBRARY (white band) · Tweaks 1: "Redo the Library design … intuitive to
# use and does not look visually dense" → three options on one engine (an area filter, a search, a page at a time):
#  A · area list: the areas down the left, numbered talk cards in columns of 8 (the Nigeria leadership list, which the
#      user chose for Mauritius on 2026-12-08), 24 a page
#  B · tabs and rows: the areas as tabs, the talks as plain rows in two columns with their area, 12 a page
#  C · search first: a large search field, area chips, a few talk cards (3 × 3) a page
ds = lambda t, a: f'{ea(t["name"].lower().replace(chr(8217), chr(39)))} {ea(a["chip"].lower())} {ea(a["name"].lower())}'
EMPTY = f'<p class="{x}-empty" hidden>No topic matches your search. <button type="button" class="{x}-reset">Show all {N}{NB}topics</button></p>'
def directory(kind):
    long_ = kind == "A"
    fbs = (f'<li><button type="button" class="{x}-fb is-on" data-area="all" aria-pressed="true">{art("layers", "#053769", 22)}<span>All topics</span><b>{N}</b></button></li>'
           + "".join(f'<li><button type="button" class="{x}-fb" data-area="{a["key"]}" aria-pressed="false" style="--tone:{a["tone"]}">{art(a["icon"], a["tone"], 22)}'
                     f'<span>{e(a["name"] if long_ else a["chip"])}</span><b>{len(a["talks"])}</b></button></li>' for a in AREAS))
    rows = "".join(f'<li data-area="{a["key"]}" data-s="{ds(t, a)}" style="--tone:{a["tone"]}">'
                   + kb.ext(t["url"], (f'<span class="{x}-dn">00</span>' if long_ else f'<small class="{x}-da">{e(a["chip"])}</small>')
                            + f'<span class="{x}-dt">{e(t["name"])}</span>{ic("arrow", 16)}') + '</li>'
                   for a in AREAS for t in a["talks"])
    ph = "Search the topics…" if kind != "C" else f"Search {N} topics, e.g. time, stress, feedback…"
    return (f'<div class="{x}-dir {x}-d{kind}"><label class="{x}-lsearch {x}-dir__search">{ic("search", kind == "C" and 22 or 18)}'
            f'<span class="{x}-sr">Search the {N} topics</span><input class="{x}-dir__q" type="search" placeholder="{ph}" autocomplete="off"></label>'
            f'<ul class="{x}-dir__side" aria-label="Talk areas">{fbs}</ul>'
            f'<div class="{x}-dir__main"><ol class="{x}-dir__list" aria-label="Lunch talks">{rows}</ol>{EMPTY}'
            f'<div class="{x}-dir__foot"><p class="{x}-dir__count" aria-live="polite"></p><div class="{x}-dir__pager">'
            f'<button type="button" class="{x}-pg" data-go="-1" aria-label="Previous page">{ic("arrow", 18)}</button>'
            f'<span class="{x}-dir__dots" role="group" aria-label="Pages of topics"></span>'
            f'<button type="button" class="{x}-pg" data-go="1" aria-label="Next page">{ic("arrow", 18)}</button></div></div></div></div>')
sec("topics", f'''<div class="{x}-wrap">
<div class="{x}-libhead"><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics ({N})</h2>
<p class="{x}-lead">Pick an area or search, then open any talk to see what it covers.</p></div>
{opt("A", "area list and numbered cards")}{directory("A")}
{opt("B", "tabs and rows")}{directory("B")}
{opt("C", "search first, a few cards at a time")}{directory("C")}
</div>''', "white")

# ================================================================ 4 THE CUSTOMISED-TOPIC SECTION · Tweaks 1: "Redo the Customized topic section"
HELP = [("people", "#E8A21A", "Can’t find the right topic?", "Tell us what you’re looking for and we’ll recommend talks that fit your team’s goals.",
         ENQ, "Ask for a recommendation"),
        ("gears", "#14A3A0", "Need a customised topic?", "We tailor the content, examples and activities to your industry and context.",
         CUSTOM, "Explore Customised Training"),
        ("calendar", "#E8571E", "Ready to bring learning to your team?", "We help you plan and deliver a lunch &amp; learn that fits your team’s week.",
         ENQ, "Plan a session")]
CBTN = lambda cls: kb.ext(CUSTOM, f'Explore Customised Training{ic("arrow", 18, x + "-btn__arrow")}', f"{x}-btn {cls}")
def hlink(href, inner, cls):
    return kb.ext(href, inner, cls) if href.startswith("http") else f'<a class="{cls}" href="{href}">{inner}</a>'
# A · split band: a deep navy half with the offer and the button | the three needs as rows on the pale half
rowsA = "".join(f'<li style="--tone:{t}">' + hlink(h_, f'<span class="{x}-hA__ic">{art(i, t, 40)}</span><span class="{x}-hA__t"><b>{h}</b><span>{p}</span></span>{ic("arrow", 20)}', f"{x}-hA__row")
                + '</li>' for i, t, h, p, h_, _ in HELP)
HELP_A = (f'<div class="{x}-hA"><div class="{x}-wrap {x}-hA__grid"><div class="{x}-hA__lead"><p class="{x}-eyebrow">Tailored to your team</p>'
          f'<h2 class="{x}-h2">A talk made for your team</h2><p>Tell us your goals and we shape a lunch &amp; learn around them: your industry, your examples, your time slot.</p>'
          f'{CBTN(x + "-btn--white")}</div><ul class="{x}-hA__rows">{rowsA}</ul></div></div>')
# B · three cards, the middle one raised and dark with the button
def bside(i, t, h, p, href, cue):
    return (f'<li style="--tone:{t}">' + hlink(href, f'<span class="{x}-hB__top">{art(i, t, 56)}</span><span class="{x}-hB__t"><b>{h}</b>'
            f'<span>{p}</span><span class="{x}-cue">{cue}{ic("arrow", 18)}</span></span>', f"{x}-hB__card {x}-box {x}-lift") + '</li>')
i_, t_, h_, p_, _, _ = HELP[1]
HELP_B = (f'<div class="{x}-wrap"><h2 class="{x}-sr">How we can help</h2><ul class="{x}-hB">{bside(*HELP[0])}'
          f'<li style="--tone:{t_}"><div class="{x}-hB__main"><span class="{x}-hB__mtop"><span class="{x}-hB__mic">{art(i_, t_, 56)}</span></span>'
          f'<div class="{x}-hB__mt"><span class="{x}-hB__tag">Tailored to your team</span><b>{h_}</b><p>{p_}</p>{CBTN(x + "-btn--white")}</div></div></li>'
          f'{bside(*HELP[2])}</ul></div>')
# C · photo and needs: a photo fills the left half (the hero's mirror), the three needs and the button on the right
needsC = "".join(f'<li style="--tone:{t}"><span class="{x}-hC__ic">{art(i, t, 32)}</span><span><b>{h}</b>{p} '
                 + hlink(href, f'{cue}{ic("arrow", 16)}', f"{x}-hC__go") + '</span></li>' for i, t, h, p, href, cue in HELP if href == ENQ)
HELP_C = (f'<div class="{x}-hC">{pic("IMG-04", x + "-hC__img", "50% 45%", "(max-width:767px) 1px, 50vw")}<div class="{x}-wrap {x}-hC__grid"><div class="{x}-hC__copy">'
          f'<p class="{x}-eyebrow">Tailored to your team</p><h2 class="{x}-h2">Need a topic made for your team?</h2>'
          f'<p class="{x}-lead">{HELP[1][3]}</p>{CBTN(x + "-btn--fill")}<ul class="{x}-hC__needs">{needsC}</ul></div></div></div>')
sec("help", f'''<div class="{x}-wrap">{opt("A", "split band")}</div>{HELP_A}
<div class="{x}-wrap">{opt("B", "the middle card raised")}</div>{HELP_B}
<div class="{x}-wrap">{opt("C", "photo and the three needs")}</div>{HELP_C}''', "blue")

# ================================================================ 5 FACTS (a deep navy band; published figures only: section-map.md Q5)
# Tweaks 1: "The 7 icon bands should be redone as well" → the four figures and the three phrases apart, three options
FIGS = [("book", "#7FC4F0", NPLUS, "Lunch &amp; learn topics"), ("clock", "#F5914B", "60–90", "Minutes a session"),
        ("bank", "#F5B82E", "500+", "Organisations trained"), ("map-pin", "#5FD08A", "10+", f"Locations across {COUNTRY}")]
PHR = ["Onsite, online or blended", "Presented by industry experts", "Practical and relevant"]
phr = lambda cls: f'<ul class="{cls}">' + "".join(f'<li>{ic("check", 18)}{p}</li>' for p in PHR) + '</ul>'
# A · bento: the topic count as one big tile, the other figures and the phrases as smaller tiles round it
FACT_A = (f'<ul class="{x}-fA"><li class="{x}-fA__big"><span class="{x}-fA__ic">{art("book", "#7FC4F0", 56)}</span><b>{NPLUS}</b>'
          f'<span>Lunch &amp; learn topics in {K}{NB}areas</span></li>'
          + "".join(f'<li style="--tone:{t}"><span class="{x}-fA__dot">{art(i, "#0A1E3C", 24)}</span><b>{big}</b><span>{lb}</span></li>' for i, t, big, lb in FIGS[1:])
          + f'<li class="{x}-fA__phr">{phr(x + "-fA__list")}</li></ul>')
# B · big figures on one line, a short colour rule over each, the phrases as one line of ticks under a rule
FACT_B = (f'<ul class="{x}-fB">' + "".join(f'<li style="--tone:{t}"><b>{big}</b><span>{lb}</span></li>' for i, t, big, lb in FIGS)
          + f'</ul>{phr(x + "-fB__phr")}')
# C · a heading and the phrases on the left, four white figure cards on the right
FACT_C = (f'<div class="{x}-fC"><div class="{x}-fC__copy"><p class="{x}-eyebrow">At a glance</p><h2 class="{x}-h2">Learning that fits the working day</h2>'
          f'<p>One hour over lunch, at your office or online, with a trainer who knows the subject.</p>{phr(x + "-fC__phr")}</div>'
          f'<ul class="{x}-fC__grid">' + "".join(f'<li style="--tone:{t}"><span class="{x}-fC__ic">{art(i, "#0A1E3C", 26)}</span><b>{big}</b><span>{lb}</span></li>' for i, t, big, lb in FIGS)
          + '</ul></div>')
sec("facts", f'''<div class="{x}-wrap"><h2 class="{x}-sr">Lunch talks at a glance</h2>
{opt("A", "bento tiles")}{FACT_A}
{opt("B", "big figures in a row")}{FACT_B}
{opt("C", "heading and figure cards")}{FACT_C}</div>''', "navy")

# ================================================================ GET IN TOUCH (warm sand band; the FORM: the shortcode widget)
# Tweaks 1: "use an actual form instead of the one on the mock-up" → Forminator 9336 (our fields: shared/rules/forms.md);
# the mock-up's three badges left out (the user called them unnecessary on Mauritius, 2026-12-08). "Redo the side card
# beside the enquiry form" → options: A beside the form, B and C under it at the same width, for comparison
CONTACT = [("smartphone", "Call us", f'<a href="tel:{TEL}">{PHONE.replace(" ", NB)}</a>'),
           ("envelope", "Email us", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'),
           ("globe", "Website", kb.ext(SITE + "/", DOMAIN_TEXT))]
HP_P = "Questions about topics, formats or tailoring a talk? Our team will gladly help."
STEPS = [("Tell us about your team", "Your goals, the group and the dates you have in mind."),
         ("Get suitable topics", "We reply within 1 working day with talks that fit."),
         ("Plan the session", "We agree the format, length and venue with you.")]
# A · navy card: contact rows, then what happens next
HP_A = (f'<div class="{x}-hpA"><p class="{x}-eyebrow">Talk to us</p><h3>We’re here to help</h3><p>{HP_P}</p>'
        f'<ul class="{x}-hpA__ct">' + "".join(f'<li><span class="{x}-ci">{art(i, "#7FC4F0", 24)}</span><span><small>{lb}</small>{a}</span></li>' for i, lb, a in CONTACT)
        + f'</ul><p class="{x}-hpA__h">What happens next</p><ol class="{x}-steps">' + "".join(f'<li><span><b>{h}.</b> {p}</span></li>' for h, p in STEPS)
        + '</ol></div>')
# B · photo card: the Lisbon panorama, the words and contacts over its darkened foot
HP_B = (f'<div class="{x}-hpB">{pic("IMG-02", x + "-hpB__img", "50% 60%", "(max-width:767px) 1px, 600px")}'
        f'<span class="{x}-hpB__mark"><img src="{LOGO}" alt="" width="32" height="32" loading="lazy" decoding="async">Knowles Training Institute</span>'
        f'<div><h3>We’re here to help</h3><p>{HP_P}</p><ul class="{x}-hpB__ct">'
        + "".join(f'<li><span class="{x}-ci">{art(i, "#FFFFFF", 22)}</span>{a}</li>' for i, lb, a in CONTACT) + '</ul></div></div>')
# C · light card: three numbered steps, three contact buttons, the bar chart and the KTI mark
CB = [("smartphone", "Call", f"tel:{TEL}"), ("envelope", "Email", "mailto:contact@knowlesti.sg"), ("globe", "Website", SITE + "/")]
HP_C = (f'<div class="{x}-hpC {x}-box"><h3>We’re here to help</h3><p>{HP_P}</p><ol class="{x}-hpC__steps">'
        + "".join(f'<li style="--tone:{tn}"><span>{n + 1}</span><div><b>{h}</b><p>{p}</p></div></li>' for n, ((h, p), tn) in enumerate(zip(STEPS, ["#C2410C", "#1736A8", "#15803D"])))
        + f'</ol><div class="{x}-hpC__btns">'
        + "".join((kb.ext(u, f'{art(i, "#1736A8", 28)}{lb}') if u.startswith("http") else f'<a href="{u}">{art(i, "#1736A8", 28)}{lb}</a>') for i, lb, u in CB)
        + f'</div><div class="{x}-brand">{BARS}<span class="{x}-mark"><img src="{LOGO}" alt="" width="48" height="48" loading="lazy" decoding="async"><span><b>Knowles</b>Training Institute</span></span></div>'
        f'<em class="{x}-tagline">Empowering Potential. Elevating Performance.</em></div>')
ENQS = f"""<section id="{x}-enquire" class="{x}-section {x}-enquire {x}-bg--sand"><div class="{x}-wrap {x}-enq__grid">
<div class="{x}-box {x}-ecard"><p class="{x}-eyebrow">Plan a lunch talk</p><h2 class="{x}-h2 {x}-h2--xl">Get in Touch</h2>
<p class="{x}-ecard__p">Tell us about your team and the topics you have in mind. We reply within 1{NB}working day.</p>
<div class="{x}-form">[forminator_form id="{FORM_ID}"]</div>
<p class="{x}-note">We use your details only to answer this enquiry.</p></div>
<aside class="{x}-hp">{opt("A", "navy card with next steps")}{HP_A}</aside>
</div><div class="{x}-wrap {x}-hpalt"><div>{opt("B", "photo card")}{HP_B}</div><div>{opt("C", "light card with steps and buttons")}{HP_C}</div></div></section>"""

# ================================================================ the global KTI footer (Tweaks 1: "Use the global kti site-wide footer … If the
# domain does not have it, import it"): the site's footer is one © line, so the page carries the global footer
# (shared/rules/footer.md, kti_starter.site_footer) and hides the site's line on this page only
HUB = S.url("corporate training courses hub")
FCATS = [("Leadership Training", "1916"), ("Communication Skills", "1912"), ("Customer Service", "1914"), ("Mentoring and Coaching", "1917"),
         ("Problem Solving", "19111"), ("Teamwork and Collaboration", "19114"), ("Personal Development", "19110"), ("Conflict Resolution", "1913")]
FOOT = ks.site_footer(x, S, [(n, f"{HUB}#elementor-tab-title-{k}") for n, k in FCATS])

# ---------------------------------------------------------------- CSS (colours from DESIGN.md → VARS, via the wrapper)
# Spacing (C4): 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64. Radii (C5): sections none (Tweaks 1: full-width bands, square
# edges) · boxes 16 · controls 8 · pills 999. Shadows: --sh at rest, one tinted hover. Motion: 200ms, --ease.
OWN = r"""
.mlt-page{background:#fff;color:var(--ink);--n:var(--deep);--hf2:'Roboto Slab',Georgia,serif;--r:16px;--rc:8px;
 --ease:cubic-bezier(.2,.7,.2,1);--sh:0 1px 2px rgba(10,30,60,.06),0 8px 24px rgba(10,30,60,.08);--edge:#DCE6EF;
 --rule:#D7E3EC;font-size:16px;line-height:1.6}
.mlt-page [hidden]{display:none!important}
.mlt-page .mlt-sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:0;padding:0}
.mlt-page .mlt-section{position:relative;padding:64px 0;overflow-x:clip;border-radius:0;margin:0}
.mlt-page .mlt-wrap{max-width:1240px;position:relative;z-index:1}
.mlt-page h1,.mlt-page h2,.mlt-page h3{font-family:var(--hf2)!important;color:var(--deep);font-weight:800;letter-spacing:-.01em;text-wrap:balance}
.mlt-page p{text-wrap:pretty}
/* full-width bands, square edges (Tweaks 1); no two neighbours share one (U37) */
.mlt-page .mlt-bg--white{background:#fff}
.mlt-page .mlt-bg--pale{background:#F1F6FB;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.mlt-page .mlt-bg--blue{background:#E6F0FA}
.mlt-page .mlt-bg--navy{background:var(--deep);color:#DCE8F4}
.mlt-page .mlt-bg--sand{background:#FBF1DF}
/* states (C8) */
.mlt-page a,.mlt-page button{-webkit-tap-highlight-color:transparent}
.mlt-page a:focus-visible,.mlt-page button:focus-visible{outline:2px solid var(--blue);outline-offset:2px;border-radius:var(--rc)}
.mlt-page .mlt-bg--navy a:focus-visible,.mlt-page .mlt-bg--navy button:focus-visible{outline-color:#fff}
.mlt-page .mlt-box{background:#fff;border:1px solid var(--edge);border-radius:var(--r);box-shadow:var(--sh)}
.mlt-page .mlt-lift{transition:transform .2s var(--ease),box-shadow .2s var(--ease),border-color .2s var(--ease)}
.mlt-page .mlt-lift:hover{transform:translateY(-3px);border-color:color-mix(in srgb,var(--tone) 40%,#fff);box-shadow:0 1px 2px rgba(10,30,60,.06),0 14px 28px color-mix(in srgb,var(--tone) 28%,transparent)}
.mlt-page .mlt-lift:active{transform:translateY(1px)}
.mlt-page .mlt-eyebrow{color:var(--blue);font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:13px;line-height:1.4;margin:0 0 8px}
.mlt-page .mlt-bg--navy .mlt-eyebrow{color:var(--sky)}
.mlt-page .mlt-h2{font-size:clamp(30px,3.2cqi,42px)!important;line-height:1.15;margin:0 0 8px}
.mlt-page .mlt-lead{color:var(--muted);font-size:17px;margin:0;max-width:65ch}
.mlt-page .mlt-opt{margin:64px 0 16px;font-size:13px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#C2410C}
.mlt-page .mlt-libhead+.mlt-opt,.mlt-page .mlt-sr+.mlt-opt,.mlt-page .mlt-wrap>.mlt-opt:first-child{margin-top:0}
.mlt-page .mlt-bg--navy .mlt-opt{color:#F5B82E}
/* buttons (C7): 52px, one filled style, the second outlined; labels never wrap */
.mlt-page .mlt-btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:52px;padding:12px 24px;border-radius:var(--rc);font-weight:700;font-size:17px;line-height:1.2;white-space:nowrap;cursor:pointer;transition:background-color .2s var(--ease),color .2s var(--ease),transform .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-btn--fill{background:var(--navy);color:#fff!important;box-shadow:0 8px 20px -12px rgba(5,55,105,.8)}
.mlt-page .mlt-btn--fill:hover{background:var(--deep);transform:translateY(-2px)}
.mlt-page .mlt-btn--line{background:#fff;color:var(--navy)!important;box-shadow:inset 0 0 0 2px var(--navy)}
.mlt-page .mlt-btn--line:hover{background:var(--band);transform:translateY(-2px)}
.mlt-page .mlt-btn--white{background:#fff;color:var(--deep)!important}
.mlt-page .mlt-btn--white:hover{background:var(--sky);transform:translateY(-2px)}
.mlt-page .mlt-btn:active{transform:translateY(1px)}
.mlt-page .mlt-btn svg{flex:none;transition:transform .2s var(--ease)}
.mlt-page .mlt-btn:hover .mlt-btn__arrow{transform:translateX(3px)}
/* hero: copy in the left half, the photo the right half of the band, top to bottom */
.mlt-page .mlt-hero{padding:64px 0;min-height:560px;display:flex;align-items:center}
.mlt-page .mlt-hero>.mlt-wrap{width:100%}
.mlt-page .mlt-hero__grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.mlt-page .mlt-hero__copy{min-width:0;padding-right:48px}
.mlt-page .mlt-hero__img{position:absolute;top:0;right:0;bottom:0;width:50%;margin:0;z-index:0}
.mlt-page .mlt-pill{display:inline-block;background:var(--sky);color:var(--deep);font-weight:600;font-size:15px;line-height:1.4;padding:4px 16px;border-radius:999px;margin:0 0 16px}
.mlt-page .mlt-h1{font-size:clamp(36px,4.4cqi,56px)!important;line-height:1.06;margin:0 0 12px}
.mlt-page .mlt-h1 span{display:block}
.mlt-page .mlt-tag{font-family:var(--hf2);font-weight:800;color:var(--gold);font-size:clamp(22px,2.2cqi,28px);margin:0 0 16px;line-height:1.2}
.mlt-page .mlt-hero__intro{font-size:17px;max-width:52ch;margin:0 0 24px}
.mlt-page .mlt-hsearch{display:flex;align-items:center;gap:12px;max-width:540px;height:60px;background:#fff;border:1px solid #C3CFDB;border-radius:var(--rc);padding:0 4px 0 16px;box-shadow:var(--sh);margin:0 0 24px;transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-hsearch__ic{color:var(--muted);flex:none}
.mlt-page .mlt-hsearch input,.mlt-page .mlt-lsearch input{flex:1;min-width:0;border:0!important;outline:0;background:transparent!important;font:400 16px/1.4 var(--bf);color:var(--ink);padding:12px 0!important;box-shadow:none!important;height:auto;margin:0}
.mlt-page .mlt-hsearch button{flex:none;width:52px;height:52px;border:0;border-radius:6px;background:var(--orange);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;transition:background-color .2s var(--ease),transform .2s var(--ease);padding:0}
.mlt-page .mlt-hsearch button:hover{background:#C24E12}
.mlt-page .mlt-hsearch:focus-within,.mlt-page .mlt-lsearch:focus-within{border-color:var(--blue);box-shadow:0 0 0 3px color-mix(in srgb,var(--blue) 18%,transparent)}
.mlt-page .mlt-btns{display:flex;gap:16px;flex-wrap:wrap}
/* area strip: 8 tiles in one row */
.mlt-page .mlt-areas{padding:32px 0}
.mlt-page .mlt-strip{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:12px}
.mlt-page .mlt-strip li{min-width:0}
.mlt-page .mlt-atile{width:100%;height:100%;min-height:128px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:16px 8px;background:#fff;border:1px solid var(--edge);border-radius:12px;font:700 15px/1.25 var(--bf);color:var(--deep);cursor:pointer;text-align:center;transition:transform .2s var(--ease),border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-atile svg{margin:0 0 4px;transition:transform .2s var(--ease)}
.mlt-page .mlt-atile small{font-size:13px;font-weight:500;color:var(--muted)}
.mlt-page .mlt-atile:hover{transform:translateY(-3px);border-color:color-mix(in srgb,var(--tone) 50%,#fff);box-shadow:0 12px 24px -16px color-mix(in srgb,var(--tone) 70%,transparent)}
.mlt-page .mlt-atile:hover svg{transform:scale(1.06)}
/* library: the shared engine; each option its own layout */
.mlt-page .mlt-libhead{margin:0 0 48px;max-width:760px}
.mlt-page .mlt-lsearch{height:52px;display:flex;align-items:center;gap:8px;background:#fff;border:1px solid #C3CFDB;border-radius:var(--rc);padding:0 16px;color:var(--muted);cursor:text;transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-reset{border:0;background:none;padding:0;font:700 16px/1.5 var(--bf);color:var(--blue);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.mlt-page .mlt-empty{margin:0;padding:16px 24px;background:#fff;border:1px dashed #B8CCE0;border-radius:var(--r);font-weight:600}
.mlt-page .mlt-dir__main{min-width:0}
.mlt-page .mlt-dir__list{display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));grid-template-rows:repeat(var(--rows),auto);grid-auto-flow:column}
.mlt-page .mlt-dir__list li{min-width:0}
.mlt-page .mlt-dir__list a{color:var(--deep)!important}
.mlt-page .mlt-dt{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.mlt-page .mlt-dir__list a>svg{flex:none;color:var(--navy);opacity:.4;transition:transform .2s var(--ease),opacity .2s var(--ease)}
.mlt-page .mlt-dir__list a:hover>svg{opacity:1;transform:translateX(3px)}
.mlt-page .mlt-fb{width:100%;display:grid;grid-template-columns:22px minmax(0,1fr) auto;align-items:center;gap:12px;min-height:48px;padding:8px 12px;border:0;border-radius:var(--rc);background:transparent;font:600 15px/1.3 var(--bf);color:var(--deep);text-align:left;cursor:pointer;transition:background-color .2s var(--ease),color .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-fb b{min-width:32px;padding:2px 8px;border-radius:999px;background:var(--band);font-size:13px;font-weight:700;text-align:center;color:var(--muted)}
.mlt-page .mlt-fb:hover{background:var(--band)}
.mlt-page .mlt-fb.is-on{background:var(--navy);color:#fff}
.mlt-page .mlt-fb.is-on b{background:rgba(255,255,255,.16);color:#fff}
.mlt-page .mlt-dir__foot{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:24px}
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
.mlt-page .mlt-pg:disabled{background:#C3CFDB;cursor:default}
/* A · area list and numbered cards (columns of 8) */
.mlt-page .mlt-dA{display:grid;grid-template-columns:288px minmax(0,1fr);gap:16px 32px;align-items:start}
.mlt-page .mlt-dA .mlt-dir__search{grid-column:2;grid-row:1}
.mlt-page .mlt-dA .mlt-dir__side{grid-column:1;grid-row:1/span 2;position:sticky;top:96px;display:flex;flex-direction:column;gap:4px;padding:12px;background:#F5F9FC;border:1px solid var(--edge);border-radius:var(--r)}
.mlt-page .mlt-dA .mlt-dir__main{grid-column:2;grid-row:2}
.mlt-page .mlt-dA .mlt-dir__list{--cols:3;--rows:8;gap:8px 12px}
.mlt-page .mlt-dA .mlt-dir__list a{position:relative;overflow:hidden;display:grid;grid-template-columns:48px minmax(0,1fr) 16px;align-items:center;gap:12px;min-height:56px;height:100%;padding:8px 12px 8px 16px;background:#fff;border:1px solid var(--edge);border-radius:12px;font-size:15px;font-weight:600;line-height:1.35;transition:transform .2s var(--ease),box-shadow .2s var(--ease),border-color .2s var(--ease)}
.mlt-page .mlt-dA .mlt-dir__list a::before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--tone)}
.mlt-page .mlt-dn{padding-right:12px;border-right:1px solid var(--rule);font-family:var(--hf2);font-size:15px;font-weight:800;color:#C2410C;font-variant-numeric:tabular-nums}
.mlt-page .mlt-dA .mlt-dir__list a:hover{transform:translateY(-2px);border-color:color-mix(in srgb,var(--tone) 45%,#fff);box-shadow:0 12px 22px -14px color-mix(in srgb,var(--tone) 60%,transparent)}
/* B · tabs and rows: the areas as pills, the talks as plain rows in two columns */
.mlt-page .mlt-dB{display:flex;flex-direction:column;gap:24px}
.mlt-page .mlt-dB .mlt-dir__search{max-width:480px}
.mlt-page .mlt-dB .mlt-dir__side{display:flex;flex-wrap:wrap;gap:8px;padding:0 0 24px;border-bottom:1px solid var(--rule)}
.mlt-page .mlt-dB .mlt-fb{width:auto;grid-template-columns:20px auto auto;gap:8px;min-height:44px;padding:6px 14px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1px #C3CFDB}
.mlt-page .mlt-dB .mlt-fb svg{width:20px;height:20px}
.mlt-page .mlt-dB .mlt-fb:hover{background:var(--band)}
.mlt-page .mlt-dB .mlt-fb.is-on{background:var(--navy);box-shadow:none}
.mlt-page .mlt-dB .mlt-dir__list{--cols:2;--rows:6;column-gap:64px}
.mlt-page .mlt-dB .mlt-dir__list a{display:grid;grid-template-columns:minmax(0,1fr) auto 16px;grid-template-areas:"t a i";align-items:center;gap:16px;min-height:64px;height:100%;padding:12px 4px;border-bottom:1px solid var(--rule);font-size:16px;font-weight:600;line-height:1.4;transition:color .2s var(--ease),background-color .2s var(--ease)}
.mlt-page .mlt-dB .mlt-dt{grid-area:t}
.mlt-page .mlt-dB .mlt-da{grid-area:a}
.mlt-page .mlt-dB .mlt-dir__list a>svg{grid-area:i}
.mlt-page .mlt-dB .mlt-dir__list a:hover{color:var(--blue)!important;background:#F5F9FC}
.mlt-page .mlt-da{display:inline-flex;align-items:center;gap:6px;font-size:13px;font-weight:600;color:var(--muted);white-space:nowrap}
.mlt-page .mlt-da::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--tone)}
/* C · search first: one big field, chips, 3 × 3 cards */
.mlt-page .mlt-dC{display:flex;flex-direction:column;align-items:center;gap:24px}
.mlt-page .mlt-dC .mlt-dir__search{width:100%;max-width:720px;height:64px;border-radius:999px;padding:0 24px;box-shadow:var(--sh)}
.mlt-page .mlt-dC .mlt-dir__search input{font-size:18px}
.mlt-page .mlt-dC .mlt-dir__side{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;max-width:960px}
.mlt-page .mlt-dC .mlt-fb{width:auto;grid-template-columns:auto auto;gap:8px;min-height:40px;padding:6px 14px;border-radius:999px;background:var(--band);font-size:14px}
.mlt-page .mlt-dC .mlt-fb svg{display:none}
.mlt-page .mlt-dC .mlt-fb b{background:#fff}
.mlt-page .mlt-dC .mlt-fb.is-on{background:var(--navy)}
.mlt-page .mlt-dC .mlt-fb.is-on b{background:rgba(255,255,255,.16)}
.mlt-page .mlt-dC .mlt-dir__main{width:100%;margin-top:8px}
.mlt-page .mlt-dC .mlt-dir__list{--cols:3;--rows:3;grid-auto-flow:row;gap:16px}
.mlt-page .mlt-dC .mlt-dir__list a{display:grid;grid-template-columns:minmax(0,1fr) 16px;grid-template-areas:"a a" "t i";align-content:space-between;gap:12px;min-height:128px;height:100%;padding:20px 24px;background:#fff;border:1px solid var(--edge);border-top:4px solid var(--tone);border-radius:12px;font-family:var(--hf2);font-size:18px;font-weight:700;line-height:1.3;box-shadow:var(--sh);transition:transform .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-dC .mlt-da{grid-area:a;font-family:var(--bf)}
.mlt-page .mlt-dC .mlt-dt{grid-area:t}
.mlt-page .mlt-dC .mlt-dir__list a>svg{grid-area:i;align-self:end}
.mlt-page .mlt-dC .mlt-dir__list a:hover{transform:translateY(-3px);box-shadow:0 16px 28px -16px color-mix(in srgb,var(--tone) 60%,transparent)}
/* customised topic · A split band (navy half | pale half) */
.mlt-page .mlt-help{padding:64px 0}
.mlt-page .mlt-hA{background:linear-gradient(90deg,var(--deep) 50%,transparent 50%)}
.mlt-page .mlt-hA__grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.mlt-page .mlt-hA__lead{padding:64px 64px 64px 0;color:#DCE8F4}
.mlt-page .mlt-hA__lead .mlt-eyebrow{color:var(--sky)}
.mlt-page .mlt-hA__lead .mlt-h2{color:#fff}
.mlt-page .mlt-hA__lead p:not([class]){font-size:17px;margin:0 0 32px;max-width:46ch}
.mlt-page .mlt-hA__rows{display:flex;flex-direction:column;justify-content:center;gap:12px;padding:48px 0 48px 64px}
.mlt-page .mlt-hA__row{display:grid;grid-template-columns:56px minmax(0,1fr) 20px;align-items:center;gap:16px;padding:20px 24px;background:#fff;border:1px solid var(--edge);border-radius:12px;color:var(--ink)!important;transition:transform .2s var(--ease),box-shadow .2s var(--ease),border-color .2s var(--ease)}
.mlt-page .mlt-hA__ic{width:56px;height:56px;border-radius:12px;background:color-mix(in srgb,var(--tone) 12%,#fff);display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-hA__t b{display:block;font-family:var(--hf2);font-size:19px;line-height:1.25;color:var(--deep);margin:0 0 4px}
.mlt-page .mlt-hA__t span{display:block;font-size:15px;line-height:1.5;color:var(--muted)}
.mlt-page .mlt-hA__row>svg{color:var(--navy);transition:transform .2s var(--ease)}
.mlt-page .mlt-hA__row:hover{transform:translateX(4px);border-color:color-mix(in srgb,var(--tone) 45%,#fff);box-shadow:0 12px 24px -16px color-mix(in srgb,var(--tone) 60%,transparent)}
.mlt-page .mlt-hA__row:hover>svg{transform:translateX(3px)}
/* B · three cards, the middle raised and dark */
.mlt-page .mlt-hB{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr) minmax(0,1fr);gap:24px;align-items:center}
.mlt-page .mlt-hB>li{min-width:0;display:flex}
.mlt-page .mlt-hB__card{flex:1;display:flex;flex-direction:column;overflow:hidden;color:var(--ink)!important}
.mlt-page .mlt-hB__top{height:112px;display:flex;align-items:center;justify-content:center;background:color-mix(in srgb,var(--tone) 10%,#fff)}
.mlt-page .mlt-hB__t{flex:1;display:flex;flex-direction:column;padding:24px}
.mlt-page .mlt-hB__t b{font-family:var(--hf2);font-weight:800;font-size:20px;line-height:1.25;color:var(--deep);margin:0 0 8px}
.mlt-page .mlt-hB__t>span:not(.mlt-cue){font-size:16px;line-height:1.55}
.mlt-page .mlt-cue{margin-top:auto;padding-top:16px;display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:15px;color:var(--blue)}
.mlt-page .mlt-cue svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-hB__card:hover .mlt-cue svg{transform:translateX(4px)}
.mlt-page .mlt-hB__main{flex:1;overflow:hidden;display:flex;flex-direction:column;text-align:center;border-radius:20px;background:var(--deep);color:#DCE8F4;box-shadow:0 30px 60px -28px rgba(10,30,60,.7)}
.mlt-page .mlt-hB__mtop{height:160px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,var(--navy) 0%,var(--navy2) 50%,var(--blue) 100%)}
.mlt-page .mlt-hB__mic{width:96px;height:96px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 10px rgba(255,255,255,.18)}
.mlt-page .mlt-hB__mt{flex:1;display:flex;flex-direction:column;align-items:center;gap:8px;padding:24px 32px 32px}
.mlt-page .mlt-hB__tag{display:inline-block;padding:4px 12px;border-radius:999px;background:rgba(185,225,245,.16);color:var(--sky);font-size:13px;font-weight:700;letter-spacing:.04em}
.mlt-page .mlt-hB__main b{font-family:var(--hf2);font-weight:800;font-size:26px;line-height:1.2;color:#fff}
.mlt-page .mlt-hB__main p{margin:0 0 16px;font-size:16px;line-height:1.55;max-width:34ch}
.mlt-page .mlt-hB__main .mlt-btn{margin-top:auto}
/* C · photo and needs (the photo the left half of the band) */
.mlt-page .mlt-hC{position:relative;background:#fff}
.mlt-page .mlt-hC__img{position:absolute;top:0;left:0;bottom:0;width:50%;margin:0;z-index:0}
.mlt-page .mlt-hC__grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.mlt-page .mlt-hC__copy{grid-column:2;padding:64px 0 64px 64px}
.mlt-page .mlt-hC__copy .mlt-lead{margin:0 0 24px}
.mlt-page .mlt-hC__needs{margin:32px 0 0;border-top:1px solid var(--rule)}
.mlt-page .mlt-hC__needs li{display:grid;grid-template-columns:48px minmax(0,1fr);gap:16px;padding:20px 0;border-bottom:1px solid var(--rule);font-size:16px;line-height:1.55}
.mlt-page .mlt-hC__ic{width:48px;height:48px;border-radius:50%;background:color-mix(in srgb,var(--tone) 12%,#fff);display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-hC__needs b{display:block;font-family:var(--hf2);font-size:18px;color:var(--deep);margin:0 0 4px}
.mlt-page .mlt-hC__go{display:flex;width:fit-content;max-width:100%;align-items:center;gap:6px;margin-top:8px;font-weight:700;color:var(--blue)!important}
.mlt-page .mlt-hC__go svg{transition:transform .2s var(--ease)}
.mlt-page .mlt-hC__go:hover svg{transform:translateX(3px)}
/* facts A · bento */
.mlt-page .mlt-fA{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.mlt-page .mlt-fA>li{min-width:0;display:flex;flex-direction:column;gap:4px;padding:24px;border-radius:var(--r);background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12)}
.mlt-page .mlt-fA>li.mlt-fA__big{position:relative;overflow:hidden;grid-column:span 2;grid-row:span 2;justify-content:flex-end;min-height:320px;padding:32px;border:0;background:linear-gradient(135deg,var(--navy) 0%,var(--navy2) 50%,var(--blue) 100%)}
.mlt-page .mlt-fA__ic{position:absolute;top:24px;right:24px;width:96px;height:96px;border-radius:24px;background:rgba(255,255,255,.12);display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-fA__big b{font-family:var(--hf2);font-weight:800;font-size:clamp(64px,7cqi,104px);line-height:.95;color:#fff}
.mlt-page .mlt-fA__big>span:last-child{margin-top:8px;max-width:24ch;font-size:19px;line-height:1.4;color:#E3F1FA}
.mlt-page .mlt-fA__dot{width:44px;height:44px;border-radius:12px;background:var(--tone);display:flex;align-items:center;justify-content:center;margin:0 0 12px}
.mlt-page .mlt-fA>li:not(.mlt-fA__big) b{font-family:var(--hf2);font-weight:800;font-size:40px;line-height:1.05;color:#fff;white-space:nowrap}
.mlt-page .mlt-fA>li:not(.mlt-fA__big)>span:last-child{font-size:16px;line-height:1.4;color:#C9D6EA}
.mlt-page .mlt-fA>li.mlt-fA__phr{justify-content:center}
.mlt-page .mlt-fA__list li,.mlt-page .mlt-fB__phr li,.mlt-page .mlt-fC__phr li{display:flex;align-items:flex-start;gap:8px;padding:6px 0;font-size:15px;line-height:1.4;font-weight:600;color:#fff}
.mlt-page .mlt-fA__list svg,.mlt-page .mlt-fB__phr svg,.mlt-page .mlt-fC__phr svg{flex:none;color:var(--sky)}
/* B · big figures in a row */
.mlt-page .mlt-fB{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:32px}
.mlt-page .mlt-fB li{min-width:0;display:flex;flex-direction:column;gap:8px;padding-top:24px;border-top:1px solid rgba(255,255,255,.16);position:relative}
.mlt-page .mlt-fB li::before{content:"";position:absolute;top:-2px;left:0;width:56px;height:4px;border-radius:2px;background:var(--tone)}
.mlt-page .mlt-fB b{font-family:var(--hf2);font-weight:800;font-size:clamp(44px,5cqi,64px);line-height:1;color:#fff;white-space:nowrap}
.mlt-page .mlt-fB span{font-size:17px;line-height:1.4;color:#C9D6EA}
.mlt-page .mlt-fB__phr{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 48px;margin-top:48px}
/* C · heading and figure cards */
.mlt-page .mlt-fC{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:64px;align-items:center}
.mlt-page .mlt-fC__copy{min-width:0}
.mlt-page .mlt-fC .mlt-h2{color:#fff}
.mlt-page .mlt-fC__copy>p:not([class]){font-size:17px;margin:0 0 24px;max-width:44ch}
.mlt-page .mlt-fC__phr{display:flex;flex-direction:column;gap:4px}
.mlt-page .mlt-fC__grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.mlt-page .mlt-fC__grid li{min-width:0;display:flex;flex-direction:column;gap:4px;padding:24px;border-radius:var(--r);background:#fff}
.mlt-page .mlt-fC__ic{width:48px;height:48px;border-radius:50%;background:var(--tone);display:flex;align-items:center;justify-content:center;margin:0 0 12px}
.mlt-page .mlt-fC__grid b{font-family:var(--hf2);font-weight:800;font-size:40px;line-height:1.05;color:var(--deep);white-space:nowrap}
.mlt-page .mlt-fC__grid span:last-child{font-size:16px;line-height:1.4;color:var(--muted)}
/* get in touch: the form card, the side card options */
.mlt-page .mlt-enq__grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:24px;align-items:stretch}
.mlt-page .mlt-ecard{min-width:0;padding:40px}
.mlt-page .mlt-h2--xl{font-size:clamp(38px,4cqi,52px)!important;line-height:1.1;margin:0 0 12px}
.mlt-page .mlt-ecard__p{font-size:17px;color:var(--muted);margin:0 0 24px}
.mlt-page .mlt-note{font-size:14px;color:var(--muted);text-align:center;margin:16px auto 0;max-width:52ch}
.mlt-page .mlt-hp{min-width:0;display:flex;flex-direction:column}
.mlt-page .mlt-hp>.mlt-opt,.mlt-page .mlt-hpalt .mlt-opt{margin:0 0 12px}
.mlt-page .mlt-hpalt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:48px}
.mlt-page .mlt-hpalt>div{min-width:0;display:flex;flex-direction:column}
.mlt-page .mlt-hpA h3,.mlt-page .mlt-hpB h3,.mlt-page .mlt-hpC h3{font-size:clamp(28px,2.8cqi,36px)!important;line-height:1.1;margin:0 0 12px}
.mlt-page .mlt-ci{flex:none;width:44px;height:44px;border-radius:12px;background:rgba(127,196,240,.14);display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-hpA{flex:1;display:flex;flex-direction:column;padding:32px;border-radius:var(--r);background:var(--deep);color:#DCE8F4}
.mlt-page .mlt-hpA .mlt-eyebrow{color:var(--sky)}
.mlt-page .mlt-hpA h3{color:#fff}
.mlt-page .mlt-hpA>p:not([class]){margin:0 0 24px;font-size:16px;line-height:1.55}
.mlt-page .mlt-hpA__ct{display:flex;flex-direction:column;gap:8px;margin:0 0 24px}
.mlt-page .mlt-hpA__ct li{display:flex;align-items:center;gap:12px;padding:12px;border-radius:12px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1)}
.mlt-page .mlt-hpA__ct li>span:last-child{min-width:0}
.mlt-page .mlt-hpA__ct small{display:block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#A9BDD6}
.mlt-page .mlt-hpA__ct a,.mlt-page .mlt-hpB__ct a{font-weight:700;font-size:17px;color:#fff!important;overflow-wrap:anywhere;transition:color .2s var(--ease)}
.mlt-page .mlt-hpA__ct a:hover,.mlt-page .mlt-hpB__ct a:hover{color:var(--sky)!important}
.mlt-page .mlt-hpA a:focus-visible,.mlt-page .mlt-hpB a:focus-visible{outline-color:#fff}
.mlt-page .mlt-hpA__h{margin:auto 0 12px;padding-top:24px;border-top:1px solid rgba(255,255,255,.12);font-family:var(--hf2);font-weight:800;font-size:18px;color:#fff}
.mlt-page .mlt-steps{counter-reset:s;display:flex;flex-direction:column;gap:12px}
.mlt-page .mlt-steps li{counter-increment:s;display:grid;grid-template-columns:32px minmax(0,1fr);gap:12px;align-items:start;font-size:15px;line-height:1.5}
.mlt-page .mlt-steps li::before{content:counter(s);width:32px;height:32px;border-radius:50%;background:var(--sky);color:var(--deep);font-weight:800;font-size:15px;display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-steps b{color:#fff}
.mlt-page .mlt-hpB{flex:1;position:relative;overflow:hidden;min-height:560px;display:flex;flex-direction:column;justify-content:space-between;gap:24px;padding:24px;border-radius:var(--r);background:var(--deep);color:#fff}
.mlt-page .mlt-hpB__img{position:absolute;top:0;right:0;bottom:0;left:0;margin:0!important;z-index:0}
.mlt-page .mlt-hpB::after{content:"";position:absolute;top:0;right:0;bottom:0;left:0;background:linear-gradient(180deg,rgba(10,30,60,.1) 0%,rgba(10,30,60,.05) 30%,rgba(10,30,60,.84) 62%,#0A1E3C 100%);z-index:0}
.mlt-page .mlt-hpB>*:not(.mlt-hpB__img){position:relative;z-index:1}
.mlt-page .mlt-hpB__mark{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;padding:6px 14px 6px 6px;border-radius:999px;background:rgba(255,255,255,.92);color:var(--deep);font-weight:700;font-size:14px}
.mlt-page .mlt-hpB__mark img{width:32px;height:32px;border-radius:50%;object-fit:cover}
.mlt-page .mlt-hpB h3{color:#fff}
.mlt-page .mlt-hpB p{margin:0 0 16px;font-size:16px;line-height:1.55;color:#E3EAF5}
.mlt-page .mlt-hpB__ct{display:flex;flex-direction:column;gap:8px}
.mlt-page .mlt-hpB__ct li{display:flex;align-items:center;gap:12px;min-width:0}
.mlt-page .mlt-hpB .mlt-ci{background:rgba(255,255,255,.16)}
.mlt-page .mlt-hpC{flex:1;display:flex;flex-direction:column;padding:32px}
.mlt-page .mlt-hpC>p{margin:0 0 24px;font-size:16px;line-height:1.55}
.mlt-page .mlt-hpC__steps{position:relative;display:flex;flex-direction:column;gap:20px;margin:0 0 24px}
.mlt-page .mlt-hpC__steps::before{content:"";position:absolute;left:19px;top:20px;bottom:20px;width:2px;background:var(--rule)}
.mlt-page .mlt-hpC__steps li{position:relative;display:grid;grid-template-columns:40px minmax(0,1fr);gap:16px;align-items:start}
.mlt-page .mlt-hpC__steps li>span{width:40px;height:40px;border-radius:50%;background:var(--tone);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #fff}
.mlt-page .mlt-hpC__steps b{display:block;font-family:var(--hf2);font-weight:800;font-size:17px;line-height:1.3;color:var(--deep)}
.mlt-page .mlt-hpC__steps p{margin:2px 0 0;font-size:15px;line-height:1.5;color:var(--muted)}
.mlt-page .mlt-hpC__btns{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:0 0 8px}
.mlt-page .mlt-hpC__btns a{display:flex;flex-direction:column;align-items:center;gap:8px;padding:16px 8px;border-radius:12px;background:var(--band);font-size:14px;font-weight:700;color:var(--deep)!important;text-align:center;transition:background-color .2s var(--ease),transform .2s var(--ease)}
.mlt-page .mlt-hpC__btns a:hover{background:var(--band2);transform:translateY(-2px)}
.mlt-page .mlt-brand{margin-top:auto;display:flex;align-items:center;gap:24px;border-top:1px solid var(--rule);padding:16px 0 8px}
.mlt-page .mlt-bars{width:96px;height:auto;flex:none}
.mlt-page .mlt-mark{display:flex;align-items:center;gap:12px;padding-left:24px;border-left:1px solid var(--rule)}
.mlt-page .mlt-mark img{width:48px;height:48px;border-radius:50%;object-fit:cover;flex:none}
.mlt-page .mlt-mark>span{display:flex;flex-direction:column;font-weight:600;color:var(--deep);font-size:15px;line-height:1.2}
.mlt-page .mlt-mark b{font-family:var(--hf2);font-size:24px;font-weight:800;line-height:1}
.mlt-page .mlt-tagline{display:block;color:var(--navy2);font-size:15px;line-height:1.4}
/* the form (Forminator, our fields: shared/rules/forms.md) in the page's look; controls 50px, text 16px (C14).
   The size container is the form box (a named container on the card also answers the page's unnamed @container rules) */
.mlt-page .mlt-form{container:mltf/inline-size}
.mlt-page .mlt-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.mlt-page .mlt-form .forminator-ui .forminator-row{margin-bottom:16px!important}
.mlt-page .mlt-form .forminator-ui .forminator-label{display:block!important;font-size:15px!important;font-weight:700!important;line-height:1.4!important;color:var(--deep)!important;margin:0 0 8px!important;font-family:var(--bf)!important}
.mlt-page .mlt-form .forminator-ui .forminator-required{color:#D92D20!important}
.mlt-page .mlt-form .forminator-ui input.forminator-input,.mlt-page .mlt-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:50px!important;border:1px solid #C3CFDB!important;border-radius:var(--rc)!important;background:#fff!important;padding:2px 16px 0!important;font-size:16px!important;color:var(--ink)!important;font-family:var(--bf)!important;box-shadow:none!important;transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.mlt-page .mlt-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:144px!important;padding:12px 16px!important}
.mlt-page .mlt-form .forminator-ui input.forminator-input:focus,.mlt-page .mlt-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--blue)!important;box-shadow:0 0 0 3px rgba(23,54,168,.15)!important;outline:0!important}
.mlt-page .mlt-form .forminator-ui .iti{display:block!important;width:100%!important}
.mlt-page .mlt-form .forminator-ui .iti input[type=text],.mlt-page .mlt-form .forminator-ui .iti input[type=tel]{padding-left:92px!important;padding-top:0!important}
.mlt-page .mlt-form .forminator-ui .iti .iti__selected-dial-code{font-family:var(--bf)!important;font-size:16px!important;color:var(--ink)!important}
.mlt-page .mlt-form .forminator-ui .iti.mlt-dialx .iti__selected-dial-code{color:transparent!important}
.mlt-page .mlt-form .forminator-ui .iti input.mlt-dial{position:absolute!important;top:0!important;bottom:auto!important;height:100%!important;min-height:0!important;margin:0!important;border:1px solid transparent!important;border-left:0!important;border-right:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;outline:0!important;color:var(--ink)!important;pointer-events:none!important;z-index:1!important}
.mlt-page .mlt-form .forminator-ui .forminator-checkbox-box{border-color:var(--navy)!important}
.mlt-page .mlt-form .forminator-ui .forminator-error-message{font-size:14px!important;margin-top:4px!important}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:52px!important;background:var(--navy)!important;color:#fff!important;border:0!important;border-radius:var(--rc)!important;font-size:17px!important;font-weight:700!important;font-family:var(--bf)!important;white-space:nowrap;box-shadow:0 8px 20px -12px rgba(5,55,105,.8);transition:background-color .2s var(--ease),transform .2s var(--ease)}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit:hover{background:var(--deep)!important}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit:active{transform:translateY(1px)}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit:focus-visible{outline:2px solid var(--blue)!important;outline-offset:2px}
.mlt-page .mlt-form .forminator-module-edit-link{display:none!important}
.mlt-page .mlt-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.mlt-page .mlt-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container mltf (max-width:303px){.mlt-page .mlt-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:243px!important;height:63px!important}}
/* tablets */
@container (max-width:1100px){
 .mlt-page .mlt-strip{grid-template-columns:repeat(4,minmax(0,1fr))}
 .mlt-page .mlt-hero__grid{grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr)}
 .mlt-page .mlt-hero__img{width:38%}
 .mlt-page .mlt-hero__copy{padding-right:32px}
 .mlt-page .mlt-btn{padding:12px 16px;font-size:16px}
 .mlt-page .mlt-btns{gap:12px}
 .mlt-page .mlt-dA{grid-template-columns:240px minmax(0,1fr)}
 .mlt-page .mlt-dA .mlt-dir__list{--cols:2}
 .mlt-page .mlt-dB .mlt-dir__list{column-gap:32px}
 .mlt-page .mlt-dC .mlt-dir__list{--cols:2;--rows:4}
 .mlt-page .mlt-hA__lead{padding:48px 32px 48px 0}
 .mlt-page .mlt-hA__rows{padding:32px 0 32px 32px}
 .mlt-page .mlt-hB{gap:16px}
 .mlt-page .mlt-hB__mt{padding:24px}
 .mlt-page .mlt-hC__copy{padding:48px 0 48px 32px}
 .mlt-page .mlt-fA{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-fA>li.mlt-fA__big{grid-row:auto;min-height:280px}
 .mlt-page .mlt-fB{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:40px}
 .mlt-page .mlt-fC{grid-template-columns:minmax(0,1fr);gap:32px}
}
@container (max-width:960px){
 .mlt-page .mlt-hA{background:none}
 .mlt-page .mlt-hA__grid{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-hA__lead{padding:32px;background:var(--deep)}
 .mlt-page .mlt-hA__rows{padding:16px 0 0}
 .mlt-page .mlt-hB{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-hpalt{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-enq__grid{grid-template-columns:minmax(0,1fr)}
}
/* phones (photos hidden ≤767px: D11) */
@container (max-width:767px){
 .mlt-page .mlt-wrap{padding:0 16px}
 .mlt-page .mlt-section{padding:40px 0}
 .mlt-page .mlt-hero{padding:40px 0;min-height:0}
 .mlt-page .mlt-hero__grid{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-hero__copy{padding-right:0}
 .mlt-page .mlt-hero__img,.mlt-page .mlt-hC__img,.mlt-page .mlt-hpB__img{display:none}
 .mlt-page .mlt-btns .mlt-btn{flex:1 1 200px}
 .mlt-page .mlt-areas{padding:24px 0}
 .mlt-page .mlt-strip{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 .mlt-page .mlt-atile{min-height:104px}
 .mlt-page .mlt-opt{margin-top:48px}
 .mlt-page .mlt-libhead{margin-bottom:32px}
 .mlt-page .mlt-dA{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-dA .mlt-dir__search,.mlt-page .mlt-dA .mlt-dir__side,.mlt-page .mlt-dA .mlt-dir__main{grid-column:1;grid-row:auto}
 .mlt-page .mlt-dA .mlt-dir__side{position:static;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));padding:8px}
 .mlt-page .mlt-dA .mlt-dir__side li{min-width:0}
 .mlt-page .mlt-fb{grid-template-columns:20px minmax(0,1fr) auto;gap:8px;min-height:44px;padding:6px 8px;font-size:14px}
 .mlt-page .mlt-fb svg{width:20px;height:20px}
 .mlt-page .mlt-fb b{min-width:0;padding:2px 6px;font-size:13px}
 .mlt-page .mlt-dA .mlt-dir__list{--cols:1}
 .mlt-page .mlt-dB .mlt-dir__list{--cols:1;--rows:8}
 .mlt-page .mlt-dB .mlt-dir__list a{grid-template-columns:minmax(0,1fr) 16px;grid-template-areas:"a i" "t i";gap:4px 12px;padding:12px 0}
 .mlt-page .mlt-dC .mlt-dir__search{height:56px;padding:0 16px}
 .mlt-page .mlt-dC .mlt-dir__search input{font-size:16px}
 .mlt-page .mlt-dC .mlt-dir__list{--cols:1;--rows:5;gap:12px}
 .mlt-page .mlt-dC .mlt-dir__list a{min-height:0;padding:16px}
 .mlt-page .mlt-help{padding:40px 0}
 .mlt-page .mlt-hA__lead{padding:24px}
 .mlt-page .mlt-hA__row{grid-template-columns:48px minmax(0,1fr) 20px;padding:16px}
 .mlt-page .mlt-hA__ic{width:48px;height:48px}
 .mlt-page .mlt-hB__top{height:96px}
 .mlt-page .mlt-hB__mtop{height:128px}
 .mlt-page .mlt-hC__grid{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-hC__copy{grid-column:1;padding:32px 0}
 .mlt-page .mlt-fA>li{padding:16px}
 .mlt-page .mlt-fA>li.mlt-fA__big{padding:24px;min-height:240px}
 .mlt-page .mlt-fA__ic{top:16px;right:16px;width:72px;height:72px}
 .mlt-page .mlt-fA__ic svg{width:44px;height:44px}
 .mlt-page .mlt-fA>li.mlt-fA__phr{grid-column:1/-1}
 .mlt-page .mlt-fA>li:not(.mlt-fA__big) b{font-size:32px}
 .mlt-page .mlt-fB{gap:32px 16px}
 .mlt-page .mlt-fB__phr{flex-direction:column;align-items:flex-start;gap:0;margin-top:32px}
 .mlt-page .mlt-fC__grid li{padding:16px}
 .mlt-page .mlt-fC__grid b{font-size:32px}
 .mlt-page .mlt-ecard{padding:24px 16px}
 .mlt-page .mlt-hpA{padding:24px}
 .mlt-page .mlt-hpB{min-height:0}
 .mlt-page .mlt-hpC{padding:24px 16px}
}
@container (max-width:420px){
 .mlt-page .mlt-hB__main .mlt-btn,.mlt-page .mlt-hA__lead .mlt-btn,.mlt-page .mlt-hC__copy .mlt-btn{font-size:15px;padding:12px 14px}
 .mlt-page .mlt-btn__arrow{display:none}
 .mlt-page .mlt-hB__mt{padding:24px 16px}
 .mlt-page .mlt-hA__lead{padding:24px 16px}
 .mlt-page .mlt-hA__row{grid-template-columns:minmax(0,1fr) 20px}
 .mlt-page .mlt-hA__ic{display:none}
 .mlt-page .mlt-dir__foot{flex-direction:column;align-items:flex-start}
 .mlt-page .mlt-fA{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-fA__big b{font-size:64px}
 .mlt-page .mlt-fB{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-fC__grid{grid-template-columns:minmax(0,1fr)}
 .mlt-page .mlt-atile{font-size:14px;padding:12px 4px}
 .mlt-page .mlt-hpA{padding:24px 16px}
 .mlt-page .mlt-hpB{padding:16px}
 .mlt-page .mlt-brand{flex-direction:column;align-items:flex-start;gap:12px}
 .mlt-page .mlt-mark{border-left:0;padding-left:0}
}
@media (prefers-reduced-motion:reduce){.mlt-page,.mlt-page *{scroll-behavior:auto!important}}
"""

JS = r"""<script>
(function(){
if(window.mltInit)return;window.mltInit=1;
var root=document.querySelector('.mlt-page');if(!root)return;
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(t){var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+12;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:still?'auto':'smooth'});}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#mlt-"]');if(!a||!a.closest('.mlt-page'))return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();go(t);});
function norm(s){return (s||'').toLowerCase().replace(/[’]/g,"'").replace(/&/g,'and').replace(/\s+/g,' ').trim();}
/* the library: one engine for every option (.mlt-dir): an area filter, a search over every talk (a search goes back to
   All), a page at a time (columns × rows from the list's --cols / --rows), arrows and at most 9 dots sliding with the
   page; option A numbers the talks in the current view */
var top=document.getElementById('mlt-topics');
function Dir(el){var list=el.querySelector('.mlt-dir__list'),items=[].slice.call(list.children),fbs=[].slice.call(el.querySelectorAll('.mlt-fb')),
 q=el.querySelector('.mlt-dir__q'),count=el.querySelector('.mlt-dir__count'),foot=el.querySelector('.mlt-dir__foot'),dots=el.querySelector('.mlt-dir__dots'),
 prev=el.querySelector('[data-go="-1"]'),next=el.querySelector('[data-go="1"]'),empty=el.querySelector('.mlt-empty'),area='all',page=0,shown=[],pp0=0;
 function per(){var cs=getComputedStyle(list);return (parseInt(cs.getPropertyValue('--cols'),10)||1)*(parseInt(cs.getPropertyValue('--rows'),10)||8);}
 function apply(keep){var t=norm(q.value);shown=items.filter(function(li){return (area==='all'||li.getAttribute('data-area')===area)&&(!t||norm(li.getAttribute('data-s')).indexOf(t)!==-1);});
  var pp=per(),P=Math.max(1,Math.ceil(shown.length/pp));pp0=pp;if(!keep)page=0;page=Math.min(page,P-1);
  items.forEach(function(li){li.hidden=true;});
  shown.forEach(function(li,i){var n=li.querySelector('.mlt-dn');if(n)n.textContent=(i<9?'0':'')+(i+1);});
  shown.slice(page*pp,page*pp+pp).forEach(function(li){li.hidden=false;});
  fbs.forEach(function(b){var on=b.getAttribute('data-area')===area;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});
  empty.hidden=shown.length>0;foot.hidden=!shown.length;list.hidden=!shown.length;
  count.textContent='Showing '+(page*pp+1)+'–'+Math.min(shown.length,page*pp+pp)+' of '+shown.length+(shown.length===1?' topic':' topics')+(t?' for “'+q.value.trim()+'”':'');
  prev.disabled=page===0;next.disabled=page>=P-1;foot.classList.toggle('is-one',P===1);
  var s=Math.max(0,Math.min(page-4,P-9)),h='';for(var i=s;i<Math.min(P,s+9);i++){var sm=(i===s&&s>0)||(i===s+8&&s+9<P);
   h+='<button type="button" class="mlt-dot'+(i===page?' is-on':'')+(sm?' is-small':'')+'" data-p="'+i+'" aria-label="Page '+(i+1)+' of '+P+'"'+(i===page?' aria-current="true"':'')+'></button>';}
  dots.innerHTML=P>1?h:'';}
 function turn(n){page=n;apply(true);var r=el.getBoundingClientRect();if(r.top<0)go(el);}
 fbs.forEach(function(b){b.addEventListener('click',function(){area=b.getAttribute('data-area');q.value='';apply();});});
 q.addEventListener('input',function(){area='all';apply();});
 q.addEventListener('keydown',function(e){if(e.key==='Enter')e.preventDefault();});
 prev.addEventListener('click',function(){turn(page-1);});next.addEventListener('click',function(){turn(page+1);});
 dots.addEventListener('click',function(e){var d=e.target.closest('.mlt-dot');if(d)turn(+d.getAttribute('data-p'));});
 [].forEach.call(el.querySelectorAll('.mlt-reset'),function(b){b.addEventListener('click',function(){q.value='';area='all';apply();});});
 window.addEventListener('resize',function(){if(per()!==pp0)apply(true);});
 apply();
 return {set:function(a,t){area=a;q.value=t||'';apply();}};}
var dirs=[].map.call(root.querySelectorAll('.mlt-dir'),Dir);
function setAll(a,t){dirs.forEach(function(d){d.set(a,t);});go(top);}
[].forEach.call(root.querySelectorAll('.mlt-atile'),function(b){b.addEventListener('click',function(){setAll(b.getAttribute('data-area'),'');});});
var hq=document.getElementById('mlt-hq');
hq.form.addEventListener('submit',function(e){e.preventDefault();setAll('all',hq.value);});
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

CSS = (ks.base_css(x, V, [], fonts=("Inter", "Roboto Slab")) + OWN + ks.footer_css(x, accent="#1736A8")
       + "body:has(.mlt-page) #colophon{display:none!important}\n")   # the site's one-line footer: the page has the global one
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Roboto+Slab:wght@700;800&amp;display=swap">\n')

# three Elementor widgets (ks.write_el_page's layout), data-faq="0" on the first wrapper (the mock-ups have no FAQ)
assert "@@" not in CSS
assert "transition:all" not in OWN and "100vw" not in OWN, "craft rules C8 / C12"
wrap = lambda secs, a="": f'<div class="{x}-page"{a}>\n' + "\n".join(secs) + "\n</div>"
page = (FONTS + f"<style>{CSS.strip()}</style>\n" + wrap(SEC, ' data-faq="0"')
        + "\n<!--kti:el:shortcode-->\n" + wrap([ENQS]) + "\n<!--kti:el:html-->\n" + wrap([FOOT]) + "\n" + JS + "\n")
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", page)
assert len(parts) == 3 and parts[1].count("[forminator_form") == 1 and "[forminator_form" not in parts[0] + parts[2]
size = ks._guard_write(OUT, page)
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert not re.search(r"USD|\$\d|Nigeria|Seychelles|Mauritius|knowlesti\.sg/(?!\")|www\.knowlesti", body), "a price, another domain or knowlesti.sg site link"
assert "/contact/" not in body and "mlt-azul" not in page and "mlt-panel" not in page
assert body.count(">Request a Proposal<") == 1, "the main enquiry button reads the same everywhere"
# U37: no two neighbouring sections share a background (the footer is white: the section before it is not)
kinds = re.findall(r'<section id="mlt-[a-z]+" class="[^"]*mlt-bg--(\w+)', page)
assert all(a != b for a, b in zip(kinds, kinds[1:])) and kinds[-1] != "white", kinds
# content-rules.md → Words that read as machine-made: only the KTI tagline and the global footer's fixed words may
words = re.findall(r"\b(elevat\w*|unlock|unleash|empower\w*|seamless|effortless|cutting-edge|world-class|transformative|holistic|synergy|leverage|robust)\b",
                   body.replace("Empowering Potential. Elevating Performance.", "").replace(FOOT, ""), re.I)
assert not words, words
print(f"{OUT}: {size} bytes · {N} talks in {K} areas · form {FORM_ID} · {len(SEC) + 1} sections "
      f"({', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', page))}) · backgrounds {kinds}")
