#!/usr/bin/env python3
"""Costa Rica · Leadership mother page ("Leadership Training Courses in Costa Rica", products/motherpages-leadership).

  python3 -I countries/Costa-Rica/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/costa-rica-motherpages-leadership.html

Stage 2, 2026-12-16. From the starter (products/motherpages-leadership/tools/starter-build.py) by way of the closest
finished builder of the same mock-up family: Portugal's Stage 2 builder (git 35e3015; its mock-ups have the same 21
sections and card shapes as Costa Rica's), its section code and CSS layers kept (classes cr-, was pt-) and recoloured,
then changed as the section map says (approved 2026-12-16, user: "section map approved", every default):
- the LOOK (DESIGN.md → Look, Q1): every section's layout from the Costa Rica mock-ups (templates/sections/), Nigeria's
  finish (card radius and shadow, buttons, spacing, table, accordion and FAQ mechanics) in the Costa Rica palette (deep
  green, the five accents leaf · sky · orange · purple · magenta), Plus Jakarta Sans + Inter, a pale-green eyebrow pill
  over each H2, solid tag pills, full-width square sections in their own light tones (U37, U38), a LIGHT hero (photo on
  the right fading into the page, 4 white fact tiles), pale-mint card bands, the deep-green CTA over a photo; the
  signature motif: the mock-ups' rolling green hills (inline SVG, behind the content: hero foot, §9 band, CTA; U24).
  Icons: SVG Style D (shared/icons, kti_cardart), two tones of the card's accent; arrows and chevrons stay line glyphs.
- the WORDS: the checklist's 21 sections in its order, the live page 7330's facts (42 linked courses, online & face to
  face, half a day to five days), DOMAIN.md (35 places, the Contact page's reply time), then the mock-ups' wording
  (their statistics, reviewers and case-study results dropped); 3 knowlesti.sg reviews word for word (Q3).
- NO enquiry form or section: every enquiry button opens the Contact page (/contact/ on this site) in a new tab.
  Elementor: ONE HTML widget, the wrapper with data-site-footer (the site's own footer is the global KTI footer).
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
CONTACT = SITE + "/contact/"   # every enquiry button: the Contact page (page 194), new tab; /contact-us/ is a 404 here
CITIES = [re.sub(r"\s*\(.*?\)", "", c).strip() for c in S.field("cities").split("): ", 1)[1].split(",")]
assert len(CITIES) == 35, CITIES
REF = os.path.join(ROOT, "products", "motherpages-leadership", "reference", "afghanistan-reference.html")
ext = kb.ext
VARS = kb.design(HERE)["VARS"]
TONE = {t: VARS[t] for t in ("leaf", "sky", "orange", "purple", "magenta")} | {"deep": VARS["deep"]}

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
assert N == 42 and len(AREAS) == 6, (N, len(AREAS))
C = COURSES.__getitem__
REL = {"Team Building": "/team-building-training-course-in-costa-rica/",                     # §19: real course pages of the
       "Communication Skills for Business Executives": "/communication-skills-for-business-executives-training-course-in-costa-rica/",
       "Change Management Skills": "/change-management-skills-training-course-in-costa-rica/",   # domain (the corporate hub 176's
       "Conflict Resolution in the Workplace": "/conflict-resolution-in-the-workplace-training-course-in-costa-rica/",  # links,
       "Strategic Thinking Skills": "/strategic-thinking-skills-training-course-in-costa-rica/",  # read 2026-12-16)
       "Handling Pressure": "/handling-pressure-training-course-in-costa-rica/"}

# ---------------------------------------------------------------- photos (stand-ins: section-map.md → Photos)
# 2026-12-16 (Stage 2): every real photo in the Media Library is already on a public page (the child pages, the Customized,
# About and Contact pages); none is on the home page or a mother page. So the stand-ins come from child pages, until Stage 4:
PHOTOS = {"IMG-01": ("2026/11/21st-century-skills-costa-rica-workshop-la-sabana.webp", 8222, 1672, 941),     # §1 hero (course page)
          "IMG-02": ("2026/11/21st-century-skills-costa-rica-san-jose-business-district.webp", 8227, 1122, 1402),  # §11 San José
          "BG-01": ("2026/11/21st-century-skills-costa-rica-manuel-antonio-coast.webp", 8228, 2000, 667)}      # §21 CTA backdrop
# §16: the knowlesti.sg reviewers' logos, already in this site's Media Library (200 × 200)
LOGO = {"Singapore Institute of Management": ("2026/11/singapore-institute-of-management_Logo.webp", 8188, 200, 200),
        "Global PSA": ("2026/11/Global-PSA_Logo.webp", 8179, 200, 200),
        "FrieslandCampina Development Centre AMEA Pte Ltd": ("2026/11/FrieslandCampina_Logo.webp", 8177, 200, 200)}


def pic(slot, pos="center", hero=False, cls="klw-img"):
    """A photo slot (D11: a 1×1 GIF on phones, so it is not downloaded there). Stand-in: data-standin."""
    src, mid, w, h = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


# ---------------------------------------------------------------- icons: line icons, as the reference (24×24)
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
 "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>',
 "zap": '<path d="M13 2L3 14h9l-1 8 10-12h-9z"/>',
 "flag": '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><path d="M4 22v-7"/>',
 "headset": '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/>',
 "fingerprint": '<path d="M12 10a2 2 0 0 0-2 2c0 1.02-.1 2.51-.26 4"/><path d="M14 13.12c0 2.38 0 6.38-1 8.88"/><path d="M17.29 21.02c.12-.6.43-2.3.5-3.02"/><path d="M2 12a10 10 0 0 1 18-6"/><path d="M2 16h.01"/><path d="M21.8 16c.2-2 .131-5.354 0-6"/><path d="M5 19.5C5.5 18 6 15 6 12a6 6 0 0 1 .34-2"/><path d="M8.65 22c.21-.66.45-1.32.57-2"/><path d="M9 6.8a6 6 0 0 1 9 5.2v2"/>',
 "help": '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
 "megaphone": '<path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1z"/><path d="M15 8a5 5 0 0 1 0 8M18 5a9 9 0 0 1 0 14"/>',
 "db": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 "tools": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
 "scale": '<path d="M12 3v18M7 21h10M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/>',
 "binoc": '<circle cx="6" cy="16" r="4"/><circle cx="18" cy="16" r="4"/><path d="M10 16h4M3 13l2.5-8h3L10 13M21 13l-2.5-8h-3L14 13"/>',
 "sliders": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
 "signpost": '<path d="M12 2v20M9 22h6"/><path d="M5 5h12l3 3-3 3H5z"/><path d="M19 13H8l-3 3 3 3h11z"/>',
 "network": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M12 7.5v4M12 11.5l-5.2 5.4M12 11.5l5.2 5.4"/>',
 "factory": '<path d="M2 20h20V9l-6 4V9l-6 4V4H4z"/><path d="M7 16h2M12 16h2M17 16h2"/>',
}


# the featured cards' banner icons (Tweaks 4, user 2026-12-02: "find better SVG icons … You may search through online"):
# Phosphor Icons, duotone weight (https://phosphoricons.com, @phosphor-icons/core 2.1.1, MIT licence, © 2023 Phosphor
# Icons), the duotone layer in amber, the outline in white
BIG = {
 "found": '<path d="M240,56V184a16,16,0,0,1-16,16H72V152h56V104h56V56Z" fill="#F2B33D"/><path d="M248,56a8,8,0,0,1-8,8H192v40a8,8,0,0,1-8,8H136v40a8,8,0,0,1-8,8H80v40a8,8,0,0,1-8,8H16a8,8,0,0,1,0-16H64V152a8,8,0,0,1,8-8h48V104a8,8,0,0,1,8-8h48V56a8,8,0,0,1,8-8h56A8,8,0,0,1,248,56Z"/>',
 "mgr": '<path d="M168,144a40,40,0,1,1-40-40A40,40,0,0,1,168,144ZM64,56A32,32,0,1,0,96,88,32,32,0,0,0,64,56Zm128,0a32,32,0,1,0,32,32A32,32,0,0,0,192,56Z" fill="#F2B33D"/><path d="M244.8,150.4a8,8,0,0,1-11.2-1.6A51.6,51.6,0,0,0,192,128a8,8,0,0,1,0-16,24,24,0,1,0-23.24-30,8,8,0,1,1-15.5-4A40,40,0,1,1,219,117.51a67.94,67.94,0,0,1,27.43,21.68A8,8,0,0,1,244.8,150.4ZM190.92,212a8,8,0,1,1-13.85,8,57,57,0,0,0-98.15,0,8,8,0,1,1-13.84-8,72.06,72.06,0,0,1,33.74-29.92,48,48,0,1,1,58.36,0A72.06,72.06,0,0,1,190.92,212ZM128,176a32,32,0,1,0-32-32A32,32,0,0,0,128,176ZM72,120a8,8,0,0,0-8-8A24,24,0,1,1,87.24,82a8,8,0,1,0,15.5-4A40,40,0,1,0,37,117.51,67.94,67.94,0,0,0,9.6,139.19a8,8,0,1,0,12.8,9.61A51.6,51.6,0,0,1,64,128,8,8,0,0,0,72,120Z"/>',
 "comm": '<path d="M240,120a40,40,0,0,1-40,40H160V80h40A40,40,0,0,1,240,120Z" fill="#F2B33D"/><path d="M248,120a48.05,48.05,0,0,0-48-48H160.2c-2.91-.17-53.62-3.74-101.91-44.24A16,16,0,0,0,32,40V200a16,16,0,0,0,26.29,12.25c37.77-31.68,77-40.76,93.71-43.3v31.72A16,16,0,0,0,159.12,214l11,7.33A16,16,0,0,0,194.5,212l11.77-44.36A48.07,48.07,0,0,0,248,120ZM48,199.93V40h0c42.81,35.91,86.63,45,104,47.24v65.48C134.65,155,90.84,164.07,48,199.93Zm131,8,0,.11-11-7.33V168h21.6ZM200,152H168V88h32a32,32,0,1,1,0,64Z"/>',
 "coach": '<path d="M138.54,149.46C106.62,96.25,149.18,43.05,239.63,48.37,245,138.82,191.75,181.39,138.54,149.46ZM16.26,88.26c-3.8,64.61,34.21,95,72.21,72.21C111.27,122.47,80.87,84.46,16.26,88.26Z" fill="#F2B33D"/><path d="M247.63,47.89a8,8,0,0,0-7.52-7.52c-51.76-3-93.32,12.74-111.18,42.22-11.8,19.48-11.78,43.16-.16,65.74a71.37,71.37,0,0,0-14.17,26.95L98.33,159c7.82-16.33,7.52-33.36-1-47.49C84.09,89.73,53.62,78,15.79,80.27a8,8,0,0,0-7.52,7.52c-2.23,37.83,9.46,68.3,31.25,81.5A45.82,45.82,0,0,0,63.44,176,54.58,54.58,0,0,0,87,170.33l25,25V224a8,8,0,0,0,16,0V194.51a55.61,55.61,0,0,1,12.27-35,73.91,73.91,0,0,0,33.31,8.4,60.9,60.9,0,0,0,31.83-8.86C234.89,141.21,250.67,99.65,247.63,47.89ZM86.06,146.74l-24.41-24.4a8,8,0,0,0-11.31,11.31l24.41,24.41c-9.61,3.18-18.93,2.39-26.94-2.46C32.47,146.31,23.79,124.32,24,96c28.31-.25,50.31,8.47,59.6,23.81C88.45,127.82,89.24,137.14,86.06,146.74Zm111.06-1.36c-13.4,8.11-29.15,8.73-45.15,2l53.69-53.7a8,8,0,0,0-11.31-11.32L140.65,136c-6.76-16-6.15-31.76,2-45.15,13.94-23,47-35.8,89.33-34.83C232.94,98.34,220.14,131.44,197.12,145.38Z"/>',
 "change": '<path d="M216,128a88,88,0,1,1-88-88A88,88,0,0,1,216,128Z" fill="#F2B33D"/><path d="M224,48V96a8,8,0,0,1-8,8H168a8,8,0,0,1,0-16h28.69L182.06,73.37a79.56,79.56,0,0,0-56.13-23.43h-.45A79.52,79.52,0,0,0,69.59,72.71,8,8,0,0,1,58.41,61.27a96,96,0,0,1,135,.79L208,76.69V48a8,8,0,0,1,16,0ZM186.41,183.29a80,80,0,0,1-112.47-.66L59.31,168H88a8,8,0,0,0,0-16H40a8,8,0,0,0-8,8v48a8,8,0,0,0,16,0V179.31l14.63,14.63A95.43,95.43,0,0,0,130,222.06h.53a95.36,95.36,0,0,0,67.07-27.33,8,8,0,0,0-11.18-11.44Z"/>',
 "strat": '<path d="M104,188a28,28,0,1,1-28-28A28,28,0,0,1,104,188Z" fill="#F2B33D"/><path d="M76,152a36,36,0,1,0,36,36A36,36,0,0,0,76,152Zm0,56a20,20,0,1,1,20-20A20,20,0,0,1,76,208ZM42.34,106.34,56.69,92,42.34,77.66A8,8,0,0,1,53.66,66.34L68,80.69,82.34,66.34A8,8,0,0,1,93.66,77.66L79.31,92l14.35,14.34a8,8,0,0,1-11.32,11.32L68,103.31,53.66,117.66a8,8,0,0,1-11.32-11.32Zm187.32,96a8,8,0,0,1-11.32,11.32L204,199.31l-14.34,14.35a8,8,0,0,1-11.32-11.32L192.69,188l-14.35-14.34a8,8,0,0,1,11.32-11.32L204,176.69l14.34-14.35a8,8,0,0,1,11.32,11.32L215.31,188Zm-45.19-89.51c-6.18,22.33-25.32,41.63-46.53,46.93A8.13,8.13,0,0,1,136,160a8,8,0,0,1-1.93-15.76c15.63-3.91,30.35-18.91,35-35.68,3.19-11.5,3.22-29-14.71-46.9L152,59.31V80a8,8,0,0,1-16,0V40a8,8,0,0,1,8-8h40a8,8,0,0,1,0,16H163.31l2.35,2.34C183.9,68.59,190.58,90.78,184.47,112.83Z"/>',
}
def BIGI(k, size=64):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 256 256" fill="#fff" aria-hidden="true">{BIG[k]}</svg>')


def I(name, size=22):
    """a line glyph (24×24): the links' arrows, the chevrons, the quote mark; every other icon is Style D (LI)"""
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')


# ---------------------------------------------------------------- Style D icons (shared/icons, kti_cardart; LEADERSHIP-PAGE.md → Defaults 13)
# g = the icon (the card's accent), g2 = its second tone (the accent lightened), d = the cut-outs (the colour behind).
# The library has no tick: drawn here in its style (a filled disc, the tick cut out).
def _mix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * t + int(b[i:i + 2], 16) * (1 - t)):02X}" for i in (0, 2, 4))
def _i_tick(g, g2, d):
    return (f'<circle cx="50" cy="50" r="46" fill="{g}"/>'
            f'<path d="M29 51l14 14 29-30" fill="none" stroke="{d}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
def LI(name, size=24, g="currentColor", g2=None, d="#fff"):
    body = _i_tick(g, g2, d) if name == "tick" else ca.ICONS[name](g, g2 or g, d)
    return f'<svg class="cr-li" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">{body}</svg>'
def SD(name, t, size=24, d="#fff"):
    """a library icon in a tone: the accent and its lighter second tone"""
    g = TONE[t]
    return LI(name, size, g, _mix(g, "#FFFFFF", .55), d)


TV = {"leaf": "crleaf", "sky": "crsky", "orange": "crorange", "purple": "crpurple", "magenta": "crmagenta", "deep": "crdeep"}
def cv(t):
    return f' style="--c:var(--{TV[t]})"'
def bic(icon, t, size=26, d="#fff"):
    """the mock-ups' icon: a bare Style D glyph in its colours (no tile)"""
    return f'<span class="cr-ic"{cv(t)}>{SD(icon, t, size, d)}</span>'
gic = bic
def head(eye, h2, lead=None):
    """the section head: the pale-green eyebrow pill (DESIGN.md → Section heads), the mock-ups' H2, the intro"""
    return (f'<div class="klw-head cr-head"><p class="cr-eye">{eye}</p><h2>{h2}</h2>' + (f'<p class="klw-lead">{lead}</p>' if lead else "") + "</div>")
def tag(text, t, up=False):
    return f'<span class="cr-tag{" cr-tag--up" if up else ""}"{cv(t)}>{text}</span>'
def link(href, text, cls, tone=None):
    a = ext(href, text, cls)
    return a.replace("<a ", f"<a{cv(tone)} ", 1) if tone else a
def btn(href, text, cls="klw-gband__btn"):
    return f'<a class="{cls}" href="{href}">{text}</a>' if href.startswith("#") else ext(href, text, cls)
def hills(cls="cr-hills"):
    """the signature motif: three rolling green hills, behind the content (U24: no height of its own)"""
    return (f'<svg class="{cls}" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            '<path d="M0 70C140 30 260 28 400 58S660 104 820 70 1120 18 1280 40 1400 70 1440 64V120H0Z" fill="#BFE3C6" opacity=".55"/>'
            '<path d="M0 92C170 60 330 64 480 84S760 112 940 88 1220 54 1440 82V120H0Z" fill="#8CCB97" opacity=".55"/>'
            '<path d="M0 108C200 92 380 96 560 106S900 118 1080 104 1320 96 1440 106V120H0Z" fill="#4FA65E" opacity=".45"/></svg>')
def gband(icon, title, line, text, href, hill=False):
    """a pale-mint card band (D8, U38: on the content width, 16px corners): a green icon, the title + line, the deep-green button"""
    return (f'<div class="klw-gband cr-band{" cr-band--hills" if hill else ""}"><div class="klw-gband__in">'
            + (hills("cr-hills cr-hills--band") if hill else "")
            + f'<span class="klw-gband__ic">{SD(icon, "leaf", 44, "#EAF5EC")}</span>'
            f'<span class="klw-gband__t"><b>{title}</b>{line}</span>{btn(href, f'{text} {I("arrow", 18)}')}</div></div>')
def crow(lead, line, text=None, href=None):
    """the plain centred row where a band would sit next to another band's section (U39)"""
    return (f'<div class="cr-row"><p><b>{lead}</b> {line}</p>' + (btn(href, f'{text} {I("arrow", 18)}', "klw-gband__btn") if text else "") + "</div>")
LV = {"Foundation": "f", "Intermediate": "i", "Advanced": "a"}
LVT = {"Foundation": "leaf", "Intermediate": "sky", "Advanced": "purple"}
def lvchip(lv, word=""):
    return f'<span class="cr-lv cr-lv--{LV[lv]}">{lv}{word}</span>'

def tl(s):
    """a title on two lines (Tweaks 3, user: every card header 2 lines): 'Setting|Direction' → one block per line"""
    a, b = s.split("|")
    return f'<span class="cr-l">{a}</span> <span class="cr-l">{b}</span>'

H1 = []
H = H1
def sec(sid, body, cls="klw-sec", wrap=True):
    H.append(f'<section id="ml-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ §1 HERO (1-s01–s02): light, copy left, the photo right fading into the page, 4 white fact tiles, the hills along the foot
htiles = [("book", "purple", f"{N} Courses", "across 6 capability areas"), ("people", "orange", "All Levels", "Foundation to Advanced"),
          ("monitor", "sky", "3 Formats", "Onsite / Virtual / Blended"), ("gears", "leaf", "Customised", "to your organisation")]
sec("hero", f'''<div class="cr-hero__ph" data-img="IMG-01">{pic("IMG-01", "50% 40%", hero=True)}</div>{hills("cr-hills cr-hills--hero")}
<div class="klw-wrap cr-hero__in"><div class="cr-hero__copy"><p class="cr-eye cr-eye--hero">Leadership training in {COUNTRY}</p>
<h1 id="ml-h1"><span class="ml-l">Leadership Training</span> <span class="ml-l">Courses in {COUNTRY}</span></h1>
<p class="cr-hero__sub">Build better leaders. Drive real business results.</p>
<p class="cr-hero__p">Practical, workplace-focused leadership training for organisations in {COUNTRY}, from first-time supervisors to senior leaders: communication, coaching, team leadership, strategy and change. Onsite across {COUNTRY} or live online.</p>
<div class="cr-btns"><a class="cr-btn cr-btn--fill" href="#ml-catalogue">Browse All Courses</a>{ext(CONTACT, "Help Me Choose a Course", "cr-btn cr-btn--line")}</div></div>
<ul class="cr-htiles">{"".join(f'<li{cv(t)}>{SD(i, t, 40)}<span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in htiles)}</ul></div>''',
    "klw-sec cr-hero", wrap=False)

# ================================================================ §2 WHAT IS (Tweaks 1, user 2026-12-16: "I don't like the look and layout of Why Leadership Training. Just refer
# to how Qatar does it"): Qatar's layout (countries/Qatar/motherpages-leadership/build-page.py §2) in the Costa Rica look: copy left, 2 × 2
# capability cards right (icon chip, title, line); under both the facts panel (a tinted panel with a green-to-orange top line, 6 one-line mini-cards
# 3 × 2, each icon in a pastel chip, as Qatar's after its Tweaks 2); the centred course-count link. Was (Stage 2): 4 capability tiles + 6 fact cards right, a pale-blue strip.
CTINT = {"leaf": "#EAF6EB", "sky": "#E6F1FB", "orange": "#FDEFE4", "purple": "#F3ECFA", "magenta": "#FBEFF6"}
def chip(icon, t, cls):
    return f'<span class="{cls}" style="background:{CTINT[t]}">{SD(icon, t, 28, CTINT[t])}</span>'
caps = [("compass", "leaf", "Lead Yourself", "Set priorities, manage pressure and build confidence."),
        ("people", "sky", "Lead a Team", "Delegate well and keep performance on track."),
        ("plant", "orange", "Develop Others", "Coach through better questions and useful feedback."),
        ("cycle", "purple", "Lead Change", "Guide people through uncertainty and change.")]
facts = [("people", "leaf", "Best for", "Managers and team leaders"),
         ("target", "sky", "Common goals", "Capability and performance"),
         ("layers", "orange", "Learning levels", "Foundation to Advanced"),
         ("calendar", "purple", "Typical duration", "Half a day to five days"),
         ("monitor", "magenta", "Delivery options", "Onsite, virtual or blended"),
         ("gears", "leaf", "Customisation", "Your goals and industry")]
sec("what", f'''<div class="cr-what"><div class="cr-what__txt">{head("Why leadership training", "What Leadership Training Actually Helps Organisations Do")}
<p>Leadership training builds the judgement, communication and people skills needed to lead with confidence and deliver results.</p>
<p>It supports first-time supervisors, experienced managers and senior leaders, with practical skills that can be applied immediately at work.</p>
<p>The goal is simple: to develop leaders who can engage teams, drive performance and lead positive change in organisations across {COUNTRY}.</p></div>
<ul class="cr-caps">{"".join(f'<li class="klw-card cr-cap"{cv(t)}>{chip(i, t, "cr-tile")}<h3>{a}</h3><p>{b}</p></li>' for i, t, a, b in caps)}</ul></div>
<ul class="cr-facts">{"".join(f'<li{cv(t)}>{chip(i, t, "cr-fi")}<span><b>{a}</b>{b}</span></li>' for i, t, a, b in facts)}</ul>
<p class="cr-more"><a href="#ml-catalogue">Available courses: {N} courses across {len(AREAS)} capability areas {I("chev", 18)}</a></p>''')

# ================================================================ §3 PROBLEMS (1-s04): 6 cards (bare icon left · solid tag · problem · line · one real course) + the card band
probs = [("people", "leaf", "Start", "New managers are struggling to step up.", "Build the confidence and core skills to lead effectively.", "Leadership Skills for New Managers"),
         ("target", "orange", "Manage", "Work is not being delegated effectively.", "Learn to delegate, empower and develop team ownership.", "Delegation and Empowerment"),
         ("chart", "purple", "Develop", "Team members are not growing or taking initiative.", "Create a culture of development and continuous learning.", "Coaching and Mentoring Skills"),
         ("chat", "sky", "Influence", "It’s hard to get buy-in and influence others.", "Strengthen communication, influence and stakeholder management.", "Leadership and Influence"),
         ("trophy", "orange", "Perform", "Performance issues are not being addressed early.", "Build the skills to set expectations, follow up and give feedback.", "Leading High-Performance Teams"),
         ("rocket", "magenta", "Transform", "The team is finding change difficult to adapt to.", "Lead change with clarity, confidence and a people-focused approach.", "Change Management and Leadership")]
def prob(i, t, g, p, l, c):
    return (f'<li class="klw-card cr-prob"{cv(t)}>{bic(i, t, 44)}{tag(g, t, up=True)}<h3>{p}</h3><p>{l}</p>'
            + ext(C(c)["url"], f'<span>View relevant course</span> {I("arrow", 16)}', "cr-go cr-prob__go").replace("<a ", f'<a title="{c} Training Course in {COUNTRY}" ', 1) + "</li>")
sec("problems", head("Common challenges", "Start With the Problem You Can Already See", "Pick the challenge that sounds most like your team, and start with the course built for it.")
    + '<ul class="cr-g3 cr-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("chat", "Not sure which course is right?", "Tell us your goal and we’ll recommend the best option for your team.", "Get a Recommendation", CONTACT))

# ================================================================ §4 FEATURED (2-s01): 6 cards (icon · tag · course · line; audience | level; View course)
feat = [("plant", "leaf", "Foundation", "Foundations of Leadership", "Build essential leadership skills to lead with confidence.", "New &amp; aspiring leaders"),
        ("chat", "sky", "Communication", "Leadership Communication", "Communicate with clarity, credibility and impact.", "Managers"),
        ("target", "magenta", "Strategy", "Strategic Leadership", "Think longer-term, make better decisions and drive results.", "Senior leaders"),
        ("cycle", "orange", "Change", "Change Management and Leadership", "Lead change effectively and bring people on the journey.", "Managers &amp; leaders"),
        ("people", "leaf", "Inclusive", "Inclusive Leadership", "Build an inclusive, respectful and high-performing team culture.", "All leaders"),
        ("monitor", "purple", "Digital", "Leadership in Digital Transformation", "Lead people and teams through digital change with confidence.", "Managers &amp; senior leaders")]
def fcard(i, t, g, c, l, a):
    inner = (f'{bic(i, t, 52)}{tag(g, t, up=True)}<b class="cr-fc__t">{c}</b><small class="cr-fc__l">{l}</small>'
             f'<span class="cr-fc__m"><span>{SD("id-badge", t, 18)}{a}</span><span>{SD("column-chart", LVT[C(c)["level"]], 18)}{C(c)["level"]}</span></span>'
             f'<span class="cr-go cr-fc__go">View Course {I("arrow", 16)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card cr-fc", t) + "</li>"
sec("featured", head("Start here", "Featured Leadership Courses", f"Six of our most requested leadership courses in {COUNTRY}, from first-time leaders to senior teams.")
    + '<ul class="cr-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ §5 CATALOGUE (2-s02): the accordion (the open bar deep green, course cards 4 across; one open at a time)
AREA_IC = [("layers", "leaf"), ("people", "sky"), ("target", "magenta"), ("lifebuoy", "orange"), ("handshake", "purple"), ("org-chart", "purple")]
assert len(AREA_IC) == len(AREAS)
# Tweaks 6 (user, 2026-12-16: "Add an SVG banner since the card itself looks too empty"): each course card gets the related
# cards' light pastel banner (kti_cardart, waves) in its area's colour, an icon drawn for each course (CC_ICON)
CC_ICON = {'Foundations of Leadership': 'book',
           'Transitioning to Leadership': 'ladder',
           'Leadership Skills for New Managers': 'id-badge',
           'Building Your Leadership Identity': 'fingerprint',
           'Team Building for New Leaders': 'puzzle',
           'Time Management for Leaders': 'hourglass',
           'Mindful Leadership': 'mindset',
           'Short Half Day Leadership': 'clock',
           'Leading High-Performance Teams': 'rocket',
           'Delegation and Empowerment': 'handshake',
           'Leadership Communication': 'chat',
           'Leadership and Influence': 'megaphone',
           'Coaching and Mentoring Skills': 'plant',
           'Conflict Resolution for Leaders': 'scales',
           'Leading Remote Teams': 'monitor',
           'Strategic Leadership': 'chess',
           'Transformational Leadership': 'magic-wand',
           'Innovation and Leadership': 'bulb',
           'Leadership in Digital Transformation': 'cloud',
           'Leadership in Sustainable Business': 'wind-turbine',
           'Intensive 5 Full Days Leadership Mastery': 'trophy',
           'Change Management and Leadership': 'cycle',
           'Adaptive Leadership': 'compass',
           'Crisis Leadership': 'lifebuoy',
           'Leadership in Crisis Management': 'shield-alert',
           'Inclusive Leadership': 'people',
           'Leadership in Diversity and Inclusion': 'network',
           'Cross-Cultural Leadership': 'globe',
           'Women Leadership': 'star',
           'Ethical Leadership': 'shield-check',
           'Leadership Training for Sales Managers': 'price-tag',
           'Leadership in Marketing': 'target',
           'Leadership in Human Resources': 'org-chart',
           'Leadership in IT': 'database',
           'Leadership in Finance': 'calculator',
           'Leadership in Operations Management': 'gears',
           'Leadership in Healthcare Administration': 'stethoscope',
           'Leadership in Education Administration': 'cap',
           'Leadership in Nonprofit Management': 'heart',
           'Leadership in Retail Management': 'storefront',
           'Leadership in Sports Management': 'medal',
           'Leadership in Creative Industries': 'palette'}   # each course its own library icon (the suggestion gave every "leadership" title a crown)
assert set(CC_ICON) == set(COURSES) and all(v in ca.ICONS for v in CC_ICON.values())
CC_N = [0]
def ccourse(c, t, ai):
    # Tweaks 7 (user, 2026-12-16: "increase the height of the SVG banner. Please use a simple banner"): a plain tint of the
    # area's colour with the course's icon (no scene), 120px high
    lo, hi = _mix(TONE[t], "#FFFFFF", .10), _mix(TONE[t], "#FFFFFF", .22)
    art = (f'<span class="cr-ban" style="background:linear-gradient(160deg,{hi} 0,{lo} 100%)">'
           f'{LI(CC_ICON[c["name"]], 64, TONE[t], _mix(TONE[t], "#FFFFFF", .55), _mix(TONE[t], "#FFFFFF", .16))}</span>')
    return ("<li>" + ext(c["url"], f'{art}<span class="cr-cc__b"><b>{c["name"]}</b><small>{c["line"]}</small><em>View Course {I("arrow", 16)}</em></span>', "klw-card cr-cc")
            .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}"{cv(t)} ', 1) + "</li>")
acc = "".join(f'''<div class="cr-acc__it{" is-open" if k == 0 else ""}"{cv(t)}><h3 class="cr-acc__hh"><button type="button" class="cr-acc__h" aria-expanded="{"true" if k == 0 else "false"}" aria-controls="ml-area{k + 1}"><span class="cr-acc__ic"><span class="cr-acc__off">{SD(i, t, 30)}</span><span class="cr-acc__on">{LI(i, 30, "#FFFFFF", "#9FD8B4", "#00543E")}</span></span><span class="cr-acc__t">{a["name"]}</span><span class="cr-acc__n">{len(a["courses"])} Courses</span><span class="cr-acc__chev">{I("chev", 22)}</span></button></h3>
<div class="cr-acc__p" id="ml-area{k + 1}" role="region"{"" if k == 0 else " hidden"}><p class="cr-acc__line">{a["line"]}</p><ul class="cr-acc__g">{"".join(ccourse(c, t, i) for c in a["courses"])}</ul></div></div>'''
              for k, (a, (i, t)) in enumerate(zip(AREAS, AREA_IC)))
sec("catalogue", head("Full catalogue", "Browse the Full Leadership Catalogue", f"All {N} leadership courses we run in {COUNTRY}, in {len(AREAS)} capability areas. Open an area to see its courses.")
    + f'<div class="cr-acc">{acc}</div>')

# ================================================================ §6 PATHWAYS (2-s03): 3 tinted cards (icon + title · line · 3 numbered real courses with level · the pathway foot bar) + the level guide + a centred row (U39)
paths = [("id-badge", "leaf", "f", "New and Aspiring Leaders", "For those stepping into a leadership role or looking to build a strong foundation.", "Foundation Pathway",
          ["Foundations of Leadership", "Transitioning to Leadership", "Leadership Skills for New Managers"]),
         ("people", "sky", "i", "Established Managers", "For current managers who want to strengthen their leadership and people skills.", "Manager Pathway",
          ["Leadership Communication", "Delegation and Empowerment", "Coaching and Mentoring Skills"]),
         ("crown", "purple", "a", "Senior Leaders and Executives", "For senior leaders who need to lead change, drive strategy and develop future leaders.", "Executive Pathway",
          ["Strategic Leadership", "Transformational Leadership", "Adaptive Leadership"])]
PATH_TINT = {"f": "#EAF6EB", "i": "#E6F1FB", "a": "#F6EAF8"}
def path(i, t, k_, nm, d, foot, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="cr-num">{n + 1}</span><span class="cr-pc"><b>{c}</b></span>') + "</li>" for n, c in enumerate(cs))
    return (f'<li class="klw-card cr-path cr-path--{k_}"{cv(t)}><div class="cr-path__top">{bic(i, t, 48, PATH_TINT[k_])}<h3>{nm}</h3></div><p class="cr-path__d">{d}</p>'
            f'<ol>{ol}</ol><p class="cr-path__foot">{foot}</p></li>')
legend = [("f", "Foundation", "Build the essentials"), ("i", "Intermediate", "Deepen and apply"), ("a", "Advanced", "Broaden and lead at scale")]
sec("pathways", head("Pathways", "Who It’s For and Where to Start", "Three starting points, by role. Each pathway names three real courses to begin with.")
    + '<ul class="cr-g3 cr-paths">' + "".join(path(*p) for p in paths) + "</ul>"
    + '<p class="cr-legend klw-card"><b>Level Guide:</b>' + "".join(f'<span><i class="cr-dot cr-dot--{k}"></i><span><strong>{a}</strong> – {x}</span></span>' for k, a, x in legend) + "</p>"
    + gband("signpost", "Not sure where to start?", "Tell us about your team and we’ll suggest a pathway.", "Get a Recommendation", CONTACT))

# ================================================================ §7 COMPARE (3-s01): the table (a deep-green Aspect column with icons, each course column in its accent); phones: 4 stacked cards
cmp = [("leaf", "Foundations of Leadership", "When building essential leadership skills.", "Build core leadership skills and confidence.", "New and aspiring leaders."),
       ("sky", "Building Your Leadership Identity", "When you want to develop your authentic leadership style and purpose.", "Clarify your leadership style and approach.", "New and established managers."),
       ("orange", "Delegation and Empowerment", "When work is beyond your capacity and not being delegated.", "Empower your team and create more ownership.", "Team leaders and managers."),
       ("purple", "Strategic Leadership", "When you need to take a broader, longer-term view.", "Develop strategic thinking and organisation-wide impact.", "Senior leaders and executives.")]
RQ = [("column-chart", "Level"), ("magnifier", "When to choose"), ("clipboard", "Main purpose"), ("star", "Best for")]
thead = '<tr><th scope="col">Aspect</th>' + "".join(f'<th scope="col"{cv(t)}>' + ext(C(c)["url"], f'<span>{c}</span>') + "</th>" for t, c, *_ in cmp) + "</tr>"
def rqh(k):
    i, q = RQ[k]
    return f'<th scope="row"><span>{SD(i, "leaf", 26, "#EEF7F0")}{q}</span></th>'
tbody = (f'<tr>{rqh(0)}' + "".join(f"<td>{lvchip(C(c)['level'])}</td>" for _, c, *_ in cmp) + "</tr>"
         + "".join(f'<tr>{rqh(k + 1)}' + "".join(f"<td>{row[2 + k]}</td>" for row in cmp) + "</tr>" for k in range(3)))
ccards = "".join("<li>" + ext(C(c)["url"], f'<span class="cr-ccard__h"{cv(t)}><b>{c}</b></span><span class="cr-ccard__b"><span><small>Level</small>{lvchip(C(c)["level"])}</span>'
                              + "".join(f"<span><small>{q}</small>{v}</span>" for (_, q), v in zip(RQ[1:], (w, pu, b))) + "</span>", "klw-card cr-ccard") + "</li>"
                 for t, c, w, pu, b in cmp)
sec("compare", head("Side by side", "Compare Popular Leadership Courses", "Four courses that are often weighed against each other, compared on the questions buyers ask.")
    + f'<div class="cr-cmp klw-card"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="cr-ccards">{ccards}</ul>')

# ================================================================ §8 JOURNEY (3-s02): 5 numbered steps (U26: five cards beside the outcomes would be under 170px, so they run down a line) + the Outcomes panel
steps = [("book", "deep", "Prepare", "Build awareness and a strong leadership foundation."),
         ("gears", "sky", "Lead", "Apply practical tools and techniques with your team at work."),
         ("plant", "orange", "Develop", "Grow your people, their work and their performance."),
         ("megaphone", "orange", "Influence", "Make better decisions, win buy-in and hold people accountable."),
         ("rocket", "purple", "Transform", "Drive change and create a lasting impact.")]
outcomes = ["Managers who lead rather than only supervise", "More confident, engaged team members", "Problems raised and addressed earlier",
            "Clearer delegation and ownership", "Better decisions, with the team behind them", "Leadership habits that last beyond the course"]
st = "".join(f'<li class="klw-card cr-jy"{cv(t)}><span class="cr-jy__n">{k + 1}</span>{bic(i, t, 40)}<h3>{nm}</h3><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(steps))
sec("journey", head("Development journey", "The Leadership Development Journey", "Five stages from first awareness to lasting change; most leaders move through them over several programmes.")
    + f'<div class="cr-journey"><ol class="cr-jys">{st}</ol><div class="klw-card cr-outc"><h3>Outcomes</h3><p class="cr-outc__p">What the training aims for</p><ul>'
    + "".join(f'<li>{LI("tick", 22, TONE["leaf"], None, "#fff")}<span>{o}</span></li>' for o in outcomes) + "</ul></div></div>")

# ================================================================ §9 SKILLS (3-s03): 6 cards in a row (icon · level as a solid tag · title · line) + the knowledge-to-capability band with the hills
skills = [("compass", "leaf", "Foundation", "Setting|Direction", "Set clear goals and priorities for the team."),
          ("chat", "sky", "Foundation", "Clear|Communication", "Speak and listen with clarity, care and respect at work."),
          ("handshake", "orange", "Intermediate", "Effective|Delegation", "Hand over the right work and build ownership."),
          ("plant", "purple", "Intermediate", "Coaching|for Growth", "Grow people through questions and feedback."),
          ("megaphone", "magenta", "Intermediate", "Influence|and Buy-in", "Win buy-in across teams without relying on rank."),
          ("bulb", "leaf", "Advanced", "Strategic|Judgement", "Weigh options and make sound long-term decisions.")]
sec("skills", head("Capabilities", "Skills and Capabilities Developed", "Six capabilities the courses build, each tagged with the level where it is taught in most depth.")
    + '<ul class="cr-skills">' + "".join(f'<li class="klw-card cr-skill"{cv(t)}>{bic(i, t, 48)}{tag(lv, LVT[lv], up=True)}<h3>{tl(nm)}</h3><p>{d}</p></li>' for i, t, lv, nm, d in skills) + "</ul>"
    + gband("plant", "From Knowledge to Capability.", "Practical learning that builds real leadership capability in the workplace.", "Browse All Courses", "#ml-catalogue", hill=True))

# ================================================================ §10 APPLICATIONS (4-s01): 6 function cards (icon + title, 4 green ticks) + a centred row (U39: §9 has the band)
apps = [("gears", "sky", "Operations", ["Build high-performing teams", "Improve workflow and execution", "Solve operational challenges", "Drive continuous improvement"]),
        ("megaphone", "orange", "Sales", ["Lead and motivate sales teams", "Improve communication and influence", "Drive customer-focused actions", "Coach for steady performance"]),
        ("headset", "purple", "Customer Service", ["Lead service teams with clarity", "Improve team engagement", "Handle escalations effectively", "Build a service-focused culture"]),
        ("people", "sky", "HR &amp; People Teams", ["Lead and develop HR teams", "Drive a culture of learning", "Support organisational change", "Build stronger leadership pipelines"]),
        ("kanban", "leaf", "Project Teams", ["Lead cross-functional project teams", "Set clear roles and milestones", "Keep stakeholders aligned", "Deliver through change and setbacks"]),
        ("trophy", "orange", "Senior Management", ["Align teams to strategic goals", "Make better, data-informed decisions", "Lead cross-functional initiatives", "Drive long-term organisational growth"])]
sec("applications", head("On the job", "Where These Skills Get Used at Work", f"How leadership training shows up across the functions of a typical organisation in {COUNTRY}.")
    + '<ul class="cr-g3 cr-apps">' + "".join(f"<li class='klw-card cr-app'{cv(t)}><div class='cr-app__h'>{bic(i, t, 40)}<h3>{nm}</h3></div><ul>"
                                    + "".join(f"<li>{LI('tick', 20, TONE['leaf'], None, '#fff')}<span>{x}</span></li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps) + "</ul>"
    + gband("briefcase", "Leadership training for every team.", "Tell us which teams you want to develop, and we’ll show where to start.", "Discuss Your Use Cases", CONTACT))

# ================================================================ §11 COSTA RICA CONTEXT (4-s02): the San José photo left with 2 fact cards under it · 4 icon points right (content width)
# Tweaks 3 (user, 2026-12-16: "Redesign the layout"): two equal columns: the San José photo left, as tall as the right column;
# right: the 4 points as cards 2 × 2 (icon chip, title, line), then a deep-green band with the 2 facts. Was: the photo with 2 fact
# cards under it, 4 bare points on the right.
local = [("chart", "orange", "Industry-relevant examples", f"Workplace cases that reflect {COUNTRY}’s business landscape."),
         ("people", "leaf", "Leading across cultures", "Inclusive skills for diverse and multi-generational teams."),
         ("map-pin", "sky", "Facilitators who know the region", "Matched to your context, your sector and your culture."),
         ("medal", "purple", "Regional reach", "Onsite in San José, Heredia, Liberia and more.")]
assert all(x in CITIES for x in ("San José", "Heredia", "Liberia"))
lfacts = [("people", str(N), "leadership courses in 6 areas"), ("globe", "Onsite or online", f"across {COUNTRY} or live online")]
sec("local", head(f"In {COUNTRY}", f"Leadership Training in the {COUNTRY} Context", f"Practical leadership training shaped for organisations and teams working in {COUNTRY}.")
    + f'''<div class="cr-local"><div class="cr-local__ph" data-img="IMG-02">{pic("IMG-02", "50% 62%")}</div>
<div class="cr-local__r"><ul class="cr-lpts">{"".join(f'<li class="klw-card"{cv(t)}>{chip(i, t, "cr-tile")}<h3>{a}</h3><p>{b}</p></li>' for i, t, a, b in local)}</ul>
<ul class="cr-lfacts">{"".join(f'<li class="klw-card"{cv(t_)}>{chip(i, t_, "cr-fi")}<span><b>{a}</b>{b}</span></li>' for (i, a, b), t_ in zip(lfacts, ("leaf", "sky")))}</ul></div></div>''')

# ================================================================ §12 DELIVERY (4-s03): 5 step cards with orange arrows in the gaps (U26) + "What you can expect" (mint)
dsteps = [("book", "magenta", "Understand", "Clarify your goals, your team and the challenges to work on."),
          ("map-pin", "sky", "Contextualise", "Shape the examples and cases around your workplace."),
          ("lectern", "purple", "Learn", "Introduce key concepts and show how the tools work in practice."),
          ("gears", "orange", "Practise", "Apply them through exercises, discussion and team activities."),
          ("signpost", "sky", "Apply", "Plan how to use the learning in your own work, and the next steps.")]
expect = ["Facilitators with real-world experience", "Interactive exercises and discussion", "Practical tools, templates and frameworks",
          "Actionable takeaways you can use straight away", "Examples drawn from your own workplace", f"Onsite in {COUNTRY} or live online",
          "A clear plan to apply what you learn", "Content matched to your team’s level"]   # 8 (Tweaks 3, user)
def stepcards(items, cls):
    return (f'<ol class="cr-dsteps {cls}">' + "".join(f'<li class="klw-card"{cv(t)}>{bic(i, t, 44)}<h3>{nm}</h3><p>{d}</p>'
            + (f'<span class="cr-dsteps__arr" aria-hidden="true">{I("arrow", 20)}</span>' if k < len(items) - 1 else "") + "</li>" for k, (i, t, nm, d) in enumerate(items)) + "</ol>")
sec("delivery", head("How it works", "How Leadership Training Works in Practice", "Every course follows the same five steps, so new skills are tried at work, not only discussed.")
    + stepcards(dsteps, "")
    + '<div class="klw-card cr-expect"><h3>What You Can Expect</h3><ul>' + "".join(f"<li>{LI('tick', 20, TONE['leaf'], None, '#fff')}<span>{x}</span></li>" for x in expect) + "</ul></div>")

# ================================================================ §13 FORMATS (5-s01–s02): the table (deep-green head, outlined delivery pills, one key benefit); no prices + the card band
fmts = [("clock", "leaf", "Half-Day", "3–4 hours", "Targeted skills development with practical application", "ov", "Focused, practical and easy to schedule"),
        ("calendar", "sky", "1-Day", "6–7 hours", "Core skill building with hands-on practice", "ovb", "In-depth learning with real workplace application"),
        ("calendar", "orange", "2-Day", "12–14 hours<small>2 days</small>", "Deeper capability building and team application", "ovb", "More practice, feedback and real-world planning"),
        ("hourglass", "magenta", "5-Day Intensive", "5 full days", "Advanced concepts, case studies and practical exercises", "ovb", "A complete leadership programme in one block"),
        ("people", "purple", "Multi-Session", "3–6 sessions<small>e.g. weekly</small>", "Progressive learning with application between sessions", "vb", "Sustained learning and behaviour change"),
        ("layers", "leaf", "Custom Pathway", "Flexible<small>e.g. 1–6 days</small>", "A tailored programme for your goals and context", "ovb", "Fully aligned to your organisation’s needs, timing and priorities")]
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
fh = ["Programme Format", "Duration", "Best For", "Delivery Options", "Key Benefit"]
def frow(i, t, nm, du, bf, dl, kb_):
    chips = "".join(f'<span class="cr-chip cr-chip--{x}">{DEL[x]}</span>' for x in dl)
    return (f'<tr><th scope="row"><span class="cr-fmt">{SD(i, t, 26)}{nm}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips}</td><td data-l="Key benefit">{kb_}</td></tr>')
sec("formats", head("Formats", "Choose the Right Format for Your Team", "From a focused half-day session to a five-day intensive or a programme spread over several weeks.")
    + '<div class="klw-cmp klw-fmt cr-fmtt"><table><thead><tr>' + "".join(f'<th scope="col">{x}</th>' for x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("calendar", "Help Me Choose the Right Format.", "Tell us about your goals, team and timeline, and we’ll recommend the best option.", "Get a Recommendation", CONTACT))

# ================================================================ §14 STANDARD VS CUSTOMISED (5-s03): 2 panels (mint · blush) + 5 step cards with arrows + the button to the Customized page (a plain row)
std = ["Proven leadership frameworks and tools", "Structured and practical learning design", "Clear learning outcomes and takeaways",
       "Activities and resources that drive application", "Experienced facilitators and quality materials"]
cus = ["Content and examples to your industry and context", "Case studies and scenarios based on your challenges", "Level of depth and focus areas for your team",
       "Learning activities that match your objectives", "Format, duration and schedule that fit your teams"]
ways = [("target", "magenta", "Contextualise", "Use real situations from your workplace."), ("people", "sky", "Personalise", "Tailor the learning to your team’s needs."),
        ("map-pin", "orange", "Localise", f"Make it relevant to the {COUNTRY} context."), ("layers", "purple", "Align", "Ensure it supports your goals and priorities."),
        ("chart", "orange", "Measure", "Track progress and the impact of learning.")]
def stdbox(title, icon, t, k, items, tick, d):
    return (f'<div class="klw-card cr-std__box cr-std__box--{k}"{cv(t)}><div class="cr-std__h">{bic(icon, t, 40, d)}<h3>{title}</h3></div><ul>'
            + "".join(f"<li>{LI('tick', 22, tick, None, '#fff')}<span>{x}</span></li>" for x in items) + "</ul></div>")
sec("custom", head("Standard vs customised", "Standard Framework. Customised Delivery.", "Every course keeps a proven core; the examples, depth and focus are shaped around your organisation.")
    + f'<div class="cr-std">{stdbox("What Stays Standard", "clipboard", "leaf", "s", std, TONE["leaf"], "#EAF5EC")}{stdbox("What We Customise", "pen", "magenta", "c", cus, "#9AAE2E", "#FBEFF6")}</div>'
    + stepcards(ways, "cr-ways")
    + gband("gears", "Want it shaped around your organisation?", "We tailor the examples, depth and focus to your teams and goals.", "Discuss Customised Training", CUSTOM))

# ================================================================ §15 FACILITATORS (5-s04–s05): 6 cards in a row (icon · title · line) + a centred line (no band: U39)
crit = [("cap", "leaf", "Subject|Expertise", "Experienced in leadership and team development."),        # Tweaks 3 (user): titles 2 lines,
        ("briefcase", "purple", "Leadership|Experience", "Matched for hands-on experience of leading teams."),  # lines 3 lines
        ("id-badge", "sky", "Audience|Fit", "Matched to the level and roles of your participants."),
        ("plant", "sky", "Industry|Relevance", f"Relevant to your industry and culture in {COUNTRY}."),
        ("dialogue", "orange", "Delivery|Capability", "Interactive, respectful sessions, onsite or online."),
        ("target", "leaf", "Programme|Requirements", "Matched to your objectives and desired outcomes.")]
sec("facilitators", head("Facilitators", "Expert Facilitators, Matched to Your Goals", "We match each programme to a facilitator on six criteria.")
    + '<ul class="cr-facs">' + "".join(f"<li class='klw-card cr-fac'{cv(t)}>{bic(i, t, 48)}<h3>{tl(a)}</h3><p>{b}</p></li>" for i, t, a, b in crit) + "</ul>"
    + gband("summit", "The Right Facilitator for Your Team.", f"We’ll match you with an expert facilitator who fits your goals, context and learning priorities in {COUNTRY}.", "Find the Right Facilitator", CONTACT, hill=True))

# ================================================================ §16 TESTIMONIALS (6-s01, no stat tiles, photos or stars): 3 real knowlesti.sg reviews, word for word (Q3): logo · quote · name
revs = [("leaf", "Singapore Institute of Management", "Good if can also tailor to the level of participants in the workshop (similar to how it was conducted today). The trainer is very flexible!"),
        ("sky", "Global PSA", "It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills."),
        ("purple", "FrieslandCampina Development Centre AMEA Pte Ltd", "I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.")]
def rev(t, nm, q):
    f, _, w, h = LOGO[nm]
    return (f'<li class="klw-card cr-rv"{cv(t)}><span class="cr-rv__q" aria-hidden="true">“</span><blockquote>{q}</blockquote>'
            f'<p class="cr-rv__by"><span class="cr-rv__logo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
            f'<b>{nm}</b></p></li>')
sec("testimonials", head("Testimonials", "What Our Participants Say", "Feedback from Knowles Training Institute participants, quoted word for word.")
    + '<ul class="cr-g3 cr-rvs">' + "".join(rev(*r) for r in revs) + "</ul>")

# ================================================================ §17 TRAINING IN PRACTICE (6-s02): example programmes (no results claimed, no company names); the photo heads → SVG icon panels (Q4)
prac = [("target", "leaf", "Professional services", "Strengthening Leadership Alignment",
         "Different leadership styles creating misalignment across teams.", "Senior and mid-level leaders.",
         "A tailored programme built on Strategic Leadership and Leadership Communication, focused on shared purpose and decision-making.",
         "Designed to give leaders a shared language and clearer, faster decisions."),
        ("chart", "sky", "Manufacturing", "Building a High-Performance Culture",
         "Improving team engagement and accountability across several sites.", "Managers and team leaders.",
         "A practical programme drawing on Leading High-Performance Teams and Coaching and Mentoring Skills.",
         "Designed to build clear ownership and regular feedback in every team."),
        ("cycle", "orange", "Technology", "Leading Teams Through Change",
         "Supporting leaders and teams through a major organisational change.", "Cross-functional leaders.",
         "A change programme combining Change Management and Leadership with Adaptive Leadership.",
         "Designed to help leaders plan the transition and keep their teams engaged.")]
PROWS = [("target", "magenta", "Challenge"), ("people", "sky", "Audience"), ("gears", "sky", "Solution"), ("plant", "leaf", "Application")]
def case(icon, t, sector, nm, *vals):
    dl = "".join(f"<div><dt>{SD(ri, rt, 22)}{rk}</dt><dd>{v}</dd></div>" for (ri, rt, rk), v in zip(PROWS, vals))
    return (f'<li class="klw-card cr-case"{cv(t)}><div class="cr-case__h">{hills("cr-hills cr-hills--case")}<span class="cr-case__ic">{LI(icon, 72, "#FFFFFF", _mix(TONE[t], "#FFFFFF", .45), _mix(TONE[t], "#003D2E", .55))}</span>'
            f'<span class="cr-case__tag">Example · {sector}</span><h3>{nm}</h3></div><dl>{dl}</dl></li>')
sec("practice", head("Example programmes", "Leadership Training in Practice", "How a programme can be shaped around an organisation’s challenge. These are illustrations of the approach, not case studies.")
    + '<ul class="cr-g3 cr-cases">' + "".join(case(*p) for p in prac) + "</ul>")

# ================================================================ §18 INSIGHTS (6-s03): 5 tinted cards in a row (icon · title · line), no links (no real articles)
ins = [("plant", "leaf", "#EAF6EB", "Promotion Is Not Preparation", "Great specialists still need new skills to lead other people well."),
       ("people", "sky", "#E6F1FB", "Pathways Beat One-Off Courses", "A sequence of courses builds habits one session cannot."),
       ("magic-wand", "orange", "#FDF3E4", "Managers Learn Through Practice", "Hands-on tools and real cases change how people lead."),
       ("summit", "purple", "#F3ECFA", "Each Level Needs Its Own Depth", "New leaders, managers and executives face different problems."),
       ("chart", "magenta", "#FBEFF6", "Context Changes Application", "Training that reflects local workplaces is easier to apply.")]
sec("insights", head("Insights", "Insights from Our Leadership Work", f"Five lessons that shape how we design leadership training in {COUNTRY}.")
    + '<ul class="cr-ins5">' + "".join(f"<li class='klw-card cr-ins' style='--c:var(--{TV[t]});--tint:{bg}'>{bic(i, t, 48, bg)}<h3>{a}</h3><p>{b}</p></li>" for i, t, bg, a, b in ins) + "</ul>")

# ================================================================ §19 RELATED TOPICS (7-s01) → real course pages of the domain (no category pages; the hub has no anchors); no brochure band (no PDF)
rel = [("people", "leaf", "Team Development", "Build collaborative teams that deliver results.", "Team Building"),
       ("target", "orange", "Communication Skills", "Strengthen clarity, influence and engagement.", "Communication Skills for Business Executives"),
       ("chart", "sky", "Change Management", "Lead and support change with confidence and a clear plan.", "Change Management Skills"),
       ("handshake", "purple", "Conflict Resolution", "Turn differences into productive conversations.", "Conflict Resolution in the Workplace"),
       ("bulb", "sky", "Strategic Thinking", "See the bigger picture and make better long-term decisions.", "Strategic Thinking Skills"),
       ("flower", "magenta", "Wellbeing and Resilience", "Build resilience and sustainable leadership habits.", "Handling Pressure")]
def rpal(t):   # Tweaks 3 (user: "Each card must have a SVG banner"); Tweaks 5 ("Different design for the SVG banner"): a light
    # pastel banner, the waves scene, the icon in the card's own colour (was: a dark banner with hills and a white icon)
    return ca.palette(_mix(TONE[t], "#FFFFFF", .16), _mix(TONE[t], "#FFFFFF", .42), glyph=TONE[t], glyph2=_mix(TONE[t], "#FFFFFF", .55))
sec("related", head("Related topics", "Related Topics Your Team May Also Need", f"Complementary training topics that build a complete leadership capability for your organisation in {COUNTRY}.")
    + '<ul class="cr-g3 cr-rels">' + "".join("<li>" + link(SITE + REL[c], f'{ca.banner(i, rpal(t), "waves")}<span class="cr-rel__b"><span class="cr-rel__t"><h3>{a}</h3><p>{b}</p></span><span class="cr-rel__go">{I("arrow", 20)}</span></span>', "klw-card cr-rel", t)
                                           .replace("<a ", f'<a title="{c} Training Course in {COUNTRY}" ', 1) + "</li>" for i, t, a, b, c in rel) + "</ul>")

# ================================================================ §20 FAQ (7-s02): exactly 10, the starter's two columns of five; the mock-up's 4 groups set the order + the card band
QA = [
 # courses and formats
 (f"Which leadership courses do you offer in {COUNTRY}?", f"{N} leadership courses in {len(AREAS)} capability areas, from Foundations of Leadership for new leaders to Strategic Leadership and Leadership in Digital Transformation for senior teams. The full list is in the catalogue above."),
 ("How are the courses delivered?", f"Our courses are available both online and face to face: onsite at your premises across {COUNTRY}, virtually (live online) or as a blended programme."),
 ("How long are the courses?", "From half-day sessions to intensive five-day programmes. Multi-session formats spread the learning over several weeks."),
 # planning and delivery
 ("Can you tailor a course to our organisation?", "Yes. Every course can be contextualised with examples, scenarios and activities from your industry, and aligned to your goals. For a programme built entirely around your organisation, see our customised corporate training."),
 ("How do we choose the right course?", "Start with the challenge you want to fix and the experience of your participants. Tell us about them through our Contact page and we will recommend the courses and level that fit."),
 # participants and impact
 ("Who are the courses for?", "Anyone who leads people or work: new and aspiring leaders (Foundation), established managers (Intermediate) and senior leaders and executives (Advanced)."),
 ("What results can we expect?", "The courses build practical skills that participants can use at work straight away, such as clearer communication, better delegation and feedback, and more confident decisions. How far they go depends on how the learning is applied, so each course ends with a plan for using it."),
 # pricing and logistics
 ("How much does leadership training cost?", "It depends on the format and duration, the number of participants and how much customisation you need. Send us your requirements and we will reply with a tailored quote."),
 ("Can you deliver training at our premises?", f"Yes. We run onsite training in San José, Alajuela, Cartago, Heredia, Liberia and other places across {COUNTRY}, or live online for teams in several locations."),
 ("What are the booking steps?", "Tell us your goals, team size, preferred format and dates through our Contact page. We reply within 1 working day with recommendations, then agree the programme, the dates and the delivery details with you.")]
assert len(QA) == 10
FAQT = ["leaf"] * 3 + ["sky"] * 2 + ["purple"] * 2 + ["orange"] * 3   # Tweaks 4 (user: "Beautify them"): the mock-up's group colours
def faq(k, q, a):
    return (f'<details class="klw-faq ml-faq" name="ml-faq"{cv(FAQT[k - 1])}><summary><span class="ml-qn">{k:02d}</span><span>{q}</span><span class="ml-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("FAQ", "Questions Companies Ask About Leadership Training", f"Quick answers to common questions about our leadership training in {COUNTRY}, from course options to delivery.")
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>"
    + gband("chat", "Still have a question?", "Our team is here to help. Get in touch and we’ll be happy to assist you.", "Ask a Question", CONTACT),
    "klw-sec ml-faqsec")

# ================================================================ §21 CTA (7-s03; Tweaks 2, user 2026-12-16: "left align the CTA, and a fade and show the image on the right"): deep green,
# the copy left, BG-01 on the right fading into the green (U27), white + white-outline buttons (no arrows, U32), the 4 service points 2 × 2 in yellow
serv = [("clock", "Fast Response", "A reply within 1 working day"), ("layers", "Tailored Recommendations", "Courses matched to your goals"),   # Tweaks 8 (user):
        ("calendar", "Flexible Delivery", "Onsite, online or blended"), ("headset", "End-to-End Support", "From planning to follow-up")]     # a 1-line description each
sec("cta", f'''<div class="cr-cta__ph" data-img="BG-01">{pic("BG-01", "60% 55%")}</div>
<div class="klw-wrap cr-cta__in"><div class="cr-cta__copy"><p class="cr-eye cr-eye--dark">Start the conversation</p><h2>Build Better Leaders. Drive Real Results.</h2>
<p class="cr-cta__p">Develop your people, strengthen your teams and create a lasting impact for your organisation in {COUNTRY}.</p>
<div class="cr-btns cr-ctas">{ext(HUB, "Explore Our Corporate Training Courses", "cr-btn cr-btn--white")}{ext(CONTACT, "Get a Recommendation", "cr-btn cr-btn--ghost")}</div>
</div></div>
<div class="cr-servbar"><div class="klw-wrap"><ul class="cr-serv">{"".join(f"<li>{LI(i, 32, '#F6C343', '#FBE29A', '#003D2E')}<span><b>{x}</b><small>{d}</small></span></li>" for i, x, d in serv)}</ul></div></div>''',
    "klw-sec cr-cta", wrap=False)

# ---------------------------------------------------------------- order: the checklist's 21 (section-map.md); no enquiry section (user, 2026-12-14)
ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="ml-([a-z]+)"', h).group(1)
assert [_id(h) for h in H1] == ORDER, [_id(h) for h in H1]
# U37 + U38 (DESIGN.md → Sections): full-width square sections, each its own light tone, never the same as its neighbours:
# plain (the cool off-white page) by turns with mint (m), pale blue (b), warm cream (c) and blush (k); the light hero, the deep-green CTA
PANEL = {"problems": "m", "catalogue": "b", "compare": "c", "skills": "m", "local": "b", "formats": "c", "facilitators": "m",
         "practice": "k", "related": "b"}
H1[:] = [h.replace('class="klw-sec', f'class="klw-sec cr-panel cr-panel--{PANEL[_id(h)]}', 1) if _id(h) in PANEL else h for h in H1]
_k = [PANEL.get(i, "h" if i == "hero" else "d" if i == "cta" else "p") for i in ORDER]
assert all(a != b for a, b in zip(_k, _k[1:])), _k


# ================================================================ CSS: the reference stylesheet, recoloured to the Costa Rica palette (DESIGN.md → Build values)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)
def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))
FIXED = {   # the reference's named colours → Costa Rica (DESIGN.md: deep #00543E, ink #0B1B2B / #2B3442 / #5B6470, the five accents)
    "#0f2922": "#0b1b2b", "#0f2821": "#0b1b2b", "#1d2a27": "#0b1b2b",
    "#3b4d44": "#2b3442", "#4f645a": "#474f5c", "#4d6258": "#474f5c", "#56625f": "#474f5c",
    "#64796e": "#5b6470", "#6e8378": "#5b6470", "#91a49a": "#8a93a0",
    "#24584a": "#00543e", "#be562d": "#e2661a", "#173d34": "#004734", "#14362d": "#003d2e", "#13342b": "#003d2e", "#0e251f": "#002d27",
    "#5c7a34": "#2d9035", "#c98a26": "#ee7223", "#6d4c6e": "#9f49af", "#2f7d6d": "#147cbe", "#b9542c": "#e2661a", "#a8432f": "#e2661a",
    "#f3ebdc": "#e8f1ed", "#fcfaf5": "#fafbfb", "#f8f4eb": "#f3f7f5",
}
def recolour_hex(h):
    h = h.lower()
    if h in FIXED:
        return FIXED[h]
    r, g, b = _hex(h)
    hue, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hue *= 360
    if sat < .05 or 180 < hue < 260:                # whites, blacks, greys, the odd pale blue stay
        return h
    if 90 <= hue <= 179:                            # the reference's greens → the Costa Rica deep green's hue
        return _out(_hls(164, light, min(.9, sat * 1.15)))
    if hue < 50 and light < .8:                     # rust and gold → the hero orange
        return _out(_hls(23, min(light, .5), .78))
    if hue < 70 and light >= .8:                    # creams → the cool off-white family
        return _out(_hls(150, light, min(sat, .22)))
    return h
def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"
ref = open(REF, encoding="utf-8").read()
REFCSS = ref[ref.index("<style>") + 7:ref.index("</style>")]
REFCSS = re.sub(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])", lambda m: recolour_hex(m.group(0)), REFCSS)
REFCSS = re.sub(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([\d.]+)\s*\)", recolour_rgba, REFCSS)

# NG: the starter's layers and Portugal's mock-up-family layer (pt- → cr-, recoloured to Costa Rica), then the Costa Rica layer (last, it wins)
NG = r"""
/* ---------------------------------------------------------------- the starter's layer (its round 3, 2026-12-02), recoloured to Costa Rica (from Mauritius's copy, its colours swapped) */
html:has(.ml-page){scroll-behavior:smooth}
body:has(.ml-page){overflow-x:clip}
.ml-page .klw-sec,.ml-page .kaf-req{scroll-margin-top:90px}
.ml-page .klw-grad{background:none;-webkit-background-clip:border-box;background-clip:border-box;color:#e2661a}
.ml-page .klw-hero h1 span,.ml-page .kaf-cta h2 span,.ml-page .kaf-req__panel h3 span{color:#f6c343}
/* picture-card banners: a deep-green panel with the course area's icon (no drawn scenery, U22) */
.ml-page .ml-ban{display:flex!important;align-items:flex-end;justify-content:center;padding-bottom:20px;color:#fff;background:radial-gradient(80% 110% at 50% 115%,color-mix(in srgb,var(--c) 75%,#004734) 0,transparent 62%),linear-gradient(160deg,#004734 0,#00543e 72%)}
.ml-page .ml-ban svg{filter:drop-shadow(0 6px 10px rgba(0,0,0,.25))}
.ml-page .kaf-fcs{grid-template-columns:repeat(3,minmax(0,1fr))}
/* the course list (2026-12-02, follow-up): as the reference, the list box is as tall as the area list (All + 9 areas), its 8
   rows share that height, and filtering never changes the section's height */
/* the hero and CTA copy sit beside their photo, not over it (layout check: no heading over a photo); phones: no photo */
.ml-page .klw-hero__bg,.ml-page .kaf-cta__ph{width:46cqw}
.ml-page .klw-hero__copy{max-width:min(660px,52cqw)}
.kaf .kaf-hero .klw-hero__copy{padding-top:16px}   /* no breadcrumb (U36, 2026-12-04): a small top gap, the eyebrow 40px from the hero top */
/* Tweaks 4: H1 on two lines ("Leadership Training" / "Courses in <Country>"), as wide as its text; the photo fades in over a long,
   eased ramp (no blurred copy behind it: it showed as an afterimage, user 2026-12-02) */
.ml-page .klw-hero h1{width:max-content!important;max-width:100%}
.ml-page .klw-hero h1 span{display:inline}
.ml-page .klw-hero h1 .ml-l{display:block;color:inherit}   /* the page hides <br>: one block per line */
/* 2026-12-02 (user: "still discern the division … more seamless"): over the fade the photo is tinted to the exact background
   colour behind it (hero rgb(0,61,46) → rgb(0,72,54); CTA rgb(0,61,46) → rgb(0,72,54)), so colour and light meet as well */
.ml-page .klw-hero__bg::after,.ml-page .kaf-cta__ph::after{content:"";position:absolute;inset:0;pointer-events:none}
.ml-page .klw-hero__bg::after{background:linear-gradient(90deg,rgb(0,61,46) 0,rgba(4,70,50,.9) 12%,rgba(5,78,56,.66) 26%,rgba(5,88,63,.36) 42%,rgba(6,96,69,.12) 60%,rgba(6,101,72,0) 76%)}
.ml-page .kaf-cta__ph{-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 10%,rgba(0,0,0,.35) 24%,rgba(0,0,0,.7) 38%,rgba(0,0,0,.92) 50%,#000 60%);mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 10%,rgba(0,0,0,.35) 24%,rgba(0,0,0,.7) 38%,rgba(0,0,0,.92) 50%,#000 60%)}
.ml-page .kaf-cta__ph::after{background:linear-gradient(90deg,rgb(0,61,46) 0,rgba(7,102,74,.9) 12%,rgba(8,110,79,.66) 26%,rgba(8,118,85,.36) 42%,rgba(9,124,89,.12) 60%,rgba(9,128,92,0) 76%)}
.ml-page .klw-hero__bg{-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 10%,rgba(0,0,0,.35) 24%,rgba(0,0,0,.7) 38%,rgba(0,0,0,.92) 50%,#000 60%);mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 10%,rgba(0,0,0,.35) 24%,rgba(0,0,0,.7) 38%,rgba(0,0,0,.92) 50%,#000 60%)}
.ml-page .kaf-cta__in>*{max-width:min(600px,50cqw)}
@container klw (max-width:767px){.ml-page .klw-hero__bg,.ml-page .kaf-cta__ph{display:none}.ml-page .klw-hero__copy,.ml-page .kaf-cta__in>*{max-width:none}}
/* level bars without flex; labels at 12px at least */
.ml-page .klw-bars,.ml-page .klw-legend .klw-bars{display:inline-block;height:20px;line-height:0;white-space:nowrap}
.ml-page .klw-bars i{display:inline-block;vertical-align:bottom;margin-right:2px}
.ml-page .klw-tag,.ml-page .klw-rec,.ml-page .klw-pill,.ml-page .kaf-meta,.ml-page .kaf-req__panel li,.ml-page .klw-step__top small,.ml-page .kaf-legend small{font-size:12px!important}
.ml-page .kaf-search,.ml-page .kaf-sform{min-width:0;max-width:100%}
@container klw (max-width:767px){.ml-page .kaf-search{width:100%;flex:1 1 100%}.ml-page .kaf-sform{width:100%}.ml-page .kaf-sform input{min-width:0;flex:1}}
.ml-page .ml-g5{grid-template-columns:repeat(5,minmax(0,1fr))}
.ml-page .ml-g5 .klw-ins{flex-direction:column}
/* map: one colour per zone, as the legend */
.ml-page .kaf-mapbox{width:100%}
.ml-page .kaf-mapbox .kti-map{width:100%;max-width:560px;height:auto;margin:0 auto;display:block;overflow:visible}
.ml-page .kaf-lg__pin{color:var(--c)}
/* the enquiry block (the home page's kw- classes) */
.ml-page .kaf-req{padding:24px 0}
.ml-page .kaf-req__grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);align-items:stretch;border-radius:20px;overflow:hidden;box-shadow:0 24px 50px -30px rgba(11,27,43,.55)}
.ml-page .kaf-req__card{border:0;border-radius:0;box-shadow:none;padding:32px 32px 26px;background:#fff;container:mlf/inline-size}
.ml-page .kaf-req__card:hover{transform:none;box-shadow:none}
.ml-page .kw-eye{display:flex;align-items:center;gap:10px;margin:0 0 6px;font-size:13px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#0b1b2b}
.ml-page .kw-eye::before{content:"";width:3px;height:16px;border-radius:2px;background:#00543e}
.ml-page .kw-h2{margin:0;font-size:clamp(26px,2.6cqw,36px);font-weight:800}
.ml-page .kw-sub{margin:10px 0 20px;font-size:15px;color:#5b6470}
/* the side: one deep-green panel (Tweaks 3: no tall photo column); the photo is a tile beside the heading */
.ml-page .kaf-req__side{position:relative;display:flex;flex-direction:column;background:linear-gradient(160deg,#00543e 0,#003d2e 100%)}
.ml-page .kaf-req__panel{padding:34px 32px;color:#e3efe9}
/* 2026-12-02 (user: "not too image-focused", no big white space): no photo; intro, three real facts, the next steps as a
   timeline, the contacts in a glass box at the foot */
.ml-page .ml-reqp{margin:12px 0 0;font-size:15px;line-height:1.55;color:#e3efe9}
.ml-page .ml-reqf{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px!important;margin:18px 0 0}
.ml-page .ml-reqf li{display:block!important;padding:12px 12px 10px;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(255,255,255,.06);font-size:13px!important;line-height:1.35;color:#cfe3da}
.ml-page .ml-reqf b{display:block;margin-bottom:4px;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:26px!important;font-weight:800;line-height:1;color:#f6c343!important}
.ml-page .ml-reqc{display:grid!important;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px!important;margin:18px 0 0;padding:14px 16px;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(255,255,255,.06)}
.ml-page .ml-reqnh{margin:24px 0 12px;padding-top:20px;border-top:1px solid rgba(255,255,255,.14);font-size:12.5px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#f6c343}
/* Tweaks 4: the steps are glass cards on an amber line; the list takes the panel's spare height (no gap before the contacts) */
.ml-page .kaf-req__panel .ml-next{position:relative;flex:1 1 auto;display:flex!important;flex-direction:column;justify-content:flex-start;gap:10px;margin:0;padding:0;list-style:none}
.ml-page .ml-next::before{content:"";position:absolute;left:29px;top:26px;bottom:26px;width:2px;background:linear-gradient(#f6c343,rgba(246,195,67,.3))}
.ml-page .kaf-req__panel .ml-next li{position:relative;z-index:1;flex:1 1 auto;align-items:center;padding:11px 14px;border:1px solid rgba(255,255,255,.12);border-radius:12px;background:#004734}
.ml-page .ml-next b{display:block;font-size:15px;color:#fff}
.ml-page .ml-nn{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#f6c343;color:#0b1b2b;font-weight:800;font-size:14px}
.ml-page .kaf-req__eye{margin:0;font-size:12.5px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#f6c343}
.ml-page .kaf-req__panel h3{margin:8px 0 0;font-size:24px;font-weight:800;line-height:1.15;color:#fff}
.ml-page .kaf-req__panel ul{display:grid;gap:16px}
.ml-page .kaf-req__panel li{display:flex;gap:12px;align-items:flex-start;font-size:13.5px;line-height:1.45}
.ml-page .kaf-req__panel li b{display:block;font-size:15px;color:#fff}
.ml-page .kaf-req__panel li>span:last-child{font-size:13.5px}
.ml-page .kaf-req__panel li a{color:#fff!important;font-weight:700}
.ml-page .kaf-req__panel .klw-gic{width:42px;height:42px}
.ml-page .ml-formnote{margin:14px 0 0;font-size:13.5px;color:#5b6470}
.ml-page .ml-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.ml-page .ml-form .forminator-ui .forminator-row{margin-bottom:14px!important}
.ml-page .ml-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:700!important;color:#0b1b2b!important;margin:0 0 6px!important;font-family:"Plus Jakarta Sans",Inter,sans-serif!important}
.ml-page .ml-form .forminator-ui .forminator-required{color:#c4372f!important}
.ml-page .ml-form .forminator-ui input.forminator-input,.ml-page .ml-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:48px!important;border:1px solid #d3dfdb!important;border-radius:10px!important;background:#fff!important;padding:2px 14px 0!important;font-size:15.5px!important;color:#0b1b2b!important;font-family:Inter,sans-serif!important;box-shadow:none!important}
.ml-page .ml-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:130px!important;padding:12px 14px!important}
.ml-page .ml-form .forminator-ui input.forminator-input:focus,.ml-page .ml-form .forminator-ui textarea.forminator-textarea:focus{border-color:#00543e!important;box-shadow:0 0 0 3px rgba(11,27,43,.15)!important;outline:0!important}
.ml-page .ml-form .forminator-ui .iti{display:block!important;width:100%!important}
.ml-page .ml-form .forminator-ui .iti input[type=text],.ml-page .ml-form .forminator-ui .iti input[type=tel]{padding-left:92px!important;padding-top:0!important}
.ml-page .ml-form .forminator-ui .iti .iti__selected-dial-code{font-family:Inter,sans-serif!important;font-size:15.5px!important;line-height:20.15px!important;color:#0b1b2b!important}   /* +234 on the number's baseline (user, 2026-12-02) */
.ml-page .ml-form .forminator-ui .iti.ml-dialx .iti__selected-dial-code{color:transparent!important}
.ml-page .ml-form .forminator-ui .iti input.ml-dial{position:absolute!important;top:0!important;bottom:auto!important;height:100%!important;min-height:0!important;margin:0!important;padding:0!important;border:1px solid transparent!important;border-left:0!important;border-right:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;outline:0!important;font-family:Inter,sans-serif!important;font-size:15.5px!important;font-weight:400!important;letter-spacing:normal!important;line-height:20.15px!important;color:#0b1b2b!important;pointer-events:none!important;z-index:1!important}   /* +234 drawn as an input, so it rounds like the number at every scale (Tweaks 7) */
.ml-page .ml-form .forminator-ui .forminator-checkbox-box{border-color:#00543e!important}
.ml-page .ml-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:54px!important;background:#00543e!important;color:#fff!important;border:0!important;border-radius:10px!important;font-size:16.5px!important;font-weight:700!important;font-family:"Plus Jakarta Sans",Inter,sans-serif!important;box-shadow:0 16px 30px -16px rgba(0,84,62,.9);transition:background .2s}
.ml-page .ml-form .forminator-ui .forminator-button-submit:hover{background:#00543e!important}
.ml-page .ml-form .forminator-module-edit-link{display:none!important}
.ml-page .ml-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.ml-page .ml-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container mlf (max-width:303px){.ml-page .ml-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:243px!important;height:63px!important}}
@container klw (max-width:1150px){.ml-page .ml-g5{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:1000px){.ml-page .kaf-req__grid{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:900px){.ml-page .kaf-fcs,.ml-page .ml-g5{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:767px){
 .ml-page .ml-reqf{grid-template-columns:minmax(0,1fr)}
 .ml-page .kaf-req__card,.ml-page .kaf-req__panel{padding:24px 18px}
 .ml-page .klw-fmt table{min-width:0}
 .ml-page .klw-fmt thead{display:none}
 .ml-page .klw-fmt table,.ml-page .klw-fmt tbody,.ml-page .klw-fmt tr,.ml-page .klw-fmt th,.ml-page .klw-fmt td{display:block;width:100%}
 .ml-page .klw-fmt tr{border-bottom:1px solid #d3dfdb;padding:6px 0}
 .ml-page .klw-fmt td,.ml-page .klw-fmt th{border:0!important;padding:6px 16px!important}
 .ml-page .klw-fmt td[data-l]::before{content:attr(data-l);display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#5b6470}
 .ml-page .kaf-fcs,.ml-page .ml-g5{grid-template-columns:minmax(0,1fr)}
}
/* ---------------------------------------------------------------- Tweaks 4 (user, 2026-12-02) */
/* catalogue: the pager under the list (dots + arrows); the area list a little taller so 8 rows of two-line names still fit */
.ml-page .kaf-side{gap:8px;padding:12px}
.ml-page .ml-pager{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:12px}
.ml-page .ml-pager .kaf-status{margin:0}
.ml-page .kaf-list{scroll-padding-left:2px}   /* snap to the list's own 2px padding: All and every area start at the same spot */
.ml-page .ml-arr{display:flex;align-items:center;gap:16px}
.ml-page .ml-pager.is-one .ml-arr{visibility:hidden}
.ml-page .ml-dots{display:flex;align-items:center;gap:8px}
.ml-page .ml-pager .ml-dots button{box-sizing:content-box;width:9px;height:9px;padding:8px;background-clip:content-box!important;border:0;border-radius:99px;background:#d3e0dc;cursor:pointer;transform:none;transition:width .25s,background .25s}
.ml-page .ml-pager .ml-dots button:hover{background:#9fb3ac;transform:none}
.ml-page .ml-pager .ml-dots button.is-on{width:30px;background:#00543e}
.ml-page .ml-dots{gap:0!important}
@container klw (max-width:640px){.ml-page .ml-pager{flex-direction:column;gap:6px}.ml-page .ml-pager .kaf-status{text-align:center}}
/* what is: four capability cards, number and icon on top, a coloured top edge */
.ml-page .ml-caps{gap:14px}
.ml-page .ml-cap{display:flex;flex-direction:column;padding:20px 20px 22px;border:1px solid #d3dfdb;border-top:4px solid var(--c);border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(11,27,43,.5)}
.ml-page .ml-cap__top{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.ml-page .ml-cap__n{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:30px;font-weight:800;line-height:1;color:color-mix(in srgb,var(--c) 30%,#fff)}
.ml-page .ml-cap h3{margin:0;font-size:18px;font-weight:800;line-height:1.25}
.ml-page .ml-cap p{margin:6px 0 0;font-size:14.5px;line-height:1.5;color:#5b6470}
/* problems: header · problem · line · course footer, rows shared by the cards of a row (subgrid) */
.ml-page #ml-problems .klw-g3{row-gap:0}
.ml-page .ml-prob{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:0;overflow:hidden}
.ml-page .ml-prob__top{display:flex;align-items:center;gap:12px;padding:18px 20px 0}
.ml-page .ml-prob__top .klw-gic{width:44px;height:44px}
.ml-page .ml-prob h3{margin:0;padding:14px 20px 0;font-size:18px;font-weight:800;line-height:1.3}
.ml-page .ml-prob p{margin:0;padding:6px 20px 16px;font-size:14.5px;line-height:1.5;color:#5b6470}
.ml-page .ml-prob__rec{display:block;padding:12px 20px 14px;border-top:1px solid #e3ebe8;background:color-mix(in srgb,var(--c) 6%,#fff)}
.ml-page .ml-prob__rec .klw-rec{display:block;margin:0;font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#5b6470}
.ml-page .ml-prob__rec .klw-link{margin-top:2px}
/* related: one line of icon · text · arrow button, no "Explore" row */
.ml-page .klw-rel{flex:1;display:grid!important;grid-template-columns:auto minmax(0,1fr) 36px;align-items:center;gap:16px}
.ml-page .ml-relt p{margin-top:4px}
.ml-page .ml-relgo{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:color-mix(in srgb,var(--c) 12%,#fff);color:var(--c);transition:transform .2s,background .2s,color .2s}
.ml-page .klw-rel:hover .ml-relgo{transform:translateX(3px);background:var(--c);color:#fff}
/* real feedback: quote mark · quote · logo beside the organisation, rows shared across the cards */
.ml-page .kaf-rv3{row-gap:0}
.ml-page .kaf-rv3 .ml-rv{position:relative;display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;overflow:hidden;padding:26px 26px 22px;border:1px solid #d3dfdb;border-radius:18px;background:#fff;box-shadow:0 18px 40px -30px rgba(11,27,43,.55)}
.ml-page .kaf-rv3 .ml-rv::before{content:"";position:absolute;top:0;left:0;right:0;height:4px;background:linear-gradient(90deg,#00543e,#00543e)}
.ml-page .ml-rvq{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:#ddf5de;color:#e2661a}
.ml-page .kaf-rv3 .ml-rv blockquote{margin:16px 0 0;font-size:16.5px;line-height:1.6;color:#0b1b2b}
.ml-page .ml-rvby{display:flex;align-items:center;gap:14px;margin:20px 0 0;padding-top:18px;border-top:1px solid #e3ebe8}
.ml-page .ml-rvlogo{flex:none;display:block;width:84px;height:63px;overflow:hidden;border:1px solid #e3ebe8;border-radius:10px;background:#fff}
.ml-page .ml-rvlogo img{display:block;width:104px;height:78px;max-width:none;margin:-7.5px -10px;object-fit:contain}   /* the logo files have wide white margins */
.ml-page .ml-rvby b{display:block;font-size:15px;line-height:1.35;color:#0b1b2b}
.ml-page .ml-rvby small{display:block;margin-top:3px;font-size:13px;color:#5b6470}
@container klw (max-width:900px){.ml-page .kaf-rv3 .ml-rv{margin-bottom:16px}}
/* FAQ: on a tinted band, numbered, a green edge when open (no more white on white) */
.ml-page .ml-faqsec .klw-faq{border:1px solid #d3dfdb;border-radius:14px;background:#fff;box-shadow:none;transition:border-color .2s,box-shadow .2s}
.ml-page .ml-faqsec .klw-faq:hover{border-color:#b9c9c3}
.ml-page .ml-faqsec .klw-faq[open]{border-color:#00543e;background:#fff;box-shadow:0 14px 30px -22px rgba(11,27,43,.6)}
.ml-page .ml-faqsec .klw-faq summary{gap:14px;padding:10px 14px;min-height:68px;box-sizing:border-box}   /* every question the same height (2 lines fit), user 2026-12-02 */
@container klw (max-width:640px){.ml-page .ml-faqsec .klw-faq summary{min-height:72px}}
.ml-page .ml-faqsec .klw-faq summary .ml-qn{flex:none;display:grid;place-items:center;width:36px;height:36px;border-radius:10px;background:#eef4f1;color:#0b1b2b;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:13px;font-weight:800}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qn{background:#00543e;color:#fff}
.ml-page .ml-faqsec .klw-faq summary .ml-qc{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#eef4f1;color:#0b1b2b;transition:transform .25s,background .25s}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qc{transform:rotate(180deg);background:#ddf5de;color:#e2661a}
.ml-page .ml-faqsec .klw-faq summary svg,.ml-page .ml-faqsec .klw-faq[open] summary svg{transform:none;color:inherit}
.ml-page .ml-faqsec .klw-faq__a{padding:0 18px 16px 64px}
@container klw (max-width:640px){.ml-page .ml-faqsec .klw-faq__a{padding-left:18px}}

/* ---------------------------------------------------------------- Tweaks 3 (user, 2026-12-02) */
/* featured: compact cards, the drawing on the left (2026-12-02, user: smaller, so the course search shows sooner) */
.ml-page .kaf-fcs{gap:14px}
.ml-page .kaf-fc{display:grid!important;grid-template-columns:104px minmax(0,1fr);position:relative}
.ml-page .kaf-fc .klw-pcard__img{height:auto;min-height:100%}
.ml-page .ml-ban{align-items:center!important;padding:0!important}
.ml-page .ml-ban svg{width:60px;height:60px}
.ml-page .kaf-fc__b{padding:14px 40px 14px 16px}
.ml-page .ml-fcg{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#0b1b2b}
.ml-page .kaf-fc__b b{margin-top:3px;font-size:16px}
.ml-page .kaf-fc__b small{margin-top:4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .kaf-fc .kaf-meta{margin-top:auto;padding-top:10px}   /* at the card's foot (user, 2026-12-02) */
.ml-page .ml-fcgo{position:absolute;top:14px;right:14px;color:#e2661a;transition:transform .2s}
.ml-page .kaf-fc:hover .ml-fcgo{transform:translateX(3px)}
/* pathways: the level legend wraps inside its card */
.ml-page .klw-legend{display:grid;grid-template-columns:auto repeat(3,minmax(0,1fr));align-items:center;justify-content:stretch;gap:10px 24px;white-space:normal}
.ml-page .klw-legend>span{min-width:0}
.ml-page .klw-legend>span>span:last-child{display:block;min-width:0}
@container klw (max-width:1000px){.ml-page .klw-legend{grid-template-columns:minmax(0,1fr)}}
/* journey: each step one row (icon · name · line), no tall narrow columns */
.ml-page .ml-jsteps{display:grid;gap:10px;margin:0;padding:0;list-style:none}
.ml-page .ml-jsteps>li{display:grid;grid-template-columns:52px minmax(0,1fr);gap:18px;align-items:center;padding:14px 20px}
.ml-page .ml-jic{position:relative;display:grid;place-items:center;width:52px;height:52px;border-radius:14px;color:var(--c);background:color-mix(in srgb,var(--c) 13%,#fff)}
.ml-page .ml-jn{position:absolute;top:-7px;left:-7px;display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:var(--c);color:#fff;font-size:12px;font-weight:800;line-height:1;box-shadow:0 0 0 3px #fff}
.ml-page .ml-jt{display:grid;grid-template-columns:120px minmax(0,1fr);gap:4px 18px;align-items:center}
.ml-page .ml-jt h3{margin:0;font-size:17px;font-weight:800}
.ml-page .ml-jt p{margin:0;font-size:14.5px;line-height:1.5;color:#5b6470}
@container klw (max-width:640px){.ml-page .ml-jt{grid-template-columns:minmax(0,1fr)}.ml-page .ml-jsteps>li{gap:14px;padding:14px 16px}}
/* skills: the knowledge-to-capability strip in one row, the button on the right */
.ml-page .klw-k2c{display:grid;grid-template-columns:auto auto minmax(0,1fr) auto;justify-content:stretch;gap:14px 24px;padding:20px 26px}
.ml-page .klw-k2c>span{max-width:none}
.ml-page .klw-k2c>.klw-btn{margin:0;white-space:nowrap}
@container klw (max-width:900px){.ml-page .klw-k2c{grid-template-columns:auto minmax(0,1fr)}.ml-page .klw-k2c>span,.ml-page .klw-k2c>.klw-btn{grid-column:1/-1}.ml-page .klw-k2c>.klw-btn{justify-self:start;white-space:normal}}
/* delivery: what you can expect, the list in two columns */
.ml-page .klw-expect ul{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 36px}
.ml-page .klw-expect li{align-items:flex-start}
.ml-page .klw-expect li svg{flex:none;margin-top:2px}
@container klw (max-width:640px){.ml-page .klw-expect ul{grid-template-columns:minmax(0,1fr)}}
/* training in practice: the rows line up across the three cards (subgrid); on desktop the four rows are equal (every
   description is 3 lines there, user 2026-12-02) */
.ml-page .klw-case{display:grid;grid-row:span 5;grid-template-rows:subgrid;row-gap:0}
.ml-page .klw-case dl{display:contents}
@container klw (max-width:640px){.ml-page .klw-case dl>div{grid-template-columns:minmax(0,1fr)}.ml-page .klw-case dt{padding:12px 16px 2px}.ml-page .klw-case dd{border-left:0;padding:0 16px 12px 49px}}
@container klw (min-width:901px){.ml-page #ml-practice .klw-g3{grid-template-rows:auto repeat(4,1fr);row-gap:0}}   /* one row of cards: a row gap would be shared out unevenly by the subgrid rows */
/* related topics: every card the same height, "Explore" at the foot */
.ml-page #ml-related .klw-g3{grid-auto-rows:1fr}
.ml-page #ml-related .klw-g3>li{display:flex}
/* real feedback: logo + quote mark, quote, organisation; the three rows line up (subgrid) */
/* (the starter's map, unused here): the map in a card, the legend under it (no longer over the map) */
.ml-page .kaf-del__map--r3{padding:0;background:none;border:0;box-shadow:none}
.ml-page .kaf-del__map--r3 .kaf-mapbox{width:100%}
.ml-page .kaf-mapbox .kti-map{max-width:540px}
.ml-page .kaf-legend--v{position:static;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));width:auto;max-width:none;gap:12px 16px;margin:10px 0 0;padding:0;border:0;background:none}
@container klw (max-width:640px){.ml-page .kaf-legend--v{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:400px){.ml-page .kaf-legend--v{grid-template-columns:minmax(0,1fr)}}
/* ---------------------------------------------------------------- Costa Rica layer (Stage 2, 2026-12-08): the mock-ups' layouts in the mixed finish (DESIGN.md → Look) */
.ml-page.klw{--crleaf:#2d9035;--crsky:#147cbe;--crorange:#ee7223;--crpurple:#9f49af;--crmagenta:#b722a7;--crdeep:#00543e;--navy:#0b1b2b;--ink:#0b1b2b;--text:#2b3442;--muted:#5b6470;--line:#dde6e3;--bg:#fafbfb;--bg2:#f4f7f6;background:#fafbfb;color:#2b3442;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.ml-page .klw-sec{background:#fafbfb}
.ml-page h1,.ml-page h2{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.01em}
.ml-page h2,.ml-page h3{color:#0b1b2b}
.ml-page h3{font-family:Inter,system-ui,sans-serif}
.ml-page .cr-serif,.ml-page .cr-caps h3,.ml-page .cr-path h3,.ml-page .cr-jy h3,.ml-page .cr-outc h3,.ml-page .cr-skill h3,.ml-page .cr-app__h h3,.ml-page .cr-dsteps h3,.ml-page .cr-expect h3,.ml-page .cr-std__h h3,.ml-page .cr-fac h3,.ml-page .cr-case__ph h3,.ml-page .cr-ins h3,.ml-page .cr-rel h3,.ml-page .cr-acc__t,.ml-page .cr-band .klw-gband__t b{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.005em}
/* section heads: the mock-ups' serif H2 at Nigeria's size and spacing, no eyebrow, no line */
.ml-page .cr-head{max-width:none;margin:0 0 22px;padding:0;text-align:left}
.ml-page .cr-head h2{margin:0;font-size:clamp(28px,2.9cqw,40px);line-height:1.12;color:#0b1b2b}
.ml-page .cr-head h2::after,.ml-page .cr-head h2::before{display:none}
.ml-page .cr-head .klw-lead{margin:10px 0 0;max-width:820px;font-size:17px;line-height:1.6;color:#2b3442}
/* bare coloured icons (the mock-ups'), cards with Nigeria's radius and shadow and the mock-ups' thin warm border */
.ml-page .cr-ic{display:inline-grid;place-items:center;flex:none;color:var(--c)}
.ml-page .cr-ic svg{display:block}
.ml-page .klw-card{border:1px solid #dde6e3;border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(11,27,43,.45);transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1),border-color .35s}
.ml-page .klw-card:hover{transform:none;box-shadow:0 14px 30px -24px rgba(11,27,43,.45)}
/* solid tag pills, pale level chips (the mock-ups' legend: Foundation blue · Intermediate olive · Advanced peach) */
.ml-page .cr-tag{display:inline-block;justify-self:start;align-self:start;padding:4px 10px;border-radius:6px;background:color-mix(in srgb,var(--c) 82%,#000);color:#fff;font-size:12.5px!important;font-weight:700;line-height:1.35;letter-spacing:.01em}
.ml-page .cr-tag--up{font-size:12px!important;text-transform:uppercase;letter-spacing:.06em}
.ml-page .cr-lv{display:inline-block;padding:3px 12px;border-radius:99px;font-size:12.5px;font-weight:700;line-height:1.5;white-space:nowrap}
.ml-page .cr-lv--f{background:#ddf5de;color:#1e7a36}
.ml-page .cr-lv--i{background:#dcebfa;color:#0f5c94}
.ml-page .cr-lv--a{background:#f1e1f5;color:#7d2f8e}
/* buttons: Nigeria's shape, the mock-ups' coral and white outline; no arrows in the hero and CTA (U32) */
.ml-page .cr-btns{display:flex;flex-wrap:wrap;gap:14px;margin-top:24px}
.ml-page .cr-btn{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 26px;border-radius:12px;font-size:16px;font-weight:800;line-height:1;white-space:nowrap;text-decoration:none;transition:background .2s,color .2s,border-color .2s,transform .2s}
.ml-page .cr-btn--fill{background:#00543e;color:#fff!important;box-shadow:0 14px 28px -14px rgba(0,84,62,.9)}
.ml-page .cr-btn--fill:hover{background:#004734;transform:translateY(-1px)}
.ml-page .cr-btn--light{border:2px solid rgba(255,255,255,.9);background:transparent;color:#fff!important}
.ml-page .cr-btn--light:hover{background:#fff;color:#0b1b2b!important}
.ml-page .cr-go{display:inline-flex;align-items:center;gap:6px;font-size:14.5px;font-weight:700;line-height:1.35;color:#1660a8!important;text-decoration:none}
.ml-page .cr-go svg{flex:none;transition:transform .2s}
.ml-page a:hover .cr-go svg,.ml-page .cr-go:hover svg{transform:translateX(3px)}
/* the azulejo corner: a quarter circle of tiles in a band's bottom-right corner, behind nothing (U24) */
/* card bands: cream, a bare gold icon, the serif title, the coral button, the tile corner */
.ml-page .klw-gband__btn{position:relative;z-index:1;display:inline-flex;align-items:center;justify-content:center;gap:10px;height:52px;padding:0 26px;border-radius:12px;background:#00543e;color:#fff!important;font-size:16px;font-weight:800;white-space:nowrap;text-decoration:none;box-shadow:0 12px 24px -12px rgba(0,84,62,.9);transition:background .2s,transform .2s}
.ml-page .klw-gband__btn:hover{background:#004734;transform:translateY(-1px)}
/* three-column card grids */
.ml-page .cr-g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
@container klw (max-width:1000px){.ml-page .cr-g3{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .cr-g3{grid-template-columns:minmax(0,1fr)}}

/* §1 hero: dark navy, copy left, the photo right fading in over a smooth S-curve (U27), the azulejo hanging from the top */

/* §2 what is: copy left, 4 square capability cards right; the 6 facts as a 3 × 2 strip; the course-count link */

/* §3 problems: bare icon left; tag · problem · line · course share rows across a row (U14) */
.ml-page .cr-probs{row-gap:0}
.ml-page .cr-prob{display:grid;grid-template-columns:auto minmax(0,1fr);grid-row:span 4;grid-template-rows:subgrid;column-gap:16px;row-gap:0;margin-bottom:16px;padding:20px 22px 18px}
.ml-page .cr-prob>.cr-ic{grid-column:1;grid-row:1/span 4;align-self:start;margin-top:2px}
.ml-page .cr-prob>:not(.cr-ic){grid-column:2}
.ml-page .cr-prob h3{margin:12px 0 0;font-size:18px;font-weight:800;line-height:1.3}
.ml-page .cr-prob p{margin:8px 0 0;font-size:14.5px;line-height:1.5;color:#5b6470}
.ml-page .cr-prob__go{margin-top:12px;align-self:end}
@container klw (max-width:420px){.ml-page .cr-prob{grid-row:auto;grid-template-rows:none;grid-template-columns:minmax(0,1fr)}.ml-page .cr-prob>.cr-ic{grid-row:auto;margin-bottom:10px}.ml-page .cr-prob>:not(.cr-ic){grid-column:1}}

/* §4 featured: icon left; tag · course · line, then audience | level under a rule, then View course; rows shared (U14) */
.ml-page .cr-fcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:16px;row-gap:0;margin:0;padding:0;list-style:none}
.ml-page .cr-fcs>li{display:grid;grid-row:span 5;grid-template-rows:subgrid;margin-bottom:16px}
.ml-page .cr-fc{display:grid;grid-row:1/-1;grid-template-rows:subgrid;grid-template-columns:auto minmax(0,1fr);column-gap:16px;row-gap:0;padding:20px 22px 18px;color:inherit!important;text-decoration:none}
.ml-page .cr-fc>.cr-ic{grid-column:1;grid-row:1/span 3;align-self:start;margin-top:4px}
.ml-page .cr-fc>.cr-tag,.ml-page .cr-fc__t,.ml-page .cr-fc__l{grid-column:2}
.ml-page .cr-fc__t{display:block;margin-top:10px;font-size:19px;font-weight:800;line-height:1.25;color:#0b1b2b}
.ml-page .cr-fc__l{display:block;margin-top:6px;font-size:14.5px;line-height:1.5;color:#5b6470}
.ml-page .cr-fc__m{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);margin-top:16px;padding-top:14px;border-top:1px solid #e3ebe8;font-size:13.5px;line-height:1.35;color:#2b3442}
.ml-page .cr-fc__m>span{display:flex;align-items:center;gap:8px}
.ml-page .cr-fc__m>span+span{padding-left:14px;border-left:1px solid #e3ebe8}
.ml-page .cr-fc__m svg{flex:none;color:var(--c)}
.ml-page .cr-fc__go{grid-column:1/-1;align-self:end;margin-top:14px;font-size:15.5px;font-weight:800}
@container klw (max-width:1000px){.ml-page .cr-fcs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .cr-fcs{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:420px){.ml-page .cr-fcs>li,.ml-page .cr-fc{grid-row:auto;grid-template-rows:none}.ml-page .cr-fc{grid-template-columns:minmax(0,1fr)}.ml-page .cr-fc>.cr-ic{grid-row:auto;margin-bottom:8px}.ml-page .cr-fc>.cr-tag,.ml-page .cr-fc__t,.ml-page .cr-fc__l{grid-column:1}}

/* §5 the catalogue accordion: the open bar navy, closed bars white; course cards 4-up inside (Nigeria's accordion mechanics) */
.ml-page .cr-acc{display:grid;gap:10px}
.ml-page .cr-acc__it{border:1px solid #dde6e3;border-radius:14px;background:#fff;box-shadow:0 10px 26px -22px rgba(11,27,43,.45);overflow:hidden;transition:border-color .2s,box-shadow .2s}
.ml-page .cr-acc__it.is-open{border-color:#046b51;box-shadow:0 18px 36px -26px rgba(11,27,43,.6)}
.ml-page .cr-acc__hh{margin:0;font-size:inherit;line-height:inherit}
.ml-page .cr-acc__hh::after{display:none}
.ml-page .cr-acc__h{display:grid;grid-template-columns:auto auto auto minmax(0,1fr);align-items:center;gap:18px;width:100%;margin:0;padding:12px 20px;border:0;border-radius:0;background:#fff;color:#0b1b2b;font:inherit;text-align:left;cursor:pointer;box-shadow:none;text-transform:none;letter-spacing:normal}
.ml-page .cr-acc__h:hover,.ml-page .cr-acc__h:focus{background:#f3f8f5;color:#0b1b2b}
.ml-page .cr-acc__it.is-open .cr-acc__h{background:linear-gradient(90deg,#00543e 0,#046b51 100%);color:#fff}
.ml-page .cr-acc__ic{display:grid;place-items:center;color:var(--c)}
.ml-page .cr-acc__it.is-open .cr-acc__ic{color:#fff}
.ml-page .cr-acc__t{font-size:20px;line-height:1.25}
.ml-page .cr-acc__n{padding:4px 14px;border-radius:99px;background:#e6f0ec;color:#0b1b2b;font-size:14px;font-weight:700;white-space:nowrap}
.ml-page .cr-acc__it.is-open .cr-acc__n{background:rgba(255,255,255,.16);color:#fff}
.ml-page .cr-acc__chev{justify-self:end;display:grid;place-items:center;width:34px;height:34px;transition:transform .25s}
.ml-page .cr-acc__it.is-open .cr-acc__chev{transform:rotate(180deg)}
.ml-page .cr-acc__p{padding:14px 20px 6px;background:#fff}
.ml-page .cr-acc__line{margin:0 0 12px;font-size:14.5px;line-height:1.5;color:#5b6470}
.ml-page .cr-acc__g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 12px;margin:0;padding:0;list-style:none}
.ml-page .cr-acc__g>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;margin-bottom:12px}
.ml-page .cr-cc{display:grid;grid-row:1/-1;grid-template-rows:subgrid;row-gap:0;padding:14px 16px;color:inherit!important;text-decoration:none;box-shadow:none}
.ml-page .cr-cc b{font-size:15.5px;font-weight:800;line-height:1.3;color:#046b51}
.ml-page .cr-cc small{display:-webkit-box;margin-top:6px;font-size:13.5px;line-height:1.45;color:#5b6470;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .cr-cc em{display:inline-flex;align-items:center;gap:6px;align-self:end;margin-top:10px;font-style:normal;font-size:14px;font-weight:700;color:#1660a8}
@container klw (max-width:1100px){.ml-page .cr-acc__g{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:860px){.ml-page .cr-acc__g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:560px){.ml-page .cr-acc__g{grid-template-columns:minmax(0,1fr)}.ml-page .cr-acc__h{grid-template-columns:auto minmax(0,1fr) auto;gap:6px 12px;padding:12px 14px}.ml-page .cr-acc__ic{grid-row:1/3}.ml-page .cr-acc__n{grid-column:2;grid-row:2;justify-self:start}.ml-page .cr-acc__chev{grid-column:3;grid-row:1/3}.ml-page .cr-acc__t{font-size:18px}.ml-page .cr-acc__p{padding:12px 12px 4px}}

/* §6 pathways: three tinted columns, rows shared (U14); numbered course rows with level chips; the legend bar */
.ml-page .cr-paths{row-gap:0}
.ml-page .cr-path{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:22px 20px 18px;border-color:color-mix(in srgb,var(--c) 22%,#fff)}
.ml-page .cr-path--f{background:linear-gradient(180deg,#e3f2e5 0,#f3f9f4 100%)}
.ml-page .cr-path--i{background:linear-gradient(180deg,#e3eef9 0,#f2f7fc 100%)}
.ml-page .cr-path--a{background:linear-gradient(180deg,#f3e4f6 0,#faf3fb 100%)}
.ml-page .cr-path__top{display:flex;align-items:center;gap:14px}
.ml-page .cr-path h3{margin:0;font-size:clamp(19px,1.7cqw,22px);line-height:1.2;color:color-mix(in srgb,var(--c) 70%,#00543e)}
.ml-page .cr-path__d{margin:10px 0 0;font-size:14.5px;line-height:1.5;color:#2b3442}
.ml-page .cr-path__lv{margin:14px 0 0;text-align:center}
.ml-page .cr-path__lv .cr-lv{padding:6px 22px;font-size:14px}
.ml-page .cr-path ol{display:grid;gap:8px;margin:14px 0 0;padding:0;list-style:none}
.ml-page .cr-path ol li{margin:0;padding:0}
.ml-page .cr-path ol li::before{display:none}
.ml-page .cr-path ol a{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:12px;min-height:54px;padding:8px 12px;border:1px solid rgba(11,27,43,.07);border-radius:12px;background:#fff;color:#0b1b2b!important;font-size:14.5px;font-weight:600;line-height:1.3;text-decoration:none;transition:transform .2s,box-shadow .2s}
.ml-page .cr-path ol a:hover{transform:translateX(3px);box-shadow:0 8px 18px -12px rgba(11,27,43,.4)}
.ml-page .cr-num{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:color-mix(in srgb,var(--c) 85%,#000);color:#fff;font-size:13.5px;font-weight:800}
.ml-page .cr-legend{display:flex;flex-wrap:wrap;align-items:center;gap:10px 28px;margin:0;padding:14px 20px;border-color:#d6ead9;background:#eef6f0}
.ml-page .cr-legend>b{font-size:15px;color:#0b1b2b;white-space:nowrap}
.ml-page .cr-legend>span{display:flex;align-items:center;gap:8px;font-size:14px;line-height:1.4;color:#2b3442}
.ml-page .cr-legend strong{color:#0b1b2b}
.ml-page .cr-dot{display:inline-block;flex:none;width:14px;height:14px;border-radius:50%}
.ml-page .cr-dot--f{background:#147cbe}
.ml-page .cr-dot--i{background:#2d9035}
.ml-page .cr-dot--a{background:#00543e}
@container klw (max-width:640px){.ml-page .cr-path{grid-row:auto;grid-template-rows:none}}

/* §7 compare: a real table, the navy head row; phones: four stacked cards */
.ml-page .cr-cmp{overflow:hidden;padding:0}
.ml-page .cr-cmp table{width:100%;min-width:0;margin:0;border:0;border-collapse:collapse;table-layout:fixed;background:#fff}
.ml-page .cr-cmp thead th{padding:16px;border:0;background:#036149;color:#fff;font-size:16px;font-weight:800;line-height:1.25;text-align:left;vertical-align:middle}
.ml-page .cr-cmp thead th:first-child{width:170px;background:#00543e}
.ml-page .cr-cmp thead a{display:flex;align-items:center;gap:12px;color:#fff!important;text-decoration:none}
.ml-page .cr-cmp thead a:hover span{text-decoration:underline}
.ml-page .cr-cmp thead svg{flex:none;color:#fff}
.ml-page .cr-cmp tbody th{padding:16px 18px;border:0;border-top:1px solid #e3ebe8;background:#f5f9f7;font-size:15.5px;font-weight:800;color:#0b1b2b;text-align:left;vertical-align:middle}
.ml-page .cr-cmp td{padding:16px 18px;border:0;border-top:1px solid #e3ebe8;border-left:1px solid #e3ebe8;font-size:14.5px;line-height:1.5;color:#2b3442;vertical-align:middle;background:#fff}
.ml-page .cr-cmp tbody tr:first-child td{text-align:center}
.ml-page .cr-ccards{display:none;margin:0;padding:0;list-style:none}
.ml-page .cr-ccard{display:block;overflow:hidden;padding:0;color:inherit!important;text-decoration:none}
.ml-page .cr-ccard__h{display:flex;align-items:center;gap:12px;padding:14px 16px;background:#036149;color:#fff}
.ml-page .cr-ccard__h b{font-size:16.5px;line-height:1.3;color:#fff}
.ml-page .cr-ccard__b{display:grid;gap:10px;padding:14px 16px 16px;font-size:14.5px;line-height:1.5;color:#2b3442}
.ml-page .cr-ccard__b small{display:block;margin-bottom:2px;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#5b6470}
@container klw (max-width:1000px){.ml-page .cr-cmp thead th{padding:12px 10px;font-size:14px}.ml-page .cr-cmp thead th:first-child{width:120px}.ml-page .cr-cmp thead a{gap:8px}.ml-page .cr-cmp tbody th,.ml-page .cr-cmp td{padding:12px 10px;font-size:13.5px}}
@container klw (max-width:767px){.ml-page .cr-cmp{display:none}.ml-page .cr-ccards{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}}

/* §8 journey: the steps down a coloured line through numbered circles (U26), the outcomes card beside them */
.ml-page .cr-journey{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:24px;align-items:stretch}
.ml-page .cr-jys{position:relative;display:grid;gap:12px;margin:0;padding:0 0 0 62px;list-style:none}
.ml-page .cr-jys::before{content:"";position:absolute;left:21px;top:30px;bottom:30px;width:4px;border-radius:2px;background:linear-gradient(180deg,#147cbe,#2d9035,#2d9035,#ee7223,#00543e)}
.ml-page .cr-jy{position:relative;display:grid;grid-template-columns:40px 130px minmax(0,1fr);align-items:center;gap:18px;margin:0;padding:14px 20px}
.ml-page .cr-jy::before{display:none}
.ml-page .cr-jy__n{position:absolute;left:-62px;top:50%;display:grid;place-items:center;width:46px;height:46px;transform:translateY(-50%);border:4px solid #fafbfb;border-radius:50%;background:var(--c);color:#fff;font-size:18px;font-weight:800;line-height:1;box-shadow:0 6px 14px -6px rgba(11,27,43,.5)}
.ml-page .cr-jy h3{margin:0;font-size:20px;line-height:1.2;color:color-mix(in srgb,var(--c) 65%,#00543e)}
.ml-page .cr-jy p{margin:0;font-size:14.5px;line-height:1.5;color:#5b6470}
.ml-page .cr-outc{display:flex;flex-direction:column;padding:22px 24px;border-color:#d6ead9;background:linear-gradient(180deg,#e6f3e8 0,#f5f9f7 100%)}
.ml-page .cr-outc h3{display:flex;align-items:center;gap:12px;margin:0;font-size:24px;line-height:1.2}
.ml-page .cr-outc__p{margin:4px 0 10px 42px;font-size:14px;color:#5b6470}
.ml-page .cr-outc ul{flex:1 1 auto;display:flex;flex-direction:column;justify-content:space-between;margin:0;padding:0;list-style:none}
.ml-page .cr-outc li{display:flex;align-items:center;gap:12px;margin:0;padding:9px 0;border-bottom:1px solid #d6ead9;font-size:15.5px;line-height:1.4;color:#0b1b2b}
.ml-page .cr-outc li::before{display:none}
.ml-page .cr-outc li:last-child{border-bottom:0}
.ml-page .cr-outc li svg{flex:none;color:#2d9035}
@container klw (max-width:1100px){.ml-page .cr-journey{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:640px){.ml-page .cr-jys{padding-left:52px}.ml-page .cr-jys::before{left:17px}.ml-page .cr-jy{grid-template-columns:34px minmax(0,1fr);gap:4px 14px;padding:14px 16px}.ml-page .cr-jy .cr-ic{grid-row:1/3}.ml-page .cr-jy p{grid-column:2}.ml-page .cr-jy__n{left:-52px;width:38px;height:38px;font-size:16px}.ml-page .cr-jy h3{font-size:18px}}

/* §9 skills: six tall cards in a row (icon · title · line · level chip), rows shared (U14) */
.ml-page .cr-skills{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:0 14px;margin:0;padding:0;list-style:none}
.ml-page .cr-skill{display:grid;grid-row:span 4;grid-template-rows:subgrid;justify-items:center;row-gap:0;margin-bottom:14px;padding:22px 14px 18px;text-align:center}
.ml-page .cr-skill h3{margin:14px 0 0;font-size:19px;line-height:1.2}
.ml-page .cr-skill p{margin:8px 0 0;font-size:14px;line-height:1.5;color:#5b6470}
.ml-page .cr-skill .cr-lv{align-self:end;margin-top:14px}
@container klw (max-width:1150px){.ml-page .cr-skills{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .cr-skills{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:420px){.ml-page .cr-skills{grid-template-columns:minmax(0,1fr)}}

/* §10 applications: icon + serif title, four navy ticks */
.ml-page .cr-apps{row-gap:0}
.ml-page .cr-app{display:grid;grid-row:span 5;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:20px 22px 18px}
.ml-page .cr-app__h{display:flex;align-items:center;gap:14px;margin-bottom:12px}
.ml-page .cr-app__h h3{margin:0;font-size:21px;line-height:1.2}
.ml-page .cr-app ul{display:contents}
.ml-page .cr-app li{display:flex;gap:10px;align-items:flex-start;margin:0;padding:9px 0 0;font-size:14.5px;line-height:1.45;color:#2b3442}
.ml-page .cr-app li::before{display:none}
.ml-page .cr-app li svg{flex:none;margin-top:1px;color:#0b1b2b}

/* §11 Costa Rica context: the photo from the page's left edge, 4 cards + 2 solid fact tiles + the towns on the right */

/* §12 delivery: five step cards, arrows in the gaps on their own (U26); what you can expect under them */
.ml-page .cr-dsteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));column-gap:34px;row-gap:0;margin:0 0 20px;padding:0;list-style:none}
.ml-page .cr-dsteps>li{position:relative;display:grid;grid-row:span 3;grid-template-rows:subgrid;justify-items:center;row-gap:0;margin:0;padding:20px 16px 18px;text-align:center}
.ml-page .cr-dsteps>li::before{display:none}
.ml-page .cr-dsteps h3{margin:12px 0 0;font-size:19px;line-height:1.2}
.ml-page .cr-dsteps p{margin:8px 0 0;font-size:14px;line-height:1.5;color:#5b6470}
.ml-page .cr-dsteps__arr{position:absolute;top:50%;right:-27px;display:grid;place-items:center;width:20px;transform:translateY(-50%);color:#0b1b2b}
.ml-page .cr-expect{padding:20px 24px}
.ml-page .cr-expect h3{display:flex;align-items:center;gap:12px;margin:0 0 12px;font-size:22px;line-height:1.2}
.ml-page .cr-expect ul{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:10px 24px;margin:0;padding:0;list-style:none}
.ml-page .cr-expect li{display:flex;gap:10px;align-items:flex-start;margin:0;font-size:15px;line-height:1.45;color:#0b1b2b}
.ml-page .cr-expect li::before{display:none}
.ml-page .cr-expect li svg{flex:none;margin-top:1px;color:#2d9035}
@container klw (max-width:1100px){.ml-page .cr-dsteps{grid-template-columns:minmax(0,1fr);row-gap:30px}.ml-page .cr-dsteps>li{grid-row:auto;grid-template-rows:none;grid-template-columns:40px 170px minmax(0,1fr);align-items:center;justify-items:start;column-gap:18px;padding:14px 20px;text-align:left}.ml-page .cr-dsteps h3,.ml-page .cr-dsteps p{margin:0}.ml-page .cr-dsteps__arr{top:auto;right:auto;bottom:-27px;left:50%;transform:translateX(-50%) rotate(90deg)}}
@container klw (max-width:560px){.ml-page .cr-dsteps>li{grid-template-columns:36px minmax(0,1fr);row-gap:4px}.ml-page .cr-dsteps>li .cr-ic{grid-row:1/3}.ml-page .cr-dsteps p{grid-column:2}}

/* §13 formats: the table with the navy head row, pale delivery chips, a tick per benefit; phones: stacked rows */
.ml-page .cr-fmtt{overflow:hidden;margin:0;border:1px solid #dde6e3;border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(11,27,43,.45)}
.ml-page .cr-fmtt table{width:100%;min-width:0;margin:0;border:0;border-collapse:collapse;table-layout:auto}
.ml-page .cr-fmtt thead th{padding:14px 16px;border:0;background:#036149;color:#fff;font-size:15.5px;font-weight:800;text-align:left;white-space:nowrap}
.ml-page .cr-fmtt thead th span{display:flex;align-items:center;gap:10px;color:#fff}
.ml-page .cr-fmtt thead svg{flex:none;color:#fff}
.ml-page .cr-fmtt tbody th,.ml-page .cr-fmtt td{padding:12px 16px;border:0;border-top:1px solid #e3ebe8;background:#fff;font-size:14.5px;line-height:1.45;color:#2b3442;text-align:left;vertical-align:middle}
.ml-page .cr-fmtt tbody tr:nth-child(even) th,.ml-page .cr-fmtt tbody tr:nth-child(even) td{background:#f7faf9}
.ml-page .cr-fmt{display:flex;align-items:center;gap:12px;font-size:16px;font-weight:800;color:#0b1b2b;white-space:nowrap}
/* column widths (first build: the benefits column was squeezed by the long Best-for lines) */
.ml-page .cr-fmtt thead th:nth-child(1){width:18%}.ml-page .cr-fmtt thead th:nth-child(2){width:13%}.ml-page .cr-fmtt thead th:nth-child(3){width:22%}.ml-page .cr-fmtt thead th:nth-child(4){width:20%}.ml-page .cr-fmtt thead th:nth-child(5){width:27%}
.ml-page .cr-fmtt td[data-l=Duration]{white-space:nowrap}
.ml-page .cr-fmtt td small{display:block;font-size:13px;color:#5b6470}
.ml-page .cr-chip{display:inline-block;margin:2px 6px 2px 0;padding:4px 12px;border-radius:99px;font-size:13px;font-weight:700;line-height:1.4;white-space:nowrap}
.ml-page .cr-chip--o{background:#dcebfa;color:#0f5c94}
.ml-page .cr-chip--v{background:#ddf5de;color:#1e7a36}
.ml-page .cr-chip--b{background:#f1e1f5;color:#7d2f8e}
.ml-page .cr-fmtt td ul{display:grid;gap:4px;margin:0;padding:0;list-style:none}
.ml-page .cr-fmtt td li{display:flex;gap:8px;align-items:flex-start;margin:0;font-size:14px}
.ml-page .cr-fmtt td li::before{display:none}
.ml-page .cr-fmtt td li svg{flex:none;margin-top:2px;color:#2d9035}
@container klw (max-width:1100px){.ml-page .cr-fmtt thead th,.ml-page .cr-fmt{white-space:normal}.ml-page .cr-fmtt thead th,.ml-page .cr-fmtt tbody th,.ml-page .cr-fmtt td{padding:10px 10px}}
/* 768–900: five columns are too tight (the report's 768 has no scrollbar, so the phone stack did not apply): stack up to 900 */
@container klw (max-width:900px){.ml-page .cr-fmtt thead{display:none}.ml-page .cr-fmtt table,.ml-page .cr-fmtt tbody,.ml-page .cr-fmtt tr,.ml-page .cr-fmtt th,.ml-page .cr-fmtt td{display:block;width:100%}.ml-page .cr-fmtt tr{padding:6px 0;border-bottom:1px solid #e3ebe8}.ml-page .cr-fmtt tbody th,.ml-page .cr-fmtt td{padding:6px 16px!important;border:0!important}.ml-page .cr-fmtt td[data-l]::before{content:attr(data-l);display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#5b6470}.ml-page .cr-fmtt td[data-l=Duration]{white-space:normal}}
@container klw (max-width:767px){.ml-page .cr-fmtt tbody tr{padding:6px 0}.ml-page .cr-fmtt tbody tr:nth-child(even) th,.ml-page .cr-fmtt tbody tr:nth-child(even) td{background:#fff}}

/* §14 standard vs customised: the pale blue and pale cream panels, then the five icon steps with the coral button and the tile */
.ml-page .cr-std{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.ml-page .cr-std__box{padding:22px 26px}
.ml-page .cr-std__box--s{border-color:#d5ead9;background:linear-gradient(180deg,#e6f3e8 0,#f3f9f4 100%)}
.ml-page .cr-std__box--c{border-color:#f0d8e7;background:linear-gradient(180deg,#faeef6 0,#fdf6fa 100%)}
.ml-page .cr-std__h{display:flex;align-items:center;gap:16px;margin-bottom:14px}
.ml-page .cr-std__h h3{margin:0;font-size:clamp(22px,2cqw,28px);line-height:1.2}
.ml-page .cr-std__box ul{display:grid;gap:10px;margin:0;padding:0;list-style:none}
.ml-page .cr-std__box li{display:flex;gap:12px;align-items:flex-start;margin:0;font-size:15.5px;line-height:1.45;color:#0b1b2b}
.ml-page .cr-std__box li::before{display:none}
.ml-page .cr-std__box li svg{flex:none;margin-top:1px;color:#2d9035}
@container klw (max-width:767px){.ml-page .cr-std{grid-template-columns:minmax(0,1fr)}.ml-page .cr-std__box{padding:20px 18px}}

/* §15 facilitators: icon left, serif title, line */
/* icon · title · line, the title and line rows shared across a row (U14: one title wraps at 768) */

/* §16 testimonials: a coloured quote mark, the quote, the logo beside the organisation */
.ml-page .cr-rvs{row-gap:0}
.ml-page .cr-rv{position:relative;display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:22px 24px 20px}
.ml-page .cr-rv__q{display:block;height:40px;font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-size:70px;font-weight:800;line-height:1;color:var(--c)}
.ml-page .cr-rv blockquote{margin:6px 0 0;padding:0;border:0;background:none;font-size:16.5px;font-style:italic;line-height:1.6;color:#0b1b2b;quotes:none}
.ml-page .cr-rv blockquote::before,.ml-page .cr-rv blockquote::after{display:none}
.ml-page .cr-rv__by{display:flex;align-self:start;align-items:center;gap:14px;margin:18px 0 0;padding-top:16px;border-top:1px solid #e3ebe8}
.ml-page .cr-rv__logo{flex:none;display:grid;place-items:center;width:76px;height:58px;overflow:hidden;border:1px solid #e3ebe8;border-radius:10px;background:#fff}
.ml-page .cr-rv__logo img{display:block;width:auto;height:auto;max-width:64px;max-height:48px;object-fit:contain}
.ml-page .cr-rv__by b{display:block;font-size:15px;line-height:1.35;color:#0b1b2b}
.ml-page .cr-rv__by small{display:block;margin-top:2px;font-size:13px;color:#5b6470}
.ml-page .cr-more{margin:20px 0 0;text-align:center}
.ml-page .cr-more .cr-go{font-size:16.5px;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px}

/* §17 training in practice: a landscape photo head with the title over it (soft text-shadow, no overlay: U16), four labelled rows shared across the cards */
.ml-page .cr-cases{row-gap:0}
.ml-page .cr-case{display:grid;grid-row:span 5;grid-template-rows:subgrid;row-gap:0;overflow:hidden;margin-bottom:16px;padding:0}
.ml-page .cr-case__ph{position:relative;aspect-ratio:2/1;overflow:hidden;background:#036149}
.ml-page .cr-case__ph picture,.ml-page .cr-case__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .cr-case__tag{position:absolute;top:12px;left:12px;padding:5px 12px;border-radius:8px;background:#147cbe;color:#fff;font-size:13px;font-weight:700;line-height:1.3}
.ml-page .cr-case__ph h3{position:absolute;right:16px;bottom:12px;left:16px;margin:0;font-size:clamp(20px,1.8cqw,25px);line-height:1.15;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.65),0 0 24px rgba(0,0,0,.55)}
.ml-page .cr-case dl{display:contents}
.ml-page .cr-case dl>div{display:grid;grid-template-columns:130px minmax(0,1fr);gap:12px;align-items:start;margin:0 18px;padding:12px 0;border-bottom:1px solid #e3ebe8}
.ml-page .cr-case dl>div:last-child{border-bottom:0;padding-bottom:16px}
.ml-page .cr-case dt{display:flex;align-items:center;gap:10px;font-size:15px;font-weight:800;color:#0b1b2b}
.ml-page .cr-case dd{margin:0;font-size:13.5px;line-height:1.45;color:#2b3442}
@container klw (max-width:1000px){.ml-page .cr-cases,.ml-page .cr-case{grid-row:auto;grid-template-rows:none}.ml-page .cr-cases{row-gap:16px}.ml-page .cr-case{display:block;margin-bottom:0}}
@container klw (max-width:767px){.ml-page .cr-case__ph{aspect-ratio:auto;padding:52px 16px 14px}.ml-page .cr-case__ph picture{display:none}.ml-page .cr-case__ph h3{position:static;text-shadow:none}}
@container klw (max-width:480px){.ml-page .cr-case dl>div{grid-template-columns:minmax(0,1fr);gap:4px}}

/* §18 insights: five cards in a row, rows shared (U14) */
.ml-page .cr-ins5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0 14px;margin:0;padding:0;list-style:none}
.ml-page .cr-ins{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;align-content:start;margin-bottom:14px;padding:20px 18px}
.ml-page .cr-ins h3{margin:14px 0 0;font-size:19px;line-height:1.2}
.ml-page .cr-ins p{margin:8px 0 0;font-size:14px;line-height:1.5;color:#5b6470}
@container klw (max-width:1100px){.ml-page .cr-ins5{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:767px){.ml-page .cr-ins5{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:480px){.ml-page .cr-ins5{grid-template-columns:minmax(0,1fr)}}

/* §19 related: icon left · serif title · line · the hub tab it opens */
.ml-page .cr-rels>li{display:flex}
.ml-page .cr-rel{flex:1;display:grid;grid-template-columns:auto minmax(0,1fr);gap:16px;align-items:start;padding:20px 22px;color:inherit!important;text-decoration:none}
.ml-page .cr-rel__t{display:flex;flex-direction:column;height:100%}
.ml-page .cr-rel h3{margin:0;font-size:20px;line-height:1.2}
.ml-page .cr-rel p{margin:6px 0 0;font-size:14.5px;line-height:1.5;color:#5b6470}
.ml-page .cr-rel em{display:inline-flex;align-items:center;gap:6px;margin-top:auto;padding-top:10px;font-style:normal;font-size:14.5px;font-weight:700;color:#1660a8}
.ml-page .cr-rel em svg{transition:transform .2s}
.ml-page .cr-rel:hover em svg{transform:translateX(3px)}

/* §20 FAQ: the starter's two columns of five on the cream page */
.ml-page .ml-faqsec .klw-faq summary{font-weight:700;color:#0b1b2b}

/* §21 CTA: deep navy, centred serif H2, the points, the buttons (no arrows, U32), the service line; Lisbon at both sides */
.ml-page .cr-ctas{justify-content:center;flex-wrap:nowrap}
@container klw (max-width:767px){.ml-page .cr-ctas{flex-wrap:wrap}.ml-page .cr-cpts li,.ml-page .cr-serv li{padding:0 12px;border-left:0!important}}

/* ---------------------------------------------------------------- U37 (user, 2026-12-08): the sections alternate plain (the cream page) and floating
   panels inset from the page edges, pale azulejo blue (b) or warm sand (s), never two of a kind in a row; hero and CTA navy */
.ml-page .cr-localsec.cr-panel{overflow:clip}

/* ---------------------------------------------------------------- craft pass (design-rules.md → C1–C15, 2026-12-08) */
/* C3: balanced headings, no lone last words in paragraphs; C2: intros at most ~65 characters a line */
.ml-page h1,.ml-page h2,.ml-page h3{text-wrap:balance}
.ml-page p,.ml-page li,.ml-page dd,.ml-page blockquote{text-wrap:pretty}
.ml-page .cr-head .klw-lead,.ml-page .cr-what__txt p,.ml-page .cr-cta__in>p{max-width:65ch}
/* C2: card text 15px at least */
.ml-page .cr-prob p,.ml-page .cr-fc__l,.ml-page .cr-cc small,.ml-page .cr-path__d,.ml-page .cr-path ol a,.ml-page .cr-cmp td,.ml-page .cr-jy p,.ml-page .cr-skill p,.ml-page .cr-app li,.ml-page .cr-lcards p,.ml-page .cr-dsteps p,.ml-page .cr-fmtt td,.ml-page .cr-fmtt td li,.ml-page .cr-fac p,.ml-page .cr-case dd,.ml-page .cr-ins p,.ml-page .cr-rel p,.ml-page .cr-facts span,.ml-page .cr-acc__line,.ml-page .cr-ccard__b,.ml-page .cr-legend>span,.ml-page .cr-expect li,.ml-page .cr-outc li{font-size:15px}
/* C4: one spacing scale (4 · 8 · 12 · 16 · 24 · 32): heading → content 24, intro 12 under the heading, card → card 16, cards → band 24 */
.ml-page .cr-head{margin-bottom:24px}
.ml-page .cr-head .klw-lead{margin-top:12px}
.ml-page .cr-skills,.ml-page .cr-ins5{column-gap:16px}
.ml-page .cr-skill,.ml-page .cr-ins{margin-bottom:16px}
.ml-page .cr-jys{gap:16px}
.ml-page .cr-dsteps{column-gap:32px;margin-bottom:16px}
.ml-page .cr-dsteps__arr{right:-26px}
.ml-page .cr-std{gap:16px}
.ml-page .cr-more{margin-top:24px}
/* C5: one radius per level (cards 16, panels 32), one resting and one hover shadow, soft */
.ml-page .klw-card,.ml-page .klw-card:hover,.ml-page .cr-band .klw-gband__in,.ml-page .cr-acc__it,.ml-page .cr-acc__it.is-open,.ml-page .cr-fmtt,.ml-page .cr-ltiles li{box-shadow:0 1px 2px rgba(11,27,43,.06),0 8px 24px rgba(11,27,43,.08)}
/* C8 · C9: focus rings, a pressed state, named transitions on one easing, hover 150–250ms */
.ml-page .klw-card{transition:transform .22s cubic-bezier(.2,.7,.2,1),box-shadow .22s cubic-bezier(.2,.7,.2,1),border-color .22s cubic-bezier(.2,.7,.2,1)}
.ml-page a:focus-visible,.ml-page button:focus-visible,.ml-page summary:focus-visible{outline:2px solid #147cbe;outline-offset:2px}
.ml-page .cr-btn:active,.ml-page .klw-gband__btn:active{transform:translateY(1px)}
/* C7: a button label never wraps, from 320 to 1920 */
.ml-page .cr-btn,.ml-page .klw-gband__btn{white-space:nowrap}
@container klw (max-width:640px){.ml-page .klw-gband__btn{height:52px;min-height:0;padding:0 16px;white-space:nowrap}}
@container klw (max-width:420px){.ml-page .klw-gband__btn svg{display:none}.ml-page .cr-btn,.ml-page .klw-gband__btn{padding:0 14px;font-size:15px}}
/* ---------------------------------------------------------------- Costa Rica layer (Stage 2, 2026-12-16): the Costa Rica mock-ups' layouts in Nigeria's finish (DESIGN.md → Look) */
.ml-page.klw{font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.ml-page h1,.ml-page h2{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.02em;color:#0b1b2b}
.ml-page h3{color:#0b1b2b}
/* section heads: the eyebrow pill, the H2, the intro */
.ml-page .cr-eye{display:inline-block;margin:0 0 12px;padding:6px 14px;border-radius:99px;background:#ddf5de;color:#1e7a36;font-size:12.5px;font-weight:800;line-height:1.3;letter-spacing:.08em;text-transform:uppercase}
.ml-page .cr-head h2{font-size:clamp(28px,2.8cqw,40px);line-height:1.12}
.ml-page .cr-head .klw-lead{color:#2b3442}
.ml-page .klw-sec{background:#fafbfb;padding:64px 0}
@container klw (max-width:767px){.ml-page .klw-sec{padding:48px 0}}
/* U37 + U38: full width, square corners, each section its own light tone */
.ml-page .cr-panel{margin:0;border:0;border-radius:0}
.ml-page .cr-panel--m{background:linear-gradient(180deg,#eaf5ec 0,#f1f8f2 100%)}
.ml-page .cr-panel--b{background:linear-gradient(180deg,#e6eff3 0,#eef4f6 100%)}
.ml-page .cr-panel--c{background:linear-gradient(180deg,#faf5ea 0,#fbf8f1 100%)}
.ml-page .cr-panel--k{background:linear-gradient(180deg,#faeef5 0,#fcf4f8 100%)}
/* cards: white, 16px corners, the soft shadow; the bare Style D icons */
.ml-page .klw-card{border-color:#e1e9e6}
.ml-page .cr-ic svg,.ml-page .cr-li{display:block;flex:none}
/* solid tag pills in the accent, white capitals (the mock-ups'); level chips: Foundation green · Intermediate blue · Advanced purple */
.ml-page .cr-tag{background:var(--c);color:#fff;border-radius:5px;padding:3px 9px;font-weight:800}
.ml-page .cr-tag--up{letter-spacing:.05em}
.ml-page .cr-lv--f{background:#ddf5de;color:#1e7a36}
.ml-page .cr-lv--i{background:#dcebfa;color:#0f5c94}
.ml-page .cr-lv--a{background:#f1e1f5;color:#7d2f8e}
.ml-page .cr-dot--f{background:#2d9035}.ml-page .cr-dot--i{background:#147cbe}.ml-page .cr-dot--a{background:#9f49af}
/* buttons: deep green solid, green outline (light grounds); white and white outline on the CTA (no arrows, U32) */
.ml-page .cr-btns{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}
.ml-page .cr-btn{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 26px;border-radius:10px;font-size:16px;font-weight:800;line-height:1;white-space:nowrap;text-decoration:none;transition:background .2s,color .2s,border-color .2s,transform .2s}
.ml-page .cr-btn--fill{background:#00543e;color:#fff!important;box-shadow:0 12px 24px -14px rgba(0,84,62,.8)}
.ml-page .cr-btn--fill:hover{background:#004734;transform:translateY(-1px)}
.ml-page .cr-btn--line{border:2px solid #046b51;background:#fff;color:#00543e!important}
.ml-page .cr-btn--line:hover{background:#eaf5ec}
.ml-page .cr-btn--white{background:#fff;color:#00543e!important}
.ml-page .cr-btn--white:hover{background:#eaf5ec}
.ml-page .cr-btn--ghost{border:2px solid rgba(255,255,255,.9);background:transparent;color:#fff!important}
.ml-page .cr-btn--ghost:hover{background:#fff;color:#00543e!important}
.ml-page .cr-btn:active{transform:translateY(1px)}
.ml-page .cr-go{color:#1660a8!important}
.ml-page .cr-go span{text-decoration:underline;text-underline-offset:3px}
/* the hills (signature motif): behind the content, no height of their own (U24) */
.ml-page .cr-hills{position:absolute;left:0;right:0;bottom:0;z-index:0;display:block;width:100%;height:96px;pointer-events:none}

/* §1 hero: light, the photo on the right fading into the page (U27), 4 white tiles, the hills along the foot */
.ml-page .cr-hero{position:relative;overflow:hidden;padding:48px 0 80px;background:radial-gradient(60% 90% at 0% 0%,#eef7f0 0,rgba(238,247,240,0) 70%),linear-gradient(180deg,#f7fbf8 0,#fafbfb 100%)}
.ml-page .cr-hero__ph{position:absolute;top:0;right:0;bottom:0;width:calc(50cqw - 48px);-webkit-mask-image:linear-gradient(90deg,__MASK__);mask-image:linear-gradient(90deg,__MASK__)}
.ml-page .cr-hero__ph picture,.ml-page .cr-hero__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .cr-hills--hero{height:110px}
.ml-page .cr-hero__in{position:relative;z-index:2}
.ml-page .cr-hero__copy{max-width:min(620px,46cqw)}
.ml-page .cr-eye--hero{margin-bottom:16px;font-size:13px}
.ml-page .cr-hero h1{width:max-content;max-width:100%;margin:0;font-size:clamp(36px,3.9cqw,56px);line-height:1.06;color:#0b1b2b}
.ml-page .cr-hero h1 .ml-l{display:block;color:inherit}
.ml-page .cr-hero__sub{margin:14px 0 0;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:clamp(20px,1.8cqw,26px);font-weight:800;line-height:1.2;letter-spacing:-.01em;color:#e2661a}
.ml-page .cr-hero__sub span{display:block}
.ml-page .cr-hero__p{margin:14px 0 0;max-width:56ch;font-size:17px;line-height:1.6;color:#2b3442}
.ml-page .cr-htiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;max-width:none;margin:30px 0 0;padding:0;list-style:none}
.ml-page .cr-htiles li{display:flex;align-items:center;gap:12px;margin:0;padding:14px 16px;border:1px solid #e1e9e6;border-radius:14px;background:#fff;box-shadow:0 1px 2px rgba(11,27,43,.06),0 8px 24px rgba(11,27,43,.08)}
.ml-page .cr-htiles li::before{display:none}
.ml-page .cr-htiles b{display:block;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:18px;font-weight:800;line-height:1.2;color:#0b1b2b}
.ml-page .cr-htiles small{display:block;margin-top:2px;font-size:13.5px;line-height:1.35;color:#5b6470}
@container klw (max-width:900px){.ml-page .cr-htiles{grid-template-columns:repeat(2,minmax(0,1fr))}}   /* Tweaks 2 (user): the tiles on the content width */
@container klw (max-width:1000px){.ml-page .cr-hero__copy{max-width:56cqw}.ml-page .cr-hero__ph{width:calc(44cqw - 24px)}}
@container klw (max-width:767px){.ml-page .cr-hero{padding:32px 0 64px}.ml-page .cr-hero__ph{display:none}.ml-page .cr-hero__copy,.ml-page .cr-htiles{max-width:none}.ml-page .cr-btns .cr-btn{width:100%}.ml-page .cr-hero h1{width:auto}}
@container klw (max-width:420px){.ml-page .cr-htiles{grid-template-columns:minmax(0,1fr)}}

/* §2 what is (Tweaks 1, after Qatar's): copy left, 2 × 2 capability cards right; the facts panel (green-to-orange top line, 3 × 2 mini-cards, icon chips); the centred link */
.ml-page .cr-what{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,1fr);gap:40px;align-items:start}
.ml-page .cr-what__txt .cr-head{margin-bottom:18px}
.ml-page .cr-what__txt>p{margin:0 0 12px;max-width:62ch;font-size:17px;line-height:1.65;color:#2b3442}
.ml-page .cr-caps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.ml-page .cr-cap{margin:0;padding:22px}
.ml-page .cr-cap::before{display:none}
.ml-page .cr-cap:hover{transform:translateY(-3px)}
.ml-page .cr-tile,.ml-page .cr-fi{display:grid;place-items:center;flex:none;width:46px;height:46px;border-radius:14px}
.ml-page .cr-cap h3{margin:16px 0 0;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:19px;font-weight:800;line-height:1.25}
.ml-page .cr-cap p{min-height:3em;margin:6px 0 0;font-size:15px;line-height:1.5;color:#5b6470}   /* Tweaks 2: two lines each */
.ml-page .cr-facts{position:relative;overflow:hidden;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:32px 0 0;padding:24px;list-style:none;border:1px solid #d3e8d7;border-radius:18px;background:linear-gradient(160deg,#fff 0,#f5faf6 50%,#eaf5ec 100%);box-shadow:0 1px 2px rgba(11,27,43,.04),0 20px 44px -28px rgba(11,27,43,.28)}
.ml-page .cr-facts::before{content:"";position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,#00543e 0,#2d9035 55%,#ee7223 100%)}
.ml-page .cr-facts li{display:flex;gap:12px;align-items:center;margin:0;padding:18px;border:1px solid rgba(225,233,230,.9);border-radius:14px;background:rgba(255,255,255,.85);transition:transform .22s cubic-bezier(.2,.7,.2,1),border-color .22s,box-shadow .22s}
.ml-page .cr-facts li::before{display:none}
.ml-page .cr-facts li:hover{transform:translateY(-3px);border-color:color-mix(in srgb,var(--c) 28%,#fff);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--c) 45%,transparent)}
.ml-page .cr-facts b{display:block;font-size:16px;line-height:1.3;color:#0b1b2b}
.ml-page .cr-facts li>span:last-child{font-size:15px;line-height:1.5;color:#2b3442}
.ml-page .cr-more{margin:28px 0 0;text-align:center}
.ml-page .cr-more a{display:inline-flex;align-items:center;gap:8px;font-size:16px;font-weight:700;color:#00543e!important;text-decoration:none}
.ml-page .cr-more a:hover{text-decoration:underline;text-underline-offset:4px}
@container klw (max-width:1100px){.ml-page .cr-what{grid-template-columns:minmax(0,1fr)}.ml-page .cr-facts{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .cr-caps,.ml-page .cr-facts{grid-template-columns:minmax(0,1fr)}.ml-page .cr-facts{padding:16px;gap:10px}.ml-page .cr-facts li{padding:14px}}

/* §3 problems, §4 featured: the tag pill on the mock-ups' scale */
.ml-page .cr-prob h3{font-size:18px}
.ml-page .cr-fc__t{color:#0b1b2b}
.ml-page .cr-fc__m{color:#2b3442}

/* card bands: pale mint on the content width (U38), a green icon, the bold title, the deep-green button; §9's with the hills */
.ml-page .cr-band{margin-top:24px;padding:0;border:0;background:none;box-shadow:none}
.ml-page .cr-band .klw-gband__in{position:relative;overflow:hidden;display:flex;flex-wrap:wrap;align-items:center;gap:16px 24px;padding:22px 28px;border:1px solid #d3e8d7;border-radius:16px;background:linear-gradient(100deg,#e3f2e5 0,#edf7ee 60%,#f4faf5 100%);box-shadow:0 1px 2px rgba(11,27,43,.05),0 8px 24px rgba(11,27,43,.06)}
.ml-page .cr-band .klw-gband__ic{position:relative;z-index:1;width:auto;height:auto;border:0;border-radius:0;background:none;box-shadow:none}
.ml-page .cr-band .klw-gband__t{position:relative;z-index:1;flex:1 1 320px;font-size:15.5px;line-height:1.55;color:#2b3442}
.ml-page .cr-band .klw-gband__t b{display:block;margin-bottom:2px;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:clamp(20px,1.8cqw,24px);font-weight:800;line-height:1.25;color:#0b1b2b}
.ml-page .klw-gband__btn{position:relative;z-index:1;display:inline-flex;align-items:center;justify-content:center;gap:10px;height:52px;padding:0 24px;border-radius:10px;background:#00543e;color:#fff!important;font-size:16px;font-weight:800;white-space:nowrap;text-decoration:none;box-shadow:0 12px 24px -14px rgba(0,84,62,.8);transition:background .2s,transform .2s}
.ml-page .klw-gband__btn:hover{background:#004734;transform:translateY(-1px)}
.ml-page .cr-band--hills .klw-gband__in{padding-bottom:34px}
.ml-page .cr-hills--band{height:44px;opacity:.9}
@container klw (max-width:640px){.ml-page .cr-band .klw-gband__in{padding:20px 18px 26px}.ml-page .klw-gband__btn{width:100%}}
/* the plain centred row (U39) */
.ml-page .cr-row{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:12px 24px;margin:24px 0 0;text-align:center}
.ml-page .cr-row p{margin:0;font-size:16px;line-height:1.5;color:#2b3442}
.ml-page .cr-row b{color:#0b1b2b}

/* §5 the catalogue accordion: the open bar deep green, the white icon in it */
.ml-page .cr-acc__it.is-open{border-color:#046b51}
.ml-page .cr-acc__it.is-open .cr-acc__h{background:linear-gradient(90deg,#00543e 0,#046b51 100%)}
.ml-page .cr-acc__on{display:none}
.ml-page .cr-acc__it.is-open .cr-acc__on{display:block}
.ml-page .cr-acc__it.is-open .cr-acc__off{display:none}
.ml-page .cr-acc__t{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-weight:800}
.ml-page .cr-acc__n{background:#eaf5ec;color:#1e7a36}
.ml-page .cr-acc__it.is-open .cr-acc__n{background:#fff;color:#00543e}
.ml-page .cr-cc b{color:#0b1b2b}
.ml-page .cr-cc small{display:block;-webkit-line-clamp:unset;overflow:visible}
.ml-page .cr-cc em{color:#1660a8}

/* §6 pathways: tinted cards (green · blue · purple), numbered real courses, the pathway foot bar; the level guide */
.ml-page .cr-path{grid-row:span 4;padding:22px 20px 18px}
.ml-page .cr-path--f{background:linear-gradient(180deg,#eaf6eb 0,#f4faf5 100%);border-color:#d3e8d7}
.ml-page .cr-path--i{background:linear-gradient(180deg,#e6f1fb 0,#f3f8fd 100%);border-color:#d3e3f3}
.ml-page .cr-path--a{background:linear-gradient(180deg,#f6eaf8 0,#fbf5fc 100%);border-color:#ead6ee}
.ml-page .cr-path h3{color:#0b1b2b}
.ml-page .cr-path ol a{align-items:center;grid-template-columns:auto minmax(0,1fr)}
.ml-page .cr-pc b{display:block;font-size:15px;font-weight:700;line-height:1.3;color:#0b1b2b}
.ml-page .cr-pc small{display:block;margin-top:2px;font-size:13.5px;font-weight:600;color:color-mix(in srgb,var(--c) 80%,#0b1b2b)}
.ml-page .cr-num{background:var(--c)}
.ml-page .cr-path__foot{align-self:end;margin:16px 0 0;padding:10px 14px;border-radius:10px;background:color-mix(in srgb,var(--c) 22%,#fff);color:color-mix(in srgb,var(--c) 70%,#0b1b2b);font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:16px;font-weight:800;text-align:center}
.ml-page .cr-legend{border-color:#e1e9e6;background:#fff}
.ml-page .cr-legend>b,.ml-page .cr-legend strong{color:#0b1b2b}

/* §7 compare: the deep-green Aspect column with icons, each course column in its accent */
.ml-page .cr-cmp thead th{background:var(--c,#036149);text-align:center}
.ml-page .cr-cmp thead th:first-child{background:#036149;text-align:left;font-size:18px}
.ml-page .cr-cmp thead a{justify-content:center;text-align:center}
.ml-page .cr-cmp tbody th{background:#eef7f0;color:#0b1b2b}
.ml-page .cr-cmp tbody th span{display:flex;align-items:center;gap:12px}
.ml-page .cr-cmp td{color:#2b3442}
.ml-page .cr-ccard__h{background:var(--c,#036149)}

/* §8 journey: the numbered line in the mock-ups' colours (deep green → teal → orange → purple); the mint outcomes panel */
.ml-page .cr-jys::before{background:linear-gradient(180deg,#00543e,#147cbe,#ee7223,#ee7223,#9f49af)}
.ml-page .cr-jy__n{border-color:#fafbfb}
.ml-page .cr-jy h3{color:#0b1b2b}
.ml-page .cr-outc{border-color:#d3e8d7;background:linear-gradient(180deg,#e6f3e8 0,#f3f9f4 100%)}
.ml-page .cr-outc h3{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:26px;color:#1e7a36}
.ml-page .cr-outc__p{margin:2px 0 10px}
.ml-page .cr-outc li{color:#0b1b2b;border-bottom-color:#d6e8da}

/* §9 skills: icon · level tag · title · line */
.ml-page .cr-skill{grid-row:span 4}
.ml-page .cr-skill .cr-tag{justify-self:center;margin-top:14px}
.ml-page .cr-skill h3{margin-top:12px;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:18px}
.ml-page .cr-l{display:block}   /* Tweaks 3: card titles on two lines */

/* §10 applications: green ticks */
.ml-page .cr-app__h h3{font-family:"Plus Jakarta Sans",Inter,sans-serif}

/* §11 the Costa Rica context: the photo and 2 fact cards left, 4 icon points right, all on the content width */
.ml-page .cr-local{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;align-items:stretch}   /* Tweaks 3: redesigned */
.ml-page .cr-local__ph{position:relative;min-height:320px;overflow:hidden;border-radius:16px;box-shadow:0 1px 2px rgba(11,27,43,.06),0 8px 24px rgba(11,27,43,.1)}
.ml-page .cr-local__ph picture,.ml-page .cr-local__ph img{position:absolute;inset:0;display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .cr-local__r{display:flex;flex-direction:column;gap:16px}
.ml-page .cr-lpts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.ml-page .cr-lpts{row-gap:0}
.ml-page .cr-lpts li{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;align-content:start;margin:0 0 16px;padding:20px}   /* titles, lines: shared rows (U14) */
.ml-page .cr-lpts li:nth-last-child(-n+2){margin-bottom:0}
.ml-page .cr-lpts li::before{display:none}
.ml-page .cr-lpts h3{margin:14px 0 0;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:17px;font-weight:800;line-height:1.25}
.ml-page .cr-lpts p{margin:6px 0 0;font-size:15px;line-height:1.5;color:#5b6470}
.ml-page .cr-lfacts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin:0;padding:18px 8px;list-style:none;border-radius:16px;background:radial-gradient(80% 140% at 0% 0%,#046b51 0,rgba(4,107,81,0) 70%),#00543e;box-shadow:0 14px 28px -18px rgba(0,84,62,.7)}
.ml-page .cr-lfacts li{display:flex;align-items:center;gap:14px;margin:0;padding:0 18px;font-size:15px;line-height:1.4;color:#cfe3da}
.ml-page .cr-lfacts li::before{display:none}
.ml-page .cr-lfacts li+li{border-left:1px solid rgba(255,255,255,.18)}
.ml-page .cr-lfacts b{display:block;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:24px;font-weight:800;line-height:1.15;color:#fff}
@container klw (max-width:1000px){.ml-page .cr-local{grid-template-columns:minmax(0,1fr)}.ml-page .cr-local__ph{min-height:0;aspect-ratio:16/8}}
@container klw (max-width:767px){.ml-page .cr-local__ph{display:none}}
@container klw (max-width:560px){.ml-page .cr-lpts li{grid-row:auto;grid-template-rows:none;margin-bottom:16px}.ml-page .cr-lpts li:last-child{margin-bottom:0}.ml-page .cr-lpts,.ml-page .cr-lfacts{grid-template-columns:minmax(0,1fr)}.ml-page .cr-lfacts{gap:14px}.ml-page .cr-lfacts li+li{border-left:0;padding-top:14px;border-top:1px solid rgba(255,255,255,.18)}}

/* §12 delivery, §14 the ways: step cards, orange arrows in the gaps (U26); what you can expect in mint */
.ml-page .cr-dsteps__arr{color:#ee7223}
.ml-page .cr-dsteps h3{font-family:"Plus Jakarta Sans",Inter,sans-serif;color:#0b1b2b}
.ml-page .cr-expect{border-color:#d3e8d7;background:linear-gradient(180deg,#e6f3e8 0,#f3f9f4 100%)}
.ml-page .cr-expect h3{font-family:"Plus Jakarta Sans",Inter,sans-serif;color:#0b1b2b}
.ml-page .cr-expect li{color:#0b1b2b}
.ml-page .cr-ways{margin:16px 0 0}
.ml-page .cr-row--btn{margin-top:20px}

/* §13 formats: the deep-green head, outlined delivery pills (onsite green · virtual blue · blended purple), one key benefit */
.ml-page .cr-fmtt thead th{background:#036149}
.ml-page .cr-fmt{color:#0b1b2b}
.ml-page .cr-chip{border:1.5px solid;background:#fff}
.ml-page .cr-chip{margin:2px 4px 2px 0;padding:3px 10px;font-size:12.5px}
.ml-page .cr-fmtt thead th:nth-child(1){width:17%}.ml-page .cr-fmtt thead th:nth-child(2){width:12%}.ml-page .cr-fmtt thead th:nth-child(3){width:24%}.ml-page .cr-fmtt thead th:nth-child(4){width:23%}.ml-page .cr-fmtt thead th:nth-child(5){width:24%}
.ml-page .cr-chip--o{border-color:#2d9035;color:#1e7a36;background:#f0f9f1}
.ml-page .cr-chip--v{border-color:#147cbe;color:#0f5c94;background:#eef6fc}
.ml-page .cr-chip--b{border-color:#b722a7;color:#8f1a83;background:#fbf0fa}

/* §14 standard vs customised: mint and blush panels */
.ml-page .cr-std__box--s{border-color:#d3e8d7;background:linear-gradient(180deg,#eaf5ec 0,#f4faf5 100%)}
.ml-page .cr-std__box--c{border-color:#f0d6e7;background:linear-gradient(180deg,#fbeff6 0,#fdf7fa 100%)}
.ml-page .cr-std__h h3{font-family:"Plus Jakarta Sans",Inter,sans-serif;color:#0b1b2b}
.ml-page .cr-std__box li{color:#0b1b2b}

/* §15 facilitators: 6 cards in a row, centred */
.ml-page .cr-facs{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:0 16px;margin:0;padding:0;list-style:none}
.ml-page .cr-fac{display:grid;grid-row:span 3;grid-template-rows:subgrid;justify-items:center;row-gap:0;margin:0 0 16px;padding:22px 14px 18px;text-align:center}
.ml-page .cr-fac::before{display:none}
.ml-page .cr-fac h3{margin:14px 0 0;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:18px;font-weight:800;line-height:1.2}
.ml-page .cr-fac p{min-height:4.5em;margin:8px 0 0;font-size:15px;line-height:1.5;color:#5b6470}   /* Tweaks 3: 3 lines */
@container klw (max-width:1150px){.ml-page .cr-facs{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .cr-facs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:420px){.ml-page .cr-facs{grid-template-columns:minmax(0,1fr)}}

/* §16 testimonials: quote mark · quote · logo + name */
.ml-page .cr-rv__q{font-family:"Plus Jakarta Sans",Inter,sans-serif}
.ml-page .cr-rv blockquote{color:#0b1b2b}
.ml-page .cr-rv__logo{width:92px;height:64px}
.ml-page .cr-rv__logo img{width:86px;height:60px;max-width:none;max-height:none;object-fit:cover}   /* whole logo: the files are 200 × 200 with the artwork full width, white above and below */
.ml-page .cr-rv__by b{display:block;font-size:15px;line-height:1.35;color:#0b1b2b}

/* §17 training in practice: a deep-green head with a big Style D icon, the pill and the title (the mock-ups' photo heads, Q4) */
.ml-page .cr-case__h{position:relative;display:flex;flex-direction:column;justify-content:flex-end;min-height:196px;overflow:hidden;padding:18px 20px 22px;background:radial-gradient(70% 90% at 100% 0%,color-mix(in srgb,var(--c) 55%,#00543e) 0,rgba(0,84,62,0) 70%),linear-gradient(160deg,#046b51 0,#003d2e 100%)}
.ml-page .cr-case__ic{position:absolute;top:14px;right:16px;z-index:1;opacity:.95}
.ml-page .cr-hills--case{height:40px;opacity:.35}
.ml-page .cr-case__tag{position:absolute;top:18px;left:20px;z-index:2;margin:0;padding:5px 11px;border-radius:7px;background:#2d9035;color:#fff;font-size:13px;font-weight:700;line-height:1.3}
.ml-page .cr-case__h h3{position:relative;z-index:2;max-width:none;min-height:2.3em;margin:0;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:clamp(20px,1.7cqw,24px);font-weight:800;line-height:1.15;color:#fff}
.ml-page .cr-case dt{color:#0b1b2b}
.ml-page .cr-case dd{color:#2b3442}
@container klw (max-width:1000px){.ml-page .cr-case__h{min-height:150px}}

/* §18 insights: 5 tinted cards (mint · blue · cream · lilac · blush) */
.ml-page .cr-ins{background:var(--tint);border-color:color-mix(in srgb,var(--c) 16%,#fff);text-align:center;justify-items:center}
.ml-page .cr-ins h3{font-family:"Plus Jakarta Sans",Inter,sans-serif}

/* §19 related: a tinted icon tile left, title + line, the coloured arrow at the foot right */
.ml-page .cr-rel{display:flex;flex-direction:column;gap:0;padding:0;overflow:hidden}   /* Tweaks 3: the banner on top, the text and arrow under it */
.ml-page .cr-rel .kca{flex:none}
.ml-page .cr-rel__b{flex:1;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:12px;padding:16px 20px 18px}
.ml-page .cr-rel p{min-height:3em}
.ml-page .cr-rel h3{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:18.5px}
.ml-page .cr-rel__go{align-self:center;color:var(--c);transition:transform .2s}
.ml-page .cr-rel:hover .cr-rel__go{transform:translateX(3px)}

/* §20 FAQ */
.ml-page .ml-faqsec .klw-faq summary{color:#0b1b2b}
.ml-page .ml-faqsec .klw-faq[open]{border-color:#046b51}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qn{background:#00543e}

/* §21 CTA (Tweaks 2): deep green, the copy left, BG-01 on the right fading into the green (U27), the service points 2 × 2 */
.ml-page .cr-cta{position:relative;overflow:hidden;padding:64px 0 80px;background:radial-gradient(70% 120% at 0% 0%,#046b51 0,rgba(4,107,81,0) 60%),#005841;text-align:left}
.ml-page .cr-cta__ph{position:absolute;top:0;right:0;bottom:0;width:calc(50cqw - 48px);-webkit-mask-image:linear-gradient(90deg,__MASK__);mask-image:linear-gradient(90deg,__MASK__)}
.ml-page .cr-cta__ph picture,.ml-page .cr-cta__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .cr-hills--cta{z-index:1;height:70px;opacity:.35}
.ml-page .cr-cta__in{position:relative;z-index:2}
.ml-page .cr-cta__copy{max-width:min(640px,46cqw)}
.ml-page .cr-eye--dark{margin-bottom:14px;background:rgba(255,255,255,.14);color:#f6c343;font-size:12.5px}
.ml-page .cr-cta h2{margin:0;font-size:clamp(30px,3.2cqw,46px);line-height:1.1;color:#fff}
.ml-page .cr-cta__p{max-width:52ch;margin:14px 0 0;font-size:17.5px;line-height:1.6;color:#e3efe9}
.ml-page .cr-ctas{justify-content:flex-start}
.ml-page .cr-serv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 36px;margin:28px 0 0;padding:20px 0 0;border-top:1px solid rgba(255,255,255,.16);list-style:none}
.ml-page .cr-serv li{display:flex;align-items:center;gap:12px;margin:0;padding:0;font-size:16px;font-weight:700;color:#fff;white-space:nowrap}
.ml-page .cr-serv li::before{display:none}
@container klw (max-width:1150px){.ml-page .cr-serv{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:1000px){.ml-page .cr-cta__copy{max-width:56cqw}.ml-page .cr-cta__ph{width:calc(44cqw - 24px)}}
@container klw (max-width:767px){.ml-page .cr-cta__ph{display:none}.ml-page .cr-cta__copy{max-width:none}.ml-page .cr-ctas .cr-btn{width:100%}.ml-page .cr-serv{grid-template-columns:minmax(0,1fr)}.ml-page .cr-serv li{white-space:normal}}

/* craft (C2, C5, C8): card text 15px at least, one resting shadow, focus rings */
.ml-page .cr-pc small{font-size:15px}
.ml-page a:focus-visible,.ml-page button:focus-visible,.ml-page summary:focus-visible{outline:2px solid #147cbe;outline-offset:2px}
.ml-page .cr-cta a:focus-visible,.ml-page .cr-acc__it.is-open .cr-acc__h:focus-visible{outline-color:#fff}
@container klw (max-width:420px){.ml-page .cr-btn,.ml-page .klw-gband__btn{padding:0 14px;font-size:15px}.ml-page .klw-gband__btn svg{display:none}}
/* ---------------------------------------------------------------- Tweaks 4 (user, 2026-12-16: a 9-point list on marked elements; review-notes.md) */
/* 1 · the accordion bars taller */
.ml-page .cr-acc__h{padding-top:20px;padding-bottom:20px}
@container klw (max-width:560px){.ml-page .cr-acc__h{padding-top:16px;padding-bottom:16px}}
/* 3, 6 · the skill and insight lines: 3 lines, one box height */
.ml-page .cr-skill p,.ml-page .cr-ins p{min-height:4.5em}
/* 4 · the §11 facts: two light stat cards (an icon chip, the figure in deep green, the label), a coloured top edge */
.ml-page .cr-lfacts{gap:16px;padding:0;border-radius:0;background:none;box-shadow:none}
.ml-page .cr-lfacts li{position:relative;overflow:hidden;gap:14px;padding:18px 20px;border:1px solid #e1e9e6;border-radius:16px;background:#fff;color:#5b6470}
.ml-page .cr-lfacts li::after{content:"";position:absolute;top:0;left:0;right:0;height:4px;background:var(--c)}
.ml-page .cr-lfacts li+li{border-left:1px solid #e1e9e6}
.ml-page .cr-lfacts b{font-size:26px;color:#00543e}
.ml-page .cr-lfacts li:nth-child(2) b{font-size:20px}
@container klw (max-width:560px){.ml-page .cr-lfacts li+li{padding-top:18px;border-top:1px solid #e1e9e6}}
/* 5 · the §11 point cards: one fixed height for all four, the line right under its title (user; differs from U14 on purpose) */
.ml-page .cr-lpts{grid-auto-rows:1fr;row-gap:16px}
.ml-page .cr-lpts li{display:flex;flex-direction:column;grid-row:auto;margin:0}
.ml-page .cr-lpts li:nth-last-child(-n+2){margin:0}
/* 7 · the related banners fill the card's width */
.ml-page .cr-rel{align-items:stretch}
.ml-page .cr-rel .kca{width:100%}
/* 8 · the FAQ: each question in its group's colour: a coloured edge, the number in a tinted disc, a tinted chevron; open = tinted */
.ml-page .ml-faqsec .klw-faq{position:relative;overflow:hidden;border:1px solid #e1e9e6;border-radius:14px;background:#fff;box-shadow:0 1px 2px rgba(11,27,43,.05),0 8px 20px -12px rgba(11,27,43,.12)}
.ml-page .ml-faqsec .klw-faq::before{content:"";position:absolute;top:0;bottom:0;left:0;width:4px;background:var(--c)}
.ml-page .ml-faqsec .klw-faq:hover{border-color:color-mix(in srgb,var(--c) 35%,#fff);box-shadow:0 2px 4px rgba(11,27,43,.05),0 14px 26px -14px color-mix(in srgb,var(--c) 40%,transparent)}
.ml-page .ml-faqsec .klw-faq summary{padding:12px 16px 12px 20px;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:15.5px;font-weight:700;line-height:1.35}
.ml-page .ml-faqsec .klw-faq summary .ml-qn{width:38px;height:38px;border-radius:50%;background:color-mix(in srgb,var(--c) 14%,#fff);color:color-mix(in srgb,var(--c) 85%,#0b1b2b)}
.ml-page .ml-faqsec .klw-faq summary .ml-qc{background:color-mix(in srgb,var(--c) 10%,#fff);color:color-mix(in srgb,var(--c) 85%,#0b1b2b)}
.ml-page .ml-faqsec .klw-faq[open]{border-color:color-mix(in srgb,var(--c) 45%,#fff);background:color-mix(in srgb,var(--c) 5%,#fff)}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qn{background:var(--c);color:#fff}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qc{background:var(--c);color:#fff}
.ml-page .ml-faqsec .klw-faq__a{padding:0 20px 18px 74px}
@container klw (max-width:640px){.ml-page .ml-faqsec .klw-faq__a{padding-left:20px}}
/* 9 · the CTA's 4 service points: one row of equal glass tiles on the content width, at the foot of the band */
.ml-page .cr-serv{grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:44px 0 0;padding:0;border-top:0}
.ml-page .cr-serv li{justify-content:center;gap:10px;padding:16px 14px;font-size:15px;border:1px solid rgba(255,255,255,.18);border-radius:14px;background:rgba(0,61,46,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);white-space:normal}
@container klw (max-width:1150px){.ml-page .cr-serv{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (min-width:1151px){.ml-page .cr-serv li{white-space:nowrap}}
@container klw (max-width:560px){.ml-page .cr-serv{grid-template-columns:minmax(0,1fr)}.ml-page .cr-serv li{justify-content:flex-start}}
/* ---------------------------------------------------------------- Tweaks 5 (user, 2026-12-16: a 6-point list on marked elements; review-notes.md) */
/* 1 · the hero shorter */
.ml-page .cr-hero{padding:32px 0 56px}
.ml-page .cr-hills--hero{height:84px}
.ml-page .cr-eye--hero{margin-bottom:12px}
.ml-page .cr-hero h1{font-size:clamp(34px,3.5cqw,50px)}
.ml-page .cr-hero__sub{margin-top:10px;font-size:clamp(19px,1.6cqw,23px)}
.ml-page .cr-hero__p{margin-top:10px;font-size:16.5px;line-height:1.55}
.ml-page .cr-hero .cr-btns{margin-top:20px}
.ml-page .cr-htiles{margin-top:22px}
.ml-page .cr-htiles li{padding:12px 16px}
/* 2, 3 · the catalogue's course cards: one fixed size, the line right under the name, "View Course" at the foot */
.ml-page .cr-acc__g{align-items:start}
.ml-page .cr-acc__g>li{display:block;grid-row:auto;margin-bottom:12px}
.ml-page .cr-cc{display:flex;flex-direction:column;height:212px;box-sizing:border-box}
.ml-page .cr-cc small{margin-top:6px}
.ml-page .cr-cc em{align-self:flex-start;margin-top:auto;padding-top:10px}
@container klw (max-width:1300px){.ml-page .cr-cc{height:226px}}
/* 5 · the FAQ's two columns one width, whatever is open */
.ml-page .kaf-faq2{grid-template-columns:repeat(2,minmax(0,1fr))}
@container klw (max-width:900px){.ml-page .kaf-faq2{grid-template-columns:minmax(0,1fr)}}
/* 6 · the CTA's service points: a bar along the band's bottom edge, the full page width; the 4 points equal on the content width */
.ml-page .cr-cta{padding-bottom:0}
.ml-page .cr-servbar{position:relative;z-index:2;margin-top:56px;border-top:1px solid rgba(255,255,255,.14);background:rgba(0,45,35,.72);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.ml-page .cr-serv{grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin:0;padding:0}
.ml-page .cr-serv li{justify-content:center;padding:22px 16px;border:0;border-radius:0;background:none;-webkit-backdrop-filter:none;backdrop-filter:none}
.ml-page .cr-serv li+li{border-left:1px solid rgba(255,255,255,.16)}
@container klw (max-width:1150px){.ml-page .cr-serv{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .cr-serv li:nth-child(3){border-left:0}.ml-page .cr-serv li:nth-child(n+3){border-top:1px solid rgba(255,255,255,.16)}}
@container klw (max-width:560px){.ml-page .cr-serv{grid-template-columns:minmax(0,1fr)}.ml-page .cr-serv li{justify-content:flex-start;padding:14px 4px;border-left:0!important}.ml-page .cr-serv li+li{border-top:1px solid rgba(255,255,255,.16)}}
/* ---------------------------------------------------------------- Tweaks 6 (user, 2026-12-16: a 5-point list on marked elements; review-notes.md) */
/* 1 · the hero subtitle on one line (it wraps only where the column is too narrow) */
.ml-page .cr-hero__sub{font-size:clamp(19px,1.55cqw,22px)}
/* 2 · the hero ends close under the fact strip (the hills may lie under the tiles) */
.ml-page .cr-hero{padding-bottom:28px}
.ml-page .cr-hills--hero{height:72px}
/* 3 · the course cards: the banner on top (92px), the name, line and link under it; one fixed size */
.ml-page .cr-cc{padding:0;overflow:hidden;height:304px}
.ml-page .cr-cc .kca{flex:none;height:92px;aspect-ratio:auto}
.ml-page .cr-cc__b{flex:1;display:flex;flex-direction:column;min-height:0;padding:14px 16px}
.ml-page .cr-cc__b small{margin-top:6px}
.ml-page .cr-cc__b em{align-self:flex-start;margin-top:auto;padding-top:10px}
@container klw (max-width:1300px){.ml-page .cr-cc{height:318px}}
/* 4 · the comparison table's "Aspect" head centred */
.ml-page .cr-cmp thead th:first-child{text-align:center}
/* 5 · the CTA's service bar: lower, and closer to the buttons */
.ml-page .cr-servbar{margin-top:32px}
.ml-page .cr-serv li{padding-top:14px;padding-bottom:14px}
/* ---------------------------------------------------------------- Tweaks 7 (user, 2026-12-16: course cards: 2-line lines, a taller simple banner, every card) */
.ml-page .cr-ban{flex:none;display:grid;place-items:center;height:120px;border-bottom:1px solid color-mix(in srgb,var(--c) 14%,#fff)}
.ml-page .cr-ban .cr-li{filter:drop-shadow(0 6px 10px color-mix(in srgb,var(--c) 22%,transparent))}
.ml-page .cr-cc{height:268px}
.ml-page .cr-cc__b small{min-height:3em}
/* the cards stay about 280px wide or more, so every line keeps to 2 lines: 3 across below 1300px, 2 below 1000px, 1 below 700px */
@container klw (max-width:1300px){.ml-page .cr-acc__g{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:1000px){.ml-page .cr-acc__g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:700px){.ml-page .cr-acc__g{grid-template-columns:minmax(0,1fr)}.ml-page .cr-cc{height:auto}.ml-page .cr-cc__b small{min-height:0}}
/* ---------------------------------------------------------------- Tweaks 8 (user, 2026-12-16: "Add a 1 line description" to each CTA service point) */
.ml-page .cr-serv li{justify-content:flex-start;gap:12px;padding-left:22px;padding-right:12px}
.ml-page .cr-serv li b{display:block;font-size:15px;font-weight:700;line-height:1.3;color:#fff}
.ml-page .cr-serv li small{display:block;margin-top:2px;font-size:13.5px;font-weight:500;line-height:1.35;color:#cfe3da}
"""

JS = r"""<script>
(function(){
if(window.mlInit)return;window.mlInit=1;
var faqs=document.querySelectorAll('.ml-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.ml-page a[href^="#ml-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});});
/* the catalogue accordion: one area open at a time */
var its=[].slice.call(document.querySelectorAll('.ml-page .cr-acc__it'));
its.forEach(function(it){it.querySelector('.cr-acc__h').addEventListener('click',function(){var open=!it.classList.contains('is-open');
 its.forEach(function(o){var on=o===it&&open;o.classList.toggle('is-open',on);o.querySelector('.cr-acc__h').setAttribute('aria-expanded',on?'true':'false');o.querySelector('.cr-acc__p').hidden=!on;});});});
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n')
# the smootherstep fade (U27): transparent at 0, solid at 55% of the photo's width
MASK = ("transparent 0,rgba(0,0,0,.004) 4.2%,rgba(0,0,0,.029) 8.5%,rgba(0,0,0,.084) 12.7%,rgba(0,0,0,.173) 16.9%,rgba(0,0,0,.291) 21.2%,"
        "rgba(0,0,0,.428) 25.4%,rgba(0,0,0,.572) 29.6%,rgba(0,0,0,.709) 33.8%,rgba(0,0,0,.827) 38.1%,rgba(0,0,0,.916) 42.3%,rgba(0,0,0,.972) 46.5%,"
        "rgba(0,0,0,.996) 50.8%,#000 55%")
CSS = (REFCSS + NG + ca.css(".ml-page")).replace("__MASK__", MASK)   # + the Style D banner CSS (§19, Tweaks 3)
assert "__MASK__" not in CSS and "__TILE__" not in CSS, "a placeholder left in the CSS"

# ---------------------------------------------------------------- write: ONE html widget (no form: kti.elEncode takes a page without markers as one HTML widget)
page = FONTS + f"<style>{CSS.strip()}</style>\n" + '<div class="ml-page klw kaf" data-site-footer>\n' + "\n".join(H1) + "\n</div>\n" + JS + "\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|Afghanistan", body), "placeholder or reference text left"
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != os.path.basename(os.path.dirname(HERE))]
assert not [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", body, re.I)], [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", body, re.I)]
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in page and "<!--kti:el:" not in page and "ml-enquire" not in page
assert "/contact-us/" not in body, "this site's Contact page is /contact/ (/contact-us/ is a 404)"
for a in re.findall(r'<a\b[^>]*href="https?://[^"]*"[^>]*>', body):
    assert 'target="_blank"' in a, a                # every link off the page opens in a new tab
for h in re.findall(r'href="(#[^"]+)"', body):
    assert h[1:] in ids, h
for c in COURSES.values():
    assert c["url"] in body, c["name"]              # every course of the catalogue is linked
assert not re.findall(r"\b(500\+|1,000\+|30\+|92 ?%|4\.8)", body), "an invented statistic"
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {len(H1)} sections ({', '.join(map(_id, H1))})")
