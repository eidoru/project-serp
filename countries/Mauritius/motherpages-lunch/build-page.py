#!/usr/bin/env python3
"""Mauritius · Lunch mother page ("Lunch & Learn Talks in Mauritius") · Stage 2 builder.

Built from the page's OWN mock-ups (user, 2026-12-08): templates/template-1.png, template-2.png (slices in
templates/sections/) give the structure and the look; the checklist is
products/motherpages-lunch/rules/lunch-mother-checklist.md. No kti_mother, no leadership page.
  * words: section-map.md (approved 2026-12-08, the defaults) · talks: talk-catalogue.md (the build's only source)
  * look: DESIGN.md → Build values (VARS, AREA, PILL) · site facts: ../DOMAIN.md
  * base CSS from shared/tools/kti_starter.py; icons SVG Style D from shared/tools/kti_cardart.py (shared/icons/);
    the library script's search and "View all" in place from the first mock-up lunch builder (the technique, never its look)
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
    AREAS.append(dict(key=f"a{len(AREAS) + 1}", k=k, name=m.group(1), card=CARD_NAME.get(k, m.group(1)), chip=km.group(2), tone=AREA_TONE[k],
                      pill=PILL[len(AREAS) % len(PILL)], icon=ICON[k], talks=talks))
N, K = sum(len(a["talks"]) for a in AREAS), len(AREAS)
NPLUS = f"{N // 10 * 10}+"
assert (N, K) == (232, 16), (N, K)
assert len({t["url"] for a in AREAS for t in a["talks"]}) == N, "a talk twice"

e = lambda s: _h.escape(s, quote=False)
ea = lambda s: _h.escape(s, quote=True)

# ---------------------------------------------------------------- icons
def art(name, tone, size=44, cls="", white=False):
    """A library icon (SVG Style D). white=False: drawn in the tone (a lighter tint second); white=True: a white glyph
    for a solid tile of that tone (design rule U35)."""
    g, g2, d = (("#FFFFFF", ca.mix(tone, "#FFFFFF", .55), tone) if white else (tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF"))
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, d)}</svg>')

LINE = {
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chev": '<path d="M6 9l6 6 6-6"/>',
    "filter": '<path d="M4 5h16l-6 7.5V19l-4 1.5v-8z"/>',
    "phone": '<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a1.5 1.5 0 0 1-1.6 1.5A16 16 0 0 1 3.5 5.6 1.5 1.5 0 0 1 5 4z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
}
def ic(name, size=20, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{LINE[name]}</svg>')

BOLT = ('<svg viewBox="0 0 100 100" width="40" height="40" aria-hidden="true" focusable="false">'
        '<path d="M58 6L18 56h26l-8 38 46-54H54z" fill="#FCB441"/><path d="M58 6L18 56h26" fill="none" stroke="#E39A1C" stroke-width="3" stroke-linejoin="round" opacity=".6"/></svg>')
STAR = ('<svg class="mlt-promo__star" viewBox="0 0 100 100" width="84" height="84" aria-hidden="true" focusable="false">'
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

# ================================================================ 1 HERO
sec("hero", f'''<div class="{x}-wrap {x}-hero__grid">
<div class="{x}-hero__copy">
<p class="{x}-pill">Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <span>in {COUNTRY}</span></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__intro">Choose from a library of {N} practical lunch &amp; learn topics, 30 to 120 minutes each, that inform, inspire and give your team ideas they can use straight away.</p>
<form class="{x}-hsearch" role="search"><label class="{x}-sr" for="{x}-hq">Search all {N} lunch talks</label>{ic("search", 20, x + "-hsearch__ic")}<input id="{x}-hq" type="search" placeholder="Search topics, keywords or categories…" autocomplete="off"><button type="submit" aria-label="Search the topics">{ic("search", 22)}</button></form>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a><a class="{x}-btn {x}-btn--line" href="#{x}-enquire">Request a Proposal</a></div>
</div></div>
{pic("IMG-01", x + "-hero__img", "60% 40%", hero=True, sizes="(max-width:767px) 1px, 50vw")}''')

# ================================================================ 2 AREA STRIP
tiles = "".join(f'<li><button type="button" class="{x}-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" '
                f'aria-label="{ea(a["name"])}: {len(a["talks"])} topics">{art(a["icon"], a["tone"], 40)}<span>{e(a["chip"])}</span></button></li>'
                for a in AREAS)
sec("areas", f'<div class="{x}-wrap"><div class="{x}-panel {x}-strip__panel"><h2 class="{x}-sr">Lunch talk areas</h2><ul class="{x}-strip">{tiles}</ul></div></div>')

# ================================================================ 3 THE LIBRARY
def acard(a):
    n = len(a["talks"])
    lis = "".join(f'<li{" class=" + chr(34) + x + "-more" + chr(34) if i >= 6 else ""} data-s="{ea(t["name"].lower().replace(chr(8217), chr(39)))} {ea(a["chip"].lower())}">'
                  f'{kb.ext(t["url"], e(t["name"]))}</li>' for i, t in enumerate(a["talks"]))
    if n > 6:
        foot = (f'<button type="button" class="{x}-acard__more" aria-expanded="false" data-n="{n}">'
                f'<span>View all {n} topics</span>{ic("arrow", 16)}</button>')
    else:
        foot = f'<a class="{x}-acard__more" href="#{x}-enquire"><span>Suggest another topic</span>{ic("arrow", 16)}</a>'
    return (f'<article class="{x}-acard" id="{x}-{a["key"]}" data-area="{a["key"]}" style="--tone:{a["tone"]};--pill:{a["pill"]}">'
            f'<header class="{x}-acard__h"><span class="{x}-acard__ic">{art(a["icon"], a["tone"], 38)}</span>'
            f'<h3>{e(a["card"])}</h3><span class="{x}-count" aria-label="{n} topics">{n}</span></header>'
            f'<ol class="{x}-list">{lis}</ol>{foot}</article>')

opts = "".join(f'<option value="{a["key"]}">{e(a["name"])} ({len(a["talks"])})</option>' for a in AREAS)
promo = (f'<aside class="{x}-promo">{STAR}<div class="{x}-promo__txt"><p class="{x}-promo__h">{NPLUS} Topics.<br>Countless Learning Possibilities.</p>'
         f'<p class="{x}-promo__p">Short sessions. Practical ideas. Flexible delivery.</p></div>{WAVE}</aside>')
sec("topics", f'''<div class="{x}-wrap">
<div class="{x}-libhead"><div><p class="{x}-eyebrow">Explore the library</p><h2 class="{x}-h2">All Lunch &amp; Learn Topics ({N})</h2>
<p class="{x}-lead">Browse topics by capability, business challenge or workplace need.</p></div>
<div class="{x}-tools"><form class="{x}-lsearch" role="search"><label class="{x}-sr" for="{x}-q">Search within the {N} topics</label>{ic("search", 18)}<input id="{x}-q" type="search" placeholder="Search within topics…" autocomplete="off"></form>
<label class="{x}-filter">{ic("filter", 18)}<span class="{x}-sr">Filter topics by area</span><select id="{x}-filter"><option value="all">Filter Topics</option>{opts}</select>{ic("chev", 16, x + "-filter__chev")}</label></div></div>
<p class="{x}-status" hidden><span></span> <button type="button" class="{x}-reset">Show all {K} areas</button></p>
<div class="{x}-lib">{"".join(acard(a) for a in AREAS)}</div>
<p class="{x}-empty" hidden>No topic matches your search. <button type="button" class="{x}-reset">Show all {N} topics</button></p>
{promo}
</div>''')

# ================================================================ 4 HELP CARDS (cards 1 and 3 → Get in Touch)
HELP = [("magnifier", "#E0560A", "Can’t find the right topic?", "Tell us what you’re looking for, and we’ll recommend suitable options.", True),
        ("gears", "#7533F0", "Need a customised topic?", "We can tailor topics to your industry, team needs and business goals.", False),
        ("calendar", "#2FA84F", "Ready to bring learning to your team?", "Let’s plan a lunch &amp; learn session that delivers real value at work.", True)]
def hcard(i, t, h, p, link):
    tag, href = ("a", f' href="#{x}-enquire"') if link else ("div", "")
    return (f'<{tag} class="{x}-hcard"{href} style="--tone:{t}"><span class="{x}-hcard__ic">{art(i, t, 44)}</span>'
            f'<span class="{x}-hcard__t"><h3>{h}</h3><span class="{x}-hcard__p">{p}</span></span></{tag}>')
sec("help", f'''<div class="{x}-wrap"><div class="{x}-tray"><h2 class="{x}-sr">How we can help</h2>
<div class="{x}-help__grid">{"".join(hcard(*h) for h in HELP)}</div>
<div class="{x}-center">{kb.ext(CUSTOM, "Explore Customised Corporate Training " + ic("arrow", 20), f"{x}-btn {x}-btn--fill")}</div></div></div>''')

# ================================================================ 5 FACTS STRIP (published figures only: section-map.md)
FACTS = [("book", "#7533F0", NPLUS, "Engaging Topics"), ("clock", "#C98A06", "30–120 mins", "Short &amp; Convenient"),
         ("monitor", "#1D6FE0", None, "Onsite /<br>Virtual /<br>Blended"), ("people", "#23913F", None, "Presented by<br>Industry Experts"),
         ("target", "#E11D48", None, "Practical &amp;<br>Relevant"), ("bank", "#1554C9", "500+", "Organisations Trained"),
         ("map-pin", "#B5179E", "10+", f"Locations Across {COUNTRY}")]
fl = "".join(f'<li class="{x}-fact" style="--tone:{t}"><span class="{x}-fact__ic">{art(i, t, 34, white=True)}</span>'
             + (f'<b class="{x}-fact__big">{big}</b><span class="{x}-fact__lb">{lb}</span>' if big else f'<span class="{x}-fact__ph">{lb}</span>')
             + "</li>" for i, t, big, lb in FACTS)
sec("facts", f'<div class="{x}-wrap"><div class="{x}-panel {x}-fstrip"><h2 class="{x}-sr">Lunch talks at a glance</h2><ul class="{x}-flist">{fl}</ul></div></div>')

# ================================================================ GET IN TOUCH (the form: the shortcode widget)
BADGES = [(BOLT, "Fast Response", "We’ll get back to you promptly."),
          (art("handshake", "#E8A21A", 40), "No Obligation", "Explore options with no commitment."),
          (art("target", "#E0560A", 40), "Tailored Solutions", "Recommendations based on your team’s needs.")]
bd = "".join(f'<li>{i}<span><b>{h}</b>{p}</span></li>' for i, h, p in BADGES)
ENQ = f'''<section id="{x}-enquire" class="{x}-section {x}-enquire"><div class="{x}-wrap {x}-enq__grid">
<div class="{x}-ecard"><h2 class="{x}-h2 {x}-h2--xl">Get in Touch</h2><ul class="{x}-badges">{bd}</ul>
<div class="{x}-form">[forminator_form id="{FORM_ID}"]</div>
<p class="{x}-note">We reply within 1 working day. We use your details only to respond to this enquiry.</p></div>
<aside class="{x}-hpanel"><h3>We’re Here to Help</h3>
<p>Have a question about our lunch &amp; learn topics, formats or customisation options? Reach out and our team will be happy to help.</p>
<ul class="{x}-contact"><li>{ic("phone", 20)}<a href="tel:{TEL}">{PHONE}</a></li>
<li>{ic("mail", 20)}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>
<li>{ic("globe", 20)}{kb.ext(SITE + "/", DOMAIN_TEXT)}</li></ul>
{BARS}
<div class="{x}-brand"><span class="{x}-mark"><img src="{LOGO}" alt="" width="52" height="52" loading="lazy" decoding="async"><span><b>Knowles</b><b>Training</b><b>Institute</b></span></span>
<em>Empowering Potential.<br>Elevating Performance.</em></div>
{pic("IMG-02", x + "-hpanel__img", "50% 62%", sizes="(max-width:767px) 1px, 560px")}</aside>
</div></section>'''

# ---------------------------------------------------------------- CSS (colours from DESIGN.md → VARS, via the wrapper)
OWN = r"""
.mlt-page{background:var(--bg);color:var(--ink);--n:var(--deep)}
.mlt-page [hidden]{display:none!important}
.mlt-page .mlt-sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:0;padding:0}
.mlt-page .mlt-section{padding:48px 0}
.mlt-page .mlt-wrap{max-width:1240px;position:relative;z-index:1}
.mlt-page h1,.mlt-page h2,.mlt-page h3{color:var(--deep);font-weight:800;letter-spacing:-.02em}
.mlt-page a{transition:color .2s}
.mlt-page .mlt-panel{background:#fff;border:1px solid #E6EAF1;border-radius:18px;box-shadow:0 10px 30px -18px rgba(7,8,44,.28)}
.mlt-page .mlt-eyebrow{color:#0379A8;font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:13px;margin:0 0 6px}
.mlt-page .mlt-h2{font-size:clamp(28px,3.1cqi,40px)!important;line-height:1.12;margin:0 0 6px}
.mlt-page .mlt-lead{color:var(--muted);font-size:17px;margin:0}
.mlt-page .mlt-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:12px 26px;border-radius:8px;font-weight:700;font-size:17px;line-height:1.2;transition:background .25s,color .25s,transform .25s,box-shadow .25s;cursor:pointer}
.mlt-page .mlt-btn--fill{background:var(--navy);color:#fff!important;box-shadow:0 12px 24px -14px rgba(2,39,84,.8)}
.mlt-page .mlt-btn--fill:hover{background:var(--deep);transform:translateY(-2px)}
.mlt-page .mlt-btn--line{background:#fff;color:var(--navy)!important;border:2px solid var(--navy)}
.mlt-page .mlt-btn--line:hover{background:var(--aqua);transform:translateY(-2px)}
.mlt-page .mlt-btn svg{flex:none}
/* hero: copy left, the photo to the page's right edge with a slanted left edge */
.mlt-page .mlt-hero{position:relative;overflow:hidden;background:linear-gradient(180deg,#fff 0%,var(--bg) 100%);padding:40px 0 44px}
.mlt-page .mlt-hero__grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.mlt-page .mlt-hero__copy{padding-right:28px}
.mlt-page .mlt-pill{display:inline-block;background:var(--sky);color:var(--deep);font-weight:700;font-size:15px;padding:6px 18px;border-radius:999px;margin:0 0 16px}
.mlt-page .mlt-h1{font-size:clamp(34px,3.9cqi,54px)!important;line-height:1.04;margin:0 0 10px}
.mlt-page .mlt-h1 span{display:block}
.mlt-page .mlt-tag{font-family:var(--hf);font-weight:800;color:var(--orange);font-size:clamp(24px,2cqi,28px);letter-spacing:-.01em;margin:0 0 12px;line-height:1.2}
.mlt-page .mlt-hero__intro{font-size:17px;max-width:540px;margin:0 0 20px;color:var(--ink)}
.mlt-page .mlt-hsearch{display:flex;align-items:center;gap:10px;max-width:540px;background:#fff;border:1px solid #C9D2E0;border-radius:8px;padding:0 0 0 16px;overflow:hidden;box-shadow:0 8px 22px -16px rgba(7,8,44,.35);margin:0 0 22px}
.mlt-page .mlt-hsearch__ic{color:var(--navy);flex:none}
.mlt-page .mlt-hsearch input,.mlt-page .mlt-lsearch input{flex:1;min-width:0;border:0!important;outline:0;background:transparent!important;font:500 16px/1.4 var(--bf);color:var(--ink);padding:12px 0!important;box-shadow:none!important;height:auto;margin:0}
.mlt-page .mlt-hsearch button{flex:none;align-self:stretch;width:56px;min-height:48px;border:0;border-radius:0;background:var(--navy);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;transition:background .25s;padding:0}
.mlt-page .mlt-hsearch button:hover{background:var(--deep)}
.mlt-page .mlt-hsearch:focus-within,.mlt-page .mlt-lsearch:focus-within{border-color:var(--blue);box-shadow:0 0 0 3px color-mix(in srgb,var(--blue) 18%,transparent)}
.mlt-page .mlt-btns{display:flex;gap:14px;flex-wrap:wrap}
.mlt-page .mlt-hero__img{position:absolute;top:0;right:0;bottom:0;width:50%;margin:0;clip-path:polygon(16% 0,100% 0,100% 100%,0 100%);z-index:0}
/* area strip */
.mlt-page .mlt-areas{padding:8px 0 24px}
.mlt-page .mlt-strip__panel{padding:18px 20px}
.mlt-page .mlt-strip{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:4px}
.mlt-page .mlt-strip li{min-width:0}
.mlt-page .mlt-atile{width:100%;height:100%;min-height:96px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;padding:12px 6px;background:transparent;border:0;border-radius:12px;font:600 15px/1.2 var(--bf);color:var(--deep);cursor:pointer;text-align:center;transition:transform .25s ease,box-shadow .25s ease,background .25s}
.mlt-page .mlt-atile:hover,.mlt-page .mlt-atile:focus-visible{transform:translateY(-3px);background:color-mix(in srgb,var(--tone) 7%,#fff);box-shadow:0 14px 24px -16px color-mix(in srgb,var(--tone) 75%,transparent);outline:0}
/* library */
.mlt-page .mlt-topics{padding-top:24px}
.mlt-page .mlt-libhead{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex-wrap:wrap;margin:0 0 24px}
.mlt-page .mlt-tools{display:flex;gap:12px;flex:0 1 520px;min-width:0}
.mlt-page .mlt-lsearch{flex:1;min-width:0;display:flex;align-items:center;gap:10px;background:#fff;border:1px solid #C9D2E0;border-radius:8px;padding:0 14px;color:var(--muted)}
.mlt-page .mlt-filter{position:relative;display:flex;align-items:center;flex:none;background:#fff;border:2px solid var(--navy);border-radius:8px;color:var(--deep);cursor:pointer}
.mlt-page .mlt-filter>svg:first-child{position:absolute;left:12px;pointer-events:none;fill:var(--deep)}
.mlt-page .mlt-filter__chev{position:absolute;right:10px;pointer-events:none}
.mlt-page .mlt-filter select{appearance:none;-webkit-appearance:none;border:0!important;background:transparent!important;font:700 15px/1.2 var(--bf);color:var(--deep);padding:12px 34px 12px 38px!important;height:auto;max-width:200px;cursor:pointer;box-shadow:none!important;outline:0;margin:0}
.mlt-page .mlt-filter:focus-within{border-color:var(--blue)}
.mlt-page .mlt-status{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin:-8px 0 18px;font-weight:600;color:var(--deep)}
.mlt-page .mlt-reset{border:0;background:none;padding:0;font:700 15px/1.4 var(--bf);color:var(--blue);text-decoration:underline;cursor:pointer}
.mlt-page .mlt-lib{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;align-items:stretch}
.mlt-page .mlt-lib.is-start{align-items:start}
.mlt-page .mlt-acard{display:flex;flex-direction:column;background:#fff;border:1px solid #E6EAF1;border-radius:14px;padding:18px 18px 14px;box-shadow:0 6px 18px -12px rgba(7,8,44,.25);transition:transform .25s ease,box-shadow .25s ease}
.mlt-page .mlt-acard:hover{transform:translateY(-3px);box-shadow:0 16px 30px -16px color-mix(in srgb,var(--tone) 65%,transparent)}
.mlt-page .mlt-acard__h{display:grid;grid-template-columns:38px minmax(0,1fr) auto;gap:10px;align-items:start;margin:0 0 12px}
.mlt-page .mlt-acard__ic svg{display:block}
.mlt-page .mlt-acard h3{font-size:17px!important;line-height:1.22;min-height:2.44em;display:flex;align-items:center;margin:0;letter-spacing:-.01em}
.mlt-page .mlt-count{background:var(--pill);color:#fff;font-weight:700;font-size:13px;line-height:1;white-space:nowrap;padding:5px 9px;border-radius:7px;margin-top:2px;min-width:32px;text-align:center}
.mlt-page .mlt-list{counter-reset:t;margin:0 0 12px}
.mlt-page .mlt-list li{counter-increment:t;position:relative;padding:2px 0 2px 24px;font-size:14.5px;line-height:1.4}
.mlt-page .mlt-list li::before{content:counter(t) ".";position:absolute;left:0;top:2px;color:#C2410C;font-weight:700;font-size:14px}
.mlt-page .mlt-list a{color:var(--ink)}
.mlt-page .mlt-list a:hover{color:var(--blue);text-decoration:underline}
.mlt-page .mlt-acard:not(.is-open) .mlt-list li.mlt-more{display:none}
.mlt-page .mlt-acard__more{margin-top:auto;align-self:flex-start;display:inline-flex;align-items:center;gap:8px;border:0;background:none;padding:6px 0 2px;font:700 15px/1.3 var(--bf);color:var(--blue)!important;cursor:pointer;text-align:left}
.mlt-page .mlt-acard__more svg{transition:transform .25s}
.mlt-page .mlt-acard__more:hover svg{transform:translateX(4px)}
.mlt-page .mlt-acard.is-open .mlt-acard__more svg{transform:rotate(-90deg)}
.mlt-page .mlt-lib.is-filtered .mlt-acard__more{display:none}
.mlt-page .mlt-promo{position:relative;overflow:hidden;margin-top:22px;border-radius:16px;background:var(--deep);color:#fff;display:flex;align-items:center;gap:32px;padding:30px 40px;min-height:170px}
.mlt-page .mlt-promo__star{flex:none}
.mlt-page .mlt-promo__txt{position:relative;z-index:1;border-left:2px solid rgba(255,255,255,.75);padding-left:32px}
.mlt-page .mlt-promo__h{font-family:var(--hf);font-weight:800;font-size:clamp(26px,2.7cqi,36px);line-height:1.1;letter-spacing:-.02em;color:#fff;margin:0 0 8px}
.mlt-page .mlt-promo__p{font-size:17px;color:#DCE6F5;margin:0}
.mlt-page .mlt-wave{position:absolute;right:0;bottom:0;width:42%;height:62%;z-index:0}
.mlt-page .mlt-empty{margin:18px 0 0;padding:18px 20px;background:#fff;border:1px dashed var(--line);border-radius:12px;font-weight:600}
/* help cards */
.mlt-page .mlt-help{padding-bottom:24px}
.mlt-page .mlt-tray{background:var(--aqua);border:1px solid #D3EEF3;border-radius:24px;padding:28px 28px 30px}
.mlt-page .mlt-help__grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.mlt-page .mlt-hcard{display:flex;gap:18px;align-items:flex-start;background:#fff;border:1px solid #E6EAF1;border-radius:16px;padding:22px 22px 24px;box-shadow:0 8px 20px -14px rgba(7,8,44,.3);color:var(--ink)!important;transition:transform .25s ease,box-shadow .25s ease}
.mlt-page .mlt-hcard:hover{transform:translateY(-3px);box-shadow:0 16px 30px -16px color-mix(in srgb,var(--tone) 65%,transparent)}
.mlt-page .mlt-hcard__ic{flex:none;width:72px;height:72px;border-radius:50%;background:color-mix(in srgb,var(--tone) 12%,#fff);display:flex;align-items:center;justify-content:center}
.mlt-page .mlt-hcard h3{font-size:21px!important;line-height:1.18;margin:4px 0 8px}
.mlt-page .mlt-hcard__p{display:block;font-size:16px;line-height:1.5}
.mlt-page .mlt-center{text-align:center;margin-top:24px}
/* facts */
.mlt-page .mlt-facts{padding-top:24px}
.mlt-page .mlt-fstrip{padding:24px 14px}
.mlt-page .mlt-flist{display:grid;grid-template-columns:repeat(7,minmax(0,1fr))}
.mlt-page .mlt-fact{display:flex;flex-direction:column;align-items:center;text-align:center;padding:2px 8px;border-left:1px solid #DDE3EC}
.mlt-page .mlt-fact:first-child{border-left:0}
.mlt-page .mlt-fact__ic{width:62px;height:62px;border-radius:50%;background:var(--tone);display:flex;align-items:center;justify-content:center;margin:0 0 12px;box-shadow:0 8px 16px -10px var(--tone)}
.mlt-page .mlt-fact__big{font-family:var(--hf);font-weight:800;font-size:clamp(22px,2.2cqi,30px);line-height:1.1;letter-spacing:-.02em;color:var(--deep);white-space:nowrap}
.mlt-page .mlt-fact__lb{font-size:16px;line-height:1.3;color:var(--ink);margin-top:4px}
.mlt-page .mlt-fact__ph{font-size:17px;font-weight:600;line-height:1.3;color:var(--deep)}
/* get in touch */
.mlt-page .mlt-enquire{padding-top:40px}
.mlt-page .mlt-enq__grid{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,1fr);gap:28px;align-items:stretch}
.mlt-page .mlt-ecard{background:#fff;border:1px solid #E6EAF1;border-radius:20px;padding:34px 30px 28px;box-shadow:0 14px 34px -22px rgba(7,8,44,.35)}
.mlt-page .mlt-h2--xl{font-size:clamp(36px,3.9cqi,50px)!important;margin:0 0 20px}
.mlt-page .mlt-badges{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin:0 0 26px}
.mlt-page .mlt-badges li{display:flex;align-items:flex-start;gap:10px;padding:0 14px;border-left:1px solid #DDE3EC;font-size:14px;line-height:1.4;color:var(--muted)}
.mlt-page .mlt-badges li:first-child{border-left:0;padding-left:0}
.mlt-page .mlt-badges li svg{flex:none;width:38px;height:38px}
.mlt-page .mlt-badges b{display:block;color:var(--deep);font-size:16px;line-height:1.25;margin-bottom:2px}
.mlt-page .mlt-note{font-size:14px;color:var(--muted);text-align:center;margin:14px 0 0}
.mlt-page .mlt-hpanel{position:relative;overflow:hidden;display:flex;flex-direction:column;background:linear-gradient(180deg,var(--band2) 0%,var(--aqua) 100%);border:1px solid #CDEBF2;border-radius:20px;padding:34px 34px 0}
.mlt-page .mlt-hpanel h3{font-size:clamp(30px,3.1cqi,40px)!important;line-height:1.1;margin:0 0 12px}
.mlt-page .mlt-hpanel>p{font-size:17px;margin:0 0 20px;color:var(--ink)}
.mlt-page .mlt-contact li{display:flex;align-items:center;gap:14px;margin:0 0 12px}
.mlt-page .mlt-contact svg{flex:none;width:40px;height:40px;padding:10px;border-radius:50%;background:#1F9D55;color:#fff}
.mlt-page .mlt-contact a{font-weight:700;font-size:19px;color:var(--deep)!important;overflow-wrap:anywhere}
.mlt-page .mlt-contact a:hover{color:var(--blue)!important}
.mlt-page .mlt-bars{display:block;width:min(260px,70%);height:auto;margin:8px 0 0 auto}
.mlt-page .mlt-brand{display:flex;align-items:center;gap:22px;border-top:1px solid #B9DDE8;margin-top:14px;padding:18px 0 22px}
.mlt-page .mlt-mark{display:flex;align-items:center;gap:12px;padding-right:22px;border-right:1px solid #B9DDE8}
.mlt-page .mlt-mark img{width:52px;height:52px;border-radius:50%;object-fit:cover;flex:none}
.mlt-page .mlt-mark>span{display:flex;flex-direction:column}
.mlt-page .mlt-mark b{font-family:var(--hf);font-size:21px;font-weight:800;line-height:1.02;letter-spacing:-.02em;color:var(--deep)}
.mlt-page .mlt-brand em{font-size:16px;line-height:1.35;color:var(--deep)}
.mlt-page .mlt-hpanel__img{margin:auto -34px 0!important;width:calc(100% + 68px);aspect-ratio:4/1}   /* !important: the theme zeroes figure margins in the shortcode widget */
/* the form (Forminator, our fields: shared/rules/forms.md), in the mock-up's look. The size container is the form box,
   not the card: a named container on the card also answers the page's unnamed @container rules (the badges stacked) */
.mlt-page .mlt-form{container:mltf/inline-size}
.mlt-page .mlt-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.mlt-page .mlt-form .forminator-ui .forminator-row{margin-bottom:16px!important}
.mlt-page .mlt-form .forminator-ui .forminator-label{display:block!important;font-size:15px!important;font-weight:700!important;color:var(--deep)!important;margin:0 0 7px!important;font-family:var(--bf)!important}
.mlt-page .mlt-form .forminator-ui .forminator-required{color:#D92D20!important}
.mlt-page .mlt-form .forminator-ui input.forminator-input,.mlt-page .mlt-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:48px!important;border:1px solid #C9D2E0!important;border-radius:8px!important;background:#fff!important;padding:2px 14px 0!important;font-size:15.5px!important;color:var(--ink)!important;font-family:var(--bf)!important;box-shadow:none!important}
.mlt-page .mlt-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:140px!important;padding:12px 14px!important}
.mlt-page .mlt-form .forminator-ui input.forminator-input:focus,.mlt-page .mlt-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--blue)!important;box-shadow:0 0 0 3px rgba(21,84,201,.15)!important;outline:0!important}
.mlt-page .mlt-form .forminator-ui .iti{display:block!important;width:100%!important}
.mlt-page .mlt-form .forminator-ui .iti input[type=text],.mlt-page .mlt-form .forminator-ui .iti input[type=tel]{padding-left:92px!important;padding-top:0!important}
.mlt-page .mlt-form .forminator-ui .iti .iti__selected-dial-code{font-family:var(--bf)!important;font-size:15.5px!important;color:var(--ink)!important}
.mlt-page .mlt-form .forminator-ui .iti.mlt-dialx .iti__selected-dial-code{color:transparent!important}
.mlt-page .mlt-form .forminator-ui .iti input.mlt-dial{position:absolute!important;top:0!important;bottom:auto!important;height:100%!important;min-height:0!important;margin:0!important;border:1px solid transparent!important;border-left:0!important;border-right:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;outline:0!important;color:var(--ink)!important;pointer-events:none!important;z-index:1!important}
.mlt-page .mlt-form .forminator-ui .forminator-checkbox-box{border-color:var(--navy)!important}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:54px!important;background:var(--navy)!important;color:#fff!important;border:0!important;border-radius:8px!important;font-size:17px!important;font-weight:700!important;font-family:var(--bf)!important;box-shadow:0 14px 26px -16px rgba(2,39,84,.9);transition:background .2s}
.mlt-page .mlt-form .forminator-ui .forminator-button-submit:hover{background:var(--deep)!important}
.mlt-page .mlt-form .forminator-module-edit-link{display:none!important}
.mlt-page .mlt-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.mlt-page .mlt-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container mltf (max-width:303px){.mlt-page .mlt-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:243px!important;height:63px!important}}
/* tablets */
@container (max-width:1100px){
 .mlt-page .mlt-strip{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:8px}
 .mlt-page .mlt-flist{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:22px}
 .mlt-page .mlt-fact:nth-child(5){border-left:0}
 .mlt-page .mlt-lib{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-help__grid{grid-template-columns:1fr}
 .mlt-page .mlt-hero__grid{grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr)}
 .mlt-page .mlt-hero__img{width:42%}
 .mlt-page .mlt-btn{padding:12px 18px;font-size:16px}
}
@container (max-width:960px){
 .mlt-page .mlt-tools{flex-basis:100%}
 .mlt-page .mlt-enq__grid{grid-template-columns:1fr}
}
/* phones (photos hidden ≤767px: D11) */
@container (max-width:767px){
 .mlt-page .mlt-section{padding:36px 0}
 .mlt-page .mlt-hero{padding:32px 0 36px}
 .mlt-page .mlt-areas{padding:4px 0 20px}
 .mlt-page .mlt-hero__grid{grid-template-columns:1fr}
 .mlt-page .mlt-hero__copy{padding-right:0}
 .mlt-page .mlt-hero__img,.mlt-page .mlt-hpanel__img{display:none}
 .mlt-page .mlt-strip{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-atile{min-height:84px;flex-direction:row;justify-content:flex-start;text-align:left;padding:10px 12px;gap:12px}
 .mlt-page .mlt-atile svg{width:32px;height:32px;flex:none}
 .mlt-page .mlt-lib{grid-template-columns:1fr}
 .mlt-page .mlt-acard h3{min-height:0}
 .mlt-page .mlt-promo{flex-direction:column;align-items:flex-start;gap:16px;padding:26px 22px 60px}
 .mlt-page .mlt-promo__star{width:56px;height:56px}
 .mlt-page .mlt-promo__txt{border-left:0;padding-left:0}
 .mlt-page .mlt-wave{width:70%;height:40%}
 .mlt-page .mlt-tray{padding:20px 16px 24px}
 .mlt-page .mlt-hcard{padding:18px}
 .mlt-page .mlt-hcard__ic{width:60px;height:60px}
 .mlt-page .mlt-flist{grid-template-columns:repeat(2,minmax(0,1fr))}
 .mlt-page .mlt-fact{border-left:0}
 .mlt-page .mlt-fact:nth-child(even){border-left:1px solid #DDE3EC}
 .mlt-page .mlt-fact:last-child{grid-column:1/-1;border-left:0}
 .mlt-page .mlt-hpanel{padding:26px 22px 4px}
 .mlt-page .mlt-ecard{padding:24px 18px 22px}
 .mlt-page .mlt-badges{grid-template-columns:1fr;gap:14px}
 .mlt-page .mlt-badges li{border-left:0;padding:0}
 .mlt-page .mlt-btns .mlt-btn{flex:1 1 220px}
}
@container (max-width:420px){
 .mlt-page .mlt-tools{flex-wrap:wrap}
 .mlt-page .mlt-filter{flex:1 1 100%}
 .mlt-page .mlt-filter select{max-width:none;width:100%}
 .mlt-page .mlt-strip__panel{padding:10px 8px}
 .mlt-page .mlt-strip{grid-template-columns:repeat(2,minmax(0,1fr));gap:2px}
 .mlt-page .mlt-atile{flex-direction:column;justify-content:center;text-align:center;font-size:13.5px;padding:8px 4px;gap:6px;min-height:80px}
 .mlt-page .mlt-acard{padding:16px 16px 12px}
 .mlt-page .mlt-ecard,.mlt-page .mlt-hpanel{padding-left:16px;padding-right:16px}
 .mlt-page .mlt-promo{padding-left:18px;padding-right:18px}
 .mlt-page .mlt-brand{flex-direction:column;align-items:flex-start}
 .mlt-page .mlt-mark{border-right:0;padding-right:0}
 .mlt-page .mlt-fact__ic{width:54px;height:54px}
 .mlt-page .mlt-hcard{flex-direction:column}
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
   a search or a filter shows only the cards that match, each with all its matching talks, and hides the promo band */
var lib=root.querySelector('.mlt-lib'),top=document.getElementById('mlt-topics'),q=document.getElementById('mlt-q'),sel=document.getElementById('mlt-filter'),
 hq=document.getElementById('mlt-hq'),cards=[].slice.call(lib.querySelectorAll('.mlt-acard')),promo=top.querySelector('.mlt-promo'),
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
q.addEventListener('input',apply);q.form.addEventListener('submit',function(e){e.preventDefault();apply();});
sel.addEventListener('change',function(){apply();});
[].forEach.call(top.querySelectorAll('.mlt-reset'),function(b){b.addEventListener('click',function(){q.value='';sel.value='all';apply();});});
[].forEach.call(root.querySelectorAll('.mlt-atile'),function(b){b.addEventListener('click',function(){q.value='';sel.value=b.getAttribute('data-area');apply();go(top);});});
hq.form.addEventListener('submit',function(e){e.preventDefault();q.value=hq.value;sel.value='all';apply();go(top);});
apply();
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
wrap = lambda secs, a="": f'<div class="{x}-page"{a}>\n' + "\n".join(secs) + "\n</div>"
page = (FONTS + f"<style>{CSS.strip()}</style>\n" + wrap(SEC, ' data-site-footer data-faq="0"')
        + "\n<!--kti:el:shortcode-->\n" + wrap([ENQ]) + "\n<!--kti:el:html-->\n" + JS + "\n")
parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", page)
assert len(parts) == 3 and parts[1].count("[forminator_form") == 1 and "[forminator_form" not in parts[0] + parts[2]
size = ks._guard_write(OUT, page)
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert not re.search(r"USD|\$\d|knowlesti\.sg/(?!\")|www\.knowlesti|knowlessti|50,000", body), "a price, another domain or a mock-up slip"
assert not re.search(r"\bml-|kaf-|klw-", page), "no leadership classes"
print(f"{OUT}: {size} bytes · {N} talks in {K} areas · form {FORM_ID} · {len(SEC) + 1} sections "
      f"({', '.join(re.findall(r'<section id=.(mlt-[a-z]+)', page))})")
