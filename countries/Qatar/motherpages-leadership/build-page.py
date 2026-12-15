#!/usr/bin/env python3
"""Qatar · Leadership mother page ("Leadership Training Courses in Qatar", products/motherpages-leadership).

  python3 -I countries/Qatar/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/qatar-motherpages-leadership.html

Stage 2, 2026-12-15. The first leadership mother page on an AVADA site: one Code Block, one wrapper (.ml-page), the
in-page global KTI footer (kti_starter.site_footer; the theme's footer hidden for the page), no markers, no form (every
enquiry button → the Contact page, new tab). Written for the section map approved 2026-12-15 (user, Q1–8):
- the WORDS: the checklist's 21 sections in its order, the live page 81405's 74 courses (course-catalogue.md), its
  "online & face to face" and "half-day intensives to five-day deep dives", the 3 home-page reviews word for word;
  no Lunch & Learn anywhere (Q1), no statistics, no trust line, no brochure band;
- the LOOK (DESIGN.md): each section takes the layout of a Qatar mock-up section (section-map.md → look ←), in the house
  finish (eyebrow with the gold line, navy H2, 14px cards with a hairline border and a soft shadow, card bands, the
  FAQ's two columns of five) and the Qatar palette (maroon, navy, gold; Plus Jakarta Sans + Inter); the featured cards'
  photo headers are SVG Style D icon headers (Q5, kti_cardart icons on a tinted panel); a faint 8-point-star line
  pattern on the navy bands and the CTA (behind the content, U24).
Site facts from DOMAIN.md, the catalogue from course-catalogue.md, the palette from DESIGN.md → Build values.
The names kti_mother reads (P, BIG, NG, FIXED, TV, FONTS, _hex, _out, _hls, recolour_hex, recolour_rgba) stay literal.
"""
import colorsys, json, os, re, sys
from urllib.parse import quote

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
CONTACT = SITE + "/contact-us/"                       # no enquiry section on leadership pages (user, 2026-12-14)
REVIEWS = SITE + "/knowles-training-institute-review-qatar/"   # the site menu's reviews page (section-map.md §16)
ext = kb.ext
X = "ml"

# ---------------------------------------------------------------- palette (DESIGN.md → Build values)
_dm = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
D = {k: json.loads(v) for k, v in re.findall(r"^\| `(\w+)` \| `(.+?)` \|", _dm, flags=re.M)}
VARS, ROT = D["VARS"], D["ROT"]
TINT = {"maroon": "tMaroon", "blue": "tBlue", "green": "tGreen", "amber": "tAmber", "purple": "tPurple", "cyan": "tCyan"}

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
assert N == 74 and len(AREAS) == 6, (N, len(AREAS))
C = COURSES.__getitem__

# ---------------------------------------------------------------- photos: the final set (Stage 4, 2026-12-15)
# The user's 6 final WebP photos (image-prompts.md), uploaded to the Media Library; BG-01 has a file of its own; IMG-11
# (executive coaching, 92848) is a spare with no slot. The 5th value is the object-position, set from kti.slotsAt
# (hero arch 0.5–1.24, pathways 0.98–2.2, applications 2.6, insights 1.03–2.6, CTA 1.77–2.97). Stand-ins before:
# 88721 / 87889 / 89195 / 90156 (Tweaks 7). pic() still writes data-standin: after a re-paste run kti.finalPhotos again.
PHOTOS = {"IMG-01": ("2026/12/leadership-training-courses-in-qatar-hero-1kehcd.webp", 92844, 2400, 850, "65% 50%"),  # §1 hero
          "IMG-08": ("2026/12/leadership-development-training-in-qatar-1kehcd.webp", 92846, 1200, 700, "40% 25%"),    # §6 pathways
          "IMG-09": ("2026/12/practical-leadership-skills-workshop-qatar-1kehcd.webp", 92843, 1800, 1200, "50% 15%"), # §10 applications
          "IMG-10": ("2026/12/corporate-leadership-training-across-qatar-1kehcd.webp", 92847, 2560, 1100, "90% 30%"), # §18 insights
          "BG-01": ("2026/12/leadership-development-programmes-qatar-cta-1kehcd.webp", 92845, 2400, 800, "95% 50%")}  # §21 CTA backdrop
POS = {}

def pic(slot, cls="ml-img", hero=False, bg=False):
    """A photo slot. D11: a 1×1 GIF on phones (≤767px), so it is not downloaded there; the hero too since 2026-12-15
    (user, after Tweaks 4: "Hide it on phones"). Stand-in: data-standin (the final photos at Stage 4)."""
    src, mid, w, h, *pos = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    phone = f'<source media="(max-width:767px)" srcset="{kb.GIF}">'
    return (f'<picture>{phone}<img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" width="{w}" height="{h}" '
            f'{load} decoding="async" style="object-position:{pos[0] if pos else POS[slot]}"></picture>')


# ---------------------------------------------------------------- line icons (Lucide-style, 24×24, as the mock-ups draw them)
P = {
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "userplus": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6M22 11h-6"/>',
 "chart": '<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
 "bars": '<path d="M6 20v-4M12 20v-9M18 20V5"/>',
 "msg": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 "msgs": '<path d="M14 9a2 2 0 0 1-2 2H6l-4 4V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2z"/><path d="M18 9h2a2 2 0 0 1 2 2v11l-4-4h-6a2 2 0 0 1-2-2v-1"/>',
 "cycle": '<path d="M21 12a9 9 0 0 0-15-6.7L3 8"/><path d="M3 3v5h5"/><path d="M3 12a9 9 0 0 0 15 6.7l3-2.7"/><path d="M16 16h5v5"/>',
 "crown": '<path d="M2 5l3 12h14l3-12-6 6-4-7-4 7z"/><path d="M5 21h14"/>',
 "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
 "library": '<path d="M16 6l4 14M12 6v14M8 8v12M4 4v16"/>',
 "compass": '<circle cx="12" cy="12" r="10"/><path d="M16.2 7.8l-2 6.4-6.4 2 2-6.4z"/>',
 "sprout": '<path d="M7 20h10"/><path d="M10 20c5.5-2.5.8-6.4 3-10"/><path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/><path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/>',
 "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "timer": '<path d="M10 2h4M12 14l3-3"/><circle cx="12" cy="14" r="8"/>',
 "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "devices": '<rect x="2" y="4" width="14" height="11" rx="2"/><path d="M6 19h6M9 15v4"/><rect x="17" y="9" width="5" height="11" rx="1"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 "building": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
 "bank": '<path d="M3 21h18M5 21V10M9 21V10M15 21V10M19 21V10M2 10l10-7 10 7z"/>',
 "truck": '<path d="M1 4h14v12H1zM15 9h4l3 3v4h-7"/><circle cx="5.5" cy="18.5" r="2"/><circle cx="18.5" cy="18.5" r="2"/>',
 "hotel": '<path d="M3 21h18M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17"/><path d="M9 7h1M14 7h1M9 11h1M14 11h1M9 15h1M14 15h1M10 21v-3h4v3"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "check": '<path d="M20 6L9 17l-5-5"/>',
 "checkc": '<circle cx="12" cy="12" r="10"/><path d="M8 12l3 3 5-6"/>',
 "badge": '<path d="M12 2l2.4 2.1 3.2-.3.9 3.1 2.8 1.6-1.2 3 1.2 3-2.8 1.6-.9 3.1-3.2-.3L12 22l-2.4-2.1-3.2.3-.9-3.1-2.8-1.6 1.2-3-1.2-3 2.8-1.6.9-3.1 3.2.3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
 "down": '<path d="M12 5v14M19 12l-7 7-7-7"/>',
 "upright": '<path d="M7 17L17 7M8 7h9v9"/>',
 "chevr": '<path d="M9 18l6-6-6-6"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "quote": '<path d="M3 21c3 0 7-1 7-8V5c0-1.2-.8-2-2-2H4c-1.2 0-2 .8-2 2v6c0 1.2.8 2 2 2h3c0 3-2 5-4 5z"/><path d="M14 21c3 0 7-1 7-8V5c0-1.2-.8-2-2-2h-4c-1.2 0-2 .8-2 2v6c0 1.2.8 2 2 2h3c0 3-2 5-4 5z"/>',
 "help": '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
 "cal": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "layers": '<path d="M12 2L2 7l10 5 10-5z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/>',
 "trophy": '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6M18 9h1.5a2.5 2.5 0 0 0 0-5H18M4 22h16M10 14.7V17c0 .6-.5 1-1 1.2C7.8 18.8 7 20.2 7 22M14 14.7V17c0 .6.5 1 1 1.2 1.2.6 2 2 2 3.8M18 2H6v7a6 6 0 0 0 12 0z"/>',
 "swap": '<path d="M16 3l4 4-4 4M20 7H4M8 21l-4-4 4-4M4 17h16"/>',
 "bulb": '<path d="M9 18h6M10 22h4"/><path d="M15.1 14c.2-1 .7-1.7 1.4-2.5A4.6 4.6 0 0 0 18 8 6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/>',
 "x": '<path d="M18 6 6 18M6 6l12 12"/>',
 "search": '<circle cx="11" cy="11" r="8"/><path d="M21 21l-4.3-4.3"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>',
 "trend": '<path d="M22 7l-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
 "tree": '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3M12 12V8"/>',
 "cap": '<path d="M22 10L12 5 2 10l10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
 "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
 "spark": '<path d="M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2z"/>',
 "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
 "sliders": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 4 10 15 15 0 0 1-4 10 15 15 0 0 1-4-10 15 15 0 0 1 4-10z"/>',
 "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 "handshake": '<path d="M11 17l2 2a1 1 0 0 0 1.4 0l4.6-4.6a1 1 0 0 0 0-1.4L13 7"/><path d="M14 14l-3-3M2 12l5-5 3 3-3 3M22 12l-4-4"/><path d="M7 13l3 3"/>',
 "headset": '<path d="M3 14v-2a9 9 0 0 1 18 0v2"/><path d="M21 15a2 2 0 0 1-2 2h-1v-6h1a2 2 0 0 1 2 2zM3 15a2 2 0 0 0 2 2h1v-6H5a2 2 0 0 0-2 2z"/><path d="M18 17v1a3 3 0 0 1-3 3h-3"/>',
 "zap": '<path d="M13 2L3 14h9l-1 8 10-12h-9z"/>',
 "listcheck": '<path d="M11 6h10M11 12h10M11 18h10"/><path d="M3 6l1.5 1.5L7 5M3 12l1.5 1.5L7 11M3 18l1.5 1.5L7 17"/>',
 "presentation": '<path d="M2 3h20M4 3v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V3M12 16v5M8 21h8"/>',
 "filter": '<path d="M3 6h18M7 12h10M10 18h4"/>',
 "scale": '<path d="M12 3v18M5 21h14M6 7h12"/><path d="M6 7l-3 7a3 3 0 0 0 6 0zM18 7l-3 7a3 3 0 0 0 6 0z"/>',
 "flag": '<path d="M4 22V4M4 4h13l-2 4 2 4H4"/>',
}


def I_line(name, size=22, sw=1.75):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')


BIG = {}   # no picture-card banners: the featured headers are Style D icons (sd below)


def BIGI(k, size=64):
    return ""


# Style D icons (shared/icons, kti_cardart) for the featured course headers (user, 2026-12-15, Q5): drawn in the card's tone
def sd(name, tone, size=84):
    g, d = VARS[tone], VARS[TINT[tone]]
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, VARS["gold"], d)}</svg>')


# Tweaks 2 (user, 2026-12-15: "a consistent set pulled from our existing icon library"): the small icons (course meta,
# arrows, the formats' clocks and notes, the card bands, the head facts, the search) come from the shared Style D library
# (shared/icons, kti_cardart) in one flat two-tone style: g = the icon (currentColor), g2 = the accent, d = the cut-outs
# (the colour behind). The library has no arrow: it is drawn here in the same style (a filled disc, the arrow cut out).
def _i_arrow(g, g2, d, rot=0):
    return (f'<g transform="rotate({rot} 50 50)"><circle cx="50" cy="50" r="46" fill="{g}"/>'
            f'<path d="M28 50h40M52 33l17 17-17 17" fill="none" stroke="{d}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></g>')
def _i_tick(g, g2, d):
    return (f'<circle cx="50" cy="50" r="46" fill="{g}"/>'
            f'<path d="M29 51l14 14 29-30" fill="none" stroke="{d}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
def _i_close(g, g2, d):
    return (f'<circle cx="50" cy="50" r="46" fill="{g}"/>'
            f'<path d="M34 34l32 32M66 34L34 66" fill="none" stroke="{d}" stroke-width="11" stroke-linecap="round"/>')
LIB_ARROWS = {"arrow": 0, "down": 90, "upright": -45}
DRAWN = {"tick": _i_tick, "close": _i_close}
def LI(name, size=16, g="currentColor", g2=None, d="#fff"):
    g2 = g2 or VARS["gold"]
    body = (_i_arrow(g, g2, d, LIB_ARROWS[name]) if name in LIB_ARROWS else DRAWN[name](g, g2, d) if name in DRAWN
            else ca.ICONS[name](g, g2, d))
    return f'<svg class="ml-li" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">{body}</svg>'
# Every icon of the page from the library (user, 2026-12-15, after Tweaks 2: "I want all icons changed"): the old line
# names → library names, chosen so no two cards of one set share an icon; tick and close drawn like the arrow.
# The testimonial quote mark stays a typographic mark (I_line "quote").
LMAP = {"users": "people", "user": "id-badge", "userplus": "people", "chart": "chart", "bars": "column-chart", "msg": "chat",
        "msgs": "dialogue", "cycle": "cycle", "crown": "crown", "book": "book", "library": "book", "compass": "compass",
        "sprout": "plant", "target": "target", "clock": "clock", "timer": "hourglass", "monitor": "monitor", "devices": "smartphone",
        "gear": "gears", "building": "bank", "bank": "bank", "truck": "truck", "hotel": "house", "pin": "map-pin", "badge": "medal",
        "help": "signpost", "cal": "calendar", "layers": "layers", "trophy": "trophy", "swap": "scales", "bulb": "bulb",
        "search": "magnifier", "doc": "pen", "trend": "rocket", "tree": "org-chart", "cap": "cap", "share": "network", "spark": "star",
        "heart": "heart", "sliders": "toggle", "globe": "globe", "briefcase": "briefcase", "handshake": "handshake",
        "headset": "headset", "zap": "magic-wand", "listcheck": "clipboard", "presentation": "lectern", "filter": "funnel",
        "scale": "scales", "check": "tick", "checkc": "tick", "x": "close", "chevr": "arrow", "arrow": "arrow", "down": "down",
        "upright": "upright", "plus": "close"}
def _mixhex(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * t + int(b[i:i + 2], 16) * (1 - t)):02X}" for i in (0, 2, 4))
def I(name, size=22, sw=None, t=None, d=None, g2=None):
    """A library icon in the place of a line icon: t = the card tone whose tint is behind it (the cut-outs take it)."""
    if name == "quote":
        return I_line(name, size, 0)
    return LI(LMAP.get(name, name), size, g2=g2, d=d or (VARS[TINT[t]] if t else "#fff"))
BAND_LIB = {"compass": "compass", "trend": "chart", "briefcase": "briefcase", "cal": "calendar", "sliders": "toggle", "badge": "medal", "msg": "chat"}


TV = {"maroon": "maroon", "blue": "blue", "green": "green", "amber": "amber", "purple": "purple", "cyan": "cyan"}
def tc(t):
    return f" t-{t}"
def tile(icon, t, size=22, cls="ml-ic"):
    d = _mixhex(VARS[t], "#141B3F", .7) if "--solid" in cls else VARS[TINT[t]]
    return f'<span class="{cls} t-{t}">{I(icon, size, d=d)}</span>'
def head(eye, h2, lead=None, center=False, side=""):
    h = (f'<div class="ml-head{" ml-head--c" if center else ""}"><p class="ml-eye">{eye}</p><h2 class="ml-h2">{h2}</h2>'
         + (f'<p class="ml-lead">{lead}</p>' if lead else "") + "</div>")
    return f'<div class="ml-headrow">{h}<div class="ml-headside">{side}</div></div>' if side else h
LVT = {"Foundation": "green", "Intermediate": "blue", "Advanced": "maroon"}
def lvchip(lv):
    return f'<span class="ml-lv t-{LVT[lv]}">{I("bars", 14, t=LVT[lv])}{lv}</span>'
def go(text, icon="arrow"):
    return f'<span class="ml-go">{text}{LI(icon, 16)}</span>'
def cta(href, text, cls="ml-btn"):
    return f'<a class="{cls}" href="{href}">{text}</a>' if href.startswith("#") else ext(href, text, cls)
def band(icon, title, line, text, href, dark=False):
    """A card band (D8: a button outside the hero and CTA), content width, 16px corners (U38), 2–3 sections apart (U39)."""
    return (f'<div class="ml-band{" ml-band--dark" if dark else ""}"><span class="ml-band__ic">{LI(BAND_LIB[icon], 28, "#141B3F", VARS["maroon"], VARS["gold"]) if dark else LI(BAND_LIB[icon], 28, "#fff", "#E6C27A", VARS["maroon"])}</span>'
            f'<span class="ml-band__t"><b>{title}</b><span>{line}</span></span>{cta(href, text, "ml-btn ml-btn--light" if dark else "ml-btn")}</div>')
def row(lead, line, text, href):
    """The plain centred row where a band would sit next to another band's section (U39)."""
    return f'<div class="ml-row"><p><b>{lead}</b> {line}</p>{cta(href, text)}</div>'


H = []
def sec(sid, body, cls="ml-section"):
    H.append(f'<section id="ml-{sid}" class="{cls}"><div class="ml-wrap">{body}</div></section>')


# ================================================================ §1 HERO (mock-up 1-s01–s02: arch photo right, fact strip across its foot)
hfacts = [("book", "maroon", f"{N} Courses", f"{len(AREAS)} capability areas"), ("bars", "blue", "All Levels", "New to senior leaders"),
          ("devices", "green", "3 Formats", "Onsite, virtual or blended"), ("sliders", "amber", "Customised", "To your organisation")]
FLAG = ('<svg class="ml-flag" width="32" height="20" viewBox="0 0 32 20" aria-hidden="true"><rect width="32" height="20" rx="2" fill="#7A1737"/>'
        '<path d="M0 0h9l3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1 3 1.1-3 1.1H0z" fill="#fff"/>'
        '<rect x=".5" y=".5" width="31" height="19" rx="1.5" fill="none" stroke="#E6E6EC"/></svg>')
H.append(f'''<section id="ml-hero" class="ml-hero">
<div class="ml-hero__ph" data-img="IMG-01"><div class="ml-arch">{pic("IMG-01", hero=True)}</div></div>
<div class="ml-wrap ml-hero__in"><div class="ml-hero__copy">
<p class="ml-hero__eye">{FLAG}<span>Leadership development for {COUNTRY} organisations</span></p>
<h1 id="ml-h1"><span class="ml-l">Leadership Training</span> <span class="ml-l">Courses in <em>{COUNTRY}</em></span></h1>
<p class="ml-hero__sub">Build better leaders. Drive real business results.</p>
<p class="ml-hero__p">Develop leaders from emerging supervisors to senior executives with practical courses in communication, coaching, team leadership, strategy, change and performance, available online or face to face across {COUNTRY}.</p>
<div class="ml-btns"><a class="ml-btn" href="#ml-catalogue">Browse All Courses</a>{ext(CONTACT, "Help Me Choose a Course", "ml-btn ml-btn--line")}</div></div>
<ul class="ml-hfacts">{"".join(f'<li>{tile(i, t, 24)}<span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in hfacts)}</ul></div></section>''')

# ================================================================ §2 WHAT IS (mock-up 1-s03–s06: copy left, 2×2 cards right, facts panel, centred link)
caps = [("compass", "maroon", "Lead yourself", "Set priorities, manage pressure and build confidence."),
        ("users", "blue", "Lead a team", "Delegate work, agree goals and keep performance on track."),
        ("sprout", "green", "Develop others", "Coach through better questions and useful feedback."),
        ("cycle", "amber", "Lead change", "Guide people through uncertainty and new ways of working.")]
facts = [("users", "maroon", "Best for", "Organisations of all sizes"), ("target", "blue", "Common goals", "Delegation, coaching, change"),
         ("bars", "green", "Learning levels", "Emerging to senior leaders"), ("clock", "amber", "Typical duration", "Half a day to five days"),
         ("monitor", "purple", "Delivery options", "Onsite, online or blended"), ("sliders", "cyan", "Customisation", "Your industry and language")]
sec("what", f'''<div class="ml-what"><div class="ml-what__copy">{head("Build capability, not just knowledge", "What is leadership training for organisations?")}
<p>Leadership training helps the people who guide others do it well: set direction, communicate clearly, delegate, coach and make sound decisions under pressure.</p>
<p>Our courses build those skills through practice, not theory alone. Participants work on real situations from their own teams, from a first difficult conversation to leading a change programme.</p>
<p>Every course can be shaped for {COUNTRY} workplaces, with your industry’s examples and your organisation’s goals, delivered online or face to face, from half-day intensives to five-day deep dives.</p></div>
<ul class="ml-caps">{"".join(f'<li class="ml-card ml-cap{tc(t)}">{tile(i, t)}<h3>{a}</h3><p>{b}</p></li>' for i, t, a, b in caps)}</ul></div>
<ul class="ml-facts">{"".join(f'<li class="t-{t}"><span class="ml-fi">{I(i, 24, t=t)}</span><span><b>{a}</b>{b}</span></li>' for i, t, a, b in facts)}</ul>
<p class="ml-more"><a href="#ml-catalogue">Available courses: {N} courses across {len(AREAS)} capability areas {LI("down", 16)}</a></p>''')

# ================================================================ §3 PROBLEMS (mock-up 2-s11–s12 "business need" cards, 3 × 2) + the card band
probs = [("userplus", "maroon", "New leaders", "“Our best specialists were promoted, but nobody taught them to lead.”", "Help new leaders move from doing the work to leading the people who do it.", "Transitioning to Leadership"),
         ("chart", "blue", "Team performance", "“Managers are busy, but the team still misses its targets.”", "Set clear expectations, give feedback and keep performance on track.", "Performance Management"),
         ("msgs", "green", "Communication", "“Important messages get lost between managers and their teams.”", "Build the clarity and confidence to explain decisions and handle tough conversations.", "Leadership Communication"),
         ("sprout", "amber", "Talent development", "“Our managers solve every problem instead of growing their people.”", "Use coaching questions and feedback to build capability in the team.", "Coaching and Mentoring Skills"),
         ("cycle", "purple", "Change", "“People understand the new strategy but struggle to lead the change.”", "Communicate change, handle resistance and keep teams moving forward.", "Change Management and Leadership"),
         ("compass", "cyan", "Senior leadership", "“Experienced managers need a broader, more strategic view.”", "Strengthen strategic thinking, judgement and influence at senior level.", "Strategic Leadership")]
ARR16 = LI("arrow", 16)
def prob(i, t, g, p, l, c):
    return (f'<li class="ml-card ml-prob{tc(t)}"><span class="ml-prob__top">{tile(i, t)}<span class="ml-tag t-{t}">{g}</span></span>'
            f'<h3>{p}</h3><p>{l}</p><span class="ml-prob__rec"><small>Recommended course</small>{ext(C(c)["url"], c + " " + ARR16, "ml-link")}</span></li>')
sec("problems", head("Start with the leadership problem", "What are you trying to fix in your team?",
        "Pick the challenge that sounds most like your team, and start with the course built for it.")
    + '<ul class="ml-g3 ml-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + band("compass", "Not sure which course is right?", "Tell us about your team’s goals and challenges, and we’ll recommend the courses that fit.", "Get a Recommendation", CONTACT),
    "ml-section ml-band-grey")

# ================================================================ §4 FEATURED (mock-up 1-s07–s13: 3 × 2 cards; the photo header → a Style D icon header, Q5)
feat = [("ladder", "maroon", "New managers", "Leadership Skills for New Managers", "New managers"),
        ("chess", "blue", "Strategy", "Strategic Leadership", "Senior leaders"),
        ("plant", "green", "Coaching", "Coaching and Mentoring Skills", "People managers"),
        ("megaphone", "amber", "Communication", "Leadership Communication", "Team leaders"),
        ("trophy", "purple", "Team performance", "Leading High-Performance Teams", "Managers"),
        ("cycle", "cyan", "Change", "Change Management and Leadership", "Change leads")]
FEAT_TITLE = {"Change Management and Leadership": "Change Management &amp; Leadership"}   # one line (Tweaks 2)
def fcard(ic, t, g, c, a):
    inner = (f'<span class="ml-fc__h t-{t}">{sd(ic, t)}<span class="ml-pill t-{t}"><i></i>{g}</span></span>'
             f'<span class="ml-fc__b"><b>{FEAT_TITLE.get(c, c)}</b><small>{C(c)["line"]}</small>'
             f'<span class="ml-fc__f"><span class="ml-meta"><span>{LI("people", 16)}{a}</span><span>{LI("column-chart", 16)}{C(c)["level"]}</span></span>{go("View Course")}</span></span>')
    return "<li>" + ext(C(c)["url"], inner, f"ml-card ml-fc t-{t}") + "</li>"
sec("featured", head("Course highlights", "Featured leadership courses", None,
        side=f'<a class="ml-link" href="#ml-catalogue">Browse all {N} courses {LI("down", 16)}</a>')
    + '<ul class="ml-g3 ml-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ §5 CATALOGUE (mock-up 2-s01–s08: the accordion, first open, one at a time)
AREA_IC = ["compass", "users", "msgs", "sprout", "trend", "building"]
def course_card(c):
    return ("<li>" + ext(c["url"], f'<b>{c["name"]}</b><small>{c["line"]}</small>{go("View Course")}', "ml-cc")
            .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
acc = []
for k, a in enumerate(AREAS):
    t, op = ROT[k], k == 0
    acc.append(f'<li class="ml-area t-{t}{" is-open" if op else ""}"><h3 class="ml-area__h"><button type="button" class="ml-area__bar" id="ml-ab{k + 1}" '
               f'aria-expanded="{"true" if op else "false"}" aria-controls="ml-ap{k + 1}">{tile(AREA_IC[k], t)}'
               f'<span class="ml-area__n">{a["name"][0].upper() + a["name"][1:]}<small>{a["line"]}</small></span>'
               f'<span class="ml-count">{len(a["courses"])} courses</span><span class="ml-pm" aria-hidden="true"></span></button></h3>'
               f'<div class="ml-area__p" id="ml-ap{k + 1}" role="region" aria-labelledby="ml-ab{k + 1}"{"" if op else " hidden"}>'
               f'<ul class="ml-ccs">{"".join(course_card(c) for c in a["courses"])}</ul></div></li>')
sec("catalogue", f'<div class="ml-head ml-head--side"><p class="ml-eye">Course directory</p><h2 class="ml-h2">Browse all leadership courses</h2>'
        f'<p class="ml-sidefact">{LI("book", 20)}<span>{N} courses across {len(AREAS)} areas</span></p>'
        f'<p class="ml-lead">Every leadership course we run in {COUNTRY}, in six capability areas. Open an area, then any course for its objectives, outline and delivery options.</p></div>'
    + f'<div class="ml-search" role="search"><div class="ml-search__f">{LI("magnifier", 20, g2=VARS["maroon"])}<input type="search" id="ml-q" placeholder="Search {N} courses by name, skill or topic" aria-label="Search the leadership courses" aria-controls="ml-acc" autocomplete="off" spellcheck="false">'
      f'<button type="button" class="ml-search__x" aria-label="Clear the search" hidden>{I("x", 18, 2.2)}</button></div><p class="ml-search__s" aria-live="polite"></p></div>'
    + f'<p class="ml-nores" hidden>{LI("magnifier", 22, g2=VARS["maroon"])}<span>No courses match “<b class="ml-nores__q"></b>”. Try a shorter word or another topic, or {ext(CONTACT, "ask us to recommend one", "ml-link")}.</span></p>'
    + f'<ul class="ml-acc" id="ml-acc">{"".join(acc)}</ul>', "ml-section ml-band-grey")

# ================================================================ §6 PATHWAYS (mock-up 3-s05: photo with the maroon card + icon steps; 3-s01–s04: the audience cards)
paths = [("user", "Foundation", "Emerging leaders", "Build the confidence to lead from day one.",
          "For first-time supervisors, team leads and high-potential staff.",
          ["Foundations of Leadership", "Transitioning to Leadership", "Leadership Skills for New Managers"]),
         ("users", "Intermediate", "Managers & team leaders", "Lead people, not just work.",
          "For managers who delegate, coach and manage performance.",
          ["Leading High-Performance Teams", "Coaching and Mentoring Skills", "Performance Management"]),
         ("crown", "Advanced", "Senior leaders", "Shape direction across the organisation.",
          "For heads of department and executives who lead strategy.",
          ["Strategic Leadership", "Change Management and Organizational Leadership", "Transformational Leadership"])]   # an Advanced course (Tweaks 5)
LEG = [("Foundation", "user", "new and aspiring leaders: core skills and confidence"), ("Intermediate", "users", "managers and team leaders: people and performance"),
       ("Advanced", "crown", "senior leaders: strategy, change and influence")]
def path(i, lv, nm, pr, d, cs):
    t = LVT[lv]
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="ml-num">{k + 1}</span><span>{c}</span>{lvchip(C(c)["level"])}') + "</li>" for k, c in enumerate(cs))
    return (f'<li class="ml-card ml-path{tc(t)}"><span class="ml-path__top">{tile(i, t, 24)}<span class="ml-tag t-{t}">{lv}</span></span>'
            f'<h3>{nm}</h3><p class="ml-path__pr">{pr}</p><p>{d}</p><p class="ml-path__h">Start with</p><ol>{ol}</ol></li>')   # no level foot bar (Tweaks 5)
sec("pathways", f'''<div class="ml-sel"><div class="ml-sel__ph" data-img="IMG-08">{pic("IMG-08")}
<p class="ml-qcard">{I("help", 26, d=VARS["maroon"], g2="#fff")}<span>Which decisions will this leader need to own next year?</span></p></div>
<div class="ml-sel__r">{head("A path for every leadership stage", "Who it’s for and where to start", "Start from the leader’s next step, not the job title. Each pathway pairs a level with three real courses to begin with.")}
<ul class="ml-steps3">{"".join(f'<li>{tile(i, LVT[lv])}<span><b>{lv}</b>{d[0].upper() + d[1:]}</span></li>' for lv, i, d in LEG)}</ul></div></div>
<ul class="ml-g3 ml-paths">{"".join(path(*p) for p in paths)}</ul>'''
    + band("compass", "Not sure where to start?", "Tell us about your leaders’ roles and experience, and we’ll recommend a pathway for your team.", "Get a Recommendation", CONTACT))

# ================================================================ §7 COMPARE (the mock-ups' card finish: navy table head, tinted level chips); phones: 4 stacked cards
cmp = [("Leadership Skills for New Managers", "userplus", "maroon", "Someone has just stepped up from doing the work to leading it.", "Shift from managing tasks to leading people and performance.", "New and recently promoted managers."),
       ("Leading High-Performance Teams", "users", "blue", "A team is capable but not yet working as one.", "Build trust, accountability and shared goals in the team.", "Team leaders and managers of established teams."),
       ("Coaching and Mentoring Skills", "sprout", "green", "Managers solve problems their people could solve themselves.", "Develop people through coaching conversations and feedback.", "Managers, supervisors and HR partners who develop others."),
       ("Strategic Leadership", "compass", "purple", "Leaders need to set direction beyond their own function.", "Strengthen strategic thinking, decisions and influence.", "Senior leaders and heads of department.")]
RQ = [("bars", "Level"), ("target", "When to choose"), ("compass", "Main purpose"), ("users", "Best for")]
thead = '<tr><th scope="col" class="ml-cmp__corner">Compare</th>' + "".join(
    f'<th scope="col">{ext(C(c)["url"], f"{tile(i, t, 20)}<span>{c}</span>")}</th>' for c, i, t, *_ in cmp) + "</tr>"
tbody = "".join(f'<tr><th scope="row">{I(ri, 18)}{rk}</th>' + "".join(
    f'<td>{lvchip(C(c)["level"]) if k == 0 else v[k - 1]}</td>' for c, i, t, *v in cmp) + "</tr>" for k, (ri, rk) in enumerate(RQ))
cards = "".join(f'<li class="ml-card{tc(t)}">' + ext(C(c)["url"], f'{tile(i, t, 20)}<b>{c}</b>', "ml-cmpc__h") + "<dl>"
                + "".join(f"<div><dt>{rk}</dt><dd>{lvchip(C(c)['level']) if k == 0 else v[k - 1]}</dd></div>" for k, (ri, rk) in enumerate(RQ)) + "</dl></li>"
                for c, i, t, *v in cmp)
sec("compare", head("Shortlist with confidence", "Compare popular courses", "Four of our most requested leadership courses side by side, so you can match the course to the need.")
    + f'<div class="ml-cmp"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="ml-cmpc">{cards}</ul>', "ml-section ml-band-grey")

# ================================================================ §8 JOURNEY (mock-up 4-s01–s02: tinted circles on a dashed line) + the outcomes panel
steps = [("user", "maroon", "Prepare", "Understand your leadership style and set clear development goals."),
         ("users", "blue", "Lead", "Apply core leadership skills to guide your team day to day."),
         ("sprout", "green", "Develop", "Grow others through coaching, feedback and development conversations."),
         ("share", "amber", "Influence", "Build influence across teams and with senior stakeholders."),
         ("trend", "purple", "Transform", "Lead change and shape direction for the wider organisation.")]
aims = ["More confident leaders in difficult conversations", "Clearer direction and priorities for teams", "Delegation that builds ownership",
        "Regular coaching and feedback habits", "Sounder decisions under pressure", "Leaders who carry change through"]
sec("journey", head("From individual contributor to organisational leader", "Leadership development journey",
        "Leadership grows in stages. Our courses meet leaders at each one, from self-awareness to organisation-wide impact.", center=True)
    + '<ol class="ml-journey">' + "".join(f'<li class="t-{t}"><span class="ml-jc">{I(i, 30, t=t)}<span class="ml-jn">{k + 1}</span></span><h3>{a}</h3><p>{b}</p></li>'
                                        for k, (i, t, a, b) in enumerate(steps)) + "</ol>"
    + f'<div class="ml-outc"><p class="ml-outc__h">{tile("target", "maroon", 22)}<span><b>What our programmes aim for</b>The outcomes each course is designed around</span></p><ul>'
    + "".join(f'<li>{I("checkc", 20)}<span>{o}</span></li>' for o in aims) + "</ul></div>")

# ================================================================ §9 SKILLS (mock-up 2-s09–s10: navy band, 6 translucent cards) + the band
skills = [("compass", "Foundation", "Direction", "Set clear priorities and align the team to what matters most."),
          ("msg", "Foundation", "Communication", "Explain decisions clearly, listen well and build trust."),
          ("users", "Intermediate", "Delegation", "Hand over the right work and build ownership in the team."),
          ("sprout", "Intermediate", "Coaching", "Use questions and feedback to develop people’s capability."),
          ("share", "Advanced", "Influence", "Win support across teams and with senior stakeholders."),
          ("target", "Advanced", "Strategic judgement", "Weigh options, think ahead and decide with confidence.")]
sec("skills", head("The capabilities behind effective leadership", "Skills & capabilities",
        f"Six capabilities run through every leadership course we deliver in {COUNTRY}, from a leader’s first team to the executive table.")
    + '<ul class="ml-g3 ml-skills">' + "".join(f'<li class="ml-skill t-{ROT[k]}">{tile(i, ROT[k], 22, "ml-ic ml-ic--solid")}{lvchip(lv)}<h3>{a}</h3><p>{b}</p></li>'
                                             for k, (i, lv, a, b) in enumerate(skills)) + "</ul>"
    + band("trend", "From knowledge to capability", "Every course is built around practice, so new skills carry into the working week.", "Browse All Courses", "#ml-catalogue", dark=True),
    "ml-section ml-navy")

# ================================================================ §10 APPLICATIONS (mock-up 3-s06–s09: department cards with tinted heads) + photo + a plain row (U39)
apps = [("gear", "maroon", "Operations", ["Brief shifts and set clear priorities", "Delegate tasks with clear ownership", "Lead continuous improvement", "Keep teams steady through peak periods"]),
        ("chart", "blue", "Sales", ["Coach sellers after customer calls", "Run focused pipeline reviews", "Set targets the team owns", "Recognise and motivate performance"]),
        ("headset", "green", "Customer service", ["Lead service teams through busy periods", "Coach staff after a difficult call", "Handle escalations calmly", "Build a culture of service quality"]),
        ("heart", "amber", "HR & people teams", ["Support managers in their first year", "Lead performance conversations", "Build leadership pipelines", "Guide managers through change"]),
        ("tree", "purple", "Project teams", ["Lead cross-functional teams", "Align stakeholders on priorities", "Raise risks early and clearly", "Keep delivery on track"]),
        ("crown", "cyan", "Senior management", ["Set direction and strategy", "Lead organisational change", "Communicate decisions across levels", "Build a strong leadership team"])]
sec("applications", f'''<div class="ml-apphead">{head("Leadership where work actually happens", "Workplace applications", "Leadership skills show up in every function. Here is how they apply in the teams our clients most often train.")}
<div class="ml-apphead__ph" data-img="IMG-09">{pic("IMG-09")}</div></div>
<ul class="ml-g3 ml-apps">{"".join(f'<li class="ml-card ml-app{tc(t)}"><span class="ml-app__h t-{t}">{I(i, 22, t=t)}<h3>{nm}</h3></span><ul>' + "".join(f"<li>{I('check', 16, 2.2)}{x}</li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps)}</ul>'''
    + band("briefcase", "Discuss your use cases.", "Tell us which teams you want to develop, and we’ll suggest the courses that fit.", "Discuss Your Use Cases", CONTACT))

# ================================================================ §11 IN QATAR (mock-up 4-s07–s08: copy left, the place panel right with a "Doha, Qatar" pin chip)
CITIES4 = ["Doha", "Al Rayyan", "Al Wakrah", "Al Khor"]
# The map (Tweaks 1, 2026-12-15): the real outline (countries/Qatar/map/qatar-map.json: geoBoundaries, places from
# OpenStreetMap), equirectangular at 25.3°N, gold line on navy, the four cities at their true positions, Doha largest.
# Labels sit east of the pins (in the sea) and Al Rayyan's west of its pin, so none overlap at any width (one scale).
QMAP = json.load(open(os.path.join(HERE, "..", "map", "qatar-map.json"), encoding="utf-8"))
QK = 380.0; QKX = QK * 0.90408                                   # cos(25.3°)
qx = lambda lon: (lon - 50.70) * QKX
qy = lambda lat: (26.22 - lat) * QK
def _qdp(pts, tol):
    if len(pts) < 3: return pts
    (ax, ay), (bx, by) = pts[0], pts[-1]; dx, dy = bx - ax, by - ay; L = (dx * dx + dy * dy) ** .5
    dmax, idx = 0, 0
    for i in range(1, len(pts) - 1):
        px, py = pts[i]
        d = abs(dy * px - dx * py + bx * ay - by * ax) / L if L else ((px - ax) ** 2 + (py - ay) ** 2) ** .5
        if d > dmax: dmax, idx = d, i
    return _qdp(pts[:idx + 1], tol)[:-1] + _qdp(pts[idx:], tol) if dmax > tol else [pts[0], pts[-1]]
def qmap():
    land = []
    for r in QMAP["country"]:
        p = _qdp([(qx(a), qy(b)) for a, b in r], 0.9)
        xs, ys = [a for a, _ in p], [b for _, b in p]
        if len(p) < 4 or (max(xs) - min(xs)) * (max(ys) - min(ys)) < 12: continue
        land.append("M" + " ".join(f"{a:.1f} {b:.1f}" for a, b in p[:-1]) + "Z")
    lbl = {"Doha": (20, 11, "start"), "Al Rayyan": (-16, 10, "end"), "Al Wakrah": (16, 22, "start"), "Al Khor": (16, 10, "start")}
    mk = []
    for c in CITIES4:
        x, y = qx(QMAP["places"][c][0]), qy(QMAP["places"][c][1]); dx, dy, an = lbl[c]
        main = c == "Doha"
        dots = ('<circle class="ml-mk__halo" r="24"/><circle class="ml-mk__pulse" r="12"/><circle class="ml-mk__dot" r="12"/><circle class="ml-mk__in" r="4.5"/>'
                if main else '<circle class="ml-mk__hit" r="18"/><circle class="ml-mk__dot" r="8"/>')
        mk.append(f'<g class="ml-mk{" ml-mk--main" if main else ""}" data-city="{c}" transform="translate({x:.1f} {y:.1f})" tabindex="0" role="button" aria-label="{c}">'
                  f'{dots}<text class="ml-mk__l" x="{dx}" y="{dy}" text-anchor="{an}">{c}</text></g>')
    return (f'<svg class="ml-qmap" viewBox="0 0 560 680" role="group" aria-label="Map of {COUNTRY}: we deliver onsite in {", ".join(CITIES4[:-1])} and {CITIES4[-1]}">'
            f'<path class="ml-qmap__land" d="{"".join(land)}"/>{"".join(mk)}</svg>')
kways = [("briefcase", "maroon", "Industry examples", "Scenarios matched to your sector and your teams’ daily work."),
         ("globe", "blue", "Multicultural teams", f"Practical tools for leading the mixed teams of {COUNTRY}’s workplaces."),
         ("users", "green", "Regional facilitators", "Facilitators matched to your audience, industry and ways of working."),
         ("pin", "amber", "Regional reach", f"Onsite in {COUNTRY}’s main cities, or live online wherever your teams are.")]
sec("local", f'''<div class="ml-local"><div class="ml-local__l">{head(f"Built for {COUNTRY} workplaces", f"Leadership training in {COUNTRY}",
        f"Leadership courses for organisations across {COUNTRY}, delivered onsite at your premises or live online, with examples that fit the way your teams work.")}
<ul class="ml-g2 ml-kways">{"".join(f'<li class="ml-card ml-kway{tc(t)}">{tile(i, t)}<span><h3>{a}</h3><p>{b}</p></span></li>' for i, t, a, b in kways)}</ul></div>
<div class="ml-place"><p class="ml-place__h">Across {COUNTRY}, onsite or online</p>
<ul class="ml-place__f"><li><b>{N}</b><span>leadership courses in {len(AREAS)} capability areas</span></li><li><b>2 ways</b><span>onsite across {COUNTRY} or live online</span></li></ul>
<div class="ml-place__geo">{qmap()}
<ul class="ml-place__c" aria-label="Cities">{"".join(f'<li data-city="{c}">{I("pin", 14, d="#1A2352", g2="#fff")}{c}</li>' for c in CITIES4)}</ul></div>
<p class="ml-place__note">{I("monitor", 16, d="#1A2352", g2="#fff")}<span>Live online: wherever your teams work in {COUNTRY}</span></p></div></div>''', "ml-section ml-band-grey")

# ================================================================ §12 DELIVERY (mock-up 5-s03: the step row with hairlines; 4-s07's ticks)
dsteps = [("search", "maroon", "Understand", "We learn about your goals, your people and the challenges they face."),
          ("doc", "blue", "Contextualise", "We shape examples and activities around your industry and workplace."),
          ("presentation", "green", "Learn", "Participants gain practical tools and frameworks from an experienced facilitator."),
          ("msgs", "amber", "Practise", "Role plays, discussions and exercises let everyone try the skills safely."),
          ("listcheck", "purple", "Apply", "Each participant leaves with an action plan for their own team.")]
expect = ["Expert-led, facilitated discussion", "Practical exercises and tools", "Reflection on your own leadership style",       # left
          "Realistic leadership scenarios", "Peer learning across functions", "An action plan for the workplace"]                   # right
sec("delivery", head("A practical learning experience", "How training is delivered",
        "Every course follows the same five steps, so learning turns into action back at work.")
    + '<ol class="ml-dsteps">' + "".join(f'<li class="t-{t}"><span class="ml-ds__top">{tile(i, t)}<small>Step {k + 1}</small></span><h3>{a}</h3><p>{b}</p>'
                                       + (f'<span class="ml-ds__arr" aria-hidden="true">{I("chevr", 14, 2.4)}</span>' if k < 4 else "") + "</li>"
                                       for k, (i, t, a, b) in enumerate(dsteps)) + "</ol>"
    + f'<div class="ml-expect"><p class="ml-expect__h">{I("listcheck", 28)}<b>What you can expect</b></p><ul>'
    + "".join(f'<li>{I("checkc", 20)}<span>{x}</span></li>' for x in expect) + "</ul></div>")

# ================================================================ §13 FORMATS (mock-up 4-s03–s06: big figure + unit, bar, legend) + the band
fmts = [("½", "day", "maroon", "Half-day", "Focused skill development and practical tools.", "ov", "One skill, practised in depth."),
        ("1", "day", "blue", "1-day", "Core leadership capabilities for a team.", "ovb", "Balanced depth and practice."),
        ("2", "days", "green", "2-day", "In-depth learning, behaviour change and action planning.", "ovb", "Practise, get feedback, plan."),
        ("5", "days", "amber", "5-day intensive", "A full leadership programme in one block.", "ov", "Each day builds on the last."),
        ("Weeks", "to months", "purple", "Multi-session", "Ongoing development and leadership programmes.", "ovb", "Reinforced between real work."),
        ("Your", "pathway", "cyan", "Custom pathway", "Unique organisational needs and strategic priorities.", "ovb", "Courses built around your goals.")]
DEL = [("o", "Onsite"), ("v", "Virtual"), ("b", "Blended")]
# Tweaks 3 (user, 2026-12-15): the clock sits inline after the duration, 30px (26 at 767, 22 at 420), an outline in the
# card accent (currentColor = var(--c)), decorative; the one outline icon left after the Tweaks 2 library set.
FMT_CLOCK = ('<svg class="ml-fmt__ic" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" role="presentation" focusable="false">' + P["clock"] + "</svg>")
def fmt(fig, unit, t, nm, bf, dl, kb_):
    bar = "".join(f'<i class="{"on" if k in dl else "off"}"></i>' for k, _ in DEL)
    lg = "".join(f'<li class="on c{n + 1}"><i></i>{w}</li>' for n, (k, w) in enumerate(DEL) if k in dl)
    return (f'<li class="ml-card ml-fmt{tc(t)}"><span class="ml-fmt__top"><span class="ml-fig{" ml-fig--w" if len(fig) > 2 else ""}"><b>{fig}</b>{unit}{FMT_CLOCK}</span></span>'
            f'<h3>{nm}</h3><p>{bf}</p><span class="ml-fbar">{bar}</span><ul class="ml-flg">{lg}</ul><p class="ml-fmt__k">{LI("star", 16, g2=VARS["maroon"])}<span>{kb_}</span></p></li>')
sec("formats", head("Match the format to the outcome", "Programme formats & duration",
        "Choose a format that fits your goals, timeline and team availability, from half-day intensives to five-day deep dives.",
        side=f'<p class="ml-sidefact">{LI("clock", 20)}<span>Half a day to five days</span></p>')
    + '<ul class="ml-g3 ml-fmts">' + "".join(fmt(*f) for f in fmts) + "</ul>"
    + band("cal", "Help me choose the right format", "Tell us about your goals, audience and timeline, and we’ll recommend the format that fits.", "Get a Recommendation", CONTACT),
    "ml-section ml-band-grey")

# ================================================================ §14 STANDARD VS CUSTOMISED (mock-up 5-s01–s04) + a plain row (U39)
std = ["Proven leadership frameworks and models", "A structured learning journey", "Interactive, practical activities", "Quality course materials and tools", "A focus on workplace application"]
cus = ["Case studies and examples from your industry", "Role plays based on your real situations", "Your terminology, policies and values",
       "Focus areas aligned to your strategic goals", f"Session length, format and location in {COUNTRY}"]
ways = [("filter", "maroon", "Contextualise", "Your business context and challenges"), ("user", "blue", "Personalise", "Your people, roles and seniority"),
        ("pin", "green", "Localise", f"{COUNTRY}’s workplaces and culture"), ("target", "amber", "Align", "Your strategy and current initiatives"),
        ("bars", "purple", "Measure", "The outcomes and measures you choose")]
def stdbox(title, icon, t, items):
    return (f'<div class="ml-card ml-std{tc(t)}"><p class="ml-std__h">{tile(icon, t, 24)}<b>{title}</b></p><ul>'
            + "".join(f'<li>{I("checkc", 20)}<span>{x}</span></li>' for x in items) + "</ul></div>")
sec("custom", head("Programme design", "Standard or customised training?",
        "Proven frameworks stay the same; the examples, activities and focus change to fit your organisation.", center=True)
    + f'<div class="ml-g2 ml-stds">{stdbox("What stays standard", "book", "blue", std)}{stdbox("What we customise", "sliders", "maroon", cus)}</div>'
    + '<ul class="ml-ways">' + "".join(f'<li class="t-{t}">{I(i, 26)}<b>{a}</b><span>{b}</span></li>' for i, t, a, b in ways) + "</ul>"
    + band("sliders", "Need a programme built around your organisation?", f"See how we customise corporate training for teams across {COUNTRY}.", "Discuss Customised Training", CUSTOM))

# ================================================================ §15 FACILITATORS (mock-up 5-s05–s07: 3 × 2 cards) + the band
crit = [("cap", "maroon", "Subject expertise", "Deep knowledge of leadership models and practice."),
        ("briefcase", "blue", "Leadership experience", "Real experience of leading teams and organisations."),
        ("users", "green", "Audience fit", "Matched to your participants’ level and function."),
        ("building", "amber", "Industry relevance", "Experience in your sector or similar environments."),
        ("presentation", "purple", "Delivery capability", "Engaging facilitation, onsite or live online."),
        ("listcheck", "cyan", "Programme requirements", "Matched to your goals, format and customisation needs.")]
sec("facilitators", head("Expert facilitators", "The right expertise for the requirement",
        "We match each programme with a facilitator who has the right subject knowledge, leadership experience and industry background.")
    + '<ul class="ml-g3 ml-facs">' + "".join(f'<li class="ml-card ml-fac{tc(t)}">{tile(i, t)}<span><h3>{a}</h3><p>{b}</p></span></li>' for i, t, a, b in crit) + "</ul>"
    + band("badge", "Matched to your organisational goals", "We match facilitators to your objectives, audience and context for a relevant, engaging programme.", "Find the Right Facilitator", CONTACT),
    "ml-section ml-band-grey")

# ================================================================ §16 TESTIMONIALS (mock-up 5-s08–s09: navy band, 3 white quote cards; no statistics)
# Tweaks 1 (user, 2026-12-15: "the testimonials we already use on our other Knowles pages"): the 3 knowlesti.sg reviews the
# Portugal and Mauritius leadership mother pages quote, word for word; each organisation's logo from this site's Media
# Library (natural width >= 2.5x shown); no course line (content-rules.md -> Testimonial card format)
revs = [("Singapore Institute of Management", "2023/05/Singapore-Institute-of-Management-Group-Limited-200x96-1.png", 200, 96,
         "Good if can also tailor to the level of participants in the workshop (similar to how it was conducted today). The trainer is very flexible!"),
        ("Global PSA", "2023/05/Global-PSA-Singapore.png", 168, 81,
         "It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills."),
        ("FrieslandCampina Development Centre AMEA Pte Ltd", "2023/05/Friesland.png", 200, 132,
         "I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.")]
sec("testimonials", head("Client feedback", "What participants say", None,
        side=ext(REVIEWS, f'Read All Reviews {LI("upright", 16, d="#1A2352")}', "ml-link ml-link--light"))
    + '<ul class="ml-g3 ml-revs">' + "".join(f'<li class="ml-rev"><span class="ml-rev__q">{I("quote", 26, 0)}</span><blockquote>“{q}”</blockquote>'
                                           f'<p class="ml-rev__by"><span class="ml-rev__logo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span><b>{nm}</b></p></li>'
                                           for nm, f, w, h, q in revs) + "</ul>", "ml-section ml-navy")

# ================================================================ §17 TRAINING IN PRACTICE (mock-up 6-s01–s03: tinted-head cards, a 4-row table; example programmes, no results)
prac = [("hotel", "maroon", "Hospitality", "From supervisor to people leader",
         "Newly promoted shift supervisors manage tasks well but avoid giving feedback.", "Front-office and service supervisors in their first leadership role.",
         "Transitioning to Leadership, then Leadership Communication.", "Designed so each supervisor holds a structured feedback conversation with the team."),
        ("truck", "blue", "Logistics", "Leading teams through a new system",
         "A new operating system is in place, but teams keep working the old way.", "Warehouse and dispatch team leaders.",
         "Change Management and Leadership with Delegation and Empowerment.", "Designed so team leaders brief, delegate and follow up on the new process each shift."),
        ("bank", "green", "Banking & finance", "Building a coaching culture in branches",
         "Branch managers give broad advice instead of coaching their staff.", "Branch and team managers.",
         "Coaching and Mentoring Skills with Performance Management.", "Designed so managers hold short coaching conversations after customer interactions.")]
for c in ["Transitioning to Leadership", "Leadership Communication", "Change Management and Leadership", "Delegation and Empowerment",
          "Coaching and Mentoring Skills", "Performance Management"]:
    assert c in COURSES, c   # the courses the example programmes name
def case(i, t, sector, title, *vals):
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in zip(["Challenge", "Audience", "Solution", "Application"], vals))
    return (f'<li class="ml-card ml-case{tc(t)}"><span class="ml-case__h t-{t}">{I(i, 24, t=t)}<b>{sector}</b></span>'
            f'<h3>{title}</h3><dl>{dl}</dl></li>')
sec("practice", head("Illustrative examples", "Training in practice",
        "Example programmes showing how leadership training is shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")
    + '<ul class="ml-g3 ml-cases">' + "".join(case(*p) for p in prac) + "</ul>")

# ================================================================ §18 INSIGHTS (mock-up 6-s04–s06: head and photo left, 5 stacked cards right; no links)
ins = [("Promotion is not preparation", "Moving into a leadership role takes new skills, not just more experience."),
       ("Pathways beat one-off courses", "A planned sequence of courses builds deeper, longer-lasting capability."),
       ("Managers learn through practice", "Skills stick when people rehearse them on real situations from their own work."),
       ("Levels need different depth", "Emerging, mid-level and senior leaders each need a different focus."),
       ("Context changes application", f"Leadership principles hold, but how they apply depends on {COUNTRY}’s workplaces and teams.")]
sec("insights", f'''<div class="ml-ins"><div class="ml-ins__l">{head("Leadership insights", "Ideas that shape our programmes")}
<div class="ml-ins__ph" data-img="IMG-10">{pic("IMG-10")}</div></div>
<ul class="ml-ins__r">{"".join(f'<li class="ml-card t-{ROT[k]}"><span class="ml-ins__n">{k + 1:02d}</span><span><h3>{a}</h3><p>{b}</p></span></li>' for k, (a, b) in enumerate(ins))}</ul></div>''',
    "ml-section ml-band-grey")

# ================================================================ §19 RELATED TOPICS → the corporate hub's tabs (Avada tabs, read 2026-12-15); no brochure band
TABS = {"Communication Skills": "8cc442b847d03d94cc4", "Mentoring and Coaching": "e55f517720f36856911",
        "Conflict Resolution and Mediation": "973aa04b98330fb13e3", "Teamwork and Collaboration": "2a50de5ad2da7f3d9cf",
        "Problem Solving & Decision Making": "00648c0cedb1c9c94d5", "Personal Development": "f932085f08a537d2624"}
rel = [("msgs", "maroon", "Communication Skills"), ("sprout", "blue", "Mentoring and Coaching"), ("handshake", "green", "Conflict Resolution and Mediation"),
       ("users", "amber", "Teamwork and Collaboration"), ("bulb", "purple", "Problem Solving & Decision Making"), ("user", "cyan", "Personal Development")]
# Tweaks 1 (user, 2026-12-15): a slim abstract SVG banner on each card, in the card's pastel with a maroon / gold accent;
# one pattern per card (waves · rings · meeting lines on a grid · overlapping circles · stripes and a diamond · rising
# steps), the same flat style; the CSS colours them (k0 ground · k1/k2 deeper tints · kl tint lines · kg gold · km maroon)
def _dots(x0, y0, nx, ny, step, r=2):
    return "".join(f'<circle class="k2" cx="{x0 + i * step}" cy="{y0 + j * step}" r="{r}"/>' for i in range(nx) for j in range(ny))
REL_ART = [
    '<path class="k1" d="M0 50C60 28 120 70 200 46S330 24 400 42V84H0z"/><path class="k2" d="M0 66C70 50 140 82 220 62S340 46 400 58V84H0z"/>'
    '<path class="kg" d="M0 38C70 18 130 56 210 34S330 14 400 28"/><circle class="km" cx="318" cy="22" r="4.5"/><circle class="k2" cx="342" cy="31" r="3"/>',
    '<g class="kl"><circle cx="360" cy="98" r="34"/><circle cx="360" cy="98" r="58"/><circle cx="360" cy="98" r="82"/><circle cx="360" cy="98" r="106"/></g>'
    '<circle class="k1" cx="360" cy="98" r="34"/><path class="kg" d="M254 98A106 106 0 0 1 300 11"/>' + _dots(28, 20, 6, 3, 16) + '<circle class="km" cx="300" cy="11" r="4.5"/>',
    '<g class="kl kl--faint">' + "".join(f'<path d="M{x} 0V84"/>' for x in range(20, 400, 28)) + '<path d="M0 28H400M0 56H400"/></g>'
    '<path class="kw" d="M0 18C110 18 150 42 200 42M0 66C110 66 150 42 200 42"/><path class="kw kw--2" d="M200 42H400"/>'
    '<circle class="k0 kring" cx="200" cy="42" r="10"/><circle class="km" cx="200" cy="42" r="4.5"/>',
    '<circle class="k1" cx="292" cy="44" r="30"/><circle class="k2 kop" cx="326" cy="34" r="30"/><circle class="k1 kop" cx="320" cy="66" r="24"/>'
    '<circle class="kg" cx="270" cy="22" r="7"/>' + _dots(24, 18, 9, 3, 18, 2.2) + '<circle class="km" cx="352" cy="58" r="4.5"/>',
    '<g class="kl">' + "".join(f'<path d="M{x} 84L{x + 60} 0"/>' for x in range(-40, 200, 18)) + '</g>'
    '<rect class="k2" x="292" y="18" width="48" height="48" rx="8" transform="rotate(45 316 42)"/><rect class="k0 kring" x="304" y="30" width="24" height="24" rx="5" transform="rotate(45 316 42)"/>'
    '<path class="kg kdash" d="M210 70C240 70 250 20 280 20"/><circle class="km" cx="372" cy="22" r="4.5"/>',
    '<path class="k1" d="M0 84V68H70V56H140V44H210V32H280V20H400V84z"/><path class="k2" d="M0 84V76H90V66H180V56H270V46H400V84z"/>'
    '<circle class="k0 kring" cx="346" cy="22" r="13"/><path class="kg" d="M20 60C110 58 220 40 330 24"/><circle class="km" cx="330" cy="24" r="4.5"/>',
]
def rel_art(k):
    return (f'<span class="ml-rel__art" aria-hidden="true"><svg viewBox="0 0 400 84" preserveAspectRatio="xMidYMid slice" focusable="false">'
            f'<rect class="k0" width="400" height="84"/><g class="mv">{REL_ART[k]}</g></svg></span>')
sec("related", head("Related topics", f"Explore more training in {COUNTRY}",
        "Leadership rarely works alone. Build the skills around it with our other corporate training categories.")
    + '<ul class="ml-g3 ml-rels">' + "".join("<li>" + ext(f"{HUB.rstrip('/')}/#tab-{TABS[a]}", f'{rel_art(k)}<span class="ml-rel__row">{tile(i, t)}<b>{a.replace("&", "&amp;")}</b><span class="ml-rel__go">{LI("arrow", 18)}</span></span>', f"ml-card ml-rel t-{t}") + "</li>"
                                           for k, (i, t, a) in enumerate(rel)) + "</ul>")

# ================================================================ §20 FAQ: exactly 10, two columns of five, the mock-up's 4 group heads (7-s01–s04)
GROUPS = [("book", "maroon", "Definition", [
    ("What is leadership training?", "Leadership training helps people who lead others build the skills to do it well: setting priorities, delegating, communicating, coaching and making decisions. Our courses are practical, with exercises based on real workplace situations."),
    ("Who is leadership training for?", "Anyone who leads people or work: emerging leaders and new supervisors, experienced managers and team leaders, and senior leaders. Courses are marked Foundation, Intermediate or Advanced, so each group gets the right depth."),
    ("What does a leadership course cover?", "Each course focuses on one area, such as team leadership, coaching, communication, strategy or change. Participants learn the ideas, tools and models, then practise them in exercises, discussions and role plays.")]),
    ("filter", "blue", "Selection", [
    ("Which course suits a first-time manager?", "Start with Transitioning to Leadership or Leadership Skills for New Managers. Both help people move from doing the work to leading the team that does it."),
    ("Can you help us shortlist courses for our goals?", "Yes. Tell us about your team, your goals and the challenges you see, and we will recommend the courses and the format that fit. We reply within 1 working day.")]),
    ("scale", "green", "Comparison", [
    ("Leadership or management training: what’s the difference?", "Leadership training focuses on direction, influence and developing people; management training is more about planning, organising and day-to-day delivery. Most managers need both."),
    ("When should we customise the content?", "When you want the examples, role plays and focus areas to match your industry, your organisation’s goals or a current initiative. Every course can be customised."),
    ("Onsite or live online: what changes?", "Both are live and interactive. Onsite training suits teams who can meet in one place; live online training suits teams spread across locations, with breakout exercises and practice. Blended programmes combine the two.")]),
    ("cal", "amber", "Commercial & logistics", [
    (f"Where do you deliver leadership training in {COUNTRY}?", f"Onsite at your premises or a venue of your choice across {COUNTRY}, including {', '.join(CITIES4[:-1])} and {CITIES4[-1]}, or live online wherever your teams work."),
    ("How long are the courses, and how do we get a quotation?", "Courses run from half a day to five days, and longer programmes can run over several weeks. Send us your requirements through our Contact page and we will reply with a tailored proposal within 1 working day.")])]
assert sum(len(g[3]) for g in GROUPS) == 10
n_ = 0
def fgroup(i, t, name, qs):
    global n_
    out = f'<div class="ml-fg t-{t}"><p class="ml-fg__h">{I(i, 22, t=t)}<b>{name}</b></p>'
    for q, a in qs:
        n_ += 1
        out += (f'<details class="ml-faq" name="ml-faq"><summary><span class="ml-faq__n">{n_:02d}</span><span class="ml-faq__q">{q}</span>'
                f'<span class="ml-pm" aria-hidden="true"></span></summary><div class="ml-faq__a"><p>{a}</p></div></details>')
    return out + "</div>"
cols = [GROUPS[0], GROUPS[1]], [GROUPS[2], GROUPS[3]]
sec("faq", head("Frequently asked questions", f"Common questions about leadership training in {COUNTRY}")
    + '<div class="ml-faqs">' + "".join('<div class="ml-faqcol">' + "".join(fgroup(*g) for g in col) + "</div>" for col in cols) + "</div>"
    + band("msg", "Still have a question?", "Our team will help you choose the right course and format for your leaders.", "Ask Us Anything", CONTACT),
    "ml-section ml-band-grey")

# ================================================================ §21 CTA (mock-up 7-s05–s07: maroon band, BG-01 faint under it + the pattern; centred)
pts = [("library", f"{N} leadership courses"), ("target", "Practical and relevant"), ("badge", "Experienced facilitators")]
svc = [("zap", "Fast response"), ("sliders", "Tailored recommendations"), ("devices", "Flexible delivery"), ("headset", "End-to-end support")]
H.append(f'''<section id="ml-cta" class="ml-cta"><div class="ml-cta__bg" data-img="BG-01">{pic("BG-01", "ml-cta__img")}</div>
<div class="ml-wrap ml-cta__in"><p class="ml-eye ml-eye--c">Leadership development in {COUNTRY}</p>
<h2 class="ml-h2">Build better leaders across your organisation</h2>
<p class="ml-cta__p">Tell us what your managers need to do better, and we’ll recommend the courses, format and duration that fit your team.</p>
<ul class="ml-cta__pts">{"".join(f"<li>{I(i, 20, d=VARS['maroon'], g2='#fff')}{x}</li>" for i, x in pts)}</ul>
<div class="ml-btns ml-btns--c">{ext(HUB, "Explore Corporate Training", "ml-btn ml-btn--white")}{ext(CONTACT, "Get a Recommendation", "ml-btn ml-btn--wline")}</div>
<ul class="ml-cta__svc">{"".join(f"<li>{I(i, 20, d=VARS['maroon'], g2='#F2D49A')}{x}</li>" for i, x in svc)}</ul></div></section>''')

# ================================================================ §22 FOOTER: the site-wide KTI global footer in the page (Avada; user, Q8), the theme's hidden
CC = HUB.rstrip("/") + "/"
# the home page's footer details (user, 2026-12-15, Tweaks 6: "use the footer details instead in the home page"): its
# 8 categories with their own pages, + Download Course Brochure, + the phone line, + its © bar links (below)
CATS = [(c, f"{SITE}/{s}-training-courses-in-qatar/") for c, s in [
        ("Leadership Training", "leadership"), ("Management Training", "management"),
        ("Corporate Communication", "corporate-communication"), ("Sales Training", "sales"),
        ("Negotiation Skills", "negotiation-skills"), ("Customer Service", "customer-service"),
        ("Soft Skills", "soft-skills"), ("HR Management", "human-resource-management")]]
_FT = ks.site_footer(X, S, CATS, spelling="UK")
# the footer's line icons → the library set too (this page only, user 2026-12-15: "all icons"); LinkedIn / Facebook stay brand marks
_FI = kb.icons(ks.FOOT_ICONS, ks.FOOT_FILLED)
for _n, _lib in {"mail": "envelope", "globe": "globe", "pin": "map-pin", "clock": "clock", "arrow": "arrow"}.items():
    assert _FI(_n) in _FT, f"footer icon {_n} not found"
    _FT = _FT.replace(_FI(_n), LI(_lib, 18))
for _a, _b in [(">Contact Us</a></li></ul>", f">Contact Us</a></li><li>{ext(SITE + '/download-2021-brochure/', 'Download Course Brochure')}</li></ul>"),
               ("<h3>Contact Us</h3><ul>", f'<h3>Contact Us</h3><ul><li>{LI("smartphone", 18)}<a href="tel:+6567146663">+65 6714 6663</a></li>')]:
    assert _FT.count(_a) == 1, _a
    _FT = _FT.replace(_a, _b)
_FT, _n = re.subn(r'<div class="ml-fbar">.*?</div>', '<div class="ml-fbar">' + "".join([
    f"<span>Copyright © {ks.YEARS}</span>", ext(SITE + "/", "Knowles Training Institute Qatar"), "<span>All Rights Reserved</span>",
    ext("https://knowlesti.sg/privacy-policy/", "Privacy Policy"), ext("https://knowlesti.sg/terms-conditions/", "Terms and Conditions"),
    ext("https://knowlesti.sg/cookies/", "Cookies")]) + "</div>", _FT)
assert _n == 1
H.append(_FT)

ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
assert re.findall(r'<section id="ml-([a-z]+)"', "".join(H)) == ORDER, "the checklist's order (section-map.md)"

# ================================================================ CSS
PAT = ("<svg xmlns='http://www.w3.org/2000/svg' width='88' height='88' viewBox='0 0 88 88'><g fill='none' stroke='{c}' stroke-width='1.1'>"
       "<rect x='24' y='24' width='40' height='40'/><rect x='24' y='24' width='40' height='40' transform='rotate(45 44 44)'/>"
       "<path d='M0 44h10M78 44h10M44 0v10M44 78v10M0 0l10 10M88 0L78 10M0 88l10-10M88 88L78 78'/></g></svg>")
def pat(c):
    return "url(\"data:image/svg+xml," + quote(PAT.format(c=c), safe="/:=' ") + "\")"

NG = r"""
body:has(.ml-page) #main{padding:0!important}
.ml-page{--n:#141B3F;--pad:48px;--r:14px;--sh:0 1px 2px rgba(20,27,63,.05),0 8px 24px rgba(20,27,63,.06);--ease:cubic-bezier(.2,.7,.2,1);color:var(--ink);font-size:16px;line-height:1.6}
.ml-page .t-maroon{--c:var(--maroon);--ct:var(--tMaroon)}.ml-page .t-blue{--c:var(--blue);--ct:var(--tBlue)}.ml-page .t-green{--c:var(--green);--ct:var(--tGreen)}
.ml-page .t-amber{--c:var(--amber);--ct:var(--tAmber)}.ml-page .t-purple{--c:var(--purple);--ct:var(--tPurple)}.ml-page .t-cyan{--c:var(--cyan);--ct:var(--tCyan)}
.ml-page .ml-wrap{max-width:1304px;padding:0 32px}
.ml-page .ml-section{padding:var(--pad) 0;background:#fff}
.ml-page .ml-band-grey{background:var(--band)}
.ml-page h1,.ml-page h2,.ml-page h3{font-family:var(--hf)!important;color:var(--n);letter-spacing:-.01em;text-wrap:balance}
.ml-page p{text-wrap:pretty}
.ml-page h3{font-size:18px;font-weight:700;line-height:1.3}
.ml-page a{transition:color .2s var(--ease)}
.ml-page a:focus-visible,.ml-page button:focus-visible,.ml-page summary:focus-visible{outline:2px solid var(--maroon);outline-offset:2px;border-radius:6px}
/* heads: the gold line, the maroon eyebrow, the navy H2, the grey intro */
.ml-page .ml-head{max-width:820px}
.ml-page .ml-head--c{margin:0 auto;text-align:center}
.ml-page .ml-eye{display:flex;align-items:center;gap:12px;margin:0 0 12px;font-size:13px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--maroon)}
.ml-page .ml-eye::before{content:"";flex:none;width:24px;height:2px;background:var(--gold)}
.ml-page .ml-head--c .ml-eye,.ml-page .ml-eye--c{justify-content:center}
.ml-page .ml-head--c .ml-eye::after,.ml-page .ml-eye--c::after{content:"";flex:none;width:24px;height:2px;background:var(--gold)}
.ml-page .ml-h2{margin:0;font-size:clamp(28px,3.4cqi,44px)!important;font-weight:800;line-height:1.12;letter-spacing:-.03em}
.ml-page .ml-lead{margin:14px 0 0;font-size:17px;line-height:1.6;color:var(--mut);max-width:65ch}
.ml-page .ml-head--c .ml-lead{margin-left:auto;margin-right:auto}
.ml-page .ml-headrow{display:flex;align-items:flex-end;justify-content:space-between;gap:16px 32px;flex-wrap:wrap}
.ml-page .ml-headside{flex:none;padding-bottom:6px}
.ml-page .ml-sidefact{display:flex;align-items:center;gap:10px;margin:0;font-size:15px;font-weight:600;color:var(--mut)}
.ml-page .ml-sidefact svg{color:var(--maroon)}
/* Tweaks 2: the catalogue head: the count sits on the H2's last line, right, flush with the list; under the intro on phones */
.ml-page .ml-head--side{max-width:none;display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-areas:"eye eye" "h2 side" "lead lead";column-gap:32px;align-items:last baseline}
.ml-page .ml-head--side .ml-eye{grid-area:eye}
.ml-page .ml-head--side .ml-h2{grid-area:h2}
.ml-page .ml-head--side .ml-sidefact{grid-area:side;display:block;white-space:nowrap}
.ml-page .ml-head--side .ml-sidefact svg{display:inline-block;vertical-align:-4px;margin-right:10px}
.ml-page .ml-head--side .ml-lead{grid-area:lead}
.ml-page .ml-li{flex:none}
.ml-page .ml-link{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:15.5px;color:var(--maroon)!important}
.ml-page .ml-link svg{transition:transform .2s var(--ease)}
.ml-page .ml-link:hover svg{transform:translateX(3px)}
/* grids and cards */
.ml-page .ml-g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:32px}
.ml-page .ml-g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.ml-page .ml-card{position:relative;padding:0;background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:var(--sh);transition:transform .22s var(--ease),box-shadow .22s var(--ease)}
.ml-page .ml-card:hover{transform:translateY(-3px);box-shadow:0 1px 2px rgba(20,27,63,.05),0 16px 30px -12px color-mix(in srgb,var(--c,#141B3F) 35%,transparent)}
.ml-page a.ml-card{display:flex;flex-direction:column;color:inherit}
.ml-page a.ml-card:active{transform:translateY(-2px)}
.ml-page .ml-ic{flex:none;display:inline-grid;place-items:center;width:44px;height:44px;border-radius:12px;background:var(--ct);color:var(--c)}
.ml-page .ml-ic--solid{background:color-mix(in srgb,var(--c) 70%,#141B3F);color:#fff}
.ml-page .ml-tag{display:inline-flex;align-items:center;padding:4px 10px;border-radius:99px;background:var(--ct);color:var(--c);font-size:12.5px;font-weight:700;letter-spacing:.02em}
.ml-page .ml-lv{display:inline-flex;align-items:center;gap:5px;padding:3px 9px;border-radius:99px;background:var(--ct);color:color-mix(in srgb,var(--c) 85%,#000);font-size:12.5px;font-weight:700;white-space:nowrap}
.ml-page .ml-go{display:inline-flex;align-items:center;gap:8px;margin-top:auto;padding-top:14px;font-weight:700;font-size:15px;color:var(--maroon)}
.ml-page .ml-go svg{transition:transform .2s var(--ease)}
.ml-page a:hover .ml-go svg{transform:translateX(3px)}
/* buttons (C7): 48px, one filled style; the outline quieter */
.ml-page .ml-btns{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
.ml-page .ml-btns--c{justify-content:center}
.ml-page .ml-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:0 24px;border-radius:8px;background:var(--maroon);border:1.5px solid var(--maroon);color:#fff!important;font-family:var(--bf);font-size:15.5px;font-weight:700;white-space:nowrap;box-shadow:0 10px 22px -14px rgba(122,23,55,.9);transition:background-color .2s var(--ease),border-color .2s var(--ease),color .2s var(--ease),transform .2s var(--ease)}
.ml-page .ml-btn:hover{background:var(--maroon2);border-color:var(--maroon2);transform:translateY(-1px)}
.ml-page .ml-btn:active{transform:translateY(1px)}
.ml-page .ml-btn--line{background:#fff;color:var(--maroon)!important;box-shadow:none}
.ml-page .ml-btn--line:hover{background:var(--tMaroon);border-color:var(--maroon)}
.ml-page .ml-btn--white,.ml-page .ml-btn--light{background:#fff;border-color:#fff;color:var(--maroon)!important;box-shadow:none}
.ml-page .ml-btn--white:hover,.ml-page .ml-btn--light:hover{background:#F8E8EE;border-color:#F8E8EE}
.ml-page .ml-btn--wline{background:transparent;border-color:rgba(255,255,255,.85);color:#fff!important;box-shadow:none}
.ml-page .ml-btn--wline:hover{background:rgba(255,255,255,.12);border-color:#fff}
.ml-page .ml-navy .ml-btn:focus-visible,.ml-page .ml-cta a:focus-visible,.ml-page .ml-navy a:focus-visible{outline-color:#fff}
/* card band (D8, U38) and the plain row (U39) */
.ml-page .ml-band{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:16px 22px;margin-top:32px;padding:22px 26px;border-radius:16px;background:var(--tMaroon);border:1px solid color-mix(in srgb,var(--maroon) 18%,#fff)}
.ml-page .ml-band__ic{display:grid;place-items:center;width:52px;height:52px;border-radius:14px;background:var(--maroon);color:#fff}
.ml-page .ml-band__t b{display:block;font-family:var(--hf);font-size:19px;font-weight:800;color:var(--n);letter-spacing:-.01em}
.ml-page .ml-band__t span{display:block;margin-top:2px;font-size:15px;color:var(--ink)}
.ml-page .ml-band--dark{background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.16)}
.ml-page .ml-band--dark .ml-band__ic{background:var(--gold);color:#141B3F}
.ml-page .ml-band--dark .ml-band__t b{color:#fff}
.ml-page .ml-band--dark .ml-band__t span{color:#D5D8E6}
.ml-page .ml-row{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:14px 24px;margin-top:32px;text-align:center}
.ml-page .ml-row p{margin:0;font-size:16px;color:var(--ink);max-width:60ch}
.ml-page .ml-row b{color:var(--n)}
/* the navy bands (§9 skills, §16 testimonials): an 8-point-star line pattern on the right half, behind the content (U24) */
.ml-page .ml-navy{position:relative;background:linear-gradient(120deg,#141B3F 0,#1A2352 55%,#1E295B 100%);color:#D5D8E6;overflow:hidden;isolation:isolate}
.ml-page .ml-navy::before,.ml-page .ml-cta::before{content:"";position:absolute;top:0;right:0;bottom:0;width:55%;z-index:-1;background-image:@@PATW@@;background-size:88px 88px;opacity:.09;-webkit-mask-image:linear-gradient(90deg,transparent,#000 45%);mask-image:linear-gradient(90deg,transparent,#000 45%);pointer-events:none}
.ml-page .ml-navy .ml-h2,.ml-page .ml-navy h3{color:#fff}
.ml-page .ml-navy .ml-eye{color:#E6C27A}
.ml-page .ml-navy .ml-lead{color:#C9CDE0}
.ml-page .ml-link--light{color:#fff!important}
/* §1 hero */
.ml-page .ml-hero{position:relative;overflow:hidden;isolation:isolate;padding:40px 0 32px;background:linear-gradient(180deg,#FFFDFB 0,#FBF7F5 100%)}
.ml-page .ml-hero::before{content:"";position:absolute;left:0;top:0;width:60%;height:75%;z-index:-1;background-image:@@PATN@@;background-size:88px 88px;opacity:.05;-webkit-mask-image:radial-gradient(70% 80% at 0 0,#000,transparent);mask-image:radial-gradient(70% 80% at 0 0,#000,transparent)}
.ml-page .ml-hero__in{position:relative;z-index:1}
.ml-page .ml-hero__copy{max-width:min(640px,calc(52cqi - max(32px,(100cqi - 1240px)/2) - 40px));padding-top:16px}
.ml-page .ml-hero__eye{display:flex;align-items:center;gap:12px;margin:0 0 18px;font-size:13px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--maroon)}
.ml-page .ml-hero__eye svg{flex:none}
.ml-page .ml-hero h1{margin:0;font-size:clamp(36px,4.5cqi,64px)!important;font-weight:800;line-height:1.05;letter-spacing:-.035em;color:var(--n)}
.ml-page .ml-hero h1 .ml-l{display:block}
.ml-page .ml-hero h1 em{font-style:normal;color:var(--maroon)}
.ml-page .ml-hero__sub{margin:18px 0 0;font-family:var(--hf);font-size:clamp(18px,1.7cqi,22px);font-weight:800;letter-spacing:-.02em;color:var(--n)}
.ml-page .ml-hero__p{margin:10px 0 0;font-size:17px;line-height:1.6;color:var(--ink);max-width:58ch}
.ml-page .ml-hero__ph{position:absolute;top:0;right:0;bottom:0;width:48cqi;z-index:0}
.ml-page .ml-arch{position:absolute;inset:0 0 0 18px;border-top-left-radius:min(260px,21cqi) min(300px,40%);background:var(--maroon);padding-left:16px}
.ml-page .ml-arch::before{content:"";position:absolute;top:-1px;bottom:0;left:-18px;width:60%;border:2px solid var(--gold);border-right:0;border-bottom:0;border-top-left-radius:inherit;pointer-events:none}
.ml-page .ml-arch picture,.ml-page .ml-arch img{display:block;width:100%;height:100%}
.ml-page .ml-arch img{object-fit:cover;border-top-left-radius:min(244px,20cqi) min(290px,39%);border-bottom-left-radius:0}
.ml-page .ml-hfacts{position:relative;z-index:2;display:grid;grid-template-columns:repeat(4,auto);justify-content:space-between;margin-top:36px;padding:20px 28px;border:1px solid var(--line);border-radius:16px;background:#fff;box-shadow:0 18px 40px -26px rgba(20,27,63,.35)}
.ml-page .ml-hfacts li{display:flex;align-items:flex-start;gap:14px;padding:0 24px;border-left:1px solid var(--line)}
.ml-page .ml-hfacts li:first-child{border-left:0;padding-left:0}
.ml-page .ml-hfacts li:last-child{padding-right:0}
.ml-page .ml-hfacts .ml-ic{width:52px;height:52px}
.ml-page .ml-hfacts b{display:block;margin-top:2px;font-family:var(--hf);font-size:20px;font-weight:800;letter-spacing:-.02em;color:var(--n);white-space:nowrap}
.ml-page .ml-hfacts small{display:block;font-size:14.5px;color:var(--mut);white-space:nowrap}
/* §2 what */
.ml-page .ml-what{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,1fr);gap:40px;align-items:start}
.ml-page .ml-what__copy .ml-head{margin-bottom:18px}
.ml-page .ml-what__copy>p{margin:0 0 12px;font-size:17px;line-height:1.65;color:var(--ink);max-width:62ch}
.ml-page .ml-caps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.ml-page .ml-cap{padding:22px}
.ml-page .ml-cap h3{margin:16px 0 0;font-size:19px;font-weight:800}
.ml-page .ml-cap p{margin:6px 0 0;font-size:15px;line-height:1.5;color:var(--mut)}
/* the facts panel: tinted, a maroon-to-gold top line, each fact a mini-card with its icon in a pastel chip (Tweaks 1, 2026-12-15) */
.ml-page .ml-facts{position:relative;overflow:hidden;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:32px;padding:24px;border:1px solid color-mix(in srgb,var(--maroon) 12%,var(--line));border-radius:18px;background:linear-gradient(160deg,#FFFFFF 0,#F8F6F9 50%,#F5EEF2 100%);box-shadow:0 1px 2px rgba(20,27,63,.04),0 20px 44px -28px rgba(20,27,63,.28)}
.ml-page .ml-facts::before{content:"";position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,var(--maroon) 0,var(--maroon) 55%,var(--gold) 100%)}
.ml-page .ml-facts li{display:flex;gap:12px;align-items:flex-start;padding:18px;border:1px solid rgba(230,230,236,.9);border-radius:14px;background:rgba(255,255,255,.82);transition:transform .22s var(--ease),background-color .22s var(--ease),border-color .22s var(--ease),box-shadow .22s var(--ease)}
.ml-page .ml-facts li:hover{transform:translateY(-3px);background:color-mix(in srgb,var(--ct) 45%,#fff);border-color:color-mix(in srgb,var(--c) 28%,#fff);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--c) 45%,transparent)}
.ml-page .ml-fi{flex:none;display:grid;place-items:center;width:46px;height:46px;border-radius:14px;background:var(--ct);color:var(--c);transition:background-color .22s var(--ease),color .22s var(--ease)}
.ml-page .ml-facts li:hover .ml-fi{background:var(--c);color:#fff}
.ml-page .ml-facts b{display:block;font-size:16px;color:var(--n)}
.ml-page .ml-facts li>span:last-child{font-size:15px;line-height:1.5;color:var(--ink)}
.ml-page .ml-more{margin:28px 0 0;text-align:center}
.ml-page .ml-more a{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:16px;color:var(--maroon)!important}
.ml-page .ml-more a:hover{text-decoration:underline;text-underline-offset:4px}
/* §3 problems: rows shared across a row of cards (U14) */
.ml-page .ml-probs{row-gap:0}
.ml-page .ml-prob{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;margin-bottom:20px;overflow:hidden}
.ml-page .ml-prob__top{display:flex;align-items:center;gap:12px;padding:22px 22px 0}
.ml-page .ml-prob h3{margin:0;padding:16px 22px 0;font-size:18px;font-weight:800;line-height:1.35}
.ml-page .ml-prob>p{margin:0;padding:8px 22px 18px;font-size:15px;line-height:1.5;color:var(--mut)}
.ml-page .ml-prob__rec{display:flex;flex-direction:column;justify-content:center;align-items:flex-start;padding:14px 22px 16px;border-top:1px solid var(--line);background:color-mix(in srgb,var(--ct) 45%,#fff)}
.ml-page .ml-prob__rec small{display:block;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
.ml-page .ml-prob__rec .ml-link{margin-top:2px;font-size:15px}
/* §4 featured: an SVG icon header (Q5), the area pill, title, line, meta, View Course */
.ml-page .ml-fcs{row-gap:0}
.ml-page .ml-fcs>li{display:flex;margin-bottom:20px}
.ml-page a.ml-fc{flex:1;display:flex;flex-direction:column;overflow:hidden}
.ml-page .ml-fc__b{flex:1;display:flex;flex-direction:column}
.ml-page .ml-fc__b>b{padding:20px 24px 0}
.ml-page .ml-fc__b>small{padding:0 24px}
.ml-page .ml-fc__f{display:flex;flex-direction:column;margin-top:auto;padding:0 24px 22px}
.ml-page .ml-fc__h{position:relative;display:grid;place-items:center;height:150px;background:radial-gradient(60% 90% at 50% 100%,#fff 0,transparent 70%),var(--ct)}
.ml-page .ml-fc__h svg{width:88px;height:88px;transition:transform .3s var(--ease)}
.ml-page .ml-fc:hover .ml-fc__h svg{transform:translateY(-3px) scale(1.03)}
.ml-page .ml-pill{position:absolute;left:16px;bottom:14px;display:inline-flex;align-items:center;gap:7px;padding:5px 12px;border-radius:8px;background:#fff;color:var(--c);font-size:13px;font-weight:700;box-shadow:0 4px 10px -6px rgba(20,27,63,.3)}
.ml-page .ml-pill i{width:7px;height:7px;border-radius:50%;background:var(--c)}
.ml-page .ml-fc__b>b{font-family:var(--hf);font-size:20px;font-weight:800;line-height:1.25;letter-spacing:-.02em;color:var(--n)}
.ml-page .ml-fc__b>small{display:block;margin-top:8px;font-size:15px;line-height:1.5;color:var(--mut)}
.ml-page .ml-meta{display:flex;flex-wrap:wrap;gap:8px 16px;margin-top:16px;padding-top:14px;border-top:1px solid var(--line);font-size:14px;color:var(--ink)}
.ml-page .ml-meta>span{display:inline-flex;align-items:center;gap:6px}
.ml-page .ml-meta>span+span{padding-left:16px;border-left:1px solid var(--line)}
.ml-page .ml-meta svg{color:var(--c)}
/* §5 catalogue: the accordion */
.ml-page .ml-acc{display:grid;gap:14px;margin-top:32px}
.ml-page .ml-area{border:1px solid var(--line);border-radius:var(--r);background:#fff;box-shadow:var(--sh);transition:background-color .25s var(--ease),border-color .25s var(--ease)}
.ml-page .ml-area.is-open{background:color-mix(in srgb,var(--ct) 55%,#fff);border-color:color-mix(in srgb,var(--c) 30%,#fff)}
.ml-page .ml-area__h{margin:0;font-size:inherit}
.ml-page .ml-area__bar{display:grid;grid-template-columns:auto minmax(0,1fr) auto auto;align-items:center;gap:16px;width:100%;padding:16px 22px;border:0;background:none;text-align:left;cursor:pointer;font:inherit;color:inherit}
.ml-page .ml-area__n{font-family:var(--hf);font-size:19px;font-weight:800;letter-spacing:-.015em;color:var(--n);line-height:1.3}
.ml-page .ml-area__n small{display:block;margin-top:2px;font-family:var(--bf);font-size:14.5px;font-weight:400;letter-spacing:0;color:var(--mut)}
.ml-page .ml-count{padding:5px 12px;border-radius:99px;background:var(--ct);color:color-mix(in srgb,var(--c) 85%,#000);font-size:13px;font-weight:700;white-space:nowrap}
.ml-page .ml-area.is-open .ml-count{background:#fff}
.ml-page .ml-pm{position:relative;flex:none;width:22px;height:22px;color:var(--c,var(--maroon))}
.ml-page .ml-pm::before,.ml-page .ml-pm::after{content:"";position:absolute;left:3px;right:3px;top:10px;height:2px;border-radius:2px;background:currentColor;transition:transform .25s var(--ease)}
.ml-page .ml-pm::after{transform:rotate(90deg)}
.ml-page .is-open .ml-pm::after,.ml-page details[open] .ml-pm::after{transform:rotate(0)}
.ml-page .ml-area__p{padding:0 22px 22px}
/* the catalogue search (Tweaks 1, 2026-12-15): live filter by name, line and area; the accordion stays */
.ml-page .ml-search{display:flex;align-items:center;flex-wrap:wrap;gap:10px 20px;margin:28px 0 18px}
.ml-page .ml-search__f{position:relative;flex:1 1 100%;max-width:none}
.ml-page .ml-search__f>svg{position:absolute;left:18px;top:50%;transform:translateY(-50%);color:var(--maroon);pointer-events:none}
.ml-page .ml-search input[type=search]{-webkit-appearance:none;appearance:none;box-sizing:border-box;width:100%!important;height:54px!important;margin:0!important;padding:0 54px 0 50px!important;border:1px solid #DCDDE5!important;border-radius:99px!important;background:#fff!important;box-shadow:0 1px 2px rgba(20,27,63,.05),0 10px 24px -16px rgba(20,27,63,.28)!important;font-family:var(--bf)!important;font-size:16px!important;line-height:normal!important;color:var(--n)!important;transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.ml-page .ml-search input[type=search]::placeholder{color:#7A7F90;opacity:1}
.ml-page .ml-search input[type=search]::-webkit-search-cancel-button{-webkit-appearance:none;display:none}
.ml-page .ml-search input[type=search]:hover{border-color:#C6C8D4!important}
.ml-page .ml-search input[type=search]:focus{outline:0;border-color:var(--maroon)!important;box-shadow:0 0 0 4px rgba(122,23,55,.16),0 10px 24px -16px rgba(122,23,55,.4)!important}
.ml-page .ml-search__x{position:absolute;right:9px;top:50%;transform:translateY(-50%);display:grid;place-items:center;width:36px;height:36px;margin:0;padding:0;border:0;border-radius:50%;background:var(--band);color:var(--n);cursor:pointer;transition:background-color .2s var(--ease),color .2s var(--ease)}
.ml-page .ml-search__x:hover{background:var(--tMaroon);color:var(--maroon)}
.ml-page .ml-search__s{margin:0;font-size:15px;font-weight:600;color:var(--mut)}
.ml-page .ml-nores{display:flex;align-items:center;gap:14px;margin:0 0 18px;padding:20px 24px;border:1px dashed color-mix(in srgb,var(--maroon) 30%,#fff);border-radius:14px;background:#fff;font-size:15.5px;color:var(--ink)}
.ml-page .ml-nores>svg{flex:none;color:var(--maroon)}
.ml-page .ml-nores .ml-link{display:inline;font-size:inherit}
.ml-page .ml-search [hidden],.ml-page .ml-nores[hidden],.ml-page .ml-acc [hidden]{display:none!important}
.ml-page .ml-ccs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.ml-page .ml-ccs>li{display:flex}
.ml-page .ml-cc{flex:1;display:flex;flex-direction:column;padding:18px 20px;border:1px solid var(--line);border-radius:12px;background:#fff;color:inherit;transition:transform .22s var(--ease),box-shadow .22s var(--ease),border-color .22s var(--ease)}
.ml-page .ml-cc:hover{transform:translateY(-3px);border-color:color-mix(in srgb,var(--c) 35%,#fff);box-shadow:0 14px 26px -14px color-mix(in srgb,var(--c) 40%,transparent)}
.ml-page .ml-cc b{font-family:var(--hf);font-size:16.5px;font-weight:700;line-height:1.3;color:var(--n)}
.ml-page .ml-cc small{display:block;margin-top:6px;font-size:14.5px;line-height:1.5;color:var(--mut)}
.ml-page .ml-cc .ml-go{font-size:14.5px;padding-top:12px}
/* §6 pathways */
.ml-page .ml-sel{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:stretch;margin-bottom:24px}
.ml-page .ml-sel__ph{position:relative;min-height:360px;margin-bottom:24px}
.ml-page .ml-sel__ph picture,.ml-page .ml-sel__ph img{position:absolute;inset:0;width:100%;height:100%}
.ml-page .ml-sel__ph img{object-fit:cover;border-radius:20px}
.ml-page .ml-qcard{position:absolute;left:28px;right:28px;bottom:-24px;display:flex;align-items:center;gap:14px;margin:0;padding:18px 24px;border-radius:12px;background:var(--maroon);color:#fff;font-family:var(--hf);font-size:clamp(17px,1.6cqi,20px);font-weight:700;line-height:1.35;box-shadow:0 18px 34px -18px rgba(122,23,55,.8)}
.ml-page .ml-qcard svg{flex:none;color:#E6C27A}
.ml-page .ml-sel__r{align-self:center}
.ml-page .ml-steps3{display:grid;gap:18px;margin-top:26px}
.ml-page .ml-steps3 li{display:flex;gap:16px;align-items:flex-start}
.ml-page .ml-steps3 li .ml-ic{width:48px;height:48px}
.ml-page .ml-steps3 b{display:block;font-family:var(--hf);font-size:18px;font-weight:800;color:var(--n)}
.ml-page .ml-steps3 span span,.ml-page .ml-steps3 li>span:last-child{font-size:15px;line-height:1.5;color:var(--mut)}
.ml-page .ml-paths{row-gap:0}
.ml-page .ml-path{display:grid;grid-row:span 6;grid-template-rows:subgrid;row-gap:0;margin-bottom:20px;overflow:hidden;border-top:4px solid var(--c)}
.ml-page .ml-path__top{display:flex;align-items:center;justify-content:space-between;padding:22px 22px 0}
.ml-page .ml-path h3{margin:0;padding:16px 22px 0;font-size:21px;font-weight:800;letter-spacing:-.02em}
.ml-page .ml-path__pr{margin:0;padding:4px 22px 0;font-weight:700;font-size:15.5px;color:var(--c)}
.ml-page .ml-path>p:not([class]){margin:0;padding:8px 22px 0;font-size:15px;line-height:1.5;color:var(--mut)}
.ml-page .ml-path__h{margin:0;padding:18px 22px 8px;font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}
.ml-page .ml-path ol{display:grid;gap:8px;margin:0;padding:0 22px 20px;align-content:space-between}
.ml-page .ml-path ol a{display:grid;grid-template-columns:26px minmax(0,1fr);align-items:center;gap:4px 12px;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--n)!important;font-size:14.5px;font-weight:600;line-height:1.35;transition:border-color .2s var(--ease),background-color .2s var(--ease)}
.ml-page .ml-path ol a:hover{border-color:var(--c);background:color-mix(in srgb,var(--ct) 50%,#fff)}
.ml-page .ml-path ol a .ml-lv{grid-column:2;justify-self:start}
.ml-page .ml-path ol a .ml-num{grid-row:span 2}
.ml-page .ml-num{display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--c);color:#fff;font-size:13px;font-weight:800}
/* §7 compare */
.ml-page .ml-cmp{margin-top:32px;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#fff;box-shadow:var(--sh)}
.ml-page .ml-cmp table{width:100%;border-collapse:collapse;table-layout:fixed;margin:0;border:0}
.ml-page .ml-cmp th,.ml-page .ml-cmp td{padding:16px 18px;border:0;border-top:1px solid var(--line);text-align:left;vertical-align:top;font-size:15px;line-height:1.5;color:var(--ink);background:none}
.ml-page .ml-cmp thead th{border-top:0;background:var(--navy);vertical-align:middle}
.ml-page .ml-cmp thead th+th{border-left:1px solid rgba(255,255,255,.12)}
.ml-page .ml-cmp thead a{display:flex;align-items:center;gap:12px;color:#fff!important;font-family:var(--hf);font-size:16.5px;font-weight:700;line-height:1.3}
.ml-page .ml-cmp thead a:hover span{text-decoration:underline;text-underline-offset:3px}
.ml-page .ml-cmp thead .ml-ic{width:38px;height:38px;border-radius:10px}
.ml-page .ml-cmp__corner{width:17%;color:#C9CDE0!important;font-size:12.5px!important;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
.ml-page .ml-cmp tbody th{display:table-cell;color:var(--n);font-weight:700;background:var(--band)}
.ml-page .ml-cmp tbody th svg{display:inline-block;vertical-align:-4px;margin-right:8px;color:var(--maroon)}
.ml-page .ml-cmp tbody td+td{border-left:1px solid var(--line)}
.ml-page .ml-cmp tbody th+td{border-left:1px solid var(--line)}
.ml-page .ml-cmpc{display:none}
/* §8 journey: tinted circles on a dashed line (U26: the line runs between the circles, never on a card) */
.ml-page .ml-journey{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:24px;margin:36px 0 0;padding:0;list-style:none;counter-reset:none}
.ml-page .ml-journey li{position:relative;text-align:center}
.ml-page .ml-journey li:not(:last-child)::after{content:"";position:absolute;top:40px;left:calc(50% + 52px);right:calc(-50% + 40px);border-top:2px dashed #CBCDD8}
.ml-page .ml-jc{position:relative;display:grid;place-items:center;width:80px;height:80px;margin:0 auto;border-radius:50%;background:var(--ct);color:var(--c)}
.ml-page .ml-jn{position:absolute;top:-2px;right:-2px;display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--c);color:#fff;font-size:13px;font-weight:800;box-shadow:0 0 0 3px #fff}
.ml-page .ml-journey h3{margin:18px 0 0;font-size:19px;font-weight:800}
.ml-page .ml-journey p{margin:6px auto 0;font-size:15px;line-height:1.5;color:var(--mut);max-width:30ch}
.ml-page .ml-outc{display:grid;grid-template-columns:minmax(0,280px) minmax(0,1fr);gap:16px 40px;align-items:center;margin-top:40px;padding:26px 30px;border:1px solid var(--line);border-radius:16px;background:var(--band)}
.ml-page .ml-outc__h{display:flex;gap:14px;align-items:flex-start;margin:0}
.ml-page .ml-outc__h b{display:block;font-family:var(--hf);font-size:19px;font-weight:800;color:var(--n);line-height:1.3}
.ml-page .ml-outc__h span span,.ml-page .ml-outc__h>span:last-child{font-size:14.5px;color:var(--mut)}
.ml-page .ml-outc ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px 24px}
.ml-page .ml-outc li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.45;color:var(--n)}
.ml-page .ml-outc li svg{flex:none;color:var(--green)}
/* §9 skills (navy) */
.ml-page .ml-skill{padding:24px;border:1px solid rgba(255,255,255,.14);border-radius:var(--r);background:rgba(255,255,255,.06);transition:background-color .22s var(--ease),transform .22s var(--ease)}
.ml-page .ml-skill:hover{background:rgba(255,255,255,.1);transform:translateY(-3px)}
.ml-page .ml-skill .ml-lv{float:right;background:rgba(255,255,255,.1);color:#E6E8F2}
.ml-page .ml-skill h3{margin:18px 0 0;font-size:19px;font-weight:800}
.ml-page .ml-skill p{margin:6px 0 0;font-size:15px;line-height:1.5;color:#C9CDE0}
/* §10 applications */
.ml-page .ml-apphead{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.9fr);gap:40px;align-items:end}
.ml-page .ml-apphead__ph{position:relative;aspect-ratio:2.6/1}
.ml-page .ml-apphead__ph picture,.ml-page .ml-apphead__ph img{position:absolute;inset:0;width:100%;height:100%}
.ml-page .ml-apphead__ph img{object-fit:cover;border-radius:16px}
.ml-page .ml-app{overflow:hidden}
.ml-page .ml-app__h{display:flex;align-items:center;gap:12px;padding:16px 22px;background:var(--ct);color:var(--c)}
.ml-page .ml-app__h h3{margin:0;font-size:18px;font-weight:800;color:color-mix(in srgb,var(--c) 85%,#000)}
.ml-page .ml-app{display:flex;flex-direction:column}
.ml-page .ml-app ul{flex:1;display:grid;gap:10px;align-content:space-evenly;padding:18px 22px 22px}
.ml-page .ml-app li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.45;color:var(--ink)}
.ml-page .ml-app li svg{flex:none;margin-top:3px;color:var(--c)}
/* §11 in Qatar */
.ml-page .ml-local{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:32px;align-items:stretch}
.ml-page .ml-kways{margin-top:28px}
.ml-page .ml-kways{row-gap:20px}
.ml-page .ml-kway{display:grid;grid-template-columns:auto minmax(0,1fr);grid-row:span 2;grid-template-rows:subgrid;column-gap:16px;row-gap:0;margin-bottom:0;padding:20px}
.ml-page .ml-kway>.ml-ic{grid-row:1/span 2;align-self:start}
.ml-page .ml-kway>span:last-child{display:contents}
.ml-page .ml-kway h3{margin:0;font-size:17px;font-weight:800}
.ml-page .ml-kway p{margin:4px 0 0;font-size:14.5px;line-height:1.5;color:var(--mut)}
.ml-page .ml-place{position:relative;overflow:hidden;isolation:isolate;display:flex;flex-direction:column;justify-content:flex-start;padding:22px 30px;border-radius:20px;background:linear-gradient(150deg,#141B3F 0,#1E295B 100%);color:#D5D8E6}
.ml-page .ml-place::before{content:"";position:absolute;inset:0;z-index:-1;background-image:@@PATW@@;background-size:88px 88px;opacity:.08;-webkit-mask-image:linear-gradient(200deg,#000,transparent 70%);mask-image:linear-gradient(200deg,#000,transparent 70%)}
.ml-page .ml-place__h{margin:0;font-family:var(--hf);font-size:24px;font-weight:800;line-height:1.2;letter-spacing:-.02em;color:#fff}
.ml-page .ml-place__f{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:16px 0 0}
.ml-page .ml-place__f li{padding:14px 16px;border:1px solid rgba(255,255,255,.14);border-radius:12px;background:rgba(255,255,255,.06)}
.ml-page .ml-place__f b{display:block;font-family:var(--hf);font-size:28px;font-weight:800;line-height:1.1;color:#E6C27A}
.ml-page .ml-place__f span{display:block;margin-top:2px;font-size:14px;line-height:1.45;color:#D5D8E6}
.ml-page .ml-place__c{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.ml-page .ml-place__c li{display:inline-flex;align-items:center;gap:6px;padding:6px 12px;border:1px solid rgba(255,255,255,.2);border-radius:99px;font-size:14px;color:#fff}
.ml-page .ml-place__c svg{color:#E6C27A}
.ml-page .ml-place__c li{transition:background-color .2s var(--ease),border-color .2s var(--ease),color .2s var(--ease)}
.ml-page .ml-place__c li.is-hot{background:#E6C27A;border-color:#E6C27A;color:#141B3F}
.ml-page .ml-place__c li.is-hot svg{color:var(--maroon)}
.ml-page .ml-place__note{display:flex;align-items:center;gap:8px;margin:auto 0 0;padding-top:14px;font-size:14px;color:#C9CDE0}
.ml-page .ml-place__note svg{flex:none;color:#E6C27A}
/* the map of Qatar (Tweaks 1): gold outline on navy, maroon pins ringed in gold, Doha largest; a pin ↔ its city chip */
.ml-page .ml-place__geo{display:flex;flex:1 1 auto;flex-wrap:wrap;align-items:center;align-content:center;justify-content:center;gap:14px 18px;margin-top:14px}
.ml-page .ml-place__geo .ml-place__c{flex:0 1 auto;flex-direction:column;align-items:flex-start;margin:0}
.ml-page .ml-qmap{display:block;flex:1 1 190px;min-width:0;max-height:200px;overflow:visible}
.ml-page .ml-qmap__land{fill:rgba(255,255,255,.07);stroke:#E6C27A;stroke-width:2.4;stroke-linejoin:round}
.ml-page .ml-mk{cursor:pointer;outline:0}
.ml-page .ml-mk__dot{fill:var(--maroon);stroke:#E6C27A;stroke-width:3.5;transition:fill .2s var(--ease),stroke .2s var(--ease)}
.ml-page .ml-mk__hit{fill:transparent}
.ml-page .ml-mk__in{fill:#fff}
.ml-page .ml-mk__halo{fill:rgba(230,194,122,.2)}
.ml-page .ml-mk__pulse{fill:none;stroke:#E6C27A;stroke-width:2.5;transform-box:fill-box;transform-origin:center;animation:mlpulse 2.6s ease-out infinite}
@keyframes mlpulse{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.7);opacity:0}}
.ml-page .ml-mk__l{fill:#fff;font-family:var(--bf);font-size:30px;font-weight:600;stroke:#18214A;stroke-width:6px;paint-order:stroke;stroke-linejoin:round;transition:fill .2s var(--ease)}
.ml-page .ml-mk--main .ml-mk__l{font-family:var(--hf);font-size:38px;font-weight:800}
.ml-page .ml-mk.is-hot .ml-mk__dot,.ml-page .ml-mk:focus-visible .ml-mk__dot{fill:#E6C27A;stroke:#fff}
.ml-page .ml-mk.is-hot .ml-mk__l,.ml-page .ml-mk:focus-visible .ml-mk__l{fill:#E6C27A}
/* §12 delivery: a step row with hairlines; the arrows sit on the hairlines (U26) */
.ml-page .ml-dsteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin:32px 0 0;padding:6px 0;list-style:none;border:1px solid var(--line);border-radius:16px;background:var(--band)}
.ml-page .ml-dsteps li{position:relative;padding:22px 24px}
.ml-page .ml-dsteps li+li{border-left:1px solid var(--line)}
.ml-page .ml-ds__top{display:flex;align-items:center;gap:12px}
.ml-page .ml-ds__top small{font-size:12.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--c)}
.ml-page .ml-dsteps h3{margin:16px 0 0;font-size:18px;font-weight:800}
.ml-page .ml-dsteps p{margin:6px 0 0;font-size:15px;line-height:1.5;color:var(--mut)}
.ml-page .ml-ds__arr{position:absolute;top:31px;right:-13px;z-index:1;display:grid;place-items:center;width:26px;height:26px;border:1px solid var(--line);border-radius:50%;background:#fff;color:var(--maroon)}
.ml-page .ml-expect{display:grid;grid-template-columns:minmax(0,240px) minmax(0,1fr);gap:16px 40px;align-items:center;margin-top:24px;padding:24px 30px;border:1px solid var(--line);border-radius:16px;background:#fff;box-shadow:var(--sh)}
.ml-page .ml-expect__h{display:flex;align-items:center;gap:12px;margin:0;color:var(--green)}
.ml-page .ml-expect__h b{font-family:var(--hf);font-size:20px;font-weight:800;color:var(--n)}
.ml-page .ml-expect ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(3,auto);grid-auto-flow:column;gap:12px 32px}
.ml-page .ml-expect li{display:flex;gap:10px;align-items:flex-start;font-size:15.5px;line-height:1.45;color:var(--n)}
.ml-page .ml-expect li svg{flex:none;color:var(--green)}
/* §13 formats */
.ml-page .ml-fmts{row-gap:0}
.ml-page .ml-fmt{display:grid;grid-row:span 6;grid-template-rows:subgrid;row-gap:0;margin-bottom:20px;padding:24px}
.ml-page .ml-fmt__top{display:flex;align-items:flex-end;justify-content:flex-start;height:56px;color:var(--c)}
.ml-page .ml-fmts .ml-fig{white-space:nowrap}
.ml-page .ml-fmt__ic{flex:none;align-self:center;width:30px;height:30px;margin-left:2px}
@container (max-width:767px){.ml-page .ml-fmt__ic{width:26px;height:26px}}
@container (max-width:420px){.ml-page .ml-fmt__ic{width:22px;height:22px;margin-left:0}}
.ml-page .ml-fig b{line-height:1}
.ml-page .ml-fig{display:flex;align-items:baseline;gap:8px;font-family:var(--hf);font-size:18px;font-weight:700;color:var(--c)}
.ml-page .ml-fig b{font-size:52px;font-weight:800;line-height:1;letter-spacing:-.04em}
.ml-page .ml-fig--w b{font-size:34px;letter-spacing:-.03em}
.ml-page .ml-fmt h3{margin:16px 0 0;font-size:20px;font-weight:800}
.ml-page .ml-fmt>p:not([class]){margin:6px 0 0;min-height:3em;min-height:2lh;font-size:15px;line-height:1.5;color:var(--mut)}
.ml-page .ml-fbar{display:grid;grid-template-columns:1fr 1.6fr .8fr;gap:4px;margin-top:18px}
.ml-page .ml-fbar i{height:8px;border-radius:99px;background:#E6E6EC}
.ml-page .ml-fbar i.on:nth-child(1){background:var(--c)}
.ml-page .ml-fbar i.on:nth-child(2){background:color-mix(in srgb,var(--c) 62%,#fff)}
.ml-page .ml-fbar i.on:nth-child(3){background:color-mix(in srgb,var(--c) 34%,#fff)}
.ml-page .ml-flg{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:12px}
.ml-page .ml-flg li{display:inline-flex;align-items:center;gap:7px;font-size:14px;font-weight:600;color:var(--ink)}
.ml-page .ml-flg li.off{color:#8A8FA0;font-weight:400}
.ml-page .ml-flg i{width:9px;height:9px;border-radius:2px;background:#D6D7DF}
.ml-page .ml-flg li.c1 i{background:var(--c)}
.ml-page .ml-flg li.c2 i{background:color-mix(in srgb,var(--c) 62%,#fff)}
.ml-page .ml-flg li.c3 i{background:color-mix(in srgb,var(--c) 34%,#fff)}
.ml-page .ml-fmt__k{display:flex;gap:8px;align-items:flex-start;align-self:end;margin:0;padding-top:16px;font-size:14.5px;font-weight:600;color:var(--n)}
.ml-page .ml-fmt__k svg{flex:none;margin-top:3px;color:var(--gold)}
.ml-page .ml-fmt__k{border-top:0}
.ml-page .ml-fmts .ml-flg{padding-bottom:14px;border-bottom:1px solid var(--line)}
/* §14 standard vs customised */
.ml-page .ml-stds{margin-top:32px}
.ml-page .ml-std{padding:28px}
.ml-page .ml-std__h{display:flex;align-items:center;gap:14px;margin:0 0 18px}
.ml-page .ml-std__h .ml-ic{width:52px;height:52px}
.ml-page .ml-std__h b{font-family:var(--hf);font-size:21px;font-weight:800;letter-spacing:-.02em;color:var(--n)}
.ml-page .ml-std ul{display:grid;gap:12px}
.ml-page .ml-std li{display:flex;gap:12px;align-items:flex-start;font-size:15.5px;line-height:1.45;color:var(--ink)}
.ml-page .ml-std li svg{flex:none;color:var(--c)}
.ml-page .ml-ways{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:28px}
.ml-page .ml-ways li{display:flex;flex-direction:column;align-items:center;gap:6px;padding:4px 18px;text-align:center}
.ml-page .ml-ways li+li{border-left:1px solid var(--line)}
.ml-page .ml-ways svg{color:var(--c)}
.ml-page .ml-ways b{margin-top:4px;font-size:16px;color:var(--n)}
.ml-page .ml-ways span{font-size:14px;line-height:1.45;color:var(--mut)}
/* §15 facilitators */
.ml-page .ml-fac{display:flex;gap:16px;align-items:flex-start;padding:22px}
.ml-page .ml-fac h3{margin:0;font-size:18px;font-weight:800}
.ml-page .ml-fac p{margin:4px 0 0;font-size:15px;line-height:1.5;color:var(--mut)}
/* §16 testimonials (navy) */
.ml-page .ml-revs{row-gap:0}
.ml-page .ml-rev{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;margin-bottom:20px;padding:28px;border-radius:18px;background:#fff;color:var(--n)}
.ml-page .ml-rev__q{color:var(--maroon)}
.ml-page .ml-rev__q svg{fill:currentColor;stroke:none}
.ml-page .ml-rev blockquote{margin:14px 0 0!important;font-size:17px!important;line-height:1.6;color:var(--n)!important;font-style:normal}
.ml-page .ml-rev p{display:flex;align-items:center;gap:14px;margin:20px 0 0;padding-top:18px;border-top:1px solid var(--line)}
.ml-page .ml-rev p b{display:block;font-family:var(--hf);font-size:17px;font-weight:800;line-height:1.3;color:var(--n)}
.ml-page .ml-rev__logo{flex:none;display:grid;place-items:center;width:60px;height:60px;padding:7px;border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:0 4px 12px -8px rgba(20,27,63,.35)}
.ml-page .ml-rev__logo img{display:block;width:100%!important;height:100%!important;object-fit:contain}
/* §17 training in practice: the rows of the three cards line up (subgrid) */
.ml-page .ml-cases{row-gap:0}
.ml-page .ml-case{display:grid;grid-row:span 6;grid-template-rows:subgrid;row-gap:0;margin-bottom:20px;overflow:hidden}
.ml-page .ml-case__h{display:flex;align-items:center;gap:12px;padding:18px 24px;background:var(--ct);color:var(--c)}
.ml-page .ml-case__h b{font-size:16px;color:color-mix(in srgb,var(--c) 85%,#000)}
.ml-page .ml-case h3{margin:0;padding:20px 24px 14px;font-size:20px;font-weight:800;letter-spacing:-.02em}
.ml-page .ml-case dl{display:contents}
.ml-page .ml-case dl>div{display:grid;grid-template-columns:88px minmax(0,1fr);gap:12px;margin:0 24px;padding:12px 0;border-top:1px solid var(--line)}
.ml-page .ml-case dl>div:last-child{padding-bottom:22px}
.ml-page .ml-case dt{font-size:14px;font-weight:700;color:var(--n)}
.ml-page .ml-case dd{margin:0;font-size:14.5px;line-height:1.5;color:var(--ink)}
/* §18 insights */
.ml-page .ml-ins{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1fr);gap:48px;align-items:stretch}
.ml-page .ml-ins__l{display:flex;flex-direction:column}
.ml-page .ml-ins__ph{position:relative;flex:1;min-height:240px;margin-top:28px}
.ml-page .ml-ins__ph picture,.ml-page .ml-ins__ph img{position:absolute;inset:0;width:100%;height:100%}
.ml-page .ml-ins__ph img{object-fit:cover;border-radius:20px}
.ml-page .ml-ins__r{display:grid;gap:12px}
.ml-page .ml-ins__r li{display:flex;gap:18px;align-items:center;padding:18px 22px}
.ml-page .ml-ins__n{flex:none;font-family:var(--hf);font-size:22px;font-weight:800;color:var(--c);letter-spacing:-.02em;min-width:32px}
.ml-page .ml-ins__r h3{margin:0;font-size:17.5px;font-weight:800}
.ml-page .ml-ins__r p{margin:3px 0 0;font-size:15px;line-height:1.5;color:var(--mut)}
/* §19 related */
.ml-page .ml-rels>li{display:flex}
.ml-page .ml-rel{flex:1;overflow:hidden;padding:0}
.ml-page .ml-rel__art{display:block;height:76px;background:var(--ct);border-bottom:1px solid color-mix(in srgb,var(--c) 14%,#fff)}
.ml-page .ml-rel__art svg{display:block;width:100%;height:100%}
.ml-page .ml-rel__art .k0{fill:var(--ct)}
.ml-page .ml-rel__art .k1{fill:color-mix(in srgb,var(--c) 14%,var(--ct))}
.ml-page .ml-rel__art .k2{fill:color-mix(in srgb,var(--c) 28%,var(--ct))}
.ml-page .ml-rel__art .kop{opacity:.8}
.ml-page .ml-rel__art .kl{fill:none;stroke:color-mix(in srgb,var(--c) 26%,var(--ct));stroke-width:2}
.ml-page .ml-rel__art .kl--faint{stroke:color-mix(in srgb,var(--c) 12%,var(--ct));stroke-width:1.2}
.ml-page .ml-rel__art .kw{fill:none;stroke:color-mix(in srgb,var(--c) 34%,var(--ct));stroke-width:7;stroke-linecap:round}
.ml-page .ml-rel__art .kw--2{stroke:color-mix(in srgb,var(--c) 52%,var(--ct))}
.ml-page .ml-rel__art .kring{stroke:var(--gold);stroke-width:2.5}
.ml-page .ml-rel__art .kg{fill:none;stroke:var(--gold);stroke-width:2.5;stroke-linecap:round}
.ml-page .ml-rel__art circle.kg{fill:var(--gold);stroke:none}
.ml-page .ml-rel__art .kdash{stroke-dasharray:5 6}
.ml-page .ml-rel__art .km{fill:var(--maroon)}
.ml-page .ml-rel__art .mv{transition:transform .5s var(--ease)}
.ml-page .ml-rel:hover .ml-rel__art .mv{transform:translateX(-10px)}
.ml-page .ml-rel__row{flex:1;display:flex;align-items:center;gap:16px;padding:16px 20px 18px}
.ml-page .ml-rel b{flex:1;font-family:var(--hf);font-size:17px;font-weight:800;line-height:1.3;color:var(--n)}
.ml-page .ml-rel__go{flex:none;color:var(--maroon);transition:transform .2s var(--ease)}
.ml-page .ml-rel:hover .ml-rel__go{transform:translateX(3px)}
/* §20 FAQ: two columns of five, group heads */
.ml-page .ml-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:32px;align-items:start}
.ml-page .ml-faqcol{display:grid;gap:20px}
.ml-page .ml-fg{overflow:hidden;border:1px solid var(--line);border-radius:16px;background:#fff;box-shadow:var(--sh)}
.ml-page .ml-fg__h{display:flex;align-items:center;gap:12px;margin:0;padding:16px 24px;background:var(--ct);color:var(--c)}
.ml-page .ml-fg__h b{font-family:var(--hf);font-size:18px;font-weight:800;color:color-mix(in srgb,var(--c) 85%,#000)}
.ml-page .ml-faq{margin:0 24px;border:0;border-top:1px solid var(--line);border-radius:0;background:none}
.ml-page .ml-fg__h+.ml-faq{border-top:0}
.ml-page .ml-faq summary{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:14px;min-height:64px;padding:12px 0;cursor:pointer;list-style:none;font-weight:600;color:var(--n)}
.ml-page .ml-faq summary::-webkit-details-marker{display:none}
.ml-page .ml-faq__n{font-family:var(--hf);font-size:13px;font-weight:800;color:var(--c)}
.ml-page .ml-faq__q{font-size:15.5px;line-height:1.4}
.ml-page .ml-faq[open] .ml-faq__q{color:var(--maroon)}
.ml-page .ml-faq summary .ml-pm{color:var(--maroon)}
.ml-page .ml-faq__a{padding:0 36px 18px 30px}
.ml-page .ml-faq__a p{margin:0;font-size:15px;line-height:1.6;color:var(--ink)}
/* §21 CTA: maroon, the photo faint under it (behind the content, U24), the pattern */
.ml-page .ml-cta{position:relative;overflow:hidden;isolation:isolate;padding:64px 0 40px;background:linear-gradient(160deg,#7A1737 0,#62203B 100%);color:#F3E3E9;text-align:center}
.ml-page .ml-cta::before{left:0;width:100%;opacity:.08;-webkit-mask-image:none;mask-image:none}
.ml-page .ml-cta__bg{position:absolute;inset:0;z-index:-2}
.ml-page .ml-cta__bg picture,.ml-page .ml-cta__img{display:block;width:100%;height:100%}
.ml-page .ml-cta__img{object-fit:cover;opacity:.2;mix-blend-mode:luminosity;-webkit-mask-image:linear-gradient(0deg,#000 0,rgba(0,0,0,.6) 60%,rgba(0,0,0,.15) 100%);mask-image:linear-gradient(0deg,#000 0,rgba(0,0,0,.6) 60%,rgba(0,0,0,.15) 100%)}
.ml-page .ml-cta .ml-eye{color:#F2D49A}
.ml-page .ml-cta .ml-h2{max-width:20ch;margin:0 auto;color:#fff;font-size:clamp(30px,4cqi,52px)!important}
.ml-page .ml-cta__p{max-width:60ch;margin:16px auto 0;font-size:17.5px;color:#F3E3E9}
.ml-page .ml-cta__pts{display:flex;justify-content:center;flex-wrap:wrap;gap:12px 32px;margin-top:24px}
.ml-page .ml-cta__pts li,.ml-page .ml-cta__svc li{display:inline-flex;align-items:center;gap:10px;font-size:15.5px;font-weight:600;color:#fff}
.ml-page .ml-cta__pts svg{color:#F2D49A}
.ml-page .ml-cta__svc{display:flex;justify-content:center;flex-wrap:wrap;gap:12px 40px;max-width:1000px;margin:36px auto 0;padding-top:24px;border-top:1px solid rgba(255,255,255,.22)}
.ml-page .ml-cta__svc li{font-weight:500;color:#F3E3E9}
.ml-page .ml-cta__svc svg{color:#fff;opacity:.85}
/* footer: the global KTI footer, maroon accents */
.ml-page .ml-footer{border-top:1px solid var(--line)}
.ml-page .ml-footer .ml-fbar{display:block;line-height:1.9}
.ml-page .ml-footer .ml-fbar>*{display:inline-block}
.ml-page .ml-footer .ml-fbar>*+*::before{content:"|";margin:0 10px;color:#C9CCD3}
.ml-page .ml-footer .ml-fbar a{color:inherit;text-decoration:none}
.ml-page .ml-footer .ml-fbar a:hover{color:#7A1737;text-decoration:underline}
/* ---------------------------------------------------------------- widths (container queries: the side header, wordpress-rules.md) */
@container (max-width:1180px){
 .ml-page .ml-hfacts{grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 0;justify-content:stretch;--x:0}
 .ml-page .ml-hfacts li:nth-child(3){border-left:0;padding-left:0}
 .ml-page .ml-hfacts li:nth-child(2){padding-right:0}
 .ml-page .ml-hero{--hs:92px}
}
@container (max-width:1060px){
 .ml-page .ml-what{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-facts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-g3,.ml-page .ml-ccs{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-journey{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:32px}
 .ml-page .ml-journey li:nth-child(3)::after{display:none}
 .ml-page .ml-dsteps{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-dsteps li+li{border-left:0;border-top:1px solid var(--line)}
 .ml-page .ml-ds__arr{top:auto;bottom:-13px;right:auto;left:36px;margin-top:0;transform:rotate(90deg)}
 .ml-page .ml-dsteps li{display:grid;grid-template-columns:150px minmax(0,1fr);column-gap:20px;align-items:start}
 .ml-page .ml-dsteps .ml-ds__top{grid-row:span 2;flex-direction:column;align-items:flex-start;gap:8px}
 .ml-page .ml-dsteps h3{margin:0}
 .ml-page .ml-outc,.ml-page .ml-expect{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-outc ul{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-local{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-ins{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-ins__ph{flex:none;aspect-ratio:2.6/1;min-height:0}
 .ml-page .ml-ways{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:20px}
 .ml-page .ml-ways li:nth-child(4){border-left:0}
 .ml-page .ml-sel{gap:40px}
}
@container (max-width:1000px){.ml-page .ml-hero__ph{width:44cqi}.ml-page .ml-hero__copy{max-width:calc(56cqi - 72px)}.ml-page .ml-btn{padding:0 18px;font-size:15px}}
@container (max-width:900px){
 .ml-page .ml-sel,.ml-page .ml-apphead{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-sel__ph{min-height:0;aspect-ratio:2.2/1}
 .ml-page .ml-cmp{display:none}
 .ml-page .ml-cmpc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:28px}
 .ml-page .ml-cmpc>li{overflow:hidden}
 .ml-page .ml-cmpc__h{display:flex;align-items:center;gap:12px;padding:16px 20px;background:var(--navy);color:#fff!important;font-family:var(--hf);font-size:16.5px;font-weight:700;line-height:1.3}
 .ml-page .ml-cmpc dl{margin:0;padding:4px 20px 16px}
 .ml-page .ml-cmpc dl>div{padding:10px 0;border-top:1px solid var(--line)}
 .ml-page .ml-cmpc dl>div:first-child{border-top:0}
 .ml-page .ml-cmpc dt{font-size:12.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
 .ml-page .ml-cmpc dd{margin:4px 0 0;font-size:15px;line-height:1.5;color:var(--ink)}
 .ml-page .ml-faqs{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-journey{grid-template-columns:minmax(0,1fr);gap:0}
 .ml-page .ml-journey li{display:grid;grid-template-columns:72px minmax(0,1fr);column-gap:20px;text-align:left;padding-bottom:22px}
 .ml-page .ml-journey li:not(:last-child)::after,.ml-page .ml-journey li:nth-child(3)::after{display:block;top:76px;bottom:0;left:35px;right:auto;border-top:0;border-left:2px dashed #CBCDD8}
 .ml-page .ml-jc{grid-row:span 2;width:72px;height:72px;margin:0}
 .ml-page .ml-journey h3{margin:10px 0 0}
 .ml-page .ml-journey p{margin:4px 0 0;max-width:none}
}
@container (max-width:767px){
 .ml-page{--pad:36px}
 .ml-page .ml-wrap{padding:0 18px}
 .ml-page .ml-hero{padding-top:24px}
 .ml-page .ml-hero__copy{max-width:none;padding-top:8px}
 .ml-page .ml-hero__ph{position:relative;bottom:auto;width:auto;height:260px;margin:28px 18px -40px}
 .ml-page .ml-arch{left:14px;border-top-left-radius:130px 150px}
 .ml-page .ml-arch img{border-top-left-radius:118px 140px}
 .ml-page .ml-hero .ml-wrap{display:contents}
 .ml-page .ml-hero{display:flex;flex-direction:column}
 .ml-page .ml-hero__copy{order:1;padding:8px 18px 0}
 .ml-page .ml-hero__ph{order:2}
 .ml-page .ml-hfacts{order:3;margin:0 18px;padding:18px}
 .ml-page .ml-hfacts{grid-template-columns:minmax(0,1fr);gap:14px}
 .ml-page .ml-hfacts li,.ml-page .ml-hfacts li:nth-child(3){border-left:0;padding:0}
 .ml-page .ml-hfacts li+li{padding-top:14px;border-top:1px solid var(--line)}
 .ml-page .ml-expect ul{grid-template-rows:none;grid-auto-flow:row}
 .ml-page .ml-g3,.ml-page .ml-g2,.ml-page .ml-caps,.ml-page .ml-ccs,.ml-page .ml-facts,.ml-page .ml-cmpc,.ml-page .ml-outc ul,.ml-page .ml-expect ul{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-facts{padding:16px;gap:10px}
 .ml-page .ml-facts li{padding:14px}
 .ml-page .ml-band{grid-template-columns:auto minmax(0,1fr);padding:20px}
 .ml-page .ml-band .ml-btn{grid-column:1/-1;justify-self:start}
 .ml-page .ml-area__bar{grid-template-columns:auto minmax(0,1fr) auto;padding:14px 16px;gap:12px}
 .ml-page .ml-area__n small{display:none}
 .ml-page .ml-count{display:none}
 .ml-page .ml-area__p{padding:0 14px 14px}
 .ml-page .ml-dsteps li{grid-template-columns:minmax(0,1fr)}
 .ml-page .ml-dsteps .ml-ds__top{grid-row:auto;flex-direction:row;align-items:center}
 .ml-page .ml-dsteps h3{margin-top:12px}
 .ml-page .ml-ways{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .ml-ways li,.ml-page .ml-ways li:nth-child(4){border-left:0}
 .ml-page .ml-ways li:nth-child(even){border-left:1px solid var(--line)}
 .ml-page .ml-case dl>div{grid-template-columns:minmax(0,1fr);gap:2px}
 .ml-page .ml-sel__ph,.ml-page .ml-apphead__ph,.ml-page .ml-ins__ph{display:none}
 .ml-page .ml-sel{margin-bottom:0}
 .ml-page .ml-cta__bg{display:none}
 .ml-page .ml-btns .ml-btn{flex:1 1 100%}
 .ml-page .ml-headside{padding-bottom:0}
 .ml-page .ml-head--side{grid-template-columns:minmax(0,1fr);grid-template-areas:"eye" "h2" "lead" "side"}
 .ml-page .ml-head--side .ml-sidefact{margin-top:12px;white-space:normal}
 .ml-page .ml-skill .ml-lv{float:none;display:inline-flex;margin-left:12px;vertical-align:middle}
}
/* Tweaks 4 (user, 2026-12-15, phones): the arch's gold line inside the content edge; the facts card even (every row 16px
   above and below, a divider between each, 48px tiles); band buttons fill the band's padded box */
@container (max-width:767px){.ml-page .ml-arch{left:20px}.ml-page .ml-hfacts{gap:0;padding:4px 20px}.ml-page .ml-hfacts li:nth-child(n){align-items:center;gap:14px;padding:16px 0;border-left:0;border-top:0}.ml-page .ml-hfacts li:nth-child(n)+li{border-top:1px solid var(--line)}.ml-page .ml-hfacts .ml-ic{flex:none;width:48px;height:48px}.ml-page .ml-hfacts b{margin-top:0}.ml-page .ml-band .ml-btn{justify-self:stretch;width:100%;box-sizing:border-box;justify-content:center}}
/* the hero photo hidden on phones too (user, 2026-12-15); the facts card 28px under the buttons */
@container (max-width:767px){.ml-page .ml-hero__ph{display:none}.ml-page .ml-hfacts{margin-top:28px}}
@container (max-width:420px){.ml-page .ml-place__f{grid-template-columns:minmax(0,1fr)}.ml-page .ml-btn{padding:0 14px;font-size:14.5px}.ml-page .ml-hero h1{font-size:33px!important}.ml-page .ml-hfacts b,.ml-page .ml-hfacts small{white-space:normal}.ml-page .ml-hfacts .ml-ic{width:40px;height:40px}.ml-page .ml-prob__top,.ml-page .ml-path__top{padding:18px 18px 0}.ml-page .ml-prob h3,.ml-page .ml-path h3,.ml-page .ml-path__pr,.ml-page .ml-path>p:not([class]),.ml-page .ml-path__h{padding-left:18px;padding-right:18px}.ml-page .ml-prob>p,.ml-page .ml-prob__rec,.ml-page .ml-path ol{padding-left:18px;padding-right:18px}}
@media (prefers-reduced-motion:reduce){.ml-page *{transition:none!important}.ml-page .ml-mk__pulse{animation:none;opacity:0}}
"""

JS = r"""<script>
(function(){
if(window.mlInit)return;window.mlInit=1;
var root=document.querySelector('.ml-page');if(!root)return;
/* smooth same-page scrolling (D6), clear of the admin bar */
root.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#ml-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});});
/* FAQ: all closed on load, one open at a time (D7) */
var faqs=root.querySelectorAll('details.ml-faq');faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
/* catalogue: one area open at a time (the first on load) */
var areas=[].slice.call(root.querySelectorAll('.ml-area'));
function setOpen(o,on){o.classList.toggle('is-open',on);o.querySelector('.ml-area__bar').setAttribute('aria-expanded',on?'true':'false');o.querySelector('.ml-area__p').hidden=!on;}
areas.forEach(function(ar){var b=ar.querySelector('.ml-area__bar');b.addEventListener('click',function(){var open=b.getAttribute('aria-expanded')!=='true';
 areas.forEach(function(o){setOpen(o,o===ar&&open);});});});
/* catalogue search: every word must match a course's name, line or area; matching areas open, the rest hide; cleared → the accordion as it was */
var q=root.querySelector('#ml-q');
if(q){var x=root.querySelector('.ml-search__x'),st=root.querySelector('.ml-search__s'),nr=root.querySelector('.ml-nores'),saved=null;
 var norm=function(t){return (t||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/&/g,' and ').replace(/[^a-z0-9]+/g,' ').trim();};
 areas.forEach(function(ar){var an=ar.querySelector('.ml-area__n').textContent;ar._cnt=ar.querySelector('.ml-count');ar._c0=ar._cnt?ar._cnt.textContent:'';
  ar._items=[].slice.call(ar.querySelectorAll('.ml-ccs>li')).map(function(li){return [li,' '+norm(li.textContent+' '+an)];});});
 var run=function(){var v=norm(q.value),terms=v?v.split(' '):[];x.hidden=!q.value;
  if(!terms.length){areas.forEach(function(ar){ar.hidden=false;ar._items.forEach(function(it){it[0].hidden=false;});if(ar._cnt)ar._cnt.textContent=ar._c0;});
   if(saved){areas.forEach(function(ar,i){setOpen(ar,saved[i]);});saved=null;}st.textContent='';nr.hidden=true;return;}
  if(!saved)saved=areas.map(function(ar){return ar.classList.contains('is-open');});
  var total=0,shown=0;
  areas.forEach(function(ar){var n=0;ar._items.forEach(function(it){var ok=terms.every(function(t){return it[1].indexOf(t)>-1;});it[0].hidden=!ok;if(ok)n++;});
   ar.hidden=!n;if(ar._cnt)ar._cnt.textContent=n+(n===1?' match':' matches');setOpen(ar,n>0);total+=n;if(n)shown++;});
  st.textContent=total?total+(total===1?' course':' courses')+' in '+shown+(shown===1?' area':' areas'):'';
  nr.hidden=!!total;if(!total)nr.querySelector('.ml-nores__q').textContent=q.value.trim();};
 q.addEventListener('input',run);x.addEventListener('click',function(){q.value='';run();q.focus();});
 q.addEventListener('keydown',function(e){if(e.key==='Escape'&&q.value){q.value='';run();}});}
/* the map: a pin and its city chip light up together (hover, focus, tap) */
var mks=[].slice.call(root.querySelectorAll('.ml-mk')),chips=[].slice.call(root.querySelectorAll('.ml-place__c [data-city]')),pinned=null;
var hot=function(c){mks.concat(chips).forEach(function(el){el.classList.toggle('is-hot',!!c&&el.getAttribute('data-city')===c);});};
mks.concat(chips).forEach(function(el){var c=el.getAttribute('data-city');
 el.addEventListener('mouseenter',function(){hot(c);});el.addEventListener('mouseleave',function(){hot(pinned);});
 el.addEventListener('focus',function(){hot(c);});el.addEventListener('blur',function(){hot(pinned);});
 el.addEventListener('click',function(){pinned=pinned===c?null:c;hot(pinned);});
 el.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pinned=pinned===c?null:c;hot(pinned);}});});
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')

# ---------------------------------------------------------------- the colour functions kti_mother reads (a Qatar corporate mother page, later):
# the reference stylesheet's named colours → the Qatar palette (DESIGN.md → Build values)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)
def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))
FIXED = {"#0f2922": "#141b3f", "#0f2821": "#141b3f", "#1d2a27": "#141b3f", "#3b4d44": "#2b3044", "#4f645a": "#4a5063",
         "#4d6258": "#4a5063", "#56625f": "#4a5063", "#64796e": "#5a6072", "#6e8378": "#5a6072", "#91a49a": "#8a8fa0",
         "#5c7a34": "#7a1737", "#c98a26": "#c9962b", "#6d4c6e": "#6b3fb8", "#2f7d6d": "#0e6e87", "#a8432f": "#7a1737", "#24584a": "#7a1737"}
def recolour_hex(h):
    h = h.lower()
    if h in FIXED:
        return FIXED[h]
    r, g, b = _hex(h)
    hue, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hue *= 360
    if sat < .05 or 180 < hue < 260:
        return h
    if 140 <= hue <= 175:                       # deep greens → maroon
        return _out(_hls(340, light * .95, min(.8, sat * 1.5)))
    if hue < 30 and light < .6:                 # rust → maroon
        return _out(_hls(340, min(light, .33), .68))
    if 30 <= hue <= 50 and light < .8:          # gold stays gold
        return _out(_hls(40, light, .65))
    if hue <= 50:                               # creams → the warm white
        return _out(_hls(20, max(light, .95), min(sat, .4) * .5))
    return h
def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"

# ---------------------------------------------------------------- write (Avada: one Code Block, one wrapper, the in-page footer)
CSS = ks.base_css(X, VARS, ROT, fonts=("Inter", "Plus Jakarta Sans")) + NG.replace("@@PATW@@", pat("#fff")).replace("@@PATN@@", pat("#141B3F")) + ks.footer_css(X, "#7A1737", "#62203B")
body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", "".join(H[:-1]), flags=re.S)   # the page without the footer
assert "lunch" not in body.lower(), "no Lunch & Learn anywhere (user, 2026-12-15, Q1)"
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != COUNTRY and os.path.isdir(os.path.join(ROOT, "countries", d))]
assert not [o for o in OTHERS if re.search(rf"\b{o}\b", body)], "another country's name"
assert not re.search(r"\d{2,3}[+%]|\b\d{1,3},\d{3}\+", re.sub(r"<[^>]+>", " ", body)), "a statistic (none published)"
n = ks.write_page(OUT, X, CSS, H, JS, FONTS)
print(f"{OUT}: {os.path.getsize(OUT)} bytes · {len(H)} blocks ({', '.join(ORDER)} + footer)")
