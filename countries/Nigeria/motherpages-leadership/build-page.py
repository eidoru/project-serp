#!/usr/bin/env python3
"""Nigeria · Leadership mother page ("Leadership Training Courses in Nigeria"), builder. Round 3 (2026-12-02).

  python3 -I countries/Nigeria/motherpages-leadership/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/nigeria-motherpages-leadership.html)

User, 2026-12-02: "Can we try emulating Afghanistan's look and structure? But keep the color palette in Nigeria. Also,
remove the handwritten taglines in all sections." So the page is built on the reference page's own design system:
  * markup: the reference's classes (`.klw` sections and cards, the page's `.kaf` blocks), Nigeria's words;
  * CSS: the reference stylesheet itself, read from products/motherpages-leadership/reference/afghanistan-reference.html
    at build time and recoloured to Nigeria's palette (recolour_hex() below), plus a small Nigeria layer (enquiry form,
    picture-card banners, phone tables). Fonts as the reference: Plus Jakarta Sans + Inter.
  * all 21 sections of the approved section map are kept (user, 2026-12-02: "Keep the 21 sections"), in the reference's
    order where they overlap; the organisations' logo strip is its own section, as the reference; no handwritten lines,
    no skyline backdrops.
Elementor site: three widget parts joined by marker comments (HTML · <!--kti:el:shortcode--> · shortcode · <!--kti:el:html-->
· HTML), saved with kti.elCreate / kti.elPut (products/motherpages-leadership/LEADERSHIP-PAGE.md → Saving on an Elementor
site). The first wrapper carries data-site-footer (the site's own footer is the global KTI footer).
Round 1 (mock-up look) and round 2 (reference structure, mock-up look) builders: git history (2026-12-02).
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
FORM_ID = S.number("enquiry form id")
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
CITIES = [c.strip() for c in re.sub(r"\(\d+\).*", "", S.field("cities")).split(":", 1)[1].split(",")]
REF = os.path.join(ROOT, "products", "motherpages-leadership", "reference", "afghanistan-reference.html")
ext = kb.ext
PHONE = None   # no phone line in the enquiry panel (user, 2026-12-02: "It's on the form already": the form's Contact Number, +234)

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

# ---------------------------------------------------------------- photos (stand-ins: DOMAIN.md → Stand-in images)
PHOTOS = {"IMG-01": ("2026/10/customized-corporate-training-nigeria-hero.webp", 8442, 1915, 821),          # hero
          "IMG-06": ("2026/10/21st-century-skills-nigeria-abuja-business-district.webp", 8501, 1190, 1322)}  # CTA band
# IMG-07 (enquiry side) dropped 2026-12-02 (user: the side panel "not too image-focused")
STRIP = [("2026/10/frieslandcampina-logo.webp", 200, 150, "FrieslandCampina Development Centre AMEA Pte Ltd"),
         ("2026/10/itol-asia-logo.webp", 200, 150, "ITOL ASIA"), ("2026/10/nanyang-polytechnic-logo.webp", 200, 150, "Nanyang Polytechnic"),
         ("2026/10/alexandra-hospital-logo.webp", 200, 150, "Alexandra Hospital"), ("2026/10/singapore-police-force-logo.webp", 200, 150, "Singapore Police Force"),
         ("2026/10/gammon-construction-logo.webp", 200, 150, "Gammon Construction"), ("2026/10/sim-group-logo.webp", 200, 96, "SIM Group"),
         ("2026/10/global-psa-logo.webp", 168, 81, "Global PSA")]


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


# tone names (DESIGN.md → ROT) → the reference's accent variables (recoloured to these Nigeria colours below)
TV = {"green": "green", "amber": "orange", "indigo": "purple", "teal": "teal", "coral": "red"}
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
ENQ = "#ml-enquire"

H1, H2 = [], []
H = H1
def sec(sid, body, cls="klw-sec", wrap=True):
    H.append(f'<section id="ml-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ §1 HERO (the reference's hero)
hfacts = [("users", "Emerging to senior leaders"), ("monitor", "Onsite, virtual or blended"), ("pin", f"Delivered across {COUNTRY}"),
          ("spark", "Customised to your organisation")]
sec("hero", f'''<div class="klw-hero__bg" data-img="IMG-01">{pic("IMG-01", "60% 30%", hero=True)}</div>
<div class="klw-wrap klw-hero__in">
<div class="klw-hero__copy"><p class="klw-hero__eye">Leadership development for Nigerian organisations</p>
<h1 id="ml-h1"><span class="ml-l">Leadership Training</span> <span class="ml-l">Courses <span>in {COUNTRY}</span></span></h1>
<p class="klw-hero__sub">Build better leaders. Drive real business results.</p>
<p class="klw-hero__p">Develop leadership capability from emerging supervisors to senior leaders through practical corporate training in communication, coaching, team leadership, strategy, change and performance. Explore {N} leadership courses for organisations in {COUNTRY}, onsite or virtually.</p>
<div class="klw-hero__ctas"><a class="klw-hbtn klw-hbtn--fill" href="#ml-catalogue">Browse all {N} courses</a><a class="klw-hbtn klw-hbtn--line" href="{ENQ}">Request a proposal</a></div></div>
<ul class="klw-hfacts">{"".join(f"<li>{I(i)}<span>{t}</span></li>" for i, t in hfacts)}</ul></div>''', "klw-hero kaf-hero", wrap=False)

# ================================================================ §4 FEATURED → "Popular" picture cards (the reference)
feat = [("chart", "green", "Foundations", "Foundations of Leadership", "Core leadership skills, mindset and confidence to lead well.", "Emerging leaders"),
        ("users", "amber", "Foundations", "Leadership Skills for New Managers", "Essential skills to lead people and deliver results.", "New managers"),
        ("msg", "indigo", "Communication", "Leadership Communication", "Communicate with clarity, influence and confidence.", "All leaders"),
        ("sprout", "coral", "People & teams", "Coaching and Mentoring Skills", "Coaching skills that unlock potential in your team.", "Managers"),
        ("cycle", "teal", "Change & crisis", "Change Management and Leadership", "Help your team navigate change with confidence.", "All leaders"),
        ("crown", "amber", "Strategy", "Strategic Leadership", "Strategic thinking, decisions and executive presence.", "Senior leaders")]
FEAT_PIC = {"Foundations of Leadership": "found", "Leadership Skills for New Managers": "mgr", "Leadership Communication": "comm",
            "Coaching and Mentoring Skills": "coach", "Change Management and Leadership": "change", "Strategic Leadership": "strat"}
def fcard(i, t, g, c, l, a):
    inner = (f'<span class="klw-pcard__img"><span class="klw-ban ml-ban">{BIGI(FEAT_PIC[c], 60)}</span></span>'
             f'<span class="kaf-fc__b"><span class="ml-fcg">{g}</span><b>{c}</b><small>{l}</small><span class="kaf-meta"><span>{I("users", 15)}{a}</span><span>{I("chart", 15)}{C(c)["level"]}</span></span>'
             f'<span class="ml-fcgo" aria-hidden="true">{I("arrow", 18)}</span></span>')
    return "<li>" + link(C(c)["url"], inner, "klw-pcard kaf-fc", t) + "</li>"
sec("featured", head("Featured leadership courses", two("Popular Leadership Courses", f"in {COUNTRY}"),
        "Six courses organisations ask for most, from a first leadership role to the executive table.")
    + '<ul class="kaf-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ §5 CATALOGUE → area list + numbered list (the reference)
AREA_IC = [("book", "green"), ("user", "amber"), ("users", "coral"), ("msg", "indigo"), ("heart", "teal"), ("compass", "amber"), ("cycle", "coral"),
           ("gear", "teal"), ("building", "indigo")]   # one per area of course-catalogue.md (9 since 2026-12-02)
assert len(AREA_IC) == len(AREAS), len(AREAS)
side = (f'<li><button type="button" class="kaf-fb is-on" data-cat="all" aria-pressed="true">{I("list", 18)}<span>All leadership courses</span><b>{N}</b></button></li>'
        + "".join(f'<li><button type="button" class="kaf-fb" data-cat="a{k + 1}" aria-pressed="false"{cv(AREA_IC[k][1])}>{I(AREA_IC[k][0], 18)}<span>{a["name"]}</span><b>{len(a["courses"])}</b></button></li>'
                  for k, a in enumerate(AREAS)))
rows, n = [], 0
for k, a in enumerate(AREAS):
    for c in a["courses"]:
        n += 1
        rows.append(f'<li data-cat="a{k + 1}">' + ext(c["url"], f'<span class="kaf-n">{n:02d}</span><span class="kaf-t">{c["name"]}</span>{I("arrow", 16)}')
                    .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1) + "</li>")
sec("catalogue", f'''<div class="kaf-headrow kaf-headrow--search">{head("Our complete leadership course list", two(f"All {N}", "Leadership Courses"),
        f"Explore every leadership course we run in {COUNTRY}. Choose a capability area or search, then open any course to see its objectives, outline and delivery options.")}
<div class="kaf-search kaf-search--sm"><form class="kaf-sform" role="search"><label class="kaf-sr" for="ml-q">Search the {N} leadership courses</label><span class="kaf-sform__ic">{I("search", 18)}</span><input id="ml-q" class="kaf-q" type="search" placeholder="Search courses…" autocomplete="off"><button type="submit">Search</button></form></div></div>
<div class="kaf-all"><ul class="kaf-side" aria-label="Capability areas">{side}</ul>
<div class="kaf-listwrap"><ol class="kaf-list" tabindex="0" aria-label="Leadership courses">{"".join(rows)}</ol>
<div class="ml-pager"><p class="kaf-status" aria-live="polite">Showing <b class="kaf-count">{N}</b> of {N} courses</p><div class="kaf-arrows ml-arr"><button type="button" class="kaf-lprev" aria-label="Previous courses" disabled>{I("chevl", 18)}</button><span class="ml-dots" role="group" aria-label="Pages of courses"></span><button type="button" class="kaf-lnext" aria-label="Next courses">{I("chevr", 18)}</button></div></div>
<p class="kaf-empty" hidden>No course matches your search. <button type="button" class="kaf-reset">Show all {N} courses</button></p></div></div>''', "klw-sec klw-sec--tint")

# ================================================================ §2 WHAT IS (intro + category cards + glass strip)
caps = [("user", "green", "Lead yourself", "Build self-awareness, discipline and personal effectiveness."),
        ("users", "amber", "Lead a team", "Communicate, delegate and create high-performing teams."),
        ("sprout", "teal", "Develop others", "Coach, give feedback and grow future leaders."),
        ("trend", "coral", "Lead change", "Inspire, align and sustain change in a complex environment.")]
facts = [("target", "green", "Best for", "Organisations of all sizes"), ("chart", "indigo", "Common goals", "Stronger leaders, better performance"),
         ("users", "amber", "Learning levels", "Emerging to senior leaders"), ("clock", "teal", "Typical duration", "Half a day to 5 days"),
         ("monitor", "coral", "Delivery options", "Onsite, virtual or blended"), ("gear", "indigo", "Customisation", "Tailored to your industry and goals")]
sec("what", f'''<div class="klw-achieve"><div class="klw-intro"><p class="klw-eyebrow">Build capability, not just knowledge</p>
<h2 class="klw-intro__h">{two("What is leadership training", "for organisations?")}</h2><span class="klw-intro__rule"></span>
<p>Leadership training helps organisations develop the judgement, communication and people skills needed to lead effectively in today’s complex business environment.</p>
<p>It builds practical skills in delegation, coaching, team leadership, decision-making and change leadership, so leaders at all levels can drive stronger performance.</p>
<p>Our courses are designed for real workplace challenges, equipping Nigerian organisations with leaders who can build high-performing teams and deliver sustainable results.</p></div>
<ul class="klw-cats2 ml-caps">{"".join(f"<li class='ml-cap'{cv(t)}><span class='ml-cap__top'>{gic(i, t)}<span class='ml-cap__n'>{k + 1:02d}</span></span><h3>{a}</h3><p>{b}</p></li>" for k, (i, t, a, b) in enumerate(caps))}</ul></div>
<ul class="klw-strip klw-glass">{"".join(f"<li{cv(t)}>{I(i)}<b>{a}</b>{b}</li>" for i, t, a, b in facts)}</ul>
<p class="klw-avail ml-avail"><a href="#ml-catalogue">{I("book")}<span>Available courses: {N} courses across {len(AREAS)} capability areas</span></a></p>''')

# ================================================================ §3 PROBLEMS (stage cards → a real course each)
probs = [("users", "green", "New leaders", "Our specialists were promoted but were never taught how to lead.", "Build confidence in delegation, communication and team leadership from the first day.", "Foundations of Leadership"),
         ("chart", "amber", "Team performance", "Managers are doing the work instead of leading the people.", "Improve delegation, accountability and performance management across the team.", "Delegation and Empowerment"),
         ("msg", "indigo", "Communication", "Managers avoid the difficult conversations their teams need.", "Strengthen clarity, feedback and confidence in challenging situations.", "Leadership Communication"),
         ("sprout", "coral", "Talent development", "Our managers need to coach instead of constantly solving problems.", "Build the confidence and skills to develop people through coaching.", "Coaching and Mentoring Skills"),
         ("cycle", "teal", "Change", "People understand the strategy but struggle to lead the change.", "Strengthen change communication, judgement and alignment across teams.", "Change Management and Leadership"),
         ("crown", "amber", "Senior leadership", "Experienced managers need broader strategic leadership capability.", "Build the influence, judgement and presence that leading at executive level needs.", "Strategic Leadership")]
def prob(i, t, g, p, l, c):   # Tweaks 4: header · problem · line · recommended course, each a row shared across the cards of a row
    return (f'<li class="klw-card ml-prob"{cv(t)}><span class="ml-prob__top">{gic(i, t, 22)}{tag(g, t)}</span><h3>{p}</h3><p>{l}</p>'
            f'<span class="ml-prob__rec"><span class="klw-rec">Recommended course</span>' + ext(C(c)["url"], f'{c} {I("arrow", 16)}', "klw-link") + "</span></li>")
sec("problems", head("Start with the leadership problem", two("What are you trying to fix", "in your team?"))
    + '<ul class="klw-g3">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("compass", "Not sure which course is right?", "Tell us about your team’s goals and challenges, and we’ll recommend the best courses for your organisation.", "Get a recommendation", ENQ),
    "klw-sec klw-sec--tint")

# ================================================================ §6 PATHWAYS (glass cards, matching heads)
paths = [("user", "green", "Foundation", "Emerging leaders", "New to leadership? Build core skills, confidence and the right mindset early in your career.",
          ["Foundations of Leadership", "Transitioning to Leadership", "Building Your Leadership Identity"]),
         ("users", "amber", "Intermediate", "Managers & team leaders", "Lead people, not just work: people leadership, coaching and communication for higher performance.",
          ["Leadership Skills for New Managers", "Coaching and Mentoring Skills", "Leading High-Performance Teams"]),
         ("crown", "coral", "Advanced", "Senior leaders", "Drive strategic impact: shape strategy, influence at the highest levels and lead organisational change.",
          ["Strategic Leadership", "Transformational Leadership", "Leadership and Influence"])]
legend = [("green", 1, "Foundation", "core skills and essential knowledge"), ("amber", 2, "Intermediate", "build and apply your skills"),
          ("coral", 3, "Advanced", "senior leaders and complex challenges")]
def path(i, t, lv, nm, d, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="klw-num">{k + 1}</span>{c}') + "</li>" for k, c in enumerate(cs))
    return (f'<li class="klw-card klw-path"{cv(t)}><div class="klw-path__top"><span class="klw-path__ic">{I(i, 34)}</span><div>{tag(lv, t)}<h3>{nm}</h3><p>{d}</p></div></div>'
            f'<p class="klw-path__h">Start with</p><ol>{ol}</ol></li>')
sec("pathways", head("A path for every leadership stage", two("Who it’s for and", "where to start"),
        "Whether you’re an emerging leader, an experienced manager or a senior executive, there is a clear learning pathway to the right capabilities.")
    + '<ul class="klw-g3">' + "".join(path(*p) for p in paths) + "</ul>"
    + '<p class="klw-legend klw-card"><b>Course levels</b>' + "".join(
        f'<span><span class="klw-bars klw-bars--{b}"{cv(t)}><i></i><i></i><i></i></span><span><strong>{a}</strong> · {x}</span></span>' for t, b, a, x in legend) + "</p>"
    + gband("compass", "Not sure where to start?", "Tell us about your role, experience and goals, and we’ll recommend the best learning pathway for you or your team.", "Get a recommendation", ENQ))

# ================================================================ §7 COMPARE (cards with dark heads, rows shared)
cmp = [("users", "green", "Foundations of Leadership", "Ideal for new and emerging leaders.", "Build core leadership knowledge, mindset and practical skills.", "Emerging leaders, new managers and high-potential talent."),
       ("chart", "amber", "Leadership Skills for New Managers", "Best for people stepping up from doing the work to leading it.", "Shift from managing tasks to leading people and performance.", "New and recently promoted managers."),
       ("sprout", "coral", "Coaching and Mentoring Skills", "Choose this if you want to build coaching skills to develop others.", "Develop coaching capability to unlock individual and team potential.", "Leaders, managers and HR professionals who coach others."),
       ("crown", "indigo", "Strategic Leadership", "Designed for experienced leaders driving strategic change.", "Strengthen strategic thinking, influence and organisational impact.", "Senior leaders and executives shaping the future of their organisations.")]
def crow(icon, k, v):
    return f'<span class="klw-ccard__r">{I(icon, 18)}<span><strong>{k}</strong>{v}</span></span>'
def ccard(i, t, c, w, pu, b):
    inner = (f'<span class="klw-ccard__h">{gic(i, t, 22)}<b>{c}</b></span><span class="klw-ccard__b">'
             + crow("chart", "Level", C(c)["level"]) + crow("target", "When to choose", w) + crow("compass", "Main purpose", pu) + crow("users", "Best for", b) + "</span>")
    return "<li>" + ext(C(c)["url"], inner, "klw-ccard") + "</li>"
sec("compare", head("Shortlist with confidence", two("Compare popular", "courses"),
        "See how our most popular leadership courses differ, so you can choose the best fit for your goals, your team and your organisation.")
    + '<ul class="klw-ccards">' + "".join(ccard(*c) for c in cmp) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §8 JOURNEY (steps on cards + outcomes)
steps = [("user", "green", "Prepare", "Build self-awareness, understand your leadership style and set clear goals."),
         ("users", "amber", "Lead", "Apply core leadership skills to lead your team effectively."),
         ("sprout", "indigo", "Develop", "Grow others through coaching, feedback and development conversations."),
         ("msgs", "coral", "Influence", "Build influence, collaborate across teams and lead positive change."),
         ("trend", "teal", "Transform", "Drive strategic impact and create a high-performing, future-ready organisation.")]
outcomes = ["Greater leadership confidence in complex, high-pressure situations", "Clearer team direction, shared priorities and higher performance",
            "Stronger accountability for results across teams and functions", "Better coaching conversations and steadier people development",
            "More consistent, higher-quality decisions at every level", "Greater organisational alignment to strategy and long-term goals"]
st = [f'<li class="klw-card"{cv(t)}><span class="ml-jic">{I(i, 26)}<span class="ml-jn">{k + 1}</span></span><span class="ml-jt"><h3>{nm}</h3><p>{d}</p></span></li>'
      for k, (i, t, nm, d) in enumerate(steps)]
sec("journey", head("From individual contributor to organisational leader", two("Leadership development", "journey"),
        "Our leadership training helps you grow step by step, from building self-awareness to creating sustained organisational impact.")
    + f'<div class="klw-journey"><ol class="ml-jsteps">{"".join(st)}</ol><div class="klw-card klw-outc"><h3>{I("target", 24)}Outcomes</h3><ul>'
    + "".join(f'<li><span class="klw-tick">{I("check", 14)}</span>{o}</li>' for o in outcomes) + "</ul></div></div>")

# ================================================================ §9 SKILLS (category-style cards + the knowledge-to-capability strip)
skills = [("compass", "green", "Foundation", "Direction", "Set a clear vision, prioritise effectively and align your team to what matters most."),
          ("msg", "green", "Foundation", "Communication", "Communicate with clarity, listen actively and build trust across your organisation."),
          ("users", "amber", "Intermediate", "Delegation", "Empower others, delegate effectively and create accountability for results."),
          ("sprout", "amber", "Intermediate", "Coaching", "Use coaching skills to develop talent and unlock higher performance in your team."),
          ("share", "coral", "Advanced", "Influence", "Build influence, strengthen stakeholder relationships and lead change."),
          ("chart", "coral", "Advanced", "Strategic judgement", "Think strategically, make better decisions and navigate complexity with confidence.")]
sec("skills", head("The capabilities behind effective leadership", two("Skills &", "capabilities"),
        "Our courses develop the key skills and capabilities Nigerian leaders need to build high-performing teams and deliver lasting impact.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-cat klw-skill'{cv(t)}>{gic(i, t)}<div>{tag(lv, t)}<h3>{nm}</h3><p>{d}</p></div></li>" for i, t, lv, nm, d in skills) + "</ul>"
    + f'<div class="klw-k2c">{I("chart", 30)}<b>From knowledge to capability</b><span>Practical, hands-on leadership training that helps you apply learning in the real world, for your team and your organisation.</span>'
      f'<a class="klw-btn" href="#ml-catalogue">Explore leadership courses {I("arrow", 18)}</a></div>', "klw-sec klw-sec--tint")

# ================================================================ §10 APPLICATIONS (light glass cards)
apps = [("gear", "green", "Operations", ["Improve operational decision-making", "Build stronger team coordination", "Drive continuous improvement", "Lead change and new initiatives"]),
        ("chart", "indigo", "Sales", ["Inspire and motivate sales teams", "Build customer-focused leadership", "Improve performance conversations", "Drive a culture of accountability"]),
        ("users", "amber", "Customer service", ["Lead high-performing service teams", "Improve customer experience", "Handle difficult conversations", "Build resilience and service excellence"]),
        ("heart", "coral", "HR & people teams", ["Strengthen people leadership capability", "Lead organisational change", "Improve stakeholder management", "Build inclusive, high-trust workplaces"]),
        ("tree", "teal", "Project teams", ["Lead cross-functional teams", "Manage complex projects and stakeholders", "Improve communication and collaboration", "Drive successful project delivery"]),
        ("crown", "indigo", "Senior management", ["Strengthen strategic leadership", "Lead organisational transformation", "Improve executive communication", "Build high-performing leadership teams"])]
sec("applications", head("Leadership where work actually happens", two("Workplace", "applications"),
        "Our leadership training helps teams apply new skills to real workplace challenges, improving performance and collaboration across functions.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-fn'{cv(t)}><div class='klw-fn__h'>{gic(i, t)}<h3>{nm}</h3></div><ul>" + "".join(f"<li>{x}</li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps) + "</ul>"
    + gband("msgs", "Discuss your use cases", "Talk to our team about your departments’ challenges and how a leadership programme can be tailored to your organisation.", "Discuss your use cases", ENQ),
    "klw-sec klw-sec--work")

# ================================================================ §12 DELIVERY (the steps panel + what you can expect)
dsteps = [("search", "green", "Understand", "We learn about your organisation’s goals, challenges and team needs."),
          ("doc", "indigo", "Contextualise", "We tailor the content to your industry, context and real workplace scenarios."),
          ("users", "amber", "Learn", "Participants gain new knowledge, tools and frameworks from experienced facilitators."),
          ("gear", "coral", "Practise", "Through discussions, exercises and simulations, participants apply what they learn in a safe environment."),
          ("chart", "teal", "Apply", "Participants create action plans to use their new skills in the workplace.")]
expect = ["Expert-led, facilitated discussion", "Realistic leadership scenarios", "Practical exercises and tools", "Peer learning and experience sharing",
          "Guided reflection on personal and team growth", "Action planning for immediate impact", "Workplace application with follow-up guidance", "Learning materials and tools to keep"]
def dstep(k, i, t, nm, d):
    chev = f'<span class="klw-step__chev" aria-hidden="true">{I("chevr", 16)}</span>' if k < 4 else ""
    return (f'<li{cv(t)}><div class="klw-step__top"><span class="klw-tile3d">{I(i, 24)}</span><span><small>Step {k + 1}</small><b>{nm}</b></span></div>'
            f'<span class="klw-step__d">{d}</span>{chev}</li>')
sec("delivery", head("A practical learning experience", two("How training is", "delivered"),
        "Our training combines expert facilitation, real-world examples and interactive learning, so participants gain practical skills they can apply immediately.")
    + '<ol class="klw-steps">' + "".join(dstep(k, *s) for k, s in enumerate(dsteps)) + "</ol>"
    + f'<div class="klw-expect">{I("checkc", 40)}<b>What you can expect</b><ul>' + "".join(f"<li>{I('check', 18)}{x}</li>" for x in expect) + "</ul></div>")

# ================================================================ §13 FORMATS (table with a dark head)
fmts = [("coffee", "Lunch & learn", "1–2 hours", "Busy teams, awareness and quick learning", "ov", "High-impact, bite-sized learning with minimal disruption."),
        ("users", "Half-day", "3–4 hours", "Focused skill development and practical tools", "ovb", "Builds specific skills with interactive learning."),
        ("cal", "1-day", "1 day", "Core leadership capabilities and team development", "ovb", "Balanced depth and practical application."),
        ("cal", "2-day", "2 days", "In-depth learning, behaviour change and action planning", "ovb", "Greater depth, practice and sustained impact."),
        ("layers", "Multi-session", "Weeks to months", "Ongoing development and leadership programmes", "ovb", "Reinforces learning over time with real-world application."),
        ("gear", "Custom pathway", "Tailored", "Unique organisational needs and strategic priorities", "ovb", "A fully tailored experience aligned to your goals.")]
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
fh = [("users", "green", "Programme format"), ("clock", "amber", "Duration"), ("target", "indigo", "Best for"), ("monitor", "teal", "Delivery options"), ("star", "coral", "Key benefits")]
def frow(i, nm, du, bf, dl, kb_):
    chips = "".join(f'<span class="klw-chip klw-chip--on">{DEL[x]}</span>' for x in dl)
    return (f'<tr><th><span>{I(i, 20)}{nm}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips}</td><td data-l="Key benefit"><ul><li>{kb_}</li></ul></td></tr>')
sec("formats", head("Match the format to the outcome", two("Programme formats", "& duration"),
        "Choose a format that fits your goals, timeline and team availability. Every programme can run onsite, virtually or blended, and be tailored to your context.")
    + '<div class="klw-cmp klw-fmt"><table><thead><tr>' + "".join(f'<th><span><span class="klw-gic"{cv(t)}>{I(i, 20)}</span>{x}</span></th>' for i, t, x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("compass", "Help me choose the right format", "Tell us about your goals, audience and timeline, and we’ll recommend the best format for your team.", "Get a recommendation", ENQ),
    "klw-sec klw-sec--tint")

# ================================================================ §14 STANDARD VS CUSTOMISED
std = ["Research-based content and proven frameworks", "A structured learning journey and facilitation approach", "Interactive, practical, adult-learning methods",
       "High-quality learning materials and tools", "A focus on real-world application and clear outcomes"]
cus = ["Case studies and examples relevant to your industry", "Scenarios, role plays and discussions based on your context", "Language, terminology and organisational policies",
       "Focus areas aligned to your strategic goals", "Links to your current initiatives and challenges"]
ways = [("target", "green", "Contextualise", "Use your real business context and challenges."), ("user", "indigo", "Personalise", "Tailor to your people, roles and maturity level."),
        ("pin", "amber", "Localise", "Reflect the Nigerian operating environment."), ("trend", "coral", "Align", "Link to your strategic goals and initiatives."),
        ("trophy", "teal", "Measure", "Define relevant outcomes and success measures.")]
def stdbox(title, icon, t, items):
    return (f'<div class="klw-card klw-std__box"{cv(t)}><div class="klw-std__h"><span class="klw-ic">{I(icon, 24)}</span><h3>{title}</h3></div><ul>'
            + "".join(f"<li>{I('checkc', 20)}{x}</li>" for x in items) + "</ul></div>")
sec("custom", head("Consistency where it matters", two("Standard vs", "customised"),
        "We combine proven frameworks with the flexibility to tailor content, examples and activities to your organisation’s context, industry and goals.")
    + f'<div class="klw-std">{stdbox("What stays standard", "gear", "green", std)}{stdbox("What we customise", "spark", "amber", cus)}</div>'
    + '<ul class="klw-ways klw-card">' + "".join(f"<li{cv(t)}>{I(i, 26)}<b>{nm}</b>{d}</li>" for i, t, nm, d in ways) + "</ul>"
    + gband("gear", "Need a programme built around your organisation?", "See how we customise corporate training for teams across Nigeria.", "Discuss customised training", CUSTOM))

# ================================================================ §15 FACILITATORS
crit = [("cap", "green", "Subject expertise", "Deep knowledge of leadership topics, models and best practice."),
        ("users", "indigo", "Leadership experience", "Real-world leadership experience across diverse organisations."),
        ("user", "amber", "Audience fit", "Facilitators matched to your team’s level, function and learning needs."),
        ("building", "coral", "Industry relevance", "Experience in your industry or similar environments."),
        ("monitor", "teal", "Delivery capability", "Skilled in engaging, interactive and inclusive facilitation."),
        ("gear", "indigo", "Programme requirements", "Carefully matched to your goals, format and customisation needs.")]
sec("facilitators", head("The right expertise for the requirement", two("Expert", "facilitators"),
        "We match your programme with facilitators who have the right blend of subject expertise, leadership experience and industry knowledge.")
    + '<ul class="klw-g3">' + "".join(f"<li class='klw-card klw-fac'{cv(t)}>{I(i, 30)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in crit) + "</ul>"
    + gband("users", "Matched to your organisational goals", "We match facilitators to your objectives, audience and context for a relevant, engaging learning experience.", "Find the right facilitator", ENQ),
    "klw-sec klw-sec--tint")

# ================================================================ §17 TRAINING IN PRACTICE (example programmes, no results claimed: Q4)
prac = [("trend", "green", "From functional expert to people leader", "Manufacturing organisation",   # each line 3 lines at 1440 (user, 2026-12-02)
         "Newly promoted managers lack people-management skills, so team performance is uneven.",
         "New and emerging managers across operations, from first-line supervisors upwards.",
         "A blended programme on core management skills, communication and teamwork.",
         "Managers practise new techniques on live team projects to lift engagement."),
        ("users", "indigo", "Building a stronger leadership pipeline", "Financial services organisation",
         "A thin internal pipeline for senior roles and strong competition for key talent.",
         "High-potential employees across several business units, nominated by their managers.",
         "A multi-level leadership journey of training, coaching and stretch assignments.",
         "Participants lead real projects and build networks for broader leadership roles."),
        ("target", "amber", "Improving cross-functional collaboration", "Energy company",
         "Siloed teams and slow decision-making hold back the delivery of strategic projects.",
         "Mid- to senior managers from every function involved in the strategic projects.",
         "A customised programme on influence, stakeholder management and collaboration.",
         "Managers put new collaboration practices to work for faster decisions and delivery.")]
PROWS = [("alert", "Challenge"), ("users", "Audience"), ("bulb", "Solution"), ("gear", "Application")]
def case(i, t, nm, s, *vals):
    dl = "".join(f"<div><dt>{I(ri, 24)}{rk}</dt><dd>{v}</dd></div>" for (ri, rk), v in zip(PROWS, vals))
    return f'<li class="klw-card klw-case"{cv(t)}><div class="klw-case__h">{I(i, 44)}<span><small>{s}</small><b>{nm}</b></span></div><dl>{dl}</dl></li>'
sec("practice", head("From learning need to workplace action", two("Training in", "practice"),
        "Example programmes showing how leadership training is shaped around an organisation’s challenge. Illustrations of our approach, not client case studies.")
    + '<ul class="klw-g3">' + "".join(case(*p) for p in prac) + "</ul>")

# ================================================================ §18 INSIGHTS
ins = [("users", "green", "Promotion is not preparation", "Moving into a management role requires new skills, mindsets and support."),
       ("trend", "indigo", "Pathways beat one-off courses", "A structured learning journey builds deeper capability and lasting impact."),
       ("user", "amber", "Managers learn through practice", "Real progress happens when learning is applied to real workplace challenges."),
       ("layers", "coral", "Different levels need different depth", "Emerging, mid-level and senior leaders need different focuses to be effective."),
       ("gear", "teal", "Context changes application", f"Leadership principles stay constant, but how they are applied must reflect {COUNTRY}’s business environment.")]
sec("insights", head("Leadership development insights", two("Ideas that shape", "our programmes"))
    + '<ul class="klw-g3 ml-g5">' + "".join(f"<li class='klw-card klw-ins'{cv(t)}>{gic(i, t)}<div><h3>{a}</h3><p>{b}</p></div></li>" for i, t, a, b in ins) + "</ul>", "klw-sec klw-sec--tint")

# ================================================================ §19 RELATED TOPICS → the hub's tabs (DOMAIN.md)
rel = [("users", "green", "Mentoring & Coaching", "2017", "Develop people through structured coaching and mentoring approaches."),
       ("msg", "indigo", "Communication Skills", "2012", "Communicate with clarity, confidence and impact across your organisation."),
       ("users", "coral", "Teamwork and Collaboration", "20114", "Build stronger, more collaborative teams that deliver results."),
       ("gear", "teal", "Problem Solving & Decision Making", "20111", "Use structured thinking to solve problems and make better decisions."),
       ("swap", "amber", "Conflict Resolution", "2013", "Handle disagreement constructively and keep teams working together."),
       ("user", "indigo", "Personal Development", "20110", "Grow the self-management and personal effectiveness every leader relies on.")]
sec("related", head("Build the capabilities around leadership", two("Related", "topics"),
        "Explore related training categories to build complementary capabilities across your organisation.")
    + '<ul class="klw-g3">' + "".join("<li>" + link(f"{HUB}#elementor-tab-title-{n_}", f'{gic(i, t)}<span class="ml-relt"><h3>{a}</h3><p>{b}</p></span><span class="ml-relgo">{I("arrow", 18)}</span>', "klw-card klw-rel", t) + "</li>"
                                    for i, t, a, n_, b in rel) + "</ul>")

# ================================================================ §16 TESTIMONIALS (the reference's "real feedback") + the organisations' logo strip
# Source: knowlesti.sg's reviews page, as quoted on this site's leadership course pages (e.g. Leadership Skills for New
# Managers, read 2026-12-02). Record only: Critical Thinking · Appreciative Inquiry · Strategic Thinking courses.
revs = [("FrieslandCampina Development Centre AMEA Pte Ltd", "Yes, because it helped me learn the basics of critical thinking to generate new ideas, analyze articles, and make arguments."),
        ("ITOL ASIA", "Yes definitely, since it teaches a fresh, highly constructive approach to problem-solving and team collaboration."),
        ("Nanyang Polytechnic", "Yes, the strategic frameworks shared are highly practical and worth learning for career growth.")]
LOGO = {nm: (f, w, h) for f, w, h, nm in STRIP}
sec("testimonials", head("What our clients say", two("Real feedback.", "Real impact."))
    + '<ul class="kaf-rv3">' + "".join(f'<li class="kaf-rv ml-rv"><span class="ml-rvq">{I("quote", 22)}</span><blockquote>“{q}”</blockquote>'
                                    f'<p class="ml-rvby"><span class="ml-rvlogo"><img src="{UP}{LOGO[nm][0]}" alt="{nm} logo" width="{LOGO[nm][1]}" height="{LOGO[nm][2]}" loading="lazy" decoding="async"></span>'
                                    f'<span><b>{nm}</b><small>Course participant</small></span></p></li>' for nm, q in revs) + "</ul>",
    "klw-sec kaf-sec--cream")
# the organisations' logo strip (trust) removed 2026-12-04 (user, All mother pages · Tweaks 2: not in the mock-ups)

# ================================================================ §11 IN NIGERIA → the reference's flexible-delivery block with the country map
MAP = kb.country_map(os.path.dirname(HERE))
ZONE = ["green", "amber", "indigo", "coral", "teal", "green"]
kways = [("users", "green", "Face-to-face training", f"At your premises or a suitable venue across {COUNTRY}."),
         ("monitor", "indigo", "Online training", "Live, interactive sessions for teams wherever they work."),
         ("clock", "amber", "Half a day to five days", "From short half-day workshops to an intensive five-day programme."),
         ("spark", "coral", "Customised programmes", "Industry-relevant examples for your organisation and your teams’ cultures.")]
lg = "".join(f'<li{cv(ZONE[k])}><span class="kaf-lg__pin">{I("pin", 18)}</span><span><b>{cs[0]}</b><small>Training in {cs[0]} and the {z}</small></span></li>'
             for k, (z, cs) in enumerate(MAP.regions))
sec("local", f'''<div class="kaf-del2"><div class="kaf-del__l">{head("Built for real organisational contexts", two("Leadership training", f"in {COUNTRY}"),
        f"We deliver these courses across {COUNTRY}, including Lagos, Abuja, Port Harcourt and Kano, in {len(CITIES)} cities in all, onsite or live online, with experienced facilitators who understand your context.")}
<ul class="kaf-ways">{"".join(f"<li class='klw-card kaf-way'{cv(t)}>{gic(i, t)}<span><h3>{a}</h3><p>{b}</p></span></li>" for i, t, a, b in kways)}</ul></div>
<div class="kaf-del__map kaf-del__map--r3"><div class="kaf-mapbox">{MAP.svg()}</div><ul class="kaf-legend kaf-legend--v" aria-label="Map legend">{lg}</ul></div></div>''',
    "klw-sec klw-sec--soft")

# ================================================================ §21 CTA → the reference's range band (photo right)
sec("cta", f'''<div class="kaf-cta__ph" data-img="IMG-06">{pic("IMG-06", "50% 40%")}</div><div class="klw-wrap kaf-cta__in"><p class="klw-hero__eye">Invest in people. Build a stronger Nigeria.</p>
<h2>Build better leaders <span>across your organisation</span></h2>
<p>Equip your people with the skills, confidence and mindset to lead, inspire and deliver sustainable results. Beyond leadership, we offer corporate training in many other areas, each tailored to your organisation.</p>
<div class="klw-hero__ctas"><a class="klw-hbtn klw-hbtn--fill" href="{ENQ}">Request a proposal</a>{ext(HUB, "Explore our corporate training courses", "klw-hbtn klw-hbtn--line")}</div></div>''',
    "kaf-cta kaf-range", wrap=False)

# ================================================================ §20 FAQ: exactly 10, two columns of five (the reference)
QA = [
 ("What is leadership training?", "Leadership training helps people develop the skills, behaviours and mindset to lead effectively, influence others and deliver better results in today’s complex work environment."),
 ("Who is leadership training for?", "Anyone who leads people or work: emerging leaders and new supervisors, experienced managers and team leaders, and senior leaders and executives. Our courses are grouped by level so each group gets the right depth."),
 ("What are the main benefits?", "Leaders who communicate clearly, delegate and coach well, make sound decisions and lead change. For the organisation, that means stronger teams, better performance and a pipeline of future leaders."),
 ("How do I choose the right course?", "Start with your goals, your team’s current capability and the skills you want to strengthen. Tell us about them in the enquiry form and we will recommend the courses that fit."),
 ("Can you customise a course?", "Yes. Every course can be tailored with examples, scenarios and activities from your industry and organisation, and aligned to your strategic goals."),
 ("Do you offer different levels?", "Yes. Courses are marked Foundation (emerging leaders), Intermediate (managers and team leaders) or Advanced (senior leaders), so you can build a pathway from one level to the next."),
 ("Leadership or management training: what’s the difference?", "Leadership training focuses on influence, strategic thinking and inspiring others, while management training is more about planning, organising and day-to-day execution. Most managers need both."),
 ("Is live online training as effective as onsite?", "Live online training is interactive, with facilitated discussion, breakout exercises and practice, and suits teams spread across locations. Onsite training suits teams who can meet in one place; blended programmes combine both."),
 (f"Where and how is training delivered in {COUNTRY}?", f"Onsite at your premises, virtually (live online) or blended. We deliver across {COUNTRY}, including {', '.join(CITIES[:-1])} and {CITIES[-1]}."),
 ("How long are the courses, and what affects the cost?", "Courses run from half a day to 5 days, and longer programmes can run over several weeks. The cost depends on the format, the number of participants and how much customisation you need: send us your requirements and we will reply with a tailored quote within 1 working day.")]
assert len(QA) == 10
def faq(k, q, a):
    return (f'<details class="klw-faq" name="ml-faq"><summary><span class="ml-qn">{k:02d}</span><span>{q}</span><span class="ml-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Frequently asked questions", two("Common questions about our", "leadership training courses"))
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>",
    "klw-sec klw-sec--tint ml-faqsec")

# ================================================================ ENQUIRY (the shortcode widget): the reference's "request a proposal" block, form 11723
H = H2
contacts = ([("mail", "green", "Email us", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>')]
            + ([("phone", "amber", "Call us", f'<a href="tel:{re.sub(r"[^+0-9]", "", PHONE)}">{PHONE}</a>')] if PHONE else [])
            + [("clock", "teal", "Quick reply", "In less than 1 working day")])
rfacts = [(str(N), "leadership courses"), (str(len(CITIES)), f"cities across {COUNTRY}"), ("3", "ways to train: onsite, online, blended")]
panel = "".join(f"<li><span class='klw-gic'{cv(t)}>{I(i, 20)}</span><span><b>{a}</b>{b}</span></li>" for i, t, a, b in contacts)
nxt = [("Send your enquiry", "Your goals, team size and preferred format."), ("We reply within 1 working day", "With questions or a first recommendation."),
       ("Receive a tailored proposal", "Courses, format, duration and a quote for your team."),
       ("Training delivered", f"Onsite, online or blended, anywhere in {COUNTRY}.")]
nxt_ = "".join(f"<li><span class='ml-nn'>{k + 1}</span><span><b>{a}</b>{b}</span></li>" for k, (a, b) in enumerate(nxt))
sec("enquire", f'''<div class="klw-wrap"><div class="kaf-req__grid"><div class="kaf-req__card klw-card"><p class="kw-eye">Request a proposal</p><h2 class="kw-h2">Send us an enquiry</h2>
<p class="kw-sub">Fill in the form and we’ll get back to you in less than 1 working day.</p>
<div class="ml-form">[forminator_form id="{FORM_ID}"]</div><p class="ml-formnote">Your information will only be used to respond to your enquiry.</p></div>
<div class="kaf-req__side kaf-req__panel"><p class="kaf-req__eye">Get a recommendation</p>
<h3>Tell us about <span>your leaders</span></h3>
<p class="ml-reqp">One short form is all it takes. We’ll reply with the courses, format and duration that fit your team.</p>
<ul class="ml-reqf">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in rfacts)}</ul>
<p class="ml-reqnh">What happens next</p><ol class="ml-next">{nxt_}</ol>
<ul class="ml-reqc">{panel}</ul></div></div></div>''', "kaf-req", wrap=False)

# ---------------------------------------------------------------- order: the mock-ups' numbers 01–21 (user, 2026-12-04,
# All mother pages · Tweaks 2: "we did not follow the template's order of sections"); the enquiry (added, H2) after the CTA
ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="ml-([a-z]+)"', h).group(1)
assert sorted(map(_id, H1)) == sorted(ORDER)
H1.sort(key=lambda h: ORDER.index(_id(h)))


# ================================================================ CSS: the reference stylesheet, recoloured to Nigeria's palette
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)
def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))
FIXED = {   # the reference's named colours → Nigeria (DESIGN.md → Build values: navy #0F2235, ink #33424F, mut #5F6D78, accents)
    "#0f2922": "#0f2235", "#0f2821": "#0f2235", "#1d2a27": "#0f2235",
    "#3b4d44": "#33424f", "#4f645a": "#4a5763", "#4d6258": "#4a5763", "#56625f": "#4a5763",
    "#64796e": "#5f6d78", "#6e8378": "#5f6d78", "#91a49a": "#8a97a0",
    "#5c7a34": "#065c40", "#c98a26": "#c27c0e", "#6d4c6e": "#3d3fb8", "#2f7d6d": "#1c9d84", "#a8432f": "#d2413a",
    "#24584a": "#065c40",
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
    if 140 <= hue <= 175:                           # the reference's deep greens → Nigeria's deep greens (#034836, h164)
        return _out(_hls(162, light * .98, min(.9, sat * 1.9)))
    if hue < 30 and light < .6:                     # rust → Nigeria's dark amber (buttons, highlights)
        return _out(_hls(36, min(light, .37), .88))
    if 30 <= hue <= 50 and light < .8:              # gold → Nigeria's amber
        return _out(_hls(40, light, .8))
    if hue <= 50:                                   # creams and beiges → Nigeria's pale greens
        return _out(_hls(148, light, min(sat, .5) * .55))
    return h
def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"
ref = open(REF, encoding="utf-8").read()
REFCSS = ref[ref.index("<style>") + 7:ref.index("</style>")]
REFCSS = re.sub(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])", lambda m: recolour_hex(m.group(0)), REFCSS)
REFCSS = re.sub(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([\d.]+)\s*\)", recolour_rgba, REFCSS)

NG = r"""
/* ---------------------------------------------------------------- Nigeria layer (round 3, 2026-12-02) */
html:has(.ml-page){scroll-behavior:smooth}
body:has(.ml-page){overflow-x:hidden}
.ml-page .klw-sec,.ml-page .kaf-req{scroll-margin-top:90px}
.ml-page .klw-grad{background:none;-webkit-background-clip:border-box;background-clip:border-box;color:#b8740c}
.ml-page .klw-hero h1 span,.ml-page .kaf-cta h2 span,.ml-page .kaf-req__panel h3 span{color:#f2b33d}
/* picture-card banners: a deep-green panel with the course area's icon (no drawn scenery, U22) */
.ml-page .ml-ban{display:flex!important;align-items:flex-end;justify-content:center;padding-bottom:20px;color:#fff;background:radial-gradient(80% 110% at 50% 115%,color-mix(in srgb,var(--c) 75%,#0b6a4a) 0,transparent 62%),linear-gradient(160deg,#0b6a4a 0,#034836 72%)}
.ml-page .ml-ban svg{filter:drop-shadow(0 6px 10px rgba(0,0,0,.25))}
.ml-page .kaf-fcs{grid-template-columns:repeat(3,minmax(0,1fr))}
/* the course list (2026-12-02, follow-up): as the reference, the list box is as tall as the area list (All + 9 areas), its 8
   rows share that height, and filtering never changes the section's height */
/* the hero and CTA copy sit beside their photo, not over it (layout check: no heading over a photo); phones: no photo */
.ml-page .klw-hero__bg,.ml-page .kaf-cta__ph{width:46cqw}
.ml-page .klw-hero__copy{max-width:min(660px,52cqw)}
/* "Available courses" line under the what-is strip, linking to the catalogue (user, 2026-12-04, All mother pages · Tweaks 3:
   back after its removal in Tweaks 3 follow-up; the count is the real one): book icon, bold italic, a green underline */
.ml-page .klw-avail{margin:28px 0 0;text-align:center;font-size:17px;line-height:1.4}
.ml-page .klw-avail a{display:inline-flex;align-items:center;gap:10px;max-width:100%;padding:0 2px 6px;border-bottom:2px solid #065c40;color:#0f2235!important;text-decoration:none!important;font-family:"Plus Jakarta Sans","Inter",sans-serif;font-weight:700;font-style:italic;transition:color .2s}
.ml-page .klw-avail a:hover{color:#065c40!important}
.ml-page .klw-avail svg{flex:none;color:#065c40}
@container klw (max-width:640px){.ml-page .klw-avail{font-size:15.5px}.ml-page .klw-avail a{align-items:flex-start;text-align:left}}
.kaf .kaf-hero .klw-hero__copy{padding-top:16px}   /* no breadcrumb, a small top gap (user, 2026-12-04; U36): the eyebrow 40px from the hero top */
/* Tweaks 4: H1 on two lines ("Leadership Training" / "Courses in Nigeria"), as wide as its text; the photo fades in over a long,
   eased ramp (no blurred copy behind it: it showed as an afterimage, user 2026-12-02) */
.ml-page .klw-hero h1{width:max-content!important;max-width:100%}
.ml-page .klw-hero h1 span{display:inline}
.ml-page .klw-hero h1 .ml-l{display:block;color:inherit}   /* the page hides <br>: one block per line */
/* 2026-12-02 (user: "still discern the division … more seamless"): over the fade the photo is tinted to the exact background
   colour behind it (hero rgb(4,66,47) → rgb(6,101,72); CTA rgb(7,98,71) → rgb(9,128,92)), so colour and light meet as well */
.ml-page .klw-hero__bg::after,.ml-page .kaf-cta__ph::after{content:"";position:absolute;inset:0;pointer-events:none}
.ml-page .klw-hero__bg::after{background:linear-gradient(90deg,rgb(4,66,47) 0,rgba(4,70,50,.9) 12%,rgba(5,78,56,.66) 26%,rgba(5,88,63,.36) 42%,rgba(6,96,69,.12) 60%,rgba(6,101,72,0) 76%)}
.ml-page .kaf-cta__ph{-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 10%,rgba(0,0,0,.35) 24%,rgba(0,0,0,.7) 38%,rgba(0,0,0,.92) 50%,#000 60%);mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 10%,rgba(0,0,0,.35) 24%,rgba(0,0,0,.7) 38%,rgba(0,0,0,.92) 50%,#000 60%)}
.ml-page .kaf-cta__ph::after{background:linear-gradient(90deg,rgb(7,98,71) 0,rgba(7,102,74,.9) 12%,rgba(8,110,79,.66) 26%,rgba(8,118,85,.36) 42%,rgba(9,124,89,.12) 60%,rgba(9,128,92,0) 76%)}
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
.ml-page .kaf-req__grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);align-items:stretch;border-radius:20px;overflow:hidden;box-shadow:0 24px 50px -30px rgba(3,58,43,.55)}
.ml-page .kaf-req__card{border:0;border-radius:0;box-shadow:none;padding:32px 32px 26px;background:#fff;container:mlf/inline-size}
.ml-page .kaf-req__card:hover{transform:none;box-shadow:none}
.ml-page .kw-eye{display:flex;align-items:center;gap:10px;margin:0 0 6px;font-size:13px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#065c40}
.ml-page .kw-eye::before{content:"";width:3px;height:16px;border-radius:2px;background:#065c40}
.ml-page .kw-h2{margin:0;font-size:clamp(26px,2.6cqw,36px);font-weight:800}
.ml-page .kw-sub{margin:10px 0 20px;font-size:15px;color:#5f6d78}
/* the side: one deep-green panel (Tweaks 3: no tall photo column); the photo is a tile beside the heading */
.ml-page .kaf-req__side{position:relative;display:flex;flex-direction:column;background:linear-gradient(160deg,#034836 0,#023b2c 100%)}
.ml-page .kaf-req__panel{padding:34px 32px;color:#dcebe3}
/* 2026-12-02 (user: "not too image-focused", no big white space): no photo; intro, three real facts, the next steps as a
   timeline, the contacts in a glass box at the foot */
.ml-page .ml-reqp{margin:12px 0 0;font-size:15px;line-height:1.55;color:#dcebe3}
.ml-page .ml-reqf{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px!important;margin:18px 0 0}
.ml-page .ml-reqf li{display:block!important;padding:12px 12px 10px;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(255,255,255,.06);font-size:13px!important;line-height:1.35;color:#cfe3d9}
.ml-page .ml-reqf b{display:block;margin-bottom:4px;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:26px!important;font-weight:800;line-height:1;color:#f2b33d!important}
.ml-page .ml-reqc{display:grid!important;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px!important;margin:18px 0 0;padding:14px 16px;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(255,255,255,.06)}
.ml-page .ml-reqnh{margin:24px 0 12px;padding-top:20px;border-top:1px solid rgba(255,255,255,.14);font-size:12.5px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#f2c46b}
/* Tweaks 4: the steps are glass cards on an amber line; the list takes the panel's spare height (no gap before the contacts) */
.ml-page .kaf-req__panel .ml-next{position:relative;flex:1 1 auto;display:flex!important;flex-direction:column;justify-content:flex-start;gap:10px;margin:0;padding:0;list-style:none}
.ml-page .ml-next::before{content:"";position:absolute;left:29px;top:26px;bottom:26px;width:2px;background:linear-gradient(#f2b33d,rgba(242,179,61,.3))}
.ml-page .kaf-req__panel .ml-next li{position:relative;z-index:1;flex:1 1 auto;align-items:center;padding:11px 14px;border:1px solid rgba(255,255,255,.12);border-radius:12px;background:#0b5440}
.ml-page .ml-next b{display:block;font-size:15px;color:#fff}
.ml-page .ml-nn{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#f2b33d;color:#0f2235;font-weight:800;font-size:14px}
.ml-page .kaf-req__eye{margin:0;font-size:12.5px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#f2c46b}
.ml-page .kaf-req__panel h3{margin:8px 0 0;font-size:24px;font-weight:800;line-height:1.15;color:#fff}
.ml-page .kaf-req__panel ul{display:grid;gap:16px}
.ml-page .kaf-req__panel li{display:flex;gap:12px;align-items:flex-start;font-size:13.5px;line-height:1.45}
.ml-page .kaf-req__panel li b{display:block;font-size:15px;color:#fff}
.ml-page .kaf-req__panel li>span:last-child{font-size:13.5px}
.ml-page .kaf-req__panel li a{color:#fff!important;font-weight:700}
.ml-page .kaf-req__panel .klw-gic{width:42px;height:42px}
.ml-page .ml-formnote{margin:14px 0 0;font-size:13.5px;color:#5f6d78}
.ml-page .ml-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.ml-page .ml-form .forminator-ui .forminator-row{margin-bottom:14px!important}
.ml-page .ml-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:700!important;color:#0f2235!important;margin:0 0 6px!important;font-family:"Plus Jakarta Sans",Inter,sans-serif!important}
.ml-page .ml-form .forminator-ui .forminator-required{color:#c4372f!important}
.ml-page .ml-form .forminator-ui input.forminator-input,.ml-page .ml-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:48px!important;border:1px solid #cfddd5!important;border-radius:10px!important;background:#fff!important;padding:2px 14px 0!important;font-size:15.5px!important;color:#0f2235!important;font-family:Inter,sans-serif!important;box-shadow:none!important}
.ml-page .ml-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:130px!important;padding:12px 14px!important}
.ml-page .ml-form .forminator-ui input.forminator-input:focus,.ml-page .ml-form .forminator-ui textarea.forminator-textarea:focus{border-color:#065c40!important;box-shadow:0 0 0 3px rgba(6,92,64,.15)!important;outline:0!important}
.ml-page .ml-form .forminator-ui .iti{display:block!important;width:100%!important}
.ml-page .ml-form .forminator-ui .iti input[type=text],.ml-page .ml-form .forminator-ui .iti input[type=tel]{padding-left:92px!important;padding-top:0!important}
.ml-page .ml-form .forminator-ui .iti .iti__selected-dial-code{font-family:Inter,sans-serif!important;font-size:15.5px!important;line-height:20.15px!important;color:#0f2235!important}   /* +234 on the number's baseline (user, 2026-12-02) */
.ml-page .ml-form .forminator-ui .iti.ml-dialx .iti__selected-dial-code{color:transparent!important}
.ml-page .ml-form .forminator-ui .iti input.ml-dial{position:absolute!important;top:0!important;bottom:auto!important;height:100%!important;min-height:0!important;margin:0!important;padding:0!important;border:1px solid transparent!important;border-left:0!important;border-right:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;outline:0!important;font-family:Inter,sans-serif!important;font-size:15.5px!important;font-weight:400!important;letter-spacing:normal!important;line-height:20.15px!important;color:#0f2235!important;pointer-events:none!important;z-index:1!important}   /* +234 drawn as an input, so it rounds like the number at every scale (Tweaks 7) */
.ml-page .ml-form .forminator-ui .forminator-checkbox-box{border-color:#065c40!important}
.ml-page .ml-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:54px!important;background:#b8740c!important;color:#fff!important;border:0!important;border-radius:10px!important;font-size:16.5px!important;font-weight:700!important;font-family:"Plus Jakarta Sans",Inter,sans-serif!important;box-shadow:0 16px 30px -16px rgba(184,116,12,.9);transition:background .2s}
.ml-page .ml-form .forminator-ui .forminator-button-submit:hover{background:#065c40!important}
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
 .ml-page .klw-fmt tr{border-bottom:1px solid #d3e0d9;padding:6px 0}
 .ml-page .klw-fmt td,.ml-page .klw-fmt th{border:0!important;padding:6px 16px!important}
 .ml-page .klw-fmt td[data-l]::before{content:attr(data-l);display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#5f6d78}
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
.ml-page .ml-pager .ml-dots button{box-sizing:content-box;width:9px;height:9px;padding:8px;background-clip:content-box!important;border:0;border-radius:99px;background:#c5d6cd;cursor:pointer;transform:none;transition:width .25s,background .25s}
.ml-page .ml-pager .ml-dots button:hover{background:#8fb5a2;transform:none}
.ml-page .ml-pager .ml-dots button.is-on{width:30px;background:#065c40}
.ml-page .ml-dots{gap:0!important}
@container klw (max-width:640px){.ml-page .ml-pager{flex-direction:column;gap:6px}.ml-page .ml-pager .kaf-status{text-align:center}}
/* what is: four capability cards, number and icon on top, a coloured top edge */
.ml-page .ml-caps{gap:14px}
.ml-page .ml-cap{display:flex;flex-direction:column;padding:20px 20px 22px;border:1px solid #d3e0d9;border-top:4px solid var(--c);border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(3,58,43,.5)}
.ml-page .ml-cap__top{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.ml-page .ml-cap__n{font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:30px;font-weight:800;line-height:1;color:color-mix(in srgb,var(--c) 30%,#fff)}
.ml-page .ml-cap h3{margin:0;font-size:18px;font-weight:800;line-height:1.25}
.ml-page .ml-cap p{margin:6px 0 0;font-size:14.5px;line-height:1.5;color:#5f6d78}
/* problems: header · problem · line · course footer, rows shared by the cards of a row (subgrid) */
.ml-page #ml-problems .klw-g3{row-gap:0}
.ml-page .ml-prob{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px;padding:0;overflow:hidden}
.ml-page .ml-prob__top{display:flex;align-items:center;gap:12px;padding:18px 20px 0}
.ml-page .ml-prob__top .klw-gic{width:44px;height:44px}
.ml-page .ml-prob h3{margin:0;padding:14px 20px 0;font-size:18px;font-weight:800;line-height:1.3}
.ml-page .ml-prob p{margin:0;padding:6px 20px 16px;font-size:14.5px;line-height:1.5;color:#5f6d78}
.ml-page .ml-prob__rec{display:block;padding:12px 20px 14px;border-top:1px solid #e3ece7;background:color-mix(in srgb,var(--c) 6%,#fff)}
.ml-page .ml-prob__rec .klw-rec{display:block;margin:0;font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#5f6d78}
.ml-page .ml-prob__rec .klw-link{margin-top:2px}
/* related: one line of icon · text · arrow button, no "Explore" row */
.ml-page .klw-rel{flex:1;display:grid!important;grid-template-columns:auto minmax(0,1fr) 36px;align-items:center;gap:16px}
.ml-page .ml-relt p{margin-top:4px}
.ml-page .ml-relgo{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:color-mix(in srgb,var(--c) 12%,#fff);color:var(--c);transition:transform .2s,background .2s,color .2s}
.ml-page .klw-rel:hover .ml-relgo{transform:translateX(3px);background:var(--c);color:#fff}
/* real feedback: quote mark · quote · logo beside the organisation, rows shared across the cards */
.ml-page .kaf-rv3{row-gap:0}
.ml-page .kaf-rv3 .ml-rv{position:relative;display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;overflow:hidden;padding:26px 26px 22px;border:1px solid #d3e0d9;border-radius:18px;background:#fff;box-shadow:0 18px 40px -30px rgba(3,58,43,.55)}
.ml-page .kaf-rv3 .ml-rv::before{content:"";position:absolute;top:0;left:0;right:0;height:4px;background:linear-gradient(90deg,#065c40,#c27c0e)}
.ml-page .ml-rvq{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:#fdf3e1;color:#c27c0e}
.ml-page .kaf-rv3 .ml-rv blockquote{margin:16px 0 0;font-size:16.5px;line-height:1.6;color:#0f2235}
.ml-page .ml-rvby{display:flex;align-items:center;gap:14px;margin:20px 0 0;padding-top:18px;border-top:1px solid #e3ece7}
.ml-page .ml-rvlogo{flex:none;display:block;width:84px;height:63px;overflow:hidden;border:1px solid #e3ece7;border-radius:10px;background:#fff}
.ml-page .ml-rvlogo img{display:block;width:104px;height:78px;max-width:none;margin:-7.5px -10px;object-fit:contain}   /* the logo files have wide white margins */
.ml-page .ml-rvby b{display:block;font-size:15px;line-height:1.35;color:#0f2235}
.ml-page .ml-rvby small{display:block;margin-top:3px;font-size:13px;color:#5f6d78}
@container klw (max-width:900px){.ml-page .kaf-rv3 .ml-rv{margin-bottom:16px}}
/* FAQ: on a tinted band, numbered, a green edge when open (no more white on white) */
.ml-page .ml-faqsec .klw-faq{border:1px solid #d3e0d9;border-radius:14px;background:#fff;box-shadow:none;transition:border-color .2s,box-shadow .2s}
.ml-page .ml-faqsec .klw-faq:hover{border-color:#9cc3ae}
.ml-page .ml-faqsec .klw-faq[open]{border-color:#065c40;background:#fff;box-shadow:0 14px 30px -22px rgba(3,58,43,.6)}
.ml-page .ml-faqsec .klw-faq summary{gap:14px;padding:10px 14px;min-height:68px;box-sizing:border-box}   /* every question the same height (2 lines fit), user 2026-12-02 */
@container klw (max-width:640px){.ml-page .ml-faqsec .klw-faq summary{min-height:72px}}
.ml-page .ml-faqsec .klw-faq summary .ml-qn{flex:none;display:grid;place-items:center;width:36px;height:36px;border-radius:10px;background:#e3efe8;color:#065c40;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:13px;font-weight:800}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qn{background:#065c40;color:#fff}
.ml-page .ml-faqsec .klw-faq summary .ml-qc{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#f1f5f3;color:#0f2235;transition:transform .25s,background .25s}
.ml-page .ml-faqsec .klw-faq[open] summary .ml-qc{transform:rotate(180deg);background:#fdf3e1;color:#c27c0e}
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
.ml-page .ml-fcg{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#065c40}
.ml-page .kaf-fc__b b{margin-top:3px;font-size:16px}
.ml-page .kaf-fc__b small{margin-top:4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ml-page .kaf-fc .kaf-meta{margin-top:auto;padding-top:10px}   /* at the card's foot (user, 2026-12-02) */
.ml-page .ml-fcgo{position:absolute;top:14px;right:14px;color:#b8740c;transition:transform .2s}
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
.ml-page .ml-jt p{margin:0;font-size:14.5px;line-height:1.5;color:#5f6d78}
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
/* in Nigeria: the map in a card, the legend under it (no longer over the map) */
.ml-page .kaf-del__map--r3{padding:0;background:none;border:0;box-shadow:none}
.ml-page .kaf-del__map--r3 .kaf-mapbox{width:100%}
.ml-page .kaf-mapbox .kti-map{max-width:540px}
.ml-page .kaf-legend--v{position:static;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));width:auto;max-width:none;gap:12px 16px;margin:10px 0 0;padding:0;border:0;background:none}
@container klw (max-width:640px){.ml-page .kaf-legend--v{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:400px){.ml-page .kaf-legend--v{grid-template-columns:minmax(0,1fr)}}
"""

JS = r"""<script>
(function(){
if(window.mlInit)return;window.mlInit=1;
var faqs=document.querySelectorAll('.ml-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.ml-page a[href^="#ml-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});});
/* wide (the list box is as tall as the area list): every area keeps the All-courses grid, 8 equal rows, so each course is the same
   size and in the same slots; narrow (the list takes its own height): only as many equal rows as the courses shown need, so
   the pager follows straight after them (user, 2026-12-02) */
var list=document.querySelector('.ml-page .kaf-list');if(!list)return;
var items=[].slice.call(list.children),btns=[].slice.call(document.querySelectorAll('.ml-page .kaf-fb')),q=document.querySelector('.ml-page .kaf-q'),
 cnt=document.querySelector('.ml-page .kaf-count'),empty=document.querySelector('.ml-page .kaf-empty'),dots=document.querySelector('.ml-page .ml-dots'),pager=document.querySelector('.ml-page .ml-pager'),
 lp=document.querySelector('.ml-page .kaf-lprev'),ln=document.querySelector('.ml-page .kaf-lnext'),cat='all';
function pages(){var w=list.clientWidth;if(!w)return;var tot=Math.max(1,Math.round((list.scrollWidth+6)/(w+10))),cur=Math.min(tot,Math.round(list.scrollLeft/(w+10))+1);if(dots.children.length!==tot){dots.innerHTML='';for(var i=0;i<tot;i++){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Page '+(i+1));b.setAttribute('data-p',i);
 b.addEventListener('click',function(){list.scrollTo({left:+this.getAttribute('data-p')*(list.clientWidth+10),behavior:'smooth'});});dots.appendChild(b);}}
 [].forEach.call(dots.children,function(b,i){var on=i===cur-1;b.classList.toggle('is-on',on);b.setAttribute('aria-current',on?'true':'false');});
 lp.disabled=cur===1;ln.disabled=cur===tot;pager.classList.toggle('is-one',tot===1);}
function step(d){list.scrollBy({left:d*(list.clientWidth+10),behavior:'smooth'});}
var shown=0;
function rows(){var wide=list.closest('.klw').clientWidth>900,r=8;if(!wide){var li=items.filter(function(x){return !x.hidden;})[0],cols=li?Math.max(1,Math.round((list.clientWidth+10)/(li.offsetWidth+10))):1;r=Math.min(8,Math.max(1,Math.ceil(shown/cols)));}list.style.gridTemplateRows=wide?'repeat(8,minmax(0,1fr))':'repeat('+r+',minmax(57px,1fr))';}
function apply(){var t=(q.value||'').toLowerCase().trim(),n=0;items.forEach(function(li){var ok=(cat==='all'||li.getAttribute('data-cat')===cat)&&(!t||li.textContent.toLowerCase().indexOf(t)!==-1);li.hidden=!ok;if(ok)n++;});
 shown=n;rows();list.scrollLeft=0;cnt.textContent=n;empty.hidden=n!==0;
 btns.forEach(function(b){var on=b.getAttribute('data-cat')===cat;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});pages();}
lp.addEventListener('click',function(){step(-1);});ln.addEventListener('click',function(){step(1);});list.addEventListener('scroll',pages);window.addEventListener('resize',function(){rows();pages();});
btns.forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat');apply();});});
q.addEventListener('input',apply);q.form.addEventListener('submit',function(e){e.preventDefault();apply();});
document.querySelector('.ml-page .kaf-reset').addEventListener('click',function(){q.value='';cat='all';apply();});
apply();
})();
(function(){
if(window.mlDialInit)return;window.mlDialInit=1;
function fit(){document.querySelectorAll('.ml-page .ml-form .iti').forEach(function(it){var dc=it.querySelector('.iti__selected-dial-code');if(!dc)return;var o=it.querySelector('input.ml-dial');if(!o){o=document.createElement('input');o.type='text';o.className='ml-dial';o.readOnly=true;o.tabIndex=-1;o.setAttribute('aria-hidden','true');it.appendChild(o);it.classList.add('ml-dialx');new MutationObserver(fit).observe(dc,{childList:true,characterData:true,subtree:true});}
o.value=dc.textContent.trim();var ir=it.getBoundingClientRect(),r=dc.getBoundingClientRect();o.style.left=(r.left-ir.left)+'px';o.style.width=(r.width+4)+'px';});}
var n=0,iv=setInterval(function(){fit();if(document.querySelector('.ml-page .ml-form input.ml-dial')||++n>60)clearInterval(iv);},250);
window.addEventListener('load',fit);window.addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')
# (Tweaks 4 had a blurred copy of the hero photo here, .ml-hblur: removed the same day, user: it showed as an afterimage)
CSS = REFCSS + NG + ks.map_css("ml", ZONE, land="#E3EFE8", edge="#8FBBA5", text="#0F2235")
for k, v in {"green": "#065C40", "amber": "#C27C0E", "indigo": "#3D3FB8", "coral": "#D2413A", "teal": "#1C9D84"}.items():
    CSS = CSS.replace(f"var(--{k})", v)       # map_css's region colours: this page has no --green… palette variables of its own

# ---------------------------------------------------------------- write: three widget parts joined by the markers
MARK_SC, MARK_HTML = "<!--kti:el:shortcode-->", "<!--kti:el:html-->"
part1 = FONTS + f"<style>{CSS.strip()}</style>\n" + '<div class="ml-page klw kaf" data-site-footer>\n' + "\n".join(H1) + "\n</div>"
part2 = '<div class="ml-page klw kaf">\n' + "\n".join(H2) + "\n</div>"
part3 = JS
page = f"{part1}\n{MARK_SC}\n{part2}\n{MARK_HTML}\n{part3}\n"

body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", page, flags=re.S)
assert body.count("<h1") == 1, "exactly one H1"
assert len(re.findall(r"<details\b", body)) == 10, "exactly 10 FAQs"
assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), 'url(data:) inside style=""'
assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined|Afghanistan", body), "placeholder or reference text left"
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
assert "[forminator_form" not in part1 + part3 and part2.count("[forminator_form") == 1
assert "hand" not in re.findall(r'class="[^"]*"', body).__str__(), "no handwritten lines (user, 2026-12-02)"
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {len(H1) + len(H2)} sections ({', '.join(map(_id, H1 + H2))})")
