#!/usr/bin/env python3
"""Columbia · Leadership mother page ("Leadership Training Courses in Columbia", products/motherpages-leadership).

  python3 -I countries/Columbia/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/columbia-motherpages-leadership.html

Stage 2, 2026-12-16, for the section map approved 2026-12-16 (user: "section map approved", every default of its
13 open questions). An ELEMENTOR site (Astra): ONE HTML widget (no form: every enquiry button → the Contact page in a
new tab, product rule 2026-12-14), the wrapper `.ml-page` with data-site-footer (the theme footer is the global KTI
footer), no markers (kti.elCreate / kti.elPut encode it).
- the WORDS: the checklist's 21 sections in its order, the live page 8495's 44 courses (course-catalogue.md, the
  mock-ups' 5 areas), "online & face to face" and "half a day to five days", its 38 cities, the 3 reviews the
  Customized page 9758 quotes word for word; no statistics, no trust line, no brochure band, no article links;
  "Columbia" only in the H1 (and Yoast), "Colombia" in the running text (Q2); UK spelling.
- the LOOK (DESIGN.md): each section drawn from its Columbia mock-up section (deep-green hero with the curved edge,
  pastel tiles and cards, yellow buttons, pale-blue course pills, the accordion, the green band with the yellow
  diagonal), in the house finish (14px cards with a soft shadow, card bands, the FAQ's two columns of five); heavy
  uppercase Plus Jakarta Sans H2s, Inter text; every icon from the shared Style D library (kti_cardart, default 13),
  in the mock-ups' colour rotation.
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
FOLDER = S.product_dir_country              # "Columbia": the folder and the live page's title (the H1, Q2)
COUNTRY = "Colombia"                        # the running text (Q2: the site footer, the Customized and Contact pages)
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
CONTACT = SITE + "/contact/"                # DOMAIN.md → Contact (220); no enquiry section (user, 2026-12-14)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"   # the source the Customized page 9758 links (no reviews page here)
ext = kb.ext
X = "ml"

# ---------------------------------------------------------------- palette (DESIGN.md → Build values)
_dm = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
D = {k: json.loads(v) for k, v in re.findall(r"^\| `(\w+)` \| `(.+?)` \|", _dm, flags=re.M)}
VARS, ROT, TONES = D["VARS"], D["ROT"], D["TONES"]
GREEN, YELLOW = VARS["n"], VARS["a"]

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
assert N == 44 and len(AREAS) == 5, (N, len(AREAS))
C = COURSES.__getitem__
CITIES = [c.strip() for c in re.sub(r"\s*\([^)]*\)", "", S.field("cities").split(":", 1)[1]).split(",")]
assert len(CITIES) == 38, len(CITIES)

# ---------------------------------------------------------------- photos (stand-ins: DOMAIN.md → Stand-in images; none shown on another public page, 2026-12-16)
PHOTOS = {"IMG-01": ("2026/12/case-study-technology-colombia.webp", 9913, 1344, 896, "50% 35%"),    # §1 hero: facilitator with a team
          "BG-01": ("2026/12/medellin-skyline-mountains.webp", 9920, 1344, 896, "50% 55%"),        # §8 band: Medellín towers and hills
          "IMG-02": ("2026/12/bogota-skyline-andes.webp", 9909, 1344, 896, "50% 55%"),             # §11 strip: a skyline and the Andes
          "IMG-03": ("2026/12/medellin-skyline-mountains.webp", 9920, 1344, 896, "50% 40%"),       # §17 card 1
          "IMG-04": ("2026/12/cartagena-walled-city.webp", 9910, 1344, 896, "50% 45%"),            # §17 card 2
          "IMG-05": ("2026/12/bogota-skyline-andes.webp", 9909, 1344, 896, "50% 40%"),             # §17 card 3
          "IMG-06": ("2026/12/about-us-colombia-hero.webp", 9906, 1344, 896, "50% 35%")}           # §21 CTA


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


TV = {t: t for t in ("green", "orange", "red", "blue", "purple", "yellow", "teal")}
LVT = {"Foundation": "green", "Intermediate": "blue", "Advanced": "red"}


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


def band(icon, tone, title, line, text, href):
    """A card band (D8): pale yellow, icon, title, line, yellow button right; 16px corners (U38), 2–3 sections apart (U39)."""
    return (f'<div class="ml-band"><span class="ml-band__ic">{I(icon, tone, 40, "#FDF2DB")}</span>'
            f'<span class="ml-band__t"><b>{title}</b><span>{line}</span></span>{btn(href, text)}</div>')


def ticks(items, cls="ml-ticks"):
    return f'<ul class="{cls}">' + "".join(f'<li>{L("check", 18, 3)}<span>{x}</span></li>' for x in items) + "</ul>"


H = []


def sec(sid, body, bg="w", cls=""):
    H.append(f'<section id="ml-{sid}" class="ml-section ml-bg-{bg}{(" " + cls) if cls else ""}"><div class="ml-wrap">{body}</div></section>')


# ================================================================ §1 HERO (1-s01: green panel, photo right; Tweaks 1, user 2026-12-16: the panel's edge
# as the user drew it in red (a big rounded top-right corner, a straight edge down, then flaring out under the photo's rounded foot),
# a thin yellow line along it; the fact strip in Qatar's manner: one white rounded strip across the content width, straddling
# the hero's foot, each fact an icon in a tinted square + a bold value + a line)
hfacts = [("book", "green", f"{N} Courses", f"{len(AREAS)} capability areas"), ("column-chart", "blue", "All Levels", "New to senior leaders"),
          ("monitor", "orange", "3 Formats", "Onsite, virtual or blended"), ("gears", "purple", "Customised", f"For {COUNTRY}n organisations")]
EDGE = "M0,0 C.18,0 .28,.07 .28,.24 L.28,.74 C.28,.92 .32,1 .44,1"      # the panel's edge in the photo box (0–1 units)
H.append(f'''<section id="ml-hero" class="ml-hero"><div class="ml-hero__ph" data-img="IMG-01">
<svg class="ml-hero__defs" width="0" height="0" aria-hidden="true" focusable="false"><clipPath id="ml-heroclip" clipPathUnits="objectBoundingBox"><path d="{EDGE} L1,1 L1,0 Z"/></clipPath></svg>
<div class="ml-hero__clip">{pic("IMG-01", "ml-hero__img", hero=True)}</div>
<svg class="ml-hero__line" viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="{EDGE}" fill="none" stroke="#FCD253" stroke-width="3" vector-effect="non-scaling-stroke"/></svg></div>
<div class="ml-wrap ml-hero__in"><div class="ml-hero__copy">
<p class="ml-hero__eye">Leadership development for {COUNTRY}n organisations</p>
<h1 class="ml-h1">Leadership Training Courses in {FOLDER}</h1>
<p class="ml-hero__sub">Build Better Leaders. Drive Real Business Results.</p>
<p class="ml-hero__p">Practical, hands-on leadership training for new managers through to senior executives in {COUNTRY}: communication, coaching, team leadership, strategy, change and performance, onsite or live online.</p>
<div class="ml-btns">{btn("#ml-catalogue", "Browse All Courses")}{ext(CONTACT, "Help Me Choose a Course", "ml-btn ml-btn--wline")}</div></div></div>
<div class="ml-wrap ml-hero__fw"><ul class="ml-hfacts">{"".join(f'<li><span class="ml-sq t-{t}">{I(i, t, 30, tint(t))}</span><span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in hfacts)}</ul></div></section>''')

# ================================================================ §2 WHAT IS (Tweaks 1, user 2026-12-16: "follow the style of Qatar's but adapt to Columbia":
# copy left, 2 × 2 capability cards right, then the facts panel (3 × 2 mini-cards on a soft gradient with a green-to-yellow top
# line), the centred link; 1-s02's nine tiles are now these 4 cards + 6 facts)
caps = [("mindset", "green", "Lead Yourself", "Build self-awareness, focus and resilience."),
        ("people", "red", "Lead a Team", "Bring out the best in your team and deliver results together."),
        ("plant", "purple", "Develop Others", "Coach, give useful feedback and build leadership capability in your team."),
        ("cycle", "blue", "Lead Change", "Guide people through change with clarity, confidence and care.")]
facts = [("trophy", "green", "Best For", "Organisations of every size"), ("target", "orange", "Common Goals", "Alignment, focus and execution"),
         ("layers", "blue", "Learning Levels", "New managers to senior executives"), ("hourglass", "red", "Typical Duration", "Half a day to 5 days"),
         ("calendar", "purple", "Delivery Options", f"Onsite in {COUNTRY}, live online or blended"), ("gears", "teal", "Customisation", "Your industry, goals and challenges")]
sec("what", f'''<div class="ml-what"><div class="ml-what__copy">{head("Leadership training explained", "What Is Leadership Training for Organisations?")}
<p>Leadership training builds the judgement, communication and people skills your leaders need to perform, drive results and create positive, high-trust work environments.</p>
<p>We use practical frameworks, real workplace scenarios and business priorities in {COUNTRY} to develop the leadership capabilities that help teams execute, collaborate and grow.</p>
<p>Our programmes support leaders at every stage, from first-time supervisors and team leaders to established managers and senior executives, and every course can be customised to your organisation.</p></div>
<ul class="ml-caps">{"".join(f'<li class="ml-card ml-cap t-{t}"><span class="ml-sq">{I(i, t, 30, tint(t))}</span><h3>{h}</h3><p>{q}</p></li>' for i, t, h, q in caps)}</ul></div>
<ul class="ml-facts">{"".join(f'<li class="t-{t}"><span class="ml-sq ml-sq--s">{I(i, t, 24, tint(t))}</span><span><b>{h}</b>{q}</span></li>' for i, t, h, q in facts)}</ul>
<p class="ml-more"><a class="ml-link" href="#ml-catalogue">Available courses: {N} courses across {len(AREAS)} capability areas{L("arrow", 18)}</a></p>''', "w")

# ================================================================ §3 PROBLEMS (1-s03/04: 6 white cards, tag pill, question, line, course pill) + the band
probs = [("people", "orange", "New Team", "red", "Stepping into management for the first time?", "Build the core leadership and people skills to lead with confidence.", "Leadership Skills for New Managers"),
         ("target", "red", "Execution", "yellow", "Struggling to get things done through others?", "Give your team clear direction, stronger focus and better follow-through.", "Delegation and Empowerment"),
         ("plant", "green", "Team Growth", "purple", "Want to develop your people further?", "Use coaching, feedback and real opportunities to build capability.", "Coaching and Mentoring Skills"),
         ("network", "red", "Influence", "red", "Need to lead and get buy-in without formal authority?", "Build influence, collaboration and alignment across the business.", "Leadership and Influence"),
         ("column-chart", "orange", "Performance", "purple", "Dealing with inconsistency or lower performance?", "Have effective performance conversations and drive higher standards.", "Performance Management"),
         ("cycle", "blue", "Change", "blue", "Leading a change or new business initiative?", "Build alignment, manage resistance and keep your team focused on what matters.", "Change Management and Leadership")]
def prob(i, t, tag, tt, q, line, c):
    return (f'<li class="ml-card ml-prob">{I(i, t, 52)}<div><span class="ml-pill t-{tt}">{tag}</span><h3>{q}</h3><p>{line}</p>'
            + ext(C(c)["url"], f'Take the {c} Course{L("arrow", 16)}', "ml-cpill") + "</div></li>")
sec("problems", head("Start with the problem", "What Are You Trying to Fix in Your Team?",
                     "Pick the challenge that sounds most like your team today; each one points to a course that tackles it.")
    + f'<ul class="ml-g3">{"".join(prob(*p) for p in probs)}</ul>'
    + band("star", "yellow", "Not sure which course is right?", "Tell us your goals and we’ll recommend the best fit for your team.", "Get a Recommendation", CONTACT), "o")

# ================================================================ §4 FEATURED (2-s01: 6 white cards, icon left, tag, title, line, meta row, centred pill)
feat = [("plant", "green", "Core Skills", "Foundations of Leadership", "Build essential leadership mindsets, behaviours and skills to lead yourself, others and for lasting impact.", "New and aspiring leaders"),
        ("chat", "blue", "Leadership", "Leadership Communication", "Strengthen your ability to inspire, align and influence with clarity, empathy and business impact.", "Managers and team leaders"),
        ("target", "red", "Strategy", "Strategic Leadership", "Develop a strategic mindset, see the bigger picture and turn ideas into aligned action for greater results.", "Senior leaders"),
        ("ladder", "purple", "Change", "Change Management and Leadership", "Lead through change with confidence, engage your team and create momentum for successful change.", "Managers leading change"),
        ("people", "orange", "Inclusion", "Inclusive Leadership", "Build more inclusive, engaged and high-performing teams by valuing diverse perspectives and fostering belonging.", "Managers and team leaders"),
        ("monitor", "blue", "Digital", "Leadership in Digital Transformation", "Lead people, purpose and change in a digital world, and build the mindset and capabilities to drive innovation.", "Senior leaders")]
TAGT = {"Core Skills": "green", "Leadership": "blue", "Strategy": "purple", "Change": "purple", "Inclusion": "yellow", "Digital": "blue"}
def fcard(i, t, tag, c, line, aud):
    inner = (f'<span class="ml-feat__top">{I(i, t, 56)}<span><span class="ml-pill t-{TAGT[tag]}">{tag}</span><b>{c}</b></span></span>'
             f'<span class="ml-feat__p">{line}</span>'
             f'<span class="ml-meta"><span>{I("column-chart", "orange", 16)}{C(c)["level"]}</span><span>{I("people", "blue", 16)}{aud}</span><span>{I("monitor", "green", 16)}Onsite or online</span></span>'
             f'<span class="ml-vpill">View Course{L("arrow", 16)}</span>')
    return "<li>" + ext(C(c)["url"], inner, "ml-card ml-feat") + "</li>"
sec("featured", head("Most requested", "Featured Courses", f"Six leadership courses organisations in {COUNTRY} ask for most, from first leadership steps to strategy and digital change.")
    + f'<ul class="ml-g3">{"".join(fcard(*f) for f in feat)}</ul>', "w")

# ================================================================ §5 CATALOGUE (2-s02: the accordion, first open, one at a time; course cards 4-up)
AREA = [("book", "green"), ("chat", "red"), ("compass", "orange"), ("people", "blue"), ("bank", "purple")]
def ccard(c, t):
    return ("<li>" + ext(c["url"], f'<b>{c["name"]}</b><small>{c["line"]}</small><span class="ml-cc__f">{lv(c["level"])}<span class="ml-go">View course{L("arrow", 15)}</span></span>', "ml-cc")
            .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
acc = []
for k, a in enumerate(AREAS):
    i, t = AREA[k]
    op = k == 0
    acc.append(f'<li class="ml-area t-{t}{" is-open" if op else ""}"><h3 class="ml-area__h"><button type="button" class="ml-area__bar" id="ml-ab{k + 1}" '
               f'aria-expanded="{"true" if op else "false"}" aria-controls="ml-ap{k + 1}">{I(i, t, 36, "#fff")}'
               f'<span class="ml-area__n">{a["name"]}<small>{a["line"]}</small></span>'
               f'<span class="ml-count">{len(a["courses"])} Courses</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></button></h3>'
               f'<div class="ml-area__p" id="ml-ap{k + 1}" role="region" aria-labelledby="ml-ab{k + 1}"{"" if op else " hidden"}>'
               f'<ul class="ml-ccs">{"".join(ccard(c, t) for c in a["courses"])}</ul></div></li>')
sec("catalogue", head("Course directory", "Browse All Leadership Courses",
                      f"{N} leadership courses across {len(AREAS)} capability areas. Open an area, then any course for its objectives, outline and delivery options.")
    + f'<ul class="ml-acc">{"".join(acc)}</ul>', "o")

# ================================================================ §6 PATHWAYS (2-s03: 3 tinted cards, focus pill, 3 numbered courses; the legend bar)
paths = [("people", "green", "New &amp; Aspiring Leaders", "Build a strong leadership foundation, get practical skills and gain confidence to lead your next step.", "plant", "Foundation Focus",
          ["Foundations of Leadership", "Leadership Communication", "Inclusive Leadership"]),
         ("briefcase", "blue", "Established Managers", "Strengthen your impact, grow your people and drive performance across your team and organisation.", "column-chart", "Intermediate Focus",
          ["Change Management and Leadership", "Coaching and Mentoring Skills", "Leading High-Performance Teams"]),
         ("trophy", "red", "Senior Leaders", "Lead at a broader level, create lasting business value and shape the future of your organisation.", "rocket", "Advanced Focus",
          ["Strategic Leadership", "Leadership in Digital Transformation", "Intensive 5 Full Days Leadership Mastery"])]
def path(i, t, h, p, fi, focus, cs):
    rows = "".join(f'<li><span class="ml-num">{n}</span>' + ext(C(c)["url"], c, "ml-path__c") + lv(C(c)["level"]) + "</li>" for n, c in enumerate(cs, 1))
    return (f'<li class="ml-path t-{t}"><div class="ml-path__top">{I(i, t, 48, tint(t))}<h3>{h}</h3></div><p>{p}</p>'
            f'<span class="ml-focus t-{t}">{I(fi, t, 22, _mix(TONES[t][0], tint(t), .22))}{focus}</span><ol>{rows}</ol></li>')
legend = [("plant", "green", "Foundation", "Build core leadership skills"), ("column-chart", "blue", "Intermediate", "Deepen and apply your leadership"),
          ("rocket", "red", "Advanced", "Lead strategic change and transformation")]
sec("pathways", head("Find your starting point", "Who It’s For and Where to Start",
                     "Three starting points, matched to where your leaders are today. Each lists three courses to begin with.")
    + f'<ul class="ml-g3 ml-paths">{"".join(path(*p) for p in paths)}</ul>'
    + '<div class="ml-legend"><b>Learning Pathways</b><ul>' + "".join(f'<li>{I(i, t, 22, "#FDF8EC")}<span><b>{n}</b> = {d}</span></li>' for i, t, n, d in legend) + "</ul></div>", "w")

# ================================================================ §7 COMPARE (3-s01: tinted column heads with icons, row labels left; phones: 4 stacked cards)
cmp = [("Foundations of Leadership", "people", "green", "New and emerging leaders building core leadership capabilities.", "Core leadership skills, mindset and team influence.", "Build confidence, lead with purpose and create team alignment."),
       ("Leadership Communication", "chat", "purple", "Leaders who want to influence, align and engage their teams.", "Clear, empathetic and high-impact communication.", "Communicate with clarity, build trust and drive collaboration."),
       ("Change Management and Leadership", "layers", "blue", "Leaders driving transformation, adoption or organisational change.", "Leading change, managing resistance and building adoption.", "Lead change with structure, engage stakeholders and sustain results."),
       ("Strategic Leadership", "column-chart", "orange", "Senior and high-potential leaders focused on long-term impact.", "Strategic thinking, decision-making and business impact.", "Shape strategy, prioritise initiatives and deliver business results.")]
RQ = ["Who It’s For", "Main Focus", "Level", "Format", "Key Outcomes"]
def cval(k, c, t, who, focus, out):
    return [who, focus, lv(C(c)["level"]), f'<span class="ml-chip t-{t}">{I("people", t, 14, tint(t))}Onsite or live online</span>', out][k]
thead = '<tr><th scope="col" class="ml-cmp__corner">Aspect</th>' + "".join(
    f'<th scope="col" class="t-{t}">' + ext(C(c)["url"], f'{I(i, t, 34, tint(t))}<span>{c}</span>') + "</th>" for c, i, t, *_ in cmp) + "</tr>"
tbody = "".join(f'<tr><th scope="row">{rk}</th>' + "".join(f"<td>{cval(k, c, t, *v)}</td>" for c, i, t, *v in cmp) + "</tr>" for k, rk in enumerate(RQ))
cards = "".join(f'<li class="ml-card ml-cmpc t-{t}">' + ext(C(c)["url"], f'{I(i, t, 34, tint(t))}<b>{c}</b>', "ml-cmpc__h") + "<dl>"
                + "".join(f"<div><dt>{rk}</dt><dd>{cval(k, c, t, *v)}</dd></div>" for k, rk in enumerate(RQ)) + "</dl></li>" for c, i, t, *v in cmp)
sec("compare", head("Shortlist with confidence", "Comparison of Popular Courses", "Compare four of our most requested leadership courses to find the right fit for your team.")
    + f'<div class="ml-cmp"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="ml-cmpcs">{cards}</ul>', "o")

# ================================================================ §8 JOURNEY (3-s02: 5 tinted step cards with chevrons + Outcomes; the green band with the photo)
steps = [("summit", "green", "Assess &amp; Align", "Understand needs, set goals and define success."),
         ("clipboard", "orange", "Plan &amp; Design", "Build the right learning path for your leaders."),
         ("people", "teal", "Learn &amp; Apply", "Develop skills through practical, real-world exercises."),
         ("column-chart", "blue", "Grow &amp; Reinforce", "Sustain progress with coaching, practice and team application."),
         ("trophy", "purple", "Evaluate &amp; Scale", "Review progress, capture what was learned and expand across the business.")]
outs = ["Stronger leadership capability", "Higher team engagement and trust", "Visible performance and business impact",
        "A culture of continuous learning and growth", "Greater readiness for change and strategic challenges", "More confident, consistent decisions"]
def step(n, i, t, h, p, cls="ml-step"):
    return (f'<li class="{cls} t-{t}"><span class="ml-sn">{n}</span>{I(i, t, 46, tint(t))}<h3>{h}</h3><p>{p}</p></li>')
sec("journey", head("How leaders grow", "Development Journey", f"A practical 5-step path to build, apply and sustain leadership capability in your organisation.")
    + '<div class="ml-journey"><ol class="ml-steps">' + "".join(step(n, *s) for n, s in enumerate(steps, 1)) + "</ol>"
    + f'<div class="ml-outs"><p class="ml-outs__h">{I("trophy", "yellow", 34, "#FDF8EC")}<b>Outcomes</b></p>{ticks(outs)}<p class="ml-note">What the programmes aim for; results depend on each organisation.</p></div></div>'
    + f'<div class="ml-gband"><div class="ml-gband__t"><b>From Knowledge to Capability.</b><span>Practical training that builds the real-world leadership skills your organisation needs.</span>'
      f'{btn("#ml-catalogue", "Explore Leadership Courses")}</div><div class="ml-gband__ph" data-img="BG-01">{pic("BG-01", "ml-gband__img")}</div></div>', "w")

# ================================================================ §9 SKILLS (3-s03: 6 tinted cards 3-up, icon left, a level chip each)
skills = [("chat", "blue", "Communication", "Lead with clarity and impact, build trust and foster open, productive conversations.", "Foundation"),
          ("target", "red", "Delegation", "Give your team ownership, increase accountability and focus on higher-value priorities.", "Intermediate"),
          ("plant", "green", "Coaching", "Develop your people’s potential through feedback, support and continuous development.", "Intermediate"),
          ("layers", "purple", "Influence", "Build alignment, gain commitment and drive progress across teams and stakeholders.", "Intermediate"),
          ("people", "orange", "Leading Change", "Guide your team through uncertainty, manage resistance and turn change into opportunity.", "Advanced"),
          ("chart", "red", "Performance", "Set clear expectations, track progress and create a culture of accountability and high performance.", "Intermediate")]
sec("skills", head("What leaders learn", "Skills &amp; Capabilities", "Build the essential leadership skills your organisation needs to drive performance, people growth and business results.")
    + '<ul class="ml-g3">' + "".join(f'<li class="ml-skill t-{t}">{I(i, t, 48, tint(t))}<div><h3>{h}</h3><p>{p}</p>{lv(l)}</div></li>' for i, t, h, p, l in skills) + "</ul>", "o")

# ================================================================ §10 APPLICATIONS (4-s01: 6 white cards, icon + title + line + 3 ticks; centred button)
apps = [("gears", "orange", "Operations", "Improve execution, coordination and service delivery across teams and processes.",
         ["Streamline workflows and handoffs", "Build cross-team collaboration", "Raise service quality and responsiveness"]),
        ("people", "red", "Human Resources", "Develop leaders, strengthen team performance and build a high-engagement culture.",
         ["Speed up leadership development", "Strengthen feedback and coaching", "Improve engagement and retention"]),
        ("column-chart", "orange", "Sales &amp; Business Development", "Build commercial leadership, improve client relationships and drive sustainable revenue growth.",
         ["Develop consultative leadership skills", "Strengthen client and stakeholder relationships", "Find and pursue growth opportunities"]),
        ("coins", "purple", "Finance", "Build leadership, discipline and cross-functional influence to drive business performance.",
         ["Strengthen business and financial judgement", "Improve prioritisation and resource allocation", "Build influence with operational and commercial teams"]),
        ("monitor", "blue", "Technology &amp; Digital", "Lead digital initiatives, drive adoption and build agile, people-centred teams.",
         ["Lead change and digital transformation", "Strengthen agile and collaborative ways of working", "Build a culture of continuous learning"]),
        ("kanban", "red", "Project Management", "Lead projects more effectively, manage stakeholders and deliver results with greater consistency.",
         ["Strengthen planning, execution and follow-through", "Improve stakeholder communication and alignment", "Lead and solve problems under pressure"])]
sec("applications", head("Where it applies", "Workplace Applications", "How leadership training shows up in the day-to-day work of each function.")
    + '<ul class="ml-g3">' + "".join(f'<li class="ml-card ml-app"><div class="ml-app__top">{I(i, t, 48)}<div><h3>{h}</h3><p>{p}</p></div></div>{ticks(b)}</li>' for i, t, h, p, b in apps) + "</ul>"
    + f'<div class="ml-centre">{ext(CONTACT, "Discuss Your Use Case" + L("arrow", 18), "ml-btn")}<p>Tell us where your leaders work and what they need to do better.</p></div>', "w")

# ================================================================ §11 IN COLOMBIA (4-s02: 4 white cards; a wide photo strip + 2 fact tiles)
loc = [("bank", "green", "Business Environment &amp; Opportunities", "A dynamic and resilient market with growing investment, new ideas and regional leadership."),
       ("people", "orange", "Leadership Culture &amp; Talent", "A diverse, ambitious and highly capable workforce with strong leadership potential across industries."),
       ("factory", "red", "Local Business Realities", "Sector-specific challenges and opportunities, from digital change to productivity, talent and sustainable growth."),
       ("map-pin", "blue", "Regional Impact", f"Training across {COUNTRY}’s key regions, including Bogotá, Medellín, Cali, Barranquilla and Cartagena, onsite or live online.")]
sec("local", head(f"Training in {COUNTRY}", f"Leadership Training in {COUNTRY}", f"Leadership development shaped for the organisations, sectors and cities of {COUNTRY}.")
    + '<ul class="ml-g4">' + "".join(f'<li class="ml-card ml-loc">{I(i, t, 48)}<h3>{h}</h3><p>{p}</p></li>' for i, t, h, p in loc) + "</ul>"
    + f'<div class="ml-locrow"><div class="ml-loc__ph" data-img="IMG-02">{pic("IMG-02", "ml-loc__img")}</div>'
      f'<p class="ml-fact ml-fact--g">{I("book", "sun", 52, GREEN)}<span><b>{N}</b>Leadership Courses</span></p>'
      f'<p class="ml-fact ml-fact--y">{I("map-pin", "green", 52, YELLOW)}<span><b>{len(CITIES)}</b>Cities across {COUNTRY}</span></p></div>', "m")

# ================================================================ §12 DELIVERY (4-s03: 5 step cards with chevrons + "What You Can Expect")
dsteps = [("people", "green", "Understand Your Needs", "A focused conversation to align on your goals, context and leadership priorities."),
          ("target", "orange", "Design the Solution", "We tailor the right programme, format and approach for your teams."),
          ("calendar", "blue", "Deliver the Training", "Engaging, practical and business-relevant learning, onsite or live online."),
          ("column-chart", "purple", "Apply &amp; Embed", "Turn learning into action with tools, team activities and on-the-job application."),
          ("cycle", "green", "Evaluate &amp; Grow", "Review progress and agree the next steps for lasting results.")]
expect = ["A clear, tailored training plan for your team", "Practical, relevant learning for real business needs", "Flexible delivery: onsite, live online or blended",
          "Tools and resources for on-the-job application", "Clear goals and ways to track progress", "A reply within one working day", f"Onsite across {COUNTRY} or live online"]
sec("delivery", head("From first call to follow-up", "How Training Is Delivered", "Five steps from understanding your needs to measuring progress.")
    + '<div class="ml-journey"><ol class="ml-steps ml-steps--w">' + "".join(step(n, *s, cls="ml-step ml-step--w") for n, s in enumerate(dsteps, 1)) + "</ol>"
    + f'<div class="ml-expect"><p class="ml-expect__h">{I("clipboard", "green", 32, "#E3EEE3")}<b>What You Can Expect</b></p>{ticks(expect)}</div></div>', "w")

# ================================================================ §13 FORMATS (5-s01: table with benefit pills + "at a glance" panel) + the band
fmts = [("Lunch &amp; Learn", "45–90 minutes", "A short, focused session on one leadership topic", "ov", "Quick Start", "green"),
        ("Half-Day", "3–4 hours", "Introducing or refreshing one skill, with practice", "ovb", "Focused", "blue"),
        ("1-Day", "1 day", "Building one capability in depth, with exercises", "ovb", "Practical", "purple"),
        ("2-Day", "2 days", "Deeper skill building and team alignment", "ovb", "High Impact", "green"),
        ("Multi-Session", "3–8 sessions", "Practice between sessions, applied at work", "ovb", "Reinforced", "blue"),
        ("Custom Pathway", "Flexible", "A programme across levels or a whole leadership group", "ovb", "Comprehensive", "yellow")]
DL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
trs = "".join(f'<tr><th scope="row">{f}<span class="ml-dl">{"".join(f"<span>{DL[k]}</span>" for k in d)}</span></th><td>{du}</td><td>{bf}</td><td>{pill(kb_, t)}</td></tr>'
              for f, du, bf, d, kb_, t in fmts)
glance = ["Flexible options for different goals, teams and schedules", "From short, focused sessions to multi-week programmes",
          f"Available onsite in {COUNTRY}, live online or blended", "A tailored proposal for your goals and group size"]
sec("formats", head("Choose the format", "Programme Formats &amp; Duration", "Six ways to run leadership training, from a lunchtime session to a custom pathway.")
    + f'<div class="ml-fmts"><div class="ml-fmt"><table><thead><tr><th scope="col">Format</th><th scope="col">Typical Duration</th><th scope="col">Best For</th><th scope="col">Key Benefit</th></tr></thead><tbody>{trs}</tbody></table></div>'
      f'<div class="ml-glance"><p class="ml-glance__h">{I("calendar", "green", 44, "#EEF6EE")}<b>Programme Formats at a Glance</b></p>{ticks(glance)}</div></div>'
    + band("calendar", "orange", "Not sure which format is right for you?", "We’ll help you choose the best option based on your goals, team size and timeline.", "Get a Recommendation", CONTACT), "o")

# ================================================================ §14 STANDARD VS CUSTOMISED (5-s02: 2 lists, the 5-point strip; centred button)
std = ["Established leadership courses with clear outlines", "A structured, high-quality learning experience", "Relevant for a wide range of leaders and teams",
       "Quick to arrange, with flexible scheduling", "Good value for one team or several"]
cus = [f"Tailor the content to your industry, business goals and leadership context in {COUNTRY}", "Adjust the format, duration and learning approach",
       "Include your real challenges, priorities and use cases", "Align with your leadership framework and culture", "Design for team, function or organisation-wide impact"]
five = [("people", "red", "Contextualised", f"Relevant to your business in {COUNTRY}"), ("gauge", "green", "Practical", "Tools and frameworks you can apply quickly"),
        ("target", "purple", "Flexible", "Adapted to your goals, team and timeline"), ("column-chart", "blue", "Scalable", "From team sessions to organisation-wide programmes"),
        ("star", "yellow", "Measurable", "Designed for real leadership impact")]
sec("custom", head("Off the shelf or made to fit", "Standard vs Customised", "Run a course as it is, or let us shape it around your organisation.")
    + f'<div class="ml-std"><div class="ml-list ml-list--g"><p class="ml-list__h">{I("layers", "green", 36, "#E3EEE3")}<b>What You Get with Standard</b></p>{ticks(std)}</div>'
      f'<div class="ml-list ml-list--o"><p class="ml-list__h">{I("tools", "orange", 36, "#FDEEDD")}<b>What We Customise</b></p>{ticks(cus, "ml-ticks ml-ticks--o")}</div></div>'
    + '<ul class="ml-five">' + "".join(f'<li>{I(i, t, 40, "#F7F7F4")}<b>{h}</b><span>{p}</span></li>' for i, t, h, p in five) + "</ul>"
    + f'<div class="ml-centre">{ext(CUSTOM, "Explore Customised Corporate Training" + L("arrow", 18), "ml-btn")}</div>', "w")

# ================================================================ §15 FACILITATORS (5-s03/04: 6 white cards 3-up, icon left; the line strip)
facs = [("trophy", "yellow", "Leadership Expertise", "Seasoned leadership trainers with real-world experience across industries."),
        ("chart", "orange", "Industry Knowledge", f"Examples matched to the {COUNTRY}n business context, market dynamics and leadership challenges."),
        ("cap", "orange", "Adult Learning Design", "Practical, engaging methods that drive application and lasting behaviour change."),
        ("people", "purple", "Facilitation Excellence", "Inclusive, high-impact learning experiences for diverse teams."),
        ("target", "green", "Contextual Customisation", f"Content and examples adapted to your organisation, goals and culture in {COUNTRY}."),
        ("shield-check", "red", "Outcome Focus", "Learning kept practical, relevant and tied to your business and leadership goals.")]
sec("facilitators", head("Who runs the training", "Expert Facilitators", "Every programme is led by a facilitator chosen for your leaders, your sector and your goals.")
    + '<ul class="ml-g3">' + "".join(f'<li class="ml-card ml-fac">{I(i, t, 48)}<div><h3>{h}</h3><p>{p}</p></div></li>' for i, t, h, p in facs) + "</ul>"
    + f'<p class="ml-strip">{I("people", "orange", 32, "#FDF2DB")}<span>We match facilitators to your goals, context and the specific needs of your leaders.</span></p>', "c")

# ================================================================ §16 TESTIMONIALS (6-s01: 3 quote cards, coloured quote marks, tinted borders; logo + organisation)
# The 3 knowlesti.sg reviews the Customized page 9758 quotes, word for word (read 2026-12-16; Q4); logos 200×200 shown at 64
revs = [("Yes, the strategic frameworks shared are highly practical and worth learning for career growth.", "Nanyang Polytechnic", "2026/11/Nanyang-Polytechnic_Logo.webp", "green"),
        ("Yes, I would recommend it. Gaining a clear framework on communication styles is highly useful for de-escalating tough client situations", "Ministry of Education Singapore", "2026/11/Ministry-of-Education_Logo.webp", "yellow"),
        ("Yes, definitely. because it offers highly practical insights that help you navigate your role and better manage relationships within your team.", "School of the Arts Singapore", "2026/11/School-of-Arts-Singapore_Logo.webp", "purple")]
sec("testimonials", head("What clients say", "Testimonials", "Written feedback from organisations we have trained, published word for word on our reviews page.")
    + '<ul class="ml-g3">' + "".join(f'<li class="ml-quote t-{t}"><span class="ml-qm" aria-hidden="true">“</span><blockquote><p>{q}</p></blockquote>'
                                     f'<p class="ml-quote__by"><img src="{UP}{logo}" alt="{who} logo" width="200" height="200" loading="lazy" decoding="async"><b>{who}</b></p></li>' for q, who, logo, t in revs) + "</ul>"
    + f'<div class="ml-centre">{ext(REVIEWS, "View All Reviews" + L("arrow", 18), "ml-btn")}</div>', "w")

# ================================================================ §17 PRACTICE (6-s02: 3 cards, photo head, tinted pill, title, text, a tinted facts foot; no results)
cases = [("IMG-03", "storefront", "green", "Building Stronger Leaders at a National Retailer",
          "Store and area managers promoted for their sales results now lead large shift teams.", "Store and area managers across several cities.",
          "Clear expectations, short coaching conversations and fair follow-up, practised in store situations.", [("calendar", "Blended, multi-session"), ("column-chart", "Foundation")]),
         ("IMG-04", "briefcase", "orange", "Driving Managerial Effectiveness in a Services Organisation",
          "Managers in several regional offices handle feedback and performance in different ways.", "Middle managers across regions.",
          "A shared coaching and feedback toolkit, practised in live online sessions and one onsite workshop.", [("monitor", "Onsite and live online"), ("column-chart", "Intermediate")]),
         ("IMG-05", "plant", "purple", "Strengthening a Leadership Pipeline for Future Growth",
          "Too few people are ready to step into senior roles as the business grows.", "High-potential employees and new managers.",
          "A Foundation-to-Intermediate pathway over several months, with projects at work between sessions.", [("rocket", "Custom pathway"), ("column-chart", "Foundation to Intermediate")])]
def case(slot, i, t, h, ch, au, ap, facts):
    return (f'<li class="ml-case t-{t}"><div class="ml-case__ph" data-img="{slot}">{pic(slot, "ml-case__img")}</div><div class="ml-case__b">'
            f'<span class="ml-case__tag">{I(i, t, 22, tint(t))}Example programme</span><h3>{h}</h3>'
            f'<dl><div><dt>Challenge</dt><dd>{ch}</dd></div><div><dt>Audience</dt><dd>{au}</dd></div><div><dt>Designed to</dt><dd>{ap}</dd></div></dl></div>'
            f'<ul class="ml-case__f">' + "".join(f'<li>{I(fi, t, 26, tint(t))}{fx}</li>' for fi, fx in facts) + "</ul></li>")
sec("practice", head("Example programmes", "Training in Practice", f"How our leadership training can be shaped for organisations in {COUNTRY}. Illustrations of typical programmes, not client results.")
    + '<ul class="ml-g3">' + "".join(case(*c) for c in cases) + "</ul>", "o")

# ================================================================ §18 INSIGHTS (6-s03: 5 small cards 5-up, coloured icon, title, line; no links)
ins = [("column-chart", "orange", f"Leadership Trends in {COUNTRY}", "Key trends shaping leadership development and organisational growth."),
       ("people", "red", "How to Develop High-Performing Teams", f"Practical ways to build more engaged, collaborative and results-driven teams in {COUNTRY}."),
       ("bulb", "purple", "Leading Change with People", "Leading change, building alignment and creating lasting impact across your organisation."),
       ("monitor", "blue", "Leadership Skills for the Future", f"The leadership capabilities to stay competitive and drive sustainable growth in {COUNTRY}."),
       ("plant", "green", "A More Inclusive Leadership Culture", f"How to build a more inclusive, diverse and high-trust leadership culture in {COUNTRY}n organisations.")]
sec("insights", head("Ideas for leaders", "Insights", f"Practical ideas, trends and expertise on leadership development for {COUNTRY}n organisations.")
    + '<ul class="ml-g5">' + "".join(f'<li class="ml-card ml-ins t-{t}">{I(i, t, 44)}<h3>{h}</h3><p>{p}</p></li>' for i, t, h, p in ins) + "</ul>", "w")

# ================================================================ §19 RELATED (7-s01: 6 white cards, tinted icon square, title, line, chevron) → the corporate hub 58
rel = [("people", "green", "Mentoring &amp; Coaching Skills", "Courses that help managers coach, mentor and develop the people they lead."),
       ("target", "orange", "Strategy Tools Skills", "Frameworks for analysing options, setting direction and planning ahead."),
       ("org-chart", "blue", "Teamwork &amp; Collaboration Skills", "Build trust, cooperation and shared goals across teams."),
       ("column-chart", "purple", "Organisational Skills", "Plan, prioritise and organise work for yourself and your team."),
       ("plant", "teal", "Problem Solving Skills", "Structured ways to analyse problems and make better decisions."),
       ("handshake", "red", "Career Skills", "Courses that prepare emerging talent for their next role.")]
sec("related", head("Keep exploring", "Related Topics", f"Explore more workforce development topics to build a stronger, more agile organisation in {COUNTRY}.")
    + '<ul class="ml-g3">' + "".join("<li>" + ext(HUB, f'<span class="ml-rel__ic t-{t}">{I(i, t, 38, tint(t))}</span><span><b>{h}</b><small>{p}</small></span><span class="ml-rel__go">{L("chevr", 18, 2.6)}</span>', "ml-card ml-rel") + "</li>"
                                     for i, t, h, p in rel) + "</ul>", "o")

# ================================================================ §20 FAQ: exactly 10, two columns of five, the mock-up's 4 groups (7-s02) in a 2 × 2 grid
GROUPS = [("chat", "green", "Course &amp; Programme Information", [
    (f"What leadership training courses do you offer in {COUNTRY}?", f"We offer {N} leadership training courses in {COUNTRY}, in {len(AREAS)} areas: leadership foundations, core leadership skills, strategy and transformation, people and culture, and enterprise leadership. Each is available onsite, live online or blended to suit your organisation’s needs."),
    ("Who are the courses for?", "Anyone who leads people or work: new and aspiring leaders, established managers and team leaders, and senior leaders. Each course is marked Foundation, Intermediate or Advanced, so every group gets the right depth."),
    ("What topics do the courses cover?", "Communication, influence, delegation, coaching, performance, team leadership, strategy, change, inclusion, and leadership in functions and sectors such as sales, finance, IT, operations, healthcare and education.")]),
    ("calendar", "blue", "Delivery, Format &amp; Scheduling", [
    ("Do you deliver onsite, online or blended?", "All three. Onsite training runs at your offices or a venue of your choice; live online sessions suit teams in different cities; blended programmes combine the two."),
    ("How long are the programmes?", "From half a day to five days. Longer programmes can run as several sessions over a few weeks, so people can practise at work between them."),
    (f"Where in {COUNTRY} do you deliver?", f"Onsite in {len(CITIES)} cities across {COUNTRY}, including {', '.join(CITIES[:5])}, {', '.join(CITIES[5:9])} and {CITIES[11]}, or live online wherever your teams work.")]),
    ("people", "orange", "Enrolment &amp; Organisational Setup", [
    ("How do we choose the right course?", "Tell us about your team, your goals and the challenges you see. We’ll recommend the course, level and format that fit, so you don’t need a training brief to start."),
    ("Can several teams or locations train at once?", "Yes. We can run several groups of the same course, combine onsite and live online participants, or plan a pathway for a whole leadership group.")]),
    ("gears", "purple", "Customisation &amp; Ongoing Support", [
    ("Can a course be tailored to our organisation?", "Yes. Every course can be customised: the examples, case studies, role plays and focus areas can reflect your industry, your goals and the challenges your leaders face."),
    ("What does a programme cost?", "It depends on the format, the number of participants and how much customisation you need. After a short conversation about your goals, we send a tailored proposal.")])]
assert sum(len(g[3]) for g in GROUPS) == 10 and len(GROUPS[0][3]) + len(GROUPS[2][3]) == 5
n_ = 0
def fgroup(i, t, name, qs):
    global n_
    out = f'<div class="ml-fg t-{t}"><p class="ml-fg__h">{I(i, t, 32, tint(t))}<b>{name}</b><small>{len(qs)} questions</small></p>'
    for q, a in qs:
        n_ += 1
        out += (f'<details class="ml-faq" name="ml-faq"><summary><span class="ml-faq__q">{q}</span><span class="ml-chev" aria-hidden="true">{L("chev", 20, 2.4)}</span></summary>'
                f'<div class="ml-faq__a"><p>{a}</p></div></details>')
    return out + "</div>"
sec("faq", head("Questions and answers", "FAQ", f"Find answers to common questions about our leadership training courses in {COUNTRY}.")
    + '<div class="ml-faqs">' + "".join(fgroup(*g) for g in GROUPS) + "</div>"
    + f'<div class="ml-centre ml-centre--row"><p><b>Still have a question?</b> Our team will help you choose the right course and format for your leaders.</p>{ext(CONTACT, "Ask Us Anything" + L("arrow", 18), "ml-btn")}</div>', "w")

# ================================================================ §21 CTA (7-s03: green band, copy left, photo right, facts row, 2 buttons; the service strip)
cfacts = [("book", f"<b>{N}</b> Leadership Courses"), ("column-chart", "<b>All</b> Levels"), ("monitor", "<b>Onsite</b> or Online"), ("map-pin", f"<b>Delivered</b> across {COUNTRY}")]
svc = [("headset", "green", "Talk to an Expert", "Get personalised course recommendations."), ("calendar", "blue", "Schedule a Call", "Discuss your training goals and requirements."),
       ("pen", "purple", "Request a Quote", "Receive a tailored proposal for your organisation."), ("people", "orange", "Train Your Team", "Get your leaders started with a course that fits your needs.")]
H.append(f'''<section id="ml-cta" class="ml-cta"><div class="ml-wrap"><div class="ml-cta__box"><div class="ml-cta__copy">
<p class="ml-eye ml-eye--w">Leadership development in {COUNTRY}</p>
<h2 class="ml-h2">Build Better Leaders in {COUNTRY} with Our Leadership Training Courses</h2>
<p class="ml-cta__p">Equip your people with the leadership skills, mindset and practical tools to drive business results, strengthen teams and create long-term impact.</p>
<ul class="ml-cfacts">{"".join(f'<li>{I(i, "sun", 30, GREEN)}<span>{t}</span></li>' for i, t in cfacts)}</ul>
<div class="ml-btns">{ext(HUB, "Explore Corporate Training Courses" + L("arrow", 18), "ml-btn")}{ext(CONTACT, "Talk to Our Training Advisor", "ml-btn ml-btn--wline")}</div></div>
<div class="ml-cta__ph" data-img="IMG-06">{pic("IMG-06", "ml-cta__img")}</div></div>
<ul class="ml-svc">{"".join(f'<li>{I(i, t, 40, "#FDF8EC")}<span><b>{h}</b>{p}</span></li>' for i, t, h, p in svc)}</ul></div></section>''')
ORDER = [re.search(r'id="ml-(\w+)"', h).group(1) for h in H]
assert ORDER == ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
                 "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"], ORDER

# ================================================================ CSS (one literal: kti_mother reads NG for the domain's corporate mother page)
NG = r"""
.ml-page{--ink:#16191F;--mut:#4B5563;--line:#E7E8E4;--off:#F7F7F4;--mint:#EEF6EE;--cream:#FDF8EC;--yl:#FCD253;--yd:#F3BF2B;--gr:#0A4535;--gr2:#0E5A45;--pb:#DBEBFC;--pbt:#1D5FB8;background:#fff;color:var(--ink);font-family:'Inter',system-ui,sans-serif}
.ml-page .t-green{--c:#1E9E57;--t:#E5F3E8}.ml-page .t-orange{--c:#F08A24;--t:#FDEEDD}.ml-page .t-red{--c:#E5484D;--t:#FCE8E6}.ml-page .t-blue{--c:#2F7DE1;--t:#DBEBFC}
.ml-page .t-purple{--c:#8B5CF6;--t:#EEE6FA}.ml-page .t-yellow{--c:#D99A00;--t:#FDF2DB}.ml-page .t-teal{--c:#14A3A1;--t:#DFF3F2}
.ml-page .ml-section{padding:76px 0;scroll-margin-top:80px}
.ml-page .ml-bg-w{background:#fff}.ml-page .ml-bg-o{background:var(--off)}.ml-page .ml-bg-m{background:var(--mint)}.ml-page .ml-bg-c{background:var(--cream)}
.ml-page .ml-wrap{max-width:1240px;margin:0 auto;padding:0 32px}
.ml-page .ml-head{max-width:820px;margin:0 0 34px}
.ml-page .ml-head--c{margin-left:auto;margin-right:auto;text-align:center}
.ml-page .ml-eye{display:flex;align-items:center;gap:10px;margin:0 0 12px;font-size:12.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--gr)}
.ml-page .ml-eye::before{content:"";width:28px;height:4px;border-radius:2px;background:var(--yl);flex:none}
.ml-page .ml-eye--w{color:#fff}
.ml-page h2.ml-h2{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important;font-weight:800!important;font-size:clamp(28px,3.1cqi,42px)!important;line-height:1.1!important;letter-spacing:.005em;text-transform:uppercase!important;color:#05060A!important;margin:0 0 12px!important}
.ml-page .ml-lead{font-size:17.5px;line-height:1.6;color:var(--mut);margin:0}
.ml-page h3{font-family:'Plus Jakarta Sans',system-ui,sans-serif!important;font-weight:800!important;color:#05060A!important;font-size:19px!important;line-height:1.25!important;margin:0 0 6px!important;text-transform:none!important}
.ml-page p{color:var(--mut)}
.ml-page .ml-ico{flex:none}
.ml-page li,.ml-page .ml-card,.ml-page .ml-g3>li>a{min-width:0}
/* buttons */
.ml-page .ml-btns{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}
.ml-page .ml-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:13px 26px;border-radius:999px;background:var(--yl);color:#111!important;font-weight:800;font-size:16.5px;box-shadow:0 8px 18px -10px rgba(180,130,0,.7);transition:transform .2s ease,background .2s ease,box-shadow .2s ease}
.ml-page .ml-btn:hover{background:var(--yd);transform:translateY(-2px);box-shadow:0 14px 24px -12px rgba(180,130,0,.8)}
.ml-page .ml-btn--wline{background:transparent;color:#fff!important;border:2px solid rgba(255,255,255,.9);box-shadow:none}
.ml-page .ml-btn--wline:hover{background:#fff;color:var(--gr)!important}
.ml-page .ml-link{display:inline-flex;align-items:center;gap:8px;color:var(--gr);font-weight:700;font-size:16.5px;border-bottom:2px solid var(--yl);padding-bottom:2px}
.ml-page .ml-link:hover{color:#05060A}
.ml-page .ml-centre{display:flex;flex-direction:column;align-items:center;gap:10px;margin-top:34px;text-align:center}
.ml-page .ml-centre p{margin:0;font-size:15.5px}
.ml-page .ml-centre--row{flex-direction:row;flex-wrap:wrap;justify-content:center;gap:16px 24px}
.ml-page .ml-centre--row p{font-size:17px;color:var(--ink)}
/* pills and chips */
.ml-page .ml-pill{display:inline-block;padding:3px 12px;border-radius:999px;background:var(--t);color:color-mix(in srgb,var(--c) 70%,#000);font-size:13px;font-weight:700;line-height:1.5}
.ml-page .ml-chip{display:inline-flex;align-items:center;gap:6px;padding:4px 11px;border-radius:8px;background:var(--t);color:color-mix(in srgb,var(--c) 72%,#000);font-size:13.5px;font-weight:700;line-height:1.3}
.ml-page .ml-chip svg{flex:none}
.ml-page .ml-cpill,.ml-page .ml-vpill{display:inline-flex;align-items:center;gap:8px;padding:7px 16px;border-radius:999px;background:var(--pb);color:var(--pbt)!important;font-weight:700;font-size:14.5px;transition:background .2s ease}
.ml-page .ml-cpill:hover,.ml-page a:hover .ml-vpill{background:#C6DEFA}
/* cards and grids */
.ml-page .ml-g3,.ml-page .ml-g4,.ml-page .ml-g5{display:grid;gap:22px}
.ml-page .ml-g3{grid-template-columns:repeat(3,minmax(0,1fr))}.ml-page .ml-g4{grid-template-columns:repeat(4,minmax(0,1fr))}.ml-page .ml-g5{grid-template-columns:repeat(5,minmax(0,1fr));gap:18px}
.ml-page .ml-g3>li,.ml-page .ml-g4>li,.ml-page .ml-g5>li{display:flex}
.ml-page .ml-g3>li>a{display:flex;width:100%}
.ml-page .ml-card{width:100%;background:#fff;border:1px solid var(--line);border-radius:14px;padding:24px;box-shadow:0 2px 6px rgba(16,24,40,.05),0 10px 24px -16px rgba(16,24,40,.18);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-card:hover{transform:translateY(-3px);box-shadow:0 18px 32px -16px rgba(16,24,40,.28)}
.ml-page .ml-card p{margin:0;font-size:15.5px;line-height:1.55}
/* hero (Tweaks 1: the drawn edge, Qatar's fact strip) */
.ml-page .ml-hero{position:relative;z-index:2;background:var(--gr);background-image:radial-gradient(ellipse at 0 0,#0E5A45,transparent 55%);padding:64px 0 116px;scroll-margin-top:80px}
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
.ml-page .ml-hfacts{display:grid;grid-template-columns:repeat(4,auto);justify-content:space-between;padding:20px 28px;border:1px solid var(--line);border-radius:16px;background:#fff;box-shadow:0 22px 44px -26px rgba(5,40,30,.45)}
.ml-page .ml-hfacts li{display:flex;align-items:center;gap:14px;padding:0 24px;border-left:1px solid var(--line)}
.ml-page .ml-hfacts li:first-child{border-left:0;padding-left:0}
.ml-page .ml-hfacts li:last-child{padding-right:0}
.ml-page .ml-hfacts b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:20px;font-weight:800;letter-spacing:-.01em;color:#05060A;white-space:nowrap;line-height:1.25}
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
.ml-page .ml-facts{position:relative;overflow:hidden;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:32px;padding:24px;border:1px solid #D6E6D8;border-radius:18px;background:linear-gradient(160deg,#FFFFFF 0,#F6FAF5 50%,#EEF6EE 100%);box-shadow:0 1px 2px rgba(5,40,30,.04),0 20px 44px -28px rgba(5,40,30,.28)}
.ml-page .ml-facts::before{content:"";position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,var(--gr) 0,var(--gr) 55%,var(--yl) 100%)}
.ml-page .ml-facts li{display:flex;gap:12px;align-items:flex-start;padding:18px;border:1px solid rgba(231,232,228,.9);border-radius:14px;background:rgba(255,255,255,.85);transition:transform .22s ease,background-color .22s ease,border-color .22s ease,box-shadow .22s ease}
.ml-page .ml-facts li:hover{transform:translateY(-3px);background:color-mix(in srgb,var(--t) 45%,#fff);border-color:color-mix(in srgb,var(--c) 28%,#fff);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--c) 45%,transparent)}
.ml-page .ml-facts b{display:block;font-size:16px;color:#05060A}
.ml-page .ml-facts li>span:last-child{font-size:15px;line-height:1.5;color:#374151}
.ml-page .ml-more{margin:26px 0 0;text-align:center}
/* §3 problems */
.ml-page .ml-prob{display:flex;gap:16px;align-items:flex-start}
.ml-page .ml-prob>div{align-self:stretch;display:flex;flex-direction:column;align-items:flex-start}
.ml-page .ml-prob p{flex:1}
.ml-page .ml-prob h3{margin-top:10px!important}
.ml-page .ml-prob p{margin-bottom:14px!important}
/* card band */
.ml-page .ml-band{display:flex;align-items:center;gap:20px;margin-top:34px;padding:20px 26px;border-radius:16px;background:linear-gradient(90deg,#FDF2DB,#FEF7E6);border:1px solid #F6E2B0}
.ml-page .ml-band__t{flex:1;display:flex;flex-direction:column;gap:2px}
.ml-page .ml-band__t b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:21px;color:#05060A}
.ml-page .ml-band__t span{color:#374151;font-size:16px}
/* §4 featured */
.ml-page .ml-feat{display:flex;flex-direction:column;gap:14px;color:inherit}
.ml-page .ml-feat__top{display:flex;gap:16px;align-items:flex-start}
.ml-page .ml-feat__top b{display:block;margin-top:8px;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:20px;line-height:1.2;color:#05060A}
.ml-page .ml-feat__p{font-size:15.5px;line-height:1.55;color:var(--mut);flex:1}
.ml-page .ml-meta{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13.5px;color:#374151}
.ml-page .ml-meta span{display:inline-flex;align-items:center;gap:6px}
.ml-page .ml-vpill{align-self:center}
/* §5 catalogue */
.ml-page .ml-acc{display:flex;flex-direction:column;gap:12px}
.ml-page .ml-area{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 6px rgba(16,24,40,.05);overflow:hidden}
.ml-page .ml-area.is-open{background:var(--mint);border-color:#CFE3D2}
.ml-page .ml-area__h{margin:0!important;font-size:inherit!important}
.ml-page .ml-area__bar{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:16px;width:100%;padding:14px 22px;cursor:pointer;min-height:68px}
.ml-page .ml-area__bar:focus-visible{outline:3px solid var(--yl);outline-offset:-3px;border-radius:14px}
.ml-page .ml-area__n{flex:1;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:20px;color:#05060A;line-height:1.25}
.ml-page .ml-area__n small{display:block;font-family:'Inter',system-ui,sans-serif;font-weight:400;font-size:14px;color:var(--mut);margin-top:2px}
.ml-page .ml-count{flex:none;padding:5px 14px;border-radius:999px;background:#D9EEDB;color:#11643A;font-weight:800;font-size:14px}
.ml-page .ml-chev{flex:none;display:inline-flex;color:#05060A;transition:transform .25s ease}
.ml-page .ml-area.is-open .ml-chev{transform:rotate(180deg)}
.ml-page .ml-area__p{padding:4px 22px 22px}
.ml-page .ml-ccs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.ml-page .ml-ccs>li{display:flex}
.ml-page .ml-cc{display:flex;flex-direction:column;gap:6px;width:100%;padding:16px 18px;background:#fff;border:1px solid var(--line);border-radius:12px;color:inherit;transition:transform .2s ease,box-shadow .2s ease}
.ml-page .ml-cc:hover{transform:translateY(-2px);box-shadow:0 12px 22px -14px rgba(10,69,53,.45)}
.ml-page .ml-cc b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16px;line-height:1.25;color:#05060A}
.ml-page .ml-cc small{flex:1;font-size:14px;line-height:1.45;color:var(--mut)}
.ml-page .ml-cc__f{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:6px}
.ml-page .ml-go{display:inline-flex;align-items:center;gap:6px;color:var(--pbt);font-weight:700;font-size:14px}
/* §6 pathways */
.ml-page .ml-path{display:flex;flex-direction:column;width:100%;padding:24px;border-radius:16px;background:linear-gradient(180deg,var(--t),#fff 70%);border:1px solid color-mix(in srgb,var(--c) 18%,#fff);box-shadow:0 2px 6px rgba(16,24,40,.05)}
.ml-page .ml-path__top{display:flex;align-items:center;gap:14px;margin-bottom:10px}
.ml-page .ml-path__top h3{font-size:22px!important;margin:0!important}
.ml-page .ml-path>p{font-size:15.5px;margin:0 0 16px}
.ml-page .ml-focus{align-self:center;max-width:100%;display:inline-flex;align-items:center;gap:8px;padding:7px 18px;border-radius:999px;background:color-mix(in srgb,var(--c) 22%,var(--t));color:#05060A;font-weight:800;font-size:15.5px;margin-bottom:12px}
.ml-page .ml-path ol{display:flex;flex-direction:column}
.ml-page .ml-path ol li{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;padding:10px 0;border-top:1px solid color-mix(in srgb,var(--c) 15%,#fff)}
.ml-page .ml-num{flex:none;display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--t);color:color-mix(in srgb,var(--c) 70%,#000);font-weight:800;font-size:14px}
.ml-page .ml-path__c{flex:1;color:#05060A;font-weight:600;font-size:15.5px;line-height:1.35}
.ml-page .ml-path__c:hover{color:var(--gr);text-decoration:underline}
.ml-page .ml-legend{display:flex;align-items:center;gap:14px 26px;flex-wrap:wrap;margin-top:26px;padding:16px 24px;border-radius:14px;background:var(--cream);border:1px solid #F3E6C2}
.ml-page .ml-legend>b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:18px;color:#05060A;padding-right:22px;border-right:1px solid #E5D6AE}
.ml-page .ml-legend ul{display:flex;flex-wrap:wrap;gap:10px 28px}
.ml-page .ml-legend li{display:flex;align-items:center;gap:8px;font-size:14.5px;color:#374151}
.ml-page .ml-legend li b{color:#05060A}
/* §7 compare */
.ml-page .ml-cmp{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(16,24,40,.05);overflow:hidden}
.ml-page .ml-cmp table{width:100%;border-collapse:separate;border-spacing:0;margin:0;table-layout:fixed}
.ml-page .ml-cmp th,.ml-page .ml-cmp td{padding:15px 16px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.45;color:#374151;background:transparent}
.ml-page .ml-cmp tr:last-child th,.ml-page .ml-cmp tr:last-child td{border-bottom:0}
.ml-page .ml-cmp tbody th{width:16%;background:#F3F6F2;color:#05060A;font-weight:800;font-family:'Plus Jakarta Sans',system-ui,sans-serif}
.ml-page .ml-cmp thead th{background:var(--t);border-left:4px solid #fff}
.ml-page .ml-cmp thead th a{display:flex;align-items:center;gap:10px;color:#05060A;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16.5px;line-height:1.2}
.ml-page .ml-cmp thead th a:hover span{text-decoration:underline}
.ml-page .ml-cmp .ml-cmp__corner{background:#E3EEE3;border-left:0;color:#05060A;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16.5px}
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
.ml-page .ml-outs,.ml-page .ml-expect{padding:22px 24px;border-radius:14px;background:var(--cream);border:1px solid #F3E6C2}
.ml-page .ml-expect{background:#fff;border-color:var(--line);box-shadow:0 2px 6px rgba(16,24,40,.05)}
.ml-page .ml-outs__h,.ml-page .ml-expect__h,.ml-page .ml-glance__h,.ml-page .ml-list__h{display:flex;align-items:center;gap:12px;margin:0 0 14px}
.ml-page .ml-expect__h{margin:-22px -24px 16px;padding:14px 24px;background:#E3EEE3;border-radius:14px 14px 0 0}
.ml-page .ml-outs__h b,.ml-page .ml-expect__h b,.ml-page .ml-glance__h b,.ml-page .ml-list__h b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:21px;color:#05060A;line-height:1.2}
.ml-page .ml-ticks{display:flex;flex-direction:column;gap:10px}
.ml-page .ml-ticks li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.45;color:#1F2937}
.ml-page .ml-ticks svg{flex:none;margin-top:2px;color:#1E9E57}
.ml-page .ml-ticks--o svg{color:#F08A24}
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
/* §10 applications */
.ml-page .ml-app,.ml-page .ml-loc{flex-direction:column}
.ml-page .ml-app__top{display:flex;gap:14px;align-items:flex-start;margin-bottom:16px}
.ml-page .ml-app .ml-ticks{margin-top:auto;padding-top:14px;border-top:1px solid var(--line)}
.ml-page .ml-app .ml-ticks li{font-size:14.5px}
/* §11 local */
.ml-page .ml-loc h3{margin-top:14px!important}
.ml-page .ml-locrow{display:grid;grid-template-columns:minmax(0,2.1fr) minmax(0,1fr) minmax(0,1fr);gap:18px;margin-top:22px}
.ml-page .ml-loc__ph{position:relative;border-radius:14px;overflow:hidden;min-height:150px}
.ml-page .ml-loc__ph picture,.ml-page .ml-loc__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-fact{display:flex;align-items:center;gap:16px;margin:0;padding:22px;border-radius:14px}
.ml-page .ml-fact span{display:flex;flex-direction:column;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:19px;line-height:1.15}
.ml-page .ml-fact b{font-size:44px;line-height:1}
.ml-page .ml-fact--g{background:var(--gr)}.ml-page .ml-fact--g span{color:#fff}
.ml-page .ml-fact--y{background:var(--yl)}.ml-page .ml-fact--y span{color:#05060A}
/* §13 formats */
.ml-page .ml-fmts{display:grid;grid-template-columns:minmax(0,2.15fr) minmax(0,1fr);gap:22px;align-items:start}
.ml-page .ml-fmt{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(16,24,40,.05);overflow:hidden}
.ml-page .ml-fmt table{width:100%;border-collapse:collapse;margin:0}
.ml-page .ml-fmt th,.ml-page .ml-fmt td{padding:13px 16px;text-align:left;vertical-align:middle;border:0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.4;color:#374151;background:transparent}
.ml-page .ml-fmt thead th{background:#E3EEE3;color:#05060A;font-weight:800;font-size:15px}
.ml-page .ml-fmt tbody th{color:#05060A;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16.5px;width:24%}
.ml-page .ml-fmt tbody tr:last-child th,.ml-page .ml-fmt tbody tr:last-child td{border-bottom:0}
.ml-page .ml-fmt td:nth-child(2){white-space:nowrap;color:#05060A;font-weight:600}
.ml-page .ml-dl{display:flex;flex-wrap:wrap;gap:4px;margin-top:6px}
.ml-page .ml-dl span{padding:1px 7px;border-radius:6px;background:#F1F3EF;color:#4B5563;font-family:'Inter',system-ui,sans-serif;font-weight:600;font-size:12.5px}
.ml-page .ml-glance{padding:24px;border-radius:16px;background:var(--mint);border:1px solid #CFE3D2}
/* §14 custom */
.ml-page .ml-std{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.ml-page .ml-list{border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:0 2px 6px rgba(16,24,40,.05);overflow:hidden}
.ml-page .ml-list__h{margin:0;padding:16px 24px;background:#E3EEE3}
.ml-page .ml-list--o .ml-list__h{background:#FDEEDD}
.ml-page .ml-list .ml-ticks{padding:20px 24px 24px}
.ml-page .ml-list .ml-ticks li{font-size:16px}
.ml-page .ml-five{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:22px;padding:22px 10px;border-radius:16px;background:var(--off);border:1px solid var(--line)}
.ml-page .ml-five li{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:0 14px}
.ml-page .ml-five li+li{border-left:1px solid #D8DAD4}
.ml-page .ml-five b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17px;color:#05060A}
.ml-page .ml-five span{font-size:14.5px;line-height:1.45;color:#374151}
/* §15 facilitators */
.ml-page .ml-fac{display:flex;gap:16px;align-items:flex-start}
.ml-page .ml-strip{display:flex;align-items:center;justify-content:center;gap:16px;margin:30px 0 0;padding:16px 24px;border-radius:16px;background:#FDF2DB;border:1px solid #F6E2B0;color:#05060A;font-size:17.5px;font-weight:600;text-align:left}
.ml-page .ml-strip svg{padding-right:14px;border-right:2px solid #F0C75A;box-sizing:content-box}
/* §16 testimonials */
.ml-page .ml-quote{display:flex;flex-direction:column;width:100%;padding:24px 26px;border-radius:16px;background:#fff;border:2px solid color-mix(in srgb,var(--c) 28%,#fff);box-shadow:0 10px 24px -18px color-mix(in srgb,var(--c) 70%,transparent)}
.ml-page .ml-qm{font-family:'Plus Jakarta Sans',Georgia,serif;font-weight:800;font-size:64px;line-height:.8;color:var(--c);height:38px}
.ml-page .ml-quote blockquote{flex:1}
.ml-page .ml-quote blockquote p{color:#1F2937;font-size:17px;line-height:1.55;margin:0}
.ml-page .ml-quote__by{display:flex;align-items:center;gap:14px;margin:18px 0 0;padding-top:16px;border-top:1px solid var(--line)}
.ml-page .ml-quote__by img{width:64px;height:64px;object-fit:contain;border-radius:12px;background:#fff;border:1px solid var(--line);padding:4px}
.ml-page .ml-quote__by b{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;color:#05060A;font-size:16.5px;line-height:1.3}
/* §17 practice */
.ml-page .ml-case{display:flex;flex-direction:column;width:100%;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 2px 6px rgba(16,24,40,.05);transition:transform .25s ease,box-shadow .25s ease}
.ml-page .ml-case:hover{transform:translateY(-3px);box-shadow:0 18px 32px -16px rgba(16,24,40,.28)}
.ml-page .ml-case__ph{position:relative;aspect-ratio:5/2}
.ml-page .ml-case__ph picture,.ml-page .ml-case__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-case__b{flex:1;padding:18px 22px 6px}
.ml-page .ml-case__tag{display:flex;align-items:center;gap:8px;margin:0 0 12px;padding:6px 12px;border-radius:8px;background:var(--t);color:#05060A;font-weight:700;font-size:13.5px}
.ml-page .ml-case h3{font-size:20px!important}
.ml-page .ml-case dl{margin:12px 0 0;display:flex;flex-direction:column;gap:8px}
.ml-page .ml-case dl div{display:grid;grid-template-columns:96px 1fr;gap:8px}
.ml-page .ml-case dt{font-weight:700;color:#05060A;font-size:14px}
.ml-page .ml-case dd{margin:0;font-size:14.5px;line-height:1.45;color:#374151}
.ml-page .ml-case__f{display:grid;grid-template-columns:1fr 1fr;margin:14px 14px 14px;border-radius:12px;background:var(--t)}
.ml-page .ml-case__f li{display:flex;align-items:center;gap:8px;padding:12px 14px;font-size:13.5px;font-weight:700;color:#05060A;line-height:1.3}
.ml-page .ml-case__f li+li{border-left:1px solid color-mix(in srgb,var(--c) 25%,#fff)}
/* §18 insights */
.ml-page .ml-ins{display:flex;flex-direction:column;gap:8px;padding:20px;border-top:4px solid var(--c)}
.ml-page .ml-ins h3{font-size:17.5px!important;margin-top:6px!important}
.ml-page .ml-ins p{font-size:14.5px}
/* §19 related */
.ml-page .ml-rel{display:flex;align-items:center;gap:16px;color:inherit;padding:20px 22px}
.ml-page .ml-rel__ic{flex:none;display:grid;place-items:center;width:62px;height:62px;border-radius:14px;background:var(--t)}
.ml-page .ml-rel>span:nth-child(2){flex:1}
.ml-page .ml-rel b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17.5px;color:#05060A;line-height:1.25;margin-bottom:4px}
.ml-page .ml-rel small{display:block;font-size:14.5px;line-height:1.45;color:var(--mut)}
.ml-page .ml-rel__go{flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#E3EEE3;color:#05060A;transition:background .2s ease}
.ml-page .ml-rel:hover .ml-rel__go{background:var(--yl)}
/* §20 FAQ: a 2 × 2 grid of the 4 groups = two columns of five */
.ml-page .ml-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.ml-page .ml-fg{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 6px rgba(16,24,40,.05);overflow:hidden}
.ml-page .ml-fg__h{display:flex;align-items:center;gap:12px;margin:0;padding:14px 20px;background:var(--t)}
.ml-page .ml-fg__h b{flex:1;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:18px;color:#05060A;line-height:1.25}
.ml-page .ml-fg__h small{font-size:13.5px;color:#4B5563;white-space:nowrap}
.ml-page .ml-faq{border:0;border-top:1px solid var(--line);border-radius:0;margin:0;background:#fff}
.ml-page .ml-faq summary{display:flex;align-items:center;gap:14px;min-height:62px;padding:12px 20px;cursor:pointer;list-style:none}
.ml-page .ml-faq summary::-webkit-details-marker{display:none}
.ml-page .ml-faq summary:focus-visible{outline:3px solid var(--yl);outline-offset:-3px}
.ml-page .ml-faq__q{flex:1;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:700;font-size:16.5px;color:#05060A;line-height:1.35}
.ml-page .ml-faq[open] .ml-chev{transform:rotate(180deg)}
.ml-page .ml-faq[open] summary{background:#FAFBF8}
.ml-page .ml-faq__a{padding:2px 20px 18px}
.ml-page .ml-faq__a p{margin:0;font-size:15.5px;line-height:1.6;color:#374151}
/* §21 CTA */
.ml-page .ml-cta{padding:56px 0 76px;background:#fff;scroll-margin-top:80px}
.ml-page .ml-cta__box{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);border-radius:20px;overflow:hidden;background:var(--gr);background-image:radial-gradient(ellipse at 0 0,#0E5A45,transparent 60%)}
.ml-page .ml-cta__copy{padding:46px 44px}
.ml-page .ml-cta h2.ml-h2{color:#fff!important;text-transform:none!important;font-size:clamp(28px,2.6cqi,38px)!important}
.ml-page .ml-cta__p{margin:0;color:rgba(255,255,255,.9);font-size:17.5px}
.ml-page .ml-cfacts{display:flex;flex-wrap:wrap;gap:12px 0;margin-top:24px}
.ml-page .ml-cfacts li{display:flex;align-items:center;gap:9px;padding:0 13px;color:#fff;font-size:14px;line-height:1.3}
.ml-page .ml-cfacts li:first-child{padding-left:0}
.ml-page .ml-cfacts li+li{border-left:1px solid rgba(255,255,255,.3)}
.ml-page .ml-cfacts b{display:block;font-size:16px}
.ml-page .ml-cta__ph{position:relative;min-height:380px}
.ml-page .ml-cta__ph::before{content:"";position:absolute;z-index:1;top:0;bottom:0;left:-1px;width:14%;background:var(--gr);border-bottom-right-radius:100% 100%}
.ml-page .ml-cta__ph picture,.ml-page .ml-cta__img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover}
.ml-page .ml-svc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:18px;padding:20px 8px;border-radius:16px;background:var(--cream);border:1px solid #F3E6C2}
.ml-page .ml-svc li{display:flex;align-items:center;gap:14px;padding:4px 18px}
.ml-page .ml-svc li+li{border-left:1px solid #E5D6AE}
.ml-page .ml-svc b{display:block;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:16.5px;color:#05060A}
.ml-page .ml-svc span{font-size:14px;line-height:1.4;color:#4B5563}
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
 .ml-page .ml-cmpc__h{display:flex;align-items:center;gap:12px;padding:16px 20px;background:var(--t);color:#05060A;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;font-size:17.5px}
 .ml-page .ml-cmpc dl{margin:0;padding:6px 20px 18px}
 .ml-page .ml-cmpc dl div{padding:10px 0;border-bottom:1px solid var(--line)}
 .ml-page .ml-cmpc dl div:last-child{border-bottom:0}
 .ml-page .ml-cmpc dt{font-weight:800;color:#05060A;font-size:14px;margin-bottom:4px}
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
@media (prefers-reduced-motion:reduce){.ml-page *{transition:none!important}.ml-page .ml-card:hover,.ml-page .ml-tile:hover,.ml-page .ml-skill:hover,.ml-page .ml-case:hover{transform:none}}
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
         '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n')

# ---------------------------------------------------------------- the colour functions kti_mother reads (the domain's corporate mother page,
# later): the Afghanistan reference stylesheet's named colours → the Columbia palette (DESIGN.md → Build values)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)
def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))
FIXED = {"#0f2922": "#05060a", "#0f2821": "#05060a", "#1d2a27": "#16191f", "#3b4d44": "#374151", "#4f645a": "#4b5563",
         "#4d6258": "#4b5563", "#56625f": "#4b5563", "#64796e": "#6b7280", "#6e8378": "#6b7280", "#91a49a": "#9ca3af",
         "#5c7a34": "#0a4535", "#c98a26": "#d99a00", "#6d4c6e": "#8b5cf6", "#2f7d6d": "#2f7de1", "#a8432f": "#e5484d", "#24584a": "#0a4535"}
def recolour_hex(h):
    h = h.lower()
    if h in FIXED:
        return FIXED[h]
    r, g, b = _hex(h)
    hue, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hue *= 360
    if sat < .05:
        return h
    if 140 <= hue <= 175:                       # deep greens → the Columbia deep green
        return _out(_hls(163, min(light, .5), min(.75, sat * 1.3)))
    if 30 <= hue <= 55 and light < .8:          # gold → the mock-ups' yellow
        return _out(_hls(45, max(light, .55), .9))
    if hue <= 55:                               # creams → the cream
        return _out(_hls(43, max(light, .95), min(sat, .6)))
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
assert text.count(FOLDER) == 1, "Columbia only in the H1 (Q2)"
assert not re.search(r"\d{2,3}[+%]|\b\d{1,3},\d{3}\+|\b\d\.\d/5\b", text), "a statistic (none published, Q3)"
assert not re.search(r"\b(elevate|unlock|unleash|empower(?:s|ed|ing)?|seamless|cutting-edge|world-class|transformative|holistic|leverage|robust|proven|delve)\b", text, re.I), "machine-made words (content-rules.md)"
assert not re.search(r"\b(organization|prioritize|program)\b", text), "UK spelling"
assert "[forminator_form" not in body and "ml-enquire" not in body, "no enquiry section (user, 2026-12-14)"
for h in re.findall(r'href="(#[^"]+)"', body):
    assert re.search(rf'\sid="{h[1:]}"', body), h
assert len(re.findall(r"<details\b", body)) == 10
n = ks.write_page(OUT, X, CSS, H, JS, FONTS, attrs=" data-site-footer")
print(f"{OUT}: {n} bytes · {len(H)} sections ({', '.join(ORDER)}) · site footer")
