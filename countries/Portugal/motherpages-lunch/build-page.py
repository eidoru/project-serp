#!/usr/bin/env python3
"""Portugal · Lunch mother page ("Lunch & Learn Talks in Portugal") · Stage 2 builder.

The first lunch mother page built from its OWN mock-ups (user, 2026-12-08): templates/template-1.png, template-2.png
(slices in templates/sections/) give the structure and the look; the checklist is
products/motherpages-lunch/rules/lunch-mother-checklist.md. No kti_mother, no leadership page.
  * words: section-map.md (approved 2026-12-08) · talks: talk-catalogue.md (the build's only source of talks)
  * look: DESIGN.md → Build values (VARS, AREA) · site facts: ../DOMAIN.md
  * base CSS from shared/tools/kti_starter.py; icons SVG Style D from shared/tools/kti_cardart.py (shared/icons/)
  * NO FORM (user, 2026-12-08, the Build command: "no form: Get in Touch buttons → /contact/"): every enquiry button opens
    the site's Contact page in a new tab. The page is ONE Elementor HTML widget (no markers; kti.elEncode), wrapper
    data-site-footer (the site's own footer) and data-faq="0" (the mock-ups have no FAQ: check-page.py / kti.lint).
Writes the first paste only (shared/tools/.bridge/out/portugal-motherpages-lunch.html): after the first save the
website is the only copy (shared/PIPELINE.md → Saving). After the sign-off this becomes
products/motherpages-lunch/tools/starter-mockups.py.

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
V, AREA_TONE = D["VARS"], D["AREA"]
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
CUSTOM = S.url("customized page")
CONTACT = SITE + "/contact-us/"        # the site's Contact page (/contact/ redirects to a lunch talk page, 2026-12-08)
LOGO = S.field("site logo").strip().split()[0]
PHONE = "+65 6714 6663"                # the hub's number, the only one on the site (DOMAIN.md → Contact details)
DOMAIN_TEXT = S.field("footer domain link text")
x = "mlt"

# ---------------------------------------------------------------- the talks (talk-catalogue.md)
ICON = {"leadership": "people", "communication": "chat", "feedback": "cycle", "networking": "network",
        "productivity": "clock", "learning": "book", "mindset": "mindset", "wellbeing": "heart", "hr": "org-chart",
        "project": "clipboard", "sales": "chart", "compliance": "shield-check", "creativity": "bulb",
        "technology": "monitor", "customer": "headset", "finance": "calculator"}
AREAS = []
for blk in re.split(r"^## ", open(os.path.join(HERE, "talk-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    km = re.search(r'Key (\w+) · Chip "([^"]+)"', blk)
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    talks = [dict(name=r[0], url=SITE + r[1].strip("`").rstrip("/") + "/") for r in rows]   # the canonical URL (no redirect)
    assert len(talks) == int(m.group(2)), head_
    talks.sort(key=lambda t: t["name"].lower())
    k = km.group(1)
    AREAS.append(dict(key=f"a{len(AREAS) + 1}", k=k, name=m.group(1), chip=km.group(2), tone=AREA_TONE[k],
                      icon=ICON[k], talks=talks))
N, K = sum(len(a["talks"]) for a in AREAS), len(AREAS)
NPLUS = f"{N // 10 * 10}+"
assert (N, K) == (232, 16), (N, K)
assert len({t["url"] for a in AREAS for t in a["talks"]}) == N, "a talk twice"

e = lambda s: _h.escape(s, quote=False)
ea = lambda s: _h.escape(s, quote=True)

# ---------------------------------------------------------------- icons
def art(name, tone, size=44, cls=""):
    """A library icon (SVG Style D), drawn in one area colour: glyph = the tone, second tone = a lighter tint."""
    g2 = ca.mix(tone, "#FFFFFF", .42)
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](tone, g2, "#FFFFFF")}</svg>')

LINE = {
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chev": '<path d="M6 9l6 6 6-6"/>',
    "filter": '<path d="M4 5h16l-6 7.5V19l-4 1.5v-8z"/>',
    "phone": '<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a1.5 1.5 0 0 1-1.6 1.5A16 16 0 0 1 3.5 5.6 1.5 1.5 0 0 1 5 4z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "sliders": '<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 19c0-3.4 2.7-5.5 6-5.5s6 2.1 6 5.5"/><path d="M16 5.2a3 3 0 0 1 0 5.6M17.5 13.8c2 .6 3.5 2.4 3.5 5.2"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "star": '<path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.5 1.3 6.6L12 17.2l-5.9 3.3 1.3-6.6-4.9-4.5 6.6-.8z"/>',
}
def ic(name, size=20, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{LINE[name]}</svg>')

def azulejo(uid, cls):
    """The Portuguese tile corner (DESIGN.md → Motifs): a 4×4 grid of blue-and-white tiles, faded by a CSS mask."""
    return (f'<svg class="{x}-azul {cls}" viewBox="0 0 200 200" aria-hidden="true" focusable="false"><defs>'
            f'<pattern id="{uid}" width="50" height="50" patternUnits="userSpaceOnUse">'
            '<rect width="50" height="50" fill="#fff"/><rect x=".75" y=".75" width="48.5" height="48.5" fill="none" stroke="#7FB3E6" stroke-width="1.5"/>'
            '<path d="M0 0h10a10 10 0 0 1-10 10zM50 0v10a10 10 0 0 1-10-10zM0 50v-10a10 10 0 0 1 10 10zM50 50h-10a10 10 0 0 1 10-10z" fill="#7FB3E6"/>'
            '<g fill="#1D4ED8"><circle cx="25" cy="15" r="7"/><circle cx="25" cy="35" r="7"/><circle cx="15" cy="25" r="7"/><circle cx="35" cy="25" r="7"/></g>'
            '<path d="M25 17l2.6 5.4 5.4 2.6-5.4 2.6L25 33l-2.6-5.4L17 25l5.4-2.6z" fill="#fff"/><circle cx="25" cy="25" r="2.2" fill="#1D4ED8"/>'
            f'</pattern></defs><rect width="200" height="200" fill="url(#{uid})"/></svg>')

BARS = ('<svg class="mlt-bars" viewBox="0 0 120 90" aria-hidden="true" focusable="false">'
        '<rect x="6" y="62" width="18" height="24" rx="3" fill="#B9E1F5"/><rect x="32" y="50" width="18" height="36" rx="3" fill="#14A3A0"/>'
        '<rect x="58" y="36" width="18" height="50" rx="3" fill="#22A15A"/><rect x="84" y="20" width="18" height="66" rx="3" fill="#E8A21A"/>'
        '<path d="M8 48C40 44 72 30 104 8" fill="none" stroke="#053769" stroke-width="3.5" stroke-linecap="round"/>'
        '<path d="M92 6l13 1-6 11" fill="none" stroke="#053769" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ---------------------------------------------------------------- photos (section-map.md → Photo slots; stand-ins)
PH = {"IMG-01": ("2026/11/lisbon_office_meeting_with_castle_view", 6639),
      "IMG-02": ("2026/11/lisbon_panorama_with_castle_and_tagus_river", 6641),
      "IMG-03": ("2026/11/lisbon_panorama_with_castle_and_tagus_river", 6641)}   # the promo tile's foot (same stand-in)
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

# ================================================================ 1 HERO
sec("hero", f'''{azulejo("mltAz1", "mlt-azul--hero")}<div class="{x}-wrap {x}-hero__grid">
<div class="{x}-hero__copy">
<p class="{x}-pill">Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <span>in {COUNTRY}</span></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__intro">Choose from a growing library of {N} practical lunch &amp; learn topics, 60 to 90 minutes each, designed to inform, inspire and give teams useful ideas they can apply at work.</p>
<form class="{x}-hsearch" role="search"><label class="{x}-sr" for="{x}-hq">Search all {N} lunch talks</label>{ic("search", 20, x + "-hsearch__ic")}<input id="{x}-hq" type="search" placeholder="Search topics, keywords or categories…" autocomplete="off"><button type="submit" aria-label="Search the topics">{ic("search", 22)}</button></form>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a>{kb.ext(CONTACT, "Request a Proposal", f"{x}-btn {x}-btn--line")}</div>
</div>
{pic("IMG-01", x + "-hero__img", "50% 40%", hero=True, sizes="(max-width:1240px) 50vw, 620px")}
</div>''')

# ================================================================ 2 AREA STRIP
tiles = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" '
                f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics">{art(a["icon"], a["tone"], 40)}<span>{e(a["chip"])}</span></button></li>'
                for a in AREAS)
sec("areas", f'<div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2><ul class="{x}-strip">{tiles}</ul></div>')

# ================================================================ 3 THE LIBRARY
def acard(a):
    n = len(a["talks"])
    lis = "".join(f'<li{" class=" + chr(34) + x + "-more" + chr(34) if i >= 6 else ""} data-s="{ea(t["name"].lower().replace(chr(8217), chr(39)))} {ea(a["chip"].lower())}">'
                  f'{kb.ext(t["url"], e(t["name"]))}</li>' for i, t in enumerate(a["talks"]))
    if n > 6:
        foot = (f'<button type="button" class="{x}-acard__more" aria-expanded="false" data-n="{n}">'
                f'<span>View all {n} topics</span>{ic("arrow", 16)}</button>')
    else:
        foot = kb.ext(CONTACT, f'<span>Suggest another topic</span>{ic("arrow", 16)}', f"{x}-acard__more")
    return (f'<article class="{x}-acard" id="{x}-{a["key"]}" data-area="{a["key"]}" style="--tone:{a["tone"]}">'
            f'<header class="{x}-acard__h"><span class="{x}-acard__ic">{art(a["icon"], a["tone"], 42)}</span>'
            f'<h3>{e(a["name"])}</h3><span class="{x}-count">{n} Topics</span></header>'
            f'<ol class="{x}-list">{lis}</ol>{foot}</article>')

opts = "".join(f'<option value="{a["key"]}">{e(a["name"])} ({len(a["talks"])})</option>' for a in AREAS)
promo = (f'<aside class="{x}-promo">{ic("star", 34, x + "-promo__star")}<p class="{x}-promo__h">{NPLUS} Topics.<br>Countless Learning Possibilities.</p>'
         f'<p class="{x}-promo__p">Short sessions. Practical ideas. Flexible delivery.</p>{pic("IMG-03", x + "-promo__img", "50% 55%", sizes="(max-width:1240px) 66vw, 800px")}</aside>')
sec("topics", f'''<div class="{x}-wrap">
<div class="{x}-libhead"><div><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics ({N})</h2>
<p class="{x}-lead">Browse topics by capability, business challenge or workplace need.</p></div>
<div class="{x}-tools"><form class="{x}-lsearch" role="search"><label class="{x}-sr" for="{x}-q">Search within the {N} topics</label>{ic("search", 18)}<input id="{x}-q" type="search" placeholder="Search within topics…" autocomplete="off"></form>
<label class="{x}-filter">{ic("filter", 18)}<span class="{x}-sr">Filter by area</span><select id="{x}-filter"><option value="all">All areas</option>{opts}</select>{ic("chev", 16, x + "-filter__chev")}</label></div></div>
<p class="{x}-status" hidden><span></span> <button type="button" class="{x}-reset">Show all {K} areas</button></p>
<div class="{x}-lib">{"".join(acard(a) for a in AREAS)}{promo}</div>
<p class="{x}-empty" hidden>No topic matches your search. <button type="button" class="{x}-reset">Show all {N} topics</button></p>
</div>''')

# ================================================================ 4 HELP CARDS
HELP = [("people", "#E8A21A", "Can’t find the right topic?", "Let us help you discover a topic that fits your team’s goals and needs."),
        ("gears", "#14A3A0", "Need a customised topic?", "We can tailor content, examples and activities to your industry and context."),
        ("calendar", "#E8571E", "Ready to bring learning to your team?", "Get expert support to plan and deliver a meaningful lunch &amp; learn session.")]
hc = "".join(f'<div class="{x}-hcard" style="--tone:{t}">{art(i, t, 60, x + "-hcard__ic")}<h3>{h}</h3><p>{p}</p></div>' for i, t, h, p in HELP)
sec("help", f'''<div class="{x}-wrap"><div class="{x}-band">{azulejo("mltAz2", "mlt-azul--band")}<h2 class="{x}-sr">How we can help</h2>
<div class="{x}-help__grid">{hc}</div>
<div class="{x}-center">{kb.ext(CUSTOM, "Explore Customised Corporate Training " + ic("arrow", 18), f"{x}-btn {x}-btn--fill")}</div></div></div>''')

# ================================================================ 5 FACTS STRIP (published figures only: section-map.md)
FACTS = [("book", "#1D4ED8", NPLUS, "Engaging Topics"), ("clock", "#E8571E", "60–90 mins", "Short &amp; Convenient"),
         ("monitor", "#1D7FD8", None, "Onsite /<br>Online /<br>Blended"), ("cap", "#053769", None, "Presented by<br>Industry Experts"),
         ("target", "#22A15A", None, "Practical &amp;<br>Relevant"), ("bank", "#7C4DDB", "500+", "Organisations Trained"),
         ("map-pin", "#14A3A0", "10+", f"Locations across {COUNTRY}")]
fl = "".join(f'<li class="{x}-fact" style="--tone:{t}"><span class="{x}-fact__ic">{art(i, t, 44)}</span>'
             + (f'<b class="{x}-fact__big">{big}</b><span class="{x}-fact__lb">{lb}</span>' if big else f'<b class="{x}-fact__ph">{lb}</b>')
             + "</li>" for i, t, big, lb in FACTS)
sec("facts", f'<div class="{x}-wrap"><div class="{x}-fstrip"><h2 class="{x}-sr">Lunch talks at a glance</h2><ul class="{x}-flist">{fl}</ul></div></div>')

# ================================================================ GET IN TOUCH (no form: the Contact page, new tab)
BADGES = [("bolt", "#E8A21A", "Fast Response"), ("shield", "#1D4ED8", "No Obligation"), ("sliders", "#22A15A", "Tailored Solutions")]
ASK = [("list", "The topic or area you have in mind"), ("users", "Your team size and a preferred date"),
       ("pin", f"Onsite in {COUNTRY}, online or blended")]
bd = "".join(f'<li style="--tone:{t}">{ic(i, 26)}<b>{l}</b></li>' for i, t, l in BADGES)
ask = "".join(f'<li>{ic(i, 20)}<span>{l}</span></li>' for i, l in ASK)
sec("enquire", f'''<div class="{x}-wrap {x}-enq__grid">
<div class="{x}-enq__main"><h2 class="{x}-h2 {x}-h2--xl">Get in Touch</h2><ul class="{x}-badges">{bd}</ul>
<div class="{x}-ecard"><h3>Plan your lunch &amp; learn with us</h3>
<p>Send us a short enquiry from our Contact page and we will recommend topics, a format and a date that suit your team. Tell us:</p>
<ul class="{x}-ask">{ask}</ul>
{kb.ext(CONTACT, "Send an Enquiry " + ic("arrow", 18), f"{x}-btn {x}-btn--fill {x}-btn--wide")}
<p class="{x}-note">We reply within 1 working day. The Contact page opens in a new tab.</p></div></div>
<aside class="{x}-hpanel">{azulejo("mltAz3", "mlt-azul--enq")}<h3>We’re Here to Help</h3>
<p>Have a question, need a recommendation or want to discuss a customised lunch &amp; learn for your team? Reach out to us — our team is happy to assist.</p>
<ul class="{x}-contact"><li style="--tone:#E8571E">{ic("phone", 22)}<a href="tel:+6567146663">{PHONE}</a></li>
<li style="--tone:#1D4ED8">{ic("mail", 22)}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>
<li style="--tone:#14A3A0">{ic("globe", 22)}{kb.ext(SITE + "/", DOMAIN_TEXT)}</li></ul>
<div class="{x}-brand">{BARS}<div class="{x}-mark"><span class="{x}-mark__logo"><img src="{LOGO}" alt="" width="48" height="48" loading="lazy" decoding="async"><span><b>Knowles</b>Training Institute</span></span>
<em>Empowering Potential.<br>Elevating Performance.</em></div></div>
{pic("IMG-02", x + "-hpanel__img", "50% 60%", sizes="(max-width:1240px) 45vw, 560px")}</aside>
</div>''')

# ---------------------------------------------------------------- CSS (colours from DESIGN.md → VARS, via the wrapper)
OWN = r"""
.mlt-page{background:var(--bg);color:var(--ink);--n:var(--deep);--hf2:'Roboto Slab',Georgia,serif}
.mlt-page [hidden]{display:none!important}
.mlt-page .mlt-sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:0;padding:0}
.mlt-page .mlt-section{padding:48px 0;overflow:hidden}
.mlt-page .mlt-wrap{max-width:1240px;position:relative;z-index:1}
.mlt-page h1,.mlt-page h2,.mlt-page h3{font-family:var(--hf2)!important;color:var(--deep);font-weight:800;letter-spacing:-.01em}
.mlt-page a{transition:color .2s}
.mlt-page .mlt-eyebrow{color:var(--blue);font-weight:700;letter-spacing:.08em;font-size:14px;margin:0 0 6px}
.mlt-page .mlt-h2{font-size:clamp(28px,3.4cqi,42px)!important;line-height:1.12;margin:0 0 6px}
.mlt-page .mlt-lead{color:var(--muted);font-size:17px;margin:0}
.mlt-page .mlt-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:12px 26px;border-radius:10px;font-weight:700;font-size:17px;line-height:1.2;transition:background .25s,color .25s,transform .25s,box-shadow .25s;cursor:pointer}
.mlt-page .mlt-btn--fill{background:var(--navy);color:#fff!important;box-shadow:0 10px 22px -12px rgba(5,55,105,.7)}
.mlt-page .mlt-btn--fill:hover{background:var(--deep);transform:translateY(-2px)}
.mlt-page .mlt-btn--line{background:#fff;color:var(--navy)!important;border:2px solid var(--navy)}
.mlt-page .mlt-btn--line:hover{background:var(--band);transform:translateY(-2px)}
.mlt-page .mlt-btn svg{flex:none}
.mlt-page .mlt-azul{position:absolute;width:220px;height:220px;pointer-events:none;z-index:0}
/* hero */
.mlt-page .mlt-hero{background:linear-gradient(180deg,#fff 0%,var(--bg) 55%,var(--band) 100%);padding-top:40px}
.mlt-page .mlt-azul--hero{top:-70px;left:calc(50% + 10px);opacity:.5;-webkit-mask-image:radial-gradient(closest-side,#000 35%,transparent 100%);mask-image:radial-gradient(closest-side,#000 35%,transparent 100%)}
.mlt-page .mlt-hero__grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:center}
.mlt-page .mlt-pill{display:inline-block;background:var(--sky);color:var(--deep);font-weight:600;font-size:15px;padding:6px 16px;border-radius:999px;margin:0 0 16px}
.mlt-page .mlt-h1{font-size:clamp(34px,4.6cqi,58px)!important;line-height:1.06;margin:0 0 12px}
.mlt-page .mlt-h1 span{display:block}
.mlt-page .mlt-tag{font-family:var(--hf2);font-weight:800;color:var(--gold);font-size:clamp(20px,2.2cqi,27px);margin:0 0 12px;line-height:1.2}
.mlt-page .mlt-hero__intro{font-size:17px;max-width:560px;margin:0 0 20px}
.mlt-page .mlt-hsearch{display:flex;align-items:center;gap:10px;max-width:560px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:6px 6px 6px 16px;box-shadow:0 10px 26px -16px rgba(10,30,60,.35);margin:0 0 20px}
.mlt-page .mlt-hsearch__ic{color:var(--muted);flex:none}
.mlt-page .mlt-hsearch input,.mlt-page .mlt-lsearch input{flex:1;min-width:0;border:0!important;outline:0;background:transparent!important;font:500 16px/1.4 var(--bf);color:var(--ink);padding:10px 0!important;box-shadow:none!important;height:auto}
.mlt-page .mlt-hsearch button{flex:none;width:52px;height:44px;border:0;border-radius:10px;background:var(--orange);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;transition:background .25s;padding:0}
.mlt-page .mlt-hsearch button:hover{background:#C24E12}
.mlt-page .mlt-hsearch:focus-within,.mlt-page .mlt-lsearch:focus-within{border-color:var(--blue);box-shadow:0 0 0 3px color-mix(in srgb,var(--blue) 18%,transparent)}
.mlt-page .mlt-btns{display:flex;gap:14px;flex-wrap:wrap}
.mlt-page .mlt-hero__img{aspect-ratio:5/3.6;border-radius:28px 28px 28px 150px;overflow:hidden;box-shadow:0 24px 50px -30px rgba(10,30,60,.55);position:relative;z-index:1}
/* area strip */
.mlt-page .mlt-areas{background:var(--band2);padding:28px 0}
.mlt-page .mlt-strip{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:14px}
.mlt-page .mlt-atile{width:100%;height:100%;min-height:104px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;padding:14px 8px;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 2px 6px rgba(10,30,60,.06);font:700 15px/1.2 var(--bf);color:var(--deep);cursor:pointer;text-align:center;transition:transform .25s ease,box-shadow .25s ease,border-color .25s}
.mlt-page .mlt-atile:hover,.mlt-page .mlt-atile:focus-visible{transform:translateY(-3px);border-color:color-mix(in srgb,var(--tone) 55%,#fff);box-shadow:0 14px 26px -14px color-mix(in srgb,var(--tone) 70%,transparent);outline:0}
/* library */
.mlt-page .mlt-libhead{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex-wrap:wrap;margin:0 0 24px}
.mlt-page .mlt-tools{display:flex;gap:12px;flex:0 1 460px;min-width:0}
.mlt-page .mlt-lsearch{flex:1;min-width:0;display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:2px 14px;color:var(--muted)}
.mlt-page .mlt-filter{position:relative;display:flex;align-items:center;flex:none;background:#fff;border:1px solid var(--line);border-radius:10px;color:var(--deep);cursor:pointer}
.mlt-page .mlt-filter>svg:first-child{position:absolute;left:12px;pointer-events:none}
.mlt-page .mlt-filter__chev{position:absolute;right:10px;pointer-events:none}
.mlt-page .mlt-filter select{appearance:none;-webkit-appearance:none;border:0!important;background:transparent!important;font:700 15px/1.2 var(--bf);color:var(--deep);padding:13px 34px 13px 38px!important;height:auto;max-width:230px;cursor:pointer;box-shadow:none!important;outline:0}
.mlt-page .mlt-filter:focus-within{border-color:var(--blue)}
.mlt-page .mlt-status{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin:-8px 0 18px;font-weight:600;color:var(--deep)}
.mlt-page .mlt-reset{border:0;background:none;padding:0;font:700 15px/1.4 var(--bf);color:var(--blue);text-decoration:underline;cursor:pointer}
.mlt-page .mlt-lib{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:stretch}
.mlt-page .mlt-lib.is-start{align-items:start}
.mlt-page .mlt-acard{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px 22px 16px;box-shadow:0 2px 8px rgba(10,30,60,.06);transition:transform .25s ease,box-shadow .25s ease}
.mlt-page .mlt-acard:hover{transform:translateY(-3px);box-shadow:0 16px 30px -16px color-mix(in srgb,var(--tone) 65%,transparent)}
.mlt-page .mlt-acard__h{display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:start;margin:0 0 14px}
.mlt-page .mlt-acard__ic svg{display:block}
.mlt-page .mlt-acard h3{font-size:19px!important;line-height:1.2;min-height:2.4em;display:flex;align-items:center;margin:0}
.mlt-page .mlt-count{background:var(--cream);color:#6B4A00;font-weight:700;font-size:13px;white-space:nowrap;padding:4px 10px;border-radius:999px;margin-top:4px}
.mlt-page .mlt-list{counter-reset:t;margin:0 0 14px}
.mlt-page .mlt-list li{counter-increment:t;position:relative;padding:3px 0 3px 32px;font-size:15px;line-height:1.4}
.mlt-page .mlt-list li::before{content:counter(t);position:absolute;left:0;top:4px;width:21px;height:21px;border-radius:50%;background:var(--orange);color:#fff;font:700 11.5px/21px var(--bf);text-align:center}
.mlt-page .mlt-list a{color:var(--ink)}
.mlt-page .mlt-list a:hover{color:var(--blue);text-decoration:underline}
.mlt-page .mlt-lib:not(.is-filtered) .mlt-acard:not(.is-open) .mlt-list li.mlt-more{display:none}
.mlt-page .mlt-acard__more{margin-top:auto;align-self:stretch;display:flex;align-items:center;gap:8px;border:0;border-top:1px solid var(--line);background:none;padding:12px 0 2px;font:700 15px/1.3 var(--bf);color:var(--blue)!important;cursor:pointer;text-align:left}
.mlt-page .mlt-acard__more svg{transition:transform .25s}
.mlt-page .mlt-acard__more:hover svg{transform:translateX(4px)}
.mlt-page .mlt-acard.is-open .mlt-acard__more svg{transform:rotate(-90deg)}
.mlt-page .mlt-lib.is-filtered .mlt-acard__more{display:none}
.mlt-page .mlt-promo{grid-column:span 2;position:relative;overflow:hidden;border-radius:16px;background:linear-gradient(135deg,var(--deep) 0%,var(--navy) 45%,var(--blue) 100%);color:#fff;text-align:center;padding:30px 28px 0;display:flex;flex-direction:column;align-items:center;min-height:240px}
.mlt-page .mlt-promo__star{color:#F5B82E;fill:#F5B82E;margin:0 0 8px}
.mlt-page .mlt-promo__h{font-family:var(--hf2);font-weight:800;font-size:clamp(24px,2.6cqi,32px);line-height:1.15;color:#fff;margin:0 0 8px;text-shadow:0 2px 10px rgba(0,0,0,.25)}
.mlt-page .mlt-promo__p{font-size:17px;color:#E6F0FA;margin:0 0 18px}
.mlt-page .mlt-promo__img{margin:auto -28px 0;width:calc(100% + 56px);aspect-ratio:5.2/1;border-radius:0}
.mlt-page .mlt-empty{margin:18px 0 0;padding:18px 20px;background:#fff;border:1px dashed var(--line);border-radius:12px;font-weight:600}
/* help cards */
.mlt-page .mlt-help{padding-bottom:24px}
.mlt-page .mlt-band{position:relative;overflow:hidden;background:linear-gradient(180deg,var(--band) 0%,var(--band2) 100%);border-radius:24px;padding:36px 32px}
.mlt-page .mlt-azul--band{top:-60px;right:-50px;opacity:.6;-webkit-mask-image:radial-gradient(circle at 75% 25%,#000 30%,transparent 72%);mask-image:radial-gradient(circle at 75% 25%,#000 30%,transparent 72%)}
.mlt-page .mlt-help__grid{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.mlt-page .mlt-hcard{display:grid;grid-template-columns:60px 1fr;column-gap:16px;row-gap:12px;align-items:center;background:#fff;border-radius:16px;padding:24px;box-shadow:0 6px 18px -10px rgba(10,30,60,.25);transition:transform .25s ease,box-shadow .25s ease}
.mlt-page .mlt-hcard:hover{transform:translateY(-3px);box-shadow:0 16px 30px -16px color-mix(in srgb,var(--tone) 65%,transparent)}
.mlt-page .mlt-hcard h3{font-size:22px!important;line-height:1.18;min-height:2.36em;display:flex;align-items:center}
.mlt-page .mlt-hcard p{grid-column:1/-1;margin:0;font-size:16px;color:var(--ink)}
.mlt-page .mlt-center{position:relative;z-index:1;text-align:center;margin-top:26px}
/* facts */
.mlt-page .mlt-facts{padding-top:24px}
.mlt-page .mlt-fstrip{background:linear-gradient(180deg,var(--band) 0%,var(--band2) 100%);border-radius:24px;padding:26px 20px}
.mlt-page .mlt-flist{display:grid;grid-template-columns:repeat(7,minmax(0,1fr))}
.mlt-page .mlt-fact{display:flex;flex-direction:column;align-items:center;text-align:center;padding:4px 10px;border-left:1px solid #C9DCE8}
.mlt-page .mlt-fact:first-child{border-left:0}
.mlt-page .mlt-fact__ic{width:82px;height:82px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 14px -8px rgba(10,30,60,.3);margin:0 0 12px}
.mlt-page .mlt-fact__big{font-family:var(--hf2);font-weight:800;font-size:clamp(24px,2.5cqi,32px);line-height:1.1;color:var(--deep);white-space:nowrap}
.mlt-page .mlt-fact__lb{font-size:15px;line-height:1.3;color:var(--ink);margin-top:4px}
.mlt-page .mlt-fact__ph{font-family:var(--hf2);font-weight:800;font-size:18px;line-height:1.25;color:var(--deep)}
/* get in touch */
.mlt-page .mlt-enquire{background:linear-gradient(180deg,var(--bg) 0%,#fff 100%)}
.mlt-page .mlt-hpanel>:not(.mlt-azul){position:relative;z-index:1}
.mlt-page .mlt-azul--enq{width:190px;height:190px;top:-50px;right:-50px;opacity:.6;-webkit-mask-image:radial-gradient(circle at 80% 20%,#000 28%,transparent 70%);mask-image:radial-gradient(circle at 80% 20%,#000 28%,transparent 70%)}
.mlt-page .mlt-enq__grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:stretch}
.mlt-page .mlt-enq__main{display:flex;flex-direction:column}
.mlt-page .mlt-h2--xl{font-size:clamp(36px,4.4cqi,56px)!important;margin:0 0 18px}
.mlt-page .mlt-badges{display:flex;flex-wrap:wrap;margin:0 0 22px}
.mlt-page .mlt-badges li{display:flex;align-items:center;gap:10px;padding:4px 18px;border-left:1px solid var(--line);color:var(--tone)}
.mlt-page .mlt-badges li:first-child{border-left:0;padding-left:0}
.mlt-page .mlt-badges b{color:var(--deep);font-size:16px;line-height:1.2}
.mlt-page .mlt-ecard{flex:1;display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:16px;padding:28px;box-shadow:0 10px 26px -18px rgba(10,30,60,.35)}
.mlt-page .mlt-ecard h3{font-size:24px!important;margin:0 0 10px}
.mlt-page .mlt-ecard>p{margin:0 0 14px}
.mlt-page .mlt-ask{margin:0 0 22px}
.mlt-page .mlt-ask li{display:flex;align-items:center;gap:14px;padding:12px 14px;border:1px solid var(--line);border-radius:10px;margin:0 0 10px;color:var(--muted)}
.mlt-page .mlt-ask li span{color:var(--ink);font-weight:500}
.mlt-page .mlt-btn--wide{display:flex;width:100%;margin-top:auto}
.mlt-page .mlt-note{font-size:14px;color:var(--muted);text-align:center;margin:12px 0 0}
.mlt-page .mlt-hpanel{position:relative;overflow:hidden;display:flex;flex-direction:column;background:linear-gradient(180deg,var(--band) 0%,#F3F9FE 100%);border:1px solid var(--line);border-radius:24px;padding:32px 32px 0}
.mlt-page .mlt-hpanel h3{font-size:clamp(28px,3cqi,38px)!important;margin:0 0 12px;max-width:78%}
.mlt-page .mlt-hpanel>p{font-size:17px;margin:0 0 16px;max-width:520px}
.mlt-page .mlt-contact li{display:flex;align-items:center;gap:14px;margin:0 0 10px;color:var(--tone)}
.mlt-page .mlt-contact a{font-weight:700;font-size:19px;color:var(--deep)!important;overflow-wrap:anywhere}
.mlt-page .mlt-contact a:hover{color:var(--blue)!important}
.mlt-page .mlt-brand{display:flex;align-items:center;gap:22px;border-top:1px solid #C9DCE8;margin-top:10px;padding:18px 0}
.mlt-page .mlt-bars{width:110px;height:auto;flex:none}
.mlt-page .mlt-mark{border-left:1px solid #C9DCE8;padding-left:22px}
.mlt-page .mlt-mark__logo{display:flex;align-items:center;gap:10px}
.mlt-page .mlt-mark__logo img{width:46px;height:46px;border-radius:50%;object-fit:cover}
.mlt-page .mlt-mark__logo span{display:flex;flex-direction:column;font-weight:600;color:var(--deep);font-size:15px;line-height:1.2}
.mlt-page .mlt-mark__logo b{font-family:var(--hf2);font-size:26px;font-weight:800;line-height:1}
.mlt-page .mlt-mark em{display:block;margin-top:8px;color:var(--navy2);font-size:16px;line-height:1.35}
.mlt-page .mlt-hpanel__img{margin:auto -32px 0;width:calc(100% + 64px);aspect-ratio:3.6/1;border-radius:0}
/* tablets */
@container (max-width:1100px){
 .mlt-page .mlt-strip{grid-template-columns:repeat(4,minmax(0,1fr))}
 .mlt-page .mlt-flist{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:22px}
 .mlt-page .mlt-fact:nth-child(5){border-left:0}
 .mlt-page .mlt-help__grid{grid-template-columns:1fr}
 .mlt-page .mlt-hcard h3{min-height:0}
}
@container (max-width:960px){
 .mlt-page .mlt-lib{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-tools{flex-basis:100%}
 .mlt-page .mlt-enq__grid{grid-template-columns:1fr}
}
@container (max-width:900px){.mlt-page .mlt-hero__grid{gap:28px}}
/* phones (photos hidden ≤767px: D11) */
@container (max-width:767px){
 .mlt-page .mlt-section{padding:36px 0}
 .mlt-page .mlt-areas{padding:22px 0}
 .mlt-page .mlt-hero__grid{grid-template-columns:1fr}
 .mlt-page .mlt-hero__img,.mlt-page .mlt-promo__img,.mlt-page .mlt-hpanel__img{display:none}
 .mlt-page .mlt-azul--hero{left:auto;right:-70px;top:-50px}
 .mlt-page .mlt-strip{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
 .mlt-page .mlt-atile{min-height:88px}
 .mlt-page .mlt-lib{grid-template-columns:1fr}
 .mlt-page .mlt-promo{grid-column:auto;padding-bottom:28px;min-height:0}
 .mlt-page .mlt-band{padding:26px 18px}
 .mlt-page .mlt-flist{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-fact{border-left:0}
 .mlt-page .mlt-fact:nth-child(even){border-left:1px solid #C9DCE8}
 .mlt-page .mlt-fact:last-child{grid-column:1/-1;border-left:0}
 .mlt-page .mlt-hpanel{padding:26px 22px 22px}
 .mlt-page .mlt-ecard{padding:22px 18px}
 .mlt-page .mlt-badges li{padding:4px 12px}
 .mlt-page .mlt-btns .mlt-btn{flex:1 1 220px}
}
@container (max-width:420px){
 .mlt-page .mlt-tools{flex-wrap:wrap}
 .mlt-page .mlt-filter{flex:1 1 100%}
 .mlt-page .mlt-filter select{max-width:none;width:100%}
 .mlt-page .mlt-acard{padding:18px 16px 14px}
 .mlt-page .mlt-brand{flex-direction:column;align-items:flex-start}
 .mlt-page .mlt-mark{border-left:0;padding-left:0}
 .mlt-page .mlt-badges{flex-direction:column;gap:8px}
 .mlt-page .mlt-badges li{border-left:0;padding:0}
 .mlt-page .mlt-fact__ic{width:70px;height:70px}
}
@media (prefers-reduced-motion:reduce){.mlt-page .mlt-acard,.mlt-page .mlt-hcard,.mlt-page .mlt-atile,.mlt-page .mlt-btn{transition:none}.mlt-page .mlt-acard:hover,.mlt-page .mlt-hcard:hover,.mlt-page .mlt-atile:hover,.mlt-page .mlt-btn:hover{transform:none}}
"""

JS = r"""<script>
(function(){
if(window.mltInit)return;window.mltInit=1;
var root=document.querySelector('.mlt-page');if(!root)return;
function go(t){var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.mlt-page a[href^="#mlt-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();go(t);});
/* the library: 16 area cards (first 6 talks, "View all" opens the rest in place) · search over every talk · area filter;
   a search (over all areas) or an area filter shows only the cards that match, each with all its matching talks, and hides the promo tile */
var lib=root.querySelector('.mlt-lib'),top=document.getElementById('mlt-topics'),q=document.getElementById('mlt-q'),sel=document.getElementById('mlt-filter'),
 hq=document.getElementById('mlt-hq'),cards=[].slice.call(lib.querySelectorAll('.mlt-acard')),promo=lib.querySelector('.mlt-promo'),
 empty=top.querySelector('.mlt-empty'),status=top.querySelector('.mlt-status');
function norm(s){return (s||'').toLowerCase().replace(/[’]/g,"'").replace(/&/g,'and').replace(/\s+/g,' ').trim();}
function apply(){var t=norm(q.value),area=sel.value,total=0,shown=0;
 cards.forEach(function(c){var inArea=area==='all'||c.getAttribute('data-area')===area,n=0;
  [].forEach.call(c.querySelectorAll('.mlt-list li'),function(li){var ok=inArea&&(!t||norm(li.getAttribute('data-s')).indexOf(t)!==-1);li.hidden=!ok;if(ok)n++;});
  c.hidden=!n;if(n){shown++;total+=n;}});
 var filtered=!!t||area!=='all';
 lib.classList.toggle('is-filtered',filtered);promo.hidden=filtered;empty.hidden=!filtered||total>0;
 status.hidden=!filtered||!total;
 if(filtered&&total)status.firstChild.textContent='Showing '+total+(total===1?' topic':' topics')+(shown>1?' in '+shown+' areas':'')+(t?' for “'+q.value.trim()+'”':'')+'.';
 lib.classList.toggle('is-start',filtered||!!lib.querySelector('.mlt-acard.is-open'));}
cards.forEach(function(c){var b=c.querySelector('button.mlt-acard__more');if(!b)return;var n=b.getAttribute('data-n'),s=b.querySelector('span');
 b.addEventListener('click',function(){var o=!c.classList.contains('is-open');c.classList.toggle('is-open',o);b.setAttribute('aria-expanded',o?'true':'false');
  s.textContent=o?'Show fewer':'View all '+n+' topics';lib.classList.toggle('is-start',!!lib.querySelector('.mlt-acard.is-open'));if(!o){var r=c.getBoundingClientRect();if(r.top<0)go(c);}});});
function srch(){if((q.value||'').trim())sel.value='all';apply();}   /* typing a search goes back to all areas */
q.addEventListener('input',srch);q.form.addEventListener('submit',function(e){e.preventDefault();srch();});
sel.addEventListener('change',function(){apply();});
[].forEach.call(top.querySelectorAll('.mlt-reset'),function(b){b.addEventListener('click',function(){q.value='';sel.value='all';apply();});});
[].forEach.call(root.querySelectorAll('.mlt-atile'),function(b){b.addEventListener('click',function(){q.value='';sel.value=b.getAttribute('data-area');apply();go(top);});});
hq.form.addEventListener('submit',function(e){e.preventDefault();q.value=hq.value;sel.value='all';apply();go(top);});
apply();
})();
</script>"""

CSS = ks.base_css(x, V, [], fonts=("Inter", "Roboto Slab")) + OWN
FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Roboto+Slab:wght@700;800&amp;display=swap">\n')
size = ks.write_page(OUT, x, CSS, SEC, JS, fonts_link=FONTS, attrs=' data-site-footer data-faq="0"')
page = open(OUT, encoding="utf-8").read()
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert "[forminator_form" not in page and "<!--kti:el:" not in page, "no form: one HTML widget"
assert not re.search(r"USD|\$\d|Nigeria|Seychelles|Mauritius|knowlesti\.sg/(?!\")|www\.knowlesti", body), "a price, another domain or knowlesti.sg site link"
assert body.count('href="' + CONTACT + '"') >= 3 and "/contact/" not in body
print(f"{OUT}: {size} bytes · {N} talks in {K} areas · {len(SEC)} sections ({', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', page))})")
