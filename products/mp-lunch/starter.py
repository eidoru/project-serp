#!/usr/bin/env python3
"""STARTER builder: Lunch mother page ("Lunch & Learn Talks in <Country>"), the one layout of every new page.

  python3 -I countries/<Country>/mp-lunch/build-page.py [out.html]       (the copy a job uses, Stage 2)
  python3 -I products/mp-lunch/starter.py <Country> [out.html]           (a test build of the starter)
  default out: shared/tools/.bridge/out/<country>-mp-lunch.html (the first paste only: after it, the site is the copy)

What comes from where:
  * LAYOUT: layout/page.css and layout/page.js beside this file (read at build time; a page's own differences go in OWN);
  * TALKS: P/talk-catalogue.md (made by catalogue.py, checked at Stage 1), their card lines from talk-blurbs.json;
  * COLOURS AND FONTS: P/DESIGN.md → Build values: VARS (PALETTE below), optional AREAS and FONTS;
  * FACTS: C/DOMAIN.md (URLs, cities, phone, form ID, page builder).
Set what is under "THIS DOMAIN'S OWN" and re-write the sentences that sound alike on the domain's other pages; the sections, their
order and their markup stay. Avada site: one Code Block with the global footer. Elementor site: three widget parts.
"""
import html as _h
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = next(d for d in (os.path.normpath(os.path.join(HERE, *[".."] * n)) for n in (2, 3)) if os.path.isdir(os.path.join(d, "shared", "tools")))   # from products/<product>/ or countries/<Country>/<product>/
PRODUCT = os.path.join(ROOT, "products", "mp-lunch")
if os.path.basename(os.path.dirname(HERE)) == "products":                      # the starter itself: build for the country named first
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    HERE = os.path.join(ROOT, "countries", sys.argv.pop(1).replace(" ", "-"), "mp-lunch")
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_cardart as ca

# ================================================================ THIS DOMAIN'S OWN
# photos, slot → (path under uploads, Media ID, width, height[, [(width, height) of the site's smaller sizes]]);
# ks.STAND = not chosen yet
PHOTOS = {"IMG-01": ks.STAND, "IMG-02": ks.STAND, "IMG-03": ks.STAND}         # hero · At a glance · beside the form
POS = "50% 45%"                                # the hero photo's focus: faces in view
MINUTES = 60                                   # the hub's published talk length
LONGER = "longer on request"                   # "" when the hub publishes one length only
DELIVERY = "onsite or online"                  # as the domain publishes it
CHECKED = False                                # True once the length, delivery, "Industry experts" and reply time below are confirmed on the site
PHONE = None                                   # None: DOMAIN.md → Contact details; "" = no phone on the page
OWN = """
"""                                            # this page's own CSS, after the layout's

# ================================================================ FACTS
S = kb.site(HERE)
D = kb.design(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
EL = ks.is_elementor(S)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
CUSTOM = S.url("customized page")
CITIES = S.cities()
FORM_ID = S.form()
if FORM_ID is None:
    sys.exit("this page has an enquiry section: DOMAIN.md → Enquiry form ID needs a number, not \"none\"")
if FORM_ID == 0:
    print("STILL TO SET before saving: the enquiry form ID in DOMAIN.md (forms.md)")
if PHONE is None:
    try:
        PHONE = (re.search(r"\+\d[\d ()-]{6,}\d", S.field("contact details")) or [""])[0]
    except KeyError:
        PHONE = ""
x = "mlt"
NB = "&nbsp;"
e = lambda s: _h.escape(s, quote=False)
ea = lambda s: _h.escape(s, quote=True)

# ================================================================ COLOURS
# PALETTE: deep · brand · accent · gold must be in DESIGN.md → VARS; any other name there replaces the shade made here
#   deep    headings, the dark band and card      brand   buttons, the chosen pill and page
#   accent  hero pill, eyebrows, links, focus     gold    rules, step numbers, eyebrows on the dark parts
V = D["VARS"]
if missing := [k for k in ("deep", "brand", "accent", "gold") if k not in V]:
    sys.exit(f"DESIGN.md → Build values → VARS lacks {', '.join(missing)} (starter.py → PALETTE)")
W, K = "#FFFFFF", "#000000"
band = V.get("band") or ca.mix(V["gold"], W, .9)
bg = V.get("bg") or ca.mix(band, W, .75)
V = {"tag": ca.mix(V["gold"], K, .2),                                             # the hero's tagline (large text)
     "bg": bg, "band": band, "band2": ca.mix(band, bg, .4), "band3": ca.mix(band, bg, .8),   # the page · the tinted sections
     "line": ca.mix(band, K, .07), "edge": ca.mix(band, K, .05),                 # borders
     "accent2": ca.mix(V["accent"], W, .1), "motif": ca.mix(V["accent"], W, .35),   # the hills at the hero's foot
     "tint": ca.mix(V["accent"], W, .88), "tint2": ca.mix(V["brand"], W, .9), "tint3": ca.mix(V["accent"], W, .75),
     "ink": V["deep"], "muted": ca.mix(V["deep"], W, .28)} | V
AREAS = D.get("AREAS") or [                    # catalogue key, short label, Style D icon, icon colour: in the strip's order
    ["leadership", "Leadership", "people", "#007242"], ["communication", "Communication", "chat", "#EA9600"],
    ["feedback", "Feedback", "thumbs-up", "#D23036"], ["networking", "Networking", "network", "#7818C0"],
    ["productivity", "Productivity", "column-chart", "#005AB4"], ["learning", "Learning", "book", "#06907E"],
    ["mindset", "Mindset", "mindset", "#EA9600"], ["wellbeing", "Well-being", "heart", "#F03C8A"],
    ["hr", "HR & Workplace", "briefcase", "#005AB4"], ["project", "Project Management", "org-chart", "#127E00"],
    ["sales", "Sales", "target", "#D23036"], ["compliance", "Compliance", "shield-check", "#7818C0"],
    ["creativity", "Creativity", "bulb", "#E49000"], ["technology", "Technology", "monitor", "#005AB4"],
    ["ai", "AI & Digital", "robot", "#06907E"], ["customer", "Customer Service", "headset", "#F03C8A"],
    ["finance", "Finance", "coins", "#007242"]]
TONE = {k: c for k, _, _, c in AREAS}
tone = lambda k: TONE.get(k, V["accent"])


def contrast(a, b):
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4 for v in c]
        return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + .05) / (lo + .05)


for name, a, b, least in (("white on brand", W, V["brand"], 4.5), ("white on accent", W, V["accent"], 4.5),
                          ("accent on band", V["accent"], V["band"], 4.5), ("muted on band", V["muted"], V["band"], 4.5),
                          ("gold on deep", V["gold"], V["deep"], 4.5), ("tag on bg (large text)", V["tag"], V["bg"], 3)):
    if contrast(a, b) < least:
        print(f"CONTRAST: {name} is {contrast(a, b):.1f}:1, needs {least}:1 (DESIGN.md → VARS)")

# ================================================================ TALKS (talk-catalogue.md)
TALKS, FULL = {}, {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "talk-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    m = re.match(r"\d+ · (.+?) \((\d+)\)", blk)
    if not m:
        continue
    k = re.search(r"^Key (\w+)", blk, re.M)
    if not k:
        sys.exit(f"talk-catalogue.md: area “{m.group(1)}” has no “Key …” line (make the file with catalogue.py --areas mockup)")
    k = k.group(1)
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in blk.splitlines() if l.startswith("| ") and "`" in l]
    FULL[k] = m.group(1)
    TALKS[k] = [dict(name=r[0], url=SITE + r[1].strip("`").rstrip("/") + "/") for r in rows]
    assert len(TALKS[k]) == int(m.group(2)), f"talk-catalogue.md: {m.group(0)} has {len(TALKS[k])} rows"
if unknown := [k for k in TALKS if TALKS[k] and k not in TONE]:
    sys.exit(f"talk-catalogue.md has areas the page has no label and icon for: {', '.join(unknown)} (move their talks to an area the page has, or add the area to DESIGN.md → AREAS)")
AR = [dict(key=f"a{i + 1}", name=lab, full=FULL[k], icon=icn, tone=col, talks=sorted(TALKS[k], key=lambda t: t["name"].lower()))
      for i, (k, lab, icn, col) in enumerate(a for a in AREAS if TALKS.get(a[0]))]
N = sum(len(a["talks"]) for a in AR)
NPLUS = f"{N // 10 * 10}+"
assert N and len({t["url"] for a in AR for t in a["talks"]}) == N, "no talks, or a talk twice in talk-catalogue.md"
BLURB = json.load(open(os.path.join(PRODUCT, "talk-blurbs.json"), encoding="utf-8"))

# ================================================================ PARTS
def art(name, tn, size, cls="", light=.42):
    """A Style D icon in one colour; cls ends in __on: white on the colour."""
    g, g2, d = (W, ca.mix(tn, W, .55), tn) if cls.endswith("__on") else (tn, ca.mix(tn, W, light), W)
    return (f'<svg{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} viewBox="0 0 100 100" width="{size}" height="{size}" '
            f'aria-hidden="true" focusable="false">{ca.ICONS[name](g, g2, d)}</svg>')


LINE = {"search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>', "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "left": '<path d="m15 18-6-6 6-6"/>', "right": '<path d="m9 18 6-6-6-6"/>'}
def ic(name, size=20):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{LINE[name]}</svg>')


def photo(slot, sizes, load='loading="lazy" decoding="async"'):
    path, mid, w, h, *small = PHOTOS[slot]
    base, ext = os.path.splitext(path)
    small = small[0] if small else []
    ss = f'srcset="{", ".join([f"{UP}{base}-{a}x{b}{ext} {a}w" for a, b in small] + [f"{UP}{path} {w}w"])}" sizes="{sizes}" ' if small else ""
    return f'<img src="{UP}{path}" {ss}alt="" data-standin="{mid}" width="{w}" height="{h}" {load}>'


# the domain's motif along the hero photo's foot: soft hills; redraw it from the mock-ups
MOTIF = (f'<svg class="{x}-wave {x}-wave--hero" viewBox="0 0 400 160" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
         f'<path d="M0 160C90 150 150 92 236 84c70-6 118 18 164-10v86z" fill="{V["accent2"]}"/>'
         f'<path d="M60 160c80-6 140-46 214-52 56-5 94 10 126 0v52z" fill="{V["motif"]}" opacity=".85"/></svg>')
RULE = f'<span class="{x}-arule" aria-hidden="true"></span>'
SEC = []
def sec(sid, body, cls="", to=SEC):
    to.append(f'<section id="{x}-{sid}" class="{x}-section {x}-{sid}{" " + cls if cls else ""}">{body}</section>')


long_ = f" ({LONGER})" if LONGER else ""
# ================================================================ 1 HERO + 2 AREA STRIP
tiles = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" aria-pressed="false" '
                f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics"><span class="{x}-aic">{art(a["icon"], a["tone"], 40, x + "-aic__off", .45)}'
                f'{art(a["icon"], a["tone"], 40, x + "-aic__on")}</span><span class="{x}-atl">{e(a["name"])}</span></button></li>' for a in AR)
hero_img = photo("IMG-01", "(max-width:767px) 1px, 50vw", 'fetchpriority="high" decoding="async" '
                 f'style="width:100%;height:100%;object-fit:cover;object-position:{POS}"')
sec("hero", f'''<div class="{x}-hero__top"><div class="{x}-wrap {x}-hero__grid">
<div class="{x}-hero__copy">
<p class="{x}-pill">Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <span>in {COUNTRY}</span></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__intro">Teams across {COUNTRY} can choose from a library of {N}{NB}practical lunch &amp; learn topics: {MINUTES}-minute talks{long_} that inform, engage and give your people ideas they can use straight away.</p>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a><a class="{x}-btn {x}-btn--line" href="#{x}-enquire">Request a Proposal</a></div>
</div></div>
<figure class="{x}-img {x}-hero__img" data-img="IMG-01"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">{hero_img}</picture></figure>{MOTIF}</div>
<div id="{x}-areas" class="{x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2><ul class="{x}-cats">{tiles}</ul></div></div>''')

# ================================================================ 3 THE LIBRARY: a plain list; the script draws pills, cards and pages from it
def talk(t, a):
    words = ea(f'{t["name"]} {a["name"]} {a["full"]}'.lower().replace("’", "'"))
    line = f'data-d="{ea(BLURB[t["name"]])}" ' if t["name"] in BLURB else ""
    return f'<li {line}data-area="{a["key"]}" data-s="{words}"><a href="{t["url"]}" target="_blank" rel="noopener"><span class="{x}-tt">{e(t["name"])}</span></a></li>'
src = "".join(talk(t, a) for a in AR for t in a["talks"])
sec("topics", f'''<div class="{x}-wrap">
<div class="{x}-libhead"><div><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics <em>({N})</em></h2>{RULE}
<p class="{x}-lead">Browse topics by capability, business challenge or workplace need, then open any talk to see what it covers.</p></div></div>
<div class="{x}-lvM">
<div class="{x}-lvM__bar"><label class="{x}-field" role="search">{ic("search")}<span class="{x}-sr">Search the {N} topics</span><input class="{x}-mq" type="search" placeholder="Search within topics (e.g. leadership, communication, productivity)…" autocomplete="off"></label><p class="{x}-lvM__show" aria-live="polite"></p></div>
<div class="{x}-lvM__row"><button type="button" class="{x}-lvM__arr" data-dir="-1" aria-label="Scroll the areas left">{ic("left", 18)}</button><div class="{x}-lvM__chips" role="group" aria-label="Talk areas"></div><button type="button" class="{x}-lvM__arr" data-dir="1" aria-label="Scroll the areas right">{ic("right", 18)}</button></div><ul class="{x}-lvM__grid" aria-label="Lunch talks"></ul><div class="{x}-lvM__pager"></div>
<ol class="{x}-src" aria-label="All {N} lunch talks">{src}</ol></div>
</div>''', f"{x}-panel {x}-panel--aqua")

# ================================================================ 4 HELP CARDS
def side(icon, tn, h, p, go):
    return (f'<li style="--tone:{tn}"><a class="{x}-hx__card {x}-box" href="#{x}-enquire"><span class="{x}-hx__top">{art(icon, tn, 56)}</span>'
            f'<span class="{x}-hx__t"><b>{h}</b><span class="{x}-hx__p">{p}</span><span class="{x}-hx__go">{go}{ic("arrow", 18)}</span></span></a></li>')
mid = (f'<li style="--tone:{V["gold"]}"><div class="{x}-hx__main"><span class="{x}-hx__mtop"><span class="{x}-hx__mic">{art("gears", V["gold"], 56)}</span></span>'
       f'<div class="{x}-hx__mt"><b>Need a customised topic?</b><p>We can tailor a topic to your business needs, industry context or audience.</p>'
       + kb.ext(CUSTOM, f'<span>Explore Customised <span class="{x}-wide">Corporate </span>Training</span>' + ic("arrow"), f"{x}-btn {x}-btn--fill")
       + "</div></div></li>")
sec("help", f'<div class="{x}-wrap"><h2 class="{x}-sr">How we can help</h2><ul class="{x}-hx {x}-hB2">'
    + side("magnifier", V["accent"], "Can’t find the right topic?", f"We can help your team in {COUNTRY} shortlist the Lunch &amp; Learn topics that fit.", "Get a recommendation")
    + mid + side("people", tone("networking"), "Ready to bring learning to your team?", f"We can arrange a practical session for your team in {COUNTRY}, {DELIVERY}.", "Plan a session")
    + "</ul></div>")

# ================================================================ 5 AT A GLANCE (published facts only)
FACTS = [("book", V["accent"], "Topics", f"{N} practical, relevant talks"),
         ("clock", V["gold"], "Session length", f"{MINUTES}{NB}minutes" + (f", {LONGER}" if LONGER else "")),
         ("monitor", tone("productivity"), "Delivery", DELIVERY[0].upper() + DELIVERY[1:]), ("cap", tone("networking"), "Presented by", "Industry experts"),
         ("map-pin", tone("learning"), "Locations", f"{len(CITIES)} cities across {COUNTRY}" if len(CITIES) > 1 else f"Across {COUNTRY}"),
         ("chat", tone("sales"), "Reply time", f"Within 1{NB}working day")]
STEPS = [("Pick a topic", "Browse the library above or ask us for a shortlist."), ("Tell us about your team", "The group, the goals and the dates you have in mind."),
         ("We tailor the talk", "Examples and activities fitted to your industry and audience."), ("Your team meets", f"A {MINUTES}-minute session, {DELIVERY}, anywhere in {COUNTRY}.")]
grid = "".join(f'<div style="--tone:{t}"><span class="{x}-gl__ic">{art(i, t, 26)}</span><dt>{dt}</dt><dd>{dd}</dd></div>' for i, t, dt, dd in FACTS)
sec("facts", f'''<figure class="{x}-gfd__bg" data-img="IMG-02" aria-hidden="true">{photo("IMG-02", "100vw")}</figure><div class="{x}-wrap"><div class="{x}-gfd__in"><p class="{x}-pill">At a Glance</p><h2 class="{x}-h2">{NPLUS}{NB}Topics. Countless Learning Possibilities.</h2>
<p class="{x}-gfd__p">Short sessions. Practical ideas. Flexible delivery.</p><span class="{x}-gl__rule"></span><dl class="{x}-gl__grid">{grid}</dl>
<p class="{x}-gl__sub {x}-gl__sub--steps">How a lunch talk works</p><ol class="{x}-gsteps">{"".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in STEPS)}</ol></div></div>''', f"{x}-gfd")

# ================================================================ GET IN TOUCH
tel = f'<li><a href="tel:{re.sub(r"[^+0-9]", "", PHONE)}">{PHONE.replace(" ", NB)}</a></li>' if PHONE else ""
FORM = []
sec("enquire", f'''<div class="{x}-wrap {x}-enq__grid">
<div class="{x}-box {x}-ecard"><h2 class="{x}-h2 {x}-h2--xl">Get in Touch</h2>{RULE}
<p class="{x}-ecard__p">Let’s talk about Lunch &amp; Learn sessions for your team in {COUNTRY} and how we can support its growth.</p>
<div class="{x}-form">[forminator_form id="{FORM_ID}"]</div>
<p class="{x}-note">We reply within 1{NB}working day and use your details only to answer this enquiry.</p></div>
<aside class="{x}-hp"><div class="{x}-sc {x}-sc--c"><figure class="{x}-sc__ph" data-img="IMG-03">{photo("IMG-03", "(max-width:960px) 100vw, 40vw")}</figure><div class="{x}-sc__foot"><p class="{x}-eyebrow">Lunch &amp; Learn in {COUNTRY}</p><h3>Talks that fit into your team’s day</h3><p>A {MINUTES}-minute session over lunch, {DELIVERY}.</p><ul class="{x}-sc__ct">{tel}<li><a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li></ul></div></div></aside>
</div>''', f"{x}-panel {x}-panel--aqua", to=FORM)

# ================================================================ STYLE AND SCRIPT
layout = lambda f: open(os.path.join(PRODUCT, "layout", f), encoding="utf-8").read()
FONTS = D.get("FONTS") or {"head": "Plus Jakarta Sans", "body": "Inter"}      # Google Fonts families
fam = lambda f, w: f"family={f.replace(' ', '+')}:wght@{w}"
fonts_link = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
              + (fam(FONTS["body"], "400;500;600;700;800") if FONTS["body"] == FONTS["head"] else
                 fam(FONTS["body"], "400;500;600;700") + "&amp;" + fam(FONTS["head"], "700;800")) + '&amp;display=swap">')
CSS = ks.base_css(x, V, [], fonts=(FONTS["body"], FONTS["head"])) + layout("page.css") + OWN.lstrip("\n")
for k in ("DEEP", "ACCENT"):
    CSS = CSS.replace(f"@@{k}@@", ",".join(str(int(V[k.lower()][i:i + 2], 16)) for i in (1, 3, 5)))
# the cards' banners take the page's palette in turn, not the area colours: icon colour, banner, label
BAN = [("accent", "tint", "accent"), ("brand", "tint2", "brand"), ("gold", "tint", "accent"), ("accent", "tint2", "accent"),
       ("brand", "tint", "brand"), ("gold", "tint2", "brand"), ("accent2", "tint", "accent2"), ("brand", "tint2", "brand")]
SHAPES = [[f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{ca.ICONS[s](V[b[0]], ca.mix(V[b[0]], W, .42), W)}</svg>'
           for s in ("target", "star", "chart", "cube", "puzzle", "bulb")] for b in BAN]
js = {"AREAS": [dict(k=a["key"], n=a["name"], t=a["tone"], b=i % 8, bt=V[BAN[i % 8][0]], bb=V[BAN[i % 8][1]], bl=V[BAN[i % 8][2]])
                for i, a in enumerate(AR)], "SHAPES": SHAPES}
JS = "<script>\n" + re.sub(r"@@(\w+)@@", lambda m: json.dumps(js[m.group(1)]), layout("page.js").strip()) + "\n</script>"

if EL:                                # Elementor: HTML · shortcode (the form's section) · HTML; the site's own footer
    size = ks.write_el_page(OUT, x, CSS, SEC, FORM, [], JS, fonts_link, attrs=' data-faq="0"')
else:                                 # Avada: one Code Block, the global footer in the page (shared/rules/core/footer.md)
    hub = S.url("corporate training courses hub")
    CATS = [(name, hub) for name in ks.FOOT_CATEGORIES]       # replace each URL with its page or hub tab
    size = ks.write_page(OUT, x, CSS + ks.footer_css(x, "var(--accent)"), SEC + FORM + [ks.site_footer(x, S, CATS)], JS, fonts_link, ' data-faq="0"')
page = open(OUT, encoding="utf-8").read()
no_line = [t["name"] for a in AR for t in a["talks"] if t["name"] not in BLURB]
if no_line:
    print(f"STILL TO SET before saving: {len(no_line)} talk(s) without a line in talk-blurbs.json: {', '.join(no_line[:8])}{' …' if len(no_line) > 8 else ''}")
if not CHECKED:
    print("STILL TO SET before saving: confirm the published facts (length, delivery, presenters, reply time), then CHECKED = True")
ks.open_items(page)
print(f"{OUT}: {size} bytes · {N} talks in {len(AR)} areas · form {FORM_ID} · {'Elementor: three widgets' if EL else 'Avada Code Block'}")
