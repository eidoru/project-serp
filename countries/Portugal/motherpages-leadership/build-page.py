#!/usr/bin/env python3
"""Portugal · Leadership mother page ("Leadership Training Courses in Portugal", products/motherpages-leadership).

  python3 -I countries/Portugal/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/portugal-motherpages-leadership.html

Stage 2, 2026-12-08. From the starter (products/motherpages-leadership/tools/starter-build.py) by way of the closest
finished builder, Mauritius's (the same checklist, mock-up layouts, no form), changed as the section map says (approved
2026-12-08, user: "To answer 13, it should redirect to contact instead. Aside from that, approve the defaults no form."):
- the LOOK (user, Tweaks 1, 2026-12-08: "follow Nigeria's finish for the leadership page … Keep the structure but the
  finish in Portugal colors"): every section's layout from the Portugal mock-ups (templates/sections/), Nigeria's finish
  (DESIGN.md → Look): Plus Jakarta Sans, eyebrows + two-tone H2s, full-width tinted sections, navy card bands with a coral
  glow, glass hero chips, tinted tags and icon tiles; the CSS's last layer ("Tweaks 1") sets it over the earlier layers;
- the WORDS: the checklist, then the live page 5008's facts (44 courses, 42 places, online & face to face, half a day to
  five days, a reply in less than 1 working day, courses contextualised), then the mock-ups' wording (their invented
  statistics, reviewers and results dropped);
- NO enquiry form or section: every enquiry button opens the site's Contact page in a new tab. The section map says
  `/contact/`, but on this site /contact/ redirects (301) to a lunch talk page: the Contact page is /contact-us/
  (DOMAIN.md → URLs), so the buttons link there. Elementor: ONE HTML widget; the global KTI footer in the page (Tweaks 3
  follow-up: the site's own footer is one © line), the theme's footer hidden on this page; check-page.py --no-form.
The names kti_mother reads (P, BIG, NG, FIXED, TV, FONTS, _hex, _out, _hls, recolour_hex, recolour_rgba) stay literal.
"""
import colorsys, os, re, sys
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks

S = kb.site(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
CONTACT = SITE + "/contact-us/"   # every enquiry button: the Contact page, new tab (no form on this page; /contact/ redirects elsewhere)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
CITIES = [re.sub(r"\s*\(.*?\)", "", c).strip() for c in S.field("cities").split("): ", 1)[1].split(",")]
assert len(CITIES) == 42, CITIES
REF = os.path.join(ROOT, "products", "motherpages-leadership", "reference", "afghanistan-reference.html")
ext = kb.ext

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
assert N == 44, N
C = COURSES.__getitem__

# ---------------------------------------------------------------- photos (stand-ins: DOMAIN.md → Stand-in images; section-map.md → Photos)
# 2026-12-08 (Stage 2): the section map's 6593 (326px), 6582 (123px) and 6594 (484px) are too narrow for their slots
# (layout-rules.md → Wide enough for its slot): 6639, 6641 and 6641 stand in instead (all 1672×941)
PHOTOS = {"IMG-01": ("2026/11/lisbon_office_presentation_with_river_views.webp", 6640, 1672, 941),     # §1 hero
          "IMG-02": ("2026/11/lisbon_panorama_with_castle_and_tagus_river.webp", 6641, 1672, 941),    # §11 Portugal context
          "IMG-03": ("2026/11/lisbon_office_meeting_with_castle_view.webp", 6639, 1672, 941),         # §17 card 1
          "IMG-04": ("2026/11/porto_riverside_panorama_with_dom_luis_i_bridge.webp", 6644, 1672, 941),  # §17 card 2
          "IMG-05": ("2026/11/algarve_coast_at_golden_hour.webp", 6638, 1672, 941),                    # §17 card 3
          "BG-01": ("2026/11/lisbon_panorama_with_castle_and_tagus_river.webp", 6641, 1672, 941),     # §9 band, right
          "BG-02": ("2026/11/lisbon_panorama_with_castle_and_tagus_river.webp", 6641, 1672, 941)}     # §21 CTA, left and right
# §16: the knowlesti.sg reviewers' logos, as this site's Customized page 6596 shows them (DOMAIN.md → Stand-ins)
LOGO = {"Singapore Institute of Management": ("2026/11/pt-logo-sim.png", 6665, 181, 88),
        "Global PSA": ("2026/11/Global-PSA_Logo.webp", 6668, 200, 200),
        "FrieslandCampina Development Centre AMEA Pte Ltd": ("2026/11/pt-logo-frieslandcampina.png", 6666, 163, 88)}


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
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')



# tone names (DESIGN.md → ROT: sky · teal · olive · gold · coral) → the colour variables of the Portugal layer
TV = {"sky": "ptsky", "teal": "ptteal", "olive": "ptolive", "gold": "ptgold", "coral": "ptcoral", "navy": "ptnavy"}
def cv(t):
    return f' style="--c:var(--{TV[t]})"'
# Tweaks 2 (user, 2026-12-08: "The icon sets used are flat. Please find a better icon set for all the icons in the webpage. You
# may refer to other web pages like Nigeria for inspiration."): every content icon is a two-tone SVG Style D icon (shared/icons,
# drawn by shared/tools/kti_cardart.py): a navy glyph, its second tone in the card's accent, the cut-outs in the tile's tint;
# on navy grounds white + gold. Line icons stay only for arrows, chevrons, the search glyph and the small meta glyphs; ticks
# are two-tone (a tinted disc + the tick).
import kti_cardart as ca
SD = {"users": "people", "user": "mindset", "chart": "chart", "msg": "chat", "msgs": "chat", "cycle": "cycle", "crown": "crown",
      "book": "book", "compass": "compass", "sprout": "plant", "target": "target", "clock": "clock", "monitor": "monitor",
      "gear": "gears", "building": "org-chart", "pin": "map-pin", "star": "star", "cal": "calendar", "coffee": "coffee",
      "layers": "layers", "trophy": "trophy", "bulb": "bulb", "doc": "clipboard", "trend": "summit", "cap": "cap",
      "share": "handshake", "network": "network", "factory": "factory", "db": "coins", "megaphone": "megaphone",
      "headset": "headset", "tools": "tools", "scale": "scales", "binoc": "telescope", "sliders": "puzzle",
      "signpost": "signpost", "flag": "summit", "spark": "rocket", "shield": "shield-check", "zap": "paper-plane",
      "heart": "heart", "help": "lifebuoy", "briefcase": "briefcase", "fingerprint": "fingerprint", "alert": "shield-alert",
      "check": "thumbs-up", "list": "clipboard"}
TONE = {"sky": "#1870BC", "teal": "#008880", "olive": "#687C2C", "gold": "#C08C1C", "coral": "#C4542C", "navy": "#1870BC"}
INK = "#0B2D4F"        # the glyph on light tiles
def tint(t):
    return ca.mix(TONE[t], "#FFFFFF", 0.88)
def sd(icon, size, g, g2, d, cls="pt-sd"):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[SD.get(icon, icon)](g, g2, d)}</svg>')
def bic(icon, t, size=26):
    """a Style D icon on its tinted tile (the tile's flat tint = the icon's cut-out colour)"""
    return f'<span class="pt-ic" style="--c:var(--{TV[t]});--tile:{tint(t)}">{sd(icon, size, INK, TONE[t], tint(t))}</span>'
gic = bic
def dic(icon, size=28, d="#06294A"):
    """a Style D icon on a navy ground: white glyph, gold second tone, cut-outs in the ground's colour `d`"""
    return sd(icon, size, "#FFFFFF", "#F2B94B", d, "pt-sd pt-sd--dk")
_LINE_I = I
def I(name, size=22):
    if name == "check":   # the two-tone tick
        return (f'<svg class="pt-tk" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
                '<circle cx="12" cy="12" r="11" fill="currentColor" opacity=".16"/><path d="M7 12.4l3.2 3.2L17.2 9" fill="none" '
                'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return _LINE_I(name, size)
def opt(letter, name, body):
    """a redesign option on the draft (PIPELINE.md → Stage 3: 2–3 labelled options, the user picks by looking)"""
    return f'<div class="pt-opt"><p class="pt-opt__l"><b>Option {letter}</b>{name}</p>{body}</div>'
def two(a, b):
    """Nigeria's two-tone H2: the second half in the highlight colour (Tweaks 1, 2026-12-08)"""
    return f'{a} <span class="klw-grad">{b}</span>'
def head(eye, h2, lead=None):
    """Nigeria's section head (Tweaks 1, user 2026-12-08: "follow Nigeria's finish"): eyebrow with a short bar, a two-tone sans H2, the intro"""
    return (f'<div class="klw-head pt-head"><p class="klw-eyebrow">{eye}</p><h2>{h2}</h2>' + (f'<p class="klw-lead">{lead}</p>' if lead else "") + "</div>")
def tag(text, t, up=False):
    return f'<span class="pt-tag{" pt-tag--up" if up else ""}"{cv(t)}>{text}</span>'
def link(href, text, cls, tone=None):
    a = ext(href, text, cls)
    return a.replace("<a ", f"<a{cv(tone)} ", 1) if tone else a
def gband(icon, title, line, text, href, extra=""):
    """Nigeria's dark card band in navy (D8: buttons outside the hero and CTA sit in one): round coral icon · title + line · white button"""
    label = f'{text} {I("arrow", 18)}'
    a = f'<a class="klw-gband__btn" href="{href}">{label}</a>' if href.startswith("#") else ext(href, label, "klw-gband__btn")
    return (f'<div class="klw-gband pt-band"><div class="klw-gband__in">{extra}<span class="klw-gband__ic">{dic(icon, 48, "#04274A")}</span>'
            f'<span class="klw-gband__t"><b>{title}</b>{line}</span>{a}</div></div>')
LV = {"Foundation": "f", "Intermediate": "i", "Advanced": "a"}
def lvchip(lv, word=""):
    return f'<span class="pt-lv pt-lv--{LV[lv]}">{lv}{word}</span>'

H1 = []
H = H1
def sec(sid, body, cls="klw-sec", wrap=True):
    H.append(f'<section id="ml-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ §1 HERO: dark navy, copy left, the photo right (fading into the navy), the azulejo at the top, 4 tiles under the buttons
htiles = [("book", f"{N}", "courses"), ("chart", "All", "levels"), ("monitor", "3 formats", "Onsite / Virtual / Blended"), ("users", "Customised to", "your organisation")]
sec("hero", f'''<div class="pt-hero__ph" data-img="IMG-01">{pic("IMG-01", "58% 35%", hero=True)}</div>
<div class="klw-wrap pt-hero__in"><div class="pt-hero__copy">
<p class="klw-eyebrow">Leadership development for organisations in {COUNTRY}</p>
<h1 id="ml-h1"><span class="ml-l">Leadership Training</span> <span class="ml-l">Courses <span>in {COUNTRY}</span></span></h1>
<p class="pt-hero__sub">Build better leaders. Drive real business results.</p>
<p class="pt-hero__p">Practical, business-focused leadership training from Knowles Training Institute, designed for organisations in {COUNTRY} and available both online and face to face.</p>
<div class="pt-btns"><a class="pt-btn pt-btn--fill" href="#ml-catalogue">Browse all courses</a>{ext(CONTACT, "Get a recommendation", "pt-btn pt-btn--light")}</div></div>
<ul class="pt-htiles">{"".join(f'<li>{dic(i, 44, "#0A2B4A")}<span><b>{a}</b><small>{b}</small></span></li>' for i, a, b in htiles)}</ul></div>''',
    "klw-sec pt-hero", wrap=False)

# ================================================================ §2 WHAT IS: copy left · 4 square capability cards right · the 6 facts as a 3 × 2 strip · the course-count link
# Tweaks 2 (user: "I don't like the design of the four cards … They're occupying a lot of whitespace. Find a better design for
# them that still retains their essence"): two options on the draft, both compact, each with a line under the title.
# Tweaks 3 (user, 2026-12-08: "section#ml-what · Option A"): the compact 2 × 2 cards; option B removed
caps = [("user", "coral", "Lead yourself", "Self-awareness, resilience and personal effectiveness.", "You"),
        ("users", "sky", "Lead a team", "Clear direction, delegation and a high-performing team.", "Your team"),
        ("sprout", "olive", "Develop others", "Coaching, feedback and growing the next leaders.", "Your people"),
        ("spark", "gold", "Lead change", "Aligning people and sustaining change across the organisation.", "The organisation")]
capA = ('<ul class="pt-capa">' + "".join(f'<li class="klw-card"{cv(t)}>{bic(i, t, 36)}<span><small>{k + 1:02d}</small><h3>{a}</h3><p>{d}</p></span></li>'
                                        for k, (i, t, a, d, r) in enumerate(caps)) + "</ul>")
capB = ('<ol class="pt-capb klw-card">' + "".join(f'<li{cv(t)}><span class="pt-capb__n">{k + 1:02d}</span>{bic(i, t, 34)}<span class="pt-capb__t"><h3>{a}</h3><p>{d}</p></span>'
                                                 f'<span class="pt-capb__r"><span class="pt-capb__bar"><i style="width:{25 * (k + 1)}%"></i></span><small>Reach: {r}</small></span></li>'
                                                 for k, (i, t, a, d, r) in enumerate(caps)) + "</ol>")
facts = [("target", "coral", "Best for", "Individuals, team leads, managers and emerging leaders across functions."),
         ("flag", "gold", "Common goals", "Build leadership capability, improve team performance and drive business results."),
         ("chart", "teal", "Learning levels", "Foundation, Intermediate and Advanced."),
         ("cal", "sky", "Typical duration", "Half a day to 5 days, with flexible options to fit your schedule."),
         ("monitor", "teal", "Delivery options", f"Onsite in {COUNTRY}, virtual (live online) or blended."),
         ("sliders", "navy", "Customisation", "Tailored to your organisation’s goals, industry and leadership context.")]
sec("what", f'''<div class="pt-what"><div class="pt-what__txt">{head("Build capability, not just knowledge", two("What is leadership training", "for organisations?"))}
<p class="pt-what__p1">Leadership training helps your people build the mindset, skills and practical tools to lead themselves, their teams and change more effectively.</p>
<p>At Knowles Training Institute, our leadership training courses in {COUNTRY} are designed for real business challenges, helping organisations develop confident, capable and future-ready leaders at every level.</p></div>
<div class="pt-capsx">{capA}</div></div>
<ul class="pt-facts klw-card">{"".join(f'<li{cv(t)}>{bic(i, t, 32)}<span><b>{a}</b>{b}</span></li>' for i, t, a, b in facts)}</ul>
<p class="pt-avail"><a href="#ml-catalogue">{sd("layers", 28, INK, TONE["coral"], "#FFFFFF")}<span>Explore our leadership training courses in {COUNTRY} across {len(AREAS)} capability areas</span>{I("arrow", 18)}</a></p>''')

# ================================================================ §3 PROBLEMS: 6 cards (bare icon left · solid tag · problem · line · a real course)
probs = [("users", "sky", "Leadership effectiveness", "My team has capable people, but they’re not leading at their best.", "Build confidence, clarity and practical leadership skills across your team.", "Foundations of Leadership"),
         ("chart", "olive", "Team performance", "We need stronger team alignment and accountability.", "Help your leaders set direction, build trust and drive higher team performance.", "Leading High-Performance Teams"),
         ("sprout", "coral", "People development", "Our managers are great doers, but struggle to develop others.", "Build coaching, feedback and development skills for lasting impact.", "Coaching and Mentoring Skills"),
         ("cycle", "gold", "Change & transformation", "We’re going through change and need leaders who bring people with us.", "Equip your leaders to communicate, engage and lead change with confidence.", "Change Management and Leadership"),
         ("msg", "teal", "Communication", "We need clearer, more confident leadership communication.", "Build the communication, influence and stakeholder skills to lead with impact.", "Leadership Communication"),
         ("target", "sky", "Strategy & business impact", "Our leaders need a stronger business and strategic perspective.", "Help your leaders think strategically, make better decisions and drive business results.", "Strategic Leadership")]
def prob(i, t, g, p, l, c):
    return (f'<li class="klw-card pt-prob"{cv(t)}>{bic(i, t, 34)}{tag(g, t, up=True)}<h3>{p}</h3><p>{l}</p>'
            + ext(C(c)["url"], f'View {c} course {I("arrow", 16)}', "pt-go pt-prob__go") + "</li>")
sec("problems", head("Start with the leadership problem", two("What are you trying to fix", "in your team?"))
    + '<ul class="pt-g3 pt-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("signpost", "Not sure which course is right?", f"Tell us about your goals, team and challenges, and we’ll recommend the best leadership training course for your organisation in {COUNTRY}.", "Get a recommendation", CONTACT))

# ================================================================ §4 FEATURED: 6 cards (icon · tag · course · line; audience | level; View course)
feat = [("flag", "sky", "Leadership foundations", "Foundations of Leadership", "A practical introduction to the key mindsets, skills and behaviours of effective leaders.", "New & aspiring leaders"),
        ("msg", "olive", "Communication", "Leadership Communication", "Communicate with clarity, influence and authenticity to build trust and alignment.", "Managers & team leaders"),
        ("target", "coral", "Strategy", "Strategic Leadership", "Develop a strategic mindset, make better long-term decisions and lead for sustainable growth.", "Senior managers & executives"),
        ("cycle", "teal", "Change management", "Change Management and Leadership", "Lead people through change with confidence, clarity and a practical, people-centred approach.", "Managers & change leaders"),
        ("users", "gold", "Inclusion", "Inclusive Leadership", "Build an inclusive leadership style that brings out the best in diverse teams and perspectives.", "All leaders"),
        ("monitor", "sky", "Digital leadership", "Leadership in Digital Transformation", "Lead people, processes and change in a digital and technology-driven environment.", "Managers & business leaders")]
def fcard(i, t, g, c, l, a):
    inner = (f'{bic(i, t, 40)}{tag(g, t)}<b class="pt-fc__t">{c}</b><small class="pt-fc__l">{l}</small>'
             f'<span class="pt-fc__m"><span>{I("users", 17)}{a}</span><span>{I("chart", 17)}{C(c)["level"]}</span></span>'
             f'<span class="pt-go pt-fc__go">View course {I("arrow", 16)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card pt-fc", t) + "</li>"
sec("featured", head("Where most organisations start", two("Featured", "leadership courses"))
    + '<ul class="pt-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ §5 CATALOGUE: the mock-up's accordion (the open bar navy, 4 course cards inside; one open at a time)
# Tweaks 2 (user: "Redo the leadership courses directory. Copy Nigeria's directory and use it as your reference to design a
# better one"): Nigeria's area list beside a numbered, paged course list with search, plus a level filter; each course card
# shows its area, level chip and one line (course-catalogue.md); 10 courses a page (6 when the list is one column).
# Tweaks 3 (user, 2026-12-08): no line under the name; every course card one fixed size, the rows of a page together as
# tall as the area list beside them; "Showing … of … courses" under the list, the pager at its bottom right
AREA_IC = [("book", "sky"), ("user", "coral"), ("users", "teal"), ("msg", "olive"), ("handshake", "sky"), ("compass", "olive"), ("cycle", "gold"),
           ("briefcase", "coral"), ("factory", "gold")]   # one per area of course-catalogue.md
assert len(AREA_IC) == len(AREAS), len(AREAS)
side = (f'<li><button type="button" class="pt-dir__a is-on" data-cat="all" aria-pressed="true">{bic("layers", "navy", 26)}<span>All leadership courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="pt-dir__a" data-cat="a{k + 1}" aria-pressed="false"{cv(t)}>{bic(i, t, 26)}<span>{a["name"]}</span><b>{len(a["courses"])}</b></button></li>'
                  for k, (a, (i, t)) in enumerate(zip(AREAS, AREA_IC))))
rows, n_ = [], 0
for k, (a, (i, t)) in enumerate(zip(AREAS, AREA_IC)):
    for c in a["courses"]:
        n_ += 1
        rows.append(f'<li data-cat="a{k + 1}" data-lv="{LV[c["level"]]}"{cv(t)}>'
                    + ext(c["url"], f'<span class="pt-dir__n">{n_:02d}</span><span class="pt-dir__b"><span class="pt-dir__m"><small>{a["name"]}</small>{lvchip(c["level"])}</span>'
                                    f'<b>{c["name"]}</b></span><span class="pt-dir__go">{I("arrow", 16)}</span>', "pt-dir__c")
                    .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
lvb = ('<div class="pt-dir__lv" role="group" aria-label="Filter by level"><button type="button" class="is-on" data-lv="all" aria-pressed="true">All levels</button>'
       + "".join(f'<button type="button" data-lv="{LV[l]}" aria-pressed="false"><i class="pt-dot pt-dot--{LV[l]}"></i>{l}</button>' for l in LV) + "</div>")
sec("catalogue", head("Our complete leadership course list", two(f"Browse all {N}", "leadership courses"),
                      f"Every leadership course we run in {COUNTRY}, in {len(AREAS)} capability areas. Choose an area or a level, or search by name, then open a course for its outline and delivery options.")
    + f'''<div class="pt-dir"><div class="pt-dir__bar"><form class="pt-dir__s" role="search"><label class="pt-sr" for="ml-q">Search the {N} leadership courses</label>{I("search", 20)}<input id="ml-q" class="pt-dir__q" type="search" placeholder="Search {N} courses…" autocomplete="off"></form>{lvb}</div>
<div class="pt-dir__body"><ul class="pt-dir__areas" aria-label="Capability areas">{side}</ul>
<ol class="pt-dir__list" aria-label="Leadership courses">{"".join(rows)}</ol>
<p class="pt-dir__empty" hidden>No course matches. <button type="button" class="pt-dir__reset">Show all {N} courses</button></p>
<div class="pt-dir__ft"><p class="pt-dir__st" aria-live="polite">Showing <b class="pt-dir__cnt">{N}</b> of {N} courses</p>
<nav class="pt-dir__pg" aria-label="Pages of courses"><button type="button" class="pt-dir__prev" aria-label="Previous page">{I("chevl", 18)}</button><span class="pt-dir__pp"></span><button type="button" class="pt-dir__next" aria-label="Next page">{I("chevr", 18)}</button></nav></div></div></div>''')

# ================================================================ §6 PATHWAYS: 3 tinted columns (icon · title · line · level pill · 3 numbered real courses with level chips) + the legend bar
paths = [("user", "sky", "f", "New and aspiring leaders", "Build essential leadership skills, confidence and the right mindset for leading others.", "Foundation",
          ["Foundations of Leadership", "Leadership Communication", "Leading High-Performance Teams"]),
         ("users", "olive", "i", "Established managers", "Deepen your leadership impact, grow your people and deliver stronger results.", "Intermediate",
          ["Delegation and Empowerment", "Coaching and Mentoring Skills", "Change Management and Leadership"]),
         ("crown", "coral", "a", "Senior leaders and executives", "Lead with greater strategic impact, drive transformation and build long-term leadership capability.", "Advanced",
          ["Strategic Leadership", "Transformational Leadership", "Adaptive Leadership"])]
def path(i, t, k_, nm, d, lv, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="pt-num">{n + 1}</span><span class="pt-pc">{c}</span>{lvchip(C(c)["level"])}') + "</li>" for n, c in enumerate(cs))
    return (f'<li class="klw-card pt-path pt-path--{k_}"{cv(t)}><div class="pt-path__top">{bic(i, t, 40)}<h3>{nm}</h3></div><p class="pt-path__d">{d}</p>'
            f'<p class="pt-path__lv">{lvchip(lv, " level")}</p><ol>{ol}</ol></li>')
legend = [("f", "Foundation", "build core knowledge and skills"), ("i", "Intermediate", "apply and strengthen in real scenarios"),
          ("a", "Advanced", "lead at a strategic and organisational level")]
# Tweaks 3 (user, 2026-12-08: "I don't like the course level legend that it wrapped in a new line. It looks bad. Suggest a
# different design."): two options on the draft. A: the levels as a three-step scale under the columns, one step under each
# column; B: no legend, each column's level pill carries its line
LVX = {k: x for k, a, x in legend}
def pathB(i, t, k_, nm, d, lv, cs):
    return path(i, t, k_, nm, d, lv, cs).replace(f'{lvchip(lv, " level")}</p>', f'{lvchip(lv, " level")}<small>{LVX[k_][0].upper() + LVX[k_][1:]}</small></p>', 1)
lvsA = ('<div class="pt-lvs"><p class="pt-lvs__l">Course levels, from first steps to strategic leadership</p><ol class="pt-g3">'
        + "".join(f'<li class="pt-lvs__s pt-lvs__s--{k}"><span class="pt-lvs__n">{n + 1}</span><span><strong>{a}</strong>{x[0].upper() + x[1:]}</span></li>' for n, (k, a, x) in enumerate(legend))
        + "</ol></div>")
sec("pathways", head("A path for every leadership stage", two("Who it’s for and", "where to start"))
    + opt("A", "The levels as a three-step scale, one step under each column", '<ul class="pt-g3 pt-paths">' + "".join(path(*p) for p in paths) + "</ul>" + lvsA)
    + opt("B", "No legend: each column’s level pill says what the level means", '<ul class="pt-g3 pt-paths pt-paths--b">' + "".join(pathB(*p) for p in paths) + "</ul>"))

# ================================================================ §7 COMPARE: the mock-up's table, a navy head row (icon + course); phones: 4 stacked cards
cmp = [("users", "Foundations of Leadership", "When you want a solid leadership foundation and core skills.", "Build core leadership skills and confidence.", "New and emerging leaders."),
       ("chart", "Leading High-Performance Teams", "When you need to build a stronger, more effective team.", "Improve team performance, alignment and accountability.", "Team leaders and people managers."),
       ("cycle", "Change Management and Leadership", "When you’re going through change or need to lead transformation.", "Equip you to lead change, reduce resistance and bring people with you.", "Leaders leading change, transformation or new initiatives."),
       ("monitor", "Strategic Leadership", "When you want to lead at a broader, more strategic level.", "Strengthen strategic thinking, decision-making and long-term impact.", "Senior managers, executives and future leaders.")]
RQ = ["When to choose", "Main purpose", "Best for"]
thead = '<tr><th scope="col">Aspect</th>' + "".join(f'<th scope="col">' + ext(C(c)["url"], f'{dic(i, 32, "#0B3459")}<span>{c}</span>') + "</th>" for i, c, *_ in cmp) + "</tr>"
tbody = ('<tr><th scope="row">Level</th>' + "".join(f"<td>{lvchip(C(c)['level'])}</td>" for _, c, *_ in cmp) + "</tr>"
         + "".join(f'<tr><th scope="row">{q}</th>' + "".join(f"<td>{row[2 + k]}</td>" for row in cmp) + "</tr>" for k, q in enumerate(RQ)))
ccards = "".join("<li>" + ext(C(c)["url"], f'<span class="pt-ccard__h">{dic(i, 30, "#0B3459")}<b>{c}</b></span><span class="pt-ccard__b"><span><small>Level</small>{lvchip(C(c)["level"])}</span>'
                              + "".join(f"<span><small>{q}</small>{v}</span>" for q, v in zip(RQ, (w, pu, b))) + "</span>", "klw-card pt-ccard") + "</li>"
                 for i, c, w, pu, b in cmp)
sec("compare", head("Shortlist with confidence", two("Compare popular", "courses"))
    + f'<div class="pt-cmp klw-card"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="pt-ccards">{ccards}</ul>')

# ================================================================ §8 JOURNEY: 5 steps on a coloured line through numbered circles (blue → coral); Outcomes right.
# U26: five cards beside the outcomes would be under 170px wide, so the steps run down a vertical line (the mock-up's
# order and colours), the outcomes card beside them as drawn
steps = [("binoc", "sky", "Understand", "Build awareness of your leadership style, impact and opportunities."),
         ("sprout", "teal", "Use", "Apply practical leadership tools and techniques in real work."),
         ("gear", "olive", "Manage", "Lead people and performance with structure, clarity and consistency."),
         ("shield", "gold", "Govern", "Make better decisions, set clear direction and create the right conditions for success."),
         ("chart", "coral", "Transform", "Drive lasting change and higher performance across the team and organisation.")]
outcomes = ["More confident and effective leaders", "Higher team engagement and performance", "Stronger collaboration and accountability",
            "Greater resilience and adaptability", "Better, faster decisions", "Leadership capability that supports long-term growth"]
st = "".join(f'<li class="klw-card pt-jy"{cv(t)}><span class="pt-jy__n">{k + 1}</span>{bic(i, t, 34)}<h3>{nm}</h3><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(steps))
sec("journey", head("From individual contributor to organisational leader", two("Leadership development", "journey"))
    + f'<div class="pt-journey"><ol class="pt-jys">{st}</ol><div class="klw-card pt-outc"><div class="pt-outc__h">{bic("target", "coral", 30)}<span><h3>Outcomes</h3><p class="pt-outc__p">What the training aims for</p></span></div><ul>'
    + "".join(f'<li>{I("check", 20)}<span>{o}</span></li>' for o in outcomes) + "</ul></div></div>")

# ================================================================ §9 SKILLS: 6 tall cards (icon · title · line · level chip) + the cream band (book icon, serif title, line, button, Lisbon rooftops + tile right)
skills = [("user", "sky", "Foundation", "Self-leadership", "Build self-awareness, focus and personal leadership habits."),
          ("tools", "teal", "Intermediate", "Practical application", "Use proven tools and techniques in real work situations."),
          ("bulb", "gold", "Intermediate", "Critical thinking", "Make better, more informed decisions."),
          ("users", "sky", "Intermediate", "Collaboration", "Build trust and achieve more together across teams."),
          ("scale", "coral", "Advanced", "Responsible leadership", "Lead with integrity, responsibility and care."),
          ("sprout", "olive", "Advanced", "Innovation mindset", "Embrace new perspectives, experiment and drive improvement.")]
sec("skills", head("The capabilities behind effective leadership", two("Skills and capabilities", "developed"))
    + '<ul class="pt-skills">' + "".join(f'<li class="klw-card pt-skill"{cv(t)}>{bic(i, t, 40)}<h3>{nm}</h3><p>{d}</p>{lvchip(lv)}</li>' for i, t, lv, nm, d in skills) + "</ul>"
    + gband("book", "From knowledge to capability.", "Build practical leadership skills, apply them in real work, and create lasting impact for yourself, your team and your organisation.",
            "Browse all courses", "#ml-catalogue"))   # Tweaks 2 (user): no side photo (BG-01 dropped), the button back on the right

# ================================================================ §10 APPLICATIONS: 6 cards (icon + title, 4 ticks) + a cream band
apps = [("users", "sky", "HR", ["Build leadership capability across HR and people teams", "Lead change, culture and engagement initiatives across the business", "Strengthen manager coaching and feedback skills", "Support talent development and succession"]),
        ("db", "teal", "Finance & accounting", ["Lead with influence and commercial acumen", "Improve collaboration with operations, sales and other functions", "Drive performance, ownership and accountability across finance teams", "Navigate change, risk and competing priorities"]),
        ("megaphone", "sky", "Sales & marketing", ["Lead high-performing, customer-focused teams", "Build influence and stronger client relationships", "Drive collaboration between sales, marketing and other functions", "Lead change in a dynamic market environment"]),
        ("gear", "teal", "Operations", ["Lead continuous improvement and efficiency", "Engage and align cross-functional teams around shared goals", "Build a culture of performance and accountability", "Adapt to operational change and new priorities"]),
        ("headset", "sky", "Customer service", ["Lead service teams with empathy and clarity", "Strengthen customer trust and commitment", "Manage performance, coaching and development", "Lead service teams through change, growth and periods of higher demand"]),
        ("chart", "olive", "Leadership and strategy", ["Shape the leadership vision and long-term direction", "Make better, more confident strategic decisions", "Align and engage stakeholders across the business", "Build a high-performing, future-ready leadership team"])]
# Tweaks 2 (user: "Redesign Workplace applications. It looks bland and simple."): two options on the draft
appA = ('<ul class="pt-g3 pt-appa">' + "".join(f'<li class="klw-card"{cv(t)}><div class="pt-appa__h">{bic(i, t, 44)}<span><small>Leadership for</small><h3>{nm}</h3></span></div><ol>'
                                              + "".join(f'<li><span class="pt-appa__n">{k + 1:02d}</span><span>{x}</span></li>' for k, x in enumerate(bs)) + "</ol></li>"
                                              for i, t, nm, bs in apps) + "</ul>")
appB = ('<div class="pt-appb"><ul class="pt-appb__tabs" role="tablist" aria-label="Teams and functions">'
        + "".join(f'<li role="presentation"><button type="button" class="pt-appb__t{" is-on" if k == 0 else ""}" role="tab" id="ml-appt{k + 1}" aria-controls="ml-appp{k + 1}" '
                  f'aria-selected="{"true" if k == 0 else "false"}" tabindex="{0 if k == 0 else -1}"{cv(t)}>{bic(i, t, 28)}<span>{nm}</span>{I("chevr", 18)}</button></li>'
                  for k, (i, t, nm, bs) in enumerate(apps))
        + '</ul><div class="pt-appb__ps">'
        + "".join(f'<div class="pt-appb__p" role="tabpanel" id="ml-appp{k + 1}" aria-labelledby="ml-appt{k + 1}"{"" if k == 0 else " hidden"}{cv(t)}>'
                  f'<div class="pt-appb__ph">{dic(i, 64, "#062C50")}<span><small>Leadership training for</small><h3>{nm}</h3></span></div><ul>'
                  + "".join(f'<li>{I("check", 22)}<span>{x}</span></li>' for x in bs) + "</ul></div>" for k, (i, t, nm, bs) in enumerate(apps))
        + "</div></div>")
sec("applications", head("Leadership where work actually happens", two("Workplace", "applications"), "See how leadership training creates real impact across different teams and functions in your organisation.")
    + appA   # Tweaks 3 (user: "Option A, but … each number must wrap in 2 lines"): option B removed; every use two lines
    + gband("msgs", "Leadership training for every team.", "Tell us which teams you want to develop, and we’ll show how leadership training applies to their work.", "Discuss your use cases", CONTACT))

# ================================================================ §11 PORTUGAL CONTEXT: heading · the Lisbon photo left (from the page edge) · 4 cards + 2 fact tiles right · 10 town chips
local = [("factory", "olive", "Industry-relevant examples", "Scenarios drawn from Portuguese workplaces and business contexts."),
         ("users", "teal", "Leading across cultures", "Build leadership skills for diverse and multicultural teams."),
         ("network", "teal", "Experienced facilitators", "Facilitators who understand the Portuguese business context and culture."),
         ("pin", "gold", "Regional reach", f"Training in Lisbon, Porto and across {COUNTRY}, onsite or virtually.")]
ltiles = [("olive", str(len(CITIES)), f"places across {COUNTRY}"), ("sky", "Live online", "or face to face, as you prefer")]   # one fact, one place: the 44 count is in the hero and the catalogue
PLACES = ["Lisbon", "Porto", "Braga", "Coimbra", "Funchal", "Faro", "Aveiro", "Setúbal", "Évora", "Ponta Delgada"]   # as Mauritius after its Tweaks 1: the main towns + the count
assert all(x in CITIES for x in PLACES), [x for x in PLACES if x not in CITIES]
# Tweaks 2 (user: "All the contents in Leadership training in the Portugal context must fit within the content width, no
# overlaps. Also do a redesign since it looks weird."): everything inside the content width; two options on the draft
lcards = "".join(f'<li class="klw-card pt-lc"{cv(t)}>{bic(i, t, 40)}<h3>{a}</h3><p>{b}</p></li>' for i, t, a, b in local)
lt = "".join(f'<li{cv(t)}><b>{a}</b><span>{b}</span></li>' for t, a, b in ltiles)
pl = "".join(f"<li>{x}</li>" for x in PLACES) + f'<li class="pt-places__more">+ {len(CITIES) - len(PLACES)} more places</li>'
locA = (f'<div class="pt-loca"><div class="pt-loca__ban" data-img="IMG-02">{pic("IMG-02", "40% 55%")}<ul class="pt-loca__tiles">{lt}</ul></div>'
        f'<ul class="pt-g4 pt-loca__cards">{lcards}</ul><div class="pt-places">{bic("pin", "coral", 24)}<b>Onsite in</b><ul>{pl}</ul></div></div>')
locB = (f'<div class="pt-locb"><div class="pt-locb__ph">{pic("IMG-02", "40% 55%")}<div class="pt-locb__pl">{dic("pin", 34, "#0A2B4A")}<b>Onsite across {COUNTRY}</b><ul>{pl}</ul></div></div>'
        f'<div class="pt-locb__r"><ul class="pt-locb__cards">{lcards}</ul><ul class="pt-locb__tiles">{lt}</ul></div></div>')
sec("local", head("Built for real organisational contexts", two("Leadership training in the", f"{COUNTRY} context"), f"Practical, relevant leadership training, designed for organisations and leaders operating in {COUNTRY}.")
    + locB)   # Tweaks 3 (user, 2026-12-08: "I choose Option B"): option A removed

# ================================================================ §12 DELIVERY: 5 step cards with arrows in the gaps (U26) + "What you can expect"
dsteps = [("doc", "sky", "Explain", "Introduce key leadership concepts and the “why” behind them."),
          ("monitor", "teal", "Demonstrate", "Show real examples and practical applications."),
          ("tools", "gold", "Practise", "Apply the skills in realistic exercises, discussions and team activities."),
          ("target", "teal", "Apply", "Put the learning into context with your own goals and team."),
          ("chart", "olive", "Reflect and improve", "Review key takeaways, get feedback and create a clear plan for continued growth.")]
# Tweaks 3 follow-up (user: "Increase the length of each check item in 'What can you expect' to two lines"): each says a little more
expect = ["Practical, business-focused learning built around real workplace situations", "Interactive sessions with discussion, group work and hands-on practice",
          "Real examples and practical tools your team can use straight away at work", "A clear action plan to apply, sustain and build on what you learn",
          f"Live online or face to face, onsite at your premises across {COUNTRY}", "Courses at every level, from Foundation to Intermediate and Advanced"]
assert len(expect) == 6   # Tweaks 3 (user, 2026-12-08: "reduce the check list in What can you expect to 6 and make sure each wrap to two lines")
# Tweaks 2 (user: "Redesign the How this training is delivered."): two options on the draft
xt = "".join(f"<li>{I('check', 22)}<span>{x}</span></li>" for x in expect)
dlA = ('<ol class="pt-dla">' + "".join(f'<li{cv(t)}><span class="pt-dla__n">{k + 1}</span><div class="klw-card pt-dla__c">{bic(i, t, 40)}<h3>{nm}</h3><p>{d}</p></div></li>'
                                      for k, (i, t, nm, d) in enumerate(dsteps)) + "</ol>"
       + f'<div class="pt-dlx"><div class="pt-dlx__h">{dic("doc", 56, "#05284A")}<h3>What you can expect</h3></div><ul>{xt}</ul></div>')
dlB = ('<ol class="pt-dlb">' + "".join(f'<li{cv(t)}><h3 class="pt-dlb__h"><small>Step {k + 1}</small>{nm}</h3><div class="pt-dlb__b">{bic(i, t, 38)}<p>{d}</p></div></li>'
                                      for k, (i, t, nm, d) in enumerate(dsteps)) + "</ol>"
       + f'<div class="klw-card pt-dlbx"><h3>{bic("doc", "sky", 30)}What you can expect</h3><ul>{xt}</ul></div>')
sec("delivery", head("A practical learning experience", two("How this training is", "delivered"), "A practical, hands-on learning experience that builds real leadership capability and puts it into action.")
    + dlA)   # Tweaks 3 (user, 2026-12-08: "I choose Option A"): option B removed

# ================================================================ §13 FORMATS: the mock-up's table, a navy head row with icons; no prices
fmts = [("coffee", "gold", "Lunch and learn", "30–60 minutes", "Quick, focused learning on a specific topic.", "ov", ["High-impact, low time commitment.", "Great for building awareness."]),
        ("clock", "gold", "Half-day", "3–4 hours", "Building practical skills with time to apply.", "ovb", ["Focused, practical and interactive.", "Minimal time away from core work."]),
        ("cal", "gold", "1-day", "6–7 hours", "Developing core leadership skills or a key capability.", "ovb", ["Deeper understanding and practice.", "Visible, real-world application."]),
        ("cal", "gold", "2-day", "2 × 6–7 hours", "More in-depth learning and behaviour change.", "ovb", ["Greater depth, practice and feedback.", "Stronger, more lasting impact."]),
        ("layers", "gold", "Multi-session", "3–6 sessions<small>over weeks</small>", "Sustained development, practice and real-world application.", "ovb", ["Build, apply and reinforce learning.", "Drives meaningful, lasting change."]),
        ("sliders", "gold", "Custom pathway", "Flexible<small>e.g. 1–12 weeks</small>", "A tailored programme for specific goals, roles or teams.", "ovb", ["Fully aligned to your context and goals.", "Maximum relevance and business impact."])]
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
fh = [("cal", "Programme format"), ("clock", "Duration"), ("users", "Best for"), ("monitor", "Delivery options"), ("star", "Key benefits")]
def frow(i, t, nm, du, bf, dl, kbs):
    chips = "".join(f'<span class="pt-chip pt-chip--{x}">{DEL[x]}</span>' for x in dl)
    return (f'<tr><th scope="row"><span class="pt-fmt">{bic(i, t, 24)}{nm}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips}</td><td data-l="Key benefits"><ul>' + "".join(f"<li>{I('check', 16)}<span>{x}</span></li>" for x in kbs) + "</ul></td></tr>")
sec("formats", head("Match the format to the outcome", two("Programme formats", "and duration"))
    + '<div class="klw-cmp klw-fmt pt-fmtt"><table><thead><tr>' + "".join(f'<th scope="col"><span>{dic(i, 26, "#0B3459")}{x}</span></th>' for i, x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("signpost", "Help me choose the right format", "Tell us about your goals, team and timeline, and we’ll recommend the best programme format for you.", "Help me choose a format", CONTACT))

# ================================================================ §14 STANDARD VS CUSTOMISED: 2 panels (pale blue · pale cream) + a strip of 5 icon steps and the coral button
std = ["Proven leadership frameworks and core models.", "Best practice content, tools and practical exercises.", "High-quality learning design and participant materials.",
       "A consistent, engaging and interactive learning experience.", "Quality assurance and a learning impact approach."]
cus = ["The specific leadership skills, topics and focus areas.", "Real business challenges and use cases from your context.", "The examples, scenarios and group activities.",
       "The delivery format, duration and learning journey.", "The language, sector and organisational priorities."]
ways = [("target", "coral", "Contextualise", "Examples and scenarios from your industry and workplace."),
        ("user", "sky", "Personalise", "Matched to your participants’ roles, experience and level."),
        ("pin", "olive", "Localise", f"Set in the {COUNTRY} business context and culture."),
        ("share", "gold", "Align", "Linked to your organisation’s goals and priorities."),
        ("chart", "teal", "Measure", "Clear objectives agreed up front and reviewed afterwards.")]
def stdbox(title, icon, t, k, items):
    return (f'<div class="klw-card pt-std__box pt-std__box--{k}"{cv(t)}><div class="pt-std__h">{bic(icon, t, 40)}<h3>{title}</h3></div><ul>'
            + "".join(f"<li>{I('check', 20)}<span>{x}</span></li>" for x in items) + "</ul></div>")
wlabel = f'Discuss customisation {I("arrow", 18)}'
# Tweaks 3 follow-up (user, 2026-12-08: "Redesign pt-ways klw-card in Consistency Where it Matters"): three options on the
# draft; each way gets a line saying what it means
wbtn = lambda c: ext(CUSTOM, wlabel, f"klw-gband__btn {c}")
waysA = (f'<div class="pt-wa"><div class="pt-wa__h"><h3>Five ways we tailor every course</h3>{wbtn("pt-wa__btn")}</div><ol class="pt-wa__l">'
         + "".join(f'<li class="klw-card"{cv(t)}><span class="pt-wa__n">{k + 1:02d}</span>{bic(i, t, 40)}<h4>{nm}</h4><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(ways))
         + "</ol></div>")
waysB = ('<div class="pt-wb klw-card"><p class="pt-wb__t">How we tailor every course</p><ol class="pt-wb__l">'
         + "".join(f'<li{cv(t)}><span class="pt-wb__c">{dic(i, 30, "#05284A")}<i>{k + 1}</i></span><h4>{nm}</h4><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(ways))
         + f'</ol><p class="pt-wb__b">{wbtn("pt-wb__btn")}</p></div>')
waysC = (f'<div class="pt-wc"><div class="pt-wc__h"><p class="klw-eyebrow">How we customise</p><h3>Five ways your course is made for your organisation</h3>'
         f'<p>The core stays proven and consistent; these five make it yours.</p>{wbtn("pt-wc__btn")}</div><ol class="pt-wc__l">'
         + "".join(f'<li{cv(t)}>{dic(i, 34, "#05284A")}<span><h4>{nm}</h4><p>{d}</p></span></li>' for i, t, nm, d in ways)
         + "</ol></div>")
sec("custom", head("Consistency where it matters", two("Standard vs", "customised"))
    + f'<div class="pt-std">{stdbox("What stays standard", "layers", "sky", "s", std)}{stdbox("What we customise", "sliders", "olive", "c", cus)}</div>'
    + opt("A", "Five cards: number, icon, the way and a line; the heading and the button above them", waysA)
    + opt("B", "A stepper: five numbered steps on one line, the button under them", waysB)
    + opt("C", "A navy panel: the heading and the button left, the five ways as rows right", waysC))

# ================================================================ §15 FACILITATORS: 6 cards 3 × 2 (icon left · title · line) + a cream band
crit = [("cap", "sky", "Deep leadership expertise", "Experienced professionals with a strong track record in leadership development."),
        ("chart", "olive", "Real-world perspective", "Practical business experience across industries and organisational contexts."),
        ("msgs", "coral", "Skilled at creating impact", "Engaging, inclusive and practical facilitation that drives insight, confidence and action."),
        ("users", "gold", "Cultural and local insight", f"Facilitators who understand the Portuguese business context, culture and leadership challenges."),
        ("layers", "teal", "The right fit for your needs", "Matched to your goals, sector, team dynamics and desired learning outcomes."),
        ("sprout", "olive", "A collaborative partner", "Working with you to ensure relevance, engagement and lasting impact for your organisation.")]
sec("facilitators", head("The right expertise for the requirement", two("Expert", "facilitators"))
    + '<ul class="pt-g3 pt-facs">' + "".join(f"<li class='klw-card pt-fac'{cv(t)}>{bic(i, t, 38)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in crit) + "</ul>"
    + gband("users", "We match the right facilitators to your goals.", "Tell us about your team and objectives, and we’ll recommend the best facilitators for your leadership training.", "Find a facilitator", CONTACT))

# ================================================================ §16 TESTIMONIALS: 3 real knowlesti.sg reviews, word for word (this site's Customized page 6596 quotes them, 2026-12-08)
revs = [("sky", "Singapore Institute of Management", "Good if can also tailor to the level of participants in the workshop (similar to how it was conducted today). The trainer is very flexible!"),
        ("olive", "Global PSA", "It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills."),
        ("coral", "FrieslandCampina Development Centre AMEA Pte Ltd", "I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.")]
def rev(t, nm, q):
    f, _, w, h = LOGO[nm]
    return (f'<li class="klw-card pt-rv"{cv(t)}><span class="pt-rv__q" aria-hidden="true">“</span><blockquote>{q}</blockquote>'
            f'<p class="pt-rv__by"><span class="pt-rv__logo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
            f'<span><b>{nm}</b><small>Course participant</small></span></p></li>')
sec("testimonials", head("What our clients say", two("Client", "testimonials"), "Real feedback from organisations that have trained with Knowles Training Institute.")
    + '<ul class="pt-g3 pt-rvs">' + "".join(rev(*r) for r in revs) + "</ul>"
    + f'<p class="pt-more">{ext(REVIEWS, "Read all reviews " + I("arrow", 18), "pt-go")}</p>')

# ================================================================ §17 TRAINING IN PRACTICE: example programmes (no results claimed), a photo head with the title over it
prac = [("IMG-03", "Building a stronger leadership pipeline",
         "Prepare high-potential talent for broader leadership roles.",
         "Emerging leaders across multiple departments.",
         "A tailored leadership development programme with practical tools, coaching and real business projects.",
         "Participants lead real business projects that prepare them for broader leadership roles."),
        ("IMG-04", "Leading through organisational change",
         "Build leader capability to navigate a major change initiative.",
         "Senior and middle managers across the organisation.",
         "A change and leadership programme combining practical frameworks, team workshops and ongoing support.",
         "Leaders use the frameworks to align their teams and guide them through the transition."),
        ("IMG-05", "Improving team performance & accountability",
         "Increase team performance and strengthen accountability.",
         "People leaders and team managers in key business areas.",
         "A hands-on programme focused on team leadership, effective delegation and performance conversations.",
         "Managers practise setting clearer goals and building stronger ownership in their teams.")]
PROWS = [("target", "coral", "Challenge"), ("users", "sky", "Audience"), ("gear", "olive", "Solution"), ("chart", "teal", "Application")]
# Tweaks 2 (user: "Remove the images in the Training in practice. Replace them with SVG cards."): each card's head is a
# Style D banner (shared/rules/svg-style-guide.md → Style D: the city scene in navy with a coral ground, one topic icon,
# the pill as HTML); IMG-03…05 dropped. The rows line up across the cards (subgrid).
CASE_PAL = ca.palette("#0B3459", "#C4542C")
CASE_IC = {"IMG-03": "ladder", "IMG-04": "cycle", "IMG-05": "trophy"}   # pipeline · change · team performance
def case(slot, nm, *vals):
    rows_ = "".join(f'<div class="pt-cs__r"><b>{bic(ri, rt, 26)}{rk}</b><p>{v}</p></div>' for (ri, rt, rk), v in zip(PROWS, vals))
    return f'<li class="klw-card pt-cs">{ca.banner(CASE_IC[slot], CASE_PAL, "city", tag="Example programme")}<h3>{nm}</h3>{rows_}</li>'
sec("practice", head("From learning need to workplace action", two("Training in", "practice"), "Examples of how a leadership programme can be shaped around an organisation’s challenge.")
    + '<ul class="pt-css">' + "".join(case(*p) for p in prac) + "</ul>")

# ================================================================ §18 INSIGHTS: 5 cards (icon · title · line), no links (no real articles)
ins = [("bulb", "gold", "Leading change with confidence", "Practical ways to guide your team through change and uncertainty."),
       ("users", "sky", "Building high-performing teams", "Key leadership behaviours that build teamwork, trust and results."),
       ("chart", "olive", "Developing the next generation", "How to identify, grow and prepare future leaders in your organisation."),
       ("msg", "teal", "Communicating with impact", "Simple, practical techniques to be clearer, more influential and more engaging."),
       ("sprout", "coral", "Sustainable leadership", "Leading people and performance with a long-term, people-focused mindset.")]
sec("insights", head("Ideas that shape our programmes", two("Leadership", "insights"), f"Leadership ideas, practical tips and perspectives for people leaders in {COUNTRY}.")
    + '<ul class="pt-ins5">' + "".join(f"<li class='klw-card pt-ins'{cv(t)}>{bic(i, t, 38)}<h3>{a}</h3><p>{b}</p></li>" for i, t, a, b in ins) + "</ul>")

# ================================================================ §19 RELATED TOPICS → the corporate hub's tabs (DOMAIN.md → Related topics); no brochure band (no PDF)
rel = [("users", "sky", "Organisational level", "Build the management skills to lead teams, drive performance and deliver results.", "1919"),
       ("msg", "olive", "Communication skills", "Strengthen communication, influence and stakeholder engagement across your organisation.", "1912"),
       ("chart", "coral", "Strategy tools", "Develop the strategic mindset, planning skills and business acumen to create long-term value.", "19113"),
       ("cycle", "gold", "Mentoring & coaching", "Coach and mentor people through change and build a more adaptable organisation.", "1917"),
       ("network", "teal", "Teamwork and collaboration", "Strengthen collaboration, trust and team performance across teams and functions.", "19114"),
       ("bulb", "sky", "Problem solving & decisions", "Use structured thinking to solve problems and make better decisions as a leader.", "19111")]
sec("related", head("Build the capabilities around leadership", two("Related", "topics"), f"Explore other training categories that complement leadership development and support wider organisational growth in {COUNTRY}.")
    + '<ul class="pt-g3 pt-rels">' + "".join("<li>" + link(f"{HUB}#elementor-tab-title-{n_}", f'{bic(i, t, 38)}<span class="pt-rel__t"><h3>{a}</h3><p>{b}</p><em>View {a[0].lower() + a[1:]} courses {I("arrow", 16)}</em></span>', "klw-card pt-rel", t) + "</li>"
                                           for i, t, a, b, n_ in rel) + "</ul>")

# ================================================================ §20 FAQ: exactly 10 (the mock-up's 4 groups set the order), the starter's two columns of five
QA = [
 ("What is leadership training?", "It is a structured learning programme that builds the mindset, skills and behaviours needed to lead yourself, your team and the wider organisation more effectively."),
 ("Who is leadership training for?", "Anyone who leads people or work: new and aspiring leaders, established managers and team leaders, and senior leaders and executives. Our courses are grouped into Foundation, Intermediate and Advanced levels, so each group gets the right depth."),
 ("What skills does it develop?", "Self-leadership, communication, coaching and feedback, delegation, decision-making, collaboration and leading change, practised through tools and exercises you can apply to real work straight away."),
 ("How do I choose the right course?", "Start with your goals, your team’s current capability and the skills you want to strengthen. Tell us about them through our Contact page and we will recommend the courses and level that fit."),
 ("What if we have specific challenges?", "Every course can be contextualised to meet your organisation’s training needs, with examples, scenarios and activities from your industry, and aligned to your goals. For a programme built entirely around your organisation, see our customised corporate training."),
 ("How is it different from management training?", "Leadership training focuses on influence, direction and bringing people with you, while management training is more about planning, organising and day-to-day execution. Most managers need both."),
 ("Do you offer different levels, and how do we know which is right?", "Yes. Courses are marked Foundation (new and aspiring leaders), Intermediate (established managers) or Advanced (senior leaders and executives). Choose by your participants’ experience and responsibilities, or ask us and we will recommend the right level."),
 ("What affects the cost?", "The format and duration, the number of participants and how much customisation you need. Send us your requirements and we will reply with a tailored quote."),
 ("Can you deliver training at our premises?", f"Yes. Our courses are available both online and face to face: onsite at your premises in {len(CITIES)} places across {COUNTRY}, including Lisbon, Porto, Braga, Coimbra and Faro, virtually (live online) or as a blended programme."),
 ("What are the booking steps?", "Tell us your goals, team size, preferred format and dates through our Contact page. We get back to you in less than 1 working day with recommendations, then agree the programme, the dates and the delivery details with you.")]
assert len(QA) == 10
def faq(k, q, a):
    return (f'<details class="klw-faq ml-faq" name="ml-faq"><summary><span class="ml-qn">{k:02d}</span><span>{q}</span><span class="ml-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Answers before you enquire", two("Frequently asked", "questions"), f"Find quick answers to common questions about our leadership training courses in {COUNTRY}, from choosing the right course to delivery options and onsite training.")
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>",
    "klw-sec ml-faqsec")   # Tweaks 2 (user): no card band in the FAQ

# ================================================================ §21 CTA: navy band, centred serif H2, 3 points, coral + white-outline buttons (no arrows, U32), 4 service points; Lisbon rooftops left and right
# Tweaks 3 (user, 2026-12-08: "Remove ul.pt-cpts · Increase the length of ul.pt-serv to span the content width and equalize each item")
serv = [("zap", "Fast response"), ("check", "Tailored recommendations"), ("monitor", "Flexible delivery"), ("headset", "End-to-end support")]
# Tweaks 2 (user: "The CTA section should be left aligned, not centered."): copy left, the photo on the right only
sec("cta", f'''<div class="pt-cta__ph pt-cta__ph--r" data-img="BG-02">{pic("BG-02", "70% 60%")}</div>
<div class="klw-wrap pt-cta__in"><p class="klw-eyebrow">Start the conversation</p><h2>Build stronger leaders with leadership training <span>in {COUNTRY}</span></h2>
<p>Develop the leadership capability, confidence and performance your organisation needs to grow, adapt and succeed in {COUNTRY}’s dynamic business environment.</p>
<div class="pt-btns pt-ctas">{ext(HUB, "Explore corporate courses", "pt-btn pt-btn--fill")}{ext(CONTACT, "Get a recommendation", "pt-btn pt-btn--light")}</div>
<ul class="pt-serv">{"".join(f"<li>{dic(i, 28, '#03203D')}<span>{x}</span></li>" for i, x in serv)}</ul></div>''',
    "klw-sec pt-cta", wrap=False)

# ================================================================ the global KTI footer (Tweaks 3 follow-up, user 2026-12-08: "Add the site-wide kti
# footer"): the site's own footer is one © line (as on the lunch mother page), so the page carries the global footer
# (shared/rules/footer.md, kti_starter.site_footer, the lunch page's categories) and hides the theme's footer on this page only
FCATS = [("Leadership Training", "1916"), ("Communication Skills", "1912"), ("Customer Service", "1914"), ("Mentoring and Coaching", "1917"),
         ("Problem Solving", "19111"), ("Teamwork and Collaboration", "19114"), ("Personal Development", "19110"), ("Conflict Resolution", "1913")]
FOOT = ks.site_footer("ml", S, [(n_, f"{HUB}#elementor-tab-title-{k_}") for n_, k_ in FCATS]).replace('class="ml-wrap"', 'class="klw-wrap"')

# ---------------------------------------------------------------- order: the mock-ups' 01–21 (section-map.md); no enquiry section (user, 2026-12-08)
ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="ml-([a-z]+)"', h).group(1)
assert [_id(h) for h in H1] == ORDER, [_id(h) for h in H1]
# U37 (2026-12-08): never one background for every section. Navy hero · then plain (the cream page) and a panel by turns,
# the panels pale azulejo blue (b) or warm sand (s), never two of a kind in a row · navy CTA
PANEL = {"problems": "b", "catalogue": "s", "compare": "b", "skills": "s", "local": "b", "formats": "s", "facilitators": "b",
         "practice": "s", "related": "b"}
H1[:] = [h.replace('class="klw-sec', f'class="klw-sec pt-panel pt-panel--{PANEL[_id(h)]}', 1) if _id(h) in PANEL else h for h in H1]
_k = [PANEL.get(i, "n" if i in ("hero", "cta") else "p") for i in ORDER]
assert all(a != b for a, b in zip(_k, _k[1:])), _k


# ================================================================ CSS: the reference stylesheet, recoloured to the Portugal palette (DESIGN.md)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)
def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))
FIXED = {   # the reference's named colours → Portugal (DESIGN.md → Build values: navy #032949, ink #37405B, mut #535C73, coral #C4542C, the accents)
    "#0f2922": "#032949", "#0f2821": "#032949", "#1d2a27": "#032949",
    "#3b4d44": "#37405b", "#4f645a": "#4a5368", "#4d6258": "#4a5368", "#56625f": "#4a5368",
    "#64796e": "#535c73", "#6e8378": "#535c73", "#91a49a": "#8a90a2",
    "#24584a": "#032949", "#be562d": "#c4542c", "#173d34": "#103e67", "#14362d": "#032949", "#13342b": "#032949", "#0e251f": "#002444",
    "#5c7a34": "#687c2c", "#c98a26": "#c08c1c", "#6d4c6e": "#1870bc", "#2f7d6d": "#008880", "#b9542c": "#c4542c", "#a8432f": "#c4542c",
    "#f3ebdc": "#efe8dc", "#fcfaf5": "#fdfbf8", "#f8f4eb": "#f8f4ec",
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
    if 90 <= hue <= 179:                            # the reference's greens → navy (pale tints → pale blue-grey)
        return _out(_hls(207, light if light > .8 else light * .92, min(.85, sat * 1.6)))
    if hue < 30 and light < .6:                     # rust → coral (buttons, highlights)
        return _out(_hls(16, min(light, .47), .63))
    if 30 <= hue <= 50 and light < .8:              # gold → the Portugal gold
        return _out(_hls(41, min(light, .5), .74))
    return h                                        # creams and beiges stay: the Portugal page is warm cream too
def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"
ref = open(REF, encoding="utf-8").read()
REFCSS = ref[ref.index("<style>") + 7:ref.index("</style>")]
REFCSS = re.sub(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])", lambda m: recolour_hex(m.group(0)), REFCSS)
REFCSS = re.sub(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([\d.]+)\s*\)", recolour_rgba, REFCSS)

# the azulejo tile (DESIGN.md → Signature motif): a four-petal rosette in a square, quarter circles in the corners, #1870BC on white
TILE_SVG = ("<svg xmlns='http://www.w3.org/2000/svg' width='36' height='36' viewBox='0 0 36 36'><rect width='36' height='36' fill='#fff'/>"
            "<g fill='#1870bc'><path d='M18 5c3.2 4.2 3.2 8.6 0 13c-3.2-4.4-3.2-8.8 0-13zM18 31c-3.2-4.2-3.2-8.6 0-13c3.2 4.4 3.2 8.8 0 13zM5 18c4.2-3.2 8.6-3.2 13 0c-4.4 3.2-8.8 3.2-13 0zM31 18c-4.2 3.2-8.6 3.2-13 0c4.4-3.2 8.8-3.2 13 0z'/>"
            "<path d='M0 0h7a7 7 0 0 1-7 7zM36 0v7a7 7 0 0 1-7-7zM0 36v-7a7 7 0 0 1 7 7zM36 36h-7a7 7 0 0 1 7-7z'/>"
            "<circle cx='9' cy='9' r='1.4'/><circle cx='27' cy='9' r='1.4'/><circle cx='9' cy='27' r='1.4'/><circle cx='27' cy='27' r='1.4'/></g>"
            "<circle cx='18' cy='18' r='2.4' fill='#fff'/><circle cx='18' cy='18' r='1.2' fill='#c08c1c'/>"
            "<rect x='.4' y='.4' width='35.2' height='35.2' fill='none' stroke='#1870bc' stroke-opacity='.3' stroke-width='.8'/></svg>")
TILE = 'url("data:image/svg+xml,' + quote(TILE_SVG, safe=" =:/'.,-()") + '")'

NG = r"""
/* ---------------------------------------------------------------- the starter's layer (its round 3, 2026-12-02), recoloured to Portugal (from Mauritius's copy, its colours swapped) */
html:has(.ml-page){scroll-behavior:smooth}
body:has(.ml-page){overflow-x:clip}
.ml-page .klw-sec,.ml-page .kaf-req{scroll-margin-top:90px}
.ml-page .klw-grad{background:none;-webkit-background-clip:border-box;background-clip:border-box;color:#c4542c}
.ml-page .klw-hero h1 span,.ml-page .kaf-cta h2 span,.ml-page .kaf-req__panel h3 span{color:#f2b94b}
/* picture-card banners: a deep-green panel with the course area's icon (no drawn scenery, U22) */
.ml-page .ml-ban{display:flex!important;align-items:flex-end;justify-content:center;padding-bottom:20px;color:#fff;background:radial-gradient(80% 110% at 50% 115%,color-mix(in srgb,var(--c) 75%,#103e67) 0,transparent 62%),linear-gradient(160deg,#103e67 0,#032949 72%)}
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
   colour behind it (hero rgb(7,35,70) → rgb(11,46,82); CTA rgb(7,35,70) → rgb(11,46,82)), so colour and light meet as well */
.ml-page .klw-hero__bg::after,.ml-page .kaf-cta__ph::after{content:"";position:absolute;inset:0;pointer-events:none}
.ml-page .klw-hero__bg::after{background:linear-gradient(90deg,rgb(7,35,70) 0,rgba(4,70,50,.9) 12%,rgba(5,78,56,.66) 26%,rgba(5,88,63,.36) 42%,rgba(6,96,69,.12) 60%,rgba(6,101,72,0) 76%)}
.ml-page .kaf-cta__ph{-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 10%,rgba(0,0,0,.35) 24%,rgba(0,0,0,.7) 38%,rgba(0,0,0,.92) 50%,#000 60%);mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 10%,rgba(0,0,0,.35) 24%,rgba(0,0,0,.7) 38%,rgba(0,0,0,.92) 50%,#000 60%)}
.ml-page .kaf-cta__ph::after{background:linear-gradient(90deg,rgb(7,35,70) 0,rgba(7,102,74,.9) 12%,rgba(8,110,79,.66) 26%,rgba(8,118,85,.36) 42%,rgba(9,124,89,.12) 60%,rgba(9,128,92,0) 76%)}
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
.ml-page .kaf-req__grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);align-items:stretch;border-radius:20px;overflow:hidden;box-shadow:0 24px 50px -30px rgba(3,41,73,.55)}
.ml-page .kaf-req__card{border:0;border-radius:0;box-shadow:none;padding:32px 32px 26px;background:#fff;container:mlf/inline-size}
.ml-page .kaf-req__card:hover{transform:none;box-shadow:none}
.ml-page .kw-eye{display:flex;align-items:center;gap:10px;margin:0 0 6px;font-size:13px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#032949}
.ml-page .kw-eye::before{content:"";width:3px;height:16px;border-radius:2px;background:#032949}
.ml-page .kw-h2{margin:0;font-size:clamp(26px,2.6cqw,36px);font-weight:800}
.ml-page .kw-sub{margin:10px 0 20px;font-size:15px;color:#535c73}
/* the side: one deep-green panel (Tweaks 3: no tall photo column); the photo is a tile beside the heading */
.ml-page .kaf-req__side{position:relative;display:flex;flex-direction:column;background:linear-gradient(160deg,#032949 0,#002444 100%)}
.ml-page .kaf-req__panel{padding:34px 32px;color:#dfe6ef}
/* 2026-12-02 (user: "not too image-focused", no big white space): no photo; intro, three real facts, the next steps as a
   timeline, the contacts in a glass box at the foot */
.ml-page .ml-reqp{margin:12px 0 0;font-size:15px;line-height:1.55;color:#dfe6ef}
.ml-page .ml-reqf{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px!important;margin:18px 0 0}
.ml-page .ml-reqf li{display:block!important;padding:12px 12px 10px;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(255,255,255,.06);font-size:13px!important;line-height:1.35;color:#cfd9e6}
.ml-page .ml-reqf b{display:block;margin-bottom:4px;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:26px!important;font-weight:800;line-height:1;color:#f2b94b!important}
.ml-page .ml-reqc{display:grid!important;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px!important;margin:18px 0 0;padding:14px 16px;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(255,255,255,.06)}
.ml-page .ml-reqnh{margin:24px 0 12px;padding-top:20px;border-top:1px solid rgba(255,255,255,.14);font-size:12.5px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#f2c46b}
/* Tweaks 4: the steps are glass cards on an amber line; the list takes the panel's spare height (no gap before the contacts) */
.ml-page .kaf-req__panel .ml-next{position:relative;flex:1 1 auto;display:flex!important;flex-direction:column;justify-content:flex-start;gap:10px;margin:0;padding:0;list-style:none}
.ml-page .ml-next::before{content:"";position:absolute;left:29px;top:26px;bottom:26px;width:2px;background:linear-gradient(#f2b94b,rgba(242,185,75,.3))}
.ml-page .kaf-req__panel .ml-next li{position:relative;z-index:1;flex:1 1 auto;align-items:center;padding:11px 14px;border:1px solid rgba(255,255,255,.12);border-radius:12px;background:#103e67}
.ml-page .ml-next b{display:block;font-size:15px;color:#fff}
.ml-page .ml-nn{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#f2b94b;color:#032949;font-weight:800;font-size:14px}
.ml-page .kaf-req__eye{margin:0;font-size:12.5px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#f2c46b}
.ml-page .kaf-req__panel h3{margin:8px 0 0;font-size:24px;font-weight:800;line-height:1.15;color:#fff}
.ml-page .kaf-req__panel ul{display:grid;gap:16px}
.ml-page .kaf-req__panel li{display:flex;gap:12px;align-items:flex-start;font-size:13.5px;line-height:1.45}
.ml-page .kaf-req__panel li b{display:block;font-size:15px;color:#fff}
.ml-page .kaf-req__panel li>span:last-child{font-size:13.5px}
.ml-page .kaf-req__panel li a{color:#fff!important;font-weight:700}
.ml-page .kaf-req__panel .klw-gic{width:42px;height:42px}
.ml-page .ml-formnote{margin:14px 0 0;font-size:13.5px;color:#535c73}
.ml-page .ml-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.ml-page .ml-form .forminator-ui .forminator-row{margin-bottom:14px!important}
.ml-page .ml-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:700!important;color:#032949!important;margin:0 0 6px!important;font-family:"Plus Jakarta Sans",Inter,sans-serif!important}
.ml-page .ml-form .forminator-ui .forminator-required{color:#c4372f!important}
.ml-page .ml-form .forminator-ui input.forminator-input,.ml-page .ml-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:48px!important;border:1px solid #dcd6cc!important;border-radius:10px!important;background:#fff!important;padding:2px 14px 0!important;font-size:15.5px!important;color:#032949!important;font-family:Inter,sans-serif!important;box-shadow:none!important}
.ml-page .ml-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:130px!important;padding:12px 14px!important}
.ml-page .ml-form .forminator-ui input.forminator-input:focus,.ml-page .ml-form .forminator-ui textarea.forminator-textarea:focus{border-color:#032949!important;box-shadow:0 0 0 3px rgba(3,41,73,.15)!important;outline:0!important}
.ml-page .ml-form .forminator-ui .iti{display:block!important;width:100%!important}
.ml-page .ml-form .forminator-ui .iti input[type=text],.ml-page .ml-form .forminator-ui .iti input[type=tel]{padding-left:92px!important;padding-top:0!important}
.ml-page .ml-form .forminator-ui .iti .iti__selected-dial-code{font-family:Inter,sans-serif!important;font-size:15.5px!important;line-height:20.15px!important;color:#032949!important}   /* +234 on the number's baseline (user, 2026-12-02) */
.ml-page .ml-form .forminator-ui .iti.ml-dialx .iti__selected-dial-code{color:transparent!important}
.ml-page .ml-form .forminator-ui .iti input.ml-dial{position:absolute!important;top:0!important;bottom:auto!important;height:100%!important;min-height:0!important;margin:0!important;padding:0!important;border:1px solid transparent!important;border-left:0!important;border-right:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;outline:0!important;font-family:Inter,sans-serif!important;font-size:15.5px!important;font-weight:400!important;letter-spacing:normal!important;line-height:20.15px!important;color:#032949!important;pointer-events:none!important;z-index:1!important}   /* +234 drawn as an input, so it rounds like the number at every scale (Tweaks 7) */
.ml-page .ml-form .forminator-ui .forminator-checkbox-box{border-color:#032949!important}
.ml-page .ml-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:54px!important;background:#c4542c!important;color:#fff!important;border:0!important;border-radius:10px!important;font-size:16.5px!important;font-weight:700!important;font-family:"Plus Jakarta Sans",Inter,sans-serif!important;box-shadow:0 16px 30px -16px rgba(196,84,44,.9);transition:background .2s}
.ml-page .ml-form .forminator-ui .forminator-button-submit:hover{background:#032949!important}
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
 .ml-page .klw-fmt tr{border-bottom:1px solid #dcd6cc;padding:6px 0}
 .ml-page .klw-fmt td,.ml-page .klw-fmt th{border:0!important;padding:6px 16px!important}
 .ml-page .klw-fmt td[data-l]::before{content:attr(data-l);display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#535c73}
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
.ml-page .ml-pager .ml-dots button{box-sizing:content-box;width:9px;height:9px;padding:8px;background-clip:content-box!important;border:0;border-radius:99px;background:#e2d8c6;cursor:pointer;transform:none;transition:width .25s,background .25s}
.ml-page .ml-pager .ml-dots button:hover{background:#b8a98e;transform:none}
.ml-page .ml-pager .ml-dots button.is-on{width:30px;background:#032949}
.ml-page .ml-dots{gap:0!important}
@container klw (max-width:640px){.ml-page .ml-pager{flex-direction:column;gap:6px}.ml-page .ml-pager .kaf-status{text-align:center}}
/* what is: four capability cards, number and icon on top, a coloured top edge */
.ml-page .ml-caps{gap:14px}
.ml-page .ml-cap{display:flex;flex-direction:column;padding:20px 20px 22px;border:1px solid #dcd6cc;border-top:4px solid var(--c);border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(3,41,73,.5)}
.ml-page .ml-cap__top{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.ml-page .ml-cap__n{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:30px;font-weight:800;line-height:1;color:color-mix(in srgb,var(--c) 30%,#fff)}
.ml-page .ml-cap h3{margin:0;font-size:18px;font-weight:800;line-height:1.25}
.ml-page .ml-cap p{margin:6px 0 0;font-size:14.5px;line-height:1.5;color:#535c73}
/* problems: header · problem · line · course footer, rows shared by the cards of a row (subgrid) */
.ml-page #ml-problems .klw-g3{row-gap:0}
.ml-page .ml-prob{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:0;overflow:hidden}
.ml-page .ml-prob__top{display:flex;align-items:center;gap:12px;padding:18px 20px 0}
.ml-page .ml-prob__top .klw-gic{width:44px;height:44px}
.ml-page .ml-prob h3{margin:0;padding:14px 20px 0;font-size:18px;font-weight:800;line-height:1.3}
.ml-page .ml-prob p{margin:0;padding:6px 20px 16px;font-size:14.5px;line-height:1.5;color:#535c73}
.ml-page .ml-prob__rec{display:block;padding:12px 20px 14px;border-top:1px solid #ebe5dc;background:color-mix(in srgb,var(--c) 6%,#fff)}
.ml-page .ml-prob__rec .klw-rec{display:block;margin:0;font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#535c73}
.ml-page .ml-prob__rec .klw-link{margin-top:2px}
/* related: one line of icon · text · arrow button, no "Explore" row */
.ml-page .klw-rel{flex:1;display:grid!important;grid-template-columns:auto minmax(0,1fr) 36px;align-items:center;gap:16px}
.ml-page .ml-relt p{margin-top:4px}
.ml-page .ml-relgo{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:color-mix(in srgb,var(--c) 12%,#fff);color:var(--c);transition:transform .2s,background .2s,color .2s}
.ml-page .klw-rel:hover .ml-relgo{transform:translateX(3px);background:var(--c);color:#fff}
/* real feedback: quote mark · quote · logo beside the organisation, rows shared across the cards */
.ml-page .kaf-rv3{row-gap:0}
.ml-page .kaf-rv3 .ml-rv{position:relative;display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;overflow:hidden;padding:26px 26px 22px;border:1px solid #dcd6cc;border-radius:18px;background:#fff;box-shadow:0 18px 40px -30px rgba(3,41,73,.55)}
.ml-page .kaf-rv3 .ml-rv::before{content:"";position:absolute;top:0;left:0;right:0;height:4px;background:linear-gradient(90deg,#032949,#c4542c)}
.ml-page .ml-rvq{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:#fbe6dc;color:#c4542c}
.ml-page .kaf-rv3 .ml-rv blockquote{margin:16px 0 0;font-size:16.5px;line-height:1.6;color:#032949}
.ml-page .ml-rvby{display:flex;align-items:center;gap:14px;margin:20px 0 0;padding-top:18px;border-top:1px solid #ebe5dc}
.ml-page .ml-rvlogo{flex:none;display:block;width:84px;height:63px;overflow:hidden;border:1px solid #ebe5dc;border-radius:10px;background:#fff}
.ml-page .ml-rvlogo img{display:block;width:104px;height:78px;max-width:none;margin:-7.5px -10px;object-fit:contain}   /* the logo files have wide white margins */
.ml-page .ml-rvby b{display:block;font-size:15px;line-height:1.35;color:#032949}
.ml-page .ml-rvby small{display:block;margin-top:3px;font-size:13px;color:#535c73}
@container klw (max-width:900px){.ml-page .kaf-rv3 .ml-rv{margin-bottom:16px}}
/* FAQ: on a tinted band, numbered, a green edge when open (no more white on white) */
.ml-page .ml-faqsec .klw-faq{border:1px solid #dcd6cc;border-radius:14px;background:#fff;box-shadow:none;transition:border-color .2s,box-shadow .2s}
.ml-page .ml-faqsec .klw-faq:hover{border-color:#cdbfa6}
.ml-page .ml-faqsec .klw-faq[open]{border-color:#032949;background:#fff;box-shadow:0 14px 30px -22px rgba(3,41,73,.6)}
.ml-page .ml-faqsec .klw-faq summary{gap:14px;padding:10px 14px;min-height:68px;box-sizing:border-box}   /* every question the same height (2 lines fit), user 2026-12-02 */
@container klw (max-width:640px){.ml-page .ml-faqsec .klw-faq summary{min-height:72px}}
.ml-page .ml-faqsec .klw-faq summary .ml-qn{flex:none;display:grid;place-items:center;width:36px;height:36px;border-radius:10px;background:#f3ede3;color:#032949;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:13px;font-weight:800}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qn{background:#032949;color:#fff}
.ml-page .ml-faqsec .klw-faq summary .ml-qc{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#f4efe7;color:#032949;transition:transform .25s,background .25s}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qc{transform:rotate(180deg);background:#fbe6dc;color:#c4542c}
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
.ml-page .ml-fcg{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#032949}
.ml-page .kaf-fc__b b{margin-top:3px;font-size:16px}
.ml-page .kaf-fc__b small{margin-top:4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .kaf-fc .kaf-meta{margin-top:auto;padding-top:10px}   /* at the card's foot (user, 2026-12-02) */
.ml-page .ml-fcgo{position:absolute;top:14px;right:14px;color:#c4542c;transition:transform .2s}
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
.ml-page .ml-jt p{margin:0;font-size:14.5px;line-height:1.5;color:#535c73}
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
/* ---------------------------------------------------------------- Portugal layer (Stage 2, 2026-12-08): the mock-ups' layouts in the mixed finish (DESIGN.md → Look) */
.ml-page.klw{--ptsky:#1870bc;--ptteal:#008880;--ptolive:#687c2c;--ptgold:#c08c1c;--ptcoral:#c4542c;--ptnavy:#032949;--navy:#032949;--ink:#032949;--text:#37405b;--muted:#535c73;--line:#e6e0d6;--bg:#fbf8f5;--bg2:#f8f4ec;background:#fbf8f5;color:#37405b;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.ml-page .klw-sec{background:#fbf8f5}
.ml-page h1,.ml-page h2{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.01em}
.ml-page h2,.ml-page h3{color:#032949}
.ml-page h3{font-family:Inter,system-ui,sans-serif}
.ml-page .pt-serif,.ml-page .pt-caps h3,.ml-page .pt-path h3,.ml-page .pt-jy h3,.ml-page .pt-outc h3,.ml-page .pt-skill h3,.ml-page .pt-app__h h3,.ml-page .pt-dsteps h3,.ml-page .pt-expect h3,.ml-page .pt-std__h h3,.ml-page .pt-fac h3,.ml-page .pt-case__ph h3,.ml-page .pt-ins h3,.ml-page .pt-rel h3,.ml-page .pt-acc__t,.ml-page .pt-band .klw-gband__t b{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.005em}
/* section heads: the mock-ups' serif H2 at Nigeria's size and spacing, no eyebrow, no line */
.ml-page .pt-head{max-width:none;margin:0 0 22px;padding:0;text-align:left}
.ml-page .pt-head h2{margin:0;font-size:clamp(28px,2.9cqw,40px);line-height:1.12;color:#032949}
.ml-page .pt-head h2::after,.ml-page .pt-head h2::before{display:none}
.ml-page .pt-head .klw-lead{margin:10px 0 0;max-width:820px;font-size:17px;line-height:1.6;color:#37405b}
/* bare coloured icons (the mock-ups'), cards with Nigeria's radius and shadow and the mock-ups' thin warm border */
.ml-page .pt-ic{display:inline-grid;place-items:center;flex:none;color:var(--c)}
.ml-page .pt-ic svg{display:block}
.ml-page .klw-card{border:1px solid #e6e0d6;border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(3,41,73,.45);transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1),border-color .35s}
.ml-page .klw-card:hover{transform:none;box-shadow:0 14px 30px -24px rgba(3,41,73,.45)}
.ml-page .pt-caps li:hover,.ml-page .pt-prob:hover,.ml-page .pt-fc:hover,.ml-page .pt-cc:hover,.ml-page .pt-ccard:hover,.ml-page .pt-jy:hover,.ml-page .pt-skill:hover,.ml-page .pt-app:hover,.ml-page .pt-lcards li:hover,.ml-page .pt-dsteps>li:hover,.ml-page .pt-fac:hover,.ml-page .pt-rv:hover,.ml-page .pt-case:hover,.ml-page .pt-ins:hover,.ml-page .pt-rel:hover{transform:translateY(-3px);box-shadow:0 20px 34px -20px color-mix(in srgb,var(--c,#032949) 50%,transparent)}
/* solid tag pills, pale level chips (the mock-ups' legend: Foundation blue · Intermediate olive · Advanced peach) */
.ml-page .pt-tag{display:inline-block;justify-self:start;align-self:start;padding:4px 10px;border-radius:6px;background:color-mix(in srgb,var(--c) 82%,#000);color:#fff;font-size:12.5px!important;font-weight:700;line-height:1.35;letter-spacing:.01em}
.ml-page .pt-tag--up{font-size:12px!important;text-transform:uppercase;letter-spacing:.06em}
.ml-page .pt-lv{display:inline-block;padding:3px 12px;border-radius:99px;font-size:12.5px;font-weight:700;line-height:1.5;white-space:nowrap}
.ml-page .pt-lv--f{background:#d3e6f6;color:#0d4f86}
.ml-page .pt-lv--i{background:#e4e8c6;color:#4c5a14}
.ml-page .pt-lv--a{background:#f6dccd;color:#97391a}
/* buttons: Nigeria's shape, the mock-ups' coral and white outline; no arrows in the hero and CTA (U32) */
.ml-page .pt-btns{display:flex;flex-wrap:wrap;gap:14px;margin-top:24px}
.ml-page .pt-btn{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 26px;border-radius:12px;font-size:16px;font-weight:800;line-height:1;white-space:nowrap;text-decoration:none;transition:background .2s,color .2s,border-color .2s,transform .2s}
.ml-page .pt-btn--fill{background:#c4542c;color:#fff!important;box-shadow:0 14px 28px -14px rgba(196,84,44,.9)}
.ml-page .pt-btn--fill:hover{background:#a8431f;transform:translateY(-1px)}
.ml-page .pt-btn--light{border:2px solid rgba(255,255,255,.9);background:transparent;color:#fff!important}
.ml-page .pt-btn--light:hover{background:#fff;color:#032949!important}
.ml-page .pt-go{display:inline-flex;align-items:center;gap:6px;font-size:14.5px;font-weight:700;line-height:1.35;color:#1660a8!important;text-decoration:none}
.ml-page .pt-go svg{flex:none;transition:transform .2s}
.ml-page a:hover .pt-go svg,.ml-page .pt-go:hover svg{transform:translateX(3px)}
/* card bands: cream, a bare gold icon, the serif title, the coral button, the tile corner */
.ml-page .pt-band{margin-top:22px;padding:0;border:0;border-radius:18px;background:none;box-shadow:none}
.ml-page .pt-band .klw-gband__in{position:relative;overflow:hidden;display:flex;flex-wrap:wrap;align-items:center;gap:16px 26px;padding:22px 150px 22px 28px;border:1px solid #efe4d3;border-radius:18px;background:linear-gradient(100deg,#f5ecdd 0,#f9f3ea 60%,#fbf7f1 100%);box-shadow:0 16px 32px -28px rgba(3,41,73,.45);-webkit-backdrop-filter:none;backdrop-filter:none}
.ml-page .pt-band .klw-gband__ic{position:relative;z-index:1;width:auto;height:auto;border:0;border-radius:0;background:none;box-shadow:none;color:#c08c1c}
.ml-page .pt-band .klw-gband__t{position:relative;z-index:1;flex:1 1 320px;font-size:15.5px;line-height:1.55;color:#37405b}
.ml-page .pt-band .klw-gband__t b{display:block;margin-bottom:2px;font-size:clamp(20px,1.8cqw,24px);line-height:1.25;color:#032949}
.ml-page .klw-gband__btn{position:relative;z-index:1;display:inline-flex;align-items:center;justify-content:center;gap:10px;height:52px;padding:0 26px;border-radius:12px;background:#c4542c;color:#fff!important;font-size:16px;font-weight:800;white-space:nowrap;text-decoration:none;box-shadow:0 12px 24px -12px rgba(196,84,44,.9);transition:background .2s,transform .2s}
.ml-page .klw-gband__btn:hover{background:#a8431f;transform:translateY(-1px)}
.ml-page .pt-band--ph .klw-gband__in{padding-right:calc(34% + 30px)}
.ml-page .pt-band__ph{position:absolute;top:0;right:0;bottom:0;width:36%;-webkit-mask-image:linear-gradient(90deg,__MASK__);mask-image:linear-gradient(90deg,__MASK__)}
.ml-page .pt-band__ph picture,.ml-page .pt-band__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
@container klw (max-width:900px){.ml-page .pt-band__ph{display:none}.ml-page .pt-band--ph .klw-gband__in{padding-right:150px}}
@container klw (max-width:640px){.ml-page .pt-band .klw-gband__in,.ml-page .pt-band--ph .klw-gband__in{padding:20px 18px}.ml-page .klw-gband__btn{width:100%;height:auto;min-height:52px;padding:12px 18px;white-space:normal;text-align:center}}
/* three-column card grids */
.ml-page .pt-g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
@container klw (max-width:1000px){.ml-page .pt-g3{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .pt-g3{grid-template-columns:minmax(0,1fr)}}

/* §1 hero: dark navy, copy left, the photo right fading in over a smooth S-curve (U27), the azulejo hanging from the top */
.ml-page .pt-hero{position:relative;overflow:hidden;padding:24px 0;background:radial-gradient(80% 120% at 0% 0%,#0b3459 0,rgba(11,52,89,0) 60%),#002444}
.ml-page .pt-hero__ph{position:absolute;top:0;right:0;bottom:0;width:50cqw;-webkit-mask-image:linear-gradient(90deg,__MASK__);mask-image:linear-gradient(90deg,__MASK__)}
.ml-page .pt-hero__ph picture,.ml-page .pt-hero__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .pt-hero__in{position:relative;z-index:2}
.ml-page .pt-hero__copy{max-width:min(600px,44cqw);padding-top:16px}
.ml-page .pt-hero h1{width:max-content;max-width:100%;margin:0;font-size:clamp(36px,4cqw,56px);line-height:1.06;color:#fff}
.ml-page .pt-hero h1 .ml-l{display:block;color:inherit}
.ml-page .pt-hero__sub{margin:14px 0 0;font-size:clamp(18px,1.6cqw,22px);font-weight:800;line-height:1.3;color:#f2b94b}
.ml-page .pt-hero__p{margin:12px 0 0;font-size:17px;line-height:1.6;color:#dfe6ef}
.ml-page .pt-htiles{display:grid;grid-template-columns:repeat(4,auto);justify-content:start;max-width:58cqw;margin:28px 0 0;padding:0;list-style:none}
.ml-page .pt-htiles li{display:flex;align-items:center;gap:12px;padding:4px 20px;border-left:1px solid rgba(255,255,255,.28);color:#fff}
.ml-page .pt-htiles li:first-child{padding-left:0;border-left:0}
.ml-page .pt-htiles svg{flex:none;color:#fff}
.ml-page .pt-htiles b{display:block;font-size:17px;font-weight:800;line-height:1.25;color:#fff;white-space:nowrap}
.ml-page .pt-htiles small{display:block;font-size:13.5px;line-height:1.35;color:#cfd9e6;white-space:nowrap}
@container klw (max-width:1300px){.ml-page .pt-htiles{grid-template-columns:repeat(2,auto);row-gap:14px}.ml-page .pt-htiles li:nth-child(3){padding-left:0;border-left:0}}
@container klw (max-width:1000px){.ml-page .pt-hero__copy{max-width:56cqw}.ml-page .pt-hero__ph{width:46cqw}}
@container klw (max-width:767px){.ml-page .pt-hero__ph{display:none}.ml-page .pt-hero__copy{max-width:none}.ml-page .pt-btns .pt-btn{width:100%}}
@container klw (max-width:480px){.ml-page .pt-htiles{grid-template-columns:minmax(0,1fr)}.ml-page .pt-htiles li{padding-left:0;border-left:0}}

/* §2 what is: copy left, 4 square capability cards right; the 6 facts as a 3 × 2 strip; the course-count link */
.ml-page .pt-what{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center}
.ml-page .pt-what__txt .pt-head{margin-bottom:14px}
.ml-page .pt-what__txt p{margin:0 0 12px;font-size:16px;line-height:1.65;color:#37405b}
.ml-page .pt-what__txt p:last-child{margin-bottom:0}
.ml-page .pt-what__txt .pt-what__p1{font-size:18px;line-height:1.55;color:#032949}
.ml-page .pt-caps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:0;padding:0;list-style:none}
.ml-page .pt-caps li{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;aspect-ratio:1/1;padding:14px 8px;text-align:center;background:linear-gradient(180deg,#fff 0,#fbf5ec 100%)}
.ml-page .pt-caps h3{margin:0;font-size:clamp(17px,1.5cqw,21px);line-height:1.15}
.ml-page .pt-caps h3 span{display:block}
.ml-page .pt-facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin:24px 0 0;padding:4px 0;list-style:none}
.ml-page .pt-facts li{display:flex;gap:16px;align-items:flex-start;padding:16px 22px}
.ml-page .pt-facts li:nth-child(3n+2),.ml-page .pt-facts li:nth-child(3n+3){border-left:1px solid #ebe5dc}
.ml-page .pt-facts li:nth-child(n+4){border-top:1px solid #ebe5dc}
.ml-page .pt-facts b{display:block;margin-bottom:3px;font-size:16px;font-weight:800;line-height:1.3;color:#032949;white-space:nowrap}
.ml-page .pt-facts span{font-size:14.5px;line-height:1.5;color:#535c73}
.ml-page .pt-avail{margin:18px 0 0}
.ml-page .pt-avail a{display:inline-flex;align-items:center;gap:12px;font-size:16px;font-weight:700;line-height:1.4;color:#1660a8!important;text-decoration:none}
.ml-page .pt-avail a>svg:first-child{flex:none;color:#032949}
.ml-page .pt-avail a:hover span{text-decoration:underline}
@container klw (max-width:1100px){.ml-page .pt-what{grid-template-columns:minmax(0,1fr)}.ml-page .pt-caps li{aspect-ratio:auto;padding:22px 10px}}
@container klw (max-width:900px){.ml-page .pt-facts{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .pt-facts li{border:0!important}.ml-page .pt-facts li:nth-child(even){border-left:1px solid #ebe5dc!important}.ml-page .pt-facts li:nth-child(n+3){border-top:1px solid #ebe5dc!important}}
@container klw (max-width:560px){.ml-page .pt-caps{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .pt-facts{grid-template-columns:minmax(0,1fr)}.ml-page .pt-facts li{border-left:0!important;padding:14px 16px}.ml-page .pt-facts li:nth-child(n+2){border-top:1px solid #ebe5dc!important}.ml-page .pt-facts b{white-space:normal}}

/* §3 problems: bare icon left; tag · problem · line · course share rows across a row (U14) */
.ml-page .pt-probs{row-gap:0}
.ml-page .pt-prob{display:grid;grid-template-columns:auto minmax(0,1fr);grid-row:span 4;grid-template-rows:subgrid;column-gap:16px;row-gap:0;margin-bottom:16px;padding:20px 22px 18px}
.ml-page .pt-prob>.pt-ic{grid-column:1;grid-row:1/span 4;align-self:start;margin-top:2px}
.ml-page .pt-prob>:not(.pt-ic){grid-column:2}
.ml-page .pt-prob h3{margin:12px 0 0;font-size:18px;font-weight:800;line-height:1.3}
.ml-page .pt-prob p{margin:8px 0 0;font-size:14.5px;line-height:1.5;color:#535c73}
.ml-page .pt-prob__go{margin-top:12px;align-self:end}
@container klw (max-width:420px){.ml-page .pt-prob{grid-row:auto;grid-template-rows:none;grid-template-columns:minmax(0,1fr)}.ml-page .pt-prob>.pt-ic{grid-row:auto;margin-bottom:10px}.ml-page .pt-prob>:not(.pt-ic){grid-column:1}}

/* §4 featured: icon left; tag · course · line, then audience | level under a rule, then View course; rows shared (U14) */
.ml-page .pt-fcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:16px;row-gap:0;margin:0;padding:0;list-style:none}
.ml-page .pt-fcs>li{display:grid;grid-row:span 5;grid-template-rows:subgrid;margin-bottom:16px}
.ml-page .pt-fc{display:grid;grid-row:1/-1;grid-template-rows:subgrid;grid-template-columns:auto minmax(0,1fr);column-gap:16px;row-gap:0;padding:20px 22px 18px;color:inherit!important;text-decoration:none}
.ml-page .pt-fc>.pt-ic{grid-column:1;grid-row:1/span 3;align-self:start;margin-top:4px}
.ml-page .pt-fc>.pt-tag,.ml-page .pt-fc__t,.ml-page .pt-fc__l{grid-column:2}
.ml-page .pt-fc__t{display:block;margin-top:10px;font-size:19px;font-weight:800;line-height:1.25;color:#032949}
.ml-page .pt-fc__l{display:block;margin-top:6px;font-size:14.5px;line-height:1.5;color:#535c73}
.ml-page .pt-fc__m{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);margin-top:16px;padding-top:14px;border-top:1px solid #ebe5dc;font-size:13.5px;line-height:1.35;color:#37405b}
.ml-page .pt-fc__m>span{display:flex;align-items:center;gap:8px}
.ml-page .pt-fc__m>span+span{padding-left:14px;border-left:1px solid #ebe5dc}
.ml-page .pt-fc__m svg{flex:none;color:var(--c)}
.ml-page .pt-fc__go{grid-column:1/-1;align-self:end;margin-top:14px;font-size:15.5px;font-weight:800}
@container klw (max-width:1000px){.ml-page .pt-fcs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .pt-fcs{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:420px){.ml-page .pt-fcs>li,.ml-page .pt-fc{grid-row:auto;grid-template-rows:none}.ml-page .pt-fc{grid-template-columns:minmax(0,1fr)}.ml-page .pt-fc>.pt-ic{grid-row:auto;margin-bottom:8px}.ml-page .pt-fc>.pt-tag,.ml-page .pt-fc__t,.ml-page .pt-fc__l{grid-column:1}}

/* §5 the catalogue accordion: the open bar navy, closed bars white; course cards 4-up inside (Nigeria's accordion mechanics) */
.ml-page .pt-acc{display:grid;gap:10px}
.ml-page .pt-acc__it{border:1px solid #e6e0d6;border-radius:14px;background:#fff;box-shadow:0 10px 26px -22px rgba(3,41,73,.45);overflow:hidden;transition:border-color .2s,box-shadow .2s}
.ml-page .pt-acc__it.is-open{border-color:#0b4a7f;box-shadow:0 18px 36px -26px rgba(3,41,73,.6)}
.ml-page .pt-acc__hh{margin:0;font-size:inherit;line-height:inherit}
.ml-page .pt-acc__hh::after{display:none}
.ml-page .pt-acc__h{display:grid;grid-template-columns:auto auto auto minmax(0,1fr);align-items:center;gap:18px;width:100%;margin:0;padding:12px 20px;border:0;border-radius:0;background:#fff;color:#032949;font:inherit;text-align:left;cursor:pointer;box-shadow:none;text-transform:none;letter-spacing:normal}
.ml-page .pt-acc__h:hover,.ml-page .pt-acc__h:focus{background:#fbf6ef;color:#032949}
.ml-page .pt-acc__it.is-open .pt-acc__h{background:linear-gradient(90deg,#032949 0,#0b4a7f 100%);color:#fff}
.ml-page .pt-acc__ic{display:grid;place-items:center;color:var(--c)}
.ml-page .pt-acc__it.is-open .pt-acc__ic{color:#fff}
.ml-page .pt-acc__t{font-size:20px;line-height:1.25}
.ml-page .pt-acc__n{padding:4px 14px;border-radius:99px;background:#efe8dc;color:#032949;font-size:14px;font-weight:700;white-space:nowrap}
.ml-page .pt-acc__it.is-open .pt-acc__n{background:rgba(255,255,255,.16);color:#fff}
.ml-page .pt-acc__chev{justify-self:end;display:grid;place-items:center;width:34px;height:34px;transition:transform .25s}
.ml-page .pt-acc__it.is-open .pt-acc__chev{transform:rotate(180deg)}
.ml-page .pt-acc__p{padding:14px 20px 6px;background:#fff}
.ml-page .pt-acc__line{margin:0 0 12px;font-size:14.5px;line-height:1.5;color:#535c73}
.ml-page .pt-acc__g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 12px;margin:0;padding:0;list-style:none}
.ml-page .pt-acc__g>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;margin-bottom:12px}
.ml-page .pt-cc{display:grid;grid-row:1/-1;grid-template-rows:subgrid;row-gap:0;padding:14px 16px;color:inherit!important;text-decoration:none;box-shadow:none}
.ml-page .pt-cc b{font-size:15.5px;font-weight:800;line-height:1.3;color:#0b3d6b}
.ml-page .pt-cc small{display:-webkit-box;margin-top:6px;font-size:13.5px;line-height:1.45;color:#535c73;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .pt-cc em{display:inline-flex;align-items:center;gap:6px;align-self:end;margin-top:10px;font-style:normal;font-size:14px;font-weight:700;color:#1660a8}
@container klw (max-width:1100px){.ml-page .pt-acc__g{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:860px){.ml-page .pt-acc__g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:560px){.ml-page .pt-acc__g{grid-template-columns:minmax(0,1fr)}.ml-page .pt-acc__h{grid-template-columns:auto minmax(0,1fr) auto;gap:6px 12px;padding:12px 14px}.ml-page .pt-acc__ic{grid-row:1/3}.ml-page .pt-acc__n{grid-column:2;grid-row:2;justify-self:start}.ml-page .pt-acc__chev{grid-column:3;grid-row:1/3}.ml-page .pt-acc__t{font-size:18px}.ml-page .pt-acc__p{padding:12px 12px 4px}}

/* §6 pathways: three tinted columns, rows shared (U14); numbered course rows with level chips; the legend bar */
.ml-page .pt-paths{row-gap:0}
.ml-page .pt-path{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:22px 20px 18px;border-color:color-mix(in srgb,var(--c) 22%,#fff)}
.ml-page .pt-path--f{background:linear-gradient(180deg,#e3eef8 0,#f3f8fc 100%)}
.ml-page .pt-path--i{background:linear-gradient(180deg,#edf0da 0,#f7f8ee 100%)}
.ml-page .pt-path--a{background:linear-gradient(180deg,#fae5d8 0,#fdf3ec 100%)}
.ml-page .pt-path__top{display:flex;align-items:center;gap:14px}
.ml-page .pt-path h3{margin:0;font-size:clamp(19px,1.7cqw,22px);line-height:1.2;color:color-mix(in srgb,var(--c) 70%,#032949)}
.ml-page .pt-path__d{margin:10px 0 0;font-size:14.5px;line-height:1.5;color:#37405b}
.ml-page .pt-path__lv{margin:14px 0 0;text-align:center}
.ml-page .pt-path__lv .pt-lv{padding:6px 22px;font-size:14px}
.ml-page .pt-path ol{display:grid;gap:8px;margin:14px 0 0;padding:0;list-style:none}
.ml-page .pt-path ol li{margin:0;padding:0}
.ml-page .pt-path ol li::before{display:none}
.ml-page .pt-path ol a{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:12px;min-height:54px;padding:8px 12px;border:1px solid rgba(3,41,73,.07);border-radius:12px;background:#fff;color:#032949!important;font-size:14.5px;font-weight:600;line-height:1.3;text-decoration:none;transition:transform .2s,box-shadow .2s}
.ml-page .pt-path ol a:hover{transform:translateX(3px);box-shadow:0 8px 18px -12px rgba(3,41,73,.4)}
.ml-page .pt-num{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:color-mix(in srgb,var(--c) 85%,#000);color:#fff;font-size:13.5px;font-weight:800}
.ml-page .pt-legend{display:flex;flex-wrap:wrap;align-items:center;gap:10px 28px;margin:0;padding:14px 20px;border-color:#efe4d3;background:#f8f2e8}
.ml-page .pt-legend>b{font-size:15px;color:#032949;white-space:nowrap}
.ml-page .pt-legend>span{display:flex;align-items:center;gap:8px;font-size:14px;line-height:1.4;color:#37405b}
.ml-page .pt-legend strong{color:#032949}
.ml-page .pt-dot{display:inline-block;flex:none;width:14px;height:14px;border-radius:50%}
.ml-page .pt-dot--f{background:#1870bc}
.ml-page .pt-dot--i{background:#687c2c}
.ml-page .pt-dot--a{background:#c4542c}
@container klw (max-width:640px){.ml-page .pt-path{grid-row:auto;grid-template-rows:none}}

/* §7 compare: a real table, the navy head row; phones: four stacked cards */
.ml-page .pt-cmp{overflow:hidden;padding:0}
.ml-page .pt-cmp table{width:100%;min-width:0;margin:0;border:0;border-collapse:collapse;table-layout:fixed;background:#fff}
.ml-page .pt-cmp thead th{padding:16px;border:0;background:#0b3459;color:#fff;font-size:16px;font-weight:800;line-height:1.25;text-align:left;vertical-align:middle}
.ml-page .pt-cmp thead th:first-child{width:170px;background:#032949}
.ml-page .pt-cmp thead a{display:flex;align-items:center;gap:12px;color:#fff!important;text-decoration:none}
.ml-page .pt-cmp thead a:hover span{text-decoration:underline}
.ml-page .pt-cmp thead svg{flex:none;color:#fff}
.ml-page .pt-cmp tbody th{padding:16px 18px;border:0;border-top:1px solid #ebe5dc;background:#fbf8f3;font-size:15.5px;font-weight:800;color:#032949;text-align:left;vertical-align:middle}
.ml-page .pt-cmp td{padding:16px 18px;border:0;border-top:1px solid #ebe5dc;border-left:1px solid #ebe5dc;font-size:14.5px;line-height:1.5;color:#37405b;vertical-align:middle;background:#fff}
.ml-page .pt-cmp tbody tr:first-child td{text-align:center}
.ml-page .pt-ccards{display:none;margin:0;padding:0;list-style:none}
.ml-page .pt-ccard{display:block;overflow:hidden;padding:0;color:inherit!important;text-decoration:none}
.ml-page .pt-ccard__h{display:flex;align-items:center;gap:12px;padding:14px 16px;background:#0b3459;color:#fff}
.ml-page .pt-ccard__h b{font-size:16.5px;line-height:1.3;color:#fff}
.ml-page .pt-ccard__b{display:grid;gap:10px;padding:14px 16px 16px;font-size:14.5px;line-height:1.5;color:#37405b}
.ml-page .pt-ccard__b small{display:block;margin-bottom:2px;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#535c73}
@container klw (max-width:1000px){.ml-page .pt-cmp thead th{padding:12px 10px;font-size:14px}.ml-page .pt-cmp thead th:first-child{width:120px}.ml-page .pt-cmp thead a{gap:8px}.ml-page .pt-cmp tbody th,.ml-page .pt-cmp td{padding:12px 10px;font-size:13.5px}}
@container klw (max-width:767px){.ml-page .pt-cmp{display:none}.ml-page .pt-ccards{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}}

/* §8 journey: the steps down a coloured line through numbered circles (U26), the outcomes card beside them */
.ml-page .pt-journey{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:24px;align-items:stretch}
.ml-page .pt-jys{position:relative;display:grid;gap:12px;margin:0;padding:0 0 0 62px;list-style:none}
.ml-page .pt-jys::before{content:"";position:absolute;left:21px;top:30px;bottom:30px;width:4px;border-radius:2px;background:linear-gradient(180deg,#1870bc,#008880,#687c2c,#c08c1c,#c4542c)}
.ml-page .pt-jy{position:relative;display:grid;grid-template-columns:40px 130px minmax(0,1fr);align-items:center;gap:18px;margin:0;padding:14px 20px}
.ml-page .pt-jy::before{display:none}
.ml-page .pt-jy__n{position:absolute;left:-62px;top:50%;display:grid;place-items:center;width:46px;height:46px;transform:translateY(-50%);border:4px solid #fbf8f5;border-radius:50%;background:var(--c);color:#fff;font-size:18px;font-weight:800;line-height:1;box-shadow:0 6px 14px -6px rgba(3,41,73,.5)}
.ml-page .pt-jy h3{margin:0;font-size:20px;line-height:1.2;color:color-mix(in srgb,var(--c) 65%,#032949)}
.ml-page .pt-jy p{margin:0;font-size:14.5px;line-height:1.5;color:#535c73}
.ml-page .pt-outc{display:flex;flex-direction:column;padding:22px 24px;border-color:#efe4d3;background:linear-gradient(180deg,#f6efe3 0,#fbf8f3 100%)}
.ml-page .pt-outc h3{display:flex;align-items:center;gap:12px;margin:0;font-size:24px;line-height:1.2}
.ml-page .pt-outc__p{margin:4px 0 10px 42px;font-size:14px;color:#535c73}
.ml-page .pt-outc ul{flex:1 1 auto;display:flex;flex-direction:column;justify-content:space-between;margin:0;padding:0;list-style:none}
.ml-page .pt-outc li{display:flex;align-items:center;gap:12px;margin:0;padding:9px 0;border-bottom:1px solid #ebe1d1;font-size:15.5px;line-height:1.4;color:#032949}
.ml-page .pt-outc li::before{display:none}
.ml-page .pt-outc li:last-child{border-bottom:0}
.ml-page .pt-outc li svg{flex:none;color:#008880}
@container klw (max-width:1100px){.ml-page .pt-journey{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:640px){.ml-page .pt-jys{padding-left:52px}.ml-page .pt-jys::before{left:17px}.ml-page .pt-jy{grid-template-columns:34px minmax(0,1fr);gap:4px 14px;padding:14px 16px}.ml-page .pt-jy .pt-ic{grid-row:1/3}.ml-page .pt-jy p{grid-column:2}.ml-page .pt-jy__n{left:-52px;width:38px;height:38px;font-size:16px}.ml-page .pt-jy h3{font-size:18px}}

/* §9 skills: six tall cards in a row (icon · title · line · level chip), rows shared (U14) */
.ml-page .pt-skills{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:0 14px;margin:0;padding:0;list-style:none}
.ml-page .pt-skill{display:grid;grid-row:span 4;grid-template-rows:subgrid;justify-items:center;row-gap:0;margin-bottom:14px;padding:22px 14px 18px;text-align:center}
.ml-page .pt-skill h3{margin:14px 0 0;font-size:19px;line-height:1.2}
.ml-page .pt-skill p{margin:8px 0 0;font-size:14px;line-height:1.5;color:#535c73}
.ml-page .pt-skill .pt-lv{align-self:end;margin-top:14px}
@container klw (max-width:1150px){.ml-page .pt-skills{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .pt-skills{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:420px){.ml-page .pt-skills{grid-template-columns:minmax(0,1fr)}}

/* §10 applications: icon + serif title, four navy ticks */
.ml-page .pt-apps{row-gap:0}
.ml-page .pt-app{display:grid;grid-row:span 5;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:20px 22px 18px}
.ml-page .pt-app__h{display:flex;align-items:center;gap:14px;margin-bottom:12px}
.ml-page .pt-app__h h3{margin:0;font-size:21px;line-height:1.2}
.ml-page .pt-app ul{display:contents}
.ml-page .pt-app li{display:flex;gap:10px;align-items:flex-start;margin:0;padding:9px 0 0;font-size:14.5px;line-height:1.45;color:#37405b}
.ml-page .pt-app li::before{display:none}
.ml-page .pt-app li svg{flex:none;margin-top:1px;color:#032949}

/* §11 Portugal context: the photo from the page's left edge, 4 cards + 2 solid fact tiles + the towns on the right */
.ml-page .pt-local{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:24px;align-items:stretch;padding-right:max(24px,calc((100cqw - 1240px)/2 + 24px))}
.ml-page .pt-local__ph{position:relative;min-height:320px;overflow:hidden;border-radius:0 20px 20px 0;box-shadow:0 20px 40px -28px rgba(3,41,73,.6)}
.ml-page .pt-local__ph picture,.ml-page .pt-local__ph img{position:absolute;inset:0;display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .pt-local__r{display:flex;flex-direction:column;gap:14px}
.ml-page .pt-lcards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}
.ml-page .pt-lcards li{display:flex;flex-direction:column;align-items:center;padding:18px 12px;text-align:center}
.ml-page .pt-lcards h3{margin:10px 0 0;font-size:16px;font-weight:800;line-height:1.25}
.ml-page .pt-lcards p{margin:6px 0 0;font-size:13.5px;line-height:1.45;color:#535c73}
.ml-page .pt-lcards{row-gap:0}
.ml-page .pt-lcards li{display:grid;grid-row:span 3;grid-template-rows:subgrid;justify-items:center;align-items:start;align-content:start;row-gap:0;margin-bottom:12px}
.ml-page .pt-local__r{gap:2px}
.ml-page .pt-ltiles{margin-bottom:12px}
.ml-page .pt-ltiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:0;padding:0;list-style:none}
.ml-page .pt-ltiles li{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:14px 18px;border-radius:14px;background:color-mix(in srgb,var(--c) 92%,#000);color:#fff;text-align:center;box-shadow:0 14px 28px -18px color-mix(in srgb,var(--c) 70%,transparent)}
.ml-page .pt-ltiles b{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-size:40px;font-weight:800;line-height:1;color:#fff}
.ml-page .pt-ltiles span{margin-top:4px;font-size:16px;font-weight:600;line-height:1.3;color:#fff}
.ml-page .pt-places{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;padding:12px 16px;border:1px solid #e6e0d6;border-radius:14px;background:#fff}
.ml-page .pt-places>b{font-size:14.5px;color:#032949;white-space:nowrap}
.ml-page .pt-places ul{display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0;list-style:none}
.ml-page .pt-places li{margin:0;padding:4px 11px;border-radius:99px;background:#f3ede3;font-size:13px;font-weight:600;line-height:1.4;color:#032949;white-space:nowrap}
.ml-page .pt-places li::before{display:none}
.ml-page .pt-places .pt-places__more{background:#fbe6dc;color:#a8431f}
@container klw (max-width:1300px){.ml-page .pt-lcards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:1000px){.ml-page .pt-local{grid-template-columns:minmax(0,1fr);padding:0 24px}.ml-page .pt-local__ph{aspect-ratio:16/9;min-height:0;border-radius:20px}}
@container klw (max-width:767px){.ml-page .pt-local__ph{display:none}.ml-page .pt-local{padding:0 16px}}
@container klw (max-width:480px){.ml-page .pt-lcards,.ml-page .pt-ltiles{grid-template-columns:minmax(0,1fr)}}

/* §12 delivery: five step cards, arrows in the gaps on their own (U26); what you can expect under them */
.ml-page .pt-dsteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));column-gap:34px;row-gap:0;margin:0 0 20px;padding:0;list-style:none}
.ml-page .pt-dsteps>li{position:relative;display:grid;grid-row:span 3;grid-template-rows:subgrid;justify-items:center;row-gap:0;margin:0;padding:20px 16px 18px;text-align:center}
.ml-page .pt-dsteps>li::before{display:none}
.ml-page .pt-dsteps h3{margin:12px 0 0;font-size:19px;line-height:1.2}
.ml-page .pt-dsteps p{margin:8px 0 0;font-size:14px;line-height:1.5;color:#535c73}
.ml-page .pt-dsteps__arr{position:absolute;top:50%;right:-27px;display:grid;place-items:center;width:20px;transform:translateY(-50%);color:#032949}
.ml-page .pt-expect{padding:20px 24px}
.ml-page .pt-expect h3{display:flex;align-items:center;gap:12px;margin:0 0 12px;font-size:22px;line-height:1.2}
.ml-page .pt-expect ul{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:10px 24px;margin:0;padding:0;list-style:none}
.ml-page .pt-expect li{display:flex;gap:10px;align-items:flex-start;margin:0;font-size:15px;line-height:1.45;color:#032949}
.ml-page .pt-expect li::before{display:none}
.ml-page .pt-expect li svg{flex:none;margin-top:1px;color:#008880}
@container klw (max-width:1100px){.ml-page .pt-dsteps{grid-template-columns:minmax(0,1fr);row-gap:30px}.ml-page .pt-dsteps>li{grid-row:auto;grid-template-rows:none;grid-template-columns:40px 170px minmax(0,1fr);align-items:center;justify-items:start;column-gap:18px;padding:14px 20px;text-align:left}.ml-page .pt-dsteps h3,.ml-page .pt-dsteps p{margin:0}.ml-page .pt-dsteps__arr{top:auto;right:auto;bottom:-27px;left:50%;transform:translateX(-50%) rotate(90deg)}}
@container klw (max-width:560px){.ml-page .pt-dsteps>li{grid-template-columns:36px minmax(0,1fr);row-gap:4px}.ml-page .pt-dsteps>li .pt-ic{grid-row:1/3}.ml-page .pt-dsteps p{grid-column:2}}

/* §13 formats: the table with the navy head row, pale delivery chips, a tick per benefit; phones: stacked rows */
.ml-page .pt-fmtt{overflow:hidden;margin:0;border:1px solid #e6e0d6;border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(3,41,73,.45)}
.ml-page .pt-fmtt table{width:100%;min-width:0;margin:0;border:0;border-collapse:collapse;table-layout:auto}
.ml-page .pt-fmtt thead th{padding:14px 16px;border:0;background:#0b3459;color:#fff;font-size:15.5px;font-weight:800;text-align:left;white-space:nowrap}
.ml-page .pt-fmtt thead th span{display:flex;align-items:center;gap:10px;color:#fff}
.ml-page .pt-fmtt thead svg{flex:none;color:#fff}
.ml-page .pt-fmtt tbody th,.ml-page .pt-fmtt td{padding:12px 16px;border:0;border-top:1px solid #ebe5dc;background:#fff;font-size:14.5px;line-height:1.45;color:#37405b;text-align:left;vertical-align:middle}
.ml-page .pt-fmtt tbody tr:nth-child(even) th,.ml-page .pt-fmtt tbody tr:nth-child(even) td{background:#fcfaf6}
.ml-page .pt-fmt{display:flex;align-items:center;gap:12px;font-size:16px;font-weight:800;color:#032949;white-space:nowrap}
/* column widths (first build: the benefits column was squeezed by the long Best-for lines) */
.ml-page .pt-fmtt thead th:nth-child(1){width:18%}.ml-page .pt-fmtt thead th:nth-child(2){width:13%}.ml-page .pt-fmtt thead th:nth-child(3){width:22%}.ml-page .pt-fmtt thead th:nth-child(4){width:20%}.ml-page .pt-fmtt thead th:nth-child(5){width:27%}
.ml-page .pt-fmtt td[data-l=Duration]{white-space:nowrap}
.ml-page .pt-fmtt td small{display:block;font-size:13px;color:#535c73}
.ml-page .pt-chip{display:inline-block;margin:2px 6px 2px 0;padding:4px 12px;border-radius:99px;font-size:13px;font-weight:700;line-height:1.4;white-space:nowrap}
.ml-page .pt-chip--o{background:#e4e8c6;color:#4c5a14}
.ml-page .pt-chip--v{background:#d3e6f6;color:#0d4f86}
.ml-page .pt-chip--b{background:#f6dccd;color:#97391a}
.ml-page .pt-fmtt td ul{display:grid;gap:4px;margin:0;padding:0;list-style:none}
.ml-page .pt-fmtt td li{display:flex;gap:8px;align-items:flex-start;margin:0;font-size:14px}
.ml-page .pt-fmtt td li::before{display:none}
.ml-page .pt-fmtt td li svg{flex:none;margin-top:2px;color:#008880}
@container klw (max-width:1100px){.ml-page .pt-fmtt thead th,.ml-page .pt-fmt{white-space:normal}.ml-page .pt-fmtt thead th,.ml-page .pt-fmtt tbody th,.ml-page .pt-fmtt td{padding:10px 10px}}
/* 768–900: five columns are too tight (the report's 768 has no scrollbar, so the phone stack did not apply): stack up to 900 */
@container klw (max-width:900px){.ml-page .pt-fmtt thead{display:none}.ml-page .pt-fmtt table,.ml-page .pt-fmtt tbody,.ml-page .pt-fmtt tr,.ml-page .pt-fmtt th,.ml-page .pt-fmtt td{display:block;width:100%}.ml-page .pt-fmtt tr{padding:6px 0;border-bottom:1px solid #ebe5dc}.ml-page .pt-fmtt tbody th,.ml-page .pt-fmtt td{padding:6px 16px!important;border:0!important}.ml-page .pt-fmtt td[data-l]::before{content:attr(data-l);display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#535c73}.ml-page .pt-fmtt td[data-l=Duration]{white-space:normal}}
@container klw (max-width:767px){.ml-page .pt-fmtt tbody tr{padding:6px 0}.ml-page .pt-fmtt tbody tr:nth-child(even) th,.ml-page .pt-fmtt tbody tr:nth-child(even) td{background:#fff}}

/* §14 standard vs customised: the pale blue and pale cream panels, then the five icon steps with the coral button and the tile */
.ml-page .pt-std{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.ml-page .pt-std__box{padding:22px 26px}
.ml-page .pt-std__box--s{border-color:#d6e5f2;background:linear-gradient(180deg,#e6f0f9 0,#f3f8fc 100%)}
.ml-page .pt-std__box--c{border-color:#ece3d1;background:linear-gradient(180deg,#f5efe2 0,#faf7f0 100%)}
.ml-page .pt-std__h{display:flex;align-items:center;gap:16px;margin-bottom:14px}
.ml-page .pt-std__h h3{margin:0;font-size:clamp(22px,2cqw,28px);line-height:1.2}
.ml-page .pt-std__box ul{display:grid;gap:10px;margin:0;padding:0;list-style:none}
.ml-page .pt-std__box li{display:flex;gap:12px;align-items:flex-start;margin:0;font-size:15.5px;line-height:1.45;color:#032949}
.ml-page .pt-std__box li::before{display:none}
.ml-page .pt-std__box li svg{flex:none;margin-top:1px;color:#008880}
.ml-page .pt-ways{position:relative;overflow:hidden;display:flex;align-items:center;gap:20px;margin-top:18px;padding:18px 150px 18px 20px}
.ml-page .pt-ways ul{flex:1 1 auto;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin:0;padding:0;list-style:none}
.ml-page .pt-ways li{display:flex;flex-direction:column;align-items:center;gap:10px;margin:0;padding:4px 8px;text-align:center}
.ml-page .pt-ways li::before{display:none}
.ml-page .pt-ways li+li{border-left:1px solid #ebe5dc}
.ml-page .pt-ways b{font-size:16.5px;font-weight:800;line-height:1.25;color:#032949}
.ml-page .pt-ways__btn{flex:none}
@container klw (max-width:1000px){.ml-page .pt-ways{flex-direction:column;align-items:stretch;padding:18px}.ml-page .pt-ways__btn{align-self:center}}
@container klw (max-width:767px){.ml-page .pt-std{grid-template-columns:minmax(0,1fr)}.ml-page .pt-std__box{padding:20px 18px}}
@container klw (max-width:560px){.ml-page .pt-ways ul{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:16px}.ml-page .pt-ways li:nth-child(4){border-left:0}}

/* §15 facilitators: icon left, serif title, line */
/* icon · title · line, the title and line rows shared across a row (U14: one title wraps at 768) */
.ml-page .pt-facs{row-gap:0}
.ml-page .pt-fac{display:grid;grid-template-columns:auto minmax(0,1fr);grid-row:span 2;grid-template-rows:subgrid;column-gap:16px;row-gap:0;margin-bottom:16px;padding:20px 22px}
.ml-page .pt-fac>div{display:contents}
.ml-page .pt-fac>.pt-ic{grid-column:1;grid-row:1/span 2;align-self:start}
.ml-page .pt-fac h3,.ml-page .pt-fac p{grid-column:2}
@container klw (max-width:640px){.ml-page .pt-fac{grid-row:auto;grid-template-rows:none}}
.ml-page .pt-fac h3{margin:0;font-size:19px;line-height:1.25}
.ml-page .pt-fac p{margin:6px 0 0;font-size:14.5px;line-height:1.5;color:#535c73}

/* §16 testimonials: a coloured quote mark, the quote, the logo beside the organisation */
.ml-page .pt-rvs{row-gap:0}
.ml-page .pt-rv{position:relative;display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:22px 24px 20px}
.ml-page .pt-rv__q{display:block;height:40px;font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-size:70px;font-weight:800;line-height:1;color:var(--c)}
.ml-page .pt-rv blockquote{margin:6px 0 0;padding:0;border:0;background:none;font-size:16.5px;font-style:italic;line-height:1.6;color:#032949;quotes:none}
.ml-page .pt-rv blockquote::before,.ml-page .pt-rv blockquote::after{display:none}
.ml-page .pt-rv__by{display:flex;align-self:start;align-items:center;gap:14px;margin:18px 0 0;padding-top:16px;border-top:1px solid #ebe5dc}
.ml-page .pt-rv__logo{flex:none;display:grid;place-items:center;width:76px;height:58px;overflow:hidden;border:1px solid #ebe5dc;border-radius:10px;background:#fff}
.ml-page .pt-rv__logo img{display:block;width:auto;height:auto;max-width:64px;max-height:48px;object-fit:contain}
.ml-page .pt-rv__by b{display:block;font-size:15px;line-height:1.35;color:#032949}
.ml-page .pt-rv__by small{display:block;margin-top:2px;font-size:13px;color:#535c73}
.ml-page .pt-more{margin:20px 0 0;text-align:center}
.ml-page .pt-more .pt-go{font-size:16.5px;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px}

/* §17 training in practice: a landscape photo head with the title over it (soft text-shadow, no overlay: U16), four labelled rows shared across the cards */
.ml-page .pt-cases{row-gap:0}
.ml-page .pt-case{display:grid;grid-row:span 5;grid-template-rows:subgrid;row-gap:0;overflow:hidden;margin-bottom:16px;padding:0}
.ml-page .pt-case__ph{position:relative;aspect-ratio:2/1;overflow:hidden;background:#0b3459}
.ml-page .pt-case__ph picture,.ml-page .pt-case__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .pt-case__tag{position:absolute;top:12px;left:12px;padding:5px 12px;border-radius:8px;background:#1870bc;color:#fff;font-size:13px;font-weight:700;line-height:1.3}
.ml-page .pt-case__ph h3{position:absolute;right:16px;bottom:12px;left:16px;margin:0;font-size:clamp(20px,1.8cqw,25px);line-height:1.15;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.65),0 0 24px rgba(0,0,0,.55)}
.ml-page .pt-case dl{display:contents}
.ml-page .pt-case dl>div{display:grid;grid-template-columns:130px minmax(0,1fr);gap:12px;align-items:start;margin:0 18px;padding:12px 0;border-bottom:1px solid #ebe5dc}
.ml-page .pt-case dl>div:last-child{border-bottom:0;padding-bottom:16px}
.ml-page .pt-case dt{display:flex;align-items:center;gap:10px;font-size:15px;font-weight:800;color:#032949}
.ml-page .pt-case dd{margin:0;font-size:13.5px;line-height:1.45;color:#37405b}
@container klw (max-width:1000px){.ml-page .pt-cases,.ml-page .pt-case{grid-row:auto;grid-template-rows:none}.ml-page .pt-cases{row-gap:16px}.ml-page .pt-case{display:block;margin-bottom:0}}
@container klw (max-width:767px){.ml-page .pt-case__ph{aspect-ratio:auto;padding:52px 16px 14px}.ml-page .pt-case__ph picture{display:none}.ml-page .pt-case__ph h3{position:static;text-shadow:none}}
@container klw (max-width:480px){.ml-page .pt-case dl>div{grid-template-columns:minmax(0,1fr);gap:4px}}

/* §18 insights: five cards in a row, rows shared (U14) */
.ml-page .pt-ins5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0 14px;margin:0;padding:0;list-style:none}
.ml-page .pt-ins{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;align-content:start;margin-bottom:14px;padding:20px 18px}
.ml-page .pt-ins h3{margin:14px 0 0;font-size:19px;line-height:1.2}
.ml-page .pt-ins p{margin:8px 0 0;font-size:14px;line-height:1.5;color:#535c73}
@container klw (max-width:1100px){.ml-page .pt-ins5{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:767px){.ml-page .pt-ins5{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:480px){.ml-page .pt-ins5{grid-template-columns:minmax(0,1fr)}}

/* §19 related: icon left · serif title · line · the hub tab it opens */
.ml-page .pt-rels>li{display:flex}
.ml-page .pt-rel{flex:1;display:grid;grid-template-columns:auto minmax(0,1fr);gap:16px;align-items:start;padding:20px 22px;color:inherit!important;text-decoration:none}
.ml-page .pt-rel__t{display:flex;flex-direction:column;height:100%}
.ml-page .pt-rel h3{margin:0;font-size:20px;line-height:1.2}
.ml-page .pt-rel p{margin:6px 0 0;font-size:14.5px;line-height:1.5;color:#535c73}
.ml-page .pt-rel em{display:inline-flex;align-items:center;gap:6px;margin-top:auto;padding-top:10px;font-style:normal;font-size:14.5px;font-weight:700;color:#1660a8}
.ml-page .pt-rel em svg{transition:transform .2s}
.ml-page .pt-rel:hover em svg{transform:translateX(3px)}

/* §20 FAQ: the starter's two columns of five on the cream page */
.ml-page .ml-faqsec .klw-faq summary{font-weight:700;color:#032949}

/* §21 CTA: deep navy, centred serif H2, the points, the buttons (no arrows, U32), the service line; Lisbon at both sides */
.ml-page .pt-cta{position:relative;overflow:hidden;padding:24px 0;background:radial-gradient(60% 120% at 50% 0%,#0b3d6b 0,rgba(11,61,107,0) 70%),#002444;text-align:center}
.ml-page .pt-cta__ph{position:absolute;top:0;bottom:0;width:22cqw}
.ml-page .pt-cta__ph--l{left:0;-webkit-mask-image:linear-gradient(270deg,__MASK__);mask-image:linear-gradient(270deg,__MASK__)}
.ml-page .pt-cta__ph--r{right:0;-webkit-mask-image:linear-gradient(90deg,__MASK__);mask-image:linear-gradient(90deg,__MASK__)}
.ml-page .pt-cta__ph picture,.ml-page .pt-cta__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .pt-cta__in{position:relative;z-index:1}
.ml-page .pt-cta h2{max-width:760px;margin:12px auto 0;font-size:clamp(30px,3.4cqw,46px);line-height:1.1;color:#fff}
.ml-page .pt-cta__in>p{max-width:680px;margin:14px auto 0;font-size:17px;line-height:1.6;color:#dfe6ef}
.ml-page .pt-cpts{display:flex;flex-wrap:wrap;justify-content:center;gap:12px 0;margin:22px 0 0;padding:0;list-style:none}
.ml-page .pt-cpts li{display:flex;align-items:center;gap:12px;margin:0;padding:0 26px;font-size:16.5px;font-weight:700;color:#fff}
.ml-page .pt-cpts li::before,.ml-page .pt-serv li::before{display:none}
.ml-page .pt-cpts li+li{border-left:1px solid rgba(255,255,255,.3)}
.ml-page .pt-cpts svg{flex:none;color:#f2b94b}
.ml-page .pt-ctas{justify-content:center;flex-wrap:nowrap}
.ml-page .pt-serv{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 0;margin:28px auto 0;padding:18px 0 0;border-top:1px solid rgba(255,255,255,.16);list-style:none;max-width:900px}
.ml-page .pt-serv li{display:flex;align-items:center;gap:10px;margin:0;padding:0 22px;font-size:15px;font-weight:600;color:#dfe6ef}
.ml-page .pt-serv li+li{border-left:1px solid rgba(255,255,255,.25)}
.ml-page .pt-serv svg{flex:none;color:#f2b94b}
@container klw (max-width:1300px){.ml-page .pt-cta__ph{width:15cqw}}
@container klw (max-width:1100px){.ml-page .pt-cta__ph{display:none}}
@container klw (max-width:767px){.ml-page .pt-ctas{flex-wrap:wrap}.ml-page .pt-cpts li,.ml-page .pt-serv li{padding:0 12px;border-left:0!important}}

/* ---------------------------------------------------------------- U37 (user, 2026-12-08) in Nigeria's finish (Tweaks 1, same day): plain sections (white)
   alternate with full-width tinted sections, pale azulejo blue (b) or warm sand (s), never two of a kind in a row; hero and CTA navy */
.ml-page .pt-panel{margin:0;border:0;border-radius:0}
.ml-page .pt-panel--b{background:linear-gradient(160deg,#eaf2fa 0,#f4f8fc 60%,#edf3fa 100%)}
.ml-page .pt-panel--s{background:linear-gradient(160deg,#f7efe2 0,#fbf7f0 60%,#f8f1e6 100%)}
.ml-page .pt-ltiles li:nth-child(2) b{font-size:28px;line-height:1.15}

/* ---------------------------------------------------------------- craft pass (design-rules.md → C1–C15, 2026-12-08) */
/* C3: balanced headings, no lone last words in paragraphs; C2: intros at most ~65 characters a line */
.ml-page h1,.ml-page h2,.ml-page h3{text-wrap:balance}
.ml-page p,.ml-page li,.ml-page dd,.ml-page blockquote{text-wrap:pretty}
.ml-page .pt-head .klw-lead,.ml-page .pt-what__txt p,.ml-page .pt-cta__in>p{max-width:65ch}
/* C2: card text 15px at least */
.ml-page .pt-prob p,.ml-page .pt-fc__l,.ml-page .pt-cc small,.ml-page .pt-path__d,.ml-page .pt-path ol a,.ml-page .pt-cmp td,.ml-page .pt-jy p,.ml-page .pt-skill p,.ml-page .pt-app li,.ml-page .pt-lcards p,.ml-page .pt-dsteps p,.ml-page .pt-fmtt td,.ml-page .pt-fmtt td li,.ml-page .pt-fac p,.ml-page .pt-case dd,.ml-page .pt-ins p,.ml-page .pt-rel p,.ml-page .pt-facts span,.ml-page .pt-acc__line,.ml-page .pt-ccard__b,.ml-page .pt-legend>span,.ml-page .pt-expect li,.ml-page .pt-outc li{font-size:15px}
/* C4: one spacing scale (4 · 8 · 12 · 16 · 24 · 32): heading → content 24, intro 12 under the heading, card → card 16, cards → band 24 */
.ml-page .pt-head{margin-bottom:24px}
.ml-page .pt-what__txt .pt-head{margin-bottom:16px}
.ml-page .pt-head .klw-lead{margin-top:12px}
.ml-page .pt-band{margin-top:24px}
.ml-page .pt-caps{gap:16px}
.ml-page .pt-facts{margin-top:24px}
.ml-page .pt-facts li{padding:16px 24px}
.ml-page .pt-avail{margin-top:16px}
.ml-page .pt-skills,.ml-page .pt-ins5{column-gap:16px}
.ml-page .pt-skill,.ml-page .pt-ins{margin-bottom:16px}
.ml-page .pt-jys{gap:16px}
.ml-page .pt-lcards{column-gap:16px}
.ml-page .pt-lcards li{margin-bottom:16px}
.ml-page .pt-ltiles{gap:16px;margin-bottom:16px}
.ml-page .pt-dsteps{column-gap:32px;margin-bottom:16px}
.ml-page .pt-dsteps__arr{right:-26px}
.ml-page .pt-std{gap:16px}
.ml-page .pt-ways{margin-top:16px}
.ml-page .pt-more{margin-top:24px}
/* C5: one radius per level (cards 16, panels 32), one resting and one hover shadow, soft */
.ml-page .pt-band .klw-gband__in,.ml-page .pt-band,.ml-page .pt-acc__it,.ml-page .pt-ltiles li,.ml-page .pt-places{border-radius:16px}
.ml-page .klw-card,.ml-page .klw-card:hover,.ml-page .pt-band .klw-gband__in,.ml-page .pt-acc__it,.ml-page .pt-acc__it.is-open,.ml-page .pt-fmtt,.ml-page .pt-ltiles li{box-shadow:0 1px 2px rgba(3,41,73,.06),0 8px 24px rgba(3,41,73,.08)}
.ml-page .pt-caps li:hover,.ml-page .pt-prob:hover,.ml-page .pt-fc:hover,.ml-page .pt-cc:hover,.ml-page .pt-ccard:hover,.ml-page .pt-jy:hover,.ml-page .pt-skill:hover,.ml-page .pt-app:hover,.ml-page .pt-lcards li:hover,.ml-page .pt-dsteps>li:hover,.ml-page .pt-fac:hover,.ml-page .pt-rv:hover,.ml-page .pt-case:hover,.ml-page .pt-ins:hover,.ml-page .pt-rel:hover{box-shadow:0 2px 4px rgba(3,41,73,.06),0 14px 30px color-mix(in srgb,var(--c,#032949) 22%,transparent)}
/* C8 · C9: focus rings, a pressed state, named transitions on one easing, hover 150–250ms */
.ml-page .klw-card{transition:transform .22s cubic-bezier(.2,.7,.2,1),box-shadow .22s cubic-bezier(.2,.7,.2,1),border-color .22s cubic-bezier(.2,.7,.2,1)}
.ml-page a:focus-visible,.ml-page button:focus-visible,.ml-page summary:focus-visible{outline:2px solid #1870bc;outline-offset:2px}
.ml-page .pt-hero a:focus-visible,.ml-page .pt-cta a:focus-visible,.ml-page .pt-acc__it.is-open .pt-acc__h:focus-visible{outline-color:#fff}
.ml-page .pt-btn:active,.ml-page .klw-gband__btn:active{transform:translateY(1px)}
/* C7: a button label never wraps, from 320 to 1920 */
.ml-page .pt-btn,.ml-page .klw-gband__btn{white-space:nowrap}
@container klw (max-width:640px){.ml-page .klw-gband__btn{height:52px;min-height:0;padding:0 16px;white-space:nowrap}}
@container klw (max-width:420px){.ml-page .klw-gband__btn svg{display:none}.ml-page .pt-btn,.ml-page .klw-gband__btn{padding:0 14px;font-size:15px}}

/* ---------------------------------------------------------------- Tweaks 1 (user, 2026-12-08: "follow Nigeria's finish for the leadership page …
   Keep the structure but the finish in Portugal colors"): the same layouts in Nigeria's finish: Plus Jakarta Sans, eyebrows with a
   short bar, two-tone H2s, tinted tag pills, icons on tinted tiles, dark navy card bands with a coral glow, glass hero facts, a white page;
   no serif, no azulejo corners */
.ml-page.klw,.ml-page .klw-card{font-family:"Plus Jakarta Sans",Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.ml-page.klw,.ml-page .klw-sec{background:#fff}
.ml-page h1,.ml-page h2,.ml-page h3{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.02em}
.ml-page .klw-eyebrow{display:flex;align-items:center;gap:10px;margin:0 0 10px;font-size:13px;font-weight:800;line-height:1.3;letter-spacing:.14em;text-transform:uppercase;color:#b0461f}
.ml-page .klw-eyebrow::before{content:"";flex:none;width:3px;height:16px;border-radius:2px;background:#c08c1c}
.ml-page .pt-head h2{font-size:clamp(28px,2.9cqw,40px);line-height:1.15;color:#032949}
.ml-page .klw-grad{color:#c4542c}
.ml-page .klw-card{border-color:#dfe8f1}
/* icons on a tinted tile (Nigeria's), in the accent colours */
.ml-page .pt-ic{padding:10px;border-radius:12px;background:color-mix(in srgb,var(--c) 12%,#fff)}
/* tag pills: pale tint, coloured capitals */
.ml-page .pt-tag,.ml-page .pt-tag--up{padding:4px 10px;border-radius:999px;background:color-mix(in srgb,var(--c) 13%,#fff);color:color-mix(in srgb,var(--c) 72%,#000);font-size:12px!important;font-weight:800;letter-spacing:.08em;text-transform:uppercase}
/* buttons: Nigeria's shape and the glass outline on dark */
.ml-page .pt-btn{border-radius:10px;font-weight:700;font-size:16.5px}
.ml-page .pt-btn--light{border:1px solid rgba(214,229,242,.45);background:rgba(255,255,255,.06)}
.ml-page .klw-gband__btn{border-radius:12px}
/* card bands: navy with a coral glow, a round coral icon, the white title, a white button */
.ml-page .pt-band .klw-gband__in{padding-right:28px;border:0;border-radius:20px;background:radial-gradient(90% 140% at 100% 0,rgba(196,84,44,.5) 0,rgba(196,84,44,0) 55%),linear-gradient(120deg,#002444 0,#0b3d6b 60%,#103e67 100%);box-shadow:0 20px 40px -24px rgba(0,36,68,.8),inset 0 1px 0 rgba(255,255,255,.14)}
.ml-page .pt-band .klw-gband__ic{display:grid;place-items:center;flex:none;width:52px;height:52px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#e58a62,#c4542c 70%);color:#fff;box-shadow:0 8px 20px -6px rgba(196,84,44,.8)}
.ml-page .pt-band .klw-gband__t{color:#d6e2ee}
.ml-page .pt-band .klw-gband__t b{color:#fff}
.ml-page .pt-band .klw-gband__btn{background:linear-gradient(180deg,#fff,#eef4fa);color:#032949!important;box-shadow:0 10px 22px -12px rgba(0,0,0,.5)}
.ml-page .pt-band .klw-gband__btn:hover{background:#fff;color:#c4542c!important}
.ml-page .pt-band--ph .klw-gband__in{padding-right:calc(34% + 30px)}
@container klw (max-width:900px){.ml-page .pt-band--ph .klw-gband__in{padding-right:28px}}
@container klw (max-width:640px){.ml-page .pt-band .klw-gband__in,.ml-page .pt-band--ph .klw-gband__in{padding:20px 18px}}
/* hero and CTA: Nigeria's navy gradient, the eyebrow, "in Portugal" in gold, the facts as glass chips */
.ml-page .pt-hero{background:linear-gradient(105deg,#001a33 0,#002444 52%,#0b3d6b 100%)}
.ml-page .pt-hero .klw-eyebrow,.ml-page .pt-cta .klw-eyebrow{color:#f2b94b}
.ml-page .pt-hero .klw-eyebrow::before,.ml-page .pt-cta .klw-eyebrow::before{background:#f2b94b}
.ml-page .pt-cta .klw-eyebrow{justify-content:center}
.ml-page .pt-hero h1{font-size:clamp(36px,4.4cqw,62px);line-height:1.04;letter-spacing:-.025em}
.ml-page .pt-hero h1 .ml-l span,.ml-page .pt-cta h2 span{color:#f2b94b}
.ml-page .pt-hero__sub{color:#fff}
.ml-page .pt-htiles{display:flex;flex-wrap:wrap;gap:12px;max-width:min(800px,60cqw)}
.ml-page .pt-htiles li,.ml-page .pt-htiles li:first-child,.ml-page .pt-htiles li:nth-child(3){padding:14px 18px;border:1px solid rgba(214,229,242,.25);border-radius:10px;background:rgba(0,26,51,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);box-shadow:0 12px 30px -18px rgba(0,0,0,.6)}
.ml-page .pt-htiles svg{color:#f2b94b}
@container klw (max-width:767px){.ml-page .pt-htiles{max-width:none}}
.ml-page .pt-cta{background:radial-gradient(60% 120% at 50% 0%,rgba(196,84,44,.2) 0,rgba(196,84,44,0) 60%),linear-gradient(105deg,#001a33 0,#002444 55%,#0b3d6b 100%)}
.ml-page .ml-faqsec .klw-faq summary .ml-qn{background:#eaf2fa}

/* ---------------------------------------------------------------- Tweaks 2 (user, 2026-12-08: a 14-point list; review-notes.md) */
/* 1 · type: Bricolage Grotesque for headings, card titles and figures, Inter for text */
.ml-page.klw,.ml-page .klw-card,.ml-page p,.ml-page li,.ml-page dd,.ml-page button,.ml-page input,.ml-page td,.ml-page th,.ml-page .klw-lead{font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.ml-page h1,.ml-page h2,.ml-page h3,.ml-page .pt-htiles b,.ml-page .pt-fc__t,.ml-page .klw-gband__t b,.ml-page .pt-dir__c b,.ml-page .pt-capb__n,.ml-page .pt-dir__n,.ml-page .pt-appa__n,.ml-page .pt-dla__n,.ml-page .pt-loca__tiles b,.ml-page .pt-locb__tiles b,.ml-page .pt-locb__pl>b,.ml-page .ml-qn,.ml-page .pt-num{font-family:"Bricolage Grotesque",Inter,system-ui,sans-serif;font-optical-sizing:auto}
.ml-page h1,.ml-page h2{font-weight:800;letter-spacing:-.03em}
.ml-page h3{font-weight:700;letter-spacing:-.012em}
.ml-page .pt-head h2{font-size:clamp(30px,3.2cqw,46px);line-height:1.06}
.ml-page .pt-hero h1{font-size:clamp(40px,4.9cqw,70px);line-height:.98;letter-spacing:-.035em}
.ml-page .pt-cta h2{font-size:clamp(32px,3.5cqw,50px);line-height:1.04}
.ml-page .pt-head .klw-lead{font-size:18px;line-height:1.6;color:#46506a}
.ml-page .klw-eyebrow{font-size:12.5px;font-weight:700;letter-spacing:.16em}
.ml-page .klw-gband__t b{font-size:21px;font-weight:700;letter-spacing:-.01em}
/* 4 · two-tone Style D icons on a flat tile (the tile = the cut-out colour) */
.ml-page .pt-ic{padding:8px;border-radius:14px;background:var(--tile,#eef3f8);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c,#1870bc) 14%,transparent)}
.ml-page .pt-sd{display:block;flex:none;overflow:visible}
.ml-page .pt-tk{flex:none;color:var(--c,#1870bc)}
.ml-page .pt-avail svg{flex:none}
/* 2 · hero facts: four equal chips across the content width */
.ml-page .pt-htiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;width:100%;max-width:none;margin:36px 0 0}
.ml-page .pt-htiles li,.ml-page .pt-htiles li:first-child,.ml-page .pt-htiles li:nth-child(3){display:flex;align-items:center;gap:14px;min-width:0;padding:16px 20px;border-left:1px solid rgba(214,229,242,.25)}
.ml-page .pt-htiles b{font-size:20px;letter-spacing:-.01em}
.ml-page .pt-htiles b,.ml-page .pt-htiles small{white-space:normal}
@container klw (max-width:1000px){.ml-page .pt-htiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:420px){.ml-page .pt-htiles{grid-template-columns:minmax(0,1fr)}}
/* options on the draft (PIPELINE.md → Stage 3: the user picks by looking) */
.ml-page .pt-opt{margin:0 0 32px}
.ml-page .pt-opt:last-of-type{margin-bottom:0}
.ml-page .pt-opt+.pt-opt{padding-top:28px;border-top:2px dashed #c9d6e3}
.ml-page .pt-opt__l{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:0 0 14px;font-size:14px;font-weight:600;line-height:1.4;color:#535c73}
.ml-page .pt-opt__l b{padding:4px 10px;border-radius:6px;background:#c4542c;color:#fff;font-size:12.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase}
/* 3 · the four capability cards, option A: compact cards in two columns */
.ml-page .pt-capa{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}
.ml-page .pt-capa>li{display:flex;align-items:flex-start;gap:14px;margin:0;padding:16px 18px;border-left:4px solid var(--c)}
.ml-page .pt-capa>li::before,.ml-page .pt-capb>li::before{display:none}
.ml-page .pt-capa small{display:block;font-size:12px;font-weight:800;letter-spacing:.12em;color:var(--c)}
.ml-page .pt-capa h3{margin:2px 0 4px;font-size:19px;line-height:1.2;color:#032949}
.ml-page .pt-capa p{margin:0;font-size:15px;line-height:1.5;color:#535c73}
/* option B: one list, the reach widening */
.ml-page .pt-capb{margin:0;padding:6px 22px;list-style:none}
.ml-page .pt-capb>li{display:grid;grid-template-columns:36px auto minmax(0,1fr) 128px;align-items:center;gap:14px;margin:0;padding:14px 0}
.ml-page .pt-capb>li+li{border-top:1px solid #e6edf4}
.ml-page .pt-capb__n{font-size:26px;font-weight:800;line-height:1;color:color-mix(in srgb,var(--c) 50%,#fff)}
.ml-page .pt-capb h3{margin:0;font-size:19px;line-height:1.2;color:#032949}
.ml-page .pt-capb p{margin:3px 0 0;font-size:15px;line-height:1.45;color:#535c73}
.ml-page .pt-capb__bar{display:block;height:6px;border-radius:9px;background:#e6edf4;overflow:hidden}
.ml-page .pt-capb__bar i{display:block;height:100%;border-radius:9px;background:var(--c)}
.ml-page .pt-capb__r small{display:block;margin-top:6px;font-size:12px;font-weight:700;line-height:1.3;color:#535c73}
@container klw (max-width:1100px){.ml-page .pt-capb>li{grid-template-columns:auto minmax(0,1fr)}.ml-page .pt-capb__n{display:none}.ml-page .pt-capb__r{grid-column:1/-1}}
@container klw (max-width:520px){.ml-page .pt-capa{grid-template-columns:minmax(0,1fr)}.ml-page .pt-capb{padding:4px 16px}}
.ml-page .pt-what{align-items:start}
/* 5 · sections span the width, no round corners: the card bands run edge to edge, their content on the content width;
   11 · no circles on their edges (no glow, no round icon badge) */
.ml-page .pt-band,.ml-page .pt-band.klw-gband{margin:24px calc(50% - 50cqw) 0;padding:0;border-radius:0!important;background:linear-gradient(105deg,#001a33 0,#002444 52%,#0b3d6b 100%);box-shadow:none}
.ml-page .klw-wrap>.pt-band:last-child{margin-bottom:-24px}
.ml-page .pt-band .klw-gband__in,.ml-page .pt-band--ph .klw-gband__in{max-width:1240px;margin:0 auto;padding:28px 24px!important;border:0;border-radius:0!important;background:none!important;box-shadow:none!important;-webkit-backdrop-filter:none;backdrop-filter:none}
.ml-page .pt-band .klw-gband__ic{width:auto;height:auto;border-radius:0;background:none!important;box-shadow:none}
@container klw (max-width:767px){.ml-page .pt-band .klw-gband__in{padding:24px 16px!important}}
/* 6 · the course directory */
.ml-page .pt-sr{position:absolute!important;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
.ml-page .pt-dir__bar{display:flex;flex-wrap:wrap;align-items:center;gap:12px 16px;margin:0 0 16px}
.ml-page .pt-dir__s{position:relative;flex:1 1 320px;min-width:0;margin:0}
.ml-page .pt-dir__s>svg{position:absolute;left:16px;top:50%;transform:translateY(-50%);color:#535c73;pointer-events:none}
.ml-page .pt-dir__q{box-sizing:border-box;width:100%;height:52px;margin:0;padding:0 16px 0 48px;border:1px solid #cfdbe7;border-radius:12px;background:#fff;font-size:16px;font-weight:500;color:#032949;box-shadow:0 1px 2px rgba(3,41,73,.05)}
.ml-page .pt-dir__q:focus{outline:2px solid #1870bc;outline-offset:1px;border-color:#1870bc}
.ml-page .pt-dir__lv{display:flex;flex-wrap:wrap;gap:4px;padding:4px;border:1px solid #cfdbe7;border-radius:12px;background:#fff}
.ml-page .pt-dir__lv button{display:inline-flex;align-items:center;gap:8px;height:42px;margin:0;padding:0 14px;border:0;border-radius:9px;background:transparent;font-size:14.5px;font-weight:600;line-height:1;color:#37405b;cursor:pointer;transition:background .2s,color .2s}
.ml-page .pt-dir__lv button:hover{background:#f1f5f9}
.ml-page .pt-dir__lv button.is-on{background:#032949;color:#fff}
.ml-page .pt-dir__body{display:grid;grid-template-columns:300px minmax(0,1fr);gap:20px;align-items:start}
.ml-page .pt-dir__areas{display:grid;gap:4px;margin:0;padding:8px;list-style:none;border:1px solid #dfe8f1;border-radius:16px;background:#fff;box-shadow:0 1px 2px rgba(3,41,73,.06),0 8px 24px rgba(3,41,73,.08)}
.ml-page .pt-dir__areas li,.ml-page .pt-dir__list>li{margin:0}
.ml-page .pt-dir__areas li::before,.ml-page .pt-dir__list>li::before{display:none}
.ml-page .pt-dir__a{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:12px;width:100%;margin:0;padding:7px 10px 7px 7px;border:0;border-radius:11px;background:transparent;text-align:left;font-size:14.5px;font-weight:600;line-height:1.3;color:#032949;cursor:pointer;transition:background .2s,color .2s}
.ml-page .pt-dir__a .pt-ic{padding:5px;border-radius:9px}
.ml-page .pt-dir__a b{min-width:30px;padding:3px 8px;border-radius:99px;background:#eef3f8;font-size:12.5px;text-align:center;color:#37405b}
.ml-page .pt-dir__a:hover{background:#f3f7fb}
.ml-page .pt-dir__a.is-on{background:#032949;color:#fff}
.ml-page .pt-dir__a.is-on b{background:rgba(255,255,255,.16);color:#fff}
.ml-page .pt-dir__st{margin:0 0 12px;font-size:15px;color:#535c73}
.ml-page .pt-dir__st b{color:#032949}
.ml-page .pt-dir__list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}
.ml-page .pt-dir__list>li[hidden]{display:none}
.ml-page .pt-dir__c{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:14px;box-sizing:border-box;height:100%;padding:16px 16px 16px 18px;border:1px solid #dfe8f1;border-left:4px solid var(--c);border-radius:14px;background:#fff;color:inherit!important;text-decoration:none!important;box-shadow:0 1px 2px rgba(3,41,73,.06),0 8px 24px rgba(3,41,73,.06);transition:transform .22s cubic-bezier(.2,.7,.2,1),box-shadow .22s cubic-bezier(.2,.7,.2,1)}
.ml-page .pt-dir__c:hover{transform:translateY(-2px);box-shadow:0 2px 4px rgba(3,41,73,.06),0 14px 30px color-mix(in srgb,var(--c) 22%,transparent)}
.ml-page .pt-dir__n{font-size:22px;font-weight:800;line-height:1.15;color:color-mix(in srgb,var(--c) 55%,#fff)}
.ml-page .pt-dir__b{min-width:0}
.ml-page .pt-dir__m{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px 10px;margin-bottom:6px}
.ml-page .pt-dir__m small{font-size:12px;font-weight:700;letter-spacing:.06em;line-height:1.3;text-transform:uppercase;color:color-mix(in srgb,var(--c) 78%,#000)}
.ml-page .pt-dir__c b{display:block;font-size:18px;font-weight:700;line-height:1.25;color:#032949}
.ml-page .pt-dir__l{display:block;margin-top:4px;font-size:15px;line-height:1.5;color:#535c73}
.ml-page .pt-dir__go{align-self:center;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#eef3f8;color:#032949;transition:background .2s,color .2s}
.ml-page .pt-dir__c:hover .pt-dir__go{background:#c4542c;color:#fff}
.ml-page .pt-dir__pg{display:flex;align-items:center;justify-content:center;gap:6px;margin-top:20px}
.ml-page .pt-dir__pg[hidden]{display:none}
.ml-page .pt-dir__pp{display:flex;flex-wrap:wrap;justify-content:center;gap:6px}
.ml-page .pt-dir__pg button{display:grid;place-items:center;min-width:42px;height:42px;margin:0;padding:0 10px;border:1px solid #cfdbe7;border-radius:10px;background:#fff;font-size:15px;font-weight:700;line-height:1;color:#032949;cursor:pointer}
.ml-page .pt-dir__pg button:hover:not(:disabled){border-color:#032949}
.ml-page .pt-dir__pg button.is-on{border-color:#032949;background:#032949;color:#fff}
.ml-page .pt-dir__pg button:disabled{opacity:.4;cursor:default}
.ml-page .pt-dir__empty{margin:12px 0 0;padding:20px;border:1px dashed #cfdbe7;border-radius:14px;text-align:center;color:#535c73}
.ml-page .pt-dir__empty button{margin:0;padding:0;border:0;background:none;color:#b0461f;font-weight:700;text-decoration:underline;cursor:pointer}
@container klw (max-width:1100px){.ml-page .pt-dir__body{grid-template-columns:260px minmax(0,1fr)}.ml-page .pt-dir__list{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:767px){.ml-page .pt-dir__body{grid-template-columns:minmax(0,1fr)}
 .ml-page .pt-dir__areas{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;padding:0;border:0;background:none;box-shadow:none}
 .ml-page .pt-dir__a{grid-template-columns:minmax(0,1fr) auto;gap:6px;height:100%;padding:7px 8px 7px 10px;border:1px solid #cfdbe7;background:#fff;font-size:13px;line-height:1.25}
 .ml-page .pt-dir__areas li:first-child{grid-column:1/-1}
 .ml-page .pt-dir__a .pt-ic{display:none}
 .ml-page .pt-dir__lv{width:100%;box-sizing:border-box}.ml-page .pt-dir__lv button{flex:1 1 auto;justify-content:center;padding:0 8px}}
@container klw (max-width:420px){.ml-page .pt-dir__c{grid-template-columns:minmax(0,1fr) auto;padding:14px}.ml-page .pt-dir__n{display:none}.ml-page .pt-dir__lv button{padding:0 4px;font-size:13.5px}.ml-page .pt-dir__lv .pt-dot{display:none}}
/* 7 · §9 band: no photo, the button back on the right (the base band) */
/* 8 · workplace applications, option A: function cards with a tinted header and four numbered uses */
.ml-page .pt-appa>li{display:grid;grid-row:span 2;grid-template-rows:subgrid;row-gap:0;margin:0;padding:0;overflow:hidden}   /* the headers share a row: the lists start level (U14) */
.ml-page .pt-appa>li::before,.ml-page .pt-appa ol li::before{display:none}
.ml-page .pt-appa__h{display:flex;align-items:flex-start;gap:14px;padding:18px 20px;border-bottom:1px solid color-mix(in srgb,var(--c) 22%,#fff);background:linear-gradient(135deg,color-mix(in srgb,var(--c) 15%,#fff) 0,color-mix(in srgb,var(--c) 5%,#fff) 100%)}
.ml-page .pt-appa__h small{display:block;font-size:12px;font-weight:800;letter-spacing:.12em;line-height:1.3;text-transform:uppercase;color:color-mix(in srgb,var(--c) 78%,#000)}
.ml-page .pt-appa__h h3{margin:3px 0 0;font-size:21px;line-height:1.2;color:#032949}
.ml-page .pt-appa ol{margin:0;padding:6px 20px 14px;list-style:none}
.ml-page .pt-appa ol li{display:grid;grid-template-columns:30px minmax(0,1fr);gap:8px;margin:0;padding:11px 0;font-size:15px;line-height:1.5;color:#37405b}
.ml-page .pt-appa ol li+li{border-top:1px dashed #dfe8f1}
.ml-page .pt-appa__n{font-size:15px;font-weight:800;line-height:1.5;color:var(--c)}
/* option B: tabs beside one navy panel */
.ml-page .pt-appb{display:grid;grid-template-columns:300px minmax(0,1fr);gap:20px;align-items:stretch}
.ml-page .pt-appb__tabs{display:grid;align-content:start;gap:4px;margin:0;padding:8px;list-style:none;border:1px solid #dfe8f1;border-radius:16px;background:#fff;box-shadow:0 1px 2px rgba(3,41,73,.06),0 8px 24px rgba(3,41,73,.08)}
.ml-page .pt-appb__tabs li{margin:0}
.ml-page .pt-appb__tabs li::before,.ml-page .pt-appb__p li::before{display:none}
.ml-page .pt-appb__t{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:12px;width:100%;margin:0;padding:8px 12px 8px 8px;border:0;border-radius:12px;background:transparent;text-align:left;font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:17px;font-weight:700;line-height:1.25;color:#032949;cursor:pointer;transition:background .2s,box-shadow .2s}
.ml-page .pt-appb__t .pt-ic{padding:6px;border-radius:10px}
.ml-page .pt-appb__t>svg{color:#9aa8b8}
.ml-page .pt-appb__t:hover{background:#f3f7fb}
.ml-page .pt-appb__t.is-on{background:color-mix(in srgb,var(--c) 11%,#fff);box-shadow:inset 4px 0 0 var(--c)}
.ml-page .pt-appb__t.is-on>svg{color:var(--c)}
.ml-page .pt-appb__p{box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;height:100%;padding:28px 32px;border-radius:16px;background:linear-gradient(135deg,#002444 0,#062c50 55%,#0b3d6b 100%);color:#fff;box-shadow:0 20px 40px -28px rgba(0,36,68,.9)}
.ml-page .pt-appb__p[hidden]{display:none}
.ml-page .pt-appb__ph{display:flex;align-items:center;gap:18px;margin:0 0 20px;padding:0 0 20px;border-bottom:1px solid rgba(255,255,255,.14)}
.ml-page .pt-appb__ph small{display:block;font-size:12.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#f2b94b}
.ml-page .pt-appb__ph h3{margin:4px 0 0;font-size:clamp(24px,2.4cqw,32px);line-height:1.15;color:#fff}
.ml-page .pt-appb__p ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}
.ml-page .pt-appb__p li{display:flex;align-items:flex-start;gap:12px;margin:0;padding:16px;border:1px solid rgba(255,255,255,.14);border-radius:12px;background:rgba(255,255,255,.06);font-size:15.5px;line-height:1.5;color:#e6edf5}
.ml-page .pt-appb__p .pt-tk{color:#f2b94b}
@container klw (max-width:900px){.ml-page .pt-appb{grid-template-columns:minmax(0,1fr)}.ml-page .pt-appb__tabs{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .pt-appb__t>svg{display:none}.ml-page .pt-appb__t{grid-template-columns:auto minmax(0,1fr)}}
@container klw (max-width:560px){.ml-page .pt-appb__p ul{grid-template-columns:minmax(0,1fr)}.ml-page .pt-appb__p{padding:22px 18px}.ml-page .pt-appb__t{font-size:15px}}
/* 9 · Portugal context, inside the content width. Option A: a wide photo with the two facts on it, four cards, the places */
.ml-page .pt-loca__ban{position:relative;display:flex;align-items:flex-end;min-height:340px;padding:24px;border-radius:16px;overflow:hidden;background:linear-gradient(120deg,#002444,#0b3d6b)}
.ml-page .pt-loca__ban picture{position:absolute;inset:0}
.ml-page .pt-loca__ban img,.ml-page .pt-locb__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .pt-loca__ban::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,26,51,.78) 0,rgba(0,26,51,.2) 55%,rgba(0,26,51,0) 75%)}
.ml-page .pt-loca__tiles{position:relative;z-index:1;display:flex;flex-wrap:wrap;gap:12px;margin:0;padding:0;list-style:none}
.ml-page .pt-loca__tiles li{margin:0;padding:14px 20px;border:1px solid rgba(255,255,255,.28);border-radius:12px;background:rgba(0,26,51,.6);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.ml-page .pt-loca__tiles li::before,.ml-page .pt-g4>li::before,.ml-page .pt-locb li::before{display:none}
.ml-page .pt-loca__tiles b{display:block;font-size:26px;font-weight:800;line-height:1.1;color:#fff}
.ml-page .pt-loca__tiles span{font-size:15px;color:#d6e2ee}
.ml-page .pt-g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:16px 0;padding:0;list-style:none}
.ml-page .pt-lc{margin:0;padding:20px}
.ml-page .pt-lc h3{margin:14px 0 6px;font-size:18px;line-height:1.25;color:#032949}
.ml-page .pt-lc p{margin:0;font-size:15px;line-height:1.55;color:#535c73}
.ml-page .pt-loca .pt-places{border-color:#dfe8f1;border-radius:14px}
.ml-page .pt-places li{background:#eef3f8}
@container klw (max-width:1000px){.ml-page .pt-g4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:767px){.ml-page .pt-loca__ban{min-height:0;padding:16px}}
@container klw (max-width:520px){.ml-page .pt-g4{grid-template-columns:minmax(0,1fr)}}
/* option B: two columns, the photo with the places on it; the four cards and the two facts */
.ml-page .pt-locb{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:16px;align-items:stretch}
.ml-page .pt-locb__ph{position:relative;display:flex;flex-direction:column;justify-content:flex-end;min-height:420px;border-radius:16px;overflow:hidden;background:linear-gradient(160deg,#0b3d6b,#002444)}
.ml-page .pt-locb__ph picture{position:absolute;inset:0}
.ml-page .pt-locb__pl{position:relative;z-index:1;margin:16px;padding:18px;border:1px solid rgba(255,255,255,.25);border-radius:12px;background:rgba(0,26,51,.74);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);color:#fff}
.ml-page .pt-locb__pl>svg{float:left;margin:0 12px 0 0}
.ml-page .pt-locb__pl>b{display:block;padding-top:4px;font-size:19px;font-weight:700;line-height:1.3;color:#fff}
.ml-page .pt-locb__pl ul{display:flex;flex-wrap:wrap;gap:6px;clear:both;margin:0;padding:12px 0 0;list-style:none}
.ml-page .pt-locb__pl li{margin:0;padding:4px 10px;border-radius:99px;background:rgba(255,255,255,.12);font-size:13.5px;font-weight:600;line-height:1.4;color:#fff}
.ml-page .pt-locb__pl .pt-places__more{background:#f2b94b;color:#032949}
.ml-page .pt-locb__r{display:grid;grid-template-rows:1fr auto;gap:16px}
.ml-page .pt-locb__cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.ml-page .pt-locb__tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.ml-page .pt-locb__tiles li{margin:0;padding:18px 20px;border:1px solid color-mix(in srgb,var(--c) 30%,#fff);border-radius:14px;background:color-mix(in srgb,var(--c) 12%,#fff)}
.ml-page .pt-locb__tiles b{display:block;font-size:28px;font-weight:800;line-height:1.1;color:color-mix(in srgb,var(--c) 80%,#000)}
.ml-page .pt-locb__tiles span{font-size:15px;color:#37405b}
@container klw (max-width:900px){.ml-page .pt-locb{grid-template-columns:minmax(0,1fr)}.ml-page .pt-locb__ph{min-height:300px}}
@container klw (max-width:767px){.ml-page .pt-locb__ph{min-height:0}}
@container klw (max-width:520px){.ml-page .pt-locb__cards,.ml-page .pt-locb__tiles{grid-template-columns:minmax(0,1fr)}}
/* 10 · how it is delivered. Option A: a timeline, the promise in a navy panel */
.ml-page .pt-dla{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;margin:0 0 24px;padding:0;list-style:none}
.ml-page .pt-dla::before{content:"";position:absolute;left:10%;right:10%;top:20px;height:4px;border-radius:4px;background:linear-gradient(90deg,#1870bc,#008880,#c08c1c,#008880,#687c2c)}
.ml-page .pt-dla>li{position:relative;display:flex;flex-direction:column;align-items:center;margin:0}
.ml-page .pt-dla>li::before,.ml-page .pt-dlx li::before,.ml-page .pt-dlb>li::before,.ml-page .pt-dlbx li::before,.ml-page .pt-cs li::before{display:none}
.ml-page .pt-dla__n{position:relative;z-index:1;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--c);color:#fff;font-size:19px;font-weight:800;box-shadow:0 0 0 6px #fff}
.ml-page .pt-dla__c{flex:1;box-sizing:border-box;width:100%;margin-top:16px;padding:20px 18px;border-top:3px solid var(--c);text-align:center}
.ml-page .pt-dla__c .pt-ic{margin:0 auto}
.ml-page .pt-dla h3{margin:12px 0 6px;font-size:19px;line-height:1.25;color:#032949}
.ml-page .pt-dla p{margin:0;font-size:15px;line-height:1.55;color:#535c73}
.ml-page .pt-dlx{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:20px 32px;align-items:center;padding:28px 32px;border-radius:16px;background:linear-gradient(120deg,#002444,#0b3d6b);color:#fff}
.ml-page .pt-dlx__h h3{margin:14px 0 0;font-size:clamp(24px,2.2cqw,30px);line-height:1.15;color:#fff}
.ml-page .pt-dlx ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 24px;margin:0;padding:0;list-style:none}
.ml-page .pt-dlx li{display:flex;align-items:flex-start;gap:10px;margin:0;font-size:15.5px;line-height:1.5;color:#e1e9f2}
.ml-page .pt-dlx .pt-tk{color:#f2b94b}
@container klw (max-width:900px){
 .ml-page .pt-dla{grid-template-columns:minmax(0,1fr)}
 .ml-page .pt-dla::before{left:20px;right:auto;top:22px;bottom:22px;width:4px;height:auto;background:linear-gradient(180deg,#1870bc,#008880,#c08c1c,#008880,#687c2c)}
 .ml-page .pt-dla>li{flex-direction:row;align-items:flex-start;gap:16px}
 .ml-page .pt-dla__c{margin:0;text-align:left;border-top:0;border-left:3px solid var(--c)}
 .ml-page .pt-dla__c .pt-ic{margin:0}
 .ml-page .pt-dlx{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:560px){.ml-page .pt-dlx ul{grid-template-columns:minmax(0,1fr)}.ml-page .pt-dlx{padding:22px 18px}}
/* option B: chevron steps, the promise in three columns */
.ml-page .pt-dlb{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin:0 0 24px;padding:0;list-style:none}
.ml-page .pt-dlb>li{display:flex;flex-direction:column;margin:0}
.ml-page .pt-dlb__h{display:flex;flex-direction:column;justify-content:center;min-height:78px;margin:0;padding:12px 34px 12px 34px;background:color-mix(in srgb,var(--c) 84%,#000);color:#fff;font-size:20px;line-height:1.2;clip-path:polygon(0 0,calc(100% - 22px) 0,100% 50%,calc(100% - 22px) 100%,0 100%,22px 50%)}
.ml-page .pt-dlb>li:first-child .pt-dlb__h{padding-left:22px;border-radius:12px 0 0 12px;clip-path:polygon(0 0,calc(100% - 22px) 0,100% 50%,calc(100% - 22px) 100%,0 100%)}
.ml-page .pt-dlb__h small{font-family:Inter,sans-serif;font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.85)}
.ml-page .pt-dlb__b{flex:1;margin:10px 4px 0;padding:18px;border:1px solid #dfe8f1;border-top:3px solid var(--c);border-radius:14px;background:#fff;box-shadow:0 1px 2px rgba(3,41,73,.06),0 8px 24px rgba(3,41,73,.06)}
.ml-page .pt-dlb__b p{margin:12px 0 0;font-size:15px;line-height:1.55;color:#535c73}
.ml-page .pt-dlbx{padding:24px 28px}
.ml-page .pt-dlbx h3{display:flex;align-items:center;gap:12px;margin:0 0 16px;font-size:22px;color:#032949}
.ml-page .pt-dlbx ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 24px;margin:0;padding:0;list-style:none}
.ml-page .pt-dlbx li{display:flex;align-items:flex-start;gap:10px;margin:0;font-size:15px;line-height:1.5;color:#37405b}
@container klw (max-width:1100px){.ml-page .pt-dlb__h{font-size:17px;padding-right:28px}}
@container klw (max-width:900px){.ml-page .pt-dlb{grid-template-columns:minmax(0,1fr);gap:14px}
 .ml-page .pt-dlb__h,.ml-page .pt-dlb>li:first-child .pt-dlb__h{min-height:0;padding:12px 18px;border-radius:12px;clip-path:none}
 .ml-page .pt-dlb__b{margin:8px 0 0}.ml-page .pt-dlbx ul{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:560px){.ml-page .pt-dlbx ul{grid-template-columns:minmax(0,1fr)}.ml-page .pt-dlbx{padding:20px 18px}}
/* 12 · training in practice: Style D cards (no photos); the rows line up across the cards */
.ml-page .pt-css{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.ml-page .pt-cs{display:grid;grid-row:span 6;grid-template-rows:subgrid;row-gap:0;margin:0;padding:0;overflow:hidden}
.ml-page .pt-cs::before{display:none}
.ml-page .pt-cs .kca{border-bottom:1px solid #dfe8f1}
.ml-page .pt-cs h3{margin:0;padding:18px 20px 10px;font-size:20px;line-height:1.25;color:#032949}
.ml-page .pt-cs__r{padding:12px 20px;border-top:1px solid #eef2f6}
.ml-page .pt-cs__r:last-child{padding-bottom:20px}
.ml-page .pt-cs__r b{display:flex;align-items:center;gap:10px;font-size:12.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#032949}
.ml-page .pt-cs__r .pt-ic{padding:4px;border-radius:8px}
.ml-page .pt-cs__r p{margin:8px 0 0;font-size:15px;line-height:1.55;color:#535c73}
@container klw (max-width:900px){.ml-page .pt-css{grid-template-columns:minmax(0,1fr)}}
/* 14 · the CTA left-aligned: copy on the left, the photo fading in on the right */
.ml-page .pt-cta{text-align:left}
.ml-page .pt-cta .klw-eyebrow{justify-content:flex-start}
.ml-page .pt-cta__ph--r{width:46cqw}
.ml-page .pt-cta__in>*{max-width:min(720px,54cqw)}
.ml-page .pt-cta h2,.ml-page .pt-cta__in>p{margin-left:0;margin-right:0}
.ml-page .pt-cpts,.ml-page .pt-ctas,.ml-page .pt-serv{justify-content:flex-start}
.ml-page .pt-cpts li:first-child,.ml-page .pt-serv li:first-child{padding-left:0}
.ml-page .pt-serv{margin-left:0;margin-right:0}
.ml-page .pt-cta__in>.pt-cpts,.ml-page .pt-cta__in>.pt-serv{max-width:min(880px,60cqw)}
.ml-page .pt-cpts li{padding:0 18px}
.ml-page .pt-serv li{padding:0 16px}
@container klw (max-width:767px){.ml-page .pt-cta__in>*,.ml-page .pt-cta__in>.pt-cpts,.ml-page .pt-cta__in>.pt-serv{max-width:none}.ml-page .pt-cpts li,.ml-page .pt-serv li{padding-left:0}}

/* ---------------------------------------------------------------- Tweaks 3 (user, 2026-12-08: an 11-point list; review-notes.md) */
/* general · the tinted sections show again (U37): the Tweaks 1 layer's ".klw-sec{background:#fff}" came later at the same
   specificity and painted every section white; white sections alternate with pale azulejo blue and warm sand */
.ml-page .klw-sec.pt-panel--b{background:linear-gradient(160deg,#e6eff9 0,#f1f6fc 60%,#e9f1fa 100%)}
.ml-page .klw-sec.pt-panel--s{background:linear-gradient(160deg,#f6ecdc 0,#fbf6ee 60%,#f7eee1 100%)}
/* general · card bands span the content width, not the page width (U38 as changed today); square corners kept */
.ml-page .pt-band,.ml-page .pt-band.klw-gband{margin:24px 0 0;border-radius:0!important}
.ml-page .klw-wrap>.pt-band:last-child{margin-bottom:0}
.ml-page .pt-band .klw-gband__in,.ml-page .pt-band--ph .klw-gband__in{max-width:none;padding:28px 32px!important}
@container klw (max-width:767px){.ml-page .pt-band .klw-gband__in{padding:24px 18px!important}}
/* §5 · the course directory: no line under the name; every card one fixed size; a page of cards as tall as the area list;
   the count and the pager under the list (the pager bottom right) */
.ml-page .pt-dir__body{grid-template-rows:auto auto;row-gap:16px;align-items:stretch}
.ml-page .pt-dir__areas{grid-column:1;grid-row:1;align-self:start}
.ml-page .pt-dir__a{padding:9px 10px 9px 9px}
.ml-page .pt-dir__list{grid-column:2;grid-row:1;align-self:stretch;grid-template-rows:repeat(5,minmax(0,1fr))}
.ml-page .pt-dir__empty{grid-column:2;grid-row:1;align-self:start}
.ml-page .pt-dir__ft{grid-column:2;grid-row:2;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 16px}
.ml-page .pt-dir__st{margin:0}
.ml-page .pt-dir__pg{margin:0 0 0 auto;justify-content:flex-end}
.ml-page .pt-dir__list>li{min-height:0}
.ml-page .pt-dir__c{align-items:center;overflow:hidden;padding:14px 16px 14px 18px}
.ml-page .pt-dir__n{align-self:center}
.ml-page .pt-dir__m{flex-wrap:nowrap;margin-bottom:6px}
.ml-page .pt-dir__m small{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ml-page .pt-dir__c b{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}
@container klw (max-width:1100px){.ml-page .pt-dir__list{grid-template-rows:repeat(6,minmax(0,1fr))}}
@container klw (max-width:767px){.ml-page .pt-dir__body{grid-template-rows:none}
 .ml-page .pt-dir__areas,.ml-page .pt-dir__list,.ml-page .pt-dir__empty,.ml-page .pt-dir__ft{grid-column:1}
 .ml-page .pt-dir__list,.ml-page .pt-dir__empty{grid-row:2}.ml-page .pt-dir__ft{grid-row:3}
 .ml-page .pt-dir__list{grid-template-rows:none;grid-auto-rows:104px}}
@container klw (max-width:420px){.ml-page .pt-dir__list{grid-auto-rows:112px}.ml-page .pt-dir__c b{font-size:16.5px}.ml-page .pt-dir__ft{justify-content:center}.ml-page .pt-dir__pg{margin:0}}
/* §6 · the level legend redone. Option A: a three-step scale, one step under each column */
.ml-page .pt-lvs{margin-top:8px}
.ml-page .pt-lvs__l{display:flex;align-items:center;gap:12px;margin:0 0 12px;font-size:12.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#535c73}
.ml-page .pt-lvs__l::after{content:"";flex:1;height:1px;background:#d9e3ed}
.ml-page .pt-lvs__s{position:relative;display:flex;align-items:center;gap:14px;margin:0;padding:14px 18px;border-radius:12px;font-size:15px;line-height:1.45;color:#37405b}
.ml-page .pt-lvs__s::before{display:none}
.ml-page .pt-lvs__s--f{background:#d3e6f6}.ml-page .pt-lvs__s--i{background:#e4e8c6}.ml-page .pt-lvs__s--a{background:#f6dccd}
.ml-page .pt-lvs__s strong{display:block;font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:17px;font-weight:700;line-height:1.25}
.ml-page .pt-lvs__s--f strong{color:#0d4f86}.ml-page .pt-lvs__s--i strong{color:#4c5a14}.ml-page .pt-lvs__s--a strong{color:#97391a}
.ml-page .pt-lvs__n{display:grid;place-items:center;flex:none;width:34px;height:34px;border-radius:50%;background:#fff;font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:16px;font-weight:800;color:#032949}
.ml-page .pt-lvs__s:not(:last-child)::after{content:"";position:absolute;z-index:1;top:50%;right:-13px;width:10px;height:10px;border-top:2px solid #8a97a8;border-right:2px solid #8a97a8;transform:translateY(-50%) rotate(45deg)}
@container klw (max-width:640px){.ml-page .pt-lvs__s:not(:last-child)::after{display:none}}
/* option B: no legend; each column's level pill carries its line */
.ml-page .pt-paths--b .pt-path__lv small{display:block;margin-top:8px;font-size:14px;font-weight:600;line-height:1.4;color:#37405b}
/* §8 · the outcomes head: the icon beside the title and its line, both left-aligned */
.ml-page .pt-outc__h{display:flex;align-items:center;gap:14px;margin:0 0 10px}
.ml-page .pt-outc__h h3{margin:0}
.ml-page .pt-outc__h .pt-outc__p{margin:2px 0 0;font-size:14.5px;line-height:1.4;color:#535c73}
/* §10 · every numbered use takes two lines, in every card */
.ml-page .pt-appa ol li>span:last-child{min-height:3em}
@container klw (max-width:1100px){.ml-page .pt-appa{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:900px){.ml-page .pt-appa ol li>span:last-child{min-height:4.5em}}
@container klw (max-width:640px){.ml-page .pt-appa{grid-template-columns:minmax(0,1fr)}.ml-page .pt-appa ol li>span:last-child{min-height:3em}}
@container klw (max-width:500px){.ml-page .pt-appa ol li>span:last-child{min-height:4.5em}}
@container klw (max-width:340px){.ml-page .pt-appa ol li>span:last-child{min-height:6em}}
/* §12 · the six promises, each two lines */
.ml-page .pt-dlx li>span{min-height:3em}
/* §21 · no points list; the four service points across the content width, equal, as the hero's glass chips */
.ml-page .pt-cta__in>.pt-serv{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;max-width:none;margin:36px 0 0;padding:0;border-top:0}
.ml-page .pt-serv li,.ml-page .pt-serv li:first-child,.ml-page .pt-serv li+li{display:flex;align-items:center;gap:12px;min-width:0;padding:16px 20px;border:1px solid rgba(214,229,242,.25);border-radius:10px;background:rgba(0,26,51,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);font-size:16px;font-weight:600;line-height:1.35;color:#fff}
@container klw (max-width:1000px){.ml-page .pt-cta__in>.pt-serv{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:420px){.ml-page .pt-cta__in>.pt-serv{grid-template-columns:minmax(0,1fr)}}
/* ---------------------------------------------------------------- Tweaks 3 follow-up (user, 2026-12-08: a 4-point list; review-notes.md) */
/* 1 · card bands with rounded corners (U38 as changed today), still on the content width */
.ml-page .pt-band,.ml-page .pt-band.klw-gband{border-radius:16px!important;overflow:hidden}
/* 3 · the ways strip redone. Option A: five cards, the heading and the button above them */
.ml-page .pt-wa{margin-top:16px}
.ml-page .pt-wa__h{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 24px;margin:0 0 16px}
.ml-page .pt-wa__h h3{margin:0;font-size:clamp(22px,2cqw,28px);line-height:1.2;color:#032949}
.ml-page .pt-wa__l{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.ml-page .pt-wa__l>li{position:relative;margin:0;padding:20px 18px;border-top:4px solid var(--c)}
.ml-page .pt-wa__l>li::before,.ml-page .pt-wb__l>li::before,.ml-page .pt-wc__l>li::before{display:none}
.ml-page .pt-wa__n{position:absolute;top:16px;right:18px;font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:22px;font-weight:800;line-height:1;color:color-mix(in srgb,var(--c) 45%,#fff)}
.ml-page .pt-wa h4,.ml-page .pt-wb h4,.ml-page .pt-wc h4{margin:14px 0 6px;font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:19px;font-weight:700;line-height:1.25;color:#032949}
.ml-page .pt-wa p,.ml-page .pt-wb__l p{margin:0;font-size:15px;line-height:1.5;color:#535c73}
@container klw (max-width:1100px){.ml-page .pt-wa__l{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .pt-wa__l>li:last-child{grid-column:1/-1}}
@container klw (max-width:560px){.ml-page .pt-wa__l{grid-template-columns:minmax(0,1fr)}}
/* option B: a stepper, five numbered steps on one line, the button under them */
.ml-page .pt-wb{margin-top:16px;padding:24px 28px 28px}
.ml-page .pt-wb__t{margin:0 0 20px;font-size:12.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;text-align:center;color:#535c73}
.ml-page .pt-wb__l{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:20px;margin:0;padding:0;list-style:none}
.ml-page .pt-wb__l::after{content:"";position:absolute;z-index:0;left:10%;right:10%;top:31px;height:3px;border-radius:3px;background:linear-gradient(90deg,#c4542c,#1870bc,#687c2c,#c08c1c,#008880)}
.ml-page .pt-wb__l>li{position:relative;z-index:1;margin:0;text-align:center}
.ml-page .pt-wb__c{position:relative;display:inline-grid;place-items:center;width:64px;height:64px;border-radius:50%;background:var(--c);box-shadow:0 0 0 6px #fff,0 10px 20px -10px var(--c)}
.ml-page .pt-wb__c i{position:absolute;top:-4px;right:-6px;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:#032949;font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:13px;font-style:normal;font-weight:800;color:#fff}
.ml-page .pt-wb__b{margin:24px 0 0;text-align:center}
@container klw (max-width:900px){.ml-page .pt-wb__l{grid-template-columns:minmax(0,1fr);gap:16px}
 .ml-page .pt-wb__l::after{left:31px;right:auto;top:32px;bottom:32px;width:3px;height:auto;background:linear-gradient(180deg,#c4542c,#1870bc,#687c2c,#c08c1c,#008880)}
 .ml-page .pt-wb__l>li{display:grid;grid-template-columns:64px minmax(0,1fr);column-gap:16px;text-align:left}
 .ml-page .pt-wb__c{grid-row:span 2}.ml-page .pt-wb h4{margin:6px 0 4px}.ml-page .pt-wb{padding:20px 18px}}
/* option C: a navy panel, the heading and the button left, the five ways as rows right */
.ml-page .pt-wc{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:24px 40px;align-items:center;margin-top:16px;padding:32px;border-radius:16px;background:linear-gradient(105deg,#001a33 0,#002444 52%,#0b3d6b 100%);color:#fff}
.ml-page .pt-wc .klw-eyebrow{color:#f2b94b}.ml-page .pt-wc .klw-eyebrow::before{background:#f2b94b}
.ml-page .pt-wc__h h3{margin:0;font-size:clamp(24px,2.4cqw,32px);line-height:1.15;color:#fff}
.ml-page .pt-wc__h>p:not(.klw-eyebrow){margin:12px 0 20px;font-size:16px;line-height:1.55;color:#d6e2ee}
.ml-page .pt-wc__l{display:grid;gap:10px;margin:0;padding:0;list-style:none}
.ml-page .pt-wc__l>li{display:flex;align-items:center;gap:16px;margin:0;padding:12px 16px;border:1px solid rgba(214,229,242,.2);border-left:3px solid var(--c);border-radius:12px;background:rgba(255,255,255,.06)}
.ml-page .pt-wc h4{margin:0 0 2px;color:#fff}
.ml-page .pt-wc__l p{margin:0;font-size:15px;line-height:1.45;color:#d6e2ee}
@container klw (max-width:900px){.ml-page .pt-wc{grid-template-columns:minmax(0,1fr);padding:24px 18px}}
/* 4 · the global KTI footer in the page (the theme's one-line footer hidden on this page) */
.ml-page{--bf:Inter,system-ui,sans-serif;--hf:"Bricolage Grotesque",Inter,sans-serif;--n:#032949}
.ml-page .ml-footer{border-top:1px solid #e3e3e3}
.ml-page .ml-footer ul{margin:0;padding:0;list-style:none}
.ml-page .ml-footer li::before{display:none}
.ml-page .ml-fcol h3{color:#032949}
@container (max-width:960px){.ml-page .ml-fgrid{column-gap:32px}}
"""

JS = r"""<script>
(function(){
if(window.mlInit)return;window.mlInit=1;
var faqs=document.querySelectorAll('.ml-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.ml-page a[href^="#ml-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});});
/* the applications tabs (Tweaks 2, option B): click or arrow keys */
[].forEach.call(document.querySelectorAll('.ml-page .pt-appb'),function(w){var ts=[].slice.call(w.querySelectorAll('[role=tab]'));
 function sel(t){ts.forEach(function(x){var on=x===t;x.classList.toggle('is-on',on);x.setAttribute('aria-selected',on?'true':'false');x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on;});}
 ts.forEach(function(t,i){t.addEventListener('click',function(){sel(t);});t.addEventListener('keydown',function(e){var d=(e.key==='ArrowDown'||e.key==='ArrowRight')?1:(e.key==='ArrowUp'||e.key==='ArrowLeft')?-1:0;if(!d)return;e.preventDefault();var n=ts[(i+d+ts.length)%ts.length];n.focus();sel(n);});});});
/* the course directory (Tweaks 2): area · level · search, then pages of 10 (6 when the list is one column) */
var dir=document.querySelector('.ml-page .pt-dir');if(!dir)return;
var list=dir.querySelector('.pt-dir__list'),items=[].slice.call(list.children),as=[].slice.call(dir.querySelectorAll('.pt-dir__a')),ls=[].slice.call(dir.querySelectorAll('.pt-dir__lv button')),
 q=dir.querySelector('.pt-dir__q'),cnt=dir.querySelector('.pt-dir__cnt'),empty=dir.querySelector('.pt-dir__empty'),pp=dir.querySelector('.pt-dir__pp'),pg=dir.querySelector('.pt-dir__pg'),
 pv=dir.querySelector('.pt-dir__prev'),nx=dir.querySelector('.pt-dir__next'),cat='all',lv='all',page=0,hits=items;
function per(){return getComputedStyle(list).gridTemplateColumns.split(' ').length>1?10:6;}
function show(){var n=per(),tot=Math.max(1,Math.ceil(hits.length/n));page=Math.max(0,Math.min(page,tot-1));
 items.forEach(function(li){li.hidden=true;});hits.slice(page*n,page*n+n).forEach(function(li){li.hidden=false;});
 pp.innerHTML='';for(var i=0;i<tot;i++){var b=document.createElement('button');b.type='button';b.textContent=i+1;b.setAttribute('aria-label','Page '+(i+1));
  if(i===page){b.className='is-on';b.setAttribute('aria-current','page');}b.setAttribute('data-p',i);b.addEventListener('click',function(){go(+this.getAttribute('data-p'));});pp.appendChild(b);}
 pv.disabled=page===0;nx.disabled=page>=tot-1;pg.hidden=tot<2;}
function go(i){page=i;show();var top=dir.getBoundingClientRect().top;if(top<0){var bar=document.getElementById('wpadminbar');window.scrollTo({top:top+window.pageYOffset-(bar?bar.offsetHeight:0)-16,behavior:'smooth'});}}
function apply(){var t=(q.value||'').toLowerCase().trim();
 hits=items.filter(function(li){return (cat==='all'||li.getAttribute('data-cat')===cat)&&(lv==='all'||li.getAttribute('data-lv')===lv)&&(!t||li.textContent.toLowerCase().indexOf(t)!==-1);});
 page=0;cnt.textContent=hits.length;empty.hidden=hits.length!==0;
 as.forEach(function(b){var on=b.getAttribute('data-cat')===cat;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});
 ls.forEach(function(b){var on=b.getAttribute('data-lv')===lv;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});show();}
as.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');apply();});});
ls.forEach(function(b){b.addEventListener('click',function(){lv=b.getAttribute('data-lv');apply();});});
q.addEventListener('input',apply);q.form.addEventListener('submit',function(e){e.preventDefault();apply();});
dir.querySelector('.pt-dir__reset').addEventListener('click',function(){q.value='';cat='all';lv='all';apply();});
pv.addEventListener('click',function(){go(page-1);});nx.addEventListener('click',function(){go(page+1);});
var lastPer=per();window.addEventListener('resize',function(){var p=per();if(p!==lastPer){lastPer=p;page=0;show();}});
apply();
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n')
# Tweaks 2 (user: "Find better typography"): Bricolage Grotesque (headings, card titles, numbers) + Inter (text)
# the smootherstep fade (U27): transparent at 0, solid at 55% of the photo's width
MASK = ("transparent 0,rgba(0,0,0,.004) 4.2%,rgba(0,0,0,.029) 8.5%,rgba(0,0,0,.084) 12.7%,rgba(0,0,0,.173) 16.9%,rgba(0,0,0,.291) 21.2%,"
        "rgba(0,0,0,.428) 25.4%,rgba(0,0,0,.572) 29.6%,rgba(0,0,0,.709) 33.8%,rgba(0,0,0,.827) 38.1%,rgba(0,0,0,.916) 42.3%,rgba(0,0,0,.972) 46.5%,"
        "rgba(0,0,0,.996) 50.8%,#000 55%")
CSS = (REFCSS + NG + ca.css(".ml-page") + ks.footer_css("ml", accent="#C4542C")
       + "body:has(.ml-page) #colophon{display:none!important}\n").replace("__TILE__", TILE).replace("__MASK__", MASK)   # + the Style D banner CSS (Tweaks 2)
assert "__TILE__" not in CSS and "__MASK__" not in CSS, "a placeholder left in the CSS"

# ---------------------------------------------------------------- write: ONE html widget (no form: kti.elEncode takes a page without markers as one HTML widget)
page = FONTS + f"<style>{CSS.strip()}</style>\n" + '<div class="ml-page klw kaf">\n' + "\n".join(H1) + "\n" + FOOT + "\n</div>\n" + JS + "\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|Afghanistan", body), "placeholder or reference text left"
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != COUNTRY]
assert not [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", body, re.I)], [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", body, re.I)]
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in page and "<!--kti:el:" not in page and "ml-enquire" not in page
assert "/contact/" not in body, "the site's /contact/ redirects to a lunch talk page: link /contact-us/"
for a in re.findall(r'<a\b[^>]*href="' + re.escape(CONTACT) + r'"[^>]*>', body):
    assert 'target="_blank"' in a, a
for h in re.findall(r'href="(#[^"]+)"', body):
    assert h[1:] in ids, h
assert "hand" not in re.findall(r'class="[^"]*"', body).__str__(), "no handwritten lines"
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {len(H1)} sections ({', '.join(map(_id, H1))})")

