#!/usr/bin/env python3
"""Belgium · Leadership mother page ("Leadership Training Courses in Belgium", products/motherpages-leadership).

  python3 -I countries/Belgium/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/belgium-motherpages-leadership.html

Stage 2, 2026-12-17, for the section map approved 2026-12-17 (user: "section map approved, but the look should be
Columbia's finish and not Nigeria": every other default of its 13 open questions). An ELEMENTOR site (Astra): ONE HTML
widget (no form: every enquiry button → the Contact page in a new tab, product rule 2026-12-14), the wrapper `.ml-page`
with data-site-footer (the theme footer is the global KTI footer), no markers (kti.elCreate / kti.elPut encode it).
- the WORDS: the checklist's 21 sections in its order (section-map.md), the live page 8439's 44 courses
  (course-catalogue.md, the mock-ups' 6 areas), "half a day to five days", its 25 cities, the 3 reviews the Customized
  page 13623 quotes word for word; no statistics, no trust line, no brochure band, no article links; UK spelling.
- the LOOK (DESIGN.md): COLUMBIA'S FINISH (user, 2026-12-17): this file started as Columbia's signed-off builder
  (countries/Columbia/motherpages-leadership/build-page.py, every tweak round to Tweaks 7): its type (Poppins H2s,
  Plus Jakarta Sans, Inter), cards, subgrid rows, slim course footers, the catalogue, the FAQ, the Elementor widget fix;
  recoloured to the Belgium palette (navy, amber, pale blue, pastel tints), and each section's SHAPE redrawn from its
  Belgium mock-up where it differs (light hero with the amber curved edge, navy card bands, the featured cards, the
  journey and delivery steps beside their panels, the formats table, the facilitator tiles, the practice cards, the
  related cards, the centred CTA over the Grand-Place): the CSS block "Belgium" at the end of NG.
Site facts from DOMAIN.md, the catalogue from course-catalogue.md, the palette from DESIGN.md → Build values.
The names kti_mother reads (P, BIG, NG, FIXED, TV, FONTS, _hex, _out, _hls, recolour_hex, recolour_rgba) stay literal.
"""
import colorsys, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks
import kti_cardart as ca

S = kb.site(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
FOLDER = S.product_dir_country              # "Belgium"
COUNTRY = "Belgium"
ADJ = "Belgian"
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
CONTACT = SITE + "/contact/"                # DOMAIN.md → Contact (341); no enquiry section (user, 2026-12-14)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"   # the source the Customized page 13623 links (no reviews page here)
ext = kb.ext
X = "ml"

# ---------------------------------------------------------------- palette (DESIGN.md → Build values)
_dm = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
D = {k: json.loads(v) for k, v in re.findall(r"^\| `(\w+)` \| `(.+?)` \|", _dm, flags=re.M)}
VARS, ROT, TONES = D["VARS"], D["ROT"], D["TONES"]
NAVY, AMBER = VARS["n"], VARS["a"]

# ---------------------------------------------------------------- courses (course-catalogue.md: the only source)
AREAS, COURSES = [], {}
for blk in re.split(r"^## ", open(os.path.join(HERE, "course-catalogue.md"), encoding="utf-8").read(), flags=re.M)[1:]:
    head_, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head_)
    if not m:
        continue
    desc = next(l for l in lines if l.strip() and not l.startswith("|"))
    rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines if l.startswith("| ") and "`" in l]
    cs = [dict(name=r[0], level=r[1], url=SITE + r[2].strip("`"), line=r[3]) for r in rows]
    assert len(cs) == int(m.group(2)), head_
    AREAS.append(dict(name=m.group(1), line=desc.strip(), courses=cs))
    for c in cs:
        COURSES[c["name"]] = c
N = len(COURSES)
assert N == 44 and len(AREAS) == 6, (N, len(AREAS))
C = COURSES.__getitem__
CITIES = [c.strip() for c in re.sub(r"\s*\([^)]*\)", "", S.field("cities").split(":", 1)[1]).split(",")]
MAP = kb.country_map(os.path.dirname(HERE))   # C/map/ (Tweaks 1: §11)
assert MAP.cities == ["Brussels", "Antwerp", "Ghent", "Bruges", "Leuven", "Liège"], MAP.cities
assert len(CITIES) == 25, len(CITIES)

# ---------------------------------------------------------------- photos (stand-ins: Media Library pictures no public page of the site shows, checked
# 2026-12-17 against the home, About, Contact, the three hubs, the Customized, course and Lunch Talk pages and 25 recent pages;
# the Belgium photos of the section map (13731, 13735, 13745) are on the course and Lunch Talk pages, layout-rules.md)
PHOTOS = {"IMG-01": ("2025/09/pexels-photo-1595385-1595385-scaled.jpg", 12224, 2560, 1707, "50% 40%"),   # §1 hero: a team round a meeting table
          "IMG-02": ("2025/09/pexels-photo-7433855-7433855-scaled.jpg", 12123, 2560, 1707, "55% 35%"),   # §11: three colleagues reviewing reports
          "IMG-03": ("2026/10/be-cct-band.webp", 13612, 2048, 336, "50% 60%")}                          # §21 CTA backdrop: the Grand-Place, Brussels


def pic(slot, cls="ml-img", hero=False):
    """A photo slot. D11: a 1×1 GIF on phones (≤767px), so it is not downloaded there (the hero too: it gives way to the
    copy on phones). Stand-in: data-standin (the final photos at Stage 4)."""
    src, mid, w, h, pos = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


# ---------------------------------------------------------------- line icons (the starter's, for the arrows, chevrons and ticks;
# kti_mother reads P for the domain's corporate mother page)
P = {
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "chart": '<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
 "msg": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 "msgs": '<path d="M14 9a2 2 0 0 1-2 2H6l-4 4V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2z"/><path d="M18 9h2a2 2 0 0 1 2 2v11l-4-4h-6a2 2 0 0 1-2-2v-1"/>',
 "cycle": '<path d="M21 12a9 9 0 0 0-15-6.7L3 8"/><path d="M3 3v5h5"/><path d="M3 12a9 9 0 0 0 15 6.7l3-2.7"/><path d="M16 16h5v5"/>',
 "crown": '<path d="M2 5l3 12h14l3-12-6 6-4-7-4 7z"/><path d="M5 21h14"/>',
 "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
 "compass": '<circle cx="12" cy="12" r="10"/><path d="M16.2 7.8l-2 6.4-6.4 2 2-6.4z"/>',
 "sprout": '<path d="M7 20h10"/><path d="M10 20c5.5-2.5.8-6.4 3-10"/><path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/><path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/>',
 "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 "building": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "star": '<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 "check": '<path d="M20 6L9 17l-5-5"/>',
 "checkc": '<path d="M22 11.1V12a10 10 0 1 1-5.9-9.1"/><path d="M22 4L12 14l-3-3"/>',
 "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "chevr": '<path d="M9 18l6-6-6-6"/>',
 "chevl": '<path d="M15 18l-6-6 6-6"/>',
 "quote": '<path d="M3 21c3 0 7-1 7-8V5c0-1.2-.8-2-2-2H4c-1.2 0-2 .8-2 2v6c0 1.2.8 2 2 2h3c0 3-2 5-4 5z"/><path d="M14 21c3 0 7-1 7-8V5c0-1.2-.8-2-2-2h-4c-1.2 0-2 .8-2 2v6c0 1.2.8 2 2 2h3c0 3-2 5-4 5z"/>',
 "cal": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "coffee": '<path d="M17 8h1a4 4 0 1 1 0 8h-1"/><path d="M3 8h14v9a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4z"/><path d="M6 2v2M10 2v2M14 2v2"/>',
 "layers": '<path d="M12 2L2 7l10 5 10-5z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/>',
 "trophy": '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6M18 9h1.5a2.5 2.5 0 0 0 0-5H18M4 22h16M10 14.7V17c0 .6-.5 1-1 1.2C7.8 18.8 7 20.2 7 22M14 14.7V17c0 .6.5 1 1 1.2 1.2.6 2 2 2 3.8M18 2H6v7a6 6 0 0 0 12 0z"/>',
 "swap": '<path d="M16 3l4 4-4 4M20 7H4M8 21l-4-4 4-4M4 17h16"/>',
 "alert": '<path d="M10.3 3.9L1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>',
 "bulb": '<path d="M9 18h6M10 22h4"/><path d="M15.1 14c.2-1 .7-1.7 1.4-2.5A4.6 4.6 0 0 0 18 8 6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/>',
 "search": '<circle cx="11" cy="11" r="8"/><path d="M21 21l-4.3-4.3"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>',
 "trend": '<path d="M22 7l-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
 "tree": '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3M12 12V8"/>',
 "cap": '<path d="M22 10L12 5 2 10l10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
 "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 7l-10 6L2 7"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "list": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
 "spark": '<path d="M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2z"/>',
 "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
}

BIG = {}   # no picture-card banners on this page


def BIGI(k, size=64):
    return ""


def L(name, size=18, sw=2.2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')


def _mix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * t + int(b[i:i + 2], 16) * (1 - t)):02X}" for i in (0, 2, 4))


def I(name, tone, size=40, bg="#fff"):
    """A Style D library icon (shared/icons, kti_cardart) in a tone of the rotation: g the tone, g2 a paler tone,
    d the colour behind it (its cut-outs)."""
    g = TONES[tone][0]
    return (f'<svg class="ml-ico" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, _mix(g, "#FFFFFF", .5), bg)}</svg>')


def tint(t):
    return TONES[t][1]


TV = {t: t for t in ("blue", "red", "purple", "green", "orange", "amber", "yellow", "teal")}
LVT = {"Foundation": "blue", "Intermediate": "orange", "Advanced": "purple"}   # the mock-ups' Course Level Guide


LVN = {"Foundation": 1, "Intermediate": 2, "Advanced": 3}


def lv(level):
    """A level chip: three rising bars, as many filled as the level (a small mark, not a library icon: 75 chips)."""
    t, n = LVT[level], LVN[level]
    bars = "".join(f'<rect x="{1 + k * 5}" y="{9 - k * 3}" width="3.4" height="{5 + k * 3}" rx="1" fill="currentColor" opacity="{1 if k < n else .3}"/>' for k in range(3))
    return f'<span class="ml-chip t-{t}"><svg width="14" height="14" viewBox="0 0 15 15" aria-hidden="true">{bars}</svg>{level}</span>'


def pill(text, t):
    return f'<span class="ml-pill t-{t}">{text}</span>'


def head(eye, h2, lead=None, center=False):
    return (f'<div class="ml-head{" ml-head--c" if center else ""}"><p class="ml-eye">{eye}</p><h2 class="ml-h2">{h2}</h2>'
            + (f'<p class="ml-lead">{lead}</p>' if lead else "") + "</div>")


def btn(href, text, cls="ml-btn"):
    label = f'{text}{L("arrow", 18)}'
    return f'<a class="{cls}" href="{href}">{label}</a>' if href.startswith("#") else ext(href, label, cls)


def band(icon, title, line, text, href, cream=False):
    """A card band (D8; user, 2026-12-17: every section foot with a line and a button): navy, an amber icon in a ring, a divider,
    white title + line, the amber button right; cream=True: §20's light strip with the navy button. 16px corners (U38), 2–3 sections apart (U39)."""
    ic, cls, bc = (I(icon, "blue", 40, "#FEF6EC"), "ml-band ml-band--c", "ml-btn") if cream else (I(icon, "amber", 34, NAVY), "ml-band", "ml-btn ml-btn--a")
    return (f'<div class="{cls}"><span class="ml-band__ic">{ic}</span>'
            f'<span class="ml-band__t"><b>{title}</b><span>{line}</span></span>{btn(href, text, bc)}</div>')


def ticks(items, cls="ml-ticks"):
    return f'<ul class="{cls}">' + "".join(f'<li>{L("check", 18, 3)}<span>{x}</span></li>' for x in items) + "</ul>"



H = []


def sec(sid, body, bg="w", cls=""):
    H.append(f'<section id="ml-{sid}" class="ml-section ml-bg-{bg}{(" " + cls) if cls else ""}"><div class="ml-wrap">{body}</div></section>')


def rows_ok(items, n):
    assert max(len(re.sub(r"&\w+;", "&", x)) for x in items) <= n, [x for x in items if len(x) > n]


# ================================================================ §1 HERO (T1 top: copy left on off-white, the photo right behind an amber curved edge;
# Columbia's hero mechanics (the panel over the photo's left edge, a rounded top corner, the foot flaring out, a layer
# 18px wider behind it) in the Belgium colours: the panel off-white, the layer amber; the fact strip at the hero's foot)
hfacts = [("cap", "blue", f"{N} Courses", f"{len(AREAS)} capability areas"), ("column-chart", "red", "All Levels", "New to senior leaders"),
          ("monitor", "purple", "3 Formats", "Onsite, virtual or blended"), ("people", "green", "Customised", "To your organisation")]
H.append(f'''<section id="ml-hero" class="ml-hero"><div class="ml-hero__ph" data-img="IMG-01"><div class="ml-hero__clip">{pic("IMG-01", "ml-hero__img", hero=True)}</div></div>
<div class="ml-hero__band" aria-hidden="true"></div><div class="ml-hero__panel" aria-hidden="true"></div>
<div class="ml-wrap ml-hero__in"><div class="ml-hero__copy">
<p class="ml-hero__eye">Leadership development for {ADJ} organisations</p>
<h1 class="ml-h1">Leadership Training Courses in <span class="ml-ul">{FOLDER}</span></h1>
<p class="ml-hero__sub">Build Better Leaders. Drive Real Business Results.</p>
<p class="ml-hero__p">Practical, high-impact leadership training for organisations in {COUNTRY}. Develop the mindsets, skills and behaviours your leaders need to lead people, drive performance and grow the business.</p>
<div class="ml-btns">{btn("#ml-catalogue", "Browse All Courses")}{ext(CONTACT, "Help Me Choose a Course", "ml-btn ml-btn--line")}</div></div></div>
<div class="ml-wrap ml-hero__fw"><ul class="ml-hfacts">{"".join(f'<li><span class="ml-sq t-{t}">{I(i, t, 30, tint(t))}</span><span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in hfacts)}</ul></div></section>''')

# ================================================================ §2 WHAT IS (T1 400–860: copy left, 2 × 2 tinted capability cards right with the icon left;
# the facts as Columbia's panel of 6 one-line mini-cards (card rule: fact lines one line), the link under it)
caps = [("mindset", "blue", "Lead Yourself", "Build self-awareness, focus and leadership discipline."),
        ("people", "red", "Lead a Team", "Set direction, align people and drive performance."),
        ("plant", "green", "Develop Others", "Coach, give feedback and build leadership capability in your team."),
        ("cycle", "purple", "Lead Change", "Guide people through change with clarity, confidence and impact.")]
facts = [("target", "red", "Best For", "Managers and emerging leaders"), ("trophy", "orange", "Common Goals", "Capability, engagement, results"),
         ("layers", "purple", "Learning Levels", "Foundation to Advanced"), ("hourglass", "blue", "Typical Duration", "Half a day to 5 days"),
         ("monitor", "green", "Delivery Options", "Onsite, virtual or blended"), ("gears", "orange", "Customisation", "Your context and goals")]
sec("what", f'''<div class="ml-what"><div class="ml-what__copy">{head("The foundation", "What Is Leadership Training for Organisations?")}
<p>Leadership training helps organisations in {COUNTRY} build confident, capable leaders who lead people, manage complexity and deliver results.</p>
<p>Practical tools for every level, from self-leadership to leading teams and change, for a stronger leadership bench.</p></div>
<ul class="ml-caps">{"".join(f'<li class="ml-card ml-cap t-{t}"><span class="ml-sq">{I(i, t, 30, "#fff")}</span><div><h3>{h}</h3><p>{q}</p></div></li>' for i, t, h, q in caps)}</ul></div>
<ul class="ml-facts">{"".join(f'<li class="t-{t}"><span class="ml-sq ml-sq--s">{I(i, t, 24, tint(t))}</span><span><b>{h}</b>{q}</span></li>' for i, t, h, q in facts)}</ul>
<p class="ml-more"><a class="ml-link" href="#ml-catalogue">Available courses: {N} courses across {len(AREAS)} capability <span class="ml-nw">areas{L("arrow", 18)}</span></a></p>''', "c")

# ================================================================ §3 PROBLEMS (T1 870–1270: 6 white cards, icon + tag, the problem, 2 lines, the slim
# course footer (Columbia Tweaks 2), rows on a subgrid; the navy card band)
probs = [("summit", "orange", "New Leaders", "blue", "New managers not knowing how to lead", "Build confidence and practical leadership skills to succeed in the role.", "Leadership Skills for New Managers"),
         ("people", "orange", "Team Performance", "orange", "Weak delegation and bottlenecks", "Delegate well, give your team ownership and free up time for higher-value work.", "Delegation and Empowerment"),
         ("chat", "red", "People Leadership", "red", "Poor or infrequent feedback", "Have more meaningful, constructive conversations that drive performance and growth.", "Coaching and Mentoring Skills"),
         ("shield-check", "green", "Accountability", "green", "Low ownership and accountability", "Create clarity, set expectations and build a stronger culture of accountability.", "Performance Management"),
         ("handshake", "purple", "Influence", "purple", "Difficulty influencing and getting buy-in", "Build influence, communicate with impact and bring key stakeholders on board.", "Leadership and Influence"),
         ("cycle", "orange", "Change Leadership", "orange", "Leading through change is challenging", "Gain the mindset, tools and skills to lead your team through change with clarity.", "Change Management and Leadership")]
def prob(i, t, tag, tt, q, line, c):
    return (f'<li class="ml-card ml-prob t-{t}"><div class="ml-prob__top"><span class="ml-sq">{I(i, t, 30, tint(t))}</span><span class="ml-pill ml-pill--u t-{tt}">{tag}</span></div>'
            f'<h3>{q}</h3><p>{line}</p>'
            + ext(C(c)["url"], f'<span class="ml-prob__l"><small>Recommended course</small><b>{c}</b></span><span class="ml-prob__go">{L("arrow", 16)}</span>', "ml-prob__c") + "</li>")
sec("problems", head("Solve real leadership challenges", "What Are You Trying to Fix in Your Team?",
                     "Pick the challenge that sounds most like your team today; each one points to a course that tackles it.")
    + f'<ul class="ml-g3 ml-probs">{"".join(prob(*p) for p in probs)}</ul>'
    + band("compass", "Not sure which course is right?", "Tell us your goals and we’ll recommend the best leadership training for your team.", "Get a Recommendation", CONTACT), "m")

# ================================================================ §4 FEATURED (T2 0–460: white cards, a tinted icon square left of the area tag and the
# title, 2 lines, a hairline, audience · level, "View Course →"; the whole card one link; parts on a subgrid)
feat = [("cap", "blue", "Leadership Foundations", "Foundations of Leadership", "Build the core mindsets, skills and confidence to lead people effectively.", "New &amp; aspiring leaders"),
        ("chat", "red", "Leadership Skills", "Leadership Communication", "Communicate with clarity and influence to build trust, align teams and drive action.", "All managers"),
        ("target", "purple", "Strategy &amp; Transformation", "Strategic Leadership", "Develop a strategic mindset, make better decisions and lead for long-term impact.", "Senior leaders"),
        ("cycle", "green", "Change &amp; Crisis", "Change Management and Leadership", "Lead and sustain change, bring people with you and build a more adaptable organisation.", "Managers &amp; change leaders"),
        ("people", "orange", "People &amp; Culture", "Inclusive Leadership", "Lead diverse teams, create belonging and draw on the strengths of every person.", "All leaders"),
        ("monitor", "blue", "Digital Leadership", "Leadership in Digital Transformation", "Lead through digital change, build digital capability and drive innovation in your team.", "Managers &amp; senior leaders")]
rows_ok([f[4] for f in feat], 90)
def fcard(i, t, tag, c, line, aud):
    inner = (f'<span class="ml-fc2__top"><span class="ml-sq">{I(i, t, 40, tint(t))}</span><span class="ml-fc2__tt"><span class="ml-pill ml-pill--u t-{t}">{tag}</span><b>{c}</b></span></span>'
             f'<small>{line}</small>'
             f'<span class="ml-fc2__f"><span class="ml-meta"><span>{I("people", t, 18)}{aud}</span><span>{I("column-chart", t, 18)}{C(c)["level"]}</span></span>'
             f'<span class="ml-go">View Course{L("arrow", 16)}</span></span>')
    return "<li>" + ext(C(c)["url"], inner, f"ml-card ml-fc2 t-{t}") + "</li>"
sec("featured", head("Featured courses", 'Six Leadership Programmes Organisations Choose <span class="ml-ul">Most</span>',
                     f"The courses organisations in {COUNTRY} ask for most, from first leadership steps to strategy and digital change.")
    + f'<ul class="ml-g3 ml-feats">{"".join(fcard(*f) for f in feat)}</ul>', "w")

# ================================================================ §5 CATALOGUE (user, 2026-12-17: Columbia's directory: the accordion, first open, one at a
# time; course cards 4-up with a simple banner (area tint, two soft circles, the area icon, the level chip); the mock-up's 6 areas)
AREA = [("cap", "blue"), ("people", "red"), ("target", "purple"), ("cycle", "green"), ("network", "orange"), ("layers", "purple")]
def ccard(c, t, i):
    return ("<li>" + ext(c["url"], f'<span class="ml-cc__ban">{I(i, t, 32, tint(t))}{lv(c["level"])}</span><b>{c["name"]}</b><small>{c["line"]}</small><span class="ml-cc__go">View course{L("arrow", 16)}</span>', "ml-cc")
            .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
acc = []
for k, a in enumerate(AREAS):
    i, t = AREA[k]
    op = k == 0
    acc.append(f'<li class="ml-area t-{t}{" is-open" if op else ""}"><h3 class="ml-area__h"><button type="button" class="ml-area__bar" id="ml-ab{k + 1}" '
               f'aria-expanded="{"true" if op else "false"}" aria-controls="ml-ap{k + 1}">{I(i, t, 36, "#fff")}'
               f'<span class="ml-area__n">{a["name"].replace("&", "&amp;")}<small>{a["line"]}</small></span>'
               f'<span class="ml-count">{len(a["courses"])} Courses</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></button></h3>'
               f'<div class="ml-area__p" id="ml-ap{k + 1}" role="region" aria-labelledby="ml-ab{k + 1}"{"" if op else " hidden"}>'
               f'<ul class="ml-ccs">{"".join(ccard(c, t, i) for c in a["courses"])}</ul></div></li>')
sec("catalogue", head("Browse all courses", "Explore Leadership Training by Capability",
                      f"{N} leadership courses across {len(AREAS)} capability areas. Open an area, then any course for its objectives, outline and delivery options.")
    + f'<ul class="ml-acc">{"".join(acc)}</ul>', "m")

# ================================================================ §6 PATHWAYS (T2 990–1310: 3 tinted-head cards, 3 numbered courses of the card's own level,
# no level chips (card rule, 2026-12-16); the Course Level Guide strip under them as Columbia's ladder)
paths = [("summit", "blue", "New &amp; Aspiring Leaders", "Build confidence, develop core leadership skills and get ready to lead a team.", "plant", "Foundation",
          ["Foundations of Leadership", "Building Your Leadership Identity", "Team Building for New Leaders"]),
         ("people", "green", "Established Managers", "Strengthen your leadership impact, drive performance and develop your people.", "column-chart", "Intermediate",
          ["Delegation and Empowerment", "Performance Management", "Coaching and Mentoring Skills"]),
         ("crown", "red", "Senior Leaders &amp; Executives", "Lead at scale, shape the future and drive lasting organisational change.", "rocket", "Advanced",
          ["Strategic Leadership", "Transformational Leadership", "Leadership in Digital Transformation"])]
for *_, level, cs in paths:
    assert all(C(c)["level"] == level for c in cs), (level, cs)
def path(i, t, h, p, fi, level, cs):
    rows = "".join(f'<li><span class="ml-num">{n}</span>' + ext(C(c)["url"], f'<span>{c}</span>{L("arrow", 16)}', "ml-path__c") + "</li>" for n, c in enumerate(cs, 1))
    return (f'<li class="ml-path t-{t}"><div class="ml-path__top"><span class="ml-sq">{I(i, t, 30, "#fff")}</span><h3>{h}</h3></div><p>{p}</p>'
            f'<span class="ml-focus">{I(fi, t, 20, _mix(TONES[t][0], tint(t), .22))}{level} Focus</span><ol>{rows}</ol></li>')
legend = [("plant", LVT["Foundation"], "Foundation", "Build core knowledge and essential skills"), ("column-chart", LVT["Intermediate"], "Intermediate", "Apply and deepen your leadership skills"),
          ("rocket", LVT["Advanced"], "Advanced", "Lead at greater scale and drive wider impact")]
sec("pathways", head("Learning paths", "Three Leadership Paths. Start at the Right Level.",
                     "Three starting points, matched to where your leaders are today. Each lists three courses of its level to begin with.")
    + f'<ul class="ml-g3 ml-paths">{"".join(path(*p) for p in paths)}</ul>'
    + '<div class="ml-ladder"><p class="ml-ladder__h"><b>Course Level Guide</b><span>How the three levels build on each other</span></p><ol>'
    + "".join(f'<li class="t-{t}"><span class="ml-sq ml-sq--s">{I(i, t, 24, tint(t))}</span><span><b>{n}</b>{d}</span></li>' for i, t, n, d in legend) + "</ol></div>", "c")

# ================================================================ §7 COMPARE (T3 0–430: tinted column heads with icons, row labels with icons; phones: 4 stacked cards)
cmp = [("Foundations of Leadership", "layers", "blue", "When you’re new to a leadership role or want to build a strong base.", "Build core leadership skills, mindset and practical tools.", "New and aspiring leaders across all functions."),
       ("Building Your Leadership Identity", "people", "red", "When you want to clarify your leadership style and lead with more confidence.", "Develop a clear, authentic leadership identity.", "Leaders who want to grow their confidence and presence."),
       ("Delegation and Empowerment", "plant", "green", "When you need to get more from your team and create greater ownership.", "Delegate well, build ownership and increase your impact.", "Team leaders and managers building a more autonomous team."),
       ("Strategic Leadership", "cycle", "purple", "When you’re ready to think bigger and drive organisation-wide change.", "Strengthen strategic thinking and lead long-term change.", "Experienced leaders, senior managers and future executives.")]
RQ = [("column-chart", "blue", "Level"), ("calendar", "blue", "When to Choose"), ("target", "red", "Main Purpose"), ("people", "orange", "Best For")]
def cval(k, c, when, purpose, best):
    return [lv(C(c)["level"]), when, purpose, best][k]
thead = '<tr><th scope="col" class="ml-cmp__corner"><span class="ml-sr">Course</span></th>' + "".join(
    f'<th scope="col" class="t-{t}">' + ext(C(c)["url"], f'{I(i, t, 34, tint(t))}<span>{c}</span>') + "</th>" for c, i, t, *_ in cmp) + "</tr>"
tbody = "".join(f'<tr><th scope="row"><span class="ml-rl">{I(ri, rt, 24, "#F1F5FB")}{rk}</span></th>' + "".join(f"<td>{cval(k, c, *v)}</td>" for c, i, t, *v in cmp) + "</tr>"
                for k, (ri, rt, rk) in enumerate(RQ))
cards = "".join(f'<li class="ml-card ml-cmpc t-{t}">' + ext(C(c)["url"], f'{I(i, t, 34, tint(t))}<b>{c}</b>', "ml-cmpc__h") + "<dl>"
                + "".join(f"<div><dt>{rk}</dt><dd>{cval(k, c, *v)}</dd></div>" for k, (_, _, rk) in enumerate(RQ)) + "</dl></li>" for c, i, t, *v in cmp)
sec("compare", head("Compare &amp; choose", "Compare Popular Courses", "Four of our most requested leadership courses side by side, to help you shortlist the right one.")
    + f'<div class="ml-cmp"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="ml-cmpcs">{cards}</ul>', "w")

# ================================================================ §8 JOURNEY (T3 460–820: 5 tinted step cards under numbered dots on a line, left; the
# Outcomes panel right, 6 ticks written as aims)
# Tweaks 1 (user, 2026-12-17): every step line ≤3 lines, no empty space at the card foot; the numbered dots sit inside the
# cards so the cards and the Outcomes panel share their top and bottom edges
steps = [("mindset", "blue", "Understand", "Build self-awareness and see your impact."),
         ("tools", "red", "Use", "Apply practical tools in your daily work."),
         ("people", "green", "Manage", "Lead your team and set clear direction."),
         ("layers", "purple", "Govern", "Decide well and build accountability."),
         ("rocket", "orange", "Transform", "Lead change and help the business grow.")]
outs = ["Stronger managers across the organisation", "More confident and capable leaders", "Problems addressed earlier and better",
        "Higher team engagement and retention", "A clearer link to business goals", "Clearer decisions and shared priorities"]
rows_ok(outs, 44)
sec("journey", head("Your development journey", "From Leading Yourself to Leading the Organisation",
                    "Five steps that build leadership capability, from self-awareness to leading change across the organisation.")
    + '<div class="ml-jgrid"><ol class="ml-jsteps2">' + "".join(f'<li class="t-{t}"><span class="ml-js__dot">{n}</span>{I(i, t, 48, tint(t))}<h3>{h}</h3><p>{p}</p></li>'
                                                          for n, (i, t, h, p) in enumerate(steps, 1)) + "</ol>"
    + f'<div class="ml-panel"><p class="ml-panel__h">{I("target", "blue", 34, "#E2EEFB")}<span><b>Outcomes</b><small>What the programmes aim for</small></span></p>{ticks(outs, "ml-ticks ml-ticks--box")}</div></div>', "m")

# ================================================================ §9 SKILLS (T3 850–1220: 6 white cards 3-up, icon left, a level chip over the title; the navy band)
# Tweaks 1 (user, 2026-12-17): an SVG banner across the top of every card in its level's colour (Foundation light blue,
# Intermediate amber, Advanced purple) with the icon in it; every line ≤2 lines (≤80 characters)
skills = [("mindset", "Self-Leadership", "Manage your mindset, build resilience and lead by example.", "Foundation"),
          ("gears", "Practical Application", "Turn leadership ideas into practical actions in your daily work.", "Foundation"),
          ("bulb", "Critical Thinking", "Analyse situations, challenge assumptions and decide on evidence.", "Intermediate"),
          ("people", "Collaboration", "Bring people together, build trust and achieve more as a team.", "Intermediate"),
          ("plant", "Responsible Leadership", "Lead with integrity, make a positive impact and act sustainably.", "Intermediate"),
          ("cycle", "Innovation Mindset", "Stay curious, try new approaches and turn ideas into improvements.", "Advanced")]
assert max(len(p) for _, _, p, _ in skills) <= 80
def sbanner(icon, t, size=44, cls="ml-sb"):
    """A card's top banner (Tweaks 1): the tone's soft gradient (CSS), an abstract pattern in inline SVG (two soft circles,
    a dot grid, a wave line, all currentColor), the Style D icon on a white disc at the left."""
    dots = "".join(f'<circle cx="{196 + 12 * x}" cy="{16 + 12 * y}" r="1.8"/>' for x in range(4) for y in range(3))
    return (f'<div class="{cls} t-{t}" aria-hidden="true"><svg class="ml-sb__bg" viewBox="0 0 320 80" preserveAspectRatio="xMaxYMid slice" focusable="false">'
            f'<circle cx="292" cy="8" r="50" fill="currentColor" opacity=".13"/><circle cx="246" cy="82" r="30" fill="currentColor" opacity=".09"/>'
            f'<g fill="currentColor" opacity=".28">{dots}</g>'
            f'<path d="M0 64C60 50 110 78 170 62S280 44 320 56" fill="none" stroke="currentColor" stroke-width="2" opacity=".2"/></svg>'
            f'<span class="ml-sb__ic">{I(icon, t, size, "#fff")}</span></div>')
sec("skills", head("Key skills &amp; capabilities", "What Stronger Leadership Looks Like in Practice", "Six capabilities our courses build, from leading yourself to leading new ideas.")
    + '<ul class="ml-g3">' + "".join(f'<li class="ml-skill ml-skill--b t-{LVT[l]}">{sbanner(i, LVT[l])}<div class="ml-skill__b">{lv(l)}<h3>{h}</h3><p>{p}</p></div></li>' for i, h, p, l in skills) + "</ul>"
    + band("compass", "From Knowledge to Capability.", "Build the skills, behaviours and confidence to lead real change in your organisation.", "Explore Leadership Courses", "#ml-catalogue"), "w")

# ================================================================ §10 APPLICATIONS (T4 0–530: 6 white cards, a tinted icon square + the function, 4 one-line
# ticks; a centred navy button (a button alone: a plain row, U39 next to §9's band))
apps = [("people", "blue", "Human Resources", ["Lead people through change", "Build a positive, inclusive culture", "Hold better performance conversations", "Grow future leaders"]),
        ("coins", "orange", "Finance", ["Lead with clarity as things change", "Align stakeholders on priorities", "Build an accountable team", "Handle pressure with confidence"]),
        ("column-chart", "purple", "Sales &amp; Marketing", ["Lead and motivate commercial teams", "Collaborate across functions", "Communicate with impact", "Stay focused on goals"]),
        ("gears", "green", "Operations", ["Lead continuous improvement", "Raise ownership and accountability", "Solve problems, remove barriers", "Drive efficiency and quality"]),
        ("headset", "red", "Customer Service", ["Lead an engaged, customer-led team", "Handle hard situations calmly", "Build a resilient service culture", "Turn feedback into improvement"]),
        ("target", "purple", "Leadership &amp; Strategy", ["Set direction and shared alignment", "Make better, faster decisions", "Lead change and growth", "Build a future-ready bench"])]
rows_ok([x for *_, b in apps for x in b], 38)
sec("applications", head("Workplace applications", "Leadership Is Used Across Every Function",
                         "Leadership skills make a real difference in every area of your organisation. See how teams across key functions use leadership training to work better, solve problems and drive results.")
    + '<ul class="ml-g3 ml-apps">' + "".join(f'<li class="ml-card ml-app t-{t}"><div class="ml-app__h"><span class="ml-sq">{I(i, t, 30, tint(t))}</span><h3>{h}</h3></div>{ticks(b)}</li>' for i, t, h, b in apps) + "</ul>"
    + f'<div class="ml-centre">{ext(CONTACT, "Discuss Your Use Cases" + L("arrow", 18), "ml-btn")}</div>', "c")

# ================================================================ §11 IN BELGIUM (T4 560–1040: 2 × 2 white cards left with the 2 fact tiles under them; the photo
# right behind an amber curved edge; phones: no photo)
loc = [("factory", "blue", "Industry-Relevant Examples", f"Use cases and scenarios drawn from {ADJ} workplaces."),
       ("people", "red", "Leading Across Cultures", "Leadership skills for diverse, multilingual and hybrid teams."),
       ("map-pin", "green", "Local Business Context", f"The specific challenges and opportunities of the {ADJ} market."),
       ("network", "purple", "Regional Reach", "Flanders, Wallonia and Brussels, onsite in your city or live online.")]
sec("local", head(f"Built for {ADJ} workplaces", f"Leadership Development in {COUNTRY}",
                  f"Practical, relevant and tailored to the realities of {ADJ} organisations: established leadership approaches combined with local insight, culture and business context.")
    + '<div class="ml-loc3"><div class="ml-loc3__l"><ul class="ml-loc2__l">' + "".join(f'<li class="t-{t}"><span class="ml-sq">{I(i, t, 30, tint(t))}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, t, h, p in loc) + "</ul>"
    + f'<div class="ml-loc3__facts"><p class="ml-fact ml-fact--t t-orange">{I("cap", "orange", 48, tint("orange"))}<span><b>{N}</b>Leadership Courses</span></p>'
      f'<p class="ml-fact ml-fact--t t-purple">{I("map-pin", "purple", 48, tint("purple"))}<span><b>{len(CITIES)}</b>Cities across {COUNTRY}</span></p></div></div>'
    # Tweaks 1 (user, 2026-12-17): the photo and its amber curved frame replaced by the country map (C/map/, one map for every
    # product) on a white panel as tall as the cards and fact tiles; pins on the 6 key cities, Brussels in amber
    + f'<div class="ml-loc3__r ml-mapp"><div class="ml-mapp__m">{MAP.svg("ml-kmap", label=f"Map of {COUNTRY} showing {MAP.sentence()}")}</div>'
      f'<p class="ml-mapp__k"><span class="ml-mapp__a">Brussels</span><span class="ml-mapp__b">Key cities</span><span>{len(CITIES)} cities, onsite or live online</span></p></div></div>', "m")

# ================================================================ §12 DELIVERY (T4 1060–1400: 5 step cards with tinted icon heads and arrows, left; "What You
# Can Expect" panel right (7 ticks); the reply promise lives in the FAQ (content-rules: one fact, one place))
# Tweaks 1 (user, 2026-12-17: "must use the same 'How Training Is Delivered' section as the … Colombia page"): Columbia's §12
# as signed off (its Tweaks 2 and 4): the 5 steps as a timeline across the content width (numbered dots on a dashed line,
# icon, title, line), then "What You Can Expect" as a full-width panel (title left, 8 one-line ticks, 4 + 4); localised:
# step 3 names Belgium, and Columbia's reply promise (here in the FAQ: one fact, one place) is the 25 cities
dsteps = [("people", "green", "Understand Your Needs", "A focused conversation about your goals, context and leadership priorities."),
          ("target", "orange", "Design the Solution", "We shape the programme, format and approach for your teams."),
          ("calendar", "blue", "Deliver the Training", f"Engaging, practical, business-relevant learning, onsite in {COUNTRY} or live online."),
          ("column-chart", "purple", "Apply &amp; Embed", "Tools, team activities and on-the-job application turn learning into action."),
          ("cycle", "teal", "Evaluate &amp; Grow", "Review progress and agree the next steps for lasting results.")]
expect = ["A clear, tailored training plan", "Practical learning for real business needs", "Onsite, live online or blended delivery", "Tools for on-the-job application",
          "Clear goals and ways to track progress", f"Onsite in {len(CITIES)} cities across {COUNTRY}", "Examples drawn from your workplace", "Facilitators matched to your sector"]
assert len(expect) == 8 and max(map(len, expect)) <= 44
sec("delivery", head("From first call to follow-up", "How Training Is Delivered", "Five steps from understanding your needs to measuring progress.")
    + '<ol class="ml-tl">' + "".join(f'<li class="t-{t}"><span class="ml-tl__n">{n}</span><span class="ml-sq">{I(i, t, 30, tint(t))}</span><h3>{h}</h3><p>{p}</p></li>'
                                     for n, (i, t, h, p) in enumerate(dsteps, 1)) + "</ol>"
    + f'<div class="ml-exp"><p class="ml-exp__h"><span class="ml-sq t-blue">{I("clipboard", "blue", 30, tint("blue"))}</span><span><b>What You Can Expect</b>In every programme, from the first call</span></p>{ticks(expect)}</div>', "w")

# ================================================================ §13 FORMATS (T5 0–590: the table across the width, a tinted icon square on each format,
# delivery chips, 2 benefit ticks; stacked on phones; no prices; the navy band)
fmts = [("coffee", "blue", "Lunch &amp; Learn", "60–90 minutes", "Awareness, inspiration and a focused topic", "ov", ["Quick and easy to organise", "Good for starting a topic"]),
        ("calendar", "red", "Half-Day", "3–4 hours", "Targeted skill building or team alignment", "ovb", ["Focused and practical", "Little time away from work"]),
        ("calendar", "purple", "1-Day", "1 full day", "Core leadership skills and hands-on practice", "ovb", ["Insight, tools and practice", "Takeaways to use at once"]),
        ("calendar", "green", "2-Day", "2 consecutive days", "Deeper learning, behaviour change and team development", "ob", ["More time for practice", "Longer-lasting habits"]),
        ("layers", "orange", "Multi-Session", "3–6 sessions over weeks", "Sustained development and real behaviour change", "vb", ["Skills built over time", "Practice between sessions"]),
        ("tools", "red", "Custom Pathway", "Half a day to 6+ days", "Specific organisational goals, roles or leadership levels", "ovb", ["Fitted to your priorities", "Built around your context"])]
DL = {"o": f"Onsite in {COUNTRY}", "v": "Virtual (live online)", "b": "Blended"}
trs = "".join(f'<tr><th scope="row"><span class="ml-fmt__n"><span class="ml-sq ml-sq--xs t-{t}">{I(i, t, 22, tint(t))}</span>{f}</span></th><td>{du}</td><td>{bf}</td>'
              f'<td><span class="ml-dl">{"".join(f"<span>{DL[k]}</span>" for k in d)}</span></td><td>{ticks(kb_, "ml-ticks ml-ticks--s")}</td></tr>'
              for i, t, f, du, bf, d, kb_ in fmts)
fh = [("layers", "blue", "Format"), ("clock", "blue", "Duration"), ("people", "orange", "Best For"), ("monitor", "green", "Delivery Options"), ("spark" if "spark" in ca.ICONS else "star", "purple", "Key Benefits")]
sec("formats", head("Programme formats &amp; duration", "Choose the Format That Fits Your Team.", "Six ways to run leadership training, from a lunchtime session to a custom pathway.")
    + '<div class="ml-fmt"><table><thead><tr>' + "".join(f'<th scope="col"><span class="ml-fmt__hh">{I(i, t, 22, "#E2EEFB")}{h}</span></th>' for i, t, h in fh) + f'</tr></thead><tbody>{trs}</tbody></table></div>'
    + band("compass", "Help Me Choose the Right Format.", "Tell us your goals, team size and timeline, and we’ll suggest the best option.", "Help Me Choose a Format", CONTACT), "o")

# ================================================================ §14 STANDARD VS CUSTOMISED (T5 610–1060: 2 lists (blue ticks / red ticks), the 5 tinted
# pills with icons, the centred outline button → the Customized page)
std = ["A high-quality leadership foundation", "Practical tools, methods and frameworks", "Evidence-based, business-relevant content",
       "A consistent learning experience", "The same course structure for every group"]
cus = ["The focus areas and learning priorities", "Real-life examples, cases and challenges", "Exercises and application to your context",
       "The format, duration and delivery mix", "Your terms, tools and processes"]
rows_ok(std + cus, 46)
five = [("target", "red", "Contextualise"), ("people", "purple", "Personalise"), ("map-pin", "green", "Localise"), ("chain", "orange", "Align"), ("column-chart", "blue", "Measure")]
sec("custom", head("Standard vs customised", "A Proven Core. Adapted to Your Organisation.", "Run a course as it is, or let us shape it around your organisation.")
    + f'<div class="ml-std"><div class="ml-list ml-list--g"><p class="ml-list__h">{I("layers", "blue", 36, "#E2EEFB")}<b>What Stays Standard</b></p>{ticks(std, "ml-ticks ml-ticks--b")}</div>'
      f'<div class="ml-list ml-list--o"><p class="ml-list__h">{I("toggle", "red", 36, "#FCE4E6")}<b>What We Customise</b></p>{ticks(cus, "ml-ticks ml-ticks--r")}</div></div>'
    + '<ul class="ml-five2">' + "".join(f'<li class="t-{t}">{I(i, t, 36, tint(t))}<b>{h}</b></li>' for i, t, h in five) + "</ul>"
    + f'<div class="ml-centre">{ext(CUSTOM, "Discuss Customised Training" + L("arrow", 18), "ml-btn ml-btn--line")}</div>', "m")

# ================================================================ §15 FACILITATORS (T5 1080–1400: 6 white tiles 6-up, a large coloured icon over a 2-line title;
# the line under them; no button (U39: §13's band two sections up))
facs = [("cap", "blue", "Subject<br>Expertise"), ("trophy", "orange", "Leadership<br>Experience"), ("factory", "purple", "Industry<br>Relevance"),
        ("people", "green", "Audience<br>Fit"), ("monitor", "blue", "Delivery<br>Style"), ("target", "red", "Programme<br>Alignment")]
sec("facilitators", head("Facilitator matching", "The Right Expertise for the Programme", "Every programme is led by a facilitator chosen for your leaders, your sector and your goals.")
    + '<ul class="ml-g6">' + "".join(f'<li class="ml-card ml-ftile t-{t}">{I(i, t, 56, "#fff")}<h3>{h}</h3></li>' for i, t, h in facs) + "</ul>"
    # Tweaks 1 (user, 2026-12-17): the closing line as a banner card in the navy of the card bands, an amber icon left
    + f'<div class="ml-fband"><span class="ml-fband__ic">{I("people", "amber", 30, NAVY)}</span><p>Facilitators are matched to the programme’s objectives, the participants and your organisation’s context.</p></div>', "w")

# ================================================================ §16 TESTIMONIALS (T6 0–540: 3 quote cards; the mock-up's reviewers, stars, course chips and
# statistics are invented: the 3 knowlesti.sg reviews the Customized page 13623 quotes, word for word (read 2026-12-17; Q4); logos 200×200)
revs = [("Yes, the communication strategies are practical enough to be used immediately in our everyday project work.", "Gammon Construction", "2026/11/be-cct-review-gammon-construction-logo.webp", "blue"),
        ("Yes, definitely. because it offers highly practical insights that help you navigate your role and better manage relationships within your team.", "School of the Arts Singapore", "2026/11/be-cct-review-school-of-the-arts-singapore-logo.webp", "red"),
        ("Yes, since it covers highly practical communication techniques that you can use immediately in your daily customer interactions.", "Alexandra Hospital", "2026/11/be-cct-review-alexandra-hospital-logo.webp", "green")]
sec("testimonials", head("Testimonials", "What Participants Say", "Written feedback from organisations we have trained, published word for word on our reviews page.")
    + '<ul class="ml-g3">' + "".join(f'<li class="ml-quote t-{t}"><span class="ml-qm" aria-hidden="true">“</span><blockquote><p>{q}</p></blockquote>'
                                     f'<p class="ml-quote__by"><img src="{UP}{logo}" alt="{who} logo" width="200" height="200" loading="lazy" decoding="async"><b>{who}</b></p></li>' for q, who, logo, t in revs) + "</ul>"
    + f'<p class="ml-more ml-more--l">{ext(REVIEWS, "Read All Reviews" + L("arrow", 18), "ml-link")}</p>', "o")

# ================================================================ §17 PRACTICE (T6 560–1020: 3 example programmes, a tinted head (Style D icon, sector, subline),
# 4 icon rows; no head counts, no claimed results (Q5))
# Tweaks 1 (user, 2026-12-17): every head line 1 line, every row ≤2 lines (2-line clamp, each row 2 lines tall), so the
# three cards match in structure and height
cases = [("monitor", "blue", "Technology Organisation", "Building leadership for rapid growth",
          "New managers struggling to lead during fast team growth.", "First-time and recently appointed managers.",
          "A blended programme on core leadership, people skills and delegation.", "Build manager confidence, clearer direction and team performance."),
         ("database", "red", "Financial Services", "Better collaboration and accountability",
          "Siloed teams and unclear accountability slowing decisions.", "Team leaders and department heads.",
          "A targeted programme on collaboration, influence and change.", "Better cross-team work, faster decisions, more ownership."),
         ("factory", "green", "Manufacturing", "Developing a strong leadership pipeline",
          "Too few ready leaders for key roles and succession.", "High-potential employees and emerging leaders.",
          "A structured track in leadership, business acumen and change.", "A stronger internal pipeline and resilience in operations.")]
assert max(len(c[3]) for c in cases) <= 40 and max(len(v) for c in cases for v in c[4:]) <= 70
CR = [("target", "red", "Challenge"), ("people", "orange", "Audience"), ("plant", "green", "Solution"), ("rocket", "purple", "Designed to")]
def case(i, t, h, sub, *vals):
    return (f'<li class="ml-case2 t-{t}"><div class="ml-case2__h">{I(i, t, 48, tint(t))}<span><h3>{h}</h3><small>{sub}</small></span></div><dl>'
            + "".join(f'<div>{I(ri, rt, 26)}<span><dt>{rk}:</dt> <dd>{v}</dd></span></div>' for (ri, rt, rk), v in zip(CR, vals)) + "</dl></li>")
sec("practice", head("Training in practice", "How Leadership Development Solves Real Problems",
                     f"Example programmes: how our leadership training can be shaped for organisations in {COUNTRY}. Illustrations, not client results.")
    + '<ul class="ml-g3">' + "".join(case(*c) for c in cases) + "</ul>", "c")

# ================================================================ §18 INSIGHTS (T6 1050–1400: 5 small white cards 5-up, a tinted icon square, title, line; no links)
ins = [("summit", "orange", "What New Managers Usually Get Wrong", "Common pitfalls for new managers and how to avoid them from the start."),
       ("people", "green", "Leadership vs Management", "The key differences, why both matter and how to find the right balance."),
       ("cycle", "purple", "Why Delegation Fails", "Why delegation often doesn’t work, and how to make it stick."),
       ("column-chart", "red", "Measuring Leadership Development", "Practical ways to track progress, impact and business results."),
       ("layers", "blue", "Building Leadership Capability at Scale", "How to develop leaders across teams and locations, consistently.")]
sec("insights", head("Insights", "Leadership Insights for HR and Business Leaders", f"Ideas we use when planning leadership programmes with organisations in {COUNTRY}.")
    # Tweaks 1 (user, 2026-12-17): the icon square → a small SVG banner across the card top in the card's colour, the icon in
    # it; titles whole, ≤2 lines ("How to Measure Leadership Development" ran to 3: "Measuring …"); lines clamped to 3
    + '<ul class="ml-g5">' + "".join(f'<li class="ml-card ml-ins t-{t}">{sbanner(i, t, 34, "ml-sb ml-sb--s")}<h3>{h}</h3><p>{p}</p></li>' for i, t, h, p in ins) + "</ul>", "m")

# ================================================================ §19 RELATED (T7 0–290: 6 tinted cards 3-up, icon left, title, line, arrow right; one fixed size)
# → the corporate hub 4314's category tabs (#elementor-tab-title-…, read 2026-12-17; Q7); the brochure band dropped (Q8)
rel = [("people", "blue", "Organisational Skills", "Plan, prioritise and organise work for yourself and your team.", 1379),
       ("chat", "red", "Communication Skills", "Communicate with clarity, influence and impact at every level.", 1372),
       ("heart", "green", "Personal Development Skills", "Build self-awareness, empathy and stronger working relationships.", 13710),
       ("cycle", "purple", "Problem Solving Skills", "Analyse problems and make better decisions with confidence.", 13711),
       ("handshake", "orange", "Conflict Resolution &amp; Mediation", "Resolve disagreements and reach agreements that work.", 1373),
       ("org-chart", "blue", "Teamwork &amp; Collaboration Skills", "Build trust, cooperation and shared goals across teams.", 13714)]
sec("related", head("Related topics", "Build Connected Capabilities", "Explore related training areas for a broader leadership development journey for your people and organisation.")
    + '<ul class="ml-g3">' + "".join("<li>" + ext(f"{HUB}#elementor-tab-title-{tab}", f'{I(i, t, 44, tint(t))}<span class="ml-rel2__t"><b>{h}</b><small>{p}</small></span><span class="ml-rel2__go">{L("arrow", 20)}</span>', f"ml-rel2 t-{t}") + "</li>"
                                     for i, t, h, p, tab in rel) + "</ul>", "w")

# ================================================================ §20 FAQ: exactly 10, two columns of five, no group heads (the mock-up's 4 groups give the order;
# 2 of its 12 dropped, Q in section-map.md); the cream "Still have a question?" card band
FAQS = [("What is leadership training?", "A structured development programme that builds the mindset, skills and behaviours needed to lead people, drive performance and lead change in your organisation."),
        ("What are the key benefits of leadership training?", "Leaders who communicate clearly, delegate well, coach their people and make sound decisions. The courses aim for stronger teams, better performance conversations and readiness for change."),
        ("Who is leadership training designed for?", "Anyone who leads people or work: new and aspiring leaders, established managers and team leaders, and senior leaders. Each course is marked Foundation, Intermediate or Advanced, so every group gets the right depth."),
        ("How do I choose the right leadership course?", "Start with the challenge you want to fix and the level of your leaders. Tell us about your team and goals, and we’ll recommend the course, level and format that fit."),
        ("Can the training be tailored to our organisation?", "Yes. The examples, case studies, exercises and focus areas can reflect your industry, your goals and the challenges your leaders face."),
        ("What is the difference between onsite, virtual and blended training?", f"Onsite training runs at your offices or a venue of your choice in {COUNTRY}; virtual sessions run live online for teams in different places; blended programmes combine the two."),
        (f"Why choose your leadership training in {COUNTRY}?", f"We deliver onsite in {len(CITIES)} cities across {COUNTRY}, including {', '.join(CITIES[:4])} and {CITIES[5]}, or live online, with facilitators matched to your sector and goals and {N} courses to choose from."),
        ("How much does leadership training cost?", "It depends on the format, the number of participants and how much customisation you need. After a short conversation about your goals, we send a tailored proposal."),
        ("How long do the courses take?", "From half a day to five days. Longer programmes can run as several sessions over a few weeks, so people can practise at work between them."),
        ("How do we book a course or discuss our needs?", "Send us a message through our Contact page with your goals, team size and preferred dates. We reply within 1 working day.")]
assert len(FAQS) == 10
def faq(n, q, a):
    return (f'<details class="ml-faq" name="ml-faq"><summary><span class="ml-faq__n">{n:02d}</span><span class="ml-faq__q">{q}</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></summary>'
            f'<div class="ml-faq__a"><p>{a}</p></div></details>')
sec("faq", head("FAQ", "Leadership Training Questions, Answered", f"Find quick answers to common questions about our leadership training courses in {COUNTRY}.")
    + '<div class="ml-faqs">' + "".join('<div class="ml-faqcol">' + "".join(faq(n, q, a) for n, (q, a) in enumerate(FAQS[k:k + 5], k + 1)) + "</div>" for k in (0, 5)) + "</div>"
    + band("chat", "Still have a question?", "Our team is here to help: get in touch and we’ll be happy to advise you.", "Ask Us Anything", CONTACT, cream=True), "m")

# ================================================================ §21 CTA (T7 1040–1340: a full-width navy band (never a card) over the Grand-Place backdrop,
# centred copy, 3 points (no invented counts), white + amber buttons, the 4 service points on its foot)
cpts = [("cap", f"{N} Leadership Courses"), ("target", "Practical &amp; Relevant"), ("people", "Experienced Facilitators")]
svc = [("clock", "Fast Response"), ("gears", "Tailored Recommendations"), ("monitor", "Flexible Delivery"), ("headset", "End-to-End Support")]
H.append(f'''<section id="ml-cta" class="ml-cta3"><div class="ml-cta3__ph" data-img="IMG-03">{pic("IMG-03", "ml-cta3__img")}</div>
<div class="ml-wrap ml-cta3__in"><p class="ml-eye ml-eye--w ml-eye--c">Your next step</p>
<h2 class="ml-h2">Build Stronger Leaders Across Your Organisation</h2>
<p class="ml-cta3__p">Let us help you identify the right programme, level and delivery format to build the leadership capabilities your business needs in {COUNTRY}.</p>
<ul class="ml-cpts">{"".join(f'<li>{I(i, "amber", 30, NAVY)}<b>{h}</b></li>' for i, h in cpts)}</ul>
<div class="ml-btns">{ext(HUB, "Explore Our Corporate Training Courses" + L("arrow", 18), "ml-btn ml-btn--w")}{ext(CONTACT, "Get a Recommendation" + L("arrow", 18), "ml-btn ml-btn--a")}</div></div>
<div class="ml-cta3__foot"><div class="ml-wrap"><ul class="ml-svc">{"".join(f'<li>{I(i, "amber", 30, "#101E3C")}<b>{h}</b></li>' for i, h in svc)}</ul></div></div></section>''')
ORDER = [re.search(r'id="ml-(\w+)"', h).group(1) for h in H]
assert ORDER == ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
                 "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"], ORDER

# ================================================================ CSS (one literal: kti_mother reads NG for the domain's corporate mother page)
NG = r"""
.ml-page{--ink:#06081F;--mut:#4B5563;--line:#E6E8EE;--off:#F9F8F9;--mint:#EDF4FC;--cream:#FCF5EE;--yl:#F5AD3A;--yd:#E89A1E;--gr:#192A4A;--gr2:#22375E;--pb:#E2EEFB;--pbt:#095CD9;background:#fff;color:var(--ink);font-family:'Inter',system-ui,sans-serif}
.ml-page .t-blue{--c:#095CD9;--t:#E2EEFB}.ml-page .t-red{--c:#F55451;--t:#FCE4E6}.ml-page .t-purple{--c:#7C4DDB;--t:#EAD9FD}.ml-page .t-green{--c:#1E9E57;--t:#DBF4E1}
.ml-page .t-orange{--c:#F6A11F;--t:#FCE7C6}.ml-page .t-amber{--c:#F5AD3A;--t:#FAEEE3}.ml-page .t-yellow{--c:#D98A00;--t:#FCEBD0}.ml-page .t-teal{--c:#14A3A1;--t:#DFF3F2}
.ml-page .ml-section{padding:76px 0;scroll-margin-top:80px}
.ml-page .ml-bg-w{background:#fff}.ml-page .ml-bg-o{background:var(--off)}.ml-page .ml-bg-m{background:var(--mint)}.ml-page .ml-bg-c{background:var(--cream)}
.ml-page .ml-wrap{max-width:1240px;margin:0 auto;padding:0 32px}
.ml-page .ml-head{max-width:820px;margin:0 0 34px}
.ml-page .ml-head--c{margin-left:auto;margin-right:auto;text-align:center}
.ml-page .ml-eye{display:flex;align-items:center;gap:10px;margin:0 0 12px;font-size:12.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--gr)}
.ml-page .ml-eye::before{content:"";width:28px;height:4px;border-radius:2px;background:var(--yl);flex:none}
.ml-page .ml-eye--w{color:#fff}
.ml-page h2.ml-h2{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important;font-weight:800!important;font-size:clamp(28px,3.1cqi,42px)!important;line-height:1.1!important;letter-spacing:.005em;text-transform:uppercase!important;color:#071439!important;margin:0 0 12px!important}
.ml-page .ml-lead{font-size:17.5px;line-height:1.6;color:var(--mut);margin:0}
.ml-page h3{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important;font-weight:800!important;color:#071439!important;font-size:19px!important;line-height:1.25!important;margin:0 0 6px!important;text-transform:none!important}
.ml-page p{color:var(--mut)}
.ml-page .ml-ico{flex:none}
.ml-page li,.ml-page .ml-card,.ml-page .ml-g3>li>a{min-width:0}
/* buttons */
.ml-page .ml-btns{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}
.ml-page .ml-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:13px 26px;border-radius:999px;background:var(--yl);color:#111!important;font-weight:800;font-size:16.5px;box-shadow:0 8px 18px -10px rgba(200,120,0,.7);transition:transform .2s ease,background .2s ease,box-shadow .2s ease}
.ml-page .ml-btn:hover{background:var(--yd);transform:translateY(-2px);box-shadow:0 14px 24px -12px rgba(200,120,0,.8)}
.ml-page .ml-btn--wline{background:transparent;color:#fff!important;border:2px solid rgba(255,255,255,.9);box-shadow:none}
.ml-page .ml-btn--wline:hover{background:#fff;color:var(--gr)!important}
.ml-page .ml-link{display:inline-flex;align-items:center;gap:8px;color:var(--gr);font-weight:700;font-size:16.5px;border-bottom:2px solid var(--yl);padding-bottom:2px}
.ml-page .ml-link:hover{color:#071439}
.ml-page .ml-centre{display:flex;flex-direction:column;align-items:center;gap:10px;margin-top:34px;text-align:center}
.ml-page .ml-centre p{margin:0;font-size:15.5px}
.ml-page .ml-centre--row{flex-direction:row;flex-wrap:wrap;justify-content:center;gap:16px 24px}
.ml-page .ml-centre--row p{font-size:17px;color:var(--ink)}
/* pills and chips */
.ml-page .ml-pill{display:inline-block;padding:3px 12px;border-radius:999px;background:var(--t);color:color-mix(in srgb,var(--c) 70%,#000);font-size:13px;font-weight:700;line-height:1.5}
.ml-page .ml-chip{display:inline-flex;align-items:center;gap:6px;padding:4px 11px;border-radius:8px;background:var(--t);color:color-mix(in srgb,var(--c) 72%,#000);font-size:13.5px;font-weight:700;line-height:1.3}
.ml-page .ml-chip svg{flex:none}
.ml-page .ml-cpill,.ml-page .ml-vpill{display:inline-flex;align-items:center;gap:8px;padding:7px 16px;border-radius:999px;background:var(--pb);color:var(--pbt)!important;font-weight:700;font-size:14.5px;transition:background .2s ease}
.ml-page .ml-cpill:hover,.ml-page a:hover .ml-vpill{background:#C5DCF6}
/* cards and grids */
.ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-g5{display:grid;gap:22px}
.ml-page .ml-g3{grid-template-columns:repeat(3,minmax(0,1fr))}.ml-page .ml-g4{grid-template-columns:repeat(4,minmax(0,1fr))}.ml-page .ml-g5{grid-template-columns:repeat(5,minmax(0,1fr));gap:18px}
.ml-page .ml-g3>li,.ml-page .ml-g4>li,.ml-page .ml-g5>li{display:flex}
.ml-page .ml-g3>li>a{display:flex;width:100%}
.ml-page .ml-card{width:100%;background:#fff;border:1px solid var(--line);border-radius:14px;padding:24px;box-shadow:0 2px 6px rgba(16,24,40,.05),0 10px 24px -16px rgba(16,24,40,.18);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-card:hover{transform:translateY(-3px);box-shadow:0 18px 32px -16px rgba(16,24,40,.28)}
.ml-page .ml-card p{margin:0;font-size:15.5px;line-height:1.55}
/* hero (Tweaks 1: the drawn edge, Qatar's fact strip) */
.ml-page .ml-hero{position:relative;z-index:2;background:var(--gr);background-image:radial-gradient(ellipse at 0 0,#22375E,transparent 55%);padding:64px 0 116px;scroll-margin-top:80px}
.ml-page .ml-hero__ph{position:absolute;top:0;right:0;bottom:0;left:37%}
.ml-page .ml-hero__defs{position:absolute;width:0;height:0}
.ml-page .ml-hero__clip{position:absolute;inset:0;clip-path:url(#ml-heroclip)}
.ml-page .ml-hero__clip picture,.ml-page .ml-hero__img{display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-hero__line{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.ml-page .ml-hero__in{position:relative;z-index:1}
.ml-page .ml-hero__copy{max-width:min(600px,calc(52cqi - max(32px,(100cqi - 1240px)/2 + 32px) - 24px))}
.ml-page .ml-hero__eye{display:flex;align-items:center;gap:10px;margin:0 0 14px;color:#fff;font-size:13px;font-weight:700;letter-spacing:.16em;text-transform:uppercase}
.ml-page .ml-hero__eye::before{content:"";width:28px;height:4px;border-radius:2px;background:var(--yl);flex:none}
.ml-page h1.ml-h1{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important;font-weight:800!important;font-size:clamp(36px,4.4cqi,60px)!important;line-height:1.06!important;letter-spacing:-.01em;color:#fff!important;margin:0 0 14px!important}
.ml-page .ml-hero__sub{margin:0 0 12px;color:var(--yl);font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:clamp(19px,1.7cqi,24px);line-height:1.3}
.ml-page .ml-hero__p{margin:0;color:rgba(255,255,255,.92);font-size:18px;line-height:1.55}
.ml-page .ml-hero__fw{position:absolute;z-index:3;left:0;right:0;bottom:0;transform:translateY(50%)}
.ml-page .ml-hfacts{display:grid;grid-template-columns:repeat(4,auto);justify-content:space-between;padding:20px 28px;border:1px solid var(--line);border-radius:16px;background:#fff;box-shadow:0 22px 44px -26px rgba(7,20,57,.45)}
.ml-page .ml-hfacts li{display:flex;align-items:center;gap:14px;padding:0 24px;border-left:1px solid var(--line)}
.ml-page .ml-hfacts li:first-child{border-left:0;padding-left:0}
.ml-page .ml-hfacts li:last-child{padding-right:0}
.ml-page .ml-hfacts b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:20px;font-weight:800;letter-spacing:-.01em;color:#071439;white-space:nowrap;line-height:1.25}
.ml-page .ml-hfacts small{display:block;font-size:14.5px;color:var(--mut);white-space:nowrap}
.ml-page .ml-sq{flex:none;display:grid;place-items:center;width:52px;height:52px;border-radius:14px;background:var(--t);transition:background-color .22s ease}
.ml-page .ml-sq--s{width:44px;height:44px;border-radius:12px}
.ml-page #ml-what{padding-top:136px}
/* §2 what (Tweaks 1: Qatar's layout) */
.ml-page .ml-what{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,1fr);gap:40px;align-items:start}
.ml-page .ml-what__copy .ml-head{margin-bottom:18px}
.ml-page .ml-what__copy>p{margin:0 0 12px;font-size:17px;line-height:1.65;color:#374151;max-width:62ch}
.ml-page .ml-what h2.ml-h2{font-size:clamp(28px,2.8cqi,38px)!important}
.ml-page .ml-caps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.ml-page .ml-cap{padding:22px}
.ml-page .ml-cap h3{margin:16px 0 0!important}
.ml-page .ml-cap p{margin:6px 0 0;font-size:15px;line-height:1.5}
.ml-page .ml-facts{position:relative;overflow:hidden;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:32px;padding:24px;border:1px solid #DCE6F3;border-radius:18px;background:linear-gradient(160deg,#FFFFFF 0,#F7FAFE 50%,#EDF4FC 100%);box-shadow:0 1px 2px rgba(7,20,57,.04),0 20px 44px -28px rgba(7,20,57,.28)}
.ml-page .ml-facts::before{content:"";position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,var(--gr) 0,var(--gr) 55%,var(--yl) 100%)}
.ml-page .ml-facts li{display:flex;gap:12px;align-items:flex-start;padding:18px;border:1px solid rgba(230,232,238,.9);border-radius:14px;background:rgba(255,255,255,.85);transition:transform .22s ease,background-color .22s ease,border-color .22s ease,box-shadow .22s ease}
.ml-page .ml-facts li:hover{transform:translateY(-3px);background:color-mix(in srgb,var(--t) 45%,#fff);border-color:color-mix(in srgb,var(--c) 28%,#fff);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--c) 45%,transparent)}
.ml-page .ml-facts b{display:block;font-size:16px;color:#071439}
.ml-page .ml-facts li>span:last-child{font-size:15px;line-height:1.5;color:#374151}
.ml-page .ml-more{margin:26px 0 0;text-align:center}
/* §3 problems (Tweaks 2: slim course footer, 2-line descriptions, rows aligned) */
.ml-page .ml-probs>li{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-prob{padding:0;overflow:hidden}
.ml-page .ml-prob__top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:22px 24px 0}
.ml-page .ml-prob h3{margin:16px 0 0!important;padding:0 24px;font-size:19px!important}
.ml-page .ml-prob>p{margin:8px 0 18px;padding:0 24px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-prob__c{display:flex;align-items:center;gap:12px;padding:14px 24px;border-top:1px solid var(--line);background:#F8FAFD;color:inherit;transition:background-color .2s ease}
.ml-page .ml-prob__c:hover{background:var(--t)}
.ml-page .ml-prob__l{flex:1;min-width:0;display:flex;flex-direction:column}
.ml-page .ml-prob__l small{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#6B7280}
.ml-page .ml-prob__l b{font-size:15px;color:var(--pbt);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-prob__go{flex:none;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--pb);color:var(--pbt);transition:background-color .2s ease,color .2s ease}
.ml-page .ml-prob__c:hover .ml-prob__go{background:var(--pbt);color:#fff}
/* card band */
.ml-page .ml-band{display:flex;align-items:center;gap:20px;margin-top:34px;padding:20px 26px;border-radius:16px;background:linear-gradient(90deg,#FEF6EC,#FEF8F0);border:1px solid #F1DFC8}
.ml-page .ml-band__t{flex:1;display:flex;flex-direction:column;gap:2px}
.ml-page .ml-band__t b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:21px;color:#071439}
.ml-page .ml-band__t span{color:#374151;font-size:16px}
/* §4 featured (Tweaks 2: Qatar's card in Columbia's colours) */
.ml-page a.ml-fc{display:flex;flex-direction:column;padding:0;overflow:hidden;color:inherit}
.ml-page .ml-fc__h{position:relative;display:grid;place-items:center;height:150px;background:radial-gradient(60% 90% at 50% 100%,#fff 0,transparent 70%),var(--t)}
.ml-page .ml-fc__h svg{width:84px;height:84px;transition:transform .3s ease}
.ml-page .ml-fc:hover .ml-fc__h svg{transform:translateY(-3px) scale(1.04)}
.ml-page .ml-fc__h .ml-pill{position:absolute;top:16px;left:18px;background:#fff;box-shadow:0 2px 6px rgba(16,24,40,.08)}
.ml-page .ml-fc__b{flex:1;display:flex;flex-direction:column;padding:20px 24px 22px}
.ml-page .ml-fc__b>b{min-height:2.5em;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:20px;font-weight:800;line-height:1.25;color:#071439}
.ml-page .ml-fc__b>small{margin-top:8px;font-size:15px;line-height:1.5;color:var(--mut);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:3em}
.ml-page .ml-fc__f{display:flex;flex-direction:column;gap:12px;margin-top:auto;padding-top:16px;border-top:1px solid var(--line)}
.ml-page .ml-fc .ml-go{color:var(--gr);font-size:15px;font-weight:800}
.ml-page .ml-fc:hover .ml-go{color:#071439}
/* §5 catalogue */
.ml-page .ml-acc{display:flex;flex-direction:column;gap:12px}
.ml-page .ml-area{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 6px rgba(16,24,40,.05);overflow:hidden}
.ml-page .ml-area.is-open{background:var(--mint);border-color:#C5DCF6}
.ml-page .ml-area__h{margin:0!important;font-size:inherit!important}
.ml-page .ml-area__bar{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:16px;width:100%;padding:14px 22px;cursor:pointer;min-height:68px}
.ml-page .ml-area__bar:focus-visible{outline:3px solid var(--yl);outline-offset:-3px;border-radius:14px}
.ml-page .ml-area__n{flex:1;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:20px;color:#071439;line-height:1.25}
.ml-page .ml-area__n small{display:block;font-family:'Inter',system-ui,sans-serif;font-weight:400;font-size:14px;color:var(--mut);margin-top:2px}
.ml-page .ml-count{flex:none;padding:5px 14px;border-radius:999px;background:#E2EEFB;color:#192A4A;font-weight:800;font-size:14px}
.ml-page .ml-chev{flex:none;display:inline-flex;color:#071439;transition:transform .25s ease}
.ml-page .ml-area.is-open .ml-chev{transform:rotate(180deg)}
.ml-page .ml-area__p{padding:4px 22px 22px}
.ml-page .ml-ccs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.ml-page .ml-ccs>li{display:flex}
.ml-page .ml-cc{display:flex;flex-direction:column;gap:6px;width:100%;padding:16px 18px;background:#fff;border:1px solid var(--line);border-radius:12px;color:inherit;transition:transform .2s ease,box-shadow .2s ease}
.ml-page .ml-cc:hover{transform:translateY(-2px);box-shadow:0 12px 22px -14px rgba(25,42,74,.45)}
.ml-page .ml-cc b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16px;line-height:1.25;color:#071439}
.ml-page .ml-cc small{flex:1;font-size:14px;line-height:1.45;color:var(--mut)}
.ml-page .ml-cc__f{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:6px}
.ml-page .ml-go{display:inline-flex;align-items:center;gap:6px;color:var(--pbt);font-weight:700;font-size:14px}
/* §6 pathways (Tweaks 2: one level per card, no chips, parts on shared rows; the level ladder) */
.ml-page .ml-paths>li{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-path{width:100%;padding:24px;border-radius:16px;background:linear-gradient(180deg,var(--t),#fff 72%);border:1px solid color-mix(in srgb,var(--c) 18%,#fff);box-shadow:0 2px 6px rgba(16,24,40,.05)}
.ml-page .ml-path__top{display:flex;align-items:center;gap:14px}
.ml-page .ml-path .ml-sq{background:#fff;box-shadow:0 2px 6px rgba(16,24,40,.06)}
.ml-page .ml-path__top h3{font-size:21px!important;margin:0!important}
.ml-page .ml-path>p{font-size:15.5px;margin:14px 0 16px}
.ml-page .ml-focus{justify-self:center;align-self:start;display:inline-flex;align-items:center;gap:8px;padding:7px 18px;border-radius:999px;background:color-mix(in srgb,var(--c) 22%,var(--t));color:#071439;font-weight:800;font-size:15px;margin-bottom:12px}
.ml-page .ml-path ol{display:flex;flex-direction:column}
.ml-page .ml-path ol li{display:flex;align-items:center;gap:12px;min-height:56px;border-top:1px solid color-mix(in srgb,var(--c) 15%,#fff)}
.ml-page .ml-num{flex:none;display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--t);color:color-mix(in srgb,var(--c) 70%,#000);font-weight:800;font-size:14px}
.ml-page .ml-path__c{flex:1;display:flex;align-items:center;justify-content:space-between;gap:10px;color:#071439;font-weight:600;font-size:15.5px;line-height:1.35}
.ml-page .ml-path__c svg{flex:none;color:var(--c);transition:transform .2s ease}
.ml-page .ml-path__c:hover{color:var(--gr)}
.ml-page .ml-path__c:hover svg{transform:translateX(3px)}
.ml-page .ml-ladder{display:grid;grid-template-columns:minmax(0,.9fr) repeat(3,minmax(0,1fr));gap:22px;align-items:stretch;margin-top:26px;padding:20px 24px;border-radius:16px;background:var(--cream);border:1px solid #F1DFC8}
.ml-page .ml-ladder__h{display:flex;flex-direction:column;justify-content:center;margin:0}
.ml-page .ml-ladder__h b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:19px;color:#071439}
.ml-page .ml-ladder__h span{font-size:14px;color:#4B5563}
.ml-page .ml-ladder ol{display:contents}
.ml-page .ml-ladder li{position:relative;display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:12px;background:#fff;border:1px solid #EFDDC6;border-left:4px solid var(--c)}
.ml-page .ml-ladder li+li::before{content:"";position:absolute;left:-16px;top:50%;width:9px;height:9px;border-top:2.5px solid #C7AF92;border-right:2.5px solid #C7AF92;transform:translateY(-50%) rotate(45deg)}
.ml-page .ml-ladder li b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16px;color:#071439}
.ml-page .ml-ladder li span:last-child{font-size:14px;line-height:1.4;color:#4B5563}
/* §7 compare */
.ml-page .ml-cmp{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(16,24,40,.05);overflow:hidden}
.ml-page .ml-cmp table{width:100%;border-collapse:separate;border-spacing:0;margin:0;table-layout:fixed}
.ml-page .ml-cmp th,.ml-page .ml-cmp td{padding:15px 16px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.45;color:#374151;background:transparent}
.ml-page .ml-cmp tr:last-child th,.ml-page .ml-cmp tr:last-child td{border-bottom:0}
.ml-page .ml-cmp tbody th{width:16%;background:#F6F8FC;color:#071439;font-weight:800;font-family:'Plus Jakarta Sans',system-ui,sans-serif}
.ml-page .ml-cmp thead th{background:var(--t);border-left:4px solid #fff}
.ml-page .ml-cmp thead th a{display:flex;align-items:center;gap:10px;color:#071439;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16.5px;line-height:1.2}
.ml-page .ml-cmp thead th a:hover span{text-decoration:underline}
.ml-page .ml-cmp .ml-cmp__corner{background:#E2EEFB;border-left:0;color:#071439;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16.5px}
.ml-page .ml-cmp td{border-left:4px solid #fff}
.ml-page .ml-cmpcs{display:none}
/* §8 journey + §12 delivery */
.ml-page .ml-journey{display:grid;grid-template-columns:minmax(0,2.35fr) minmax(0,1fr);gap:22px;align-items:stretch}
.ml-page .ml-steps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px;align-self:center}
.ml-page .ml-step{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;gap:8px;padding:22px 14px;border-radius:14px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 14%,#fff)}
.ml-page .ml-step--w{background:#fff;border-color:var(--line);box-shadow:0 2px 6px rgba(16,24,40,.05)}
.ml-page .ml-step+.ml-step::before{content:"";position:absolute;left:-17px;top:50%;width:10px;height:10px;border-top:2.5px solid #9CA3AF;border-right:2.5px solid #9CA3AF;transform:translateY(-50%) rotate(45deg)}
.ml-page .ml-sn{display:inline-grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--c);color:#fff;font-weight:800;font-size:18px;font-family:'Plus Jakarta Sans',system-ui,sans-serif}
.ml-page .ml-step h3{font-size:18px!important;margin:4px 0 0!important}
.ml-page .ml-step p{margin:0;font-size:14.5px;line-height:1.5}
.ml-page .ml-outs,.ml-page .ml-expect{padding:22px 24px;border-radius:14px;background:var(--cream);border:1px solid #F1DFC8}
.ml-page .ml-expect{background:#fff;border-color:var(--line);box-shadow:0 2px 6px rgba(16,24,40,.05)}
.ml-page .ml-outs__h,.ml-page .ml-expect__h,.ml-page .ml-glance__h,.ml-page .ml-list__h{display:flex;align-items:center;gap:12px;margin:0 0 14px}
.ml-page .ml-expect__h{margin:-22px -24px 16px;padding:14px 24px;background:#E2EEFB;border-radius:14px 14px 0 0}
.ml-page .ml-outs__h b,.ml-page .ml-expect__h b,.ml-page .ml-glance__h b,.ml-page .ml-list__h b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:21px;color:#071439;line-height:1.2}
.ml-page .ml-ticks{display:flex;flex-direction:column;gap:10px}
.ml-page .ml-ticks li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.45;color:#1F2937}
.ml-page .ml-ticks svg{flex:none;margin-top:2px;color:#1E9E57}
.ml-page .ml-ticks--o svg{color:#F55451}
.ml-page .ml-note{margin:14px 0 0;font-size:13px;color:#6B7280}
.ml-page .ml-gband{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);margin-top:30px;border-radius:16px;overflow:hidden;background:var(--gr);min-height:170px}
.ml-page .ml-gband__t{display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:6px;padding:28px 34px}
.ml-page .ml-gband__t b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:clamp(24px,2.4cqi,32px);color:#fff;line-height:1.15}
.ml-page .ml-gband__t span{color:rgba(255,255,255,.9);font-size:16.5px;margin-bottom:12px}
.ml-page .ml-gband__ph{position:relative;min-height:170px}
.ml-page .ml-gband__ph::before{content:"";position:absolute;z-index:1;top:0;bottom:0;left:-2px;width:90px;background:linear-gradient(105deg,var(--gr) 0 52%,var(--yl) 52% 62%,transparent 62%)}
.ml-page .ml-gband__ph picture,.ml-page .ml-gband__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
/* §9 skills */
.ml-page .ml-skill{display:flex;gap:16px;align-items:flex-start;width:100%;padding:22px;border-radius:14px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 14%,#fff);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-skill:hover{transform:translateY(-3px);box-shadow:0 14px 26px -14px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-skill p{margin:0 0 10px;font-size:15px;color:#374151}
.ml-page .ml-skill .ml-chip{background:#fff}
/* §10 applications (Tweaks 2: tick lists on one line, aligned across a row) */
.ml-page .ml-loc{flex-direction:column}
.ml-page .ml-meta{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13.5px;color:#374151}
.ml-page .ml-meta span{display:inline-flex;align-items:center;gap:6px}
.ml-page .ml-apps>li{display:grid;grid-row:span 2;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-app__top{display:flex;gap:14px;align-items:flex-start;margin-bottom:16px}
.ml-page .ml-app .ml-ticks{align-self:end;padding-top:14px;border-top:1px solid var(--line)}
.ml-page .ml-app .ml-ticks li{font-size:14.5px}
.ml-page .ml-app .ml-ticks span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* §11 local */
.ml-page .ml-loc h3{margin-top:14px!important}
.ml-page .ml-locrow{display:grid;grid-template-columns:minmax(0,2.1fr) minmax(0,1fr) minmax(0,1fr);gap:18px;margin-top:22px}
.ml-page .ml-loc__ph{position:relative;border-radius:14px;overflow:hidden;min-height:150px}
.ml-page .ml-loc__ph picture,.ml-page .ml-loc__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-fact{display:flex;align-items:center;gap:16px;margin:0;padding:22px;border-radius:14px}
.ml-page .ml-fact span{display:flex;flex-direction:column;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:19px;line-height:1.15}
.ml-page .ml-fact b{font-size:44px;line-height:1}
.ml-page .ml-fact--g{background:var(--gr)}.ml-page .ml-fact--g span{color:#fff}
.ml-page .ml-fact--y{background:var(--yl)}.ml-page .ml-fact--y span{color:#071439}
/* §12 delivery (Tweaks 2: a timeline across the width, the expect panel full width) */
.ml-page .ml-tl{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px}
.ml-page .ml-tl li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px}
.ml-page .ml-tl li+li::before{content:"";position:absolute;top:19px;right:calc(50% + 26px);width:calc(100% - 30px);height:2px;background:repeating-linear-gradient(90deg,#C3CFE0 0 6px,transparent 6px 12px)}
.ml-page .ml-tl__n{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--c);color:#fff;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:18px;box-shadow:0 0 0 6px #fff,0 0 0 7px color-mix(in srgb,var(--c) 30%,#fff)}
.ml-page .ml-tl .ml-sq{margin-top:6px}
.ml-page .ml-tl h3{font-size:18px!important;margin:4px 0 0!important}
.ml-page .ml-tl p{margin:0;font-size:15px;line-height:1.5;max-width:30ch}
.ml-page .ml-exp{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,2fr);gap:28px;align-items:center;margin-top:40px;padding:26px 30px;border-radius:16px;background:var(--mint);border:1px solid #C5DCF6}
.ml-page .ml-exp__h{display:flex;align-items:center;gap:14px;margin:0}
.ml-page .ml-exp__h b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:21px;color:#071439}
.ml-page .ml-exp__h span:last-child{font-size:14.5px;color:#4B5563}
.ml-page .ml-exp .ml-ticks{display:block;columns:2;column-gap:32px}
.ml-page .ml-exp .ml-ticks li{break-inside:avoid;margin:0 0 10px}
/* §13 formats (Tweaks 2: the table across the width, the glance strip under it) */
.ml-page .ml-fmt{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(16,24,40,.05);overflow:hidden}
.ml-page .ml-fmt table{width:100%;border-collapse:collapse;margin:0}
.ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:15px 18px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.4;color:#374151;background:transparent}
.ml-page .ml-fmt thead th{background:#E2EEFB;color:#071439;font-weight:800;font-size:15px}
.ml-page .ml-fmt tbody th{color:#071439;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16.5px;white-space:nowrap}
.ml-page .ml-fmt tbody tr:last-child th,.ml-page .ml-fmt tbody tr:last-child td{border-bottom:0}
.ml-page .ml-fmt tbody tr:hover th,.ml-page .ml-fmt tbody tr:hover td{background:#F8FAFD}
.ml-page .ml-fmt td:nth-child(2){white-space:nowrap;color:#071439;font-weight:600}
.ml-page .ml-dl{display:flex;flex-wrap:wrap;gap:4px}
.ml-page .ml-dl span{padding:2px 8px;border-radius:6px;background:#EEF1F6;color:#4B5563;font-family:'Inter',system-ui,sans-serif;font-weight:600;font-size:12.5px}
.ml-page .ml-glance{display:grid;grid-template-columns:minmax(0,1fr);gap:18px;margin-top:22px;padding:22px 26px;border-radius:16px;background:var(--mint);border:1px solid #C5DCF6}
.ml-page .ml-glance__h{display:flex;align-items:center;gap:14px;margin:0}
.ml-page .ml-glance__h b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:19px;line-height:1.25;color:#071439}
.ml-page .ml-glance ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.ml-page .ml-glance li{display:flex;align-items:center;gap:12px;font-size:14.5px;line-height:1.45;color:#1F2937}
.ml-page .ml-glance li+li{padding-left:18px;border-left:1px solid #C5DCF6}
/* §14 custom */
.ml-page .ml-std{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.ml-page .ml-list{border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:0 2px 6px rgba(16,24,40,.05);overflow:hidden}
.ml-page .ml-list__h{margin:0;padding:16px 24px;background:#E2EEFB}
.ml-page .ml-list--o .ml-list__h{background:#FDEEDD}
.ml-page .ml-list .ml-ticks{padding:20px 24px 24px}
.ml-page .ml-list .ml-ticks li{font-size:16px}
.ml-page .ml-five{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:22px;padding:22px 10px;border-radius:16px;background:var(--off);border:1px solid var(--line)}
.ml-page .ml-five li{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:0 14px}
.ml-page .ml-five li+li{border-left:1px solid #D7DBE4}
.ml-page .ml-five b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17px;color:#071439}
.ml-page .ml-five span{font-size:14.5px;line-height:1.45;color:#374151}
/* §15 facilitators (Tweaks 2: 2-line descriptions) */
.ml-page .ml-fac{display:flex;gap:16px;align-items:flex-start}
.ml-page .ml-fac p{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-strip{display:flex;align-items:center;justify-content:center;gap:16px;margin:30px 0 0;padding:16px 24px;border-radius:16px;background:#FEF6EC;border:1px solid #F1DFC8;color:#071439;font-size:17.5px;font-weight:600;text-align:left}
.ml-page .ml-strip svg{padding-right:14px;border-right:2px solid #F2B65A;box-sizing:content-box}
/* §16 testimonials */
.ml-page .ml-quote{display:flex;flex-direction:column;width:100%;padding:24px 26px;border-radius:16px;background:#fff;border:2px solid color-mix(in srgb,var(--c) 28%,#fff);box-shadow:0 10px 24px -18px color-mix(in srgb,var(--c) 70%,transparent)}
.ml-page .ml-qm{font-family:'Plus Jakarta Sans',Georgia,serif;font-weight:800;font-size:64px;line-height:.8;color:var(--c);height:38px}
.ml-page .ml-quote blockquote{flex:1}
.ml-page .ml-quote blockquote p{color:#1F2937;font-size:17px;line-height:1.55;margin:0}
.ml-page .ml-quote__by{display:flex;align-items:center;gap:14px;margin:18px 0 0;padding-top:16px;border-top:1px solid var(--line)}
.ml-page .ml-quote__by img{width:64px;height:64px;object-fit:contain;border-radius:12px;background:#fff;border:1px solid var(--line);padding:4px}
.ml-page .ml-quote__by b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;color:#071439;font-size:16.5px;line-height:1.3}
/* §17 practice (Tweaks 2: Style D icon headers instead of photos) */
.ml-page .ml-case{display:flex;flex-direction:column;width:100%;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 2px 6px rgba(16,24,40,.05);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-case:hover{transform:translateY(-3px);box-shadow:0 18px 32px -16px rgba(16,24,40,.28)}
.ml-page .ml-case__h{position:relative;display:grid;place-items:center;height:140px;background:radial-gradient(60% 90% at 50% 100%,#fff 0,transparent 70%),var(--t)}
.ml-page .ml-case__h .ml-pill{position:absolute;top:16px;left:18px;background:#fff;box-shadow:0 2px 6px rgba(16,24,40,.08)}
.ml-page .ml-case__b{flex:1;padding:20px 22px 6px}
.ml-page .ml-case h3{font-size:20px!important;min-height:2.5em}
.ml-page .ml-case dl{margin:12px 0 0;display:flex;flex-direction:column;gap:8px}
.ml-page .ml-case dl div{display:grid;grid-template-columns:96px 1fr;gap:8px}
.ml-page .ml-case dt{font-weight:700;color:#071439;font-size:14px}
.ml-page .ml-case dd{margin:0;font-size:14.5px;line-height:1.45;color:#374151}
.ml-page .ml-case__f{display:grid;grid-template-columns:1fr 1fr;margin:14px;border-radius:12px;background:var(--t)}
.ml-page .ml-case__f li{display:flex;align-items:center;gap:8px;padding:12px 14px;font-size:13.5px;font-weight:700;color:#071439;line-height:1.3}
.ml-page .ml-case__f li+li{border-left:1px solid color-mix(in srgb,var(--c) 25%,#fff)}
/* §18 insights */
.ml-page .ml-ins{display:flex;flex-direction:column;gap:8px;padding:20px;border-top:4px solid var(--c)}
.ml-page .ml-ins h3{font-size:17.5px!important;margin-top:6px!important}
.ml-page .ml-ins p{font-size:14.5px}
/* §19 related (Tweaks 2: one fixed card size) */
.ml-page a.ml-rel{display:flex;flex-direction:column;gap:6px;height:196px;padding:22px;color:inherit}
.ml-page .ml-rel__top{display:flex;align-items:center;justify-content:space-between;margin-bottom:10px}
.ml-page .ml-rel__go{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--t);color:color-mix(in srgb,var(--c) 70%,#000);transition:background-color .2s ease,color .2s ease,transform .2s ease}
.ml-page .ml-rel:hover .ml-rel__go{background:var(--c);color:#fff;transform:translateX(2px)}
.ml-page .ml-rel b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17.5px;color:#071439;line-height:1.3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-rel small{font-size:14.5px;line-height:1.5;color:var(--mut);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
/* §20 FAQ (Tweaks 2: two columns of five, no groups) */
.ml-page .ml-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 22px;align-items:start}
.ml-page .ml-faqcol{display:flex;flex-direction:column;gap:14px}
.ml-page .ml-faq{margin:0;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 6px rgba(16,24,40,.04);overflow:hidden;transition:border-color .2s ease,box-shadow .2s ease}
.ml-page .ml-faq[open]{border-color:#B5CFF0;box-shadow:0 14px 28px -18px rgba(25,42,74,.4)}
.ml-page .ml-faq summary{display:flex;align-items:center;gap:14px;min-height:64px;padding:12px 20px;cursor:pointer;list-style:none}
.ml-page .ml-faq summary::-webkit-details-marker{display:none}
.ml-page .ml-faq summary:focus-visible{outline:3px solid var(--yl);outline-offset:-3px}
.ml-page .ml-faq__n{flex:none;display:inline-grid;place-items:center;width:34px;height:34px;border-radius:10px;background:#E2EEFB;color:var(--gr);font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:14px}
.ml-page .ml-faq[open] .ml-faq__n{background:var(--gr);color:#fff}
.ml-page .ml-faq__q{flex:1;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:700;font-size:16.5px;color:#071439;line-height:1.35}
.ml-page .ml-faq[open] .ml-chev{transform:rotate(180deg)}
.ml-page .ml-faq__a{padding:0 20px 18px 68px}
.ml-page .ml-faq__a p{margin:0;font-size:15.5px;line-height:1.6;color:#374151}
/* §21 CTA (Tweaks 2: a full-width band, not a card) */
.ml-page .ml-cta{background:var(--gr);background-image:radial-gradient(ellipse at 0 0,#22375E,transparent 55%);scroll-margin-top:80px}
.ml-page .ml-cta__top{position:relative;overflow:hidden;padding:72px 0}
.ml-page .ml-cta__ph{position:absolute;top:0;right:0;bottom:0;width:46%}
.ml-page .ml-cta__ph picture,.ml-page .ml-cta__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 38%);mask-image:linear-gradient(90deg,transparent 0,#000 38%)}
.ml-page .ml-cta__copy{position:relative;z-index:1;max-width:min(640px,calc(56cqi - max(32px,(100cqi - 1240px)/2 + 32px)))}
.ml-page .ml-cta h2.ml-h2{color:#fff!important;text-transform:none!important;font-size:clamp(28px,2.8cqi,40px)!important}
.ml-page .ml-cta__p{margin:0;color:rgba(255,255,255,.9);font-size:17.5px}
.ml-page .ml-cfacts{display:flex;flex-wrap:wrap;gap:12px 0;margin-top:24px}
.ml-page .ml-cfacts li{display:flex;align-items:center;gap:9px;padding:0 16px;color:#fff;font-size:14px;line-height:1.3}
.ml-page .ml-cfacts li:first-child{padding-left:0}
.ml-page .ml-cfacts li+li{border-left:1px solid rgba(255,255,255,.3)}
.ml-page .ml-cfacts b{display:block;font-size:16px}
.ml-page .ml-cta__foot{position:relative;border-top:1px solid rgba(255,255,255,.14);background:rgba(0,0,0,.14)}
.ml-page .ml-svc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));padding:24px 0}
.ml-page .ml-svc li{display:flex;align-items:center;gap:14px;padding:4px 20px}
.ml-page .ml-svc li:first-child{padding-left:0}
.ml-page .ml-svc li+li{border-left:1px solid rgba(255,255,255,.18)}
.ml-page .ml-svc b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16.5px;color:#fff}
.ml-page .ml-svc span{font-size:14px;line-height:1.4;color:rgba(255,255,255,.8)}
/* widths */
@container (max-width:1180px){
 .ml-page .ml-ccs,.ml-page .ml-g5{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-journey{grid-template-columns:1fr}
}
@container (max-width:1000px){
 .ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-cmpcs{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-fmts{grid-template-columns:1fr}
 .ml-page .ml-locrow{grid-template-columns:1fr 1fr}
 .ml-page .ml-loc__ph{grid-column:1/-1;min-height:200px}
 .ml-page .ml-cmp{display:none}
 .ml-page .ml-cmpcs{display:grid;gap:18px}
 .ml-page .ml-cmpc{padding:0;overflow:hidden}
 .ml-page .ml-cmpc__h{display:flex;align-items:center;gap:12px;padding:16px 20px;background:var(--t);color:#071439;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17.5px}
 .ml-page .ml-cmpc dl{margin:0;padding:6px 20px 18px}
 .ml-page .ml-cmpc dl div{padding:10px 0;border-bottom:1px solid var(--line)}
 .ml-page .ml-cmpc dl div:last-child{border-bottom:0}
 .ml-page .ml-cmpc dt{font-weight:800;color:#071439;font-size:14px;margin-bottom:4px}
 .ml-page .ml-cmpc dd{margin:0;font-size:15px;color:#374151}
 .ml-page .ml-steps{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-step+.ml-step::before{display:none}
 .ml-page .ml-five{grid-template-columns:repeat(3,1fr);row-gap:20px}
 .ml-page .ml-five li:nth-child(4){border-left:0}
 .ml-page .ml-svc{grid-template-columns:1fr 1fr;row-gap:16px}
 .ml-page .ml-svc li:nth-child(3){border-left:0}
 .ml-page .ml-cta__box{grid-template-columns:1fr}
 .ml-page .ml-cta__ph{min-height:300px}
 .ml-page .ml-cta__ph::before{display:none}
}
@container (max-width:767px){
 .ml-page .ml-section{padding:52px 0}
 .ml-page .ml-wrap{padding:0 18px}
 .ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-g5,.ml-page .ml-caps,.ml-page .ml-facts,.ml-page .ml-ccs,.ml-page .ml-std,.ml-page .ml-faqs,.ml-page .ml-cmpcs{grid-template-columns:1fr}
 .ml-page .ml-gband__ph,.ml-page .ml-loc__ph,.ml-page .ml-case__ph,.ml-page .ml-cta__ph{display:none}
 .ml-page .ml-btns .ml-btn{width:100%}
 .ml-page .ml-gband{grid-template-columns:1fr;min-height:0}
 .ml-page .ml-gband__t{padding:26px 22px}
 .ml-page .ml-band{flex-direction:column;align-items:flex-start;padding:20px}
 .ml-page .ml-band .ml-btn{width:100%}
 .ml-page .ml-steps{grid-template-columns:1fr 1fr;gap:14px}
 .ml-page .ml-locrow{grid-template-columns:1fr}
 .ml-page .ml-legend{flex-direction:column;align-items:flex-start}
 .ml-page .ml-legend>b{border-right:0;padding-right:0}
 .ml-page .ml-five{grid-template-columns:1fr 1fr}
 .ml-page .ml-five li:nth-child(n){border-left:0}
 .ml-page .ml-svc{grid-template-columns:1fr}
 .ml-page .ml-svc li:nth-child(n){border-left:0}
 .ml-page .ml-cta{padding:40px 0 52px}
 .ml-page .ml-cta__copy{padding:34px 22px}
 .ml-page .ml-cfacts{display:grid;grid-template-columns:1fr 1fr;gap:12px}
 .ml-page .ml-cfacts li{padding:0;border-left:0!important}
 .ml-page .ml-strip{flex-direction:column;text-align:center}
 .ml-page .ml-strip svg{padding-right:0;border-right:0}
 .ml-page .ml-area__n small{display:none}
 .ml-page .ml-area__bar{padding:12px 14px;gap:12px}
 .ml-page .ml-area__p{padding:4px 12px 14px}
 .ml-page .ml-centre--row{flex-direction:column}
}
@container (max-width:420px){
 .ml-page .ml-steps{grid-template-columns:1fr}
 .ml-page .ml-five{grid-template-columns:1fr}
 .ml-page .ml-cfacts{grid-template-columns:1fr}
 .ml-page .ml-prob,.ml-page .ml-fac{flex-direction:column}
 .ml-page .ml-case dl div{grid-template-columns:1fr;gap:2px}
}
/* Tweaks 1: the hero and §2 at narrower widths */
@container (max-width:1180px){
 .ml-page .ml-what{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-hfacts{grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 0;justify-content:stretch}
 .ml-page .ml-hfacts li:nth-child(3){border-left:0;padding-left:0}
 .ml-page .ml-hfacts li:nth-child(2){padding-right:0}
 .ml-page #ml-what{padding-top:170px}
}
@container (max-width:1000px){.ml-page .ml-facts{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container (max-width:900px){
 .ml-page .ml-hero{padding-bottom:0}
 .ml-page .ml-hero__copy{max-width:640px}
 .ml-page .ml-hero__ph{position:relative;left:auto;height:300px;margin-top:36px}
 .ml-page .ml-hero__clip{clip-path:none}
 .ml-page .ml-hero__line{display:none}
}
@container (max-width:767px){
 .ml-page .ml-hero{padding:44px 0 36px}
 .ml-page .ml-hero__ph{display:none}
 .ml-page .ml-hero__fw{position:static;transform:none;margin-top:28px}
 .ml-page .ml-hfacts{grid-template-columns:minmax(0,1fr);gap:0;padding:4px 20px}
 .ml-page .ml-hfacts li:nth-child(n){padding:14px 0;border-left:0}
 .ml-page .ml-hfacts li:nth-child(n)+li{border-top:1px solid var(--line)}
 .ml-page #ml-what{padding-top:52px}
 .ml-page .ml-facts{grid-template-columns:minmax(0,1fr);padding:16px;gap:10px}
 .ml-page .ml-facts li{padding:14px}
}
@container (max-width:420px){.ml-page .ml-hfacts b,.ml-page .ml-hfacts small{white-space:normal}.ml-page .ml-sq{width:44px;height:44px}}
/* Tweaks 2: one-line facts (§2), 2-line five-point strip (§14) */
.ml-page .ml-facts b,.ml-page .ml-facts li>span:last-child{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-facts li>span:last-child{min-width:0;display:flex;flex-direction:column}
.ml-page .ml-five span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
/* Tweaks 2: narrower widths */
@container (max-width:1180px){
 .ml-page .ml-ladder{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-ladder__h{grid-column:1/-1}
 .ml-page .ml-glance{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-exp{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-svc{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:18px}
 .ml-page .ml-svc li:nth-child(3){border-left:0;padding-left:0}
}
@container (max-width:1000px){
 .ml-page .ml-tl{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:32px}
 .ml-page .ml-tl li:nth-child(4)::before{display:none}
 .ml-page .ml-glance ul{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-glance li:nth-child(3){border-left:0;padding-left:0}
 .ml-page .ml-fmt{overflow-x:auto}
 .ml-page .ml-fmt table{min-width:760px}
 .ml-page .ml-cta__ph{width:40%;min-height:0}
 .ml-page .ml-cta__copy{max-width:62%}
}
@container (max-width:767px){
 .ml-page .ml-probs>li,.ml-page .ml-paths>li,.ml-page .ml-apps>li{grid-row:auto;display:flex;flex-direction:column}
 .ml-page .ml-app .ml-ticks{margin-top:auto}
 .ml-page .ml-ladder{grid-template-columns:minmax(0,1fr);gap:12px}
 .ml-page .ml-ladder li+li::before{display:none}
 .ml-page .ml-tl{grid-template-columns:minmax(0,1fr);row-gap:22px}
 .ml-page .ml-tl li{flex-direction:row;flex-wrap:wrap;text-align:left;align-items:center;column-gap:14px}
 .ml-page .ml-tl li::before{display:none}
 .ml-page .ml-tl .ml-sq{display:none}
 .ml-page .ml-tl h3{margin:0!important}
 .ml-page .ml-tl p{flex-basis:100%;max-width:none;padding-left:54px}
 .ml-page .ml-exp{padding:20px}
 .ml-page .ml-exp .ml-ticks{columns:1}
 .ml-page .ml-glance ul{grid-template-columns:minmax(0,1fr);gap:12px}
 .ml-page .ml-glance li+li{border-left:0;padding-left:0}
 .ml-page .ml-glance{padding:20px}
 .ml-page .ml-faqs{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-faq__a{padding-left:20px}
 .ml-page a.ml-rel{height:auto}
 .ml-page .ml-cta__top{padding:48px 0}
 .ml-page .ml-cta__copy{max-width:none;padding:0}
 .ml-page .ml-svc{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-svc li:nth-child(n){border-left:0;padding-left:0}
 .ml-page .ml-facts b,.ml-page .ml-facts li>span:last-child{white-space:normal}
 .ml-page .ml-prob__l b,.ml-page .ml-rel b{white-space:normal}
}
/* Tweaks 3 (user, 2026-12-16) */
/* §1 hero: no yellow line; a lighter green layer follows the edge (a layered curve); the fact strip inside the hero */
.ml-page .ml-hero{padding:64px 0 44px}
.ml-page .ml-hero__layer{position:absolute;top:0;bottom:0;left:-26px;right:0;clip-path:url(#ml-heroclip);background:linear-gradient(180deg,#2B4472,#1F3358)}
.ml-page .ml-hero__fw{position:relative;z-index:3;left:auto;right:auto;bottom:auto;transform:none;margin-top:44px}
.ml-page #ml-what{padding-top:76px}
/* §2: the copy no taller than the 4 cards */
.ml-page .ml-what__copy>p:last-child{margin-bottom:0}
/* §4 / §17: the description right under the title (no reserved height); the footer at the card's foot */
.ml-page .ml-fc__b>b{min-height:0}
.ml-page .ml-fc__b>small{min-height:0}
.ml-page .ml-case h3{min-height:0}
/* §5 course cards: the level chip on top, title, line, "View course" as a footer row */
.ml-page .ml-cc{gap:8px;padding:16px 18px 0}
.ml-page .ml-cc__top{display:flex}
.ml-page .ml-cc .ml-chip{white-space:nowrap;font-size:12.5px;padding:3px 9px}
.ml-page .ml-cc small{flex:1;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-cc__go{display:flex;align-items:center;justify-content:space-between;margin:6px -18px 0;padding:11px 18px;border-top:1px solid var(--line);color:var(--pbt);font-weight:700;font-size:14px;border-radius:0 0 12px 12px;transition:background-color .2s ease}
.ml-page .ml-cc:hover .ml-cc__go{background:#F1F6FD}
/* §6 ladder: room for the chevrons */
.ml-page .ml-ladder{column-gap:42px}
.ml-page .ml-ladder li+li::before{left:-27px}
/* §8 journey */
.ml-page .ml-jsteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:42px}
.ml-page .ml-jsteps li{position:relative;display:flex;flex-direction:column;gap:8px;padding:20px 20px 22px;background:#fff;border:1px solid var(--line);border-top:4px solid var(--c);border-radius:14px;box-shadow:0 2px 6px rgba(16,24,40,.05);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-jsteps li:hover{transform:translateY(-3px);box-shadow:0 16px 28px -16px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-jsteps li+li::before{content:"";position:absolute;left:-28px;top:50%;width:10px;height:10px;border-top:2.5px solid #A9B4C6;border-right:2.5px solid #A9B4C6;transform:translateY(-50%) rotate(45deg)}
.ml-page .ml-js__top{display:flex;align-items:center;justify-content:space-between;margin-bottom:6px}
.ml-page .ml-js__n{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:30px;line-height:1;color:var(--c)}
.ml-page .ml-jsteps h3{font-size:18px!important;margin:0!important}
.ml-page .ml-jsteps p{margin:0;font-size:14.5px;line-height:1.5}
.ml-page .ml-outs2{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,3fr);gap:28px;align-items:center;margin-top:28px;padding:22px 26px;border-radius:16px;background:var(--cream);border:1px solid #F1DFC8}
.ml-page .ml-outs2__h{display:flex;align-items:center;gap:14px;margin:0}
.ml-page .ml-outs2__h b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:21px;color:#071439}
.ml-page .ml-outs2__h span:last-child{font-size:13.5px;line-height:1.4;color:#4B5563}
.ml-page .ml-outs2 .ml-ticks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 24px}
.ml-page .ml-gband{display:flex;align-items:center;gap:24px;min-height:0;margin-top:28px;padding:26px 32px;border-radius:16px;background:var(--gr);background-image:radial-gradient(ellipse at 100% 0,#2B4472,transparent 60%)}
.ml-page .ml-gband__t{flex:1;padding:0;gap:4px}
.ml-page .ml-gband__t span{margin:0}
/* §21 CTA: the two buttons side by side (they wrap only below 1100px, where the copy column is narrow) */
.ml-page .ml-cta .ml-btns{flex-wrap:nowrap}
.ml-page .ml-cta .ml-btn{white-space:nowrap}
@container (max-width:1100px){.ml-page .ml-cta__ph{width:36%}.ml-page .ml-cta__copy{max-width:57%}.ml-page .ml-cta .ml-btns{flex-wrap:wrap}}
@container (max-width:1180px){
 .ml-page .ml-jsteps{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:24px}
 .ml-page .ml-jsteps li:nth-child(4)::before{display:none}
 .ml-page .ml-outs2{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-ladder{column-gap:22px}
 .ml-page .ml-ladder li+li::before{left:-17px}
}
@container (max-width:900px){
 .ml-page .ml-hero{display:flex;flex-direction:column}
 .ml-page .ml-hero__in{order:1}
 .ml-page .ml-hero__ph{order:2}
 .ml-page .ml-hero__fw{order:3}
 .ml-page .ml-hero__layer{display:none}
 .ml-page .ml-hero__fw{margin-top:28px}
}
@container (max-width:767px){
 .ml-page .ml-jsteps{grid-template-columns:minmax(0,1fr);row-gap:14px}
 .ml-page .ml-jsteps li::before{display:none}
 .ml-page .ml-outs2 .ml-ticks{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-outs2{padding:20px}
 .ml-page .ml-gband{flex-direction:column;align-items:flex-start;padding:24px 20px}
 .ml-page .ml-gband .ml-btn{width:100%}
 .ml-page .ml-cta .ml-btns{flex-wrap:wrap}
 .ml-page #ml-what{padding-top:52px}
}
/* Tweaks 4 (user, 2026-12-16) */
/* the section headings: "too big and I don't like the font choice": Poppins 700 in title case, smaller */
.ml-page h2.ml-h2,.ml-page .ml-what h2.ml-h2,.ml-page .ml-cta h2.ml-h2{font-family:'Poppins',system-ui,sans-serif!important;font-weight:700!important;text-transform:none!important;letter-spacing:-.015em;line-height:1.18!important;font-size:clamp(26px,2.4cqi,34px)!important}
/* §1 hero: the edge as the user drew it (tighter top corner, a longer straight edge, the flare low at the foot) */
.ml-page .ml-hero__ph{left:40%}
/* §6 ladder, §8 steps: each chevron centred in its gap */
.ml-page .ml-ladder li+li::before{left:-31px}
.ml-page .ml-jsteps li+li::before{left:-31px}
/* §8 outcomes: every item two lines (the aim + a line) */
.ml-page .ml-outs2{grid-template-columns:minmax(0,1fr);gap:18px}
.ml-page .ml-outs2 .ml-ticks span{display:flex;flex-direction:column;min-width:0}
.ml-page .ml-outs2 .ml-ticks b,.ml-page .ml-outs2 .ml-ticks small{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-outs2 .ml-ticks b{font-size:15px;color:#071439}
.ml-page .ml-outs2 .ml-ticks small{font-size:14px;color:#4B5563}
/* §10 applications: tinted heads */
.ml-page .ml-apps>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-app{padding:0;overflow:hidden}
.ml-page .ml-app__h{display:flex;align-items:center;gap:14px;padding:18px 22px;background:var(--t);border-bottom:1px solid color-mix(in srgb,var(--c) 18%,#fff)}
.ml-page .ml-app__h .ml-sq{width:48px;height:48px;background:#fff;box-shadow:0 2px 6px rgba(16,24,40,.06)}
.ml-page .ml-app__h h3{margin:0!important;font-size:18px!important}
.ml-page .ml-app>p{margin:16px 0 0;padding:0 22px;font-size:15px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-app .ml-ticks{align-self:end;margin:16px 22px 20px;padding-top:14px;border-top:1px dashed color-mix(in srgb,var(--c) 30%,#fff)}
.ml-page .ml-app .ml-ticks svg{color:var(--c)}
/* §11 in Colombia: list left, photo right with the fact tiles over its foot */
.ml-page .ml-loc2{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:28px;align-items:stretch}
.ml-page .ml-loc2__l{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.ml-page .ml-loc2__l li{display:flex;flex-direction:column;gap:12px;padding:20px;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 6px rgba(16,24,40,.05)}
.ml-page .ml-loc2__l h3{font-size:17.5px!important;margin:0 0 4px!important}
.ml-page .ml-loc2__l p{margin:0;font-size:14.5px;line-height:1.5;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-loc2__r{position:relative;min-height:340px;border-radius:16px;overflow:hidden}
.ml-page .ml-loc2__ph,.ml-page .ml-loc2__ph picture,.ml-page .ml-loc2__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-loc2__facts{position:absolute;left:16px;right:16px;bottom:16px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.ml-page .ml-loc2__facts .ml-fact{padding:16px 18px;gap:12px;box-shadow:0 12px 24px -12px rgba(0,0,0,.45)}
.ml-page .ml-loc2__facts .ml-fact b{font-size:34px}
.ml-page .ml-loc2__facts .ml-fact span{font-size:16px}
/* §12 expect: 4 + 4, one line each */
.ml-page .ml-exp .ml-ticks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 28px;columns:auto}
.ml-page .ml-exp .ml-ticks li{margin:0}
.ml-page .ml-exp .ml-ticks span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* §13 glance points: 2 lines at most */
.ml-page .ml-glance li span:last-child{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
/* §14 lists: one line per item */
.ml-page .ml-list .ml-ticks span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* §18 insight titles: 2 lines, lined up */
.ml-page .ml-ins h3{font-size:16.5px!important;min-height:2.5em;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
/* §21: the service points' lines on one line; a lower foot */
.ml-page .ml-svc{padding:14px 0}
.ml-page .ml-svc li{gap:12px}
.ml-page .ml-svc span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-svc b{font-size:15.5px}
.ml-page .ml-svc svg{width:28px;height:28px}
@container (max-width:1180px){
 .ml-page .ml-loc2{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-loc2__r{min-height:300px}
 .ml-page .ml-ladder li+li::before{left:-21px}
 .ml-page .ml-svc span{white-space:normal}
}
@container (max-width:900px){.ml-page .ml-exp .ml-ticks{grid-template-columns:minmax(0,1fr)}}
@container (max-width:767px){
 .ml-page .ml-apps>li{grid-row:auto;display:flex;flex-direction:column}
 .ml-page .ml-loc2__l{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-loc2__r{min-height:0;overflow:visible}
 .ml-page .ml-loc2__ph{display:none}
 .ml-page .ml-loc2__facts{position:static}
 .ml-page .ml-exp .ml-ticks span,.ml-page .ml-list .ml-ticks span,.ml-page .ml-outs2 .ml-ticks b,.ml-page .ml-outs2 .ml-ticks small{white-space:normal}
}
@container (max-width:420px){.ml-page .ml-loc2__facts{grid-template-columns:minmax(0,1fr)}}
/* Tweaks 4 follow-up: below 1180px the cards are narrower: the line limits give way (text wraps, nothing hidden);
   the formats table drops its Delivery column below 900px and stacks its rows on phones */
@container (max-width:1180px){
 .ml-page .ml-facts b,.ml-page .ml-facts li>span:last-child,.ml-page .ml-prob__l b,.ml-page .ml-outs2 .ml-ticks b,.ml-page .ml-outs2 .ml-ticks small,
 .ml-page .ml-list .ml-ticks span,.ml-page .ml-exp .ml-ticks span,.ml-page .ml-app .ml-ticks span,.ml-page .ml-rel b,.ml-page .ml-svc span{white-space:normal;overflow:visible;text-overflow:clip}
 .ml-page .ml-prob>p,.ml-page .ml-fc__b>small,.ml-page .ml-app>p,.ml-page .ml-glance li span:last-child,.ml-page .ml-fac p,.ml-page .ml-rel small,.ml-page .ml-ins h3,
 .ml-page .ml-cc small,.ml-page .ml-five span,.ml-page .ml-loc2__l p{display:block;-webkit-line-clamp:unset;overflow:visible}
 .ml-page a.ml-rel{height:auto;min-height:196px}
}
@container (max-width:1000px){.ml-page .ml-fmt{overflow:hidden}.ml-page .ml-fmt table{min-width:0}}
@container (max-width:900px){.ml-page .ml-fmt th:nth-child(4),.ml-page .ml-fmt td:nth-child(4){display:none}}
@container (max-width:767px){
 .ml-page .ml-fmt thead{display:none}
 .ml-page .ml-fmt tr{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 12px;padding:14px 16px;border-bottom:1px solid var(--line)}
 .ml-page .ml-fmt tbody tr:last-child{border-bottom:0}
 .ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:0;border:0!important;white-space:normal!important}
 .ml-page .ml-fmt td:nth-child(2){grid-column:1/-1;grid-row:2}
 .ml-page .ml-fmt td:nth-child(3){grid-column:1/-1;grid-row:3}
 .ml-page .ml-fmt td:nth-child(5){grid-column:2;grid-row:1;justify-self:end}
}
/* Tweaks 5 (user, 2026-12-16): the hero edge a straight line with rounded top and bottom corners */
.ml-page .ml-hero{--edge:58%;--rad:140px}
.ml-page .ml-hero__ph{left:calc(var(--edge) - var(--rad))}
.ml-page .ml-hero__clip{clip-path:none}
.ml-page .ml-hero__panel,.ml-page .ml-hero__band{position:absolute;top:0;bottom:0;left:0;border-radius:0 var(--rad) var(--rad) 0;pointer-events:none}
.ml-page .ml-hero__panel{z-index:1;width:var(--edge);background:var(--gr);background-image:radial-gradient(ellipse at 0 0,#22375E,transparent 60%)}
.ml-page .ml-hero__band{z-index:1;width:calc(var(--edge) + 18px);background:#2B4472}
.ml-page .ml-hero__in{z-index:2}
@container (max-width:1180px){.ml-page .ml-hero{--edge:60%;--rad:110px}}
@container (max-width:900px){.ml-page .ml-hero__panel,.ml-page .ml-hero__band{display:none}.ml-page .ml-hero__ph{left:auto}}
/* Tweaks 6 (user, 2026-12-16) */
/* §5 area bars: more height; course cards: a simple banner (tint, two soft circles, the area icon, the level chip), 2-line lines */
.ml-page .ml-area__bar{padding:22px 24px}
.ml-page .ml-cc{padding:0 18px;overflow:hidden}
.ml-page .ml-cc__ban{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 -18px 6px;padding:16px 18px;min-height:68px;
 background:radial-gradient(circle at 88% -20%,color-mix(in srgb,var(--c) 22%,transparent) 0 46px,transparent 47px),radial-gradient(circle at 70% 130%,color-mix(in srgb,var(--c) 14%,transparent) 0 34px,transparent 35px),var(--t)}
.ml-page .ml-cc__ban .ml-chip{background:#fff;white-space:nowrap;font-size:12.5px;padding:3px 9px}
.ml-page .ml-cc small{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
/* §1 hero: the bottom corner curves outwards (the green flares to the right along the foot); the top corner stays rounded */
.ml-page .ml-hero__panel,.ml-page .ml-hero__band{border-radius:0 var(--rad) 0 0}
.ml-page .ml-hero__panel::after,.ml-page .ml-hero__band::after{content:"";position:absolute;left:100%;bottom:0;width:var(--rad);height:var(--rad)}
.ml-page .ml-hero__panel::after{background:radial-gradient(circle at 100% 0,transparent calc(var(--rad) - .5px),#192A4A var(--rad))}
.ml-page .ml-hero__band::after{background:radial-gradient(circle at 100% 0,transparent calc(var(--rad) - .5px),#2B4472 var(--rad))}
/* §21: the service strip closer to the buttons */
.ml-page .ml-cta__top{padding:64px 0 36px}
@media (prefers-reduced-motion:reduce){.ml-page *{transition:none!important}.ml-page .ml-card:hover,.ml-page .ml-tile:hover,.ml-page .ml-skill:hover,.ml-page .ml-case:hover{transform:none}}/* Tweaks 7 (2026-12-16): phones */.elementor-widget-html:has(.ml-page){width:100%}.ml-page .ml-app .ml-ticks{align-self:start}.ml-page .ml-more .ml-link{display:inline;line-height:1.5}.ml-page .ml-more .ml-nw{white-space:nowrap}.ml-page .ml-more .ml-link svg{display:inline-block;vertical-align:-3px;margin-left:8px}@container (max-width:767px){.ml-page .ml-cta__copy{max-width:none}.ml-page .ml-cta .ml-btn{white-space:normal;text-align:center}}@container (max-width:480px){.ml-page .ml-area__bar{display:grid;grid-template-columns:auto minmax(0,1fr) auto;column-gap:12px;row-gap:6px;padding:16px}.ml-page .ml-area__bar>.ml-ico{grid-row:1/3;align-self:center}.ml-page .ml-area__n{grid-column:2;font-size:18px}.ml-page .ml-count{grid-column:2;grid-row:2;justify-self:start;padding:3px 10px;font-size:13px}.ml-page .ml-chev{grid-column:3;grid-row:1/3;align-self:center}}
/* ================= Belgium (2026-12-17): Columbia's finish in the Belgium palette, each section's shape from its Belgium mock-up ================= */
.ml-page{--ink:#06081F;--navy:#192A4A;--deep:#071439;--amb:#F5AD3A;--amb2:#E89A1E;--blue:#095CD9;--line:#E6E8EE;--off:#F9F8F9}
.ml-page .ml-bg-o{background:#F9F8F9}.ml-page .ml-bg-m{background:#EDF4FC}.ml-page .ml-bg-c{background:#FCF5EE}
.ml-page .ml-sr{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.ml-page .ml-eye{color:var(--navy)}
.ml-page .ml-eye::before{background:var(--amb)}
.ml-page .ml-eye--w{color:#fff}
.ml-page .ml-eye--c{justify-content:center}
/* the amber brush underline (hero "Belgium", §4 "Most") */
.ml-page .ml-ul{position:relative;white-space:nowrap;padding-bottom:.12em;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 14' preserveAspectRatio='none'%3E%3Cpath d='M3 10c40-7 120-9 194-4' fill='none' stroke='%23F5AD3A' stroke-width='5' stroke-linecap='round'/%3E%3C/svg%3E") left bottom/100% .32em no-repeat}
/* buttons: navy solid · navy outline · amber · white */
.ml-page .ml-btn{background:var(--navy);color:#fff!important;box-shadow:0 8px 18px -10px rgba(7,20,57,.7)}
.ml-page .ml-btn:hover{background:var(--deep);box-shadow:0 14px 24px -12px rgba(7,20,57,.8)}
.ml-page .ml-btn--a{background:var(--amb);color:var(--deep)!important;box-shadow:0 8px 18px -10px rgba(200,120,0,.7)}
.ml-page .ml-btn--a:hover{background:var(--amb2)}
.ml-page .ml-btn--line{background:transparent;color:var(--navy)!important;border:2px solid var(--navy);box-shadow:none}
.ml-page .ml-btn--line:hover{background:var(--navy);color:#fff!important}
.ml-page .ml-btn--w{background:#fff;color:var(--deep)!important;box-shadow:0 8px 18px -10px rgba(0,0,0,.45)}
.ml-page .ml-btn--w:hover{background:#EEF3FB}
.ml-page .ml-link{color:var(--blue);border-bottom-color:currentColor;border-bottom-width:1.5px}
.ml-page .ml-link:hover{color:var(--deep)}
.ml-page .ml-more--l{text-align:left}
.ml-page .ml-pill--u{text-transform:uppercase;letter-spacing:.04em;font-size:12px;font-weight:800}
.ml-page .ml-go{color:var(--blue)}
/* §1 hero: light, the photo right behind an amber curved edge */
.ml-page .ml-hero{background:#F9F8F9;background-image:radial-gradient(ellipse at 0 0,#FFFFFF,transparent 60%)}
.ml-page .ml-hero__panel{background:#F9F8F9;background-image:radial-gradient(ellipse at 0 0,#FFFFFF,transparent 60%)}
.ml-page .ml-hero__band{background:var(--amb)}
.ml-page .ml-hero__panel::after{background:radial-gradient(circle at 100% 0,transparent calc(var(--rad) - .5px),#F9F8F9 var(--rad))}
.ml-page .ml-hero__band::after{background:radial-gradient(circle at 100% 0,transparent calc(var(--rad) - .5px),#F5AD3A var(--rad))}
.ml-page .ml-hero__eye{color:var(--navy)}
.ml-page .ml-hero__eye::before{background:var(--amb)}
.ml-page h1.ml-h1{color:var(--deep)!important}
.ml-page .ml-hero__sub{color:var(--navy)}
.ml-page .ml-hero__p{color:#374151}
.ml-page .ml-hfacts{box-shadow:0 22px 44px -26px rgba(7,20,57,.35)}
/* §2 capability cards: tinted, icon left */
.ml-page .ml-cap{display:flex;gap:16px;align-items:flex-start;background:var(--t);border-color:color-mix(in srgb,var(--c) 22%,#fff)}
.ml-page .ml-cap .ml-sq{background:#fff;box-shadow:0 2px 6px rgba(16,24,40,.06)}
.ml-page .ml-cap h3{margin:2px 0 0!important}
.ml-page .ml-facts{border-color:#DCE6F3;background:linear-gradient(160deg,#FFFFFF 0,#FBFCFE 55%,#F3F7FD 100%)}
.ml-page .ml-facts::before{background:linear-gradient(90deg,var(--navy) 0,var(--navy) 55%,var(--amb) 100%)}
/* card bands: navy, an amber icon in a ring, a thin divider, white title + line, the amber button right; §20 the cream strip */
.ml-page .ml-band{gap:22px;padding:22px 28px;border:0;background:linear-gradient(100deg,#071439 0,#192A4A 70%,#22375E 100%);box-shadow:0 18px 36px -24px rgba(7,20,57,.6)}
.ml-page .ml-band__ic{flex:none;display:grid;place-items:center;width:58px;height:58px;border-radius:50%;border:2px solid var(--amb)}
.ml-page .ml-band__t{padding-left:22px;border-left:1px solid rgba(255,255,255,.22)}
.ml-page .ml-band__t b{color:#fff;font-size:clamp(19px,1.8cqi,24px)}
.ml-page .ml-band__t span{color:rgba(255,255,255,.85)}
.ml-page .ml-band .ml-btn{flex:none}
.ml-page .ml-band--c{background:#FEF6EC;border:1px solid #F1DFC8;box-shadow:0 2px 6px rgba(16,24,40,.04)}
.ml-page .ml-band--c .ml-band__ic{border:0;width:auto;height:auto}
.ml-page .ml-band--c .ml-band__t{padding-left:0;border-left:0}
.ml-page .ml-band--c .ml-band__t b{color:var(--deep)}
.ml-page .ml-band--c .ml-band__t span{color:#374151}
/* §3 course footer link */
.ml-page .ml-prob__c{background:#F8FAFD}
/* §4 featured: a tinted icon square left of the tag and the title; parts on shared rows */
.ml-page .ml-feats>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0}
.ml-page .ml-feats>li>a.ml-fc2{grid-row:span 3;display:grid;grid-template-rows:subgrid;grid-template-columns:minmax(0,1fr);row-gap:0;padding:0;color:inherit}
.ml-page .ml-fc2__top{display:flex;gap:16px;align-items:flex-start;padding:22px 22px 0}
.ml-page .ml-fc2__top .ml-sq{width:64px;height:64px;border-radius:16px}
.ml-page .ml-fc2__tt{min-width:0;display:flex;flex-direction:column;align-items:flex-start;gap:8px}
.ml-page .ml-fc2__tt b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:19px;font-weight:800;line-height:1.25;color:var(--deep)}
.ml-page .ml-fc2>small{padding:12px 22px 0;font-size:15px;line-height:1.5;color:var(--mut);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-fc2__f{display:flex;flex-direction:column;gap:12px;margin:16px 22px 0;padding:14px 0 20px;border-top:1px solid var(--line)}
.ml-page .ml-fc2 .ml-meta{gap:6px 18px;color:#374151}
.ml-page .ml-fc2 .ml-go{font-size:15px;font-weight:800}
.ml-page .ml-fc2:hover .ml-go{color:var(--deep)}
/* §5 catalogue: the open area on a lighter blue than the section */
.ml-page .ml-area.is-open{background:#F7FAFE;border-color:#C9DDF5}
.ml-page .ml-count{background:#E2EEFB;color:var(--navy)}
/* §6 the level guide on white */
.ml-page .ml-ladder{background:#fff;border-color:var(--line)}
.ml-page .ml-ladder li{background:#F9F8F9;border-color:var(--line);border-left-color:var(--c)}
/* §7 compare: row labels with icons */
.ml-page .ml-rl{display:flex;align-items:center;gap:10px}
.ml-page .ml-cmp tbody th{background:#F6F8FC}
.ml-page .ml-cmp .ml-cmp__corner{background:#fff}
/* §8 journey / §12 delivery: the steps left, a panel right */
.ml-page .ml-jgrid{display:grid;grid-template-columns:minmax(0,2.3fr) minmax(0,1fr);gap:28px;align-items:stretch}
.ml-page .ml-jsteps2{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;padding-top:58px}
.ml-page .ml-jsteps2::before{content:"";position:absolute;top:19px;left:10%;right:10%;height:2px;background:#B9CFEA}
.ml-page .ml-jsteps2 li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:22px 12px 20px;border-radius:14px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 20%,#fff);box-shadow:0 2px 6px rgba(16,24,40,.04);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-jsteps2 li:hover{transform:translateY(-3px);box-shadow:0 14px 26px -14px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-jsteps2 li::after{content:"";position:absolute;top:-20px;left:50%;width:2px;height:20px;background:#B9CFEA}
.ml-page .ml-js__dot{position:absolute;top:-58px;left:50%;transform:translateX(-50%);display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--c);color:#fff;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17px;box-shadow:0 0 0 5px #EDF4FC}
.ml-page .ml-jsteps2 h3{font-size:18px!important;margin:2px 0 0!important}
.ml-page .ml-jsteps2 p{margin:0;font-size:14.5px;line-height:1.5}
.ml-page .ml-panel{display:flex;flex-direction:column;padding:0 22px 22px;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:0 2px 6px rgba(16,24,40,.05),0 10px 24px -16px rgba(16,24,40,.18);overflow:hidden}
.ml-page .ml-panel__h{display:flex;align-items:center;gap:12px;margin:0 -22px 18px;padding:14px 22px;background:#E2EEFB}
.ml-page .ml-panel--w .ml-panel__h{background:#FEF3E2}
.ml-page .ml-panel__h b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:21px;line-height:1.2;color:var(--deep)}
.ml-page .ml-panel__h small{display:block;font-size:13.5px;color:#4B5563}
.ml-page .ml-panel .ml-ticks{gap:13px}
.ml-page .ml-ticks--box svg{box-sizing:content-box;padding:2px;border:1.5px solid #1E9E57;border-radius:5px;width:13px;height:13px}
.ml-page .ml-dsteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:24px;align-items:stretch}
.ml-page .ml-dsteps li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:12px 12px 18px;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:0 2px 6px rgba(16,24,40,.05)}
.ml-page .ml-dsteps li+li::before{content:"";position:absolute;left:-17px;top:50%;width:8px;height:8px;border-top:2.5px solid var(--blue);border-right:2.5px solid var(--blue);transform:translateY(-50%) rotate(45deg)}
.ml-page .ml-ds__h{align-self:stretch;display:grid;place-items:center;height:62px;border-radius:10px;background:var(--t)}
.ml-page .ml-dsteps h3{font-size:17px!important;margin:6px 0 0!important}
.ml-page .ml-dsteps p{margin:0;font-size:14px;line-height:1.5}
/* §9 skills: white cards, the level chip over the title */
.ml-page .ml-skill{background:#fff;border-color:var(--line);box-shadow:0 2px 6px rgba(16,24,40,.05)}
.ml-page .ml-skill .ml-chip{background:var(--t);margin-bottom:8px}
.ml-page .ml-skill p{margin:0}
/* §10 applications: white cards, a tinted icon square + the function, 4 one-line ticks */
.ml-page .ml-apps>li{grid-row:span 2}
.ml-page .ml-app__h{background:none;border-bottom:0;padding:20px 22px 0}
.ml-page .ml-app__h .ml-sq{background:var(--t);box-shadow:none}
.ml-page .ml-app .ml-ticks{margin:16px 22px 22px;padding-top:0;border-top:0;gap:9px}
.ml-page .ml-app .ml-ticks svg{color:var(--blue)}
/* §11 in Belgium: cards and fact tiles left, the photo right behind an amber curved edge */
.ml-page .ml-loc3{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:40px;align-items:stretch}
.ml-page .ml-loc2__l li{flex-direction:row;align-items:flex-start;gap:14px}
.ml-page .ml-loc3__facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:16px}
.ml-page .ml-fact--t{background:var(--t);border:1px solid color-mix(in srgb,var(--c) 24%,#fff)}
.ml-page .ml-fact--t span{color:var(--deep);font-size:18px}
.ml-page .ml-fact--t b{font-size:40px}
.ml-page .ml-loc3__r{position:relative;min-height:420px}
.ml-page .ml-loc3__amb{position:absolute;top:0;bottom:26px;left:0;width:58%;border-radius:190px 0 0 0;background:var(--amb)}
.ml-page .ml-loc3__ph{position:absolute;top:16px;right:0;bottom:0;left:16px;border-radius:180px 16px 16px 16px;overflow:hidden;box-shadow:0 22px 40px -24px rgba(7,20,57,.5)}
.ml-page .ml-loc3__ph picture,.ml-page .ml-loc3__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
/* §13 formats: icons in the head and on each format, benefit ticks */
.ml-page .ml-fmt thead th{background:#E2EEFB}
.ml-page .ml-fmt__hh,.ml-page .ml-fmt__n{display:flex;align-items:center;gap:10px}
.ml-page .ml-sq--xs{width:38px;height:38px;border-radius:10px}
.ml-page .ml-ticks--s{gap:4px}
.ml-page .ml-ticks--s li{font-size:13.5px;line-height:1.4}
.ml-page .ml-ticks--s svg{width:15px;height:15px;color:var(--blue)}
.ml-page .ml-dl span{background:#EEF1F6}
/* §14 lists: blue ticks and red ticks; the 5 tinted pills */
.ml-page .ml-list__h{background:#E2EEFB}
.ml-page .ml-list--o .ml-list__h{background:#FCE4E6}
.ml-page .ml-ticks--b svg{color:var(--blue)}
.ml-page .ml-ticks--r svg{color:#F55451}
.ml-page .ml-five2{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:22px}
.ml-page .ml-five2 li{display:flex;align-items:center;justify-content:center;gap:12px;padding:16px 14px;border-radius:14px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 24%,#fff);box-shadow:0 2px 6px rgba(16,24,40,.04)}
.ml-page .ml-five2 b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17px;color:var(--deep)}
/* §15 facilitator tiles 6-up */
.ml-page .ml-g6{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px}
.ml-page .ml-g6>li{display:flex}
.ml-page .ml-ftile{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:14px;padding:28px 14px}
.ml-page .ml-ftile h3{font-size:17.5px!important;margin:0!important}
.ml-page .ml-fline{margin:28px 0 0;text-align:center;font-size:16.5px;color:#1F2937}
/* §16 the quote marks in the card colour */
.ml-page .ml-quote{border-width:1.5px}
/* §17 practice: a tinted head, 4 icon rows */
.ml-page .ml-case2{display:flex;flex-direction:column;width:100%;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 2px 6px rgba(16,24,40,.05),0 10px 24px -16px rgba(16,24,40,.18);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-case2:hover{transform:translateY(-3px);box-shadow:0 18px 32px -16px rgba(16,24,40,.28)}
.ml-page .ml-case2__h{display:flex;align-items:center;gap:14px;padding:18px 20px;background:var(--t);border-bottom:1px solid color-mix(in srgb,var(--c) 20%,#fff)}
.ml-page .ml-case2__h h3{font-size:19px!important;margin:0!important}
.ml-page .ml-case2__h small{display:block;font-size:14px;color:#374151}
.ml-page .ml-case2 dl{margin:0;padding:6px 20px 12px}
.ml-page .ml-case2 dl>div{display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid var(--line)}
.ml-page .ml-case2 dl>div:last-child{border-bottom:0}
.ml-page .ml-case2 dt,.ml-page .ml-case2 dd{display:inline;margin:0;font-size:14.5px;line-height:1.5}
.ml-page .ml-case2 dt{font-weight:800;color:var(--deep)}
.ml-page .ml-case2 dd{color:#374151}
/* §18 insights: a tinted icon square, no coloured top edge */
.ml-page .ml-ins{border-top:1px solid var(--line)}
/* §19 related: tinted cards, icon left, title and line, the arrow right; one size */
.ml-page .ml-g3>li>a.ml-rel2{display:flex;align-items:center;gap:16px;width:100%;height:118px;padding:18px 20px;border-radius:14px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 20%,#fff);color:inherit;transition:transform .25s ease,box-shadow .25s ease}
.ml-page a.ml-rel2:hover{transform:translateY(-3px);box-shadow:0 14px 26px -14px color-mix(in srgb,var(--c) 55%,transparent)}
.ml-page .ml-rel2__t{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.ml-page .ml-rel2__t b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17.5px;line-height:1.3;color:var(--deep);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml-page .ml-rel2__t small{font-size:14px;line-height:1.45;color:#374151;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .ml-rel2__go{flex:none;color:var(--blue);transition:transform .2s ease}
.ml-page a.ml-rel2:hover .ml-rel2__go{transform:translateX(3px)}
/* §20 FAQ: the open question in navy */
.ml-page .ml-faq[open]{border-color:#B5CFF0;box-shadow:0 14px 28px -18px rgba(25,42,74,.4)}
/* §21 CTA: full width, the Grand-Place behind a navy wash, centred */
.ml-page .ml-cta3{position:relative;overflow:hidden;background:var(--deep);text-align:center;scroll-margin-top:80px}
.ml-page .ml-cta3__ph{position:absolute;inset:0}
.ml-page .ml-cta3__ph picture,.ml-page .ml-cta3__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-cta3__ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,20,57,.84) 0,rgba(25,42,74,.8) 55%,rgba(7,20,57,.92) 100%)}
.ml-page .ml-cta3::before{content:"";position:absolute;z-index:1;top:0;left:0;width:120px;height:120px;background:linear-gradient(135deg,var(--amb) 0 38%,transparent 38%)}
.ml-page .ml-cta3__in{position:relative;z-index:2;padding-top:68px;padding-bottom:40px;max-width:940px}
.ml-page .ml-cta3 h2.ml-h2{color:#fff!important;font-size:clamp(28px,2.8cqi,40px)!important}
.ml-page .ml-cta3__p{margin:0 auto;max-width:720px;color:rgba(255,255,255,.9);font-size:17.5px;line-height:1.6}
.ml-page .ml-cpts{display:flex;flex-wrap:wrap;justify-content:center;gap:12px 0;margin-top:26px}
.ml-page .ml-cpts li{display:flex;align-items:center;gap:10px;padding:0 22px;color:#fff;font-size:16px}
.ml-page .ml-cpts li+li{border-left:1px solid rgba(255,255,255,.3)}
.ml-page .ml-cta3 .ml-btns{justify-content:center}
.ml-page .ml-cta3__foot{position:relative;z-index:2;border-top:1px solid rgba(255,255,255,.14);background:rgba(0,0,0,.22)}
.ml-page .ml-cta3 .ml-svc li{justify-content:center}
.ml-page .ml-cta3 .ml-svc b{white-space:nowrap}
/* review fixes before the hand-over (2026-12-17): wider capability cards, unclamped §11 lines, the formats columns, 2-line related titles */
@container (min-width:1181px){.ml-page .ml-what{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)}}
.ml-page .ml-cap .ml-sq{width:46px;height:46px}
.ml-page .ml-loc3{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)}
.ml-page .ml-loc3 .ml-loc2__l p{display:block;-webkit-line-clamp:unset;overflow:visible}
.ml-page .ml-fmt table{table-layout:fixed}
.ml-page .ml-fmt thead th:nth-child(1){width:18%}.ml-page .ml-fmt thead th:nth-child(2){width:15%}.ml-page .ml-fmt thead th:nth-child(3){width:22%}.ml-page .ml-fmt thead th:nth-child(4){width:19%}.ml-page .ml-fmt thead th:nth-child(5){width:26%}
.ml-page .ml-fmt tbody th{white-space:normal}
.ml-page .ml-fmt td:nth-child(2){white-space:normal}
.ml-page .ml-g3>li>a.ml-rel2{height:136px}
.ml-page .ml-rel2__t b{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
/* widths */
@container (max-width:1180px){
 .ml-page .ml-jgrid{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-g6{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-loc3{grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:28px}
 .ml-page .ml-g3>li>a.ml-rel2{height:auto;min-height:118px}
 .ml-page .ml-rel2__t b{white-space:normal}
 .ml-page .ml-rel2__t small,.ml-page .ml-fc2>small{display:block;-webkit-line-clamp:unset;overflow:visible}
 .ml-page .ml-cta3 .ml-svc b{white-space:normal}
}
@container (max-width:1000px){
 .ml-page .ml-loc3{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-loc3__r{min-height:320px}
 .ml-page .ml-five2{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ml-page .ml-dsteps{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:20px}
 .ml-page .ml-dsteps li:nth-child(4)::before{display:none}
}
@container (max-width:767px){
 .ml-page .ml-feats>li{grid-row:auto;display:flex}
 .ml-page .ml-feats>li>a.ml-fc2{display:flex;flex-direction:column}
 .ml-page .ml-fc2__f{margin-top:auto}
 .ml-page .ml-jsteps2{grid-template-columns:minmax(0,1fr);padding-top:0;gap:12px}
 .ml-page .ml-jsteps2::before,.ml-page .ml-jsteps2 li::after{display:none}
 .ml-page .ml-jsteps2 li{display:grid;grid-template-columns:auto auto minmax(0,1fr);align-items:center;text-align:left;column-gap:12px;row-gap:4px}
 .ml-page .ml-js__dot{position:static;transform:none;box-shadow:none;grid-row:1/3}
 .ml-page .ml-jsteps2 li>.ml-ico{grid-row:1/3}
 .ml-page .ml-jsteps2 h3{grid-column:3;margin:0!important}
 .ml-page .ml-jsteps2 p{grid-column:3}
 .ml-page .ml-dsteps{grid-template-columns:minmax(0,1fr);gap:12px}
 .ml-page .ml-dsteps li{flex-direction:row;flex-wrap:wrap;text-align:left;align-items:center;column-gap:14px;padding:12px 14px}
 .ml-page .ml-dsteps li::before{display:none}
 .ml-page .ml-ds__h{align-self:auto;width:56px;height:56px}
 .ml-page .ml-dsteps h3{margin:0!important}
 .ml-page .ml-dsteps p{flex-basis:100%}
 .ml-page .ml-g6{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
 .ml-page .ml-five2{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-loc3__r{display:none}
 .ml-page .ml-loc3__facts{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}
 .ml-page .ml-fmt td:nth-child(5){grid-column:1/-1;grid-row:4;justify-self:stretch}
 .ml-page .ml-band__ic{display:none}
 .ml-page .ml-band__t{padding-left:0;border-left:0}
 .ml-page .ml-cpts{flex-direction:column;align-items:center;gap:10px}
 .ml-page .ml-cpts li+li{border-left:0}
 .ml-page .ml-cta3::before{width:70px;height:70px}
 .ml-page .ml-cta3 .ml-svc li{justify-content:flex-start}
}
@container (max-width:420px){
 .ml-page .ml-five2,.ml-page .ml-loc3__facts{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-fc2__top{flex-direction:column}
}
/* ---------------- Tweaks 1 (user, 2026-12-17) */
/* §8 journey: the numbered dots inside the cards, short connectors between them; the cards and the Outcomes panel share
   their top and bottom edges (the panel's content unchanged, its spacing tighter) */
@container (min-width:1181px){.ml-page .ml-jgrid{grid-template-columns:minmax(0,1.95fr) minmax(0,1fr)}}
.ml-page .ml-jsteps2{padding-top:0;gap:14px}
.ml-page .ml-jsteps2::before,.ml-page .ml-jsteps2 li::after{display:none}
.ml-page .ml-jsteps2 li{justify-content:flex-start;gap:10px;padding:18px 10px}
.ml-page .ml-jsteps2 li>.ml-ico{margin-top:auto}
.ml-page .ml-jsteps2 p{margin-bottom:auto}
.ml-page .ml-jsteps2 li+li::before{content:"";position:absolute;top:37px;left:-15px;width:16px;height:2px;background:#B9CFEA}
.ml-page .ml-js__dot{position:static;transform:none;margin-bottom:2px;box-shadow:0 0 0 4px #fff,0 0 0 5px color-mix(in srgb,var(--c) 35%,#fff)}
.ml-page #ml-journey .ml-panel__h{padding:12px 22px;margin-bottom:14px}
.ml-page #ml-journey .ml-panel .ml-ticks{gap:10px}
/* §9 skills: a banner in the level's colour across the card top, the icon on a white disc in it */
.ml-page .ml-skill--b{flex-direction:column;align-items:stretch;gap:0;padding:0;overflow:hidden}
.ml-page .ml-sb{position:relative;flex:none;height:84px;color:var(--c);background:linear-gradient(120deg,var(--t) 0%,color-mix(in srgb,var(--t) 40%,#fff) 100%);border-bottom:1px solid color-mix(in srgb,var(--c) 16%,#fff);overflow:hidden}
.ml-page .ml-sb__bg{position:absolute;inset:0;display:block;width:100%;height:100%}
.ml-page .ml-sb__ic{position:absolute;left:20px;top:50%;transform:translateY(-50%);display:grid;place-items:center;width:62px;height:62px;border-radius:50%;background:#fff;box-shadow:0 6px 14px -8px color-mix(in srgb,var(--c) 60%,transparent)}
.ml-page .ml-skill__b{padding:18px 22px 22px}
/* §11 the map panel (the photo and its amber frame gone) */
.ml-page .ml-loc3__r.ml-mapp{display:flex;flex-direction:column;min-height:0;padding:22px 24px 16px;border-radius:16px;border:1px solid #C5DCF6;background-color:#fff;background-image:radial-gradient(circle at 1px 1px,#DCE7F5 1px,transparent 0);background-size:18px 18px;box-shadow:0 2px 6px rgba(16,24,40,.05),0 10px 24px -16px rgba(16,24,40,.18)}
.ml-page .ml-mapp__m{position:relative;flex:1;min-height:240px}
.ml-page .ml-mapp__m svg{position:absolute;inset:0;display:block;width:100%;height:100%}
.ml-page .ml-kmap .km-land{fill:#D6E6F8;stroke:#192A4A;stroke-width:1.4;stroke-linejoin:round}
.ml-page .ml-kmap .km-borders{fill:none;stroke:#fff;stroke-width:1.6;stroke-linejoin:round}
.ml-page .ml-kmap .km-pin{fill:#095CD9;stroke:#fff;stroke-width:1.2}
.ml-page .ml-kmap .km-r1 .km-pin{fill:#F5AD3A}
.ml-page .ml-kmap .km-eye{fill:#fff}
.ml-page .ml-kmap .km-label{font:700 11.5px 'Inter',system-ui,sans-serif;fill:#071439;paint-order:stroke;stroke:#fff;stroke-width:3.5px;stroke-linejoin:round}
.ml-page .ml-mapp__k{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 18px;margin:10px 0 0;font-size:13.5px;color:#374151}
.ml-page .ml-mapp__k span{display:inline-flex;align-items:center;gap:7px}
.ml-page .ml-mapp__a::before,.ml-page .ml-mapp__b::before{content:"";width:10px;height:10px;border-radius:50%;background:#F5AD3A}
.ml-page .ml-mapp__b::before{background:#095CD9}
/* §15 the closing line as a navy banner card */
.ml-page .ml-fband{position:relative;display:flex;align-items:center;justify-content:center;gap:18px;margin:32px 0 0;padding:20px 32px;border-radius:16px;overflow:hidden;background:linear-gradient(100deg,#071439 0,#192A4A 70%,#22375E 100%);box-shadow:0 18px 36px -24px rgba(7,20,57,.6)}
.ml-page .ml-fband::before{content:"";position:absolute;left:0;top:0;bottom:0;width:5px;background:var(--amb)}
.ml-page .ml-fband__ic{flex:none;display:grid;place-items:center;width:52px;height:52px;border-radius:50%;border:2px solid var(--amb)}
.ml-page .ml-fband p{margin:0;color:#fff;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:700;font-size:clamp(16px,1.5cqi,19px);line-height:1.4}
/* §17 practice: rows on a 2-line grid */
.ml-page .ml-case2__h>span{min-width:0}
.ml-page .ml-case2 dl>div>span{font-size:14.5px;line-height:1.5}
/* §18 insights: a small banner with the icon in it */
.ml-page .ml-ins{padding:0;gap:8px;overflow:hidden}
.ml-page .ml-sb--s{height:64px;margin-bottom:4px}
.ml-page .ml-sb--s .ml-sb__ic{left:16px;width:46px;height:46px}
.ml-page .ml-ins h3,.ml-page .ml-ins p{margin-left:18px!important;margin-right:18px!important}
.ml-page .ml-ins h3{display:block;-webkit-line-clamp:unset;overflow:visible;min-height:2.5em}
.ml-page .ml-ins p{margin-bottom:20px!important}
/* the line limits hold from 1300 px, the full content width (below it they give way: at 1200 they cut rows) */
@container (min-width:1300px){
 .ml-page .ml-jsteps2 p,.ml-page .ml-ins p{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
 .ml-page .ml-skill--b p{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:2lh}
 .ml-page .ml-case2__h small{white-space:nowrap}
 .ml-page .ml-case2 dl>div>span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:3em}
}
@container (max-width:767px){
 .ml-page .ml-jsteps2 li+li::before{display:none}
 .ml-page .ml-jsteps2 li{padding:14px;gap:4px 12px}
 .ml-page .ml-jsteps2 li>.ml-ico,.ml-page .ml-jsteps2 p{margin:0}
 .ml-page .ml-fband{justify-content:flex-start;padding:18px 20px 18px 24px}
}
@container (max-width:480px){
 .ml-page .ml-kmap .km-label{font-size:12px}
 .ml-page .ml-fband__ic{display:none}
}
"""


JS = r"""<script>
(function(){var root=document.querySelector('.ml-page');if(!root)return;
/* same-page links: smooth, below the sticky header */
root.addEventListener('click',function(e){var a=e.target.closest('a[href^="#ml-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();var y=t.getBoundingClientRect().top+window.pageYOffset-80;window.scrollTo({top:y,behavior:'smooth'});});
/* FAQ: closed on load, one open at a time */
var faqs=root.querySelectorAll('details.ml-faq');faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d&&o.open)o.open=false;});});});
/* catalogue accordion: first open, one at a time */
var areas=[].slice.call(root.querySelectorAll('.ml-area'));
areas.forEach(function(li){var b=li.querySelector('.ml-area__bar'),p=li.querySelector('.ml-area__p');
 b.addEventListener('click',function(){var open=b.getAttribute('aria-expanded')==='true';
  areas.forEach(function(o){var ob=o.querySelector('.ml-area__bar');ob.setAttribute('aria-expanded','false');o.querySelector('.ml-area__p').hidden=true;o.classList.remove('is-open');});
  if(!open){b.setAttribute('aria-expanded','true');p.hidden=false;li.classList.add('is-open');}});});
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Poppins:wght@600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n')

# ---------------------------------------------------------------- the colour functions kti_mother reads (the domain's corporate mother page,
# later): the Afghanistan reference stylesheet's named colours → the Belgium palette (DESIGN.md → Build values)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)
def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))
FIXED = {"#0f2922": "#06081f", "#0f2821": "#06081f", "#1d2a27": "#06081f", "#3b4d44": "#374151", "#4f645a": "#4b5563",
         "#4d6258": "#4b5563", "#56625f": "#4b5563", "#64796e": "#6b7280", "#6e8378": "#6b7280", "#91a49a": "#9ca3af",
         "#5c7a34": "#192a4a", "#c98a26": "#f5ad3a", "#6d4c6e": "#7c4ddb", "#2f7d6d": "#095cd9", "#a8432f": "#f55451", "#24584a": "#192a4a"}
def recolour_hex(h):
    h = h.lower()
    if h in FIXED:
        return FIXED[h]
    r, g, b = _hex(h)
    hue, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hue *= 360
    if sat < .05:
        return h
    if 140 <= hue <= 175:                       # deep greens → the Belgium navy
        return _out(_hls(220, min(light, .32), min(.5, sat * 1.1)))
    if 30 <= hue <= 55 and light < .8:          # gold → the mock-ups' amber
        return _out(_hls(37, max(light, .58), .9))
    if hue <= 55:                               # creams → the cream
        return _out(_hls(30, max(light, .95), min(sat, .7)))
    return h
def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"

# ---------------------------------------------------------------- write (Elementor: ONE HTML widget, no markers, the site's footer)
CSS = ks.base_css(X, VARS, ROT, fonts=("Inter", "Plus Jakarta Sans")) + NG
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", "".join(H), flags=re.S)
text = re.sub(r"<[^>]+>", " ", body)
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != FOLDER and os.path.isdir(os.path.join(ROOT, "countries", d))]
assert not [o for o in OTHERS if re.search(rf"\b{o}\b", text)], [o for o in OTHERS if re.search(rf"\b{o}\b", text)]
assert not re.search(r"\d{2,3}[+%]|\b\d{1,3},\d{3}\+|\b\d\.\d/5\b", text), "a statistic (none published, Q3)"
assert not re.search(r"\b(elevate|unlock|unleash|empower(?:s|ed|ing)?|seamless|cutting-edge|world-class|transformative|holistic|leverage|robust|delve)\b", text, re.I), "machine-made words (content-rules.md)"
assert not re.search(r"\b(organization|prioritize|program)\b", text), "UK spelling"
assert "[forminator_form" not in body and "ml-enquire" not in body, "no enquiry section (user, 2026-12-14)"
for h in re.findall(r'href="(#[^"]+)"', body):
    assert re.search(rf'\sid="{h[1:]}"', body), h
assert len(re.findall(r"<details\b", body)) == 10
n = ks.write_page(OUT, X, CSS, H, JS, FONTS, attrs=" data-site-footer")
print(f"{OUT}: {n} bytes · {len(H)} sections ({', '.join(ORDER)}) · site footer")
