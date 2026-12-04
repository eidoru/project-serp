#!/usr/bin/env python3
"""Mauritius · Leadership mother page ("Leadership Training Courses in Mauritius", products/motherpages-leadership).

  python3 -I countries/Mauritius/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/mauritius-motherpages-leadership.html

Stage 2, 2026-12-04. Copied from the starter (products/motherpages-leadership/tools/starter-build.py) and changed as the
section map says (approved 2026-12-04, user: "Approve, but don't include forms."):
- the LOOK (user, Intake: "We have to follow the mock-ups but the look and feel is inspired by [the starter] page look."):
  each section's layout from the Mauritius mock-ups (templates/sections/), the starter's finish (the Afghanistan
  reference's design system: fonts, cards, bands, tables, FAQ) recoloured to DESIGN.md's palette: deep green → navy,
  amber → coral, pale greens → pale aqua; the five-colour line under every H2; a light hero;
- the WORDS: the checklist, then the live page 7648's facts (44 courses, 33 places, online & face to face, half a day to
  five days, a reply in less than 1 working day, courses contextualised), then the mock-ups' wording;
- NO enquiry form or section: every enquiry button opens the site's Contact page in a new tab. Elementor: ONE HTML
  widget (no markers), the wrapper with data-site-footer (the site's own footer); check-page.py --no-form.
The names kti_mother reads (P, BIG, NG, FIXED, TV, FONTS, _hex, _out, _hls, recolour_hex, recolour_rgba) stay literal.
"""
import colorsys, os, re, sys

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
CONTACT = SITE + "/contact/"   # every enquiry button: the Contact page, new tab (no form on this page)
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
CITIES = [c.strip() for c in re.search(r":\s*(.+?)\s*\(\d+;", S.field("cities")).group(1).split(",")]
assert len(CITIES) == 33, CITIES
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
PHOTOS = {"IMG-01": ("2026/11/mauritius_corporate_hero.webp", 22282, 1672, 941),                         # hero
          "IMG-02": ("2026/11/sunlit_waterfront_business_meeting_in_mauritius.webp", 22293, 1672, 941),  # §11 local
          "IMG-03": ("2026/11/mauritius_standing_team_1920x1080.webp", 22279, 1920, 1080),              # §17 card 1
          "IMG-04": ("2026/11/mauritius_lagoonboard_meeting.webp", 22289, 1672, 941),                   # §17 card 2
          "IMG-05": ("2026/11/tropical_resort_business_meeting.webp", 22290, 1672, 941),                # §17 card 3
          "BG-01": ("2026/11/mauritius_waterfront_scenery_1920x1080.webp", 22281, 1920, 1080)}         # §21 CTA
# §16: the knowlesti.sg reviewers' logos (DOMAIN.md → Reviews: on the Customized page 22194), 200×200
LOGO = {"Singapore Institute of Management": ("2026/11/singapore-institute-of-management_Logo.webp", 22276),
        "Global PSA": ("2026/11/Global-PSA_Logo.webp", 22275), "FrieslandCampina": ("2026/11/FrieslandCampina_Logo.webp", 22274)}


def pic(slot, pos="center", hero=False):
    """A photo slot (D11: a 1×1 GIF on phones, so it is not downloaded there). Stand-in: data-standin."""
    src, mid, w, h = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="klw-img" src="{UP}{src}" alt="" data-standin="{mid}" '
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


# tone names (DESIGN.md → ROT: teal · coral · indigo · green · sky · orange) → the colour variables (set in NG's Mauritius layer)
TV = {"teal": "teal", "coral": "red", "indigo": "purple", "green": "green", "lime": "green", "sky": "mublue", "orange": "orange", "amber": "orange"}
def cv(t):
    return f' style="--c:var(--{TV[t]})"'
def gic(icon, t, size=24):
    return f'<span class="klw-gic"{cv(t)}>{I(icon, size)}</span>'
def two(a, b):
    return f'{a} <span class="klw-grad">{b}</span>'
def head(eye, h2, lead=None):
    return (f'<div class="klw-head"><p class="klw-eyebrow">{eye}</p><h2>{h2}</h2>'
            + (f'<p class="klw-lead">{lead}</p>' if lead else "") + "</div>")
def tag(text, t):
    return f'<span class="klw-tag"{cv(t)}>{text}</span>'
def link(href, text, cls, tone=None):
    a = ext(href, text, cls)
    return a.replace("<a ", f"<a{cv(tone)} ", 1) if tone else a
def gband(icon, title, line, text, href):
    label = f'{text} {I("arrow", 18)}'
    a = f'<a class="klw-gband__btn" href="{href}">{label}</a>' if href.startswith("#") else ext(href, label, "klw-gband__btn")
    return (f'<div class="klw-gband"><div class="klw-gband__in"><span class="klw-gband__ic">{I(icon, 28)}</span>'
            f'<span class="klw-gband__t"><b>{title}</b>{line}</span>{a}</div></div>')
def mic(icon, t, size=24):
    """the mock-ups' icon tile: the glyph in its colour on a soft tint of it"""
    return f'<span class="mu-ic" style="--c:var(--{TV[t]});--s:{round(size * 1.9)}px">{I(icon, size)}</span>'

H1, H2 = [], []
H = H1
def sec(sid, body, cls="klw-sec", wrap=True):
    H.append(f'<section id="ml-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ §1 HERO: the mock-up's light hero (copy left, photo right, 4 tiles below)
htiles = [("cap", "teal", f"{N} courses", f"in {len(AREAS)} capability areas"), ("chart", "indigo", "All levels", "Foundation to Advanced"),
          ("monitor", "sky", "3 formats", "Onsite / Virtual / Blended"), ("users", "green", "Customised", "to your organisation")]
sec("hero", f'''<div class="klw-wrap"><div class="mu-hero__top"><div class="mu-hero__ph" data-img="IMG-01">{pic("IMG-01", "62% 40%", hero=True)}</div>
<div class="mu-hero__copy"><p class="klw-eyebrow">Leadership development for Mauritian organisations</p>
<h1 id="ml-h1"><span class="ml-l">Leadership Training</span> <span class="ml-l">Courses in {COUNTRY}</span></h1><span class="mu-line5" aria-hidden="true"></span>
<p class="mu-hero__sub">Build better leaders. Drive real business results.</p>
<p class="mu-hero__p">Practical leadership training for organisations in {COUNTRY} that helps current and emerging leaders build confidence, improve performance and lead teams effectively, available both online and face to face.</p>
<div class="mu-btns"><a class="mu-btn mu-btn--fill" href="#ml-catalogue">Browse all courses</a>{ext(CONTACT, "Help me choose a course", "mu-btn mu-btn--line")}</div></div></div>
<ul class="mu-htiles">{"".join(f'<li{cv(t)}><span class="mu-htiles__ic">{I(i, 26)}</span><span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in htiles)}</ul></div>''',
    "klw-sec mu-hero", wrap=False)

# ================================================================ §2 WHAT IS: copy left · 2×2 capability cards right · the 6 facts as one strip · the course-count link (Tweaks 1)
caps = [("compass", "teal", "Lead yourself", "Build self-awareness, discipline and personal effectiveness."),
        ("users", "coral", "Lead a team", "Communicate, delegate and create high-performing teams."),
        ("sprout", "indigo", "Develop others", "Coach, give feedback and grow future leaders."),
        ("cycle", "green", "Lead change", "Inspire, align and sustain change in a complex environment.")]
facts = [("target", "coral", "Best for", "Managers, team leaders, high potentials and senior leaders."),
         ("trophy", "orange", "Common goals", "Build leadership capability, drive performance and grow talent."),
         ("chart", "teal", "Learning levels", "Foundation, Intermediate and Advanced."),
         ("cal", "indigo", "Typical duration", "Half a day to 5 days, depending on the course."),
         ("monitor", "sky", "Delivery options", f"Onsite in {COUNTRY}, virtual (live online) or blended."),
         ("gear", "green", "Customisation", "Tailored to your industry, strategy and team’s needs.")]
sec("what", head("Build capability, not just knowledge", "What is leadership training for organisations?")
    + f'''<div class="mu-what"><div class="mu-what__txt">
<p>Leadership training for organisations develops the mindsets, skills and practical tools that help people lead themselves, lead others and deliver results.</p>
<p>It builds confident, capable leaders at every level, from new managers to senior leaders, so your organisation can grow, adapt and perform in a changing business environment.</p>
<p>Our leadership courses are practical, business-focused and designed for the realities of organisations in {COUNTRY}, with approaches that are relevant, applicable and sustainable.</p></div>
<ul class="mu-caps">{"".join(f'<li class="klw-card"{cv(t)}><span class="mu-caps__top">{mic(i, t, 24)}<span class="mu-caps__n">{k + 1:02d}</span></span><h3>{a}</h3><p>{b}</p></li>' for k, (i, t, a, b) in enumerate(caps))}</ul></div>
<ul class="mu-facts klw-card">{"".join(f'<li{cv(t)}>{mic(i, t, 20)}<b>{a}</b><span>{b}</span></li>' for i, t, a, b in facts)}</ul>
<p class="mu-avail"><a href="#ml-catalogue">{I("book", 20)}<span><b>Available courses:</b> {N} courses across {len(AREAS)} capability areas</span>{I("arrow", 18)}</a></p>''')

# ================================================================ §3 PROBLEMS: 6 horizontal cards (icon tile · tag · problem · line · a real course)
probs = [("users", "teal", "New managers", "New managers lack confidence.", "Build the essential leadership skills to lead with confidence and clarity.", "Leadership Skills for New Managers"),
         ("target", "coral", "Team performance", "We need better accountability across our teams.", "Create ownership, follow-through and a higher-performance culture.", "Leading High-Performance Teams"),
         ("msgs", "indigo", "People development", "Our managers need to be better coaches.", "Learn practical coaching skills to develop people and bring out their best.", "Coaching and Mentoring Skills"),
         ("cycle", "orange", "Change & transformation", "We’re going through change and need stronger leadership.", "Equip leaders to lead through change with confidence, clarity and resilience.", "Change Management and Leadership"),
         ("msg", "sky", "Communication & influence", "There are gaps in communication and influence.", "Build the communication, influencing and stakeholder skills to get things done.", "Leadership and Influence"),
         ("crown", "green", "Strategic leadership", "We need to strengthen our leadership at a strategic level.", "Develop strategic thinking, decision-making and the ability to lead for long-term success.", "Strategic Leadership")]
def prob(i, t, g, p, l, c):
    return (f'<li class="klw-card mu-prob"{cv(t)}>{mic(i, t, 30)}{tag(g, t)}<h3>{p}</h3><p>{l}</p>'
            + ext(C(c)["url"], f'{c} {I("arrow", 16)}', "klw-link mu-prob__go") + "</li>")
sec("problems", head("Start with the leadership problem", "What are you trying to fix in your team?")
    + '<ul class="klw-g3 mu-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("compass", "Not sure which course is right?", "Tell us your goals, team challenges and priorities, and we’ll recommend the best fit for your organisation.", "Get a recommendation", CONTACT),
    "klw-sec klw-sec--tint")

# ================================================================ §4 FEATURED: 6 cards, the mock-up's tags and audiences, real courses and levels
feat = [("teal", "Leadership essentials", "Foundations of Leadership", "New & aspiring managers", "found"),
        ("coral", "Leadership identity", "Building Your Leadership Identity", "Managers & team leaders", None),
        ("green", "Change & transformation", "Change Management and Leadership", "Managers & change leaders", "change"),
        ("indigo", "People development", "Coaching and Mentoring Skills", "Team leaders & people managers", "coach"),
        ("sky", "Leadership communication", "Leadership Communication", "Managers across functions", "comm"),
        ("orange", "Strategic leadership", "Strategic Leadership", "Senior managers & executives", "strat")]
# Tweaks 2 (user, 2026-12-04: "overfitting … Nigeria, Seychelles and Mauritius now seem to have very similar sections"): the
# mock-up's light card (a large tinted icon tile, tag, title, line; audience | level under a rule; View course), not
# Nigeria's navy-banner card. Five rows shared across a row (subgrid, U14).
FICON = {"found": "flag", None: "fingerprint", "change": "cycle", "coach": "msgs", "comm": "msg", "strat": "crown"}
def fcard(t, g, c, a, big):
    inner = (f'{mic(FICON[big], t, 34)}<span class="klw-tag"{cv(t)}>{g}</span><b class="mu-fc__t">{c}</b><small class="mu-fc__l">{C(c)["line"]}</small>'
             f'<span class="mu-fc__m"><span>{I("users", 17)}{a}</span><span>{I("chart", 17)}{C(c)["level"]} level</span></span>'
             f'<span class="mu-fc__go">View course {I("arrow", 16)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card mu-fc", t) + "</li>"
sec("featured", head("Popular with organisations", "Featured leadership courses",
        "Build essential leadership skills, develop your leadership style and lead change with confidence in today’s dynamic business environment.")
    + '<ul class="mu-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ §5 CATALOGUE: the mock-up's accordion (one row per area; the first open, one at a time)
AREA_IC = [("flag", "teal"), ("heart", "coral"), ("users", "indigo"), ("msg", "green"), ("share", "sky"), ("compass", "orange"),
           ("cycle", "teal"), ("gear", "coral"), ("building", "indigo")]   # one per area of course-catalogue.md
assert len(AREA_IC) == len(AREAS), len(AREAS)
def ccourse(c, i, t):
    return ("<li>" + ext(c["url"], f'{mic(i, t, 20)}<span class="mu-cc__t"><b>{c["name"]}</b><small>{c["line"]}</small></span><em>View course {I("arrow", 16)}</em>',
                         "klw-card mu-cc").replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}"{cv(t)} ', 1) + "</li>")
acc = "".join(f'''<div class="mu-acc__it{" is-open" if k == 0 else ""}"{cv(t)}><h3 class="mu-acc__hh"><button type="button" class="mu-acc__h" aria-expanded="{"true" if k == 0 else "false"}" aria-controls="ml-area{k + 1}">{mic(i, t, 24)}<span class="mu-acc__t"><b>{a["name"]}</b><small>{a["line"]}</small></span><span class="mu-acc__n">{len(a["courses"])} courses</span><span class="mu-acc__chev">{I("chev", 20)}</span></button></h3>
<div class="mu-acc__p" id="ml-area{k + 1}" role="region"{"" if k == 0 else " hidden"}><ul class="mu-acc__g">{"".join(ccourse(c, i, t) for c in a["courses"])}</ul></div></div>'''
              for k, (a, (i, t)) in enumerate(zip(AREAS, AREA_IC)))
sec("catalogue", head("Our complete leadership course list", "Browse all leadership courses",
        f"Explore our full range of {N} leadership training courses, organised by focus area, and find the right programme for your goals and team.")
    + f'<div class="mu-acc">{acc}</div>', "klw-sec klw-sec--tint")

# ================================================================ §6 PATHWAYS: 3 paths (3 numbered real courses each, level chips) + the level guide
paths = [("users", "teal", "Foundation path", "New managers", "For new managers and high-potential team members stepping into a leadership role.",
          ["Foundations of Leadership", "Leadership Skills for New Managers", "Building Your Leadership Identity"]),
         ("users", "coral", "Development path", "Experienced managers", "For managers with leadership experience who want to strengthen their impact, lead change and drive higher performance.",
          ["Leadership Communication", "Coaching and Mentoring Skills", "Change Management and Leadership"]),
         ("crown", "indigo", "Executive path", "Senior leaders and executives", "For senior leaders and executives who want to lead at a strategic level, drive transformation and create long-term value.",
          ["Strategic Leadership", "Transformational Leadership", "Adaptive Leadership"])]
LV = {"Foundation": "f", "Intermediate": "i", "Advanced": "a"}
def lvchip(lv):
    return f'<span class="mu-lv mu-lv--{LV[lv]}">{lv}</span>'
def path(i, t, tg, nm, d, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="klw-num">{k + 1}</span><span class="mu-pc">{c}</span>{lvchip(C(c)["level"])}') + "</li>" for k, c in enumerate(cs))
    return (f'<li class="klw-card klw-path"{cv(t)}><div class="klw-path__top"><span class="klw-path__ic">{I(i, 34)}</span><div>{tag(tg, t)}<h3>{nm}</h3><p>{d}</p></div></div>'
            f'<p class="klw-path__h">Recommended 3-step course pathway</p><ol>{ol}</ol></li>')
guide = [("Foundation", "Build core knowledge and essential skills."), ("Intermediate", "Deepen your capability and apply skills in practice."),
         ("Advanced", "Lead at a strategic level, solve complex challenges and drive impact.")]
sec("pathways", head("A path for every leadership stage", "Who it’s for and where to start",
        "Choose the pathway that fits your leadership experience, follow a practical 3-step course journey and build your capability at the right level.")
    + '<ul class="klw-g3">' + "".join(path(*p) for p in paths) + "</ul>"
    + '<div class="mu-lguide klw-card"><b class="mu-lguide__h">Course level guide</b>' + "".join(f"<span>{lvchip(a)}<span>{b}</span></span>" for a, b in guide) + "</div>")

# ================================================================ §7 COMPARE: the mock-up's table (phones: 4 stacked cards)
cmp = [("cap", "teal", "Foundations of Leadership", "When you’re new to leadership or want to strengthen core leadership skills.", "Build essential leadership mindset, skills and behaviours.", "New and emerging leaders across all industries."),
       ("flag", "coral", "Building Your Leadership Identity", "When you want to lead with greater confidence, purpose and authenticity.", "Clarify your leadership style, values and impact.", "Experienced professionals stepping into greater leadership responsibility."),
       ("users", "indigo", "Delegation and Empowerment", "When you need to get more done through others and develop a more capable team.", "Build trust, delegate effectively and empower team members.", "Team leaders and managers who want to build a more autonomous, high-performing team."),
       ("crown", "green", "Strategic Leadership", "When you’re leading larger teams, driving change or shaping long-term direction.", "Develop a strategic perspective to lead growth and performance.", "Senior leaders, department heads and high-potential leaders preparing for broader impact.")]
# Tweaks 3 (user, 2026-12-04: "Redesign 'Compare popular courses'"): the table goes; 3 options on the draft, one under the
# other (PIPELINE → a redesign item), the next round keeps the pick.
# A: four course cards side by side (a tinted head, three labelled blocks; rows shared, U14)
# B: the cards under a level track (Foundation · Intermediate · Advanced spanning their courses)
# C: one strip per course (the table turned: a course per row, the three answers across)
CQ = [("When to choose", "target"), ("Main purpose", "layers"), ("Best for", "users")]
def opt(k, lab):
    return f'<p class="mu-opt">Option {k} · {lab}</p>'
def cA(i, t, c, w, pu, b):
    blocks = "".join(f'<span class="mu-cA__q"><small>{q}</small>{v}</span>' for (q, _), v in zip(CQ, (w, pu, b)))
    inner = (f'<span class="mu-cA__h">{lvchip(C(c)["level"])}<b>{c}</b></span>{blocks}<span class="mu-cA__go">View course {I("arrow", 16)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card mu-cA", t) + "</li>"
def cB(i, t, c, w, pu, b):
    inner = (f'{mic(i, t, 24)}<b class="mu-cB__t">{c}</b><span class="mu-cB__lv">{lvchip(C(c)["level"])}</span>'
             f'<span class="mu-cB__w"><small>Choose it when</small>{w[0].lower() + w[1:]}</span>'
             + "".join(f'<span class="mu-cB__r">{I(ic, 16)}<span><strong>{q}:</strong> {v}</span></span>' for (q, ic), v in zip(CQ[1:], (pu, b)))
             + f'<span class="mu-cB__go">View course {I("arrow", 16)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card mu-cB", t) + "</li>"
def track():
    segs, k = [], 0
    while k < len(cmp):
        lv = C(cmp[k][2])["level"]; n = 1
        while k + n < len(cmp) and C(cmp[k + n][2])["level"] == lv: n += 1
        segs.append(f'<span class="mu-trk__s mu-trk__s--{LV[lv]}" style="grid-column:span {n}"><b>{lv}</b></span>'); k += n
    return '<div class="mu-trk" aria-hidden="true">' + "".join(segs) + "</div>"
def cC(i, t, c, w, pu, b):
    cells = "".join(f'<span class="mu-cC__v"><small>{q}</small>{v}</span>' for (q, _), v in zip(CQ, (w, pu, b)))
    inner = (f'<span class="mu-cC__h"><b>{c}</b>{lvchip(C(c)["level"])}</span>{cells}<span class="mu-cC__go" aria-hidden="true">{I("arrow", 18)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card mu-cC", t) + "</li>"
sec("compare", head("Shortlist with confidence", "Compare popular courses",
        f"Explore four of our most sought-after leadership training courses in {COUNTRY} and find the right fit for your goals.")
    + opt("A", "course cards side by side") + '<ul class="mu-cAs">' + "".join(cA(*c) for c in cmp) + "</ul>"
    + opt("B", "on the level track") + track() + '<ul class="mu-cBs">' + "".join(cB(*c) for c in cmp) + "</ul>"
    + opt("C", "one strip per course") + '<div class="mu-cC__lab" aria-hidden="true"><span>Course</span>' + "".join(f"<span>{q}</span>" for q, _ in CQ) + "</div>"
    + '<ul class="mu-cCs">' + "".join(cC(*c) for c in cmp) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §8 JOURNEY: 5 steps (one row each, U26) + outcomes
steps = [("list", "teal", "Clarify needs", "Define your leadership goals, challenges and focus areas."),
         ("book", "coral", "Learn core concepts", "Build a strong foundation with practical, proven leadership frameworks."),
         ("gear", "indigo", "Build practical skills", "Develop and practise key leadership skills through real-world exercises and scenarios."),
         ("monitor", "green", "Apply at work", "Put what you learn into action on real team and business priorities."),
         ("trend", "sky", "Review and grow", "Reflect on progress and plan your next development steps.")]
outcomes = ["Lead with greater confidence and clarity", "Communicate and collaborate more effectively", "Build a more engaged and capable team",
            "Make better, faster decisions", "Drive higher performance", f"Continue to grow as a leader in {COUNTRY}"]
# Tweaks 2 (user: less like Nigeria): the mock-up's five numbered step cards across, chevrons between (not Nigeria's
# rows); the outcomes as one card under them, its ticks in three columns (U26: five cards beside the outcomes would be too narrow)
st = [f'<li class="klw-card mu-jy"{cv(t)}><span class="mu-jy__n">{k + 1}</span>{mic(i, t, 30)}<h3>{nm}</h3><p>{d}</p>'
      + (f'<span class="mu-jy__chev" aria-hidden="true">{I("chevr", 18)}</span>' if k < len(steps) - 1 else "") + "</li>"
      for k, (i, t, nm, d) in enumerate(steps)]
sec("journey", head("From learning to leading", "A practical leadership development journey",
        "A structured, step-by-step journey that turns leadership learning into action at work.")
    + f'<ol class="mu-jys">{"".join(st)}</ol><div class="klw-card mu-jo"><div class="mu-jo__h">{mic("target", "teal", 26)}<span><h3>Outcomes</h3><p>What the training aims for</p></span></div><ul>'
    + "".join(f'<li><span class="klw-tick">{I("check", 14)}</span>{o}</li>' for o in outcomes) + "</ul></div>")

# ================================================================ §9 SKILLS: 6 cards in a row (level chip · icon · title · line · link) + the knowledge-to-capability band
skills = [("flag", "teal", "Foundation", "Self-leadership", "Build self-awareness, resilience and the mindset to lead well."),
          ("msgs", "coral", "Foundation", "Communication and interpersonal skills", "Strengthen how you communicate, build trust and work with others."),
          ("clock", "indigo", "Intermediate", "Professional productivity", "Manage time, priorities and workload to stay focused and deliver results."),
          ("users", "green", "Intermediate", "Leadership and people management", "Lead, motivate and develop people to achieve shared goals."),
          ("layers", "sky", "Advanced", "Business and project skills", "Build business acumen, solve problems and lead projects effectively."),
          ("cycle", "orange", "Advanced", "Continuous development", "Keep building your leadership skills and adapt to new challenges.")]
sec("skills", head("The capabilities behind effective leadership", "Key leadership skills & capabilities",
        f"Build a well-rounded leadership capability set with practical, business-relevant training for today’s workplace in {COUNTRY}.")
    + '<ul class="mu-skills">' + "".join(f'<li class="klw-card mu-skill"{cv(t)}>{lvchip(lv)}{mic(i, t, 30)}<h3>{nm}</h3><p>{d}</p><a class="klw-link" href="#ml-catalogue">View courses {I("arrow", 16)}</a></li>'
                                       for i, t, lv, nm, d in skills) + "</ul>"
    + gband("chart", "From knowledge to capability.", f"Practical training that builds skills and strengthens performance in {COUNTRY}.", "Explore leadership courses", "#ml-catalogue"),
    "klw-sec klw-sec--tint")

# ================================================================ §10 APPLICATIONS: 6 cards, a tinted head and 4 ticks each
apps = [("users", "teal", "Human resources", ["Lead and coach HR team members", "Drive a positive, high-performance culture", "Manage change and organisational growth", "Build stronger cross-functional partnerships"]),
        ("gear", "coral", "Operations", ["Lead teams for greater efficiency and quality", "Improve collaboration across functions", "Manage operational change and new initiatives", "Build accountability and problem-solving skills"]),
        ("chart", "indigo", "Sales", ["Inspire and motivate the sales team", "Set clear goals and drive consistent performance", "Build team confidence and resilience", "Lead through market changes and new opportunities"]),
        ("headset", "green", "Customer service", ["Lead a customer-focused, service-oriented team", "Handle challenges and escalations effectively", "Build team confidence and a solutions mindset", "Drive a culture of continuous service improvement"]),
        ("layers", "sky", "Finance", ["Lead and develop a high-trust finance team", "Improve cross-department collaboration", "Manage change, such as new systems or processes", "Build business partnering and influence skills"]),
        ("flag", "orange", "Project teams", ["Provide clear direction and keep teams aligned", "Manage stakeholders and expectations", "Lead through complexity and change", "Build collaboration and maintain team momentum"])]
sec("applications", head("Leadership where work actually happens", "Workplace applications: practical impact across your organisation",
        "Our leadership training courses add day-to-day value for teams across every part of your business. Here are examples of how different departments apply what they learn.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-fn mu-fn'{cv(t)}><div class='klw-fn__h'>{mic(i, t, 26)}<h3>{nm}</h3></div><ul>"
                                    + "".join(f"<li>{I('check', 16)}<span>{x}</span></li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps) + "</ul>"
    + gband("msgs", "Discuss your use cases", "Tell us which teams you want to develop, and we’ll show how leadership training applies to their work.", "Discuss your use cases", CONTACT))

# ================================================================ §11 LOCAL: heading + photo left · 4 cards + 2 fact tiles right · the 33 places
local = [("building", "teal", "Real-world examples", "Practical, real-world scenarios and examples drawn from Mauritian workplaces."),
         ("users", "coral", "Leading across cultures", f"Build inclusive, respectful and high-performing teams in {COUNTRY}’s diverse workplace."),
         ("user", "indigo", "Experienced facilitators", "Business-savvy facilitators who know the Mauritian business environment."),
         ("pin", "green", "Regional reach", f"Onsite across {COUNTRY} ({', '.join(['Port Louis', 'Curepipe', 'Quatre Bornes', 'Grand Baie'])} and more) or live online.")]
assert all(x in CITIES for x in ["Port Louis", "Curepipe", "Quatre Bornes", "Grand Baie"])
ltiles = [("layers", "teal", str(N), "leadership courses"), ("pin", "indigo", str(len(CITIES)), f"places across {COUNTRY}")]
PLACES = ["Port Louis", "Beau Bassin-Rose Hill", "Vacoas-Phoenix", "Curepipe", "Quatre Bornes", "Mahebourg", "Grand Baie", "Centre de Flacq",
          "Goodlands", "Flic-en-Flac"]   # Tweaks 1 (user): the 33 places were too many → the 10 main towns + the count
assert all(x in CITIES for x in PLACES)
sec("local", f'''<div class="mu-local__head">{head("Leadership training in Mauritius", f"Built for the {COUNTRY} business context",
        f"Leadership training that understands the realities, opportunities and unique dynamics of doing business in {COUNTRY}.")}</div>
<div class="mu-local"><div class="mu-local__ph" data-img="IMG-02">{pic("IMG-02", "96% 45%")}</div>
<div class="mu-local__r"><ul class="mu-lcards">{"".join(f'<li class="klw-card"{cv(t)}>{mic(i, t, 26)}<span><h3>{a}</h3><p>{b}</p></span></li>' for i, t, a, b in local)}</ul>
<ul class="mu-ltiles">{"".join(f'<li{cv(t)}>{mic(i, t, 26)}<span><b>{a}</b>{b}</span></li>' for i, t, a, b in ltiles)}</ul></div></div>
<div class="mu-places klw-card">{mic("pin", "coral", 20)}<b>Also available in</b><ul>{"".join(f"<li>{x}</li>" for x in PLACES)}<li class="mu-places__more">+ {len(CITIES) - len(PLACES)} more places</li></ul></div>''',
    "klw-sec klw-sec--tint")

# ================================================================ §12 DELIVERY: the 5 steps panel + what you can expect
dsteps = [("target", "teal", "Understand your needs", "Discuss your goals, challenges and team context."),
          ("layers", "coral", "Recommend suitable options", "Suggest the right leadership courses for your objectives."),
          ("gear", "indigo", "Customise if needed", "Tailor the content, examples and activities to your organisation."),
          ("users", "orange", "Deliver the training", "Engaging, practical and interactive sessions: onsite, virtual or blended."),
          ("sprout", "green", "Follow up and support", "Check in on progress and explore next steps for lasting impact.")]
expect = [("Practical and relevant learning", "skills you can apply straight away"), ("Interactive and engaging sessions", "discussions, activities and real business examples"),
          ("Flexible delivery", f"onsite in {COUNTRY}, virtual or blended"), ("Focus on application", "practice aimed at stronger leadership and teamwork"),
          ("Ongoing support", "guidance and recommendations for continued development"), ("A quick reply", "we get back to you in less than 1 working day"),
          ("Clear recommendations", "the right courses and level for each group")]
# Tweaks 2 (user: less like Nigeria): an open timeline on the five-colour line (a ringed icon per step on the line, no
# boxes), not Nigeria's steps panel; phones: the line runs down the left
def dstep(k, i, t, nm, d):
    return (f'<li class="mu-tl"{cv(t)}><span class="mu-tl__dot">{I(i, 26)}</span><small>Step {k + 1}</small><h3>{nm}</h3><p>{d}</p></li>')
sec("delivery", head("A simple, proven process", "How the training is delivered",
        "A simple process that ensures the right training, a great learning experience and practical value for your organisation.")
    + '<ol class="mu-tls">' + "".join(dstep(k, *s) for k, s in enumerate(dsteps)) + "</ol>"
    + f'<div class="klw-expect">{I("checkc", 40)}<b>What you can expect</b><ul>' + "".join(f"<li>{I('check', 18)}<span><strong>{a}</strong> – {b}</span></li>" for a, b in expect) + "</ul></div>")

# ================================================================ §13 FORMATS: the mock-up's table (no prices)
fmts = [("coffee", "teal", "Lunch & learn", "60–90 minutes", "Quick leadership insights and fresh thinking", "ov", "Short, focused, high-impact learning during the workday"),
        ("clock", "indigo", "Half-day", "~3–4 hours", "Targeted skills development on a specific leadership topic", "ovb", "Practical, focused and easy to schedule"),
        ("cal", "coral", "1-day", "~7 hours", "Core leadership skills with hands-on practice", "ovb", "A balanced, practical and immersive learning experience"),
        ("cal", "sky", "2-day", "~14 hours<small>2 consecutive days</small>", "Deeper capability building and behaviour change", "ovb", "More time for application, practice and real-world scenarios"),
        ("layers", "green", "Multi-session", "e.g. 3–6 × 2–3 hours<small>over weeks</small>", "Sustained learning and real-world application", "vb", "Builds and reinforces new leadership habits over time"),
        ("gear", "orange", "Custom pathway", "Flexible<small>e.g. 1 day to multi-phase</small>", "Organisations with specific goals, capability needs or change initiatives", "ovb", "Fully tailored to your context, priorities and team needs")]
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
fh = [("users", "teal", "Programme format"), ("clock", "coral", "Duration"), ("target", "indigo", "Best for"), ("monitor", "sky", "Delivery options"), ("star", "green", "Key benefits")]
def frow(i, t, nm, du, bf, dl, kb_):
    chips = "".join(f'<span class="klw-chip mu-chip mu-chip--{x}">{DEL[x]}</span>' for x in dl)
    return (f'<tr><th><span class="mu-fmt"{cv(t)}>{I(i, 20)}{nm}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips}</td><td data-l="Key benefit"><span class="mu-kb">{I("check", 18)}{kb_}</span></td></tr>')
sec("formats", head("Match the format to the outcome", "Programme formats & duration",
        f"Flexible programme formats to suit your objectives, team availability and business priorities in {COUNTRY}.")
    + '<div class="klw-cmp klw-fmt"><table><thead><tr>' + "".join(f'<th><span><span class="klw-gic"{cv(t)}>{I(i, 20)}</span>{x}</span></th>' for i, t, x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("compass", "Help me choose the right format.", "Not sure which format fits your goals, team or schedule? We’ll help you find the best option for your organisation.", "Get a format recommendation", CONTACT),
    "klw-sec klw-sec--tint")

# ================================================================ §14 STANDARD VS CUSTOMISED
std = ["Core leadership frameworks and proven methodologies", "A structured, practical learning journey", "High-impact tools, models and real-world exercises",
       "A consistent, high-quality learning experience", "Ideal when you need a fast, trusted solution"]
cus = ["Focus areas, examples and case studies relevant to your business", f"Industry, operating context and {COUNTRY} market considerations",
       "Team roles, leadership levels and specific capability gaps", "Organisation goals, culture and current priorities", "The delivery format, duration and learning journey design"]
ways = [("target", "teal", "Contextualise", "Use your real business context and challenges."), ("users", "coral", "Personalise", "Tailor to your people, roles and levels."),
        ("pin", "indigo", "Localise", "Reflect the Mauritian operating environment."), ("share", "green", "Align", "Link to your strategic goals and initiatives."),
        ("chart", "sky", "Measure", "Define relevant outcomes and success measures.")]
def stdbox(title, icon, t, items):
    return (f'<div class="klw-card klw-std__box"{cv(t)}><div class="klw-std__h"><span class="klw-ic">{I(icon, 24)}</span><h3>{title}</h3></div><ul>'
            + "".join(f"<li>{I('check', 20)}{x}</li>" for x in items) + "</ul></div>")
sec("custom", head("Consistency where it matters", "Standard vs customised: which is right for you?",
        f"Choose a proven leadership programme, or tailor the learning to your organisation’s unique goals, challenges and context in {COUNTRY}.")
    + f'<div class="klw-std">{stdbox("What stays standard", "layers", "teal", std)}{stdbox("What we customise", "gear", "coral", cus)}</div>'
    + '<ul class="klw-ways klw-card">' + "".join(f"<li{cv(t)}>{mic(i, t, 24)}<b>{nm}</b>{d}</li>" for i, t, nm, d in ways) + "</ul>"
    + gband("gear", "Need a programme built around your organisation?", f"See how we customise corporate training for teams across {COUNTRY}.", "Discuss customised training", CUSTOM))

# ================================================================ §15 FACILITATORS
crit = [("briefcase", "teal", "Real-world experience", "Practitioners with hands-on leadership and organisational experience across diverse industries."),
        ("cap", "indigo", "Subject expertise", "Deep knowledge in leadership, team performance, change and people development."),
        ("zap", "coral", "Practical approach", "Action-oriented learning with real situations, useful tools and skills leaders can apply immediately."),
        ("users", "green", "Engaging learning", "Interactive, relevant and inclusive sessions that encourage participation and real conversation."),
        ("chart", "sky", "Results focused", "Programmes designed to build capability and change behaviour."),
        ("target", "orange", "Right fit for your team", "We match facilitators to your goals, industry and team context for maximum relevance.")]
sec("facilitators", head("The right expertise for the requirement", "Expert facilitators for meaningful leadership learning",
        "Our facilitators bring the right blend of experience, expertise and practical know-how to help your leaders grow.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-card klw-fac'{cv(t)}>{mic(i, t, 28)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in crit) + "</ul>"
    + gband("users", "Matched to your goals", "We match the right facilitators to your goals, industry and team context.", "Find the right facilitator", CONTACT),
    "klw-sec klw-sec--tint")

# ================================================================ §16 TESTIMONIALS: 3 real knowlesti.sg reviews, word for word (this site's course pages quote them)
revs = [("Singapore Institute of Management", "Good if can also tailor to the level of participants in the workshop (similar to how it was conducted today). The trainer is very flexible!"),
        ("Global PSA", "It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills."),
        ("FrieslandCampina", "I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.")]
sec("testimonials", head("Real feedback", "What our clients say", "Real feedback from organisations that have trained with Knowles Training Institute.")
    + '<ul class="kaf-rv3">' + "".join(f'<li class="kaf-rv ml-rv"><span class="ml-rvq">{I("quote", 22)}</span><blockquote>“{q}”</blockquote>'
                                    f'<p class="ml-rvby"><span class="ml-rvlogo"><img src="{UP}{LOGO[nm][0]}" alt="{nm} logo" width="200" height="200" loading="lazy" decoding="async"></span>'
                                    f'<span><b>{nm}</b><small>Course participant</small></span></p></li>' for nm, q in revs) + "</ul>"
    + f'<p class="mu-more">{ext(REVIEWS, "Read all reviews " + I("arrow", 18), "klw-link")}</p>')

# ================================================================ §17 TRAINING IN PRACTICE: example programmes (no results claimed), a photo each
prac = [("IMG-03", "building", "teal", "Manufacturing",
         "New team leaders struggle with delegation and consistent performance across shifts.",
         "Newly promoted team leaders (supervisors).",
         "A practical leadership programme focused on people leadership, delegation and performance management.",
         "Leaders practise structured team routines and clear performance conversations on their own shifts."),
        ("IMG-04", "layers", "indigo", "Financial services",
         "Teams need stronger cross-functional collaboration and a more accountable leadership culture.",
         "Managers across operations, finance and customer service.",
         "A blended leadership programme on communication, influence and accountability.",
         "Managers apply new coordination and decision-making practices to live cross-team work."),
        ("IMG-05", "sprout", "green", "Hospitality & tourism",
         "Emerging leaders need to be ready for broader responsibilities as the business grows.",
         "High-potential managers from hotel operations, F&B and guest experience.",
         "A future leaders programme combining leadership mindset, team development and change readiness.",
         "Participants lead cross-functional projects that prepare them for larger leadership roles.")]
PROWS = [("alert", "Challenge"), ("users", "Audience"), ("gear", "Solution"), ("trend", "Application")]
def case(slot, i, t, s, *vals):
    dl = "".join(f"<div><dt>{I(ri, 22)}{rk}</dt><dd>{v}</dd></div>" for (ri, rk), v in zip(PROWS, vals))
    return (f'<li class="klw-card klw-case mu-case"{cv(t)}><div class="mu-case__ph" data-img="{slot}">{pic(slot, "50% 35%")}'
            f'<span class="mu-case__tag">{I(i, 16)}{s}</span></div><dl>{dl}</dl></li>')
sec("practice", head("From learning need to workplace action", "Training in practice",
        "Examples of how a leadership programme can be shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")
    + '<ul class="klw-g3">' + "".join(case(*p) for p in prac) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §18 INSIGHTS: 5 cards
ins = [("users", "teal", "Build leadership capability", "Key skills and mindsets to lead with confidence and create real business value."),
       ("target", "coral", "Turn training into action", "Simple, practical ways to apply what you learn and drive results at work."),
       ("shield", "indigo", "Lead resilient, adaptable teams", "Help your team stay focused, adapt and perform through change and uncertainty."),
       ("sprout", "green", "Develop your future leaders", "Identify, grow and prepare the next generation of leaders in your organisation."),
       ("spark", "sky", "Use AI practically at work", "Explore simple, high-impact ways leaders can use AI to work smarter and lead better.")]
sec("insights", head("Ideas that shape our programmes", "Leadership insights",
        f"Practical ideas, expert perspectives and fresh thinking to help you build stronger leaders and high-performing teams in {COUNTRY}.")
    + '<ul class="klw-g3 ml-g5">' + "".join(f"<li class='klw-card klw-ins mu-ins'{cv(t)}>{mic(i, t, 30)}<h3>{a}</h3><p>{b}</p></li>" for i, t, a, b in ins) + "</ul>")

# ================================================================ §19 RELATED TOPICS → the corporate hub's tabs (DOMAIN.md); no brochure band (no PDF)
rel = [("heart", "teal", "Emotional intelligence", "Build self-awareness, empathy and stronger relationships at work.", "49510", "personal development"),
       ("cycle", "orange", "Change management", "Lead and sustain change with confidence and clarity.", "4957", "mentoring & coaching"),
       ("msgs", "indigo", "Communication skills", "Enhance communication, influence and stakeholder alignment.", "4952", "communication skills"),
       ("list", "coral", "Project management", "Build leadership and organisational skills to deliver successful projects.", "49514", "teamwork & collaboration"),
       ("crown", "green", "Strategic thinking", "Strengthen decision-making and turn insight into long-term value.", "49513", "strategy tools"),
       ("spark", "sky", "Artificial intelligence", "Understand and apply new tools to lead innovation and drive performance.", "49511", "problem solving & decision making")]
sec("related", head("Build the capabilities around leadership", "Related topics",
        f"Explore complementary training areas that build essential leadership capabilities, strengthen team performance and drive organisational success in {COUNTRY}.")
    + '<ul class="klw-g3">' + "".join("<li>" + link(f"{HUB}#elementor-tab-title-{n_}", f'{mic(i, t, 28)}<span class="ml-relt"><h3>{a}</h3><p>{b}</p><em>Explore {x} courses {I("arrow", 16)}</em></span>', "klw-card klw-rel mu-rel", t) + "</li>"
                                    for i, t, a, b, n_, x in rel) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §20 FAQ: exactly 10 (the mock-up's 4 groups set the order), two columns of five (Tweaks 1)
QG = [("book", "teal", "Definition", [
        ("What is leadership training for organisations?", "Leadership training for organisations develops the mindsets, skills and practical tools that help people lead themselves, their teams and change more effectively, for better performance and results."),
        (f"Why is leadership training important for businesses in {COUNTRY}?", f"Strong leaders keep teams focused, develop people and steer change. Training gives managers across {COUNTRY} practical skills in communication, delegation, coaching and decision-making that they can apply to their own teams straight away."),
        ("What outcomes can we expect from leadership training?", "Leaders who communicate clearly, delegate and coach well, make sound decisions and lead change with confidence. Each course sets out its own objectives, and a programme can be aligned with the goals you set for your organisation.")]),
      ("target", "coral", "Selection", [
        ("How do I choose the right course?", "Start with your goals, your team’s current capability and the skills you want to strengthen. Tell us about them through our Contact page and we will get back to you in less than 1 working day with the courses and level that fit."),
        ("Can you customise a course for our organisation?", "Yes. Every course can be contextualised to meet your organisation’s training needs, with examples, scenarios and activities from your industry, and aligned to your strategic goals."),
        ("Do you offer different levels?", "Yes. Courses are marked Foundation (emerging leaders), Intermediate (managers and team leaders) or Advanced (senior leaders), so you can build a pathway from one level to the next.")]),
      ("swap", "indigo", "Comparison", [
        ("How is leadership training different from management training?", "Leadership training focuses on influence, strategic thinking and inspiring others, while management training is more about planning, organising and day-to-day execution. Most managers need both."),
        ("Is live online training as effective as onsite?", "Live online training is interactive, with facilitated discussion, breakout exercises and practice, and suits teams spread across locations. Onsite training suits teams who can meet in one place; blended programmes combine both.")]),
      ("cal", "green", "Commercial & logistics", [
        (f"Where and how is training delivered in {COUNTRY}?", f"Onsite at your premises, virtually (live online) or blended. Our leadership courses are available both online and face to face in {len(CITIES)} places across {COUNTRY}, from Port Louis, Curepipe and Quatre Bornes to Grand Baie, Mahebourg and Flic-en-Flac."),
        ("How long are the courses, and what affects the cost?", "Courses run from half a day to five full days, and longer programmes can run over several weeks. The cost depends on the format, the number of participants and how much customisation you need: send us your requirements and we will get back to you with a tailored quote in less than 1 working day.")])]
assert sum(len(g[3]) for g in QG) == 10
assert all(c in CITIES for c in ["Mahebourg", "Flic-en-Flac"])
def faq(k, q, a):
    return (f'<details class="klw-faq ml-faq" name="ml-faq"><summary><span class="ml-qn">{k:02d}</span><span>{q}</span><span class="ml-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
QA = [qa for g in QG for qa in g[3]]
sec("faq", head("Your questions answered", "Frequently asked questions")
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>"
    + gband("msg", "Still have a question?", "Ask us about courses, formats or customisation, and we’ll get back to you in less than 1 working day.", "Ask us anything", CONTACT),
    "klw-sec ml-faqsec")

# ================================================================ §21 CTA: the starter's range band (photo right) with the mock-up's words, points and service strip
cpts = [("layers", f"{N} leadership courses"), ("target", "Practical & relevant"), ("cap", "Experienced facilitators")]
sec("cta", f'''<div class="kaf-cta__ph" data-img="BG-01">{pic("BG-01", "50% 45%")}</div><div class="klw-wrap kaf-cta__in">
<h2>Ready to develop stronger leaders <span>in {COUNTRY}?</span></h2>
<p>Build leadership capability across your organisation with practical, business-focused training designed for the Mauritian context.</p>
<ul class="mu-cpts">{"".join(f"<li>{I(i, 22)}<span>{x}</span></li>" for i, x in cpts)}</ul>
<div class="klw-hero__ctas mu-ctas">{ext(HUB, "Explore our corporate training courses", "klw-hbtn klw-hbtn--line")}{ext(CONTACT, "Get a recommendation", "klw-hbtn klw-hbtn--fill")}</div>
</div>''',
    "kaf-cta kaf-range", wrap=False)

# ---------------------------------------------------------------- order: the mock-ups' 01–21 (section-map.md); no enquiry section (user, 2026-12-04)
ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="ml-([a-z]+)"', h).group(1)
assert [_id(h) for h in H1] == ORDER, [_id(h) for h in H1]


# ================================================================ CSS: the reference stylesheet, recoloured to the Mauritius palette (DESIGN.md)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)
def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))
FIXED = {   # the reference's named colours → Mauritius (DESIGN.md → Build values: navy #072346, ink #0A1A33, coral #C9452A, the accents)
    "#0f2922": "#0a1a33", "#0f2821": "#0a1a33", "#1d2a27": "#0a1a33",
    "#3b4d44": "#3a4357", "#4f645a": "#4b5468", "#4d6258": "#4b5468", "#56625f": "#4b5468",
    "#64796e": "#646c80", "#6e8378": "#646c80", "#91a49a": "#8b93a6",
    "#24584a": "#072346", "#be562d": "#c9452a", "#173d34": "#0b2e52", "#14362d": "#072346", "#13342b": "#072346", "#0e251f": "#001e3c",
    "#5c7a34": "#4ca10a", "#c98a26": "#f7931a", "#6d4c6e": "#a045b8", "#2f7d6d": "#14b8b4", "#b9542c": "#e8553a", "#a8432f": "#991ba2",
    "#f3ebdc": "#dfe5ee", "#fcfaf5": "#f9fafc", "#f8f4eb": "#eef8fa",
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
        return _out(_hls(212, light if light > .8 else light * .92, min(.85, sat * 1.6)))
    if hue < 30 and light < .6:                     # rust → coral (buttons, highlights)
        return _out(_hls(10, min(light, .48), .66))
    if 30 <= hue <= 50 and light < .8:              # gold → coral
        return _out(_hls(12, min(light, .52), .7))
    if hue <= 50:                                   # creams and beiges → pale aqua
        return _out(_hls(190, light, min(sat, .5) * .6))
    return h
def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"
ref = open(REF, encoding="utf-8").read()
REFCSS = ref[ref.index("<style>") + 7:ref.index("</style>")]
REFCSS = re.sub(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])", lambda m: recolour_hex(m.group(0)), REFCSS)
REFCSS = re.sub(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([\d.]+)\s*\)", recolour_rgba, REFCSS)

NG = r"""
/* ---------------------------------------------------------------- the starter's layer (its round 3, 2026-12-02), recoloured to Mauritius */
html:has(.ml-page){scroll-behavior:smooth}
body:has(.ml-page){overflow-x:hidden}
.ml-page .klw-sec,.ml-page .kaf-req{scroll-margin-top:90px}
.ml-page .klw-grad{background:none;-webkit-background-clip:border-box;background-clip:border-box;color:#c9452a}
.ml-page .klw-hero h1 span,.ml-page .kaf-cta h2 span,.ml-page .kaf-req__panel h3 span{color:#f66b4c}
/* picture-card banners: a deep-green panel with the course area's icon (no drawn scenery, U22) */
.ml-page .ml-ban{display:flex!important;align-items:flex-end;justify-content:center;padding-bottom:20px;color:#fff;background:radial-gradient(80% 110% at 50% 115%,color-mix(in srgb,var(--c) 75%,#133a5d) 0,transparent 62%),linear-gradient(160deg,#133a5d 0,#072346 72%)}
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
.ml-page .kaf-req__grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);align-items:stretch;border-radius:20px;overflow:hidden;box-shadow:0 24px 50px -30px rgba(7,35,70,.55)}
.ml-page .kaf-req__card{border:0;border-radius:0;box-shadow:none;padding:32px 32px 26px;background:#fff;container:mlf/inline-size}
.ml-page .kaf-req__card:hover{transform:none;box-shadow:none}
.ml-page .kw-eye{display:flex;align-items:center;gap:10px;margin:0 0 6px;font-size:13px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#072346}
.ml-page .kw-eye::before{content:"";width:3px;height:16px;border-radius:2px;background:#072346}
.ml-page .kw-h2{margin:0;font-size:clamp(26px,2.6cqw,36px);font-weight:800}
.ml-page .kw-sub{margin:10px 0 20px;font-size:15px;color:#646c80}
/* the side: one deep-green panel (Tweaks 3: no tall photo column); the photo is a tile beside the heading */
.ml-page .kaf-req__side{position:relative;display:flex;flex-direction:column;background:linear-gradient(160deg,#072346 0,#001e3c 100%)}
.ml-page .kaf-req__panel{padding:34px 32px;color:#dce6f2}
/* 2026-12-02 (user: "not too image-focused", no big white space): no photo; intro, three real facts, the next steps as a
   timeline, the contacts in a glass box at the foot */
.ml-page .ml-reqp{margin:12px 0 0;font-size:15px;line-height:1.55;color:#dce6f2}
.ml-page .ml-reqf{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px!important;margin:18px 0 0}
.ml-page .ml-reqf li{display:block!important;padding:12px 12px 10px;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(255,255,255,.06);font-size:13px!important;line-height:1.35;color:#cfdcec}
.ml-page .ml-reqf b{display:block;margin-bottom:4px;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:26px!important;font-weight:800;line-height:1;color:#f66b4c!important}
.ml-page .ml-reqc{display:grid!important;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px!important;margin:18px 0 0;padding:14px 16px;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(255,255,255,.06)}
.ml-page .ml-reqnh{margin:24px 0 12px;padding-top:20px;border-top:1px solid rgba(255,255,255,.14);font-size:12.5px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#f9a48f}
/* Tweaks 4: the steps are glass cards on an amber line; the list takes the panel's spare height (no gap before the contacts) */
.ml-page .kaf-req__panel .ml-next{position:relative;flex:1 1 auto;display:flex!important;flex-direction:column;justify-content:flex-start;gap:10px;margin:0;padding:0;list-style:none}
.ml-page .ml-next::before{content:"";position:absolute;left:29px;top:26px;bottom:26px;width:2px;background:linear-gradient(#f66b4c,rgba(246,107,76,.3))}
.ml-page .kaf-req__panel .ml-next li{position:relative;z-index:1;flex:1 1 auto;align-items:center;padding:11px 14px;border:1px solid rgba(255,255,255,.12);border-radius:12px;background:#133a5d}
.ml-page .ml-next b{display:block;font-size:15px;color:#fff}
.ml-page .ml-nn{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#f66b4c;color:#0a1a33;font-weight:800;font-size:14px}
.ml-page .kaf-req__eye{margin:0;font-size:12.5px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#f9a48f}
.ml-page .kaf-req__panel h3{margin:8px 0 0;font-size:24px;font-weight:800;line-height:1.15;color:#fff}
.ml-page .kaf-req__panel ul{display:grid;gap:16px}
.ml-page .kaf-req__panel li{display:flex;gap:12px;align-items:flex-start;font-size:13.5px;line-height:1.45}
.ml-page .kaf-req__panel li b{display:block;font-size:15px;color:#fff}
.ml-page .kaf-req__panel li>span:last-child{font-size:13.5px}
.ml-page .kaf-req__panel li a{color:#fff!important;font-weight:700}
.ml-page .kaf-req__panel .klw-gic{width:42px;height:42px}
.ml-page .ml-formnote{margin:14px 0 0;font-size:13.5px;color:#646c80}
.ml-page .ml-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.ml-page .ml-form .forminator-ui .forminator-row{margin-bottom:14px!important}
.ml-page .ml-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:700!important;color:#0a1a33!important;margin:0 0 6px!important;font-family:"Plus Jakarta Sans",Inter,sans-serif!important}
.ml-page .ml-form .forminator-ui .forminator-required{color:#c4372f!important}
.ml-page .ml-form .forminator-ui input.forminator-input,.ml-page .ml-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:48px!important;border:1px solid #d4d7e0!important;border-radius:10px!important;background:#fff!important;padding:2px 14px 0!important;font-size:15.5px!important;color:#0a1a33!important;font-family:Inter,sans-serif!important;box-shadow:none!important}
.ml-page .ml-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:130px!important;padding:12px 14px!important}
.ml-page .ml-form .forminator-ui input.forminator-input:focus,.ml-page .ml-form .forminator-ui textarea.forminator-textarea:focus{border-color:#072346!important;box-shadow:0 0 0 3px rgba(7,35,70,.15)!important;outline:0!important}
.ml-page .ml-form .forminator-ui .iti{display:block!important;width:100%!important}
.ml-page .ml-form .forminator-ui .iti input[type=text],.ml-page .ml-form .forminator-ui .iti input[type=tel]{padding-left:92px!important;padding-top:0!important}
.ml-page .ml-form .forminator-ui .iti .iti__selected-dial-code{font-family:Inter,sans-serif!important;font-size:15.5px!important;line-height:20.15px!important;color:#0a1a33!important}   /* +234 on the number's baseline (user, 2026-12-02) */
.ml-page .ml-form .forminator-ui .iti.ml-dialx .iti__selected-dial-code{color:transparent!important}
.ml-page .ml-form .forminator-ui .iti input.ml-dial{position:absolute!important;top:0!important;bottom:auto!important;height:100%!important;min-height:0!important;margin:0!important;padding:0!important;border:1px solid transparent!important;border-left:0!important;border-right:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;outline:0!important;font-family:Inter,sans-serif!important;font-size:15.5px!important;font-weight:400!important;letter-spacing:normal!important;line-height:20.15px!important;color:#0a1a33!important;pointer-events:none!important;z-index:1!important}   /* +234 drawn as an input, so it rounds like the number at every scale (Tweaks 7) */
.ml-page .ml-form .forminator-ui .forminator-checkbox-box{border-color:#072346!important}
.ml-page .ml-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:54px!important;background:#c9452a!important;color:#fff!important;border:0!important;border-radius:10px!important;font-size:16.5px!important;font-weight:700!important;font-family:"Plus Jakarta Sans",Inter,sans-serif!important;box-shadow:0 16px 30px -16px rgba(201,69,42,.9);transition:background .2s}
.ml-page .ml-form .forminator-ui .forminator-button-submit:hover{background:#072346!important}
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
 .ml-page .klw-fmt tr{border-bottom:1px solid #d4d7e0;padding:6px 0}
 .ml-page .klw-fmt td,.ml-page .klw-fmt th{border:0!important;padding:6px 16px!important}
 .ml-page .klw-fmt td[data-l]::before{content:attr(data-l);display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#646c80}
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
.ml-page .ml-pager .ml-dots button{box-sizing:content-box;width:9px;height:9px;padding:8px;background-clip:content-box!important;border:0;border-radius:99px;background:#c8d2e0;cursor:pointer;transform:none;transition:width .25s,background .25s}
.ml-page .ml-pager .ml-dots button:hover{background:#8fa6c2;transform:none}
.ml-page .ml-pager .ml-dots button.is-on{width:30px;background:#072346}
.ml-page .ml-dots{gap:0!important}
@container klw (max-width:640px){.ml-page .ml-pager{flex-direction:column;gap:6px}.ml-page .ml-pager .kaf-status{text-align:center}}
/* what is: four capability cards, number and icon on top, a coloured top edge */
.ml-page .ml-caps{gap:14px}
.ml-page .ml-cap{display:flex;flex-direction:column;padding:20px 20px 22px;border:1px solid #d4d7e0;border-top:4px solid var(--c);border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(7,35,70,.5)}
.ml-page .ml-cap__top{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.ml-page .ml-cap__n{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:30px;font-weight:800;line-height:1;color:color-mix(in srgb,var(--c) 30%,#fff)}
.ml-page .ml-cap h3{margin:0;font-size:18px;font-weight:800;line-height:1.25}
.ml-page .ml-cap p{margin:6px 0 0;font-size:14.5px;line-height:1.5;color:#646c80}
/* problems: header · problem · line · course footer, rows shared by the cards of a row (subgrid) */
.ml-page #ml-problems .klw-g3{row-gap:0}
.ml-page .ml-prob{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:0;overflow:hidden}
.ml-page .ml-prob__top{display:flex;align-items:center;gap:12px;padding:18px 20px 0}
.ml-page .ml-prob__top .klw-gic{width:44px;height:44px}
.ml-page .ml-prob h3{margin:0;padding:14px 20px 0;font-size:18px;font-weight:800;line-height:1.3}
.ml-page .ml-prob p{margin:0;padding:6px 20px 16px;font-size:14.5px;line-height:1.5;color:#646c80}
.ml-page .ml-prob__rec{display:block;padding:12px 20px 14px;border-top:1px solid #e6eaf0;background:color-mix(in srgb,var(--c) 6%,#fff)}
.ml-page .ml-prob__rec .klw-rec{display:block;margin:0;font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#646c80}
.ml-page .ml-prob__rec .klw-link{margin-top:2px}
/* related: one line of icon · text · arrow button, no "Explore" row */
.ml-page .klw-rel{flex:1;display:grid!important;grid-template-columns:auto minmax(0,1fr) 36px;align-items:center;gap:16px}
.ml-page .ml-relt p{margin-top:4px}
.ml-page .ml-relgo{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:color-mix(in srgb,var(--c) 12%,#fff);color:var(--c);transition:transform .2s,background .2s,color .2s}
.ml-page .klw-rel:hover .ml-relgo{transform:translateX(3px);background:var(--c);color:#fff}
/* real feedback: quote mark · quote · logo beside the organisation, rows shared across the cards */
.ml-page .kaf-rv3{row-gap:0}
.ml-page .kaf-rv3 .ml-rv{position:relative;display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;overflow:hidden;padding:26px 26px 22px;border:1px solid #d4d7e0;border-radius:18px;background:#fff;box-shadow:0 18px 40px -30px rgba(7,35,70,.55)}
.ml-page .kaf-rv3 .ml-rv::before{content:"";position:absolute;top:0;left:0;right:0;height:4px;background:linear-gradient(90deg,#072346,#c9452a)}
.ml-page .ml-rvq{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:#fdebe6;color:#c9452a}
.ml-page .kaf-rv3 .ml-rv blockquote{margin:16px 0 0;font-size:16.5px;line-height:1.6;color:#0a1a33}
.ml-page .ml-rvby{display:flex;align-items:center;gap:14px;margin:20px 0 0;padding-top:18px;border-top:1px solid #e6eaf0}
.ml-page .ml-rvlogo{flex:none;display:block;width:84px;height:63px;overflow:hidden;border:1px solid #e6eaf0;border-radius:10px;background:#fff}
.ml-page .ml-rvlogo img{display:block;width:104px;height:78px;max-width:none;margin:-7.5px -10px;object-fit:contain}   /* the logo files have wide white margins */
.ml-page .ml-rvby b{display:block;font-size:15px;line-height:1.35;color:#0a1a33}
.ml-page .ml-rvby small{display:block;margin-top:3px;font-size:13px;color:#646c80}
@container klw (max-width:900px){.ml-page .kaf-rv3 .ml-rv{margin-bottom:16px}}
/* FAQ: on a tinted band, numbered, a green edge when open (no more white on white) */
.ml-page .ml-faqsec .klw-faq{border:1px solid #d4d7e0;border-radius:14px;background:#fff;box-shadow:none;transition:border-color .2s,box-shadow .2s}
.ml-page .ml-faqsec .klw-faq:hover{border-color:#9fb4cc}
.ml-page .ml-faqsec .klw-faq[open]{border-color:#072346;background:#fff;box-shadow:0 14px 30px -22px rgba(7,35,70,.6)}
.ml-page .ml-faqsec .klw-faq summary{gap:14px;padding:10px 14px;min-height:68px;box-sizing:border-box}   /* every question the same height (2 lines fit), user 2026-12-02 */
@container klw (max-width:640px){.ml-page .ml-faqsec .klw-faq summary{min-height:72px}}
.ml-page .ml-faqsec .klw-faq summary .ml-qn{flex:none;display:grid;place-items:center;width:36px;height:36px;border-radius:10px;background:#def5f8;color:#072346;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:13px;font-weight:800}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qn{background:#072346;color:#fff}
.ml-page .ml-faqsec .klw-faq summary .ml-qc{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#f2f5f9;color:#0a1a33;transition:transform .25s,background .25s}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qc{transform:rotate(180deg);background:#fdebe6;color:#c9452a}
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
.ml-page .ml-fcg{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#072346}
.ml-page .kaf-fc__b b{margin-top:3px;font-size:16px}
.ml-page .kaf-fc__b small{margin-top:4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .kaf-fc .kaf-meta{margin-top:auto;padding-top:10px}   /* at the card's foot (user, 2026-12-02) */
.ml-page .ml-fcgo{position:absolute;top:14px;right:14px;color:#c9452a;transition:transform .2s}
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
.ml-page .ml-jt p{margin:0;font-size:14.5px;line-height:1.5;color:#646c80}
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
/* ---------------------------------------------------------------- Mauritius layer (Stage 2, 2026-12-04): the mock-ups' layouts in the starter's finish */
.ml-page.klw{--teal:#14b8b4;--red:#e8553a;--purple:#a045b8;--green:#4ca10a;--orange:#f7931a;--mublue:#0096d8;--blue:#072346;--navy:#072346;--ink:#0a1a33;--text:#3a4357;--muted:#646c80;--line:#dfe5ee;--bg:#f9fafc;--bg2:#eef8fa;background:#f9fafc;color:#3a4357}
.ml-page .klw-sec{background:#f9fafc}
.ml-page .klw-sec--tint{background:linear-gradient(180deg,#e8f7f9 0,#f3fbfc 55%,#f9fafc 100%)}
.ml-page h1,.ml-page h2,.ml-page h3{color:#0a1a33}
.ml-page .klw-eyebrow{color:#c9452a}
.ml-page .klw-eyebrow::before{display:none}
/* the five-colour line under every H2 (and the H1) */
.ml-page .klw-head h2::after,.ml-page .mu-line5{content:"";display:block;width:150px;height:5px;margin-top:12px;border-radius:3px;background:linear-gradient(90deg,#14b8b4 0 20%,#f7931a 20% 40%,#a045b8 40% 60%,#991ba2 60% 80%,#4ca10a 80% 100%)}
.ml-page .mu-line5{margin-top:14px}
.ml-page .klw-lead{margin-top:12px}
/* tinted icon tiles (the mock-ups' icons: a glyph in its colour on a soft tint) */
.ml-page .mu-ic{display:grid;place-items:center;flex:none;width:var(--s,52px);height:var(--s,52px);border-radius:calc(var(--s,52px)*.28);color:var(--c);background:color-mix(in srgb,var(--c) 13%,#fff);border:1px solid color-mix(in srgb,var(--c) 22%,#fff)}
.ml-page .klw-cmp .mu-ic svg{color:inherit}
/* level chips: Foundation aqua · Intermediate lavender · Advanced mint (the mock-ups') */
.ml-page .mu-lv{display:inline-block;padding:3px 10px;border-radius:99px;font-size:12px;font-weight:700;line-height:1.5;white-space:nowrap}
.ml-page .mu-lv--f{background:#dcf4f3;color:#0b6f6c}
.ml-page .mu-lv--i{background:#efe3f5;color:#7a2f92}
.ml-page .mu-lv--a{background:#e3f3d9;color:#3a7a08}
/* card bands: deep navy, an outlined icon, a coral button (the corner swoosh removed: Tweaks 1, user) */
.ml-page .klw-gband__in{position:relative;overflow:hidden;background:linear-gradient(110deg,#001e3c 0,#072346 55%,#133a5d 100%)!important}
.ml-page .klw-gband__ic{position:relative;background:none;border:2px solid rgba(255,255,255,.85);box-shadow:none}
.ml-page .klw-gband__t{position:relative;color:#dce6f2}
.ml-page .klw-gband__btn{background:#c9452a;color:#fff!important;box-shadow:0 12px 24px -12px rgba(201,69,42,.9)}
.ml-page .klw-gband__btn:hover{background:#e0573a}
/* §1 hero: light, copy left, the photo right (fading in over a long S-curve, U27), 4 tiles below */
.ml-page .mu-hero{position:relative;overflow:hidden;padding:24px 0;background:radial-gradient(60% 90% at 0% 0%,#dff5f8 0,rgba(223,245,248,0) 60%),linear-gradient(180deg,#f2fafc 0,#f9fafc 100%)}
.ml-page .mu-hero__top{position:relative;min-height:430px}
.ml-page .mu-hero__ph{position:absolute;top:-24px;bottom:0;right:calc((100% - 100cqw)/2);width:48cqw;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.004) 4.2%,rgba(0,0,0,.029) 8.5%,rgba(0,0,0,.084) 12.7%,rgba(0,0,0,.173) 16.9%,rgba(0,0,0,.291) 21.2%,rgba(0,0,0,.428) 25.4%,rgba(0,0,0,.572) 29.6%,rgba(0,0,0,.709) 33.8%,rgba(0,0,0,.827) 38.1%,rgba(0,0,0,.916) 42.3%,rgba(0,0,0,.972) 46.5%,rgba(0,0,0,.996) 50.8%,#000 55%),linear-gradient(0deg,transparent 0,#000 16%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.004) 4.2%,rgba(0,0,0,.029) 8.5%,rgba(0,0,0,.084) 12.7%,rgba(0,0,0,.173) 16.9%,rgba(0,0,0,.291) 21.2%,rgba(0,0,0,.428) 25.4%,rgba(0,0,0,.572) 29.6%,rgba(0,0,0,.709) 33.8%,rgba(0,0,0,.827) 38.1%,rgba(0,0,0,.916) 42.3%,rgba(0,0,0,.972) 46.5%,rgba(0,0,0,.996) 50.8%,#000 55%),linear-gradient(0deg,transparent 0,#000 16%);mask-composite:intersect}
.ml-page .mu-hero__ph picture,.ml-page .mu-hero__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .mu-hero__copy{position:relative;z-index:1;max-width:min(600px,46cqw);padding:16px 0 8px}
.ml-page .mu-hero h1{margin-top:10px;font-size:clamp(34px,4.4cqw,58px);font-weight:800;line-height:1.05;letter-spacing:-.03em;color:#001842}
.ml-page .mu-hero h1 .ml-l{display:block}
.ml-page .mu-hero__sub{margin:16px 0 0;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:clamp(18px,1.6cqw,22px);font-weight:800;line-height:1.3;color:#072346}
.ml-page .mu-hero__p{margin:10px 0 0;font-size:16.5px;line-height:1.65;color:#3a4357}
.ml-page .mu-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.ml-page .mu-btn{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 26px;border-radius:10px;font-size:16px;font-weight:700;line-height:1;white-space:nowrap;transition:background .2s,color .2s,border-color .2s}
.ml-page .mu-btn--fill{background:#c9452a;color:#fff!important;box-shadow:0 14px 28px -14px rgba(201,69,42,.85)}
.ml-page .mu-btn--fill:hover{background:#a8361f}
.ml-page .mu-btn--line{border:2px solid #072346;background:#fff;color:#072346!important}
.ml-page .mu-btn--line:hover{background:#072346;color:#fff!important}
.ml-page .mu-htiles{position:relative;z-index:1;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:26px 0 0;padding:0;list-style:none}
.ml-page .mu-htiles li{display:flex;align-items:center;gap:14px;padding:14px 18px;border:1px solid color-mix(in srgb,var(--c) 28%,#fff);border-radius:14px;background:color-mix(in srgb,var(--c) 10%,#fff);box-shadow:0 10px 24px -20px rgba(7,35,70,.5)}
.ml-page .mu-htiles__ic{display:grid;place-items:center;flex:none;width:48px;height:48px;border-radius:12px;background:#fff;color:var(--c)}
.ml-page .mu-htiles b{display:block;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:17px;font-weight:800;line-height:1.3;color:#0a1a33;white-space:nowrap}
.ml-page .mu-htiles small{display:block;font-size:13.5px;line-height:1.4;color:#4b5468;white-space:nowrap}
@container klw (max-width:1199px){.ml-page .mu-htiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:767px){.ml-page .mu-hero__ph{display:none}.ml-page .mu-hero__top{min-height:0}.ml-page .mu-hero__copy{max-width:none}.ml-page .mu-btn{width:100%}}
@container klw (max-width:600px){.ml-page .mu-htiles{grid-template-columns:minmax(0,1fr)}}
/* §2 what is */
.ml-page .mu-what{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center}   /* Tweaks 1: copy left, 2×2 capability cards right, the facts as one strip below */
.ml-page .mu-what__txt p{margin:0 0 14px;font-size:16.5px;line-height:1.7;color:#3a4357}
.ml-page .mu-what__txt p:last-child{margin-bottom:0}
.ml-page .mu-caps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:0;padding:0;list-style:none}
.ml-page .mu-caps li{display:flex;flex-direction:column;padding:18px 20px 20px;border-top:4px solid var(--c)}
.ml-page .mu-caps__top{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.ml-page .mu-caps__n{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:30px;font-weight:800;line-height:1;color:color-mix(in srgb,var(--c) 30%,#fff)}
.ml-page .mu-caps h3{margin:0;font-size:18px;font-weight:800;line-height:1.25}
.ml-page .mu-caps p{margin:6px 0 0;font-size:14.5px;line-height:1.5;color:#646c80}
.ml-page .mu-ltiles .mu-ic,.ml-page .mu-fn .mu-ic,.ml-page .mu-cmp thead .mu-ic{background:#fff}
.ml-page .mu-facts{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));margin:20px 0 0;padding:18px 0;list-style:none}
.ml-page .mu-facts li{display:grid;grid-template-rows:auto auto 1fr;justify-items:center;gap:8px;padding:0 14px;text-align:center}
.ml-page .mu-facts li+li{border-left:1px solid #e6eaf0}
.ml-page .mu-facts b{display:block;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:15.5px;line-height:1.3;color:#0a1a33}
.ml-page .mu-facts span{font-size:13.5px;line-height:1.45;color:#646c80}
.ml-page .mu-avail{margin:20px 0 0;text-align:center}
.ml-page .mu-avail a{display:inline-flex;align-items:center;gap:10px;font-size:16px;color:#072346!important;text-decoration:underline;text-underline-offset:4px;text-decoration-color:rgba(7,35,70,.3)}
.ml-page .mu-avail svg{flex:none;color:#14b8b4}
@container klw (max-width:1000px){.ml-page .mu-what{grid-template-columns:minmax(0,1fr)}.ml-page .mu-facts{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:20px}.ml-page .mu-facts li:nth-child(4){border-left:0}}
@container klw (max-width:600px){.ml-page .mu-caps{grid-template-columns:minmax(0,1fr)}.ml-page .mu-facts{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .mu-facts li{border-left:0!important}}
/* §3 problems: icon tile left; tag · problem · line · course, rows shared across a row (U14) */
.ml-page .mu-probs{row-gap:0}
.ml-page .mu-prob{display:grid;grid-template-columns:auto minmax(0,1fr);grid-row:span 4;grid-template-rows:subgrid;column-gap:16px;row-gap:0;margin-bottom:16px;padding:20px}
.ml-page .mu-prob>.mu-ic{grid-column:1;grid-row:1/span 4;align-self:start}
.ml-page .mu-prob>:not(.mu-ic){grid-column:2}
.ml-page .mu-prob .klw-tag{justify-self:start;align-self:start}
.ml-page .mu-prob h3{margin:10px 0 0;font-size:18.5px;font-weight:800;line-height:1.28}
.ml-page .mu-prob p{margin:6px 0 0;font-size:14.5px;line-height:1.5;color:#646c80}
.ml-page .mu-prob__go{margin-top:12px;align-self:end;color:#072346!important}
@container klw (max-width:420px){.ml-page .mu-prob{grid-template-columns:minmax(0,1fr)}.ml-page .mu-prob>.mu-ic{grid-row:auto;margin-bottom:10px}.ml-page .mu-prob>:not(.mu-ic){grid-column:1}.ml-page .mu-prob{grid-row:auto;grid-template-rows:none}}
/* §4 featured */
.ml-page .ml-fcg{color:color-mix(in srgb,var(--c) 72%,#0a1a33)}
.ml-page .mu-banic{display:grid;color:#fff}
/* §5 the catalogue accordion */
.ml-page .mu-acc{display:grid;gap:10px}
.ml-page .mu-acc__it{border:1px solid #dfe5ee;border-radius:16px;background:#fff;box-shadow:0 10px 26px -22px rgba(7,35,70,.45);overflow:hidden;transition:border-color .2s,box-shadow .2s}
.ml-page .mu-acc__it.is-open{border-color:color-mix(in srgb,var(--c) 45%,#fff);box-shadow:0 18px 36px -26px color-mix(in srgb,var(--c) 60%,transparent)}
.ml-page .mu-acc__hh{margin:0;font-size:inherit;line-height:inherit}
.ml-page .mu-acc__hh::after{display:none}
.ml-page .mu-acc__h{display:grid;grid-template-columns:auto minmax(0,1fr) auto auto;align-items:center;gap:16px;width:100%;margin:0;padding:12px 18px;border:0;border-radius:0;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer;box-shadow:none}
.ml-page .mu-acc__h:hover,.ml-page .mu-acc__h:focus{background:color-mix(in srgb,var(--c) 5%,#fff);color:inherit}
.ml-page .mu-acc__it.is-open .mu-acc__h{background:color-mix(in srgb,var(--c) 8%,#fff)}
.ml-page .mu-acc__t b{display:block;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:18px;font-weight:800;line-height:1.3;color:#0a1a33}
.ml-page .mu-acc__t small{display:block;margin-top:2px;font-size:14px;line-height:1.45;color:#646c80}
.ml-page .mu-acc__it:not(.is-open) .mu-acc__t small{display:none}
.ml-page .mu-acc__n{padding:5px 14px;border-radius:99px;background:color-mix(in srgb,var(--c) 14%,#fff);color:color-mix(in srgb,var(--c) 70%,#0a1a33);font-size:13.5px;font-weight:700;white-space:nowrap}
.ml-page .mu-acc__chev{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#f2f5f9;color:#0a1a33;transition:transform .25s}
.ml-page .mu-acc__it.is-open .mu-acc__chev{transform:rotate(180deg)}
.ml-page .mu-acc__p{padding:14px 18px 6px}
.ml-page .mu-acc__g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 12px;margin:0;padding:0;list-style:none}
.ml-page .mu-acc__g>li{display:grid;grid-row:span 3;grid-template-rows:subgrid;margin-bottom:12px}
.ml-page .mu-cc{display:grid;grid-row:1/-1;grid-template-rows:subgrid;grid-template-columns:auto minmax(0,1fr);column-gap:12px;row-gap:0;padding:14px;color:inherit!important;transition:transform .25s ease,box-shadow .25s ease}
.ml-page .mu-cc:hover{transform:translateY(-3px);box-shadow:0 14px 28px color-mix(in srgb,var(--c) 24%,transparent)}
.ml-page .mu-cc .mu-ic{grid-column:1;grid-row:1/span 3}
.ml-page .mu-cc b{grid-column:2;font-size:15px;font-weight:800;line-height:1.3;color:#0a1a33}
.ml-page .mu-cc small{grid-column:2;display:-webkit-box;margin-top:4px;font-size:13px;line-height:1.45;color:#646c80;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .mu-cc em{grid-column:2;display:inline-flex;align-items:center;gap:6px;margin-top:8px;font-style:normal;font-size:13.5px;font-weight:700;color:#c9452a}
@container klw (max-width:1100px){.ml-page .mu-acc__g{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:860px){.ml-page .mu-acc__g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:560px){.ml-page .mu-acc__g{grid-template-columns:minmax(0,1fr)}.ml-page .mu-acc__h{grid-template-columns:auto minmax(0,1fr) auto;gap:6px 12px;padding:12px 14px}.ml-page .mu-acc__n{grid-column:2;grid-row:2;justify-self:start}.ml-page .mu-acc__chev{grid-column:3;grid-row:1/3}.ml-page .mu-acc__h>.mu-ic{grid-row:1/3}.ml-page .mu-acc__p{padding:12px 12px 4px}}
/* §6 pathways: level chips on each course, the level guide bar */
.ml-page .klw-path ol a{display:grid!important;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:10px}
.ml-page .mu-pc{font-size:14.5px;line-height:1.3}
.ml-page .klw-path ol a{height:60px;padding-top:0;padding-bottom:0}   /* Tweaks 3 (user): every course row one fixed height */
@container klw (max-width:1150px){.ml-page .klw-path ol a{height:84px;grid-template-columns:auto minmax(0,1fr);align-content:center;row-gap:4px}.ml-page .klw-path ol .klw-num{grid-row:1/3}.ml-page .klw-path ol .mu-lv{grid-column:2;justify-self:start}}
.ml-page .mu-lguide{display:flex;flex-wrap:wrap;align-items:center;gap:12px 26px;margin-top:16px;padding:12px 16px}
.ml-page .mu-lguide__h{padding:10px 18px;border-radius:10px;background:#072346;color:#fff;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:15.5px;white-space:nowrap}
.ml-page .mu-lguide>span{display:flex;align-items:center;gap:10px;flex:1 1 230px;font-size:14px;line-height:1.4;color:#3a4357}
/* §7 compare: the mock-up's table; phones: the stacked cards */
.ml-page .mu-cmp table{min-width:0;table-layout:fixed}
.ml-page .mu-cmp thead th{padding:14px 10px;vertical-align:top}
.ml-page .mu-cmp thead th:first-child{width:190px}
.ml-page .mu-cmp thead th a{display:flex;align-items:center;justify-content:center;height:84px;padding:0 14px;text-align:center;border-radius:14px;background:color-mix(in srgb,var(--c) 10%,#fff);font-size:17px;line-height:1.25;color:#0a1a33}
.ml-page .mu-cmp thead th a:hover{color:#c9452a}
.ml-page .mu-cmp tbody tr{height:118px}   /* Tweaks 1: every row one height; the row head fills its cell (no icons) */
.ml-page .mu-cmp tbody th{position:relative;padding:0}
.ml-page .mu-cmp tbody th span{position:absolute;inset:8px 10px;display:flex;align-items:center;padding:0 16px;border-radius:12px;background:#eef8fa;font-size:15px;color:#0a1a33;white-space:normal}
.ml-page .mu-cmp td{font-size:14.5px;line-height:1.5;text-align:center;vertical-align:middle}
.ml-page .mu-ccards{display:none}
@container klw (max-width:1000px){.ml-page .mu-cmp thead th:first-child{width:118px}.ml-page .mu-cmp thead th{padding:10px 5px}.ml-page .mu-cmp thead th a{height:96px;padding:0 8px;font-size:14.5px}.ml-page .mu-cmp tbody th span{inset:6px 5px;padding:0 8px;font-size:13.5px}.ml-page .mu-cmp td{padding:10px 8px;font-size:13.5px}}
@container klw (max-width:767px){.ml-page .mu-cmp{display:none}.ml-page .mu-ccards{display:grid}}
/* §8 journey */
.ml-page .mu-outc__p{margin:4px 0 0;font-size:14px;color:#646c80}
.ml-page .klw-outc{display:flex;flex-direction:column}   /* Tweaks 1: the ticks share the card's height (no empty foot) */
.ml-page .klw-outc ul{flex:1 1 auto;display:flex;flex-direction:column;gap:8px}
.ml-page .klw-outc li{flex:1 1 0;align-items:center;padding:8px 12px;border:1px solid #e6eaf0;border-radius:12px;background:#f6fbfc}
.ml-page .klw-outc li:last-child{border-bottom:1px solid #e6eaf0}
.ml-page .klw-outc .klw-tick{margin-top:0}
/* §9 skills: six cards in a row; chip · icon · title · line · link share rows */
.ml-page .mu-skills{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:0 14px;margin:0;padding:0;list-style:none}
.ml-page .mu-skill{display:grid;grid-row:span 5;grid-template-rows:subgrid;justify-items:center;row-gap:0;margin-bottom:14px;padding:18px 14px 16px;text-align:center}
.ml-page .mu-skill .mu-ic{margin-top:14px}
.ml-page .mu-skill h3{margin:12px 0 0;font-size:16.5px;font-weight:800;line-height:1.25}
.ml-page .mu-skill p{margin:8px 0 0;font-size:14px;line-height:1.5;color:#646c80}
.ml-page .mu-skill .klw-link{margin-top:12px;align-self:end;color:#072346!important}
@container klw (max-width:1150px){.ml-page .mu-skills{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .mu-skills{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:420px){.ml-page .mu-skills{grid-template-columns:minmax(0,1fr)}}
/* §10 applications: a tinted head, ticks */
.ml-page .mu-fn{padding:0 0 20px;background:#fff}
.ml-page .mu-fn .klw-fn__h{padding:14px 18px;background:color-mix(in srgb,var(--c) 10%,#fff);border-bottom:1px solid color-mix(in srgb,var(--c) 20%,#fff)}
.ml-page .mu-fn ul{margin:0;padding:14px 18px 0}
.ml-page .mu-fn li{display:flex;gap:10px;align-items:flex-start;padding-left:0!important}
.ml-page .mu-fn li::before{display:none}
.ml-page .mu-fn li svg{flex:none;margin-top:3px;color:var(--c)}
/* §11 local: heading + photo left, cards + fact tiles right (the photo ends level with the tiles, U13), the 33 places */
.ml-page .mu-local{display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr);gap:24px;align-items:stretch}   /* Tweaks 1: the heading across the top; photo | cards + tiles, the photo as tall as them (U13) */
.ml-page .mu-local__ph{min-height:280px;border-radius:18px;overflow:hidden;box-shadow:0 20px 40px -28px rgba(7,35,70,.6)}
.ml-page .mu-local__ph picture,.ml-page .mu-local__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .mu-local__r{display:flex;flex-direction:column;gap:14px}
.ml-page .mu-lcards{flex:1 1 auto;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;gap:14px;margin:0;padding:0;list-style:none}
.ml-page .mu-lcards li{display:flex;gap:14px;align-items:flex-start;padding:18px}
.ml-page .mu-lcards h3{margin:0;font-size:17px;font-weight:800;line-height:1.25}
.ml-page .mu-lcards p{margin:6px 0 0;font-size:14px;line-height:1.5;color:#646c80}
.ml-page .mu-ltiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:0;padding:0;list-style:none}
.ml-page .mu-ltiles li{display:flex;align-items:center;gap:16px;padding:16px 20px;border:1px solid color-mix(in srgb,var(--c) 28%,#fff);border-radius:16px;background:color-mix(in srgb,var(--c) 10%,#fff)}
.ml-page .mu-ltiles b{display:block;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:34px;font-weight:800;line-height:1;color:#0a1a33}
.ml-page .mu-ltiles span{font-size:15px;font-weight:600;line-height:1.35;color:#3a4357}
.ml-page .mu-places{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;margin:18px 0 0;padding:14px 18px}
.ml-page .mu-places>b{font-size:15px;color:#0a1a33;white-space:nowrap}
.ml-page .mu-places ul{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.ml-page .mu-places li{padding:5px 12px;border-radius:99px;background:#eef8fa;font-size:13.5px;font-weight:600;color:#072346;white-space:nowrap}
.ml-page .mu-places .mu-places__more{background:#fdebe6;color:#a8361f}
@container klw (max-width:1000px){.ml-page .mu-local{grid-template-columns:minmax(0,1fr)}.ml-page .mu-local__ph{aspect-ratio:3/2;min-height:0}}
@container klw (max-width:767px){.ml-page .mu-local__ph{display:none}}
@container klw (max-width:1000px){.ml-page .mu-lcards{grid-auto-rows:auto}}   /* Tweaks 2: no empty foot in the narrower panel */
@container klw (max-width:600px){.ml-page .mu-lcards{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:400px){.ml-page .mu-ltiles{grid-template-columns:minmax(0,1fr)}}
/* §12 delivery */
.ml-page .klw-expect strong{color:#0a1a33}
/* §13 formats: the programme cell tinted, coloured delivery chips, a tick per benefit */
.ml-page .klw-cmp .mu-fmt{display:flex;align-items:center;gap:10px;padding:10px 14px;border-radius:12px;background:color-mix(in srgb,var(--c) 12%,#fff);color:#0a1a33;white-space:nowrap}
.ml-page .klw-cmp .mu-fmt svg{flex:none;color:var(--c)}
.ml-page .klw-fmt td small{display:block;font-size:12.5px;color:#646c80}
.ml-page .mu-chip{margin:2px 4px 2px 0;padding:3px 12px;font-size:13px;font-weight:600}
.ml-page .mu-chip--o{background:#dcf4f3;color:#0b6f6c}
.ml-page .mu-chip--v{background:#efe3f5;color:#7a2f92}
.ml-page .mu-chip--b{background:#e3f3d9;color:#3a7a08}
.ml-page .mu-kb{display:flex;gap:8px;align-items:flex-start}
.ml-page .klw-cmp .mu-kb svg{flex:none;margin-top:2px;color:#4ca10a}
/* §16 reviews: square logos; the reviews link between two lines */
.ml-page .ml-rvlogo{width:60px;height:60px}
.ml-page .ml-rvlogo img{width:60px;height:60px;margin:0;object-fit:contain}
.ml-page .mu-more{display:flex;align-items:center;gap:18px;margin:18px 0 0}
.ml-page .mu-more::before,.ml-page .mu-more::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,rgba(20,184,180,0),#14b8b4)}
.ml-page .mu-more::after{background:linear-gradient(90deg,#14b8b4,rgba(20,184,180,0))}
.ml-page .mu-more .klw-link{color:#072346!important;font-size:16px}
/* §17 practice: a photo on each card, the sector on it */
.ml-page .mu-case{overflow:hidden;padding:0}
.ml-page .mu-case__ph{position:relative;aspect-ratio:2/1;overflow:hidden}
.ml-page .mu-case__ph picture,.ml-page .mu-case__ph img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ml-page .mu-case__tag{position:absolute;top:12px;left:12px;display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:99px;background:rgba(255,255,255,.95);color:#0a1a33;font-size:13.5px;font-weight:700;line-height:1.3;box-shadow:0 6px 14px -8px rgba(7,35,70,.5)}
.ml-page .mu-case__tag svg{color:var(--c)}
@container klw (max-width:767px){.ml-page .mu-case__ph{aspect-ratio:auto;padding:14px 16px 0}.ml-page .mu-case__ph picture{display:none}.ml-page .mu-case__tag{position:static}}
/* §18 insights */
.ml-page #ml-insights .ml-g5{row-gap:0}
.ml-page .mu-ins{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;align-content:start;margin-bottom:16px;padding:20px}   /* icon · title · line share rows across a row (U14) */
.ml-page .mu-ins h3{margin-top:14px;font-size:17px;font-weight:800;line-height:1.25}
.ml-page .mu-ins p{margin-top:6px;font-size:14px;line-height:1.5;color:#646c80}
/* §19 related: icon · title · line · the hub tab it opens */
.ml-page .mu-rel{grid-template-columns:auto minmax(0,1fr);align-items:start;padding:20px}
.ml-page .mu-rel .ml-relt{display:flex;flex-direction:column;height:100%}
.ml-page .mu-rel em{display:inline-flex;align-items:center;gap:6px;margin-top:auto;padding-top:10px;font-style:normal;font-size:14px;font-weight:700;color:#072346}
.ml-page .mu-rel:hover em svg{transform:translateX(3px)}
.ml-page .mu-rel em svg{transition:transform .2s}
/* §21 CTA: the range band on deep navy, the photo right; the mock-up's points and service strip */
.ml-page .kaf-cta{position:relative;background:radial-gradient(70% 120% at 0% 0%,#133a5d 0,rgba(19,58,93,0) 60%),linear-gradient(100deg,#001e3c 0,#072346 60%,#0b2e52 100%)}
.ml-page .kaf-cta__ph::after{background:linear-gradient(90deg,rgb(7,35,70) 0,rgba(8,38,74,.9) 12%,rgba(9,41,77,.66) 26%,rgba(10,43,79,.36) 42%,rgba(10,45,81,.12) 60%,rgba(11,46,82,0) 76%)}
.ml-page .kaf-cta h2 span{color:#f9a48f}
.ml-page .mu-cpts{display:flex;flex-wrap:wrap;gap:10px 22px;margin:18px 0 0;padding:0;list-style:none}
.ml-page .mu-cpts li{display:flex;align-items:center;gap:10px;font-weight:700;color:#fff}
.ml-page .mu-cpts svg{flex:none;color:#5fd6d3}
/* Tweaks 2: the two buttons on one line */
.ml-page .kaf-cta__in>.mu-ctas{max-width:none;flex-wrap:nowrap}
.ml-page .mu-ctas .klw-hbtn{width:auto;padding:0 26px}
@container klw (max-width:767px){.ml-page .kaf-cta__in>.mu-ctas{flex-wrap:wrap}.ml-page .mu-ctas .klw-hbtn{width:100%}}
/* Tweaks 2 (user: "overfitting … very similar sections"): the mock-ups' own shapes, not Nigeria's.
   The tinted sections are the mock-ups' floating rounded panels, inset from the page's edges */
.ml-page .klw-sec--tint{margin:0 24px;border:1px solid #d9eff3;border-radius:32px;background:linear-gradient(180deg,#e2f5f8 0,#f0fafb 55%,#f7fcfd 100%);box-shadow:0 30px 60px -48px rgba(7,35,70,.45)}
@container klw (max-width:767px){.ml-page .klw-sec--tint{margin:0 8px;border-radius:22px}}
/* §4 featured: the mock-up's light card; tag · title · line · meta · link share rows across a row */
.ml-page .mu-fcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:18px;row-gap:0;margin:0;padding:0;list-style:none}
.ml-page .mu-fcs>li{display:grid;grid-row:span 5;grid-template-rows:subgrid;margin-bottom:18px}
.ml-page .mu-fc{display:grid;grid-row:1/-1;grid-template-rows:subgrid;grid-template-columns:auto minmax(0,1fr);column-gap:16px;row-gap:0;padding:20px;color:inherit!important}
.ml-page .mu-fc>.mu-ic{grid-column:1;grid-row:1/span 3;align-self:start}
.ml-page .mu-fc>.klw-tag,.ml-page .mu-fc__t,.ml-page .mu-fc__l{grid-column:2}
.ml-page .mu-fc>.klw-tag{justify-self:start;align-self:start}
.ml-page .mu-fc__t{display:block;margin-top:10px;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:18px;font-weight:800;line-height:1.28;color:#0a1a33}
.ml-page .mu-fc__l{display:block;margin-top:6px;font-size:14.5px;line-height:1.5;color:#646c80}
.ml-page .mu-fc__m{grid-column:1/-1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin-top:16px;padding-top:14px;border-top:1px solid #e6eaf0;font-size:13.5px;line-height:1.35;color:#3a4357}
.ml-page .mu-fc__m>span{display:flex;align-items:center;gap:8px}
.ml-page .mu-fc__m>span+span{padding-left:14px;border-left:1px solid #e6eaf0}
.ml-page .mu-fc__m svg{flex:none;color:var(--c)}
.ml-page .mu-fc__go{grid-column:1/-1;display:inline-flex;align-items:center;gap:6px;align-self:end;margin-top:14px;font-size:15px;font-weight:800;color:#072346;transition:color .2s}
.ml-page .mu-fc:hover .mu-fc__go{color:#c9452a}
@container klw (max-width:1000px){.ml-page .mu-fcs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .mu-fcs{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:420px){.ml-page .mu-fcs>li,.ml-page .mu-fc{grid-row:auto;grid-template-rows:none}.ml-page .mu-fc{grid-template-columns:minmax(0,1fr)}.ml-page .mu-fc>.mu-ic{grid-row:auto;margin-bottom:10px}.ml-page .mu-fc>.klw-tag,.ml-page .mu-fc__t,.ml-page .mu-fc__l{grid-column:1}}
/* §7 compare (Tweaks 3): three options, the user picks */
.ml-page .mu-opt{margin:34px 0 14px;font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#c9452a}
.ml-page .klw-head+.mu-opt{margin-top:6px}
.ml-page .mu-cAs,.ml-page .mu-cBs,.ml-page .mu-cCs{margin:0;padding:0;list-style:none}
.ml-page .mu-cA small,.ml-page .mu-cB small,.ml-page .mu-cC small,.ml-page .mu-cC__lab span{display:block;font-size:11.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:color-mix(in srgb,var(--c,#072346) 70%,#0a1a33)}
/* A: four cards side by side, five rows shared */
.ml-page .mu-cAs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));column-gap:16px}
.ml-page .mu-cAs>li{display:grid;grid-row:span 5;grid-template-rows:subgrid;margin-bottom:16px}
.ml-page .mu-cA{display:grid;grid-row:1/-1;grid-template-rows:subgrid;row-gap:0;overflow:hidden;padding:0 0 18px;border-top:5px solid var(--c);color:inherit!important}
.ml-page .mu-cA__h{display:flex;flex-direction:column;align-items:flex-start;gap:10px;padding:18px 20px;background:color-mix(in srgb,var(--c) 10%,#fff)}
.ml-page .mu-cA__h b{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:18px;font-weight:800;line-height:1.28;color:#0a1a33}
.ml-page .mu-cA__q{display:block;margin:0 20px;padding:14px 0 12px;border-bottom:1px solid #e6eaf0;font-size:14.5px;line-height:1.5;color:#3a4357}
.ml-page .mu-cA__q small{margin-bottom:4px}
.ml-page .mu-cA__go{display:inline-flex;align-items:center;gap:6px;align-self:end;margin:14px 20px 0;font-size:15px;font-weight:800;color:#072346;transition:color .2s}
.ml-page .mu-cA:hover .mu-cA__go{color:#c9452a}
/* B: a level track over the cards; the "when" as the card's lead */
.ml-page .mu-trk{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-bottom:14px}
.ml-page .mu-trk__s{position:relative;display:flex;align-items:center;justify-content:center;height:40px;border-radius:999px;font-size:14px}
.ml-page .mu-trk__s b{font-weight:800}
.ml-page .mu-trk__s--f{background:#dff5f4;color:#0b6f6c}
.ml-page .mu-trk__s--i{background:#efe3f5;color:#7a2f90}
.ml-page .mu-trk__s--a{background:#e4f3d8;color:#3c7a0a}
.ml-page .mu-trk__s+.mu-trk__s::before{content:"";position:absolute;left:-16px;top:50%;width:16px;height:3px;background:linear-gradient(90deg,#14b8b4,#a045b8)}
.ml-page .mu-cBs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));column-gap:16px}
.ml-page .mu-cBs>li{display:grid;grid-row:span 7;grid-template-rows:subgrid;margin-bottom:16px}
.ml-page .mu-cB{display:grid;grid-row:1/-1;grid-template-rows:subgrid;row-gap:0;padding:20px;color:inherit!important}
.ml-page .mu-cB>.mu-ic{justify-self:start}
.ml-page .mu-cB__t{margin-top:12px;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:18px;font-weight:800;line-height:1.28;color:#0a1a33}
.ml-page .mu-cB__lv{display:none;margin-top:8px}
.ml-page .mu-cB__w{display:block;margin-top:12px;padding:12px 14px;border-left:4px solid var(--c);border-radius:4px 12px 12px 4px;background:color-mix(in srgb,var(--c) 8%,#fff);font-size:14.5px;line-height:1.5;color:#0a1a33}
.ml-page .mu-cB__w small{margin-bottom:4px}
.ml-page .mu-cB__r{display:flex;gap:10px;align-items:flex-start;margin-top:12px;font-size:14px;line-height:1.5;color:#3a4357}
.ml-page .mu-cB__r svg{flex:none;margin-top:2px;color:var(--c)}
.ml-page .mu-cB__r strong{color:#0a1a33}
.ml-page .mu-cB__go{display:inline-flex;align-items:center;gap:6px;align-self:end;margin-top:16px;font-size:15px;font-weight:800;color:#072346;transition:color .2s}
.ml-page .mu-cB:hover .mu-cB__go{color:#c9452a}
/* C: one strip per course, the three answers across */
.ml-page .mu-cC__lab,.ml-page .mu-cC{display:grid;grid-template-columns:minmax(0,1.15fr) repeat(3,minmax(0,1fr)) 28px;column-gap:24px}
.ml-page .mu-cC__lab{padding:0 22px 8px 28px}
.ml-page .mu-cC__lab span{color:#646c80}
.ml-page .mu-cCs{display:grid;gap:12px}
.ml-page .mu-cC{position:relative;align-items:center;overflow:hidden;padding:18px 22px 18px 28px;color:inherit!important}
.ml-page .mu-cC::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:var(--c)}
.ml-page .mu-cC__h{display:flex;flex-direction:column;align-items:flex-start;gap:8px}
.ml-page .mu-cC__h b{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:17.5px;font-weight:800;line-height:1.28;color:#0a1a33}
.ml-page .mu-cC__v{font-size:14.5px;line-height:1.5;color:#3a4357}
.ml-page .mu-cC__v small{display:none;margin-bottom:4px}
.ml-page .mu-cC__go{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:color-mix(in srgb,var(--c) 12%,#fff);color:var(--c);transition:transform .2s}
.ml-page .mu-cC:hover .mu-cC__go{transform:translateX(3px)}
@container klw (max-width:1000px){.ml-page .mu-cAs,.ml-page .mu-cBs{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .mu-trk{display:none}.ml-page .mu-cB__lv{display:block}
 .ml-page .mu-cC__lab{display:none}.ml-page .mu-cC{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:14px;align-items:start}.ml-page .mu-cC__h{grid-column:1/-1;flex-direction:row;align-items:center;justify-content:space-between}.ml-page .mu-cC__v small{display:block}.ml-page .mu-cC__go{display:none}}
@container klw (max-width:600px){.ml-page .mu-cAs,.ml-page .mu-cBs{grid-template-columns:minmax(0,1fr)}.ml-page .mu-cAs>li,.ml-page .mu-cA,.ml-page .mu-cBs>li,.ml-page .mu-cB{grid-row:auto;grid-template-rows:none}.ml-page .mu-cC{grid-template-columns:minmax(0,1fr)}.ml-page .mu-cC__h{flex-direction:column;align-items:flex-start}}
/* §8 journey: five numbered step cards across, chevrons between; the outcomes card under them */
.ml-page .mu-jys{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));column-gap:26px;row-gap:0;margin:0;padding:0;list-style:none}
.ml-page .mu-jy{position:relative;display:grid;grid-row:span 3;grid-template-rows:subgrid;justify-items:center;row-gap:0;margin:16px 0 22px;padding:30px 16px 20px;text-align:center;background:linear-gradient(180deg,color-mix(in srgb,var(--c) 9%,#fff) 0,#fff 75%)}
.ml-page .mu-jy__n{position:absolute;top:-16px;left:50%;transform:translateX(-50%);display:grid;place-items:center;width:32px;height:32px;border:3px solid #fff;border-radius:50%;background:var(--c);color:#fff;font-size:14px;font-weight:800;line-height:1;box-shadow:0 4px 10px rgba(7,35,70,.15)}
.ml-page .mu-jy h3{margin:14px 0 0;font-size:17px;font-weight:800;line-height:1.28}
.ml-page .mu-jy p{margin:8px 0 0;font-size:14px;line-height:1.5;color:#646c80}
.ml-page .mu-jy__chev{position:absolute;top:50%;right:-23px;display:grid;place-items:center;width:20px;transform:translateY(-50%);color:#14b8b4}
.ml-page .mu-jo{display:grid;grid-template-columns:230px minmax(0,1fr);gap:18px 28px;align-items:center;padding:22px 26px}
.ml-page .mu-jo__h{display:flex;align-items:center;gap:14px}
.ml-page .mu-jo__h h3{margin:0;font-size:20px;font-weight:800}
.ml-page .mu-jo__h p{margin:2px 0 0;font-size:14px;color:#646c80}
.ml-page .mu-jo ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px 12px;margin:0;padding:0;list-style:none}
.ml-page .mu-jo li{display:flex;align-items:center;gap:10px;padding:10px 12px;border:1px solid #e6eaf0;border-radius:12px;background:#f6fbfc;font-size:14.5px;line-height:1.4;color:#0a1a33}
.ml-page .mu-jo .klw-tick{flex:none;margin-top:0}
@container klw (max-width:1000px){.ml-page .mu-jys{grid-template-columns:repeat(3,minmax(0,1fr))}.ml-page .mu-jy__chev{display:none}.ml-page .mu-jo{grid-template-columns:minmax(0,1fr)}.ml-page .mu-jo ul{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .mu-jys{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:420px){.ml-page .mu-jys,.ml-page .mu-jo ul{grid-template-columns:minmax(0,1fr)}}
/* §12 delivery: an open timeline on the five-colour line; phones: the line down the left */
.ml-page .mu-tls{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));column-gap:24px;row-gap:0;margin:6px 0 28px;padding:0;list-style:none}
.ml-page .mu-tls::before{content:"";position:absolute;top:35px;left:10%;right:10%;height:4px;border-radius:2px;background:linear-gradient(90deg,#14b8b4,#f7931a,#a045b8,#991ba2,#4ca10a)}
.ml-page .mu-tl{position:relative;display:grid;grid-row:span 4;grid-template-rows:subgrid;justify-items:center;row-gap:0;text-align:center}
.ml-page .mu-tl__dot{display:grid;place-items:center;width:74px;height:74px;border:4px solid color-mix(in srgb,var(--c) 35%,#fff);border-radius:50%;background:#fff;color:var(--c);box-shadow:0 0 0 6px #f9fafc,0 12px 24px -14px rgba(7,35,70,.5)}
.ml-page .mu-tl small{margin-top:16px;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:color-mix(in srgb,var(--c) 75%,#0a1a33)}
.ml-page .mu-tl h3{margin:4px 0 0;font-size:17px;font-weight:800;line-height:1.28}
.ml-page .mu-tl p{margin:8px 0 0;font-size:14px;line-height:1.5;color:#646c80}
@container klw (max-width:900px){.ml-page .mu-tls{grid-template-columns:minmax(0,1fr);row-gap:22px}.ml-page .mu-tls::before{top:10px;bottom:10px;left:35px;right:auto;width:4px;height:auto;background:linear-gradient(180deg,#14b8b4,#f7931a,#a045b8,#991ba2,#4ca10a)}.ml-page .mu-tl{grid-row:auto;grid-template-rows:none;grid-template-columns:74px minmax(0,1fr);column-gap:18px;justify-items:start;text-align:left}.ml-page .mu-tl__dot{grid-row:1/span 3}.ml-page .mu-tl>:not(.mu-tl__dot){grid-column:2}.ml-page .mu-tl small{margin-top:6px}}
"""

JS = r"""<script>
(function(){
if(window.mlInit)return;window.mlInit=1;
var faqs=document.querySelectorAll('.ml-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.ml-page a[href^="#ml-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});});
/* the catalogue accordion: one area open at a time */
var its=[].slice.call(document.querySelectorAll('.ml-page .mu-acc__it'));
its.forEach(function(it){it.querySelector('.mu-acc__h').addEventListener('click',function(){var open=!it.classList.contains('is-open');
 its.forEach(function(o){var on=o===it&&open;o.classList.toggle('is-open',on);o.querySelector('.mu-acc__h').setAttribute('aria-expanded',on?'true':'false');o.querySelector('.mu-acc__p').hidden=!on;});});});
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')
CSS = REFCSS + NG

# ---------------------------------------------------------------- write: ONE html widget (no form: kti.elEncode takes a page without markers as one HTML widget)
page = FONTS + f"<style>{CSS.strip()}</style>\n" + '<div class="ml-page klw kaf" data-site-footer>\n' + "\n".join(H1) + "\n</div>\n" + JS + "\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|Afghanistan|Denmark", body), "placeholder or the live page's Denmark slip left"
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != COUNTRY]
assert not [o for o in OTHERS if o.lower() in body.lower()], [o for o in OTHERS if o.lower() in body.lower()]
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in page and "<!--kti:el:" not in page and "ml-enquire" not in page
for a in re.findall(r'<a\b[^>]*href="' + re.escape(CONTACT) + r'"[^>]*>', body):
    assert 'target="_blank"' in a, a
for h in re.findall(r'href="(#[^"]+)"', body):
    assert h[1:] in ids, h
assert "hand" not in re.findall(r'class="[^"]*"', body).__str__(), "no handwritten lines"
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {len(H1)} sections ({', '.join(map(_id, H1))})")
