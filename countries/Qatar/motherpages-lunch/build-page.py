#!/usr/bin/env python3
"""Qatar · Lunch mother page ("Lunch & Learn Talks in Qatar") · Stage 2 builder (2026-12-15).

The first lunch page drawn from the user's own **Qatar lunch kit** (special run; section-map.md, approved 2026-12-15):
layout **B**, the kit as drawn (light hero with search, the area strip, the area-card library with its promo tile, the
help cards, the facts band, Get in Touch with its side panel), with the house rules on top (8 areas, every talk real and
linked, published figures only). The library is shown **twice** on the draft (user, question 1: "Let's follow your
suggestion"): *Option A* the kit's area cards (4 talks each + the promo tile, "View all" opens the card) and *Option B*
the family catalogue of the other lunch hubs (area buttons, fixed-size talk cards, numbered pages); the user picks by
looking, the next round removes the other. §5 is the other lunch hubs' facts band (question 4: navy, a label · value grid
with icons, the 8 areas as rows), with Qatar's published figures.

  * words: section-map.md · talks: talk-catalogue.md (the build's only source; 16 areas shown as 8, DESIGN.md → Areas)
  * look: DESIGN.md → Build values (the kit's CSS values), Plus Jakarta Sans + Inter (loaded by the page, question 9)
  * Avada (Qatar): one Code Block, the in-page global KTI footer (kti_starter.site_footer, the theme's footer hidden),
    form 92480 in Get in Touch; the form CSS and the dial-code script are the signed-off family's
    (products/motherpages-lunch/reference/*-lunch-signed-off.html, read at build time)
  * no FAQ (data-faq="0"), no map, no testimonials, no prices
Writes the first paste only (shared/tools/.bridge/out/qatar-motherpages-lunch.html): after the first save the website is
the only copy (shared/PIPELINE.md → Saving). After the sign-off it becomes products/motherpages-lunch/tools/starter-mockups.py.

  python3 -I countries/Qatar/motherpages-lunch/build-page.py [out.html]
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
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
FORM_ID = S.number("enquiry form id")
assert FORM_ID == 92480, FORM_ID
_RD = os.path.join(ROOT, "products", "motherpages-lunch", "reference")
REF = os.path.join(_RD, next(f for f in os.listdir(_RD) if f.endswith("-lunch-signed-off.html")))   # the signed-off family page
x = "mlt"
NB = "&nbsp;"
e = lambda s: _h.escape(s, quote=False)
ea = lambda s: _h.escape(s, quote=True)
PHONE, TEL = "+65 6714 6663", "+6567146663"          # the site header and the hub (section-map.md → Get in Touch)

# ---------------------------------------------------------------- palette (DESIGN.md → Build values; JSON rows only)
_dm = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
D = {}
for k, v in re.findall(r"^\| `(\w+)` \| `(.+?)` \|", _dm, flags=re.M):
    try:
        D[k] = json.loads(v)
    except ValueError:
        D[k] = v
V, AREA_TONE, RAD = D["VARS"], D["AREA"], D["RADIUS"]
assert len(AREA_TONE) == 8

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
# DESIGN.md → Areas: page name, strip label, Style D icon, catalogue keys
GROUPS = [("Leadership & Management", "Leadership", "compass", ["leadership"]),
          ("Communication & Relationships", "Communication", "chat", ["communication", "feedback", "networking"]),
          ("Productivity & Time", "Productivity", "hourglass", ["productivity"]),
          ("Business, Projects & Technology", "Business & Tech", "clipboard", ["project", "technology", "finance"]),
          ("Learning, Thinking & Creativity", "Learning", "bulb", ["learning", "creativity"]),
          ("Mindset & Well-being", "Well-being", "heart", ["mindset", "wellbeing"]),
          ("Workplace, HR & Compliance", "Workplace & HR", "shield-check", ["hr", "compliance"]),
          ("Sales & Customer Service", "Sales & Service", "headset", ["sales", "customer"])]
assert sorted(k for g in GROUPS for k in g[3]) == sorted(AREAS)
AR = [dict(key=f"a{i + 1}", name=n, chip=c, icon=icn, tone=AREA_TONE[i][0], tint=AREA_TONE[i][1], text=AREA_TONE[i][2],
           talks=sorted((t for k in keys for t in AREAS[k]), key=lambda t: t["name"].lower()))
      for i, (n, c, icn, keys) in enumerate(GROUPS)]
assert [len(a["talks"]) for a in AR] == [16, 46, 18, 28, 33, 38, 33, 20], [len(a["talks"]) for a in AR]   # DESIGN.md → Areas

# ---------------------------------------------------------------- icons: Style D for meaning, one line family for UI
def art(name, tone, size=28, glyph="#FFFFFF"):
    g, g2 = tone, ca.mix(tone, "#FFFFFF", .42)
    return (f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, glyph)}</svg>')

LINE = {"search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
        "out": '<path d="M7 17 17 7M9 7h8v8"/>',
        "book": '<path d="M2 5.5C4.5 4 7.5 4 12 6c4.5-2 7.5-2 10-.5V19c-2.5-1.5-5.5-1.5-10 .5-4.5-2-7.5-2-10-.5z"/><path d="M12 6v13.5"/>',
        "filter": '<path d="M4 6h16M7 12h10M10 18h4"/>',
        "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
        "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8 7.5 9.5 4.3-1.5 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>',
        "sliders": '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>',
        "phone": '<path d="M5 3.5h3.2l1.6 4-2 1.3a11 11 0 0 0 5.4 5.4l1.3-2 4 1.6v3.2A2 2 0 0 1 16.6 19 14.5 14.5 0 0 1 3 5.4 2 2 0 0 1 5 3.5z"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
        "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
        "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>'}
def ic(name, size=20, cls="", sw=2):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{LINE[name]}</svg>')

FLAG = ('<svg class="mlt-flag" viewBox="0 0 28 18" width="28" height="18" aria-hidden="true" focusable="false">'
        '<rect width="28" height="18" rx="2" fill="#8F0E35"/><path d="M0 0h9l3 1-3 1 3 1-3 1 3 1-3 1 3 1-3 1 3 1-3 1 3 1-3 1 3 1-3 1 3 1-3 1 3 1-3 1H0z" fill="#fff"/>'
        '<rect x=".5" y=".5" width="27" height="17" rx="1.5" fill="none" stroke="#0B1F4D" stroke-opacity=".12"/></svg>')

# ---------------------------------------------------------------- photo: the stand-in (section-map.md → Photo slots)
HERO = ("2026/12/lunch-talk-qatar-hero", ".webp", 90601, 1600, 1600)
def hero_pic():
    b, ext_, mid, w, h = HERO
    srcset = ", ".join(f"{UP}{b}-{s}x{s}{ext_} {s}w" for s in (768, 1024, 1536)) + f", {UP}{b}{ext_} {w}w"
    return (f'<figure class="{x}-photo {x}-lowhide" data-img="IMG-01"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{b}{ext_}" srcset="{srcset}" sizes="(min-width:1280px) 520px, 90vw" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" fetchpriority="high" decoding="async"></picture>'
            f'<span class="{x}-loc">{FLAG}Doha, Qatar</span></figure>')

SEC = []
def sec(sid, body, cls=""):
    SEC.append(f'<section id="{x}-{sid}" class="{x}-section {x}-{sid}{(" " + cls) if cls else ""}">{body}</section>')

def eyebrow(t, centre=False):
    return f'<p class="{x}-eyebrow{" " + x + "-eyebrow--c" if centre else ""}">{t}</p>'

# ================================================================ §1 hero
sec("hero", f"""<span class="{x}-swirl" aria-hidden="true"></span><div class="{x}-wrap {x}-hero__grid"><div class="{x}-hero__copy">
<p class="{x}-pill">{ic("book", 20, sw=1.8)}Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <em>in Qatar</em></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__p">Choose from a library of {N} lunch talks of 60 to 90{NB}minutes for teams in Qatar, from first-time managers to senior leaders.</p>
<form class="{x}-hsearch" role="search"><label class="{x}-sr" for="{x}-hq">Search all {N} lunch talks</label>{ic("search", 22, sw=1.8)}<input id="{x}-hq" type="search" placeholder="Search topics, keywords or categories…" autocomplete="off"><button type="submit">Search</button></form>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a><a class="{x}-btn {x}-btn--line" href="#{x}-enquire">Request a Proposal</a></div>
</div>{hero_pic()}</div>""")

# ================================================================ §2 area strip
TILES = "".join(f'<li><button type="button" class="{x}-cat" data-area="{a["key"]}" aria-pressed="false" style="--tone:{a["tone"]};--tint:{a["tint"]}">'
                f'<span class="{x}-disc">{art(a["icon"], a["tone"], 30)}</span><span>{e(a["chip"])}</span></button></li>' for a in AR)
SEC.append(f'<div id="{x}-areas" class="{x}-areas"><div class="{x}-wrap"><ul class="{x}-cats" aria-label="Browse by area">{TILES}</ul></div></div>')

# ================================================================ §3 library: Option A (the kit's area cards) + Option B (the family catalogue)
def talk_li(i, t, a):
    s = ea(f'{t["name"]} {a["chip"]} {a["name"]}'.lower())
    return (f'<li data-area="{a["key"]}" data-s="{s}"><a href="{t["url"]}" target="_blank" rel="noopener">'
            f'<span class="{x}-tn">{i}</span><span class="{x}-tt">{e(t["name"])}</span></a></li>')

def card(a):
    n = len(a["talks"])
    li = "".join(talk_li(i, t, a) for i, t in enumerate(a["talks"], 1))
    return (f'<li class="{x}-tc" data-area="{a["key"]}" style="--tone:{a["tone"]};--tint:{a["tint"]};--ttext:{a["text"]}">'
            f'<div class="{x}-tc__top"><span class="{x}-tc__ic">{art(a["icon"], a["tone"], 30)}</span><h3>{e(a["name"])}</h3>'
            f'<span class="{x}-count" aria-label="{n} topics">{n}</span></div>'
            f'<ol class="{x}-tc__list" aria-label="{ea(a["name"])} talks">{li}</ol>'
            f'<button type="button" class="{x}-more" aria-expanded="false"><span>View all {n} topics</span>{ic("arrow", 18)}</button></li>')

PROMO = (f'<li class="{x}-promo"><span class="{x}-orbit" aria-hidden="true"></span>{ic("star", 40, cls=x + "-promo__star", sw=1.6)}'
         f'<p class="{x}-promo__h">{NPLUS}{NB}Topics. Countless Learning Possibilities.</p>'
         f'<a class="{x}-promo__a" href="#{x}-enquire">Ask for a recommendation{ic("arrow", 18)}</a></li>')
CHIPS = (f'<button type="button" data-area="all" aria-pressed="true" class="is-on">All topics <b>{N}</b></button>'
         + "".join(f'<button type="button" data-area="{a["key"]}" aria-pressed="false" style="--tone:{a["tone"]}"><i></i>{e(a["chip"])} <b>{len(a["talks"])}</b></button>' for a in AR))
OPT_A = f"""<div class="{x}-lvA"><p class="{x}-opt"><b>Option A</b> · area cards, as the mock-up</p>
<div class="{x}-tools"><label class="{x}-field" role="search">{ic("search", 20, sw=1.8)}<span class="{x}-sr">Search within the {N} topics</span><input class="{x}-aq" type="search" placeholder="Search within topics…" autocomplete="off"></label>
<button type="button" class="{x}-filter" aria-expanded="false">{ic("filter", 20)}Filter</button></div>
<div class="{x}-choices" role="group" aria-label="Talk areas" hidden>{CHIPS}</div>
<p class="{x}-status" aria-live="polite"></p>
<ul class="{x}-res" aria-label="Matching talks" hidden></ul>
<ul class="{x}-grid">{"".join(card(a) for a in AR)}{PROMO}</ul></div>"""
OPT_B = f"""<div class="{x}-lvM"><p class="{x}-opt"><b>Option B</b> · the family catalogue, as our other lunch hubs</p>
<div class="{x}-lvM__bar"><label class="{x}-field" role="search">{ic("search", 20, sw=1.8)}<span class="{x}-sr">Search the {N} topics</span><input class="{x}-mq" type="search" placeholder="Search talks…" autocomplete="off"></label><p class="{x}-lvM__show" aria-live="polite"></p></div>
<div class="{x}-lvM__chips" role="group" aria-label="Talk areas"></div><ul class="{x}-lvM__grid" aria-label="Lunch talks"></ul><div class="{x}-lvM__pager"></div></div>"""
sec("topics", f"""<div class="{x}-wrap"><div class="{x}-libhead">{eyebrow("Browse the directory")}
<h2 class="{x}-h2">All Lunch &amp; Learn Topics <em>({N})</em></h2><p class="{x}-lead">Browse topics by capability, business challenge or workplace need.</p></div>
{OPT_A}{OPT_B}</div>""")

# ================================================================ §4 help
HELP = [("magnifier", V["blue"], "Can’t find the right topic?", "Tell us which skill your team needs.", True),
        ("toggle", V["wine"], "Need a customised topic?", "We can build a talk around your brief.", False),
        ("calendar", "#2E8050", "Ready to bring learning to your team?", "Share your preferred date and format.", True)]
def hcard(icn, tone, h, p, link):
    inner = (f'<span class="{x}-hc__ic">{art(icn, tone, 30)}</span><span class="{x}-hc__t"><b>{h}</b><span>{p}</span></span>')
    if link:
        return f'<li style="--tone:{tone}"><a class="{x}-hc {x}-hc--go" href="#{x}-enquire">{inner}</a></li>'
    return f'<li style="--tone:{tone}"><div class="{x}-hc">{inner}</div></li>'
sec("help", f"""<div class="{x}-wrap">{eyebrow("Personalised support", True)}<h2 class="{x}-h2 {x}-c">Let’s find the right fit for your team</h2>
<ul class="{x}-hgrid">{"".join(hcard(*h) for h in HELP)}</ul>
<p class="{x}-c"><a class="{x}-btn {x}-btn--wine" href="{CUSTOM}" target="_blank" rel="noopener">Explore Customised Corporate Training{ic("out", 18)}</a></p></div>""")

# ================================================================ §5 facts band (the other lunch hubs' "E", Qatar's published figures)
FACTS = [("book", AR[0]["tone"], "Topics", f"{NPLUS} lunch &amp; learn talks"),
         ("clock", AR[1]["tone"], "Session length", f"60 to 90{NB}minutes"),
         ("monitor", AR[2]["tone"], "Delivery", "Onsite, virtual or blended"),
         ("medal", AR[4]["tone"], "Presented by", "Industry experts"),
         ("target", AR[3]["tone"], "Approach", "Practical and relevant"),
         ("handshake", AR[5]["tone"], "Clients", "1,000+ satisfied clients"),
         ("map-pin", AR[6]["tone"], "Coverage", "Qatar-wide delivery")]
FDL = "".join(f'<div style="--tone:{t}"><span class="{x}-gl__ic">{art(i, t, 26)}</span><dt>{lab}</dt><dd>{val}</dd></div>' for i, t, lab, val in FACTS)
GLASS = "".join(f'<li><button type="button" class="{x}-gtile" data-area="{a["key"]}" style="--tone:{a["tone"]}" aria-label="{ea(a["name"])}: {len(a["talks"])} topics">'
                f'<span class="{x}-gtile__ic">{art(a["icon"], a["tone"], 22)}</span><b>{e(a["name"])}</b><small>{len(a["talks"])}</small></button></li>' for a in AR)
sec("facts", f"""<div class="{x}-wrap {x}-gfd__grid"><div>{eyebrow("At a glance")}<h2 class="{x}-h2">Lunch &amp; learn in Qatar, at a glance</h2>
<span class="{x}-gl__rule"></span><dl class="{x}-gl__grid">{FDL}</dl></div>
<div><p class="{x}-gl__sub">Topic areas</p><ul class="{x}-gglass">{GLASS}</ul></div></div>""")

# ================================================================ Get in Touch (form 92480)
BADGES = [("bolt", V["amberText"], "Fast Response"), ("shield", "#2E8050", "No Obligation"), ("sliders", V["blue"], "Tailored Solutions")]
BARS = "".join(f'<rect x="{6 + i * 19}" y="{88 - h}" width="13" height="{h}" rx="4" fill="{a["tone"]}"{"" if i % 2 else ' opacity=".75"'}/>'
               for i, (a, h) in enumerate(zip(AR, (18, 30, 22, 40, 56, 44, 66, 82))))
CHART = (f'<svg class="{x}-bars" viewBox="0 0 160 92" width="160" height="92" aria-hidden="true" focusable="false">{BARS}'
         f'<path d="M2 90h156" stroke="#DCE3F0" stroke-width="2.5" stroke-linecap="round"/></svg>')
LOGO = re.search(r"https://\S+?\.(?:png|webp|jpg)", S.field("site logo")).group(0)
SIDE = f"""<aside class="{x}-help" aria-label="Contact details"><div class="{x}-help__h"><span class="{x}-help__ic">{art("chat", V["wine"], 30)}</span><h3>We’re Here to Help</h3></div>
<p>Tell us who’s attending and how much time you have. We’ll suggest topics that fit your team’s goals and schedule.</p>
<ul class="{x}-det"><li>{ic("phone", 22, sw=1.8)}<a href="tel:{TEL}">{PHONE.replace(" ", NB)}</a></li><li>{ic("mail", 22, sw=1.8)}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>
<li>{ic("globe", 22, sw=1.8)}<a href="{SITE}/" target="_blank" rel="noopener">{S.field("footer domain link text")}</a></li></ul>
<div class="{x}-brand">{CHART}<img src="{LOGO}" alt="Knowles Training Institute Qatar" width="120" height="120" loading="lazy" decoding="async"></div>
<p class="{x}-motto">Empowering Potential. Elevating Performance.</p></aside>"""
sec("enquire", f"""<div class="{x}-wrap {x}-contact"><div class="{x}-contact__main">{eyebrow("Plan your lunch talk")}<h2 class="{x}-h2">Get in Touch</h2>
<ul class="{x}-benefits">{"".join(f'<li style="--tone:{c}">{ic(i, 20, sw=1.8)}{t}</li>' for i, c, t in BADGES)}</ul>
<div class="{x}-form">[forminator_form id="{FORM_ID}"]</div><p class="{x}-note">We use your details only to respond to this enquiry.</p></div>{SIDE}</div>""")

# ================================================================ footer: the global KTI footer in the page (Avada), as the Qatar leadership page
CC = HUB.rstrip("/") + "/"
CATS = [("Leadership Training", SITE + "/leadership-skills-training-courses-workshops-in-Qatar/")] + [(c, CC) for c in ks.FOOT_CATEGORIES[1:]]
SEC.append(ks.site_footer(x, S, CATS, spelling="UK"))

# ================================================================ CSS
def ref_part(start, end):
    t = open(REF, encoding="utf-8").read()
    a = t.index(start)
    return t[a:t.index(end, a)]
FORM_CSS = ref_part(".mlt-page .mlt-form{container:mltf/inline-size}", "/* tablets */")
DIAL_JS = ref_part("(function(){\n/* the phone's dial code", "</script>")

PAGE_VARS = dict(V, n=V["navy"], deep="#071637", rc=f'{RAD["btn"] + 2}px', r=f'{RAD["card"]}px', ease="cubic-bezier(.2,.7,.2,1)",
                 sh="0 3px 9px rgba(11,31,77,.025),0 8px 24px rgba(11,31,77,.04)", gold=V["amber"])
OWN = f"""
body:has(.mlt-page) #main{{padding:0!important}}
.mlt-page{{background:#fff;color:var(--ink);letter-spacing:-.011em}}
.mlt-page p{{color:var(--muted)}}
.mlt-page em{{font-style:normal;color:var(--wine)}}
.mlt-page .mlt-sr{{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
.mlt-page .mlt-wrap{{max-width:1272px;padding:0 40px}}
.mlt-page .mlt-section{{padding:64px 0}}
.mlt-page .mlt-c{{text-align:center}}
.mlt-page h1,.mlt-page h2,.mlt-page h3{{color:var(--navy);font-weight:800;text-wrap:balance}}
.mlt-page .mlt-h2{{font-size:clamp(30px,3.4cqi,40px)!important;line-height:1.15;letter-spacing:-.035em;margin:0 0 12px}}
.mlt-page .mlt-lead{{font-size:17px;max-width:65ch;margin:0}}
.mlt-page .mlt-eyebrow{{display:flex;align-items:center;gap:10px;margin:0 0 12px;font:800 13px/1.3 var(--hf);letter-spacing:.16em;text-transform:uppercase;color:var(--wine)}}
.mlt-page .mlt-eyebrow::before,.mlt-page .mlt-eyebrow--c::after{{content:"";width:28px;height:3px;border-radius:3px;background:var(--amber)}}
.mlt-page .mlt-eyebrow--c{{justify-content:center}}
.mlt-page a,.mlt-page button{{-webkit-tap-highlight-color:transparent}}
.mlt-page a:focus-visible,.mlt-page button:focus-visible,.mlt-page input:focus-visible{{outline:2px solid var(--blue);outline-offset:2px}}
.mlt-page button{{font-family:var(--bf);cursor:pointer}}
/* buttons */
.mlt-page .mlt-btn{{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:52px;padding:0 26px;border-radius:var(--rc);font:700 16px/1 var(--hf);white-space:nowrap;transition:background-color .2s var(--ease),color .2s var(--ease),transform .2s var(--ease)}}
.mlt-page .mlt-btn:active{{transform:translateY(1px)}}
.mlt-page .mlt-btn--fill{{background:var(--navy);color:#fff!important}}
.mlt-page .mlt-btn--fill:hover{{background:var(--deep)}}
.mlt-page .mlt-btn--line{{border:1.5px solid var(--navy);color:var(--navy)!important;background:#fff}}
.mlt-page .mlt-btn--line:hover{{background:var(--soft)}}
.mlt-page .mlt-btn--wine{{background:var(--wine);color:#fff!important}}
.mlt-page .mlt-btn--wine:hover{{background:var(--wine2)}}
/* §1 hero */
.mlt-page .mlt-hero{{overflow:hidden;isolation:isolate;padding:56px 0 64px;background:linear-gradient(109deg,#fff 34%,#fcf8f8 62%,var(--pinkWash))}}
.mlt-page .mlt-swirl{{position:absolute;z-index:-1;width:42cqi;aspect-ratio:1;right:-14cqi;top:-12cqi;border-radius:50%;pointer-events:none;background:repeating-radial-gradient(circle closest-side,transparent 0 10px,rgba(242,160,26,.45) 10px 11px);-webkit-mask-image:radial-gradient(circle closest-side,transparent 60%,#000 61%,#000 99%,transparent 100%);mask-image:radial-gradient(circle closest-side,transparent 60%,#000 61%,#000 99%,transparent 100%)}}
.mlt-page .mlt-hero__grid{{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,1fr);gap:56px;align-items:center}}
.mlt-page .mlt-pill{{display:inline-flex;align-items:center;gap:9px;margin:0;padding:9px 17px;border-radius:999px;background:#FBEAF0;color:var(--wine);font:700 14px/1.2 var(--hf)}}
.mlt-page .mlt-h1{{font-size:clamp(40px,5.6cqi,64px)!important;line-height:1.06!important;letter-spacing:-.045em;margin:20px 0 16px!important}}
.mlt-page .mlt-h1 em{{display:block}}
.mlt-page .mlt-tag{{margin:0 0 10px;font:800 clamp(21px,2.2cqi,26px)/1.2 var(--hf);letter-spacing:-.03em;color:var(--amberText)}}
.mlt-page .mlt-hero__p{{font-size:18px;line-height:1.6;max-width:36em;margin:0}}
.mlt-page .mlt-hsearch{{display:flex;align-items:center;gap:12px;height:64px;max-width:590px;margin:26px 0 18px;padding:6px 6px 6px 18px;background:#fff;border:1px solid #DCE0E9;border-radius:15px;box-shadow:0 7px 28px rgba(16,40,91,.06),0 1px 4px rgba(11,31,77,.03)}}
.mlt-page .mlt-hsearch:focus-within{{border-color:var(--blue)}}
.mlt-page .mlt-hsearch svg{{color:#626E87;flex:none}}
.mlt-page .mlt-hsearch input{{flex:1;min-width:0;height:100%;border:0!important;outline:0;background:none!important;box-shadow:none!important;padding:0!important;font:16px var(--bf);color:var(--ink)}}
.mlt-page .mlt-hsearch input::placeholder,.mlt-page .mlt-field input::placeholder{{color:#6A758B}}
.mlt-page .mlt-hsearch button{{height:100%;padding:0 26px;border:0;border-radius:11px;background:var(--wine);color:#fff;font:700 16px/1 var(--hf);transition:background-color .2s var(--ease)}}
.mlt-page .mlt-hsearch button:hover{{background:var(--wine2)}}
.mlt-page .mlt-btns{{display:flex;flex-wrap:wrap;gap:14px}}
.mlt-page .mlt-photo{{position:relative;isolation:isolate;margin:0 14px 14px 0;overflow:visible}}
.mlt-page .mlt-photo::before{{content:"";position:absolute;z-index:-1;inset:14px -14px -14px 14px;border-radius:28px {RAD["photo"] * 2}px 28px 28px;background:var(--wine)}}
.mlt-page .mlt-photo::after{{content:"";position:absolute;z-index:-2;left:-40px;bottom:-34px;width:150px;height:126px;background:radial-gradient(circle,rgba(143,14,53,.4) 1.7px,transparent 2px) 0 0/14px 14px}}
.mlt-page .mlt-photo img{{display:block;width:100%;height:auto;aspect-ratio:1.06;object-fit:cover;object-position:50% 50%;border-radius:28px {RAD["photo"] * 2}px 28px 28px}}
.mlt-page .mlt-loc{{position:absolute;left:-24px;bottom:36px;display:flex;align-items:center;gap:12px;padding:14px 20px;border-radius:14px;background:#fff;box-shadow:0 7px 26px rgba(11,31,77,.13);font:700 16px/1 var(--hf);color:var(--navy)}}
/* §2 area strip */
.mlt-page .mlt-areas{{border-top:1px solid var(--line);border-bottom:1px solid var(--line);background:#fff}}
.mlt-page .mlt-cats{{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:12px;padding:28px 0}}
.mlt-page .mlt-cat{{display:flex;flex-direction:column;align-items:center;gap:10px;width:100%;padding:6px 4px;border:0;border-radius:14px;background:none;color:var(--navy);font:600 14px/1.25 var(--bf);text-align:center;transition:color .2s var(--ease)}}
.mlt-page .mlt-disc{{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--tint);transition:transform .2s var(--ease),box-shadow .2s var(--ease)}}
.mlt-page .mlt-cat:hover,.mlt-page .mlt-cat[aria-pressed=true]{{color:var(--tone)}}
.mlt-page .mlt-cat:hover .mlt-disc,.mlt-page .mlt-cat[aria-pressed=true] .mlt-disc{{transform:translateY(-3px);box-shadow:0 10px 20px -10px var(--tone)}}
/* §3 library */
.mlt-page .mlt-topics{{background:var(--soft)}}
.mlt-page .mlt-libhead{{margin-bottom:28px}}
.mlt-page .mlt-opt{{display:flex;align-items:center;gap:10px;margin:0 0 18px;padding:10px 16px;border:1px dashed #C9D1E0;border-radius:12px;background:#fff;font-size:14px;color:var(--muted)}}
.mlt-page .mlt-opt b{{padding:3px 10px;border-radius:999px;background:var(--navy);color:#fff;font:800 12px/1.4 var(--hf);letter-spacing:.06em;text-transform:uppercase}}
.mlt-page .mlt-lvM{{margin-top:56px}}
.mlt-page .mlt-tools{{display:flex;gap:12px;margin-bottom:16px}}
.mlt-page .mlt-field{{display:flex;align-items:center;gap:10px;flex:1;min-width:0;height:50px;padding:0 16px;border:1px solid #CFD7E5;border-radius:11px;background:#fff;color:#626E87;cursor:text}}
.mlt-page .mlt-field:focus-within{{border-color:var(--blue)}}
.mlt-page .mlt-field input{{flex:1;min-width:0;height:100%;border:0!important;outline:0;background:none!important;box-shadow:none!important;padding:0!important;font:16px var(--bf);color:var(--ink)}}
.mlt-page .mlt-filter{{display:inline-flex;align-items:center;gap:9px;height:50px;padding:0 20px;border:1px solid #CFD7E5;border-radius:11px;background:#fff;color:var(--navy);font:700 16px/1 var(--hf);transition:border-color .2s var(--ease),background-color .2s var(--ease)}}
.mlt-page .mlt-filter:hover,.mlt-page .mlt-filter[aria-expanded=true]{{border-color:var(--navy)}}
.mlt-page .mlt-choices,.mlt-page .mlt-lvM__chips{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}}
.mlt-page .mlt-choices button,.mlt-page .mlt-lvM__chips button{{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:6px 14px;border:1px solid #D5DDE8;border-radius:999px;background:#fff;font:600 14px/1.2 var(--bf);color:var(--navy);transition:border-color .2s var(--ease),background-color .2s var(--ease),color .2s var(--ease)}}
.mlt-page .mlt-choices i,.mlt-page .mlt-lvM__chips i{{width:8px;height:8px;border-radius:50%;background:var(--tone)}}
.mlt-page .mlt-choices b,.mlt-page .mlt-lvM__chips b{{font-size:12px;color:var(--muted)}}
.mlt-page .mlt-choices button:hover,.mlt-page .mlt-lvM__chips button:hover{{border-color:var(--navy)}}
.mlt-page .mlt-choices button.is-on,.mlt-page .mlt-lvM__chips button.is-on{{background:var(--navy);border-color:var(--navy);color:#fff}}
.mlt-page .mlt-choices button.is-on b,.mlt-page .mlt-lvM__chips button.is-on b{{color:#FFD58A}}
.mlt-page .mlt-choices button.is-on i,.mlt-page .mlt-lvM__chips button.is-on i{{background:#FFD58A}}
.mlt-page .mlt-status{{margin:0 0 16px;font-size:16px;color:var(--navy)}}
.mlt-page .mlt-status:empty{{display:none}}
.mlt-page .mlt-status button,.mlt-page .mlt-reset{{margin-left:6px;padding:0;border:0;background:none;color:var(--wine);font:700 16px var(--bf);text-decoration:underline;text-underline-offset:3px}}
.mlt-page .mlt-grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;align-items:stretch}}
.mlt-page .mlt-tc{{display:flex;flex-direction:column;min-width:0;padding:24px 24px 0;border:1px solid var(--line);border-radius:var(--r);background:#fff;box-shadow:var(--sh)}}
.mlt-page .mlt-tc__top{{display:grid;grid-template-columns:52px minmax(0,1fr) auto;align-items:center;gap:14px;min-height:56px}}
.mlt-page .mlt-tc__ic{{display:grid;place-items:center;width:52px;height:52px;border-radius:15px;background:var(--tint)}}
.mlt-page .mlt-tc h3{{font-size:19px!important;line-height:1.25!important;letter-spacing:-.03em}}
.mlt-page .mlt-count{{padding:4px 11px;border-radius:999px;background:var(--tint);color:var(--ttext);font:800 15px/1.3 var(--hf)}}
.mlt-page ol.mlt-tc__list{{flex:1;margin:16px 0 12px;padding:0;list-style:none}}
.mlt-page .mlt-tc__list li{{margin:0}}
.mlt-page .mlt-tc__list li:nth-child(n+5){{display:none}}
.mlt-page .mlt-tc__list a{{display:flex;gap:10px;padding:7px 0;font-size:16px;font-weight:500;line-height:1.45;color:var(--navy);transition:color .2s var(--ease)}}
.mlt-page .mlt-tc__list li:nth-child(even) a{{color:var(--blue)}}
.mlt-page .mlt-tc__list a:hover .mlt-tt{{text-decoration:underline;text-underline-offset:3px}}
.mlt-page .mlt-tn{{flex:none;min-width:22px;text-align:right;font-weight:700;color:var(--tone)}}
.mlt-page .mlt-tc__list li:nth-child(even) .mlt-tn{{color:var(--blue)}}
.mlt-page .mlt-more{{display:flex;align-items:center;justify-content:space-between;width:100%;padding:17px 0 19px;border:0;border-top:1px solid #E8EAF1;background:none;color:var(--wine);font:700 15px/1.2 var(--hf);text-align:left}}
.mlt-page .mlt-more svg{{transition:transform .2s var(--ease)}}
.mlt-page .mlt-more:hover span{{text-decoration:underline;text-underline-offset:3px}}
.mlt-page .mlt-tc.is-open{{grid-column:1 / -1}}
.mlt-page .mlt-tc.is-open .mlt-tc__list{{columns:3 260px;column-gap:32px}}
.mlt-page .mlt-tc.is-open .mlt-tc__list li{{display:block;break-inside:avoid}}
.mlt-page .mlt-tc.is-open .mlt-more svg{{transform:rotate(-90deg)}}
.mlt-page .mlt-promo{{position:relative;isolation:isolate;overflow:hidden;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:20px;min-height:300px;padding:34px;border-radius:var(--r);background:linear-gradient(135deg,#710D2C,#97163C 72%,#7C0F2F);color:#fff}}
.mlt-page .mlt-orbit{{position:absolute;z-index:-1;width:360px;height:360px;right:-170px;top:-120px;border-radius:50%;opacity:.55;background:repeating-radial-gradient(circle closest-side,transparent 0 10px,rgba(242,160,26,.5) 10px 11px)}}
.mlt-page .mlt-promo__star{{color:#FFCC70;fill:rgba(255,204,112,.15)}}
.mlt-page .mlt-promo__h{{margin:0;font:800 clamp(26px,2.8cqi,32px)/1.18 var(--hf);letter-spacing:-.035em;color:#fff}}
.mlt-page .mlt-promo__a{{display:inline-flex;align-items:center;gap:10px;font:700 16px/1.2 var(--hf);color:#fff!important}}
.mlt-page .mlt-promo__a:hover{{text-decoration:underline;text-underline-offset:4px}}
.mlt-page .mlt-grid.is-one .mlt-promo{{display:none}}
.mlt-page ul.mlt-res{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0 0 8px;padding:0;list-style:none}}
.mlt-page .mlt-res a{{display:flex;align-items:center;gap:12px;height:100%;min-height:64px;padding:12px 16px;border:1px solid var(--line);border-left:4px solid var(--tone);border-radius:12px;background:#fff;color:var(--navy);font-weight:600;line-height:1.35;transition:transform .2s var(--ease),box-shadow .2s var(--ease)}}
.mlt-page .mlt-res a:hover{{transform:translateY(-3px);box-shadow:0 14px 24px -16px var(--tone)}}
.mlt-page .mlt-res small{{display:block;margin-top:2px;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}}
/* Option B: the family catalogue ("Option M"), in the kit's colours */
.mlt-page .mlt-lvM__bar{{display:flex;align-items:center;gap:24px;padding:20px 24px;border-radius:var(--r) var(--r) 14px 14px;background:linear-gradient(120deg,var(--deep),var(--navy))}}
.mlt-page .mlt-lvM__bar .mlt-field{{border-color:transparent;height:52px}}
.mlt-page .mlt-lvM__show{{flex:0 0 230px;margin:0;font-size:15px;color:#DCE4F0;text-align:right;white-space:nowrap}}
.mlt-page .mlt-lvM__show b{{color:#FFD58A}}
.mlt-page .mlt-lvM__chips{{margin:20px 0 22px}}
.mlt-page ul.mlt-lvM__grid{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:216px;gap:18px}}
.mlt-page .mlt-lvM__grid li{{min-width:0;margin:0}}
.mlt-page .mlt-mc{{display:flex;flex-direction:column;height:100%;overflow:hidden;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:var(--sh);color:var(--navy)!important;transition:transform .2s var(--ease),box-shadow .2s var(--ease)}}
.mlt-page .mlt-mc:hover{{transform:translateY(-3px);box-shadow:0 18px 30px -18px color-mix(in srgb,var(--tone) 60%,#000)}}
.mlt-page .mlt-mc__hd{{position:relative;flex:none;display:grid;grid-template-columns:minmax(0,1fr) 44px;align-items:center;gap:12px;height:116px;padding:14px 16px;background:linear-gradient(135deg,color-mix(in srgb,var(--tone) 20%,#fff),color-mix(in srgb,var(--tone) 8%,#fff))}}
.mlt-page .mlt-mc__t{{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;font:800 16.5px/1.3 var(--hf);color:var(--navy)}}
.mlt-page .mlt-mc__sh svg{{display:block;width:40px;height:40px}}
.mlt-page .mlt-mc__bd{{display:flex;flex-direction:column;gap:6px;flex:1;padding:12px 16px 16px}}
.mlt-page .mlt-mc__a{{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:color-mix(in srgb,var(--tone) 72%,#000);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.mlt-page .mlt-mc__btn{{display:flex;align-items:center;justify-content:center;gap:6px;margin-top:auto;padding:9px 12px;border:1px solid #D5DDE8;border-radius:10px;font-size:14px;font-weight:700;color:var(--navy);transition:border-color .2s var(--ease),background-color .2s var(--ease),color .2s var(--ease)}}
.mlt-page .mlt-mc:hover .mlt-mc__btn{{background:var(--navy);border-color:var(--navy);color:#fff}}
.mlt-page .mlt-lvM__none{{grid-column:1 / -1;padding:24px;background:#fff;border:1px dashed var(--line);border-radius:var(--r);font-weight:600;color:var(--navy)}}
.mlt-page .mlt-lvM__pager{{margin-top:24px;text-align:center}}
.mlt-page .mlt-lvM__pager div{{display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap;justify-content:center}}
.mlt-page .mlt-lvM__pager button{{min-width:40px;height:40px;padding:0 12px;border:1px solid #D5DDE8;border-radius:999px;background:#fff;font:700 14px/1 var(--hf);color:var(--navy)}}
.mlt-page .mlt-lvM__pager button:hover{{border-color:var(--navy)}}
.mlt-page .mlt-lvM__pager button.is-on{{background:var(--navy);border-color:var(--navy);color:#fff}}
.mlt-page .mlt-lvM__pager button:disabled{{opacity:.4;cursor:default}}
.mlt-page .mlt-lvM__pager span{{color:var(--muted)}}
.mlt-page .mlt-lvM__pager p{{margin:8px 0 0;font-size:13px}}
/* §4 help */
.mlt-page .mlt-help-sec{{background:#fff}}
.mlt-page ul.mlt-hgrid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin:32px 0 30px;padding:0;list-style:none}}
.mlt-page .mlt-hgrid li{{margin:0}}
.mlt-page .mlt-hc{{display:flex;flex-direction:column;align-items:flex-start;gap:18px;height:100%;padding:28px;border:1px solid var(--line);border-radius:var(--r);background:linear-gradient(130deg,#fff,#FCFCFF);box-shadow:var(--sh);text-align:left}}
.mlt-page .mlt-hc--go{{transition:transform .2s var(--ease),box-shadow .2s var(--ease)}}
.mlt-page .mlt-hc--go:hover{{transform:translateY(-3px);box-shadow:0 16px 30px -16px color-mix(in srgb,var(--tone) 60%,transparent)}}
.mlt-page .mlt-hc__ic{{display:grid;place-items:center;width:56px;height:56px;border-radius:15px;background:color-mix(in srgb,var(--tone) 12%,#fff)}}
.mlt-page .mlt-hc__t b{{display:block;font:800 19px/1.3 var(--hf);letter-spacing:-.03em;color:var(--navy)}}
.mlt-page .mlt-hc__t span{{display:block;margin-top:6px;font-size:16px;color:var(--muted)}}
/* §5 facts band */
.mlt-page .mlt-facts{{background:var(--navy);color:#DCE6F5}}
.mlt-page .mlt-facts .mlt-eyebrow{{color:#FFD58A}}
.mlt-page .mlt-facts .mlt-h2{{color:#fff;margin:0}}
.mlt-page .mlt-gfd__grid{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:56px;align-items:start}}
.mlt-page .mlt-gl__rule{{display:block;width:64px;height:4px;border-radius:2px;background:var(--amber);margin:16px 0 24px}}
.mlt-page dl.mlt-gl__grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin:0;border-top:1px solid rgba(255,255,255,.18)}}
.mlt-page .mlt-gl__grid>div{{display:grid;grid-template-columns:44px minmax(0,1fr);column-gap:12px;align-content:center;padding:16px 16px 16px 0;border-bottom:1px solid rgba(255,255,255,.18)}}
.mlt-page .mlt-gl__grid>div:nth-child(even){{padding:16px 0 16px 16px;border-left:1px solid rgba(255,255,255,.18)}}
.mlt-page .mlt-gl__grid>div:last-child:nth-child(odd){{grid-column:1 / -1}}
.mlt-page .mlt-gl__ic{{grid-row:1/3;display:flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:12px;background:#fff}}
.mlt-page .mlt-facts dt{{font-size:12px;font-weight:700;letter-spacing:.1em;line-height:1.4;text-transform:uppercase;color:#C9D4EA}}
.mlt-page .mlt-facts dd{{margin:0;font:700 16px/1.35 var(--hf);color:#fff}}
.mlt-page .mlt-gl__sub{{margin:4px 0 14px;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#C9D4EA}}
.mlt-page ul.mlt-gglass{{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;margin:0;padding:0;list-style:none}}
.mlt-page .mlt-gglass li{{margin:0}}
.mlt-page .mlt-gtile{{display:grid;grid-template-columns:36px minmax(0,1fr) auto;align-items:center;column-gap:12px;width:100%;min-height:52px;padding:7px 14px 7px 8px;border:1px solid rgba(255,255,255,.18);border-left:3px solid var(--tone);border-radius:10px;background:rgba(255,255,255,.07);color:#fff;text-align:left;transition:background-color .2s var(--ease),border-color .2s var(--ease)}}
.mlt-page .mlt-gtile:hover{{background:rgba(255,255,255,.14);border-color:rgba(255,255,255,.32);border-left-color:var(--tone)}}
.mlt-page .mlt-gtile__ic{{display:flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:8px;background:#fff}}
.mlt-page .mlt-gtile b{{font:600 15px/1.3 var(--bf)}}
.mlt-page .mlt-gtile small{{font-size:13px;font-weight:700;color:#DCE4F0}}
.mlt-page .mlt-facts :focus-visible{{outline-color:#FFD58A}}
/* Get in Touch */
.mlt-page .mlt-enquire{{background:var(--soft)}}
.mlt-page .mlt-contact{{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:64px;align-items:stretch}}
.mlt-page ul.mlt-benefits{{display:flex;flex-wrap:wrap;gap:12px 26px;margin:16px 0 28px;padding:0;list-style:none}}
.mlt-page .mlt-benefits li{{display:flex;align-items:center;gap:8px;margin:0;font-weight:600;font-size:15px;color:var(--navy)}}
.mlt-page .mlt-benefits svg{{color:var(--tone)}}
.mlt-page .mlt-note{{margin:12px 0 0;font-size:14px}}
.mlt-page .mlt-help{{display:flex;flex-direction:column;padding:36px 38px;border:1px solid var(--line);border-radius:var(--r);background:#fff;box-shadow:var(--sh)}}
.mlt-page .mlt-help__h{{display:flex;align-items:center;gap:16px}}
.mlt-page .mlt-help__ic{{display:grid;place-items:center;flex:none;width:56px;height:56px;border-radius:15px;background:#FBEAF0}}
.mlt-page .mlt-help h3{{font-size:clamp(24px,2.6cqi,30px)!important;letter-spacing:-.035em}}
.mlt-page .mlt-help>p{{margin:18px 0 20px;font-size:17px}}
.mlt-page ul.mlt-det{{margin:0;padding:0;list-style:none}}
.mlt-page .mlt-det li{{display:flex;align-items:center;gap:16px;margin:0;padding:9px 0;color:var(--wine)}}
.mlt-page .mlt-det a{{font:600 18px/1.3 var(--bf);color:var(--navy);overflow-wrap:anywhere}}
.mlt-page .mlt-det a:hover{{color:var(--wine)}}
.mlt-page .mlt-brand{{flex:1;display:flex;align-items:center;justify-content:space-around;gap:16px;margin:24px 0 16px;padding-top:24px;border-top:1px solid var(--line)}}
.mlt-page .mlt-brand img{{width:120px;height:auto}}
.mlt-page .mlt-motto{{margin:0;text-align:center;font:700 16px/1.3 var(--hf);color:var(--wine)}}
/* footer */
{ks.footer_css(x, accent="var(--wine)", accent_dark="var(--wine2)")}
.mlt-page .mlt-footer{{border-top:1px solid var(--line)}}
/* widths */
@container (max-width:1150px){{
.mlt-page .mlt-wrap{{padding:0 32px}}
.mlt-page .mlt-hero__grid{{gap:40px}}
.mlt-page .mlt-cats{{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:20px}}
.mlt-page .mlt-tc{{padding:20px 20px 0}}
.mlt-page .mlt-tc__top{{grid-template-columns:46px minmax(0,1fr) auto;gap:12px}}
.mlt-page .mlt-tc__ic{{width:46px;height:46px;border-radius:13px}}
.mlt-page .mlt-tc h3{{font-size:17.5px!important}}
.mlt-page ul.mlt-lvM__grid{{grid-template-columns:repeat(3,minmax(0,1fr))}}
.mlt-page .mlt-contact{{gap:40px}}
.mlt-page .mlt-help{{padding:30px 28px}}
}}
@container (max-width:960px){{
.mlt-page .mlt-grid,.mlt-page ul.mlt-res{{grid-template-columns:repeat(2,minmax(0,1fr))}}
.mlt-page .mlt-promo{{grid-column:1 / -1;min-height:0}}
.mlt-page .mlt-gfd__grid{{grid-template-columns:minmax(0,1fr);gap:32px}}
.mlt-page ul.mlt-gglass{{grid-template-columns:repeat(2,minmax(0,1fr))}}
.mlt-page .mlt-contact{{grid-template-columns:minmax(0,1fr)}}
.mlt-page ul.mlt-hgrid{{grid-template-columns:minmax(0,1fr)}}
.mlt-page .mlt-hc{{flex-direction:row;align-items:center}}
.mlt-page ul.mlt-lvM__grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}
}}
@container (max-width:767px){{
.mlt-page .mlt-wrap{{padding:0 18px}}
.mlt-page .mlt-section{{padding:44px 0}}
.mlt-page .mlt-hero{{padding:32px 0 44px}}
.mlt-page .mlt-hero__grid{{grid-template-columns:minmax(0,1fr)}}
.mlt-page .mlt-hero__p{{font-size:16px}}
.mlt-page .mlt-hsearch{{height:56px;padding:5px 5px 5px 12px;gap:8px}}
.mlt-page .mlt-hsearch button{{padding:0 16px;font-size:15px}}
.mlt-page .mlt-btns .mlt-btn{{flex:1 1 200px;padding:0 16px}}
.mlt-page .mlt-swirl{{width:70cqi;right:-30cqi;top:-20cqi}}
.mlt-page .mlt-cats{{padding:22px 0;gap:16px 8px}}
.mlt-page .mlt-cat{{font-size:13px}}
.mlt-page .mlt-disc{{width:50px;height:50px}}
.mlt-page .mlt-grid,.mlt-page ul.mlt-res{{grid-template-columns:minmax(0,1fr)}}
.mlt-page .mlt-tc.is-open .mlt-tc__list{{columns:1}}
.mlt-page .mlt-lvM__bar{{flex-direction:column;align-items:stretch;gap:10px;padding:16px 14px}}
.mlt-page .mlt-lvM__bar .mlt-field{{flex:none}}
.mlt-page .mlt-lvM__show{{flex:none;text-align:left}}
.mlt-page .mlt-lvM__chips,.mlt-page .mlt-choices{{flex-wrap:nowrap;overflow-x:auto;padding-bottom:4px}}
.mlt-page .mlt-lvM__chips button,.mlt-page .mlt-choices button{{flex:none}}
.mlt-page ul.mlt-lvM__grid{{grid-template-columns:minmax(0,1fr)}}
.mlt-page ul.mlt-gglass,.mlt-page dl.mlt-gl__grid{{grid-template-columns:minmax(0,1fr)}}
.mlt-page .mlt-gl__grid>div,.mlt-page .mlt-gl__grid>div:nth-child(even){{padding:12px 0;border-left:0}}
.mlt-page .mlt-hc{{padding:20px}}
.mlt-page .mlt-help{{padding:24px 20px}}
.mlt-page .mlt-det a{{font-size:16px}}
}}
@container (max-width:420px){{
.mlt-page .mlt-tools{{flex-wrap:wrap}}
.mlt-page .mlt-filter{{flex:1}}
.mlt-page .mlt-brand .mlt-bars{{width:120px;height:auto}}
.mlt-page .mlt-brand img{{width:96px}}
}}
@media (prefers-reduced-motion:reduce){{.mlt-page *{{transition:none!important}}}}
/* fixes after the first save (2026-12-15): [hidden] beats the display rules; the side chart; the phone strip and tools */
.mlt-page [hidden]{{display:none!important}}
.mlt-page .mlt-bars{{flex:none}}
@container (max-width:767px){{.mlt-page .mlt-btn--wine{{white-space:normal;height:auto;min-height:52px;padding:12px 20px;line-height:1.3;text-align:center}}}}
@container (max-width:480px){{.mlt-page .mlt-cats{{column-gap:2px}}.mlt-page .mlt-cat{{padding:6px 0;font-size:12px;letter-spacing:-.02em;overflow-wrap:anywhere}}
.mlt-page .mlt-tools .mlt-field{{flex:1 1 100%}}}}
/* the form: the signed-off family's (the reference page), Name and Email in one row from 420px (forms.md) */
{FORM_CSS}
@container mltf (min-width:420px){{.mlt-page .mlt-form .forminator-ui .forminator-row:has(>.forminator-field-name),.mlt-page .mlt-form .forminator-ui .forminator-row:has(>.forminator-col>.forminator-field-name){{display:flex!important;gap:16px;margin-left:0!important;margin-right:0!important}}
.mlt-page .mlt-form .forminator-ui .forminator-row:has(>.forminator-field-name)>.forminator-col,.mlt-page .mlt-form .forminator-ui .forminator-row:has(>.forminator-col>.forminator-field-name)>.forminator-col{{flex:1 1 0!important;min-width:0;width:auto!important;max-width:none!important;padding:0!important;margin-bottom:0!important}}}}
"""
CSS = ks.base_css(x, PAGE_VARS, [], fonts=("Inter", "Plus Jakarta Sans")) + OWN
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')

# ================================================================ script: same-page scroll, the area strip, Option A, Option B, the hero search
SHAPES = [ca.ICONS[n] for n in ("target", "star", "chart", "cube", "puzzle", "bulb")]
SHAPES_JS = json.dumps({a["key"]: [f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{s(a["tone"], ca.mix(a["tone"], "#FFFFFF", .42), "#FFFFFF")}</svg>'
                                     for s in SHAPES] for a in AR})
AREAS_JS = json.dumps([dict(k=a["key"], n=a["name"], sh=a["chip"], t=a["tone"]) for a in AR])
JS = """<script>
(function(){var root=document.querySelector('.mlt-page');if(!root)return;root.classList.add('mlt-js');
var AREAS=@@AREAS@@,AK={};AREAS.forEach(function(a){AK[a.k]=a;});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/\\s+/g,' ').trim();}
function go(el){el.scrollIntoView({behavior:'smooth',block:'start'});}
var ARW='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
var TALKS=[].map.call(root.querySelectorAll('.mlt-tc__list li'),function(li){var a=li.querySelector('a');return {n:li.querySelector('.mlt-tt').textContent,u:a.href,k:li.getAttribute('data-area'),s:norm(li.getAttribute('data-s'))};});
var N=TALKS.length,lib=document.getElementById('mlt-topics');
/* Option A: the kit's area cards: search lists every match, the filter shows one area's card opened, "View all" opens a card */
var A=root.querySelector('.mlt-lvA'),aq=A.querySelector('.mlt-aq'),grid=A.querySelector('.mlt-grid'),res=A.querySelector('.mlt-res'),st=A.querySelector('.mlt-status'),
 ch=A.querySelector('.mlt-choices'),fb=A.querySelector('.mlt-filter'),cards=[].slice.call(grid.querySelectorAll('.mlt-tc')),area='all';
function openCard(c,on){c.classList.toggle('is-open',on);var b=c.querySelector('.mlt-more'),n=c.querySelectorAll('.mlt-tc__list li').length;b.setAttribute('aria-expanded',on?'true':'false');b.querySelector('span').textContent=on?'Show fewer topics':'View all '+n+' topics';}
function renderA(){var t=norm(aq.value);
 [].forEach.call(ch.children,function(b){var on=b.getAttribute('data-area')===area;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});
 if(t){var sh=TALKS.filter(function(x){return (area==='all'||x.k===area)&&x.s.indexOf(t)!==-1;});grid.hidden=true;res.hidden=!sh.length;
  res.innerHTML=sh.map(function(x){var a=AK[x.k];return '<li style="--tone:'+a.t+'"><a href="'+esc(x.u)+'" target="_blank" rel="noopener"><span>'+esc(x.n)+'<small>'+esc(a.n)+'</small></span></a></li>';}).join('');
  st.innerHTML=sh.length?'<b>'+sh.length+'</b> topic'+(sh.length>1?'s':'')+' match “'+esc(aq.value.trim())+'”'+(area!=='all'?' in '+esc(AK[area].n):'')+'. <button type="button" class="mlt-reset">Show all '+N+' topics</button>'
   :'No topic matches “'+esc(aq.value.trim())+'”. <button type="button" class="mlt-reset">Show all '+N+' topics</button>';return;}
 res.hidden=true;res.innerHTML='';grid.hidden=false;grid.classList.toggle('is-one',area!=='all');
 cards.forEach(function(c){var on=area==='all'||c.getAttribute('data-area')===area;c.hidden=!on;openCard(c,area!=='all'&&on);});
 st.innerHTML=area==='all'?'':'Showing the '+cards.filter(function(c){return !c.hidden;})[0].querySelectorAll('li').length+' topics in '+esc(AK[area].n)+'. <button type="button" class="mlt-reset">Show all areas</button>';}
grid.addEventListener('click',function(e){var b=e.target.closest('.mlt-more');if(!b)return;var c=b.closest('.mlt-tc'),on=!c.classList.contains('is-open');openCard(c,on);if(!on&&c.getBoundingClientRect().top<0)go(c);});
fb.addEventListener('click',function(){var on=ch.hidden;ch.hidden=!on;fb.setAttribute('aria-expanded',on?'true':'false');});
ch.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;setArea(b.getAttribute('data-area'),false);});
aq.addEventListener('input',function(){area='all';strip.forEach(function(b){b.setAttribute('aria-pressed','false');});renderA();});
A.addEventListener('click',function(e){if(e.target.closest('.mlt-reset')){aq.value='';setArea('all',false);}});
/* Option B: the family catalogue ("Option M"): area buttons, fixed-size cards, numbered pages */
var M=root.querySelector('.mlt-lvM'),mq=M.querySelector('.mlt-mq'),mChips=M.querySelector('.mlt-lvM__chips'),mGrid=M.querySelector('.mlt-lvM__grid'),mPager=M.querySelector('.mlt-lvM__pager'),mShow=M.querySelector('.mlt-lvM__show'),mPage=0,mArea='all',SHAPES=@@SHAPES@@;
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;return h;}
mChips.innerHTML=[{k:'all',sh:'All talks',t:'#0B1F4D'}].concat(AREAS).map(function(a){var c=a.k==='all'?N:TALKS.filter(function(x){return x.k===a.k;}).length;return '<button type="button" data-area="'+a.k+'" style="--tone:'+a.t+'" aria-pressed="false"><i></i>'+esc(a.sh)+' <b>'+c+'</b></button>';}).join('');
function renderM(keep){var t=norm(mq.value),sh=TALKS.filter(function(x){return (mArea==='all'||x.k===mArea)&&(!t||x.s.indexOf(t)!==-1);}),pp=M.clientWidth<700?6:12,P=Math.max(1,Math.ceil(sh.length/pp));
 if(!keep)mPage=0;mPage=Math.min(mPage,P-1);
 [].forEach.call(mChips.children,function(b){var on=b.getAttribute('data-area')===mArea;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});
 mShow.innerHTML=sh.length?'Showing <b>'+(mPage*pp+1)+'–'+Math.min(sh.length,mPage*pp+pp)+'</b> of '+sh.length+' talks':'No talk matches';
 mGrid.innerHTML=sh.length?sh.slice(mPage*pp,mPage*pp+pp).map(function(x){var a=AK[x.k],s=SHAPES[x.k][hash(x.n)%6];
  return '<li><a class="mlt-mc" href="'+esc(x.u)+'" target="_blank" rel="noopener" style="--tone:'+a.t+'"><span class="mlt-mc__hd"><span class="mlt-mc__t">'+esc(x.n)+'</span><span class="mlt-mc__sh">'+s+'</span></span>'+
  '<span class="mlt-mc__bd"><span class="mlt-mc__a">'+esc(a.n)+'</span><span class="mlt-mc__btn">View Talk '+ARW+'</span></span></a></li>';}).join('')
  :'<li class="mlt-lvM__none">No talk matches your search. <button type="button" class="mlt-reset">Show all '+N+' talks</button></li>';
 var h='',L=[],i;for(i=0;i<P;i++)if(i===0||i===P-1||Math.abs(i-mPage)<=1)L.push(i);
 h+='<button type="button" data-p="'+(mPage-1)+'"'+(mPage===0?' disabled':'')+'>‹ Prev</button>';
 L.forEach(function(p,j){if(j&&p-L[j-1]>1)h+='<span>…</span>';h+='<button type="button" data-p="'+p+'"'+(p===mPage?' class="is-on" aria-current="true"':'')+' aria-label="Page '+(p+1)+' of '+P+'">'+(p+1)+'</button>';});
 h+='<button type="button" data-p="'+(mPage+1)+'"'+(mPage>=P-1?' disabled':'')+'>Next ›</button>';
 mPager.innerHTML=P>1?'<div>'+h+'</div><p>Page '+(mPage+1)+' of '+P+'</p>':'';}
mChips.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;mArea=b.getAttribute('data-area');mq.value='';renderM();});
mq.addEventListener('input',function(){mArea='all';renderM();});
mPager.addEventListener('click',function(e){var b=e.target.closest('button');if(!b||b.disabled)return;mPage=+b.getAttribute('data-p');renderM(true);if(M.getBoundingClientRect().top<0)go(M);});
mGrid.addEventListener('click',function(e){if(e.target.closest('.mlt-reset')){mq.value='';mArea='all';renderM();}});
var rw=M.clientWidth;window.addEventListener('resize',function(){if(M.clientWidth!==rw){rw=M.clientWidth;renderM(true);}});
/* one area for the whole page: the strip, the facts band rows, the Option A filter and the Option B buttons */
var strip=[].slice.call(root.querySelectorAll('.mlt-cat'));
function setArea(k,scroll){area=k;mArea=k;aq.value='';mq.value='';
 strip.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-area')===k?'true':'false');});
 if(k!=='all'){ch.hidden=false;fb.setAttribute('aria-expanded','true');}renderA();renderM();if(scroll)go(lib);}
root.addEventListener('click',function(e){var t=e.target.closest('.mlt-cat,.mlt-gtile');if(t){var k=t.getAttribute('data-area');setArea(t.classList.contains('mlt-cat')&&t.getAttribute('aria-pressed')==='true'?'all':k,true);return;}
 var a=e.target.closest('a[href^="#mlt-"]');if(!a)return;var el=document.getElementById(a.getAttribute('href').slice(1));if(!el)return;e.preventDefault();go(el);});
/* the hero search: its words go to Option A's search (both options list the matches) */
var hs=root.querySelector('.mlt-hsearch');hs.addEventListener('submit',function(e){e.preventDefault();var v=hs.querySelector('input').value;area='all';mArea='all';aq.value=v;mq.value=v;
 strip.forEach(function(b){b.setAttribute('aria-pressed','false');});renderA();renderM();go(lib);});
renderA();renderM();
})();
@@DIAL@@
</script>""".replace("@@AREAS@@", AREAS_JS).replace("@@SHAPES@@", SHAPES_JS).replace("@@DIAL@@", DIAL_JS.strip())

# the help section's own class (its id stays mlt-help; the side panel is .mlt-help)
SEC = [s.replace(f'class="{x}-section {x}-help"', f'class="{x}-section {x}-help-sec"') for s in SEC]
size = ks.write_page(OUT, x, CSS, SEC, JS, fonts_link=FONTS, attrs=' data-faq="0"')
page = open(OUT, encoding="utf-8").read()
assert not re.search(r"gr" r"eece|cz" r"ech|maur" r"itius|portu" r"gal|nig" r"eria|seych" r"elles", re.sub(r"<script>.*?</script>|/\*.*?\*/", "", page, flags=re.S), re.I), "another country's name"
print(OUT, len(page.encode()), "bytes,", N, "talks in", len(AR), "areas")
