#!/usr/bin/env python3
"""Qatar · Lunch mother page ("Lunch & Learn Talks in Qatar") · Stage 2 builder (2026-12-15).

The first lunch page drawn from the user's own **Qatar lunch kit** (special run; section-map.md, approved 2026-12-15):
layout **B**, the kit as drawn (light hero with search, the area strip, the library, the help cards, the facts band,
Get in Touch with its side panel), with the house rules on top (17 areas since Tweaks 3, every talk real and linked, published figures
only). The library is the family catalogue of the other lunch hubs (area buttons, fixed-size talk cards, numbered pages):
*Option B*, picked in Tweaks 1 (user, 2026-12-15), which also gave the full-bleed hero photo with the arcs, the white
search and pills, the site-palette card banners and the side panel's "What happens next". §5 is the other lunch hubs' facts band (question 4: navy, a label · value grid
with icons, the 8 areas as rows), with Qatar's published figures.

  * words: section-map.md · talks: talk-catalogue.md (the build's only source; 17 areas, all shown, DESIGN.md → Areas)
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

# ---------------------------------------------------------------- the talks (talk-catalogue.md: 17 areas, all shown since Tweaks 3)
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
# DESIGN.md → Areas (user, Tweaks 3, 2026-12-16: the category icons = the kit's 17, in the user's order and words; before, 8
# merged areas): page name = strip label, Style D icon, catalogue key, AREA tone (the old group's colour, for the pill dots)
GROUPS = [("Leadership", "compass", "leadership", 0), ("Communication", "chat", "communication", 1),
          ("Feedback", "dialogue", "feedback", 1), ("Networking", "network", "networking", 1),
          ("Productivity", "hourglass", "productivity", 2), ("Learning", "book", "learning", 4),
          ("Mindset", "mindset", "mindset", 5), ("Well-being", "heart", "wellbeing", 5),
          ("HR & Workplace", "people", "hr", 6), ("Project Management", "kanban", "project", 3),
          ("Sales", "chart", "sales", 7), ("Compliance", "shield-check", "compliance", 6),
          ("Creativity", "bulb", "creativity", 4), ("Technology", "monitor", "technology", 3),
          ("AI & Digital", "robot", "ai", 3), ("Customer Service", "headset", "customer", 7),
          ("Finance", "coins", "finance", 3)]
assert sorted(g[2] for g in GROUPS) == sorted(AREAS)
AR = [dict(key=f"a{i + 1}", name=n, chip=n, full=ANAME[k], icon=icn, tone=AREA_TONE[t][0], tint=AREA_TONE[t][1], text=AREA_TONE[t][2],
           talks=sorted(AREAS[k], key=lambda t: t["name"].lower()))
      for i, (n, icn, k, t) in enumerate(GROUPS)]
assert sum(len(a["talks"]) for a in AR) == N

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
        "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
        "award": '<circle cx="12" cy="9" r="6"/><path d="m8.6 14-1.6 7 5-2.8 5 2.8-1.6-7"/>'}
def ic(name, size=20, cls="", sw=2):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{LINE[name]}</svg>')

# ---------------------------------------------------------------- photo: the stand-in (section-map.md → Photo slots)
HERO = ("2026/12/lunch-talk-qatar-hero", ".webp", 90601, 1600, 1600)
def hero_pic():
    b, ext_, mid, w, h = HERO
    srcset = ", ".join(f"{UP}{b}-{s}x{s}{ext_} {s}w" for s in (768, 1024, 1536)) + f", {UP}{b}{ext_} {w}w"
    return (f'<figure class="{x}-photo {x}-lowhide" data-img="IMG-01"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{b}{ext_}" srcset="{srcset}" sizes="(min-width:768px) 46vw, 1px" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" fetchpriority="high" decoding="async"></picture></figure>')
SEC = []
def sec(sid, body, cls=""):
    SEC.append(f'<section id="{x}-{sid}" class="{x}-section {x}-{sid}{(" " + cls) if cls else ""}">{body}</section>')

def eyebrow(t, centre=False):
    return f'<p class="{x}-eyebrow{" " + x + "-eyebrow--c" if centre else ""}">{t}</p>'

# ================================================================ §1 hero
sec("hero", f"""<div class="{x}-wrap {x}-hero__grid"><div class="{x}-hero__copy">
<p class="{x}-pill">{ic("book", 20, sw=1.8)}Lunch &amp; Learn Topic Directory</p>
<h1 class="{x}-h1">Lunch &amp; Learn Talks <em>in Qatar</em></h1>
<p class="{x}-tag">Short. Relevant. Impactful.</p>
<p class="{x}-hero__p">Choose from a library of {N} lunch talks of 60 to 90{NB}minutes for teams in Qatar, from first-time managers to senior leaders.</p>
<form class="{x}-hsearch" role="search"><label class="{x}-sr" for="{x}-hq">Search all {N} lunch talks</label>{ic("search", 22, sw=1.8)}<input id="{x}-hq" type="search" placeholder="Search topics, keywords or categories…" autocomplete="off"><button type="submit">Search</button></form>
<div class="{x}-btns"><a class="{x}-btn {x}-btn--fill" href="#{x}-topics">Explore All Topics</a><a class="{x}-btn {x}-btn--line" href="#{x}-enquire">Request a Proposal</a></div>
</div>{hero_pic()}</div>""")

# ================================================================ §2 area strip
# the strip in the brand palette (Tweaks 1 follow-up, user 2026-12-15): wine icons with gold accents on a pale wine disc; on = a
# wine disc with the white icon; the talk count under each label, as the library's pills
def strip_art(name, on):
    g, g2, gl = ("#FFFFFF", V["amber"], V["wine"]) if on else (V["wine"], V["amber"], "#FFFFFF")
    return (f'<svg class="{x}-disc__{"on" if on else "off"}" viewBox="0 0 100 100" width="40" height="40" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, gl)}</svg>')
TILES = "".join(f'<li><button type="button" class="{x}-cat" data-area="{a["key"]}" aria-pressed="false" aria-label="{ea(a["name"])}: {len(a["talks"])} talks">'
                f'<span class="{x}-disc">{strip_art(a["icon"], False)}{strip_art(a["icon"], True)}</span><span>{e(a["chip"])}</span>'
                f'<small>{len(a["talks"])}</small></button></li>' for a in AR)
SEC.append(f'<div id="{x}-areas" class="{x}-areas"><div class="{x}-wrap"><ul class="{x}-cats" aria-label="Browse by area">{TILES}</ul></div></div>')

# ================================================================ §3 library: the family catalogue (Option B, picked in Tweaks 1, 2026-12-15)
def talk_li(i, t, a):
    s = ea(f'{t["name"]} {a["chip"]} {a["full"]}'.lower())
    return (f'<li data-area="{a["key"]}" data-s="{s}"><a href="{t["url"]}" target="_blank" rel="noopener">'
            f'<span class="{x}-tn">{i}</span><span class="{x}-tt">{e(t["name"])}</span></a></li>')

SRC = "".join(talk_li(i, t, a) for a in AR for i, t in enumerate(a["talks"], 1))
LIB = f"""<div class="{x}-lvM">
<div class="{x}-lvM__bar"><label class="{x}-field" role="search">{ic("search", 20, sw=2)}<span class="{x}-sr">Search the {N} topics</span><input class="{x}-mq" type="search" placeholder="Search talks…" autocomplete="off"></label><p class="{x}-lvM__show" aria-live="polite"></p></div>
<div class="{x}-lvM__row"><button type="button" class="{x}-lvM__arr" data-dir="-1" aria-label="Scroll the categories left"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m15 18-6-6 6-6"/></svg></button><div class="{x}-lvM__chips" role="group" aria-label="Talk areas"></div><button type="button" class="{x}-lvM__arr" data-dir="1" aria-label="Scroll the categories right"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m9 18 6-6-6-6"/></svg></button></div><ul class="{x}-lvM__grid" aria-label="Lunch talks"></ul><div class="{x}-lvM__pager"></div>
<ol class="{x}-src" aria-label="All {N} lunch talks">{SRC}</ol></div>"""
sec("topics", f"""<div class="{x}-wrap"><div class="{x}-libhead">{eyebrow("Browse the directory")}
<h2 class="{x}-h2">All Lunch &amp; Learn Topics <em>({N})</em></h2><p class="{x}-lead">Browse topics by capability, business challenge or workplace need.</p></div>
{LIB}</div>""")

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
TN = [t[0] for t in AREA_TONE]
FACTS = [("book", TN[0], "Topics", f"{NPLUS} lunch &amp; learn talks"),
         ("clock", TN[1], "Session length", f"60 to 90{NB}minutes"),
         ("monitor", TN[2], "Delivery", "Onsite, virtual or blended"),
         ("medal", TN[4], "Presented by", "Industry experts"),
         ("target", TN[3], "Approach", "Practical and relevant"),
         ("handshake", TN[5], "Clients", "1,000+ satisfied clients"),
         ("map-pin", TN[6], "Coverage", "Qatar-wide delivery")]
FDL = "".join(f'<div style="--tone:{t}"><span class="{x}-gl__ic">{art(i, t, 26)}</span><dt>{lab}</dt><dd>{val}</dd></div>' for i, t, lab, val in FACTS)
# the right column: how a lunch talk works (user, 2026-12-16: "Follow Columbia's implementation"; was the 17 topic rows)
STEPS4 = [('Pick a topic', 'Browse the library above or ask us for a shortlist.'), ('Tell us about your team', 'The group, the goals and the dates you have in mind.'), ('We tailor the talk', 'Examples and activities fitted to your industry and audience.'), ('Your team meets', 'A 60 to 90&nbsp;minute session, onsite, virtual or blended, anywhere in Qatar.')]
sec("facts", f"""<div class="{x}-wrap {x}-gfd__grid"><div>{eyebrow("At a glance")}<h2 class="{x}-h2">Lunch &amp; learn in Qatar, at a glance</h2>
<span class="{x}-gl__rule"></span><dl class="{x}-gl__grid">{FDL}</dl></div>
<div><p class="{x}-gl__sub">How a lunch talk works</p><ol class="{x}-gsteps">{"".join(f"<li><b>{h}</b><span>{t}</span></li>" for h, t in STEPS4)}</ol></div></div>""")

# ================================================================ Get in Touch (form 92480)
BADGES = [("bolt", V["amberText"], "Fast Response"), ("shield", "#2E8050", "No Obligation"), ("sliders", V["blue"], "Tailored Solutions")]
NEXT = ["Tell us your goals", "We suggest topics", "Book your session"]   # Tweaks 1 (user, 2026-12-15); one line each (2026-12-16)
# the side card (user, 2026-12-15: "Redesign the side card … Give me 3 options"; picked: "Option B"): a wine head with the
# reply line, the contact details as tiles, the three steps as a timeline across, the trust line, the motto strip
HELP_P = "Tell us who’s attending and how much time you have. We’ll suggest topics that fit your team’s goals and schedule."
PH_A = f'<a href="tel:{TEL}">{PHONE.replace(" ", NB)}</a>'
MAIL_A = '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'
WEB_T = S.field("footer domain link text")
WEB_A = f'<a href="{SITE}/" target="_blank" rel="noopener">{WEB_T}</a>'
STEPS = "".join(f'<li><span>{i}</span>{t}</li>' for i, t in enumerate(NEXT, 1))
REPLY = f'<p class="{x}-reply">{ic("clock", 16, sw=2)}We reply within 1 business day</p>'
TRUST = f'<p class="{x}-trust">{ic("award", 16, sw=2)}<span><b>1,000+</b> satisfied clients · <b>{NPLUS}</b> lunch talks</span></p>'
MOTTO = f'<p class="{x}-motto">Empowering Potential. Elevating Performance.</p>'
TILES_B = "".join(f'<li><span class="{x}-hb__ic">{ic(i, 20, sw=1.9)}</span><span><small>{lab}</small>{a}</span></li>'
                  for i, lab, a in (("phone", "Call us", PH_A), ("mail", "Email us", MAIL_A), ("globe", "Visit our website", WEB_A)))
SIDE_B = f"""<aside class="{x}-help {x}-help--b" aria-label="Contact details"><div class="{x}-hb__top"><span class="{x}-help__ic">{art("chat", V["wine"], 30)}</span><h3>We’re Here to Help</h3>
<p>{HELP_P}</p>{REPLY}</div>
<div class="{x}-hb__body"><ul class="{x}-hb__tiles">{TILES_B}</ul>
<div class="{x}-hb__steps"><p class="{x}-next__h">What happens next</p><ol>{STEPS}</ol></div>{TRUST}</div>{MOTTO}</aside>"""
SIDE = SIDE_B
sec("enquire", f"""<div class="{x}-wrap {x}-contact"><div class="{x}-contact__main">{eyebrow("Plan your lunch talk")}<h2 class="{x}-h2">Get in Touch</h2>
<ul class="{x}-benefits">{"".join(f'<li style="--tone:{c}">{ic(i, 20, sw=1.8)}{t}</li>' for i, c, t in BADGES)}</ul>
<div class="{x}-form">[forminator_form id="{FORM_ID}"]</div><p class="{x}-note">We use your details only to respond to this enquiry.</p></div>{SIDE}</div>""")

# ================================================================ footer: the global KTI footer in the page (Avada), as the Qatar leadership page
CC = HUB.rstrip("/") + "/"
# the home page's footer details (user, 2026-12-15, as the leadership draft's Tweaks 6 and the Lunch Talk; DOMAIN.md → Footer
# details): its 8 categories with their own pages, + Download Course Brochure, the phone line first, its © bar with links
CATS = [(c, f"{SITE}/{sl}-training-courses-in-qatar/") for c, sl in [
        ("Leadership Training", "leadership"), ("Management Training", "management"),
        ("Corporate Communication", "corporate-communication"), ("Sales Training", "sales"),
        ("Negotiation Skills", "negotiation-skills"), ("Customer Service", "customer-service"),
        ("Soft Skills", "soft-skills"), ("HR Management", "human-resource-management")]]
_FT = ks.site_footer(x, S, CATS, spelling="UK")
_PH = kb.icons({**ks.FOOT_ICONS, "phone": LINE["phone"]}, ks.FOOT_FILLED)("phone")
for _a, _b in [(">Contact Us</a></li></ul>", f">Contact Us</a></li><li>{kb.ext(SITE + '/download-2021-brochure/', 'Download Course Brochure')}</li></ul>"),
               ("<h3>Contact Us</h3><ul>", f'<h3>Contact Us</h3><ul><li>{_PH}<a href="tel:{TEL}">{PHONE.replace(" ", NB)}</a></li>')]:
    assert _FT.count(_a) == 1, _a
    _FT = _FT.replace(_a, _b)
_FT, _n = re.subn(r'<div class="mlt-fbar">.*?</div>', '<div class="mlt-fbar">' + "".join([
    f"<span>Copyright © {ks.YEARS}</span>", kb.ext(SITE + "/", "Knowles Training Institute Qatar"), "<span>All Rights Reserved</span>",
    kb.ext("https://knowlesti.sg/privacy-policy/", "Privacy Policy"), kb.ext("https://knowlesti.sg/terms-conditions/", "Terms and Conditions"),
    kb.ext("https://knowlesti.sg/cookies/", "Cookies")]) + "</div>", _FT)
assert _n == 1
SEC.append(_FT)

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
.mlt-page .mlt-hero{{overflow:hidden;isolation:isolate;padding:56px 0 64px;background:linear-gradient(180deg,#fff 0%,#FBF8F6 100%)}}
/* warm off-white, white at the top (user, 2026-12-15); the photo and arch sit on top, untinted */
.mlt-page .mlt-hero{{--phw:44cqi;--lft:max(40px,calc((100cqi - 1272px) / 2 + 40px));min-height:640px;display:flex;align-items:center}}
.mlt-page .mlt-hero>.mlt-wrap{{width:100%}}
.mlt-page .mlt-hero__grid{{display:block}}
.mlt-page .mlt-hero__copy{{max-width:calc(100cqi - var(--phw) - var(--lft) - 56px)}}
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
/* the photo: full height, flush with the section's top, right and bottom; left corners rounded (Tweaks 1, user 2026-12-15) */
/* follow-up (user, 2026-12-15): the leadership page's arch: a very large top-left curve, a thick wine band along it, a thin gold
   line just outside; the other corners square (flush right and bottom, the bottom-left square) */
.mlt-page .mlt-photo{{--arch:min(260px,21cqi) min(300px,40%);position:absolute;top:0;right:0;bottom:0;width:var(--phw);margin:0;padding-left:16px;overflow:visible;background:var(--wine);border-top-left-radius:var(--arch)}}
.mlt-page .mlt-photo::before{{content:"";position:absolute;top:0;bottom:0;left:-18px;width:60%;border:2px solid var(--amber);border-right:0;border-bottom:0;border-top-left-radius:var(--arch);pointer-events:none}}
.mlt-page .mlt-photo picture{{display:block;height:100%}}
.mlt-page .mlt-photo img{{display:block;width:100%;height:100%!important;object-fit:cover;object-position:50% 50%;border-top-left-radius:min(244px,20cqi) min(290px,39%)}}
/* §2 area strip */
.mlt-page .mlt-areas{{position:relative;border-bottom:1px solid var(--line);background:#FDF9F7}}
.mlt-page .mlt-areas::before{{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,var(--wine) 0 62%,var(--amber) 62% 100%)}}
.mlt-page .mlt-cats{{display:flex;flex-wrap:wrap;justify-content:center;gap:18px 0;margin:0;padding:28px 0;list-style:none}}
.mlt-page .mlt-cats>li{{flex:none;width:calc(100% / 9);margin:0}}
.mlt-page .mlt-cat{{display:flex;flex-direction:column;align-items:center;gap:10px;width:100%;padding:6px 4px;border:0;border-radius:14px;background:none;color:var(--navy);font:600 14px/1.25 var(--bf);text-align:center;transition:color .2s var(--ease)}}
.mlt-page .mlt-cat{{cursor:pointer}}
.mlt-page .mlt-cat small{{display:none}}   /* the strip without the talk counts (user, 2026-12-16); the count stays in the aria-label */
.mlt-page .mlt-disc{{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:#FBEAF0;box-shadow:0 0 0 0 rgba(143,14,53,0);transition:transform .2s var(--ease),box-shadow .2s var(--ease),background-color .2s var(--ease)}}
.mlt-page .mlt-disc svg{{grid-area:1 / 1}}
.mlt-page .mlt-disc__on{{opacity:0;transition:opacity .2s var(--ease)}}
.mlt-page .mlt-cat:hover{{color:var(--wine)}}
.mlt-page .mlt-cat:hover .mlt-disc{{transform:translateY(-3px);background:#F6DAE4;box-shadow:0 0 0 3px rgba(143,14,53,.12),0 10px 18px -10px rgba(143,14,53,.55)}}
.mlt-page .mlt-cat[aria-pressed=true]{{color:var(--wine)}}
.mlt-page .mlt-cat[aria-pressed=true] .mlt-disc{{transform:translateY(-3px);background:var(--wine);box-shadow:0 10px 18px -8px rgba(143,14,53,.6)}}
.mlt-page .mlt-cat[aria-pressed=true] .mlt-disc__on{{opacity:1}}
.mlt-page .mlt-cat[aria-pressed=true] .mlt-disc__off{{opacity:0}}
.mlt-page .mlt-cat:focus-visible{{outline:2px solid var(--wine);outline-offset:2px}}
/* §3 library */
.mlt-page .mlt-topics{{background:var(--soft)}}
.mlt-page .mlt-libhead{{margin-bottom:28px}}
.mlt-page .mlt-field{{display:flex;align-items:center;gap:10px;flex:1;min-width:0;height:50px;padding:0 16px;border:1px solid #CFD7E5;border-radius:11px;background:#fff;color:#626E87;cursor:text}}
.mlt-page .mlt-field:focus-within{{border-color:var(--blue)}}
.mlt-page .mlt-field input{{flex:1;min-width:0;height:100%;border:0!important;outline:0;background:none!important;box-shadow:none!important;padding:0!important;font:16px var(--bf);color:var(--ink)}}
/* the area pills (Tweaks 1, user 2026-12-15): white, 1px light line, the area dot, the count in a tinted badge; on = wine */
.mlt-page .mlt-lvM__chips{{display:flex;flex-wrap:wrap;gap:8px}}
.mlt-page .mlt-lvM__chips button{{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:6px 8px 6px 14px;border:1px solid #E7DEE2;border-radius:999px;background:#fff;font:600 14px/1.2 var(--bf);color:var(--navy);transition:border-color .2s var(--ease),background-color .2s var(--ease),color .2s var(--ease)}}
.mlt-page .mlt-lvM__chips i{{width:8px;height:8px;border-radius:50%;background:var(--tone)}}
.mlt-page .mlt-lvM__chips b{{min-width:26px;padding:3px 8px;border-radius:999px;background:#FBEFF3;color:var(--wine);font:700 12px/1.2 var(--bf);text-align:center}}
.mlt-page .mlt-lvM__chips button:hover{{background:#FBEFF3;border-color:#EBD3DC}}
.mlt-page .mlt-lvM__chips button:hover b{{background:#fff}}
.mlt-page .mlt-lvM__chips button.is-on{{background:var(--wine);border-color:var(--wine);color:#fff}}
.mlt-page .mlt-lvM__chips button.is-on b{{background:rgba(255,255,255,.2);color:#fff}}
.mlt-page .mlt-lvM__chips button.is-on i{{background:#fff}}
.mlt-page .mlt-reset{{margin-left:6px;padding:0;border:0;background:none;color:var(--wine);font:700 16px var(--bf);text-decoration:underline;text-underline-offset:3px}}
/* Option B: the family catalogue ("Option M"), in the kit's colours */
/* the search (Tweaks 1, user 2026-12-15): one white rounded input, wine magnifier and focus ring; the count under it, right */
.mlt-page .mlt-lvM__bar{{display:flex;flex-direction:column;gap:8px}}
.mlt-page .mlt-lvM__bar .mlt-field{{flex:none;height:56px;padding:0 20px;border:1.5px solid #E4DADF;border-radius:14px;background:#fff;color:var(--wine);box-shadow:0 6px 22px rgba(11,31,77,.06),0 1px 3px rgba(11,31,77,.04);transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}}
.mlt-page .mlt-lvM__bar .mlt-field:focus-within{{border-color:var(--wine);box-shadow:0 0 0 4px rgba(143,14,53,.14),0 6px 22px rgba(11,31,77,.06)}}
.mlt-page .mlt-lvM__show{{margin:0;font-size:13px;color:var(--navy);text-align:right}}
.mlt-page .mlt-lvM__show b{{font-weight:700;color:var(--navy)}}
.mlt-page .mlt-lvM__chips{{margin:14px 0 22px}}
/* the area pills (Option A, picked 2026-12-16): one row that scrolls sideways, arrows at the ends, a fade where more lies beyond */
.mlt-page .mlt-lvM__row{{display:flex;align-items:center;gap:8px;margin:14px 0 22px}}
.mlt-page .mlt-lvM__row .mlt-lvM__chips{{flex:1;min-width:0;margin:0;padding:2px 0;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 36px,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,transparent 0,#000 36px,#000 calc(100% - 36px),transparent)}}
.mlt-page .mlt-lvM__row.is-start .mlt-lvM__chips{{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent)}}
.mlt-page .mlt-lvM__row.is-end .mlt-lvM__chips{{-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 36px);mask-image:linear-gradient(90deg,transparent 0,#000 36px)}}
.mlt-page .mlt-lvM__row.is-start.is-end .mlt-lvM__chips{{-webkit-mask-image:none;mask-image:none}}
.mlt-page .mlt-lvM__row .mlt-lvM__chips::-webkit-scrollbar{{display:none}}
.mlt-page .mlt-lvM__row .mlt-lvM__chips button{{flex:none}}
.mlt-page .mlt-lvM__arr{{flex:none;display:grid;place-items:center;width:40px;height:40px;padding:0;border:1px solid #E7DEE2;border-radius:50%;background:#fff;color:var(--wine);box-shadow:0 4px 12px rgba(11,31,77,.06);cursor:pointer;transition:background-color .2s var(--ease),opacity .2s var(--ease)}}
.mlt-page .mlt-lvM__arr:hover{{background:#FBEFF3}}
.mlt-page .mlt-lvM__arr:disabled{{opacity:.35;cursor:default;background:#fff}}
.mlt-page .mlt-lvM__arr:focus-visible{{outline:2px solid var(--wine);outline-offset:2px}}
@container (max-width:767px){{.mlt-page .mlt-lvM__row .mlt-lvM__chips{{padding-bottom:2px}}}}
/* every talk as a plain list: the links for search engines, and the list itself where script does not run */
.mlt-page ol.mlt-src{{columns:3 260px;column-gap:32px;margin:0;padding:0 0 0 1.4em}}
.mlt-page.mlt-js ol.mlt-src{{display:none}}
.mlt-page .mlt-src .mlt-tn{{display:none}}
.mlt-page ul.mlt-lvM__grid{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:216px;gap:18px}}
.mlt-page .mlt-lvM__grid li{{min-width:0;margin:0}}
.mlt-page .mlt-mc{{display:flex;flex-direction:column;height:100%;overflow:hidden;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:var(--sh);color:var(--navy)!important;transition:transform .2s var(--ease),box-shadow .2s var(--ease)}}
.mlt-page .mlt-mc:hover{{transform:translateY(-3px);box-shadow:0 18px 30px -18px color-mix(in srgb,var(--tone) 60%,#000)}}
.mlt-page .mlt-mc__hd{{position:relative;flex:none;display:grid;grid-template-columns:minmax(0,1fr) 44px;align-items:center;gap:12px;height:116px;padding:14px 16px;background:linear-gradient(135deg,var(--bbg),color-mix(in srgb,var(--bbg) 40%,#fff))}}
.mlt-page .mlt-mc__t{{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;font:800 16.5px/1.3 var(--hf);color:var(--navy)}}
.mlt-page .mlt-mc__sh svg{{display:block;width:40px;height:40px}}
.mlt-page .mlt-mc__bd{{display:flex;flex-direction:column;gap:6px;flex:1;padding:12px 16px 16px}}
.mlt-page .mlt-mc__a{{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--blab);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.mlt-page .mlt-mc__btn{{display:flex;align-items:center;justify-content:center;gap:6px;margin-top:auto;padding:9px 12px;border:1px solid #D5DDE8;border-radius:10px;font-size:14px;font-weight:700;color:var(--navy);transition:border-color .2s var(--ease),background-color .2s var(--ease),color .2s var(--ease)}}
.mlt-page .mlt-mc:hover .mlt-mc__btn{{background:var(--navy);border-color:var(--navy);color:#fff}}
.mlt-page .mlt-lvM__none{{grid-column:1 / -1;padding:24px;background:#fff;border:1px dashed var(--line);border-radius:var(--r);font-weight:600;color:var(--navy)}}
/* the pager (Pager B, picked 2026-12-16): arrows and minimal numbers, the current page a wine disc; never "Page n of N" (LUNCH-MOTHER-PAGE.md §3).
   One width on every page ("make it fixed size"): always 7 number slots (first, last, the current page and its neighbours, gaps as slots) */
.mlt-page .mlt-lvM__pager{{--slot:40px;display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:nowrap;margin-top:30px}}
.mlt-page .mlt-lvM__pager button{{display:inline-grid;place-items:center;margin:0;padding:0;border:0;background:none;cursor:pointer;font:700 14px/1 var(--hf);color:var(--navy);transition:background-color .2s var(--ease),color .2s var(--ease)}}
.mlt-page .mlt-lvM__pager button:disabled{{opacity:.35;cursor:default}}
.mlt-page .mlt-lvM__pager button:focus-visible{{outline:2px solid var(--wine);outline-offset:2px}}
.mlt-page .mlt-lvM__pager .mlt-pg__arr{{width:44px;height:44px;border:1px solid #E7DEE2;border-radius:50%;background:#fff;color:var(--wine);box-shadow:0 4px 12px rgba(11,31,77,.06)}}
.mlt-page .mlt-lvM__pager .mlt-pg__arr:not(:disabled):hover{{background:#FBEFF3}}
.mlt-page .mlt-lvM__pager .mlt-pg__row{{display:inline-flex;align-items:center;justify-content:center;gap:4px;width:calc(7 * var(--slot) + 24px)}}
.mlt-page .mlt-lvM__pager .mlt-pg__row button,.mlt-page .mlt-lvM__pager .mlt-pg__gap{{flex:none;width:var(--slot);height:40px;border-radius:50%}}
.mlt-page .mlt-lvM__pager .mlt-pg__gap{{display:inline-grid;place-items:center;color:var(--muted);font-weight:700}}
.mlt-page .mlt-lvM__pager .mlt-pg__row button:hover{{background:#FBEFF3;color:var(--wine)}}
.mlt-page .mlt-lvM__pager .mlt-pg__row button.is-on{{background:var(--wine);color:#fff}}
@container (max-width:480px){{.mlt-page .mlt-lvM__pager{{--slot:26px;gap:6px}}.mlt-page .mlt-lvM__pager button{{font-size:13px}}.mlt-page .mlt-lvM__pager .mlt-pg__arr{{width:36px;height:36px}}.mlt-page .mlt-lvM__pager .mlt-pg__row{{gap:2px;width:calc(7 * var(--slot) + 12px)}}.mlt-page .mlt-lvM__pager .mlt-pg__row button,.mlt-page .mlt-lvM__pager .mlt-pg__gap{{height:34px}}}}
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
.mlt-page .mlt-facts :focus-visible{{outline-color:#FFD58A}}
/* Get in Touch */
.mlt-page .mlt-enquire{{background:var(--soft)}}
.mlt-page .mlt-contact{{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:64px;align-items:stretch}}
.mlt-page ul.mlt-benefits{{display:flex;flex-wrap:wrap;gap:12px 26px;margin:16px 0 28px;padding:0;list-style:none}}
.mlt-page .mlt-benefits li{{display:flex;align-items:center;gap:8px;margin:0;font-weight:600;font-size:15px;color:var(--navy)}}
.mlt-page .mlt-benefits svg{{color:var(--tone)}}
.mlt-page .mlt-note{{margin:12px 0 0;font-size:14px}}
.mlt-page .mlt-help{{display:flex;flex-direction:column;padding:36px 38px;border:1px solid var(--line);border-radius:var(--r);background:#fff;box-shadow:var(--sh)}}
.mlt-page .mlt-help__ic{{display:grid;place-items:center;flex:none;width:56px;height:56px;border-radius:15px;background:#FBEAF0}}
.mlt-page .mlt-help h3{{font-size:clamp(24px,2.6cqi,30px)!important;letter-spacing:-.035em}}
.mlt-page .mlt-help>p{{margin:18px 0 20px;font-size:17px}}
/* follow-up (user, 2026-12-15): the reply badge and a trust line under the details (published figures, no stars: Honesty) */
/* second follow-up (user, 2026-12-15): one proof block (the badge, the stat line under it with the same wine 16px icon,
   aligned with the badge's icon); the card's free height split in three equal gaps: details · proof · next · motto */
.mlt-page .mlt-trust svg{{flex:none;color:var(--wine)}}
.mlt-page .mlt-trust b{{font-weight:700;color:var(--navy)}}
/* What happens next (Tweaks 1, user 2026-12-15): three numbered wine circles, centred in the space between the details and the motto */
.mlt-page .mlt-next__h{{margin:0 0 16px;font:800 13px/1.2 var(--hf);letter-spacing:.14em;text-transform:uppercase;color:var(--wine)!important}}
/* the side card (Option B, picked 2026-12-15): a wine head, contact tiles, the steps across, the motto strip */
.mlt-page aside.mlt-help--b{{padding:0;overflow:hidden}}
.mlt-page .mlt-hb__top{{padding:26px 30px 24px;background:linear-gradient(135deg,var(--wine),#6E0A29);color:#fff}}
.mlt-page .mlt-hb__top .mlt-help__ic{{width:48px;height:48px;background:#fff;margin-bottom:12px}}
.mlt-page .mlt-hb__top h3{{color:#fff!important}}
.mlt-page .mlt-hb__top>p{{margin:10px 0 16px;font-size:16px;color:#F6DCE5}}
.mlt-page .mlt-hb__top p.mlt-reply{{display:inline-flex;align-items:center;gap:8px;margin:0;padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);font:600 14px/1.3 var(--bf);color:#fff}}
.mlt-page .mlt-hb__body{{flex:1;display:flex;flex-direction:column;padding:20px 30px 0}}
.mlt-page ul.mlt-hb__tiles{{display:grid;gap:8px;margin:0;padding:0;list-style:none}}
.mlt-page .mlt-hb__tiles li{{display:flex;align-items:center;gap:12px;margin:0;padding:9px 12px;border:1px solid var(--line);border-radius:14px;background:#fff;transition:border-color .2s var(--ease),background-color .2s var(--ease)}}
.mlt-page .mlt-hb__tiles li:hover{{border-color:#EBCFD9;background:#FDF6F8}}
.mlt-page .mlt-hb__ic{{display:grid;place-items:center;flex:none;width:38px;height:38px;border-radius:11px;background:#FBEAF0;color:var(--wine)}}
.mlt-page .mlt-hb__tiles small{{display:block;font:700 12px/1.2 var(--bf);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}}
.mlt-page .mlt-hb__tiles a{{font:600 16px/1.3 var(--bf);color:var(--navy);overflow-wrap:anywhere}}
.mlt-page .mlt-hb__steps{{margin-top:auto;padding-top:20px}}
.mlt-page .mlt-hb__steps ol{{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0;padding:0;list-style:none}}
.mlt-page .mlt-hb__steps ol::before{{content:"";position:absolute;left:16.6%;right:16.6%;top:17px;border-top:2px dashed #EBCFD9}}
.mlt-page .mlt-hb__steps li{{position:relative;display:flex;flex-direction:column;align-items:center;gap:10px;margin:0;text-align:center;font:600 14px/1.3 var(--bf);color:var(--navy)}}
.mlt-page .mlt-hb__steps li span{{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--wine);color:#fff;font:800 15px/1 var(--hf);box-shadow:0 0 0 5px #fff}}
.mlt-page .mlt-hb__body p.mlt-trust{{display:flex;align-items:center;justify-content:center;gap:8px;margin:auto 0 0;padding:16px 0;font-size:14px;color:var(--muted)}}
.mlt-page .mlt-help--b .mlt-trust svg{{color:var(--wine)}}
.mlt-page .mlt-help--b>.mlt-motto{{margin:0;padding:14px 20px;background:#FBEFF3;text-align:center;font:700 16px/1.3 var(--hf);color:var(--wine)}}
@container (max-width:960px){{.mlt-page .mlt-hb__steps{{margin-top:0}}}}
@container (max-width:480px){{.mlt-page .mlt-hb__top{{padding:24px 20px}}.mlt-page .mlt-hb__body{{padding:20px 20px 0}}
.mlt-page .mlt-hb__steps ol{{grid-template-columns:minmax(0,1fr);gap:14px}}.mlt-page .mlt-hb__steps ol::before{{display:none}}
.mlt-page .mlt-hb__steps li{{flex-direction:row;text-align:left}}}}
/* the facts band's right column: how a lunch talk works (user, 2026-12-16: "Follow Columbia's implementation"; replaces the 17 topic rows) */
.mlt-page ol.mlt-gsteps{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:minmax(0,1fr);gap:10px;counter-reset:g}}
.mlt-page .mlt-gsteps li{{counter-increment:g;display:grid;grid-template-columns:34px minmax(0,1fr);column-gap:14px;row-gap:2px;margin:0;padding:14px 16px 14px 12px;border:1px solid rgba(255,255,255,.18);border-radius:10px;background:rgba(255,255,255,.07)}}
.mlt-page .mlt-gsteps li::before{{content:counter(g);grid-row:1 / 3;width:34px;height:34px;border-radius:50%;background:var(--gold);color:var(--deep);font:800 15px/34px var(--hf);text-align:center}}
.mlt-page .mlt-gsteps b{{font:700 16px/1.3 var(--hf);color:#fff}}
.mlt-page .mlt-gsteps span{{font-size:14px;line-height:1.45;color:#DCE6F5}}
@container (max-width:960px){{.mlt-page ol.mlt-gsteps{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@container (max-width:560px){{.mlt-page ol.mlt-gsteps{{grid-template-columns:minmax(0,1fr)}}}}
/* the help card's steps on one line each (user, 2026-12-16: "1 line only"): beside the form the row is 309-418px, so the labels step down from 14 to 12px with the page */
@container (min-width:481px){{.mlt-page .mlt-hb__steps ol{{gap:16px}}}}
.mlt-page .mlt-hb__steps li{{white-space:nowrap}}
@container (min-width:961px){{.mlt-page .mlt-hb__steps li{{font-size:clamp(12px,1.25cqi,14px)}}}}
/* footer */
{ks.footer_css(x, accent="var(--wine)", accent_dark="var(--wine2)")}
.mlt-page .mlt-footer{{border-top:1px solid var(--line)}}
.mlt-page .mlt-footer .mlt-fbar{{display:block;line-height:1.9}}
.mlt-page .mlt-footer .mlt-fbar>*{{display:inline-block}}
.mlt-page .mlt-footer .mlt-fbar>*+*::before{{content:"|";margin:0 10px;color:#C9CCD3}}
.mlt-page .mlt-footer .mlt-fbar a{{color:inherit;text-decoration:none}}
.mlt-page .mlt-footer .mlt-fbar a:hover{{color:var(--wine);text-decoration:underline}}
/* widths */
@container (max-width:1150px){{
.mlt-page .mlt-wrap{{padding:0 32px}}
.mlt-page .mlt-hero{{--phw:40cqi;--lft:32px}}
.mlt-page ul.mlt-lvM__grid{{grid-template-columns:repeat(3,minmax(0,1fr))}}
.mlt-page .mlt-contact{{gap:40px}}
.mlt-page .mlt-help{{padding:30px 28px}}
}}
/* mid widths (laptops 1024-1280 beside the side header): the photo drops under the text, still flush right and bottom */
@container (max-width:999px){{
.mlt-page .mlt-hero{{min-height:0;display:block;padding-bottom:0}}
.mlt-page .mlt-hero__copy{{max-width:640px}}
.mlt-page .mlt-photo{{position:relative;top:auto;right:auto;bottom:auto;width:auto;height:clamp(300px,44cqi,420px);margin:44px -32px 0 18px}}
.mlt-page .mlt-cats>li{{width:calc(100% / 6)}}
}}
@container (max-width:960px){{
.mlt-page .mlt-gfd__grid{{grid-template-columns:minmax(0,1fr);gap:32px}}
.mlt-page .mlt-contact{{grid-template-columns:minmax(0,1fr)}}
.mlt-page ul.mlt-hgrid{{grid-template-columns:minmax(0,1fr)}}
.mlt-page .mlt-hc{{flex-direction:row;align-items:center}}
.mlt-page ul.mlt-lvM__grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}
}}
@container (max-width:767px){{
.mlt-page .mlt-wrap{{padding:0 18px}}
.mlt-page .mlt-section{{padding:44px 0}}
.mlt-page .mlt-hero{{padding:32px 0 44px}}
.mlt-page .mlt-hero{{min-height:0;display:block}}
.mlt-page .mlt-hero__copy{{max-width:none}}
.mlt-page .mlt-hero__p{{font-size:16px}}
.mlt-page .mlt-hsearch{{height:56px;padding:5px 5px 5px 12px;gap:8px}}
.mlt-page .mlt-hsearch button{{padding:0 16px;font-size:15px}}
.mlt-page .mlt-btns .mlt-btn{{flex:1 1 200px;padding:0 16px}}
.mlt-page .mlt-cats{{padding:22px 0;gap:16px 0}}
.mlt-page .mlt-cats>li{{width:25%}}
.mlt-page .mlt-cat{{font-size:13px}}
.mlt-page .mlt-disc{{width:50px;height:50px}}
.mlt-page .mlt-disc svg{{width:36px;height:36px}}
.mlt-page .mlt-lvM__chips{{flex-wrap:nowrap;overflow-x:auto;padding-bottom:4px}}
.mlt-page .mlt-lvM__chips button{{flex:none}}
.mlt-page ul.mlt-lvM__grid{{grid-template-columns:minmax(0,1fr)}}
.mlt-page dl.mlt-gl__grid{{grid-template-columns:minmax(0,1fr)}}
.mlt-page .mlt-gl__grid>div,.mlt-page .mlt-gl__grid>div:nth-child(even){{padding:12px 0;border-left:0}}
.mlt-page .mlt-hc{{padding:20px}}
.mlt-page .mlt-help{{padding:24px 20px}}
}}
@media (prefers-reduced-motion:reduce){{.mlt-page *{{transition:none!important}}}}
/* fixes after the first save (2026-12-15): [hidden] beats the display rules; the phone strip */
.mlt-page [hidden]{{display:none!important}}
@container (max-width:767px){{.mlt-page .mlt-btn--wine{{white-space:normal;height:auto;min-height:52px;padding:12px 20px;line-height:1.3;text-align:center}}}}
@container (max-width:480px){{.mlt-page .mlt-cats>li{{width:calc(100% / 3)}}.mlt-page .mlt-cat{{padding:6px 0;font-size:12px;letter-spacing:-.02em;overflow-wrap:anywhere}}}}
/* the form: the signed-off family's (the reference page), Name and Email in one row from 420px (forms.md) */
{FORM_CSS}
@container mltf (min-width:420px){{.mlt-page .mlt-form .forminator-ui .forminator-row:has(>.forminator-field-name),.mlt-page .mlt-form .forminator-ui .forminator-row:has(>.forminator-col>.forminator-field-name){{display:flex!important;gap:16px;margin-left:0!important;margin-right:0!important}}
.mlt-page .mlt-form .forminator-ui .forminator-row:has(>.forminator-field-name)>.forminator-col,.mlt-page .mlt-form .forminator-ui .forminator-row:has(>.forminator-col>.forminator-field-name)>.forminator-col{{flex:1 1 0!important;min-width:0;width:auto!important;max-width:none!important;padding:0!important;margin-bottom:0!important}}}}
"""
CSS = ks.base_css(x, PAGE_VARS, [], fonts=("Inter", "Plus Jakarta Sans")) + OWN
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')

# ================================================================ script: same-page scroll, the area strip, the library, the hero search
SHAPES = [ca.ICONS[n] for n in ("target", "star", "chart", "cube", "puzzle", "bulb")]
# the talk cards' banners in the site palette, not the area colours (Tweaks 1, user 2026-12-15): icon wine / navy / gold in
# turn, the banner pale rose or pale navy in turn; the area label wine or navy (both >= 9:1 on white, titles navy on the tints)
BAN = [(V["wine"], "#FBEFF3", V["wine"]), (V["navy"], "#EDF1F8", V["navy"]), ("#D18A0F", "#FBEFF3", V["wine"]),
       (V["wine"], "#EDF1F8", V["wine"]), (V["navy"], "#FBEFF3", V["navy"]), ("#D18A0F", "#EDF1F8", V["navy"]),
       (V["wine2"], "#FBEFF3", V["wine2"]), (V["navy"], "#EDF1F8", V["navy"])]
# one set of 6 shapes per banner colour (8), not per area: 17 areas share them (Tweaks 3, 2026-12-16; ~36 KB less)
SHAPES_JS = json.dumps([[f'<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false">{s(b[0], ca.mix(b[0], "#FFFFFF", .42), "#FFFFFF")}</svg>'
                         for s in SHAPES] for b in BAN])
AREAS_JS = json.dumps([dict(k=a["key"], n=a["name"], sh=a["chip"], t=a["tone"], b=i % 8, bt=BAN[i % 8][0], bb=BAN[i % 8][1], bl=BAN[i % 8][2]) for i, a in enumerate(AR)])
JS = """<script>
(function(){var root=document.querySelector('.mlt-page');if(!root)return;root.classList.add('mlt-js');
var AREAS=@@AREAS@@,AK={};AREAS.forEach(function(a){AK[a.k]=a;});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/\\s+/g,' ').trim();}
function go(el){el.scrollIntoView({behavior:'smooth',block:'start'});}
var ARW='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
var TALKS=[].map.call(root.querySelectorAll('.mlt-src li'),function(li){var a=li.querySelector('a');return {n:li.querySelector('.mlt-tt').textContent,u:a.href,k:li.getAttribute('data-area'),s:norm(li.getAttribute('data-s'))};});
var N=TALKS.length,lib=document.getElementById('mlt-topics');
/* the library: the family catalogue ("Option M") */
var SHAPES=@@SHAPES@@,mArea='all',LIBS=[];
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;return h;}
function cnt(k){return k==='all'?N:TALKS.filter(function(x){return x.k===k;}).length;}
var LIST=[{k:'all',sh:'All talks',t:'#0B1F4D'}].concat(AREAS);
/* the library: the family catalogue ("Option M"): fixed-size cards, numbered pages; its area pills in one scrolling row (Option A, picked 2026-12-16) */
function Lib(M){var mq=M.querySelector('.mlt-mq'),mChips=M.querySelector('.mlt-lvM__chips'),mRow=M.querySelector('.mlt-lvM__row'),mGrid=M.querySelector('.mlt-lvM__grid'),mPager=M.querySelector('.mlt-lvM__pager'),mShow=M.querySelector('.mlt-lvM__show'),mPage=0;
 if(mChips)mChips.innerHTML=LIST.map(function(a){return '<button type="button" data-area="'+a.k+'" style="--tone:'+a.t+'" aria-pressed="false"><i></i>'+esc(a.sh)+' <b>'+cnt(a.k)+'</b></button>';}).join('');
 function arrows(){if(!mRow)return;var m=mChips.scrollWidth-mChips.clientWidth,x=mChips.scrollLeft,st=x<=2,en=x>=m-2;mRow.classList.toggle('is-start',st);mRow.classList.toggle('is-end',en);
  [].forEach.call(mRow.querySelectorAll('.mlt-lvM__arr'),function(b){b.disabled=b.getAttribute('data-dir')==='-1'?st:en;});}
 function glide(x){x=Math.max(0,Math.min(x,mChips.scrollWidth-mChips.clientWidth));var s0=mChips.scrollLeft;if(Math.abs(x-s0)<2)return;mChips.scrollTo({left:x,behavior:'smooth'});
  setTimeout(function(){if(Math.abs(mChips.scrollLeft-s0)<2)mChips.scrollTo({left:x,behavior:'instant'});arrows();},450);}
 function render(keep){var t=norm(mq.value),sh=TALKS.filter(function(x){return (mArea==='all'||x.k===mArea)&&(!t||x.s.indexOf(t)!==-1);}),pp=M.clientWidth<700?6:12,P=Math.max(1,Math.ceil(sh.length/pp));
  if(!keep)mPage=0;mPage=Math.min(mPage,P-1);
  if(mChips)[].forEach.call(mChips.children,function(b){var on=b.getAttribute('data-area')===mArea;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});
  if(mRow&&!keep){var on=mChips.querySelector('.is-on');if(on){var l=on.offsetLeft-mChips.offsetLeft,r=l+on.offsetWidth;if(l<mChips.scrollLeft||r>mChips.scrollLeft+mChips.clientWidth)glide(l-(mChips.clientWidth-on.offsetWidth)/2);}}
  mShow.innerHTML=sh.length?'Showing <b>'+(mPage*pp+1)+'–'+Math.min(sh.length,mPage*pp+pp)+'</b> of '+sh.length+' talks':'No talk matches';
  mGrid.innerHTML=sh.length?sh.slice(mPage*pp,mPage*pp+pp).map(function(x){var a=AK[x.k],s=SHAPES[a.b][hash(x.n)%6];
   return '<li><a class="mlt-mc" href="'+esc(x.u)+'" target="_blank" rel="noopener" style="--tone:'+a.bt+';--bbg:'+a.bb+';--blab:'+a.bl+'"><span class="mlt-mc__hd"><span class="mlt-mc__t">'+esc(x.n)+'</span><span class="mlt-mc__sh">'+s+'</span></span>'+
   '<span class="mlt-mc__bd"><span class="mlt-mc__a">'+esc(a.n)+'</span><span class="mlt-mc__btn">View Talk '+ARW+'</span></span></a></li>';}).join('')
   :'<li class="mlt-lvM__none">No talk matches your search. <button type="button" class="mlt-reset">Show all '+N+' talks</button></li>';
  var SL=P<=7?Array.apply(null,Array(P)).map(function(_,k){return k;}):mPage<4?[0,1,2,3,4,-1,P-1]:mPage>P-5?[0,-1,P-5,P-4,P-3,P-2,P-1]:[0,-1,mPage-1,mPage,mPage+1,-1,P-1];
  function arr(dd){var p=mPage+dd,dis=dd<0?mPage===0:mPage>=P-1;return '<button type="button" class="mlt-pg__arr" data-p="'+p+'"'+(dis?' disabled':'')+' aria-label="'+(dd<0?'Previous':'Next')+' page">'+(dd<0?"<svg viewBox=\\"0 0 24 24\\" width=\\"18\\" height=\\"18\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2.2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" aria-hidden=\\"true\\" focusable=\\"false\\"><path d=\\"m15 18-6-6 6-6\\"/></svg>":"<svg viewBox=\\"0 0 24 24\\" width=\\"18\\" height=\\"18\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2.2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" aria-hidden=\\"true\\" focusable=\\"false\\"><path d=\\"m9 18 6-6-6-6\\"/></svg>")+'</button>';}
  function nums(){return SL.map(function(p){return p<0?'<span class="mlt-pg__gap">…</span>':'<button type="button" data-p="'+p+'"'+(p===mPage?' class="is-on" aria-current="page"':'')+' aria-label="Page '+(p+1)+' of '+P+'">'+(p+1)+'</button>';}).join('');}
  mPager.innerHTML=P>1?arr(-1)+'<span class="mlt-pg__row">'+nums()+'</span>'+arr(1):'';arrows();}
 if(mChips){mChips.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;setArea(b.getAttribute('data-area'),false);});mChips.addEventListener('scroll',arrows,{passive:true});}
 if(mRow)mRow.addEventListener('click',function(e){var b=e.target.closest('.mlt-lvM__arr');if(!b||b.disabled)return;glide(mChips.scrollLeft+(+b.getAttribute('data-dir'))*Math.max(160,mChips.clientWidth*.7));});
 mq.addEventListener('input',function(){mArea='all';strip.forEach(function(b){b.setAttribute('aria-pressed','false');});LIBS.forEach(function(l){l.render(l.M!==M);});});
 M.addEventListener('click',function(e){var b=e.target.closest('.mlt-lvM__pager button');if(!b||b.disabled)return;mPage=+b.getAttribute('data-p');render(true);if(M.getBoundingClientRect().top<0)go(M);});
 mGrid.addEventListener('click',function(e){if(e.target.closest('.mlt-reset'))setArea('all',false);});
 var rw=M.clientWidth;window.addEventListener('resize',function(){if(M.clientWidth!==rw){rw=M.clientWidth;render(true);}else arrows();});
 return {M:M,render:render,clear:function(){mq.value='';}};}
/* one area for the whole page: the strip, the facts band rows and every library copy */
var strip=[].slice.call(root.querySelectorAll('.mlt-cat'));
function setArea(k,scroll){mArea=k;LIBS.forEach(function(l){l.clear();});
 strip.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-area')===k?'true':'false');});
 LIBS.forEach(function(l){l.render();});if(scroll)go(lib);}
root.addEventListener('click',function(e){var t=e.target.closest('.mlt-cat');if(t){var k=t.getAttribute('data-area');setArea(t.classList.contains('mlt-cat')&&t.getAttribute('aria-pressed')==='true'?'all':k,true);return;}
 var a=e.target.closest('a[href^="#mlt-"]');if(!a)return;var el=document.getElementById(a.getAttribute('href').slice(1));if(!el)return;e.preventDefault();go(el);});
[].forEach.call(root.querySelectorAll('.mlt-lvM'),function(M){LIBS.push(Lib(M));});
/* the hero search: its words go to the library's search */
var hs=root.querySelector('.mlt-hsearch');hs.addEventListener('submit',function(e){e.preventDefault();var q=lib.querySelector('.mlt-mq');q.value=hs.querySelector('input').value;q.dispatchEvent(new Event('input'));go(lib);});
LIBS.forEach(function(l){l.render();});
})();
@@DIAL@@
</script>""".replace("@@AREAS@@", AREAS_JS).replace("@@SHAPES@@", SHAPES_JS).replace("@@DIAL@@", DIAL_JS.strip())

# the help section's own class (its id stays mlt-help; the side panel is .mlt-help)
SEC = [s.replace(f'class="{x}-section {x}-help"', f'class="{x}-section {x}-help-sec"') for s in SEC]
size = ks.write_page(OUT, x, CSS, SEC, JS, fonts_link=FONTS, attrs=' data-faq="0"')
page = open(OUT, encoding="utf-8").read()
assert not re.search(r"gr" r"eece|cz" r"ech|maur" r"itius|portu" r"gal|nig" r"eria|seych" r"elles", re.sub(r"<script>.*?</script>|/\*.*?\*/", "", page, flags=re.S), re.I), "another country's name"
print(OUT, len(page.encode()), "bytes,", N, "talks in", len(AR), "areas")
