#!/usr/bin/env python3
"""Course page builder for india.knowlesti.com (Corporate Training Courses, page 81923).

Usage:  python3 -I countries/India/corporate-training/build-page.py [out.html]   (default: page-copy.html here)

Words: fixed = products/corporate-training/fixed-content.json · per country = DOMAIN.md + the constants below ·
per course = the *Course facts* JSON block of section-map.md. Map: countries/India/map/india-map.json.
Look: this course's own mock-ups (DESIGN.md; palette VARS, ROT). Base CSS, theme fixes and script:
shared/tools/kti_starter.py. Spelling: UK. Markup contract: shared/tools/kti-browser.js → kti.check.
Written 2026-11-25 (Stage 2)."""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "page-copy.html")
S = kb.site(HERE)
D = kb.design(HERE)
X = "ctc"
_m = re.search(r"^## Course facts.*?^```json\n(.*?)^```", open(os.path.join(HERE, "section-map.md"), encoding="utf-8").read(), re.S | re.M)
if not _m:
    sys.exit("section-map.md has no '## Course facts' JSON block")
c = json.loads(_m.group(1))
F = json.load(open(os.path.join(ROOT, "products", "corporate-training", "fixed-content.json"), encoding="utf-8"))
MAP = json.load(open(os.path.join(HERE, "..", "map", "india-map.json"), encoding="utf-8"))

# ---------------------------------------------------------------- per country (DOMAIN.md)
COUNTRY = "India"
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")          # live since 2026-11-25 (section map Q3)
TALKS = S.url("lunch talks hub")
REVIEWS = S.url("reviews (real")
CONTACT = S.url("contact · about")
FORM_ID = S.number("course form id")
PHONE = re.search(r"\+65 [\d ]+\d", S.field("contact details")).group(0)
YEAR = "2026&ndash;2027"         # shared/rules/footer.md (user, 2026-11-24)
PRICES = re.findall(r"SGD (\d+\.\d\d)", S.field("prices", "product"))   # Lunch Talk · Half Day · Full Day · 2 Day
assert len(PRICES) == 4, PRICES
TOP6 = re.findall(r"([A-Z][A-Za-z ]+?) `(/[^`]+)`", S.field("top 6", "product"))   # name, path (2 real pages' worth of hub tabs)
assert len(TOP6) == 6, TOP6
TOP6_LOOK = {"Leadership": ("flag", "Inspire people and drive change."), "Communication": ("chat", "Connect, listen and influence."),
             "Customer Service": ("headset", "Create better customer experiences."), "Sales": ("handshake", "Build trust and win business."),
             "Personal Development": ("sprout", "Grow confidence and everyday effectiveness."),
             "Teamwork": ("users", "Work better together, across teams.")}
FOOT_NAMES = {"Leadership": "Leadership Training", "Communication": "Communication Skills", "Teamwork": "Teamwork and Collaboration"}
# pins (section map Q7): map-data name → region colour, label side/offset · bold = also labelled on phones
REGIONS = [("North India", "rs", "dome", ["New Delhi", "Gurugram", "Noida", "Jaipur"]),          # the Lunch Talk's 16 cities (user, Tweaks 3, 2026-11-26)
           ("West India", "tl", "arch", ["Mumbai", "Pune", "Ahmedabad"]),
           ("South India", "in", "steps", ["Bengaluru", "Hyderabad", "Chennai", "Kochi"]),
           ("East India", "am", "bridge", ["Kolkata"]),
           ("Central India", "sl", "towers", ["Bhopal", "Indore", "Raipur", "Nagpur"])]
CITIES = [x for r in REGIONS for x in r[3]]
assert len(CITIES) == 16
SHOW = {"New Delhi": "New Delhi (Delhi NCR)"}
LABEL = {"New Delhi": (26, -20, "s"), "Noida": (30, 4, "s"), "Gurugram": (-26, -6, "e"), "Chandigarh": (-11, -8, "e"), "Jaipur": (-11, -6, "e"),
         "Mumbai": (-11, -8, "e"), "Pune": (11, 0, "s"), "Ahmedabad": (-11, -8, "e"), "Surat": (-11, -6, "e"), "Kochi": (-11, -4, "e"),
         "Coimbatore": (11, -8, "s"), "Indore": (6, 14, "s"), "Nagpur": (-19, 16, "s"), "Bengaluru": (-11, -4, "e"), "Raipur": (11, -6, "s")}
BIG = {"New Delhi", "Mumbai", "Ahmedabad", "Bengaluru", "Chennai", "Hyderabad", "Kolkata", "Guwahati"}
LOCAL = {"heading": "Local relevance. Global best practice.",
         "intro": "The course keeps its structure and speaks to the way people work in India.",
         "points": [("building", "India business context", "Examples drawn from IT and IT-enabled services, manufacturing, financial services, and healthcare and pharmaceuticals."),
                    ("users", "Cultural alignment", "Discussion and examples that fit diverse Indian teams, working across sites, functions and generations."),
                    ("doc", "Local case studies", "Situations set in Indian workplaces, adapted to your organisation where useful."),
                    ("flag", "Supporting national priorities", "Skills that sit alongside Viksit Bharat @2047, the vision of a developed India by 2047.")]}
LOCATIONS = {"heading": "Training across India",
             "intro": "We deliver training at your premises, at arranged venues, or live online across India, so teams in different cities can build the same skills."}
EVIDENCE = {"heading": "Experience your organisation can build on",      # section map, Q9
            "intro": "What stands behind the course when you bring it to your people in India."}
# §12 as one spec panel: a large value per fact (the facts of fixed-content.json's points, shorter; user, Tweaks 4, 2026-11-26)
PRE_BIG = [("None", "No formal prerequisites"), ("All levels", "From early career to senior leaders"), ("1–25", "Participants per session")]
PREREQ_NOTE = ("How the course adapts to your team", "Facilitators adapt the discussions, examples and activities to your participants' experience, so everyone gets relevant ideas, practical tools and next steps for work.")
LEARN_BAND = ("Learning shaped around your team", "Tell us about your people and we'll adapt the examples and activities to them.")
# photos: slot → (path under uploads, Media ID, width, height, alt), final 2026-11-25 (alt text as in image-prompts.md)
PHOTOS = {"IMG-01": ("2026/11/course-india-hero.webp", 82441, 1800, 1440, "A facilitator in a black blazer leading a workshop for three colleagues in an Indian office"),
          "IMG-02": ("2026/11/course-india-apply.webp", 82440, 1600, 1280, "A team leader guiding three colleagues through ideas on coloured notes in an Indian office"),
          "IMG-03": ("2026/11/course-india-scenarios.webp", 82438, 1600, 1600, "A team leader working through a business problem with two colleagues at a table in an Indian office"),
          "IMG-04": ("2026/11/course-india-choose.webp", 82439, 1600, 800, "India Gate in New Delhi with green trees under a pale blue sky"),
          "IMG-05": ("2026/11/course-india-audience.webp", 82436, 1600, 1200, "A team leader talking with four colleagues of different career stages around a table in an Indian office"),
          "IMG-06": ("2026/11/course-india-assess.webp", 82437, 1600, 1600, "A facilitator reviewing progress with two colleagues at a table in an Indian office"),
          "IMG-07": ("2026/11/course-india-local.webp", 82435, 1600, 1600, "Four colleagues talking and laughing outdoors near India Gate in New Delhi"),
          "IMG-08": ("2026/11/course-india-formats.webp", 82434, 1600, 1600, "A trainer in a navy suit leading a session for seated colleagues at an office in India"),
          "IMG-09": ("2026/11/course-india-resources.webp", 82433, 1600, 1280, "A participant thinking over course materials at a desk by a window in India"),
          "IMG-10": ("2026/11/course-india-evidence.webp", 82431, 1600, 1280, "New Delhi skyline with a domed sandstone building above green treetops"),
          "IMG-11": ("2026/11/course-india-cta.webp", 82432, 1800, 1200, "Colleagues in an easy, smiling discussion around a laptop in an Indian office")}
# backdrop images (user, 2026-11-25): (path under uploads, Media ID, width, height). BG-01 and BG-03 are white lines on black (screen),
# BG-02 is grey lines on white (multiply), so the plain ground disappears on the page. Decorative: empty alt.
BACKDROPS = {"BG-01": ("2026/11/course-india-bg-01-cta.webp", 82444, 1600, 1000),
             "BG-02": ("2026/11/course-india-bg-02-enquire.webp", 82443, 1600, 640),
             "BG-03": ("2026/11/course-india-bg-03-panel.webp", 82442, 1600, 560),
             # soft high-key photo backdrops for plain sections (user, Tweaks 4, 2026-11-26: "no line drawings"); None = empty slot, a faint wash (U22)
             # uploaded 2026-11-26 (Tweaks 4 follow-up, "images uploaded")
             "BG-04": ("2026/11/course-india-bg-04-why.webp", 82461, 1600, 900),
             "BG-05": ("2026/11/course-india-bg-05-framework.webp", 82460, 1600, 800),
             "BG-06": ("2026/11/course-india-bg-06-learn.webp", 82459, 1600, 800),
             "BG-07": ("2026/11/course-india-bg-07-pricing.webp", 82458, 1600, 800),
             "BG-08": ("2026/11/course-india-bg-08-faq.webp", 82457, 1600, 800)}

# ---------------------------------------------------------------- helpers
E = ks.esc
ROT = D["ROT"]
def R(s):
    return (s.replace("[Country]", COUNTRY).replace("[Course]", c["course"])
             .replace("[Cities]", ", ".join(CITIES[:-1]) + " and " + CITIES[-1]))
def rot(i): return "c-" + ROT[i % len(ROT)]
def hand(*words, cls=""):
    return f'<p class="ctc-hand {cls}" aria-hidden="true">' + " ".join(f"<span>{w}</span>" for w in words) + '<svg viewBox="0 0 90 10"><path d="M3 8C28 4 58 2 87 2" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg></p>'
def head(label, h2, intro=None, note=""):
    s = f'<p class="ctc-eyebrow">{label}</p><h2 class="ctc-h2">{h2}</h2>' + (f'<p class="ctc-intro">{intro}</p>' if intro else "")
    return f'<div class="ctc-top"><div class="ctc-head">{s}</div>{note}</div>'
def ic(name): return f'<span class="ctc-ic">{I(name)}</span>'
def card(icon, title, line, i, cls=""):
    return f'<div class="ctc-card ctc-hover {rot(i)} {cls}">{ic(icon)}<div><h3>{title}</h3><p>{line}</p></div></div>'
def btn(href, text, kind="", arrow=True):
    cls = "ctc-btn" + (f" ctc-btn--{kind}" if kind else "")
    t = text + (" " + I("arrow") if arrow else "")
    return f'<a class="{cls}" href="{href}">{t}</a>' if href.startswith("#") else kb.ext(href, t, cls)
def band(icon, h, line, buttons, col="rs"):
    return f'<div class="ctc-band c-{col}">{ic(icon)}<div class="ctc-band__t"><h3>{h}</h3><p>{line}</p></div><div class="ctc-btns">{buttons}</div></div>'
def photo(slot, cls="", hero=False, pos="center"):
    s = ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)
    return s.replace(f'class="{X}-img {X}-lowhide', f'class="{X}-img {X}-lowhide {cls}') if cls else s
def backdrop(slot, cls):
    """A decorative image behind a section's content (never read out; hidden with the photos on phones)."""
    b = BACKDROPS[slot]
    if not b:
        return f'<figure class="ctc-bd ctc-bd--{cls} is-empty" data-img="{slot}" data-standin="empty" aria-hidden="true"></figure>'
    return (f'<figure class="ctc-bd ctc-bd--{cls}" data-img="{slot}" aria-hidden="true"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{b[0]}" alt="" data-media="{b[1]}" width="{b[2]}" height="{b[3]}" loading="lazy" decoding="async"></picture></figure>')
def framed(slot, pos="center", tag=None, cls=""):     # India: no tag on §9 / §11 photos (user, Tweaks 3, 2026-11-26)
    """A photo with the mock-ups' foot: a raspberry bar and a teal block (decorative words, hidden with the photo)."""
    t = f'<p class="ctc-tag" aria-hidden="true">{"".join(f"<span>{x}</span>" for x in tag)}</p>' if tag else ""
    return f'<div class="ctc-frame ctc-lowhide {cls}">{photo(slot, pos=pos)}{t}</div>'
def sec(sid, cls, body, after=""):
    H.append(f'<section id="{X}-{sid}" class="{X}-section {X}-s-{sid} {cls}"><div class="{X}-wrap">\n{body}\n</div>{after}</section>')

# ---------------------------------------------------------------- icons (line glyphs, 24×24)
LINE = {
    'cal': '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M8 3v4M16 3v4M3.5 10h17M8 14h.01M12 14h.01M16 14h.01M8 17h.01M12 17h.01"/>',
    'laptop': '<rect x="4.5" y="5" width="15" height="10.5" rx="1.4"/><path d="M2 19h20M10 19h4"/>',
    'arrow': '<path d="M4 12h15M13 6l6 6-6 6"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5.2l3.4 2"/>',
    'monitor': '<rect x="3" y="4" width="18" height="12.5" rx="1.5"/><path d="M12 16.5V20M8 20h8"/>',
    'doc': '<path d="M6 3h8l4 4.2V21H6z"/><path d="M13.7 3v4.5H18M9 12h6M9 15.5h6"/>',
    'bulb': '<path d="M9.2 18h5.6M10.2 21h3.6M12 3a6.2 6.2 0 0 0-4 11c.8.7 1.2 1.5 1.2 2.2v.3h5.6v-.3c0-.7.4-1.5 1.2-2.2A6.2 6.2 0 0 0 12 3z"/>',
    'chat': '<path d="M12 4c-5 0-9 3.2-9 7.2 0 2 1 3.800 2.700 5.100L5 20l4-1.800c1 .3 2 .4 3 .4 5 0 9-3.200 9-7.200S17 4 12 4z"/><path d="M8.500 11.300h.01M12 11.300h.01M15.500 11.300h.01" stroke-width="2.600"/>',
    'arrows': '<path d="M4 8h13M13.500 4.500 17 8l-3.500 3.500M20 16H7M10.500 12.500 7 16l3.500 3.500"/>',
    'users': '<circle cx="12" cy="9" r="3.200"/><path d="M6.500 19.500c.2-3.300 2.500-5.400 5.500-5.400s5.300 2.100 5.500 5.400z"/><path d="M7.300 5.300a2.500 2.500 0 1 0-1.600 4.600M2 17.300c.1-2.500 1.300-4.300 3.400-5M16.700 5.300a2.500 2.500 0 1 1 1.600 4.600M22 17.300c-.1-2.500-1.300-4.300-3.400-5"/>',
    'person': '<circle cx="12" cy="8" r="4"/><path d="M4.500 20.500c.3-4.300 3.400-7 7.500-7s7.200 2.700 7.500 7z"/>',
    'cap': '<path d="M12 4.500 1.800 9.300 12 14.100l10.200-4.800zM6 11.500v4.300c0 1.600 2.700 2.900 6 2.900s6-1.300 6-2.900v-4.300M22 9.500v5.500"/>',
    'gear': '<circle cx="12" cy="12" r="3.200"/><path d="M10.200 3h3.600l.6 2.500 1.700.9 2.400-.9 1.800 3.100-1.800 1.800v2.200l1.800 1.800-1.800 3.100-2.400-.9-1.700.9-.6 2.500h-3.600l-.6-2.500-1.700-.9-2.400.9-1.800-3.100 1.800-1.800v-2.200L3.700 8.600l1.800-3.100 2.400.9 1.700-.9z"/>',
    'target': '<circle cx="11" cy="13" r="8"/><circle cx="11" cy="13" r="4"/><path d="M11 13 20 4M16.600 4.400v3h3"/>',
    'chart': '<path d="M3.500 20.500h17M5.500 20V14h3v6M10.500 20v-9.500h3V20M15.500 20V6h3v14"/>',
    'network': '<rect x="9.500" y="3" width="5" height="4.500" rx="1"/><rect x="3" y="16" width="5" height="4.500" rx="1"/><rect x="16" y="16" width="5" height="4.500" rx="1"/><path d="M12 7.500v4M5.500 16v-4.500h13V16"/>',
    'refresh': '<path d="M20 12a8 8 0 0 1-13.900 5.400M4 12A8 8 0 0 1 17.900 6.600M18.400 2.800v4.200h-4.200M5.600 21.200V17h4.200"/>',
    'flag': '<path d="M6 21.500v-19M6 3.500h12.500l-2.800 4.200 2.800 4.300H6"/>',
    'layers': '<path d="m12 3 9 4.800-9 4.800-9-4.800zM3.500 12.200l8.500 4.500 8.500-4.500M3.500 16.500 12 21l8.500-4.500"/>',
    'pin': '<path d="M12 21.500s7-6.300 7-11.500a7 7 0 0 0-14 0c0 5.200 7 11.500 7 11.500z"/><circle cx="12" cy="10" r="2.600"/>',
    'tick': '<path d="m5 12.500 4.500 4.500L19 7.500" stroke-width="2.400"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'book': '<path d="M12 6.500C10 5 7 4.300 3 4.300v14c4 0 7 .7 9 2.200 2-1.500 5-2.200 9-2.200v-14c-4 0-7 .7-9 2.200zM12 6.500v14"/>',
    'clipboard': '<path d="M8 4.500H5.500v16h13v-16H16"/><rect x="8" y="2.800" width="8" height="3.700" rx="1"/><path d="m8.500 13.500 2.300 2.300 4.700-4.700"/>',
    'cert': '<circle cx="12" cy="9" r="6"/><path d="m8.500 14-1.500 7.500 5-2.800 5 2.800L15.500 14M9.700 9l1.700 1.700 3-3.200"/>',
    'sliders': '<path d="M4 7h9M18 7h2M4 12h3M12 12h8M4 17h10M19 17h1"/><circle cx="15.500" cy="7" r="2.200"/><circle cx="9.500" cy="12" r="2.200"/><circle cx="16.500" cy="17" r="2.200"/>',
    'percent': '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.600"/><circle cx="17" cy="17" r="2.600"/>',
    'building': '<path d="M5 21V5l7-2.500L19 5v16M3 21h18M9 9h1.500M13.500 9H15M9 13h1.500M13.500 13H15M10.500 21v-4h3v4"/>',
    'handshake': '<path d="m2 8.500 4-2.500 4.500 1 2.500-1 4.500.5 4.500 2.500M4 7l-2 8 3.500 3M20 7.500l2 7.500-3.500 3M8.500 11.500l3-2.500 7 6.500a1.500 1.500 0 0 1-2.100 2.100L13 14.500M16.300 17.700a1.500 1.500 0 0 1-2.100 2.100L11.500 17M14 19.700a1.500 1.500 0 0 1-2.100.4L8 17"/>',
    'star': '<path d="m12 3 2.700 5.800 6.300.8-4.600 4.400 1.200 6.300-5.600-3.100-5.600 3.100 1.200-6.300L3 9.600l6.300-.8z"/>',
    'shield': '<path d="M12 2.800 4.500 5.500V11c0 5 3 8.600 7.500 10.200 4.500-1.600 7.500-5.200 7.500-10.200V5.500z"/><path d="m8.700 11.800 2.400 2.400 4.300-4.500"/>',
    'headset': '<path d="M4.500 14v-2a7.500 7.500 0 0 1 15 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.500"/><rect x="17" y="13" width="4" height="6" rx="1.500"/><path d="M19 19c0 1.500-1.500 2.500-4.500 2.500"/>',
    'cup': '<path d="M4 8h12v6.500a4.500 4.500 0 0 1-4.500 4.500h-3A4.500 4.500 0 0 1 4 14.500zM16 9.500h1.800a2.300 2.300 0 0 1 0 4.600H16M8 2.500c-.8 1 .8 2 0 3M12 2.500c-.8 1 .8 2 0 3"/>',
    'fork': '<path d="M6 3v6a2.500 2.500 0 0 0 5 0V3M8.500 3v18M17.500 21V3c-2.200 1.500-3.500 4.200-3.500 7.500V14h3.500"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.500 6.500 8.500 6.500 8.500-6.500"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 2.800 4 6 4 9s-1 6.200-4 9c-3-2.800-4-6-4-9s1-6.200 4-9z"/>',
    'phone': '<path d="M6.800 3h3l1.400 4.600-2.200 1.800a13 13 0 0 0 5.600 5.600l1.800-2.200 4.600 1.400v3c0 1.800-1.500 3.100-3.300 2.900A16 16 0 0 1 3.900 6.300C3.700 4.500 5 3 6.800 3z"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="m16.200 16.200 4.800 4.800"/>',
    'question': '<circle cx="12" cy="12" r="9"/><path d="M9.300 9.300a2.800 2.800 0 1 1 4.300 2.400c-1 .7-1.600 1.200-1.600 2.300M12 17.200h.01" stroke-width="2"/>',
    'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.700 5.700l2.800 2.800M15.500 15.500l2.800 2.800M18.300 5.700l-2.800 2.800M8.500 15.500l-2.800 2.800"/>',
    'brain': '<path d="M12 5.500A3 3 0 0 0 6.500 5 3.200 3.200 0 0 0 4 9.500a3.500 3.500 0 0 0 .3 5.300A3.300 3.300 0 0 0 7.500 19a3 3 0 0 0 4.500 1zM12 5.500A3 3 0 0 1 17.500 5 3.200 3.200 0 0 1 20 9.500a3.500 3.500 0 0 1-.3 5.300 3.300 3.300 0 0 1-3.200 4.200 3 3 0 0 1-4.500 1M8 10.500c1.200 0 2 .7 2 1.800M16 10.500c-1.200 0-2 .7-2 1.800"/>',
    'sprout': '<path d="M12 21v-9M12 12c0-4.200 3-6.800 8-6.800 0 4.800-3.200 6.800-8 6.800zM12 15.500c0-3-2.500-5.100-7-5.100 0 3.700 2.600 5.100 7 5.100z"/>',
    'board': '<rect x="3.500" y="4" width="17" height="11" rx="1"/><path d="M12 15v3M8 21l4-3 4 3M8 11l2.500-2.500 2 2L16 7"/>',
    'bolt': '<path d="M13.500 2.500 5 13.500h6L9.800 21.500 19 10h-6.200z"/>',
    'play': '<circle cx="12" cy="12" r="9"/><path d="M10 8.300v7.400l6-3.700z"/>',
    'mirror': '<path d="M12 3v18M9 7 3.500 17H9zM15 7l5.500 10H15z"/>',
    'dome': '<path d="M3 21h18M5 21v-7h14v7M7 14c0-3.600 2-6.300 5-7.500 3 1.200 5 3.900 5 7.500M12 6.500V3M10 21v-3a2 2 0 0 1 4 0v3"/>',
    'arch': '<path d="M2.500 21h19M4 21V8h16v13M4 8V5h3v3M17 8V5h3v3M8 21v-5a4 4 0 0 1 8 0v5M10 8V5.500h4V8"/>',
    'steps': '<path d="M3 21h18M5 21l1-4h12l1 4M7 17l.8-4h8.400l.8 4M8.800 13l.8-4h4.800l.8 4M10.400 9l.6-4h2l.6 4M12 5V3"/>',
    'bridge': '<path d="M2 17h20M6 20.500V6M18 20.500V6M2 13.500C4 12 5.300 9.500 6 6c1.500 5 4 8 6 8s4.500-3 6-8c.7 3.500 2 6 4 7.500M9 12.500V17M12 14v3M15 12.500V17"/>',
    'towers': '<path d="M2.500 21h19M4.500 21V9h5v12M9.500 21V4h5.500v17M15 21V11h4.500v10M12.200 7.500h.01M12.200 11h.01M12.200 14.500h.01M7 12.500h.01M7 16h.01M17.200 14.500h.01"/>',
}
FILL = {
    'quote': '<path d="M10 5C5.800 6.500 3 10 3 14.600V19h7v-7H6.600c.5-2.500 2-4.300 4.200-5.300zM21 5c-4.200 1.500-7 5-7 9.600V19h7v-7h-3.400c.5-2.500 2-4.300 4.200-5.300z"/>',
    'linkedin': '<path d="M4.980 3.500a2.500 2.500 0 1 1 0 5 2.500 2.500 0 0 1 0-5zM3 9.750h4v11H3zM9.500 9.750h3.800v1.600h.06c.53-.95 1.830-1.950 3.770-1.950 4.030 0 4.770 2.550 4.770 5.860v5.490h-4v-4.870c0-1.160-.02-2.660-1.670-2.660-1.670 0-1.930 1.270-1.930 2.580v4.950h-4z"/>',
    'facebook': '<path d="M13.500 21v-7.500h2.530l.38-2.950H13.500V8.670c0-.85.24-1.430 1.460-1.430h1.560V4.600c-.27-.04-1.190-.12-2.270-.12-2.250 0-3.790 1.370-3.790 3.890v2.180H7.920v2.950h2.540V21z"/>',
}
def I(name):
    if name in FILL: return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{FILL[name]}</svg>'
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{LINE[name]}</svg>')

# ---------------------------------------------------------------- CSS (this page's own look; the base CSS is in kti_starter)
CSS = r"""
/* ---- page frame */
body:has(.ctc-page) .avada-page-titlebar-wrapper,body:has(.ctc-page) .fusion-page-title-bar,body:has(.ctc-page) .fusion-footer{display:none!important}
#main:has(.ctc-page){padding:0!important}
.post-content:has(.ctc-page)>p:empty{display:none!important}
.ctc-page{--pad:48px;--sl:#5B6374;--gut:44px;container-name:ctc;background:#fff;letter-spacing:0}
.ctc-page svg{width:100%;height:100%}
.ctc-page p,.ctc-page li,.ctc-page cite,.ctc-page blockquote{font-family:var(--bf);letter-spacing:0}
.ctc-page .ctc-section{overflow:hidden}
.ctc-page .ctc-wrap{position:relative;z-index:1;max-width:1268px;padding:0 var(--gut)}
.ctc-page .ctc-white{background:#fff}
.ctc-page .ctc-cream{background:var(--cream);--pk:#FADFE7;--mt:#D7EEEE;--ap:#FAE7C6;--ip:#E3E3FA;--sp:#E6E9F0}
.ctc-page .ctc-mist{background:#E6EEEE;--pk:#FBE0E8;--mt:#D3EDED;--ap:#FBEBD0;--ip:#E4E4FB;--sp:#fff}
.ctc-page .c-rs{--c:var(--rose);--t:var(--pk);--k:var(--rs)}
.ctc-page .c-tl{--c:var(--tl);--t:var(--mt);--k:var(--tld)}
.ctc-page .c-am{--c:var(--am);--t:var(--ap);--k:#8A5A0B}
.ctc-page .c-in{--c:var(--in);--t:var(--ip);--k:#4C4AA6}
.ctc-page .c-sl{--c:var(--sl);--t:var(--sp,#EBEDF2);--k:#3E4657}
/* ---- section header */
.ctc-page .ctc-top{display:flex;align-items:center;justify-content:space-between;gap:16px 36px;margin-bottom:26px}
.ctc-page .ctc-head{position:relative;flex:1 1 auto;min-width:0;padding-left:22px}
.ctc-page .ctc-head::before{content:"";position:absolute;left:0;top:2px;width:3px;height:62px;background:var(--rs)}
.ctc-page .ctc-eyebrow{font:600 13px/1.4 var(--bf);letter-spacing:.13em;color:var(--tl);color:#04737A;margin:0}
.ctc-page .ctc-h2{font-size:clamp(28px,3.5cqw,42px)!important;line-height:1.12!important;font-weight:800!important;letter-spacing:-.025em!important;color:var(--n)!important;margin:8px 0 0!important;text-wrap:balance}
.ctc-page .ctc-intro{font-size:17px;line-height:1.5;color:var(--ink);margin:10px 0 0;max-width:800px}
.ctc-page .ctc-intro a{color:var(--rs);text-decoration:underline}
.ctc-page .ctc-hand{display:none;flex:none;margin:0 10px 0 0;transform:rotate(-7deg);font:400 23px/1.25 Kalam,cursive!important;color:#22306b;text-align:center}
.ctc-page .ctc-hand span{display:block}
.ctc-page .ctc-hand svg{width:96px;height:11px;margin:4px 0 0 auto;color:var(--am)}
/* ---- shared parts */
.ctc-page .ctc-ic{flex:none;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--c);color:#fff}
.ctc-page .ctc-ic svg{width:52%;height:52%}
.ctc-page h3{font-size:17px!important;line-height:1.25!important;font-weight:700!important;letter-spacing:-.01em!important;color:var(--n)!important}
.ctc-page .ctc-grid2{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin:0}
.ctc-page .ctc-card{display:flex;align-items:center;gap:18px;background:var(--t,#fff);border-radius:12px;padding:20px;box-shadow:none;min-width:0}
.ctc-page .ctc-card p{font-size:15px;line-height:1.42;color:var(--ink);margin:5px 0 0}
.ctc-page .ctc-plain{background:#fff;box-shadow:0 6px 20px rgba(40,30,20,.06)}
.ctc-page .ctc-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ctc-page .ctc-btn{justify-content:center;gap:10px;min-height:48px;padding:10px 22px;border-radius:4px;border:1.5px solid var(--rs);font:600 15px/1.2 var(--bf)!important;background:var(--rs);color:#fff!important;text-align:center;transition:background .2s,color .2s,border-color .2s,transform .2s}
.ctc-page .ctc-btn:hover{background:var(--rsh);border-color:var(--rsh);transform:translateY(-1px)}
.ctc-page .ctc-btn svg{width:18px;height:18px;flex:none}
.ctc-page .ctc-btn--out{background:#fff;border-color:#4a5266;color:var(--n)!important}
.ctc-page .ctc-btn--out:hover{background:var(--n);border-color:var(--n);color:#fff!important}
.ctc-page .ctc-btn--inv{background:#fff;border-color:#fff;color:var(--rs)!important}
.ctc-page .ctc-btn--inv:hover{background:#FBE9EF;border-color:#FBE9EF}
.ctc-page .ctc-btn--ghost{background:transparent;border-color:rgba(255,255,255,.9)}
.ctc-page .ctc-btn--ghost:hover{background:#fff;border-color:#fff;color:var(--rs)!important}
.ctc-page .ctc-btns{display:flex;flex-wrap:wrap;gap:12px}
.ctc-page .ctc-band{display:flex;flex-wrap:wrap;align-items:center;gap:14px 20px;margin-top:18px;padding:18px 22px;background:#fff;border-left:5px solid var(--c);border-radius:12px;box-shadow:0 6px 20px rgba(40,30,20,.07)}
.ctc-page .ctc-white .ctc-band{background:var(--t);box-shadow:none}
.ctc-page .ctc-band__t{flex:1 1 260px;min-width:0}
.ctc-page .ctc-band__t h3{font-size:19px!important}
.ctc-page .ctc-band__t p{font-size:15px;line-height:1.4;color:var(--ink);margin:4px 0 0}
.ctc-page .ctc-img{position:relative;border-radius:12px;min-width:0;aspect-ratio:16/9}
.ctc-page .ctc-img picture{position:absolute;inset:0;display:block}
.ctc-page .ctc-img img{display:block;max-width:none}
.ctc-page .ctc-frame{position:relative;min-width:0}
.ctc-page .ctc-tag{position:absolute;z-index:2;left:18px;bottom:22px;margin:0!important;padding:14px 22px 14px 18px;background:var(--tld);color:#fff;font:600 13px/1.65 var(--bf)!important;letter-spacing:.13em!important;text-transform:uppercase;clip-path:polygon(6% 0,100% 5%,98% 100%,0 100%)}
.ctc-page .ctc-tag span{display:block}
.ctc-page .ctc-frame::after{content:"";position:absolute;z-index:1;left:0;right:0;bottom:0;height:40px;background:var(--rose);clip-path:polygon(0 55%,100% 0,100% 100%,0 100%);border-radius:0 0 12px 12px}
.ctc-page .ctc-split{display:grid;grid-template-columns:minmax(0,1fr);gap:20px}
/* ---- 1 hero */
.ctc-page .ctc-hero{position:relative;background:var(--bg);overflow:hidden}
.ctc-page .ctc-hero__grid{display:grid;grid-template-columns:minmax(0,1fr)}
.ctc-page .ctc-hero__copy{position:relative;z-index:2;padding:40px var(--gut)}
.ctc-page .ctc-hero h1{font-size:clamp(34px,4.5cqw,58px)!important;line-height:1.06!important;font-weight:800!important;letter-spacing:-.03em!important;color:var(--n)!important;margin:12px 0 14px!important;text-wrap:balance}
.ctc-page .ctc-hero__sub{font:700 clamp(18px,1.8cqw,21px)/1.3 var(--hf)!important;color:var(--rs);margin:0 0 8px!important}
.ctc-page .ctc-hero__lead{font-size:clamp(16px,1.6cqw,19px);line-height:1.5;color:var(--ink);max-width:600px;margin:0 0 24px!important}
.ctc-page .ctc-hero__photo{position:relative;min-height:300px}
.ctc-page .ctc-hero__photo .ctc-img{border-radius:0;height:100%;aspect-ratio:16/9}
.ctc-page .ctc-factsbar{position:relative;z-index:2;background:#fff;border-top:4px solid var(--rose)}
.ctc-page .ctc-facts{display:grid;grid-template-columns:minmax(0,1fr);padding-top:14px;padding-bottom:14px}
.ctc-page .ctc-fact{display:flex;align-items:center;gap:14px;padding:10px 0}
.ctc-page .ctc-fact>span{flex:none;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--t);color:var(--k)}
.ctc-page .ctc-fact>span svg{width:29px;height:29px}
.ctc-page .ctc-fact b{display:block;font:700 16px/1.25 var(--bf);color:var(--n)}
.ctc-page .ctc-fact div span{display:block;font-size:14px;line-height:1.35;color:var(--mut);margin-top:2px}
/* ---- 2 glance */
.ctc-page .ctc-answer{font-size:clamp(17px,1.75cqw,20px);line-height:1.5;color:var(--n);margin:0 0 22px!important;padding-left:22px;max-width:900px}
.ctc-page .ctc-s-glance .ctc-top{margin-bottom:12px}
.ctc-page .ctc-gf small{display:block;font:500 14px/1.3 var(--bf);color:var(--ink);margin-bottom:3px}
.ctc-page .ctc-gf b{display:block;font:700 17px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-s-choose .ctc-intro{max-width:640px}
/* ---- backdrop images: §26, §28 */
.ctc-page .ctc-bd{position:absolute!important;margin:0!important;pointer-events:none;overflow:hidden}
.ctc-page .ctc-bd img{display:block;width:100%;height:100%;max-width:none;object-fit:cover}
.ctc-page .ctc-bd--cta{left:0;top:0;bottom:0;width:50%;mix-blend-mode:screen;opacity:.3;-webkit-mask-image:linear-gradient(90deg,#000 55%,transparent);mask-image:linear-gradient(90deg,#000 55%,transparent)}
.ctc-page .ctc-bd--cta img{object-position:0 100%}
.ctc-page .ctc-bd--enq{display:none;opacity:.6;right:0;top:0;width:min(50%,680px);height:225px;mix-blend-mode:multiply;-webkit-mask-image:linear-gradient(90deg,transparent 8%,#000 45%);mask-image:linear-gradient(90deg,transparent 8%,#000 45%)}
.ctc-page .ctc-bd--enq img{object-position:100% 100%}
.ctc-page .ctc-bd--aside{display:none;left:0;right:0;bottom:0;height:130px;mix-blend-mode:screen;opacity:.3}
.ctc-page .ctc-bd--aside img{object-position:50% 100%}
/* BG-04…08 (Tweaks 4): soft high-key photos multiplied into plain sections, behind the content (U24): §3 has none since Tweaks 5 follow-up (user, 2026-11-26: "remove the backdrop image");
   §7 §17 §20 §23 behind the free right side of the header row, fading left and down. .is-empty = a faint wash until the image arrives (U22) */
.ctc-page .ctc-bd--why,.ctc-page .ctc-bd--fw,.ctc-page .ctc-bd--learn,.ctc-page .ctc-bd--price,.ctc-page .ctc-bd--faq{display:none;mix-blend-mode:multiply;opacity:.6}
.ctc-page .ctc-bd--fw,.ctc-page .ctc-bd--learn,.ctc-page .ctc-bd--price,.ctc-page .ctc-bd--faq{right:0;top:0;width:min(50%,660px);height:330px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 45%),linear-gradient(0deg,transparent,#000 45%);mask-image:linear-gradient(90deg,transparent,#000 45%),linear-gradient(0deg,transparent,#000 45%);-webkit-mask-composite:source-in;mask-composite:intersect}
.ctc-page .ctc-bd--fw img,.ctc-page .ctc-bd--learn img,.ctc-page .ctc-bd--price img,.ctc-page .ctc-bd--faq img{object-position:100% 0}
.ctc-page .ctc-bd.is-empty{mix-blend-mode:normal;opacity:1}
.ctc-page .ctc-bd--fw.is-empty,.ctc-page .ctc-bd--price.is-empty{background:radial-gradient(closest-side at 70% 35%,rgba(170,39,85,.09),transparent)}
.ctc-page .ctc-bd--learn.is-empty,.ctc-page .ctc-bd--faq.is-empty{background:radial-gradient(closest-side at 70% 35%,rgba(111,109,196,.12),transparent)}
/* ---- 3 why: numbered list 01–04 beside the heading (user picked option C, Tweaks 5 follow-up, 2026-11-26) */
.ctc-page .ctc-wl{position:relative;margin:0;padding:0 0 0 22px;list-style:none}
.ctc-page .ctc-wl::before{content:"";position:absolute;left:0;top:6px;bottom:6px;width:4px;border-radius:4px;background:linear-gradient(180deg,var(--rs),var(--tl),var(--am),var(--in))}
.ctc-page .ctc-wl li{display:grid;grid-template-columns:48px minmax(0,1fr) auto;gap:14px;align-items:center;margin:0;padding:16px 0;border-bottom:1px solid var(--line)}
.ctc-page .ctc-wl li:last-child{border-bottom:0}
.ctc-page .ctc-wl__n{font-size:34px;font-weight:800;line-height:1;letter-spacing:-.03em;color:var(--c)}
.ctc-page .ctc-wl h3{margin:0 0 4px;font-size:18px;line-height:1.3;color:var(--n)}
.ctc-page .ctc-wl p{margin:0;font-size:15px;line-height:1.55;color:var(--mut)}
.ctc-page .ctc-wl__ic{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--t);color:var(--k)}
.ctc-page .ctc-wl__ic svg{width:22px;height:22px}
@container ctc (max-width:459px){.ctc-page .ctc-wl{padding-left:16px}.ctc-page .ctc-wl li{grid-template-columns:38px minmax(0,1fr);gap:10px}.ctc-page .ctc-wl__n{font-size:28px}.ctc-page .ctc-wl__ic{display:none}}
@container ctc (min-width:900px){.ctc-page .ctc-wl li{grid-template-columns:64px minmax(0,1fr) auto;gap:18px;padding:20px 0}.ctc-page .ctc-wl__n{font-size:44px}}
/* ---- 4 challenges */
.ctc-page .ctc-flow{display:grid;grid-template-columns:minmax(0,1fr);gap:8px}
.ctc-page .ctc-fcol{display:flex;flex-direction:column;background:var(--t);border-radius:12px;padding:16px;min-width:0}
.ctc-page .ctc-fcol>h3{display:flex;align-items:center;gap:10px;margin:0 0 12px!important;font-size:18px!important;color:var(--k)!important}
.ctc-page .ctc-fcol>h3 .ctc-ic{width:40px;height:40px}
.ctc-page .ctc-fcol ul{flex:1;display:flex;flex-direction:column;gap:8px}
.ctc-page .ctc-fcol li{flex:1 1 auto;display:flex;align-items:center;gap:12px;background:#fff;border-radius:8px;padding:8px 14px;min-height:52px;font:600 15px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-fcol li svg{flex:none;width:24px;height:24px;color:var(--c)}
.ctc-page .ctc-farr{display:flex;align-items:center;justify-content:center}
.ctc-page .ctc-farr span,.ctc-page .ctc-sarr{width:32px;height:32px;border-radius:50%;background:var(--tl);color:#fff;display:flex;align-items:center;justify-content:center}
.ctc-page .ctc-farr span{transform:rotate(90deg)}
.ctc-page .ctc-farr svg,.ctc-page .ctc-sarr svg{width:17px;height:17px}
/* ---- 5 outcomes */
.ctc-page .ctc-teal{background:var(--tld) linear-gradient(180deg,#07757B,#056A70 45%,#045F64);--pk:#FFF4F7;--mt:#F2FBFB;--ap:#FFF9EF;--ip:#F5F5FF}
.ctc-page .ctc-navy{background:linear-gradient(180deg,#141A33,#0E1328);--pk:#FFF4F7;--mt:#F2FBFB;--ap:#FFF9EF;--ip:#F5F5FF}
.ctc-page .ctc-indigo{background:linear-gradient(160deg,#4F4DAA,#3A388D);--pk:#FFF4F7;--mt:#F2FBFB;--ap:#FFF9EF;--ip:#F5F5FF}
.ctc-page .ctc-rasp{background:linear-gradient(160deg,#A12552,#7A1A3E);--pk:#FFF4F7;--mt:#F2FBFB;--ap:#FFF9EF;--ip:#F5F5FF}
.ctc-page .ctc-rasp .ctc-head::before{background:#F4C67A!important}
.ctc-page :is(.ctc-teal,.ctc-navy,.ctc-indigo,.ctc-rasp) .ctc-head::before{background:#F08AA8}
.ctc-page .ctc-teal .ctc-eyebrow{color:#D9F1F1}
.ctc-page :is(.ctc-navy,.ctc-indigo,.ctc-rasp) .ctc-eyebrow{color:#F4C67A}
.ctc-page :is(.ctc-teal,.ctc-navy,.ctc-indigo,.ctc-rasp) .ctc-h2{color:#fff!important}
.ctc-page :is(.ctc-teal,.ctc-navy,.ctc-indigo,.ctc-rasp) .ctc-intro{color:rgba(255,255,255,.94)}
.ctc-page :is(.ctc-teal,.ctc-navy,.ctc-indigo,.ctc-rasp) .ctc-hand{color:#fff}
.ctc-page .ctc-navy .ctc-choose__bg{width:58%;height:100%;opacity:.42;-webkit-mask-image:linear-gradient(90deg,transparent,#000 60%);mask-image:linear-gradient(90deg,transparent,#000 60%);-webkit-mask-composite:source-over;mask-composite:add}
/* ---- 6 apply */
.ctc-page .ctc-areas{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.ctc-page .ctc-areas .ctc-card{flex-direction:column;justify-content:flex-start;text-align:center;padding:20px 10px;gap:12px}
.ctc-page .ctc-areas b{font:700 15px/1.25 var(--bf);color:var(--n)}
/* ---- 7 framework */
.ctc-page .ctc-fw{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-fw li{position:relative}
.ctc-page .ctc-fw .ctc-card{height:100%}
.ctc-page .ctc-fw .ctc-ic{width:68px;height:68px}
/* ---- 8 curriculum */
.ctc-page .ctc-mods{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
.ctc-page .ctc-module{position:relative;padding:16px}
.ctc-page .ctc-module small{flex:none;width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:color-mix(in srgb,var(--c) 26%,#fff);font:700 16px/1 var(--bf);color:var(--k)}
.ctc-page .ctc-module .ctc-ic{width:52px;height:52px}
.ctc-page .ctc-module h3{font-size:16px!important}
/* ---- 9 scenarios */
.ctc-page .ctc-scen{display:grid;grid-template-rows:auto auto 1fr auto;justify-items:start;gap:0;align-items:start;border-top:4px solid var(--c)}
.ctc-page .ctc-scen__c{display:inline-flex;align-items:center;gap:6px;padding:4px 12px 4px 8px;border-radius:999px;background:var(--t);font:600 14px/1.3 var(--bf);color:var(--k)}
.ctc-page .ctc-scen__c svg{width:16px;height:16px}
.ctc-page .ctc-scen h3{font-size:18px!important;margin-top:12px!important}
.ctc-page .ctc-scen__s{display:flex;align-items:center;gap:8px;width:100%;margin-top:12px!important;padding-top:12px;border-top:1px solid var(--line);font-weight:600;font-size:14px!important;color:var(--k)!important}
.ctc-page .ctc-scen__s svg{flex:none;width:18px;height:18px}
/* ---- 10 choose */
.ctc-page .ctc-choose__bg{position:absolute!important;right:0;top:0;width:44%;height:270px;aspect-ratio:auto!important;border-radius:0!important;opacity:.3;-webkit-mask-image:linear-gradient(90deg,transparent,#000 55%),linear-gradient(0deg,transparent,#000 45%);mask-image:linear-gradient(90deg,transparent,#000 55%),linear-gradient(0deg,transparent,#000 45%);-webkit-mask-composite:source-in;mask-composite:intersect}
/* ---- 11 audience */
.ctc-page .ctc-aud{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-box{display:flex;flex-direction:column;border-radius:12px;padding:20px;background:var(--t);min-width:0}
.ctc-page .ctc-box>h3{display:flex;align-items:center;gap:12px;font-size:18px!important;color:var(--k)!important;margin:0 0 12px!important;min-height:46px}
.ctc-page .ctc-box>h3 .ctc-ic{width:42px;height:42px}
.ctc-page .ctc-box ul{display:grid;gap:8px;flex:1;grid-auto-rows:1fr}
.ctc-page .ctc-box li{display:flex;align-items:center;gap:12px;background:#fff;border-radius:8px;padding:8px 14px;min-height:54px;font-size:15px;line-height:1.3;color:var(--n)}
.ctc-page .ctc-box li svg{flex:none;width:24px;height:24px;color:var(--c)}
/* ---- 12 prereq */
.ctc-page .ctc-strip{display:flex;align-items:center;gap:18px;margin-top:14px;padding:18px 22px;border-radius:12px;background:var(--t)}
.ctc-page .ctc-strip p{font-size:15px;line-height:1.45;color:var(--ink);margin:3px 0 0}
/* ---- 13 assess */
.ctc-page .ctc-stp{align-items:flex-start}
.ctc-page .ctc-stp small{display:block;font:700 15px/1.2 var(--bf);color:var(--k);margin-bottom:3px}
/* ---- 16 formats */
.ctc-page .ctc-fmt{flex-direction:column;align-items:flex-start;gap:14px;padding:22px}
/* ---- 17, 27 step cards */
.ctc-page .ctc-steps{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-step{position:relative}
.ctc-page .ctc-step .ctc-card{height:100%}
.ctc-page .ctc-step small{display:block;font:700 16px/1.2 var(--bf);color:var(--k);margin-bottom:3px}
.ctc-page .ctc-sarr{display:none;position:absolute;z-index:2;background:var(--c)}
/* ---- 18 agenda */
.ctc-page .ctc-days{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-day{display:flex;flex-direction:column;background:var(--t);border-radius:12px;padding:10px;min-width:0}
.ctc-page .ctc-day__b{display:flex;align-items:center;gap:16px;padding:10px 12px 16px}
.ctc-page .ctc-day__b h3{font-size:22px!important}
.ctc-page .ctc-day__b p{font-size:16px;line-height:1.3;color:var(--ink);margin:2px 0 0}
.ctc-page .ctc-row{flex:1 0 auto;display:grid;grid-template-columns:120px minmax(0,1fr);min-height:56px;background:#fff}
.ctc-page .ctc-row:last-child{border-radius:0 0 8px 8px}
.ctc-page .ctc-row--h{flex:none;min-height:0;border-radius:8px 8px 0 0;background:color-mix(in srgb,var(--c) 20%,#fff);font:700 14px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-row--h>div{padding:9px 10px 9px 14px}
.ctc-page .ctc-row+.ctc-row{border-top:1px solid color-mix(in srgb,var(--c) 16%,#fff)}
.ctc-page .ctc-row>div+div,.ctc-page .ctc-row>time+div{border-left:1px solid color-mix(in srgb,var(--c) 16%,#fff)}
.ctc-page .ctc-row time{display:flex;align-items:center;white-space:nowrap;padding:8px 4px 8px 14px;font-size:14px;line-height:1.25;color:var(--n);font-variant-numeric:tabular-nums}
.ctc-page .ctc-row>time+div{display:flex;align-items:center;gap:14px;padding:8px 12px 8px 14px}
.ctc-page .ctc-row>time+div>svg{flex:none;width:27px;height:27px;color:var(--g,var(--c))}
.ctc-page .ctc-row small{display:block;font:500 13px/1.3 var(--bf);color:var(--mut)}
.ctc-page .ctc-row b{display:block;font:600 15px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-row--brk{min-height:44px;background:color-mix(in srgb,var(--c) 7%,#fff)}
.ctc-page .ctc-row--brk b{font-weight:400;color:var(--ink)}
.ctc-page .ctc-row--brk>time+div>svg{color:var(--mut)}
/* ---- 20 pricing */
.ctc-page .ctc-prices{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-price{display:flex;flex-direction:column;border-radius:12px;background:var(--t);text-align:center;min-width:0}
.ctc-page .ctc-price__h{display:flex;flex-direction:column;align-items:center;gap:10px;padding:20px 14px 16px}
.ctc-page .ctc-price__h h3{font-size:20px!important}
.ctc-page .ctc-price__b{flex:1;margin:0 2px 2px;padding:18px 18px 20px;background:#fff;border-radius:12px 12px 10px 10px}
.ctc-page .ctc-price__b b{display:block;font:800 clamp(25px,2.6cqw,32px)/1.1 var(--hf);letter-spacing:-.02em;color:var(--n)}
.ctc-page .ctc-price__b span{display:block;font-size:14px;color:var(--mut);margin-top:4px}
.ctc-page .ctc-price__b p{font-size:15px;line-height:1.42;color:var(--ink);margin:12px 0 0}
/* ---- 22 reviews (Tweaks 4: three equal cards, company on top, quote below, a large faint quote mark fills the foot) */
.ctc-page .ctc-revs{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-review{--tone:var(--c);position:relative;display:flex;flex-direction:column;gap:16px;margin:0;padding:22px 24px 26px;background:#fff;border-top:4px solid var(--c);border-radius:12px;box-shadow:0 8px 24px -10px rgba(40,30,20,.16);overflow:hidden;min-width:0}
.ctc-page .ctc-review__q{position:absolute;right:14px;bottom:8px;width:92px;height:92px;color:var(--c);opacity:.13}
.ctc-page .ctc-review blockquote{position:relative;margin:0!important;padding:0!important;border:0!important;font:600 19px/1.45 var(--bf)!important;letter-spacing:-.005em;color:var(--n);font-style:normal}
.ctc-page .ctc-review figcaption{order:-1;display:flex;align-items:center;gap:14px;min-width:0;padding-bottom:16px;border-bottom:1px solid var(--line)}
.ctc-page .ctc-review__l{flex:none;display:flex;align-items:center;justify-content:center;width:84px;height:56px;padding:6px;background:#fff;border:1px solid var(--line);border-radius:8px}
.ctc-page .ctc-review__l img{width:100%;height:100%;max-width:none;object-fit:contain;border-radius:0}
.ctc-page .ctc-nolog{width:40px;height:40px;color:var(--k);padding:6px}
.ctc-page .ctc-review cite{display:block;min-width:0;font-style:normal}
.ctc-page .ctc-review cite b{display:block;font:700 15px/1.3 var(--bf);color:var(--n)}
/* ---- 23 faq */
.ctc-page .ctc-faqs{display:grid;grid-template-columns:minmax(0,1fr);gap:10px 16px}
.ctc-page .ctc-faqcol{display:grid;gap:10px;align-content:start;min-width:0}
.ctc-page .ctc-faq{margin:0;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.ctc-page .ctc-faq[open]{background:var(--t);border-color:transparent}
.ctc-page .ctc-faq summary{gap:14px;min-height:64px;padding:10px 16px;font:600 16px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-faq summary b{flex:none;width:36px;height:36px;border-radius:50%;background:var(--c);color:#fff;display:flex;align-items:center;justify-content:center;font:700 16px/1 var(--bf)}
.ctc-page .ctc-faq summary span{flex:1 1 auto;min-width:0}
.ctc-page .ctc-faq summary>svg{flex:none;width:20px;height:20px;color:var(--n);transition:transform .25s}
.ctc-page .ctc-faq[open] summary>svg{transform:rotate(45deg)}
.ctc-page .ctc-faq__a{padding:0 20px 18px 66px}
.ctc-page .ctc-faq__a p{font-size:15.5px;line-height:1.5;color:var(--ink)}
/* ---- 24 courses (Tweaks 4: course tiles, not strips) */
.ctc-page .ctc-cgrid{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-course{--tone:var(--c);display:flex;flex-direction:column;min-width:0;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;color:var(--ink);text-decoration:none!important;box-shadow:0 8px 22px -12px rgba(40,30,20,.18)}
.ctc-page .ctc-course__h{position:relative;display:flex;align-items:center;gap:14px;min-height:108px;padding:20px 22px;background:linear-gradient(135deg,var(--c),var(--k));overflow:hidden}
.ctc-page .ctc-course__h .ctc-ic{width:56px;height:56px;background:#fff;color:var(--k)}
.ctc-page .ctc-course__h small{position:relative;font:600 12.5px/1.3 var(--bf);letter-spacing:.12em;text-transform:uppercase;color:#fff}
.ctc-page .ctc-course__h i{position:absolute;right:-14px;bottom:-26px;width:120px;height:120px;color:#fff;opacity:.16}
.ctc-page .ctc-course__b{display:flex;flex-direction:column;flex:1 1 auto;padding:20px 22px 18px}
.ctc-page .ctc-course h3{font-size:21px!important;margin:0!important}
.ctc-page .ctc-course p{flex:1 1 auto;font-size:15px;line-height:1.45;color:var(--ink);margin:6px 0 16px}
.ctc-page .ctc-course__go{display:flex;align-items:center;gap:8px;padding-top:14px;border-top:1px solid var(--line);font:700 15px/1.2 var(--bf);color:var(--k)}
.ctc-page .ctc-course__go svg{width:17px;height:17px;transition:transform .25s}
.ctc-page .ctc-course:hover .ctc-course__go svg{transform:translateX(4px)}
/* ---- 12 prereq (Tweaks 4: one spec panel) */
.ctc-page .ctc-spec{border-radius:14px;overflow:hidden;background:var(--cream);border:1px solid var(--line)}
.ctc-page .ctc-spec__row{display:grid;grid-template-columns:minmax(0,1fr);margin:0}
.ctc-page .ctc-spec__i{display:flex;align-items:center;gap:18px;padding:22px 24px;min-width:0}
.ctc-page .ctc-spec__i+.ctc-spec__i{border-top:1px solid var(--line)}
.ctc-page .ctc-spec__i .ctc-ic{width:56px;height:56px}
.ctc-page .ctc-spec dt{font:600 12.5px/1.3 var(--bf);letter-spacing:.12em;text-transform:uppercase;color:var(--k)}
.ctc-page .ctc-spec dd{margin:4px 0 0}
.ctc-page .ctc-spec dd b{display:block;font:800 clamp(26px,3cqw,34px)/1.1 var(--bf);letter-spacing:-.02em;color:var(--n)}
.ctc-page .ctc-spec dd span{display:block;font-size:15px;line-height:1.4;color:var(--ink);margin-top:4px}
.ctc-page .ctc-spec__note{display:flex;align-items:center;gap:18px;padding:20px 24px;background:linear-gradient(90deg,#4C4AA6,#6F6DC4);color:#fff}
.ctc-page .ctc-spec__note .ctc-ic{width:50px;height:50px;background:#fff;color:#4C4AA6}
.ctc-page .ctc-spec__note h3{color:#fff!important}
.ctc-page .ctc-spec__note p{font-size:15px;line-height:1.45;color:rgba(255,255,255,.94);margin:3px 0 0}
/* ---- 25 locations */
.ctc-page .ctc-map{width:100%;max-width:600px;margin:0 auto;container:ctcm/inline-size}
.ctc-page .ctc-map svg{height:auto}
.ctc-page .ctc-map text{font:600 15px Figtree,sans-serif;fill:#16203a;paint-order:stroke;stroke:#F9F4ED;stroke-width:4px;stroke-linejoin:round}
.ctc-page .ctc-reg{flex-direction:column;align-items:flex-start;gap:10px;padding:18px}
.ctc-page .ctc-reg>svg{flex:none;width:44px;height:44px;color:var(--k)}
.ctc-page .ctc-reg h3{font-size:18px!important}
.ctc-page .ctc-regs>:last-child:nth-child(odd){grid-column:1/-1;flex-direction:row;align-items:center;gap:18px}
.ctc-page .ctc-reg p{margin-top:4px!important}
@container ctcm (max-width:459px){.ctc-page .ctc-map text{font-size:24px;stroke-width:6px}.ctc-page .ctc-map .is-minor text,.ctc-page .ctc-map .is-minor .ctc-ld{display:none}}
/* ---- 26 cta */
.ctc-page .ctc-cta{position:relative;overflow:hidden;background:#A22450 linear-gradient(120deg,#B02C5B,#A22450 55%,#8C1E45);color:#fff}
.ctc-page .ctc-cta__main{position:relative;overflow:hidden}
.ctc-page .ctc-cta__bg{position:absolute!important;right:0;top:0;bottom:0;width:56%;border-radius:0!important;aspect-ratio:auto!important;-webkit-mask-image:linear-gradient(90deg,transparent,#000 24%);mask-image:linear-gradient(90deg,transparent,#000 24%)}
.ctc-page .ctc-cta .ctc-wrap{padding-top:56px;padding-bottom:56px}
.ctc-page .ctc-cta .ctc-head::before{background:#fff}
.ctc-page .ctc-cta .ctc-eyebrow{color:#FBE4EC}
.ctc-page .ctc-cta .ctc-h2{color:#fff!important;font-size:clamp(30px,3.9cqw,48px)!important}
.ctc-page .ctc-cta .ctc-intro{font-size:clamp(17px,1.7cqw,19px);color:rgba(255,255,255,.96)}
.ctc-page .ctc-cta .ctc-btns{margin:26px 0 0 22px}
.ctc-page .ctc-pts{position:relative;z-index:1;background:#7D1A3E}
.ctc-page .ctc-pts>div{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;padding-top:20px!important;padding-bottom:20px!important}
.ctc-page .ctc-pt{display:flex;align-items:center;gap:14px}
.ctc-page .ctc-pt>svg{flex:none;width:36px;height:36px;color:#F6C9D6}
.ctc-page .ctc-pt b{display:block;font:700 16px/1.3 var(--bf);color:#fff}
.ctc-page .ctc-pt span{display:block;font-size:14px;line-height:1.35;color:rgba(255,255,255,.92);margin-top:2px}
.ctc-page .ctc-nb{white-space:nowrap}
/* ---- 28 enquire */
.ctc-page .ctc-s-enquire .ctc-intro{max-width:540px}
.ctc-page .ctc-enq{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-fcard{background:#fff;border-radius:14px;padding:28px;min-width:0;box-shadow:0 8px 28px rgba(40,30,20,.07)}
.ctc-page .ctc-fcard>h3{font-size:22px!important;margin-top:6px!important}
.ctc-page .ctc-fcard>p{font-size:15px;color:var(--mut);margin:4px 0 18px}
.ctc-page .ctc-fcard>p.ctc-priv{font-size:14px;margin:12px 0 0}
.ctc-page .ctc-fcard>p.ctc-eyebrow{font-size:13px;color:#04737A;margin:0}
.ctc-page .ctc-priv a{color:var(--rs);text-decoration:underline}
.ctc-page .ctc-aside{position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:center;gap:24px;border-radius:14px;padding:32px;color:#fff;background:linear-gradient(160deg,#07757B,#045F64 60%,#034B4F)}
.ctc-page .ctc-aside>*{position:relative}
.ctc-page .ctc-aside h3{font-size:24px!important;line-height:1.18!important;color:#fff!important}
.ctc-page .ctc-aside>div>p{font-size:16px;line-height:1.45;color:rgba(255,255,255,.94);margin:8px 0 0}
.ctc-page .ctc-aside ul{display:grid;gap:18px}
.ctc-page .ctc-aside li{display:flex;align-items:center;gap:16px}
.ctc-page .ctc-aside li .ctc-ic{width:52px;height:52px;background:var(--t);color:var(--k)}
.ctc-page .ctc-aside h4{font:700 17px/1.3 var(--bf)!important;color:#fff!important}
.ctc-page .ctc-aside li p{font-size:15px;line-height:1.4;color:rgba(255,255,255,.92);margin:2px 0 0}
.ctc-page .ctc-ways{display:grid;gap:10px}
.ctc-page .ctc-ways a{display:flex;align-items:center;gap:14px;padding:12px 16px;border-radius:10px;background:#fff;color:var(--n)}
.ctc-page .ctc-ways small{display:block;font-size:13px;line-height:1.3;color:var(--mut)}
.ctc-page .ctc-ways b{display:block;font:700 16px/1.3 var(--bf);color:var(--n);overflow-wrap:anywhere}
.ctc-page .ctc-ways .ctc-ic{width:42px;height:42px}
.ctc-page .ctc-form{container:ctcf/inline-size}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:16px;margin:0!important;padding:0!important;background:none!important;border:0!important;font-family:var(--bf)}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>*{grid-column:1/-1;order:9}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>.forminator-row{margin:0 0 14px!important}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>.forminator-row>.forminator-col{padding:0!important;min-width:0}
.ctc-page .ctc-form .forminator-ui .forminator-row:has(#name-1),.ctc-page .ctc-form .forminator-ui .forminator-row:has(#email-1),.ctc-page .ctc-form .forminator-ui .forminator-row:has(#number-1){display:contents!important}
.ctc-page .ctc-form .forminator-ui .forminator-response-message{order:0}
.ctc-page .ctc-form .forminator-ui #name-1,.ctc-page .ctc-form .forminator-ui #email-1,.ctc-page .ctc-form .forminator-ui #phone-1,.ctc-page .ctc-form .forminator-ui #number-1,.ctc-page .ctc-form .forminator-ui #text-1{grid-column:auto;min-width:0;padding:0!important;margin:0 0 14px!important;width:auto!important;max-width:none!important;flex:none!important}
.ctc-page .ctc-form .forminator-ui #name-1{order:1}
.ctc-page .ctc-form .forminator-ui #email-1{order:2}
.ctc-page .ctc-form .forminator-ui #phone-1{order:3}
.ctc-page .ctc-form .forminator-ui #number-1{order:4}
.ctc-page .ctc-form .forminator-ui #text-1{order:5;grid-column:1/-1}
.ctc-page .ctc-form .forminator-ui .forminator-label{display:block!important;font:600 14px/1.3 var(--bf)!important;color:var(--n)!important;margin:0 0 6px!important}
.ctc-page .ctc-form .forminator-ui .forminator-required{color:#C2183C!important}
.ctc-page .ctc-form .forminator-ui input.forminator-input,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:auto!important;min-height:46px;border:1px solid #D2D6E0!important;border-radius:6px!important;padding:11px 14px!important;font:400 15px/1.4 var(--bf)!important;color:var(--ink)!important;background:#fff!important;box-shadow:none!important}
.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{min-height:104px!important;resize:vertical}
.ctc-page .ctc-form .forminator-ui input.forminator-input:focus,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--tl)!important;box-shadow:0 0 0 3px rgba(7,133,140,.15)!important;outline:0!important}
.ctc-page .ctc-form .forminator-ui .iti{display:block!important;width:100%!important}
.ctc-page .ctc-form .forminator-ui .iti input.forminator-input{padding-left:92px!important}
.ctc-page .ctc-form .forminator-ui .forminator-checkbox-box{border-color:var(--tl)!important}
.ctc-page .ctc-form .forminator-ui .forminator-description:has(>span[data-limit]:only-child),.ctc-page .ctc-form .forminator-ui .forminator-description>span[data-limit]{display:none!important}
.ctc-page .ctc-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:13px!important;color:#B3163A!important}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit{display:inline-flex!important;align-items:center;justify-content:center;gap:10px;min-height:50px;height:auto!important;padding:10px 32px!important;border:0!important;border-radius:4px!important;background:var(--rs)!important;color:#fff!important;font:600 16px/1.2 var(--bf)!important;text-transform:none!important;box-shadow:none!important;cursor:pointer}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit::after{content:"\2192";font-size:18px;line-height:1}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit:hover{background:var(--rsh)!important}
.ctc-page .ctc-form .forminator-module-edit-link{display:none!important}
.ctc-page .ctc-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container ctcf (max-width:419px){.ctc-page .ctc-form .forminator-ui.forminator-custom-form{grid-template-columns:minmax(0,1fr)}}
@container ctcf (max-width:303px){.ctc-page .ctc-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:244px!important;height:63px!important;overflow:visible!important}}
/* ---- footer */
.ctc-page .ctc-footer{background:#fff;border-top:4px solid var(--rose);padding-top:40px}
.ctc-page .ctc-fgrid{display:grid;grid-template-columns:minmax(0,1fr);gap:28px}
.ctc-page .ctc-flogo{display:flex;align-items:center;gap:14px;margin-bottom:14px}
.ctc-page .ctc-flogo img{width:64px;height:64px;object-fit:contain}
.ctc-page .ctc-flogo b{display:block;font:800 20px/1.1 var(--hf);color:var(--n);letter-spacing:.02em}
.ctc-page .ctc-flogo span span{display:block;font:600 12px/1.3 var(--bf);letter-spacing:.08em;text-transform:uppercase;color:var(--rs);margin-top:3px}
.ctc-page .ctc-fgcol p{font-size:15px;line-height:1.55;color:var(--mut);margin:0 0 14px}
.ctc-page .ctc-footer h3{font-size:18px!important;margin:0 0 12px!important}
.ctc-page .ctc-fgcol li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.45;margin:0 0 8px;color:var(--mut)}
.ctc-page .ctc-fgcol li a{color:var(--mut);overflow-wrap:anywhere}
.ctc-page .ctc-fgcol li a:hover,.ctc-page .ctc-more:hover{color:var(--rs);text-decoration:underline}
.ctc-page .ctc-fgcol li>svg{flex:none;width:19px;height:19px;margin-top:2px;color:var(--rs)}
.ctc-page .ctc-more{display:inline-flex;align-items:center;gap:8px;margin-top:6px;font:700 15px/1.3 var(--bf);color:var(--rs)}
.ctc-page .ctc-more svg{width:17px;height:17px}
.ctc-page .ctc-social{display:flex;gap:10px}
.ctc-page .ctc-social a{width:38px;height:38px;border-radius:6px;background:var(--rs);color:#fff;display:flex;align-items:center;justify-content:center}
.ctc-page .ctc-social svg{width:20px;height:20px}
.ctc-page .ctc-fbar{margin-top:32px;padding:16px 20px;border-top:1px solid var(--line);text-align:center;font-size:14px;line-height:1.4;color:var(--mut)}
/* ---- wider pages */
@container ctc (min-width:560px){
.ctc-page .ctc-g2,.ctc-page .ctc-g3,.ctc-page .ctc-mods,.ctc-page .ctc-prices,.ctc-page .ctc-g5{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-g5>:last-child:nth-child(odd){grid-column:1/-1}
.ctc-page .ctc-facts{grid-template-columns:repeat(2,minmax(0,1fr));column-gap:24px}
.ctc-page .ctc-fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@container ctc (min-width:640px){
.ctc-page .ctc-areas{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-cgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-hero .ctc-btns,.ctc-page .ctc-cta .ctc-btns{flex-wrap:nowrap}
}
@container ctc (min-width:700px){
.ctc-page .ctc-aud{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-aud .ctc-frame{grid-column:1/-1}
.ctc-page .ctc-aud .ctc-frame .ctc-img{aspect-ratio:5/2}
.ctc-page .ctc-faqs{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-pts>div{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-pt+.ctc-pt{padding-left:18px;border-left:1px solid rgba(255,255,255,.35)}
.ctc-page .ctc-spec__row{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-spec__i{flex-direction:column;align-items:flex-start;gap:14px}
.ctc-page .ctc-spec__i+.ctc-spec__i{border-top:0;border-left:1px solid var(--line)}
.ctc-page .ctc-mods{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-mods>:last-child{grid-column:2}
.ctc-page .ctc-module{flex-direction:column;justify-content:flex-start;text-align:center;gap:12px;padding:18px 12px 20px}
.ctc-page .ctc-module small{position:absolute;left:12px;top:12px}
.ctc-page .ctc-module .ctc-ic{width:62px;height:62px}
.ctc-page .ctc-cta__copy{max-width:calc(58cqw - var(--gut))}
.ctc-page .ctc-cta__bg{width:46%}
.ctc-page .ctc-gf{flex-direction:column;align-items:flex-start;gap:14px}
.ctc-page .ctc-g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-g3 .ctc-card{flex-direction:column;align-items:flex-start;gap:14px}
.ctc-page .ctc-fw,.ctc-page .ctc-steps{grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.ctc-page .ctc-fw .ctc-card,.ctc-page .ctc-step .ctc-card{flex-direction:column;text-align:center;gap:12px;padding:20px 10px}
.ctc-page .ctc-fw .ctc-card p,.ctc-page .ctc-step .ctc-card p{font-size:14px}
.ctc-page .ctc-fw li:not(:last-child)::before{content:"";position:absolute;z-index:1;left:calc(50% + 46px);width:calc(100% - 92px + 12px);top:54px;height:2px;background:linear-gradient(90deg,transparent,var(--c) 45%,var(--c) 55%,transparent)}
.ctc-page .ctc-fw li:not(:last-child)::after{content:"";position:absolute;z-index:2;left:calc(100% + 1px);top:50px;width:10px;height:10px;border-radius:50%;background:var(--c)}
.ctc-page .ctc-sarr{display:flex;left:calc(100% - 10px);top:38px}
}
@container ctc (max-width:699px){.ctc-page .ctc-cta__bg{display:none}}
@container ctc (min-width:860px){
.ctc-page .ctc-revs{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-cgrid{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-flow{grid-template-columns:minmax(0,1fr) 32px minmax(0,1fr) 32px minmax(0,1fr);gap:5px}
.ctc-page .ctc-farr span{transform:none}
}
@container ctc (min-width:900px){
.ctc-page .ctc-hand,.ctc-page .ctc-bd--enq,.ctc-page .ctc-bd--aside,.ctc-page .ctc-bd--why,.ctc-page .ctc-bd--fw,.ctc-page .ctc-bd--learn,.ctc-page .ctc-bd--price,.ctc-page .ctc-bd--faq{display:block}
.ctc-page .ctc-hero__grid{grid-template-columns:53% 47%;align-items:stretch}
.ctc-page .ctc-hero__copy{padding:56px 24px 56px max(var(--gut),calc((100cqw - 1180px)/2));display:flex;flex-direction:column;justify-content:center}
.ctc-page .ctc-hero__photo .ctc-img{position:absolute;inset:0;aspect-ratio:auto;-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%);mask-image:linear-gradient(90deg,transparent,#000 14%)}
.ctc-page .ctc-hero .ctc-btn{padding:10px 15px;font-size:14.5px!important}
.ctc-page .ctc-facts{grid-template-columns:.82fr .86fr 1fr 1.2fr;column-gap:18px}
.ctc-page .ctc-s-why .ctc-split{grid-template-columns:44fr 56fr;gap:56px;align-items:center}
.ctc-page .ctc-s-why .ctc-top{margin:0}
.ctc-page .ctc-split--l{grid-template-columns:34fr 66fr}
.ctc-page .ctc-split--r{grid-template-columns:64fr 36fr}
.ctc-page .ctc-split--l>.ctc-img,.ctc-page .ctc-split--r>.ctc-img,.ctc-page .ctc-split .ctc-frame .ctc-img{aspect-ratio:auto;height:100%;min-height:100%}
.ctc-page .ctc-split--r>.ctc-img,.ctc-page .ctc-split--r>.ctc-frame{order:2}
.ctc-page .ctc-mods{grid-template-columns:repeat(5,minmax(0,1fr))}
.ctc-page .ctc-mods>:last-child{grid-column:auto}
.ctc-page .ctc-prices{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-prices{grid-template-rows:auto 1fr}
.ctc-page .ctc-price{display:grid;grid-row:span 2;grid-template-rows:subgrid;row-gap:0}
.ctc-page .ctc-prices{row-gap:0}
.ctc-page .ctc-days{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-cta__copy{max-width:calc(54cqw - max(var(--gut),(100cqw - 1180px)/2))}
.ctc-page .ctc-cta__bg{width:50%}
.ctc-page .ctc-cta .ctc-btn{padding:10px 15px;font-size:14.5px!important}
.ctc-page .ctc-enq{grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);align-items:stretch}
.ctc-page .ctc-s-locations .ctc-split{grid-template-columns:54fr 46fr;gap:26px;align-items:center}
.ctc-page .ctc-g3x .ctc-card{flex-direction:row;align-items:flex-start;gap:18px}
.ctc-page .ctc-fgrid{grid-template-columns:1.35fr 1fr 1.1fr 1.25fr;gap:0}
.ctc-page .ctc-fgcol{padding:0 26px;border-left:1px solid var(--line)}
.ctc-page .ctc-fgcol:first-child{padding-left:0;border-left:0}
.ctc-page .ctc-fgcol:last-child{padding-right:0}
}
@container ctc (min-width:1060px){
.ctc-page .ctc-spec__i{flex-direction:row;align-items:center;gap:18px;padding:26px 26px}
.ctc-page .ctc-aud{grid-template-columns:30fr 36fr 34fr}
.ctc-page .ctc-aud .ctc-frame{grid-column:auto}
.ctc-page .ctc-aud .ctc-frame .ctc-img{aspect-ratio:auto;height:100%}
.ctc-page .ctc-fw .ctc-card,.ctc-page .ctc-step .ctc-card{padding:24px 16px}
.ctc-page .ctc-fw .ctc-card p,.ctc-page .ctc-step .ctc-card p{font-size:15px}
.ctc-page .ctc-g5{grid-template-columns:repeat(6,minmax(0,1fr))}
.ctc-page .ctc-g5>*{grid-column:span 2;flex-direction:column!important;align-items:flex-start!important}
.ctc-page .ctc-g5>:nth-child(n+4),.ctc-page .ctc-g5>:last-child:nth-child(odd){grid-column:span 3}
}
/* ---- photo-backdrop bands BG-04…08: on wide screens the content spans the whole band (Tweaks 5, 2026-11-26; §3 out since its backdrop went, Tweaks 5 follow-up) */
@container ctc (min-width:1300px){
.ctc-page :is(.ctc-s-framework,.ctc-s-learn,.ctc-s-pricing,.ctc-s-faq) .ctc-wrap{max-width:none;padding:0 clamp(44px,4cqi,72px)}
.ctc-page .ctc-fw,.ctc-page .ctc-steps,.ctc-page .ctc-prices{column-gap:clamp(14px,1.5cqi,24px)}
.ctc-page .ctc-faqs{column-gap:clamp(16px,2cqi,32px)}
.ctc-page .ctc-fw .ctc-card,.ctc-page .ctc-steps>.ctc-card{padding:28px clamp(16px,1.6cqi,26px)}
}
/* ---- phones */
.ctc-page .ctc-lowhide{display:block}
@media (max-width:767px){.ctc-page .ctc-bd,.ctc-page .ctc-lowhide,.ctc-page .ctc-hero__photo{display:none!important}}
@container ctc (max-width:767px){
.ctc-page{--x:0}
.ctc-page .ctc-section{--pad:36px;padding:36px 0}
.ctc-page .ctc-wrap,.ctc-page .ctc-hero__copy{padding-left:20px;padding-right:20px}
.ctc-page .ctc-hero__copy{padding-top:36px;padding-bottom:36px}
.ctc-page .ctc-head,.ctc-page .ctc-answer{padding-left:16px}
.ctc-page .ctc-cta .ctc-wrap{padding-top:40px;padding-bottom:40px}
.ctc-page .ctc-cta .ctc-btns{margin-left:16px}
.ctc-page .ctc-fcard{padding:22px 16px}
.ctc-page .ctc-aside{padding:26px 20px}
}
@container ctc (max-width:559px){
.ctc-page .ctc-btns .ctc-btn{width:100%}
.ctc-page .ctc-band .ctc-btns,.ctc-page .ctc-band .ctc-band__t{flex:1 1 100%}
.ctc-page .ctc-cta .ctc-btns{margin-left:0}
.ctc-page .ctc-card{padding:16px;gap:14px}
.ctc-page .ctc-review{padding:20px}
.ctc-page .ctc-review blockquote{font-size:17.5px!important}
.ctc-page .ctc-spec__i,.ctc-page .ctc-spec__note{padding:18px 16px;gap:14px}
.ctc-page .ctc-ic{width:54px;height:54px}
.ctc-page .ctc-areas .ctc-card{padding:16px 8px}
.ctc-page .ctc-day{padding:6px}
.ctc-page .ctc-row{grid-template-columns:104px minmax(0,1fr)}
.ctc-page .ctc-row time{padding-left:8px;font-size:13px}
.ctc-page .ctc-row>time+div{gap:10px;padding-left:10px}
.ctc-page .ctc-faq__a{padding-left:20px}
}
@media (prefers-reduced-motion:reduce){.ctc-page .ctc-hover,.ctc-page .ctc-btn{transition:none}.ctc-page .ctc-btn:hover{transform:none}}
"""

H = []
CSS = ks.base_css(X, D["VARS"], ROT, ("Figtree", "Figtree")) + CSS
BTN_E, BTN_H = F["hero"]["buttons"]["enquire"], F["hero"]["buttons"]["hub"]

# ---------------------------------------------------------------- 1 hero
h = F["hero"]
H.append(f'''<section id="ctc-hero" class="ctc-hero"><div class="ctc-hero__grid"><div class="ctc-hero__copy">
<p class="ctc-eyebrow">{h["label"]}</p><h1>{E(c["course"])} Training Course in {COUNTRY}</h1>
<p class="ctc-hero__sub">{E(c["hero"]["subtitle"])}</p><p class="ctc-hero__lead">{E(c["hero"]["description"])}</p>
<div class="ctc-btns">{btn("#ctc-enquire", BTN_E)}{btn(HUB, BTN_H, "out", False)}</div></div>
<div class="ctc-hero__photo">{photo("IMG-01", hero=True, pos="50% 8%")}</div></div>
<div class="ctc-factsbar"><div class="ctc-wrap ctc-facts">{"".join(f'<div class="ctc-fact {rot(i)}"><span>{I(n)}</span><div><b>{R(x["title"])}</b><span>{R(x["line"])}</span></div></div>' for i, (n, x) in enumerate(zip(["cal", "users", "target", "pin"], h["facts"])))}</div></div>
</section>''')

# ---------------------------------------------------------------- 2 glance
g = c["glance"]
gf = [("target", g["facts"]["focus"]), ("users", g["facts"]["designed_for"]), ("chart", g["facts"]["outcomes"])]
sec("glance", "ctc-mist", f'''{head(F["glance"]["label"], E(g["heading"]), E(g["intro"]), hand("A more", "capable India", "at work"))}<p class="ctc-answer">{E(g["answer"])}</p>
<div class="ctc-grid2 ctc-g3 ctc-g3x">{"".join(f'<div class="ctc-card ctc-gf ctc-hover {rot([2, 1, 0][i])}">{ic(n)}<div><small>{k}</small><b>{E(t)}</b></div></div>' for i, ((n, t), k) in enumerate(zip(gf, F["glance"]["fact_names"])))}</div>''')

# ---------------------------------------------------------------- 3 why
w = c["why"]
sec("why", "ctc-white", f'''<div class="ctc-split">{head("Why it matters in " + COUNTRY, E(w["heading"]), '</p><p class="ctc-intro">'.join(E(t) for t in w["intro"].split(chr(10))))}
<ol class="ctc-wl">{"".join(f'<li class="{rot(i)}"><span class="ctc-wl__n" aria-hidden="true">{i + 1:02d}</span><div><h3>{E(p["title"])}</h3><p>{E(p["line"])}</p></div><span class="ctc-wl__ic">{I(p["icon"])}</span></li>' for i, p in enumerate(w["points"]))}</ol></div>''')

# ---------------------------------------------------------------- 4 challenges → skills → outcomes
ch = c["challenges"]
def fcol(col, icon, title, items, icons_):
    return (f'<div class="ctc-fcol c-{col}"><h3>{ic(icon)}{title}</h3><ul>' + "".join(f"<li>{I(i)}{E(t)}</li>" for t, i in zip(items, icons_)) + "</ul></div>")
fa = f'<div class="ctc-farr" aria-hidden="true"><span>{I("arrow")}</span></div>'
sec("challenges", "ctc-cream", f'''{head("Real workplace realities", E(ch["heading"]), E(ch["intro"]))}
<div class="ctc-flow">{fcol("rs", "question", "Common challenges", ch["challenges"], ["users", "chat", "refresh", "bulb", "laptop"])}{fa}{fcol("tl", "layers", "Skills that bridge them", ch["skills"], ["brain", "chat", "users", "arrows", "laptop", "spark"])}{fa}{fcol("in", "target", "Business outcomes", ch["outcomes"], ["target", "chat", "users", "refresh", "chart"])}</div>''')

# ---------------------------------------------------------------- 5 outcomes
o = c["outcomes"]
sec("outcomes", "ctc-teal", f'''{head("Lasting outcomes", E(o["heading"]), E(o["intro"]), hand("Skills for", "a stronger tomorrow"))}
<div class="ctc-grid2 ctc-g3 ctc-g3x">{"".join(card(x["icon"], E(x["title"]), E(x["line"]), i) for i, x in enumerate(o["items"]))}</div>''')

# ---------------------------------------------------------------- 6 apply
a = c["apply"]
sec("apply", "ctc-white", f'''{head("Where skills show up", E(a["heading"]), E(a["intro"]))}
<div class="ctc-split ctc-split--l">{photo("IMG-02", pos="20% 25%")}<ul class="ctc-areas">{"".join(f'<li class="ctc-card ctc-hover {rot(i)}">{ic(x["icon"])}<b>{E(x["label"])}</b></li>' for i, x in enumerate(a["areas"]))}</ul></div>''')

# ---------------------------------------------------------------- 7 framework
fw = c["framework"]
sec("framework", "ctc-cream", f'''{head(E(fw["label"]), E(fw["heading"]), E(fw["intro"]))}
<ol class="ctc-fw">{"".join(f'<li class="{k}"><div class="ctc-card ctc-hover">{ic(n)}<div><h3>{E(b["name"])}</h3><p>{E(b["line"])}</p></div></div></li>' for b, n, k in zip(fw["blocks"], ["bulb", "chat", "users", "refresh", "laptop"], ["c-rs", "c-tl", "c-am", "c-in", "c-tl"]))}</ol>''', backdrop("BG-05", "fw"))

# ---------------------------------------------------------------- 8 curriculum
cu, cb = c["curriculum"], F["curriculum_band"]
MOD_ICONS = ["sprout", "brain", "chat", "users", "arrows", "laptop", "gear", "bulb", "shield", "target"]
assert len(cu["modules"]) == 10
MOD_COL = [ROT[i % 4] for i in range(10)]
sec("curriculum", "ctc-white", f'''{head("Course curriculum", E(cu["heading"]), E(cu["intro"]), hand("Skills for", "a stronger India"))}
<ol class="ctc-mods">{"".join(f'<li class="ctc-card ctc-module ctc-hover c-{MOD_COL[i]}" data-module="{E(m)}"><small>{i + 1}</small>{ic(MOD_ICONS[i])}<h3>{E(m)}</h3></li>' for i, m in enumerate(cu["modules"]))}</ol>
{band("cal", cb["heading"], cb["line"], btn("#ctc-agenda", cb["button"]), "tl")}''')

# ---------------------------------------------------------------- 9 scenarios
sc = c["scenarios"]
sec("scenarios", "ctc-mist", f'''{head("Real workplace scenarios", E(sc["heading"]), E(sc["intro"]))}
<div class="ctc-split ctc-split--r">{framed("IMG-03", "50% 12%")}<div class="ctc-grid2 ctc-g2">{"".join(f'<div class="ctc-card ctc-plain ctc-hover ctc-scen {rot(i)}"><span class="ctc-scen__c">{I("pin")}{E(x["city"])}</span><h3>{E(x["title"])}</h3><p>{E(x["line"])}</p><p class="ctc-scen__s">{I("tick")}{E(x["skill"])}</p></div>' for i, x in enumerate(sc["cards"]))}</div></div>''')

# ---------------------------------------------------------------- 10 choose
cho = F["choose"]
sec("choose", "ctc-navy", f'''{head("Why choose this course", R(cho["heading"]), R(cho["intro"][0]))}
<div class="ctc-grid2 ctc-g3 ctc-g3x">{"".join(card(i, R(x["title"]), R(x["line"]), k) for k, (x, i) in enumerate(zip(cho["reasons"], ["pin", "gear", "chart", "star", "users", "handshake"])))}</div>''',
    photo("IMG-04", "ctc-choose__bg", pos="50% 40%"))

# ---------------------------------------------------------------- 11 audience
au = F["audience"]
sec("audience", "ctc-cream", f'''{head("Who should attend", au["heading"], R(au["intro"]), hand("People at every level", "power progress"))}
<div class="ctc-aud"><div class="ctc-box c-tl"><h3>{ic("tick")}Ideal for</h3><ul>{"".join(f"<li>{I(n)}{E(t)}</li>" for t, n in zip(au["ideal_for"], ["network", "person", "star", "cap", "users"]))}</ul></div>
<div class="ctc-box c-rs"><h3>{ic("target")}{au["consider_label"]}</h3><ul>{"".join(f"<li>{I(n)}{E(t)}</li>" for t, n in zip(c["audience"]["goals"], ["chat", "users", "arrows", "laptop", "layers"]))}</ul></div>
{framed("IMG-05", "50% 8%")}</div>
{band("question", au["band"]["heading"], au["band"]["line"], btn("#ctc-enquire", au["band"]["help"]) + btn(HUB, au["band"]["hub"], "out", False))}''')

# ---------------------------------------------------------------- 12 prereq
pr = F["prereq"]
sec("prereq", "ctc-white", f'''{head("Prerequisites and experience level", pr["heading"], pr["intro"])}
<div class="ctc-spec"><dl class="ctc-spec__row">{"".join(f'<div class="ctc-spec__i {rot(i)}">{ic(n)}<div><dt>{x["title"]}</dt><dd><b>{v}</b><span>{l}</span></dd></div></div>' for i, (x, n, (v, l)) in enumerate(zip(pr["points"], ["clipboard", "cap", "users"], PRE_BIG)))}</dl>
<div class="ctc-spec__note">{ic("gear")}<div><h3>{PREREQ_NOTE[0]}</h3><p>{PREREQ_NOTE[1]}</p></div></div></div>''')

# ---------------------------------------------------------------- 13 assess
s_ = F["assess"]
sec("assess", "ctc-mist", f'''{head("Assessment and learning diagnostic", s_["heading"], s_["intro"])}
<div class="ctc-split ctc-split--l">{photo("IMG-06", pos="10% 30%")}<ol class="ctc-grid2 ctc-g2">{"".join(f'<li class="ctc-card ctc-plain ctc-stp ctc-hover {rot(i)}">{ic(n)}<div><small>{i + 1:02d}</small><h3>{x["title"]}</h3><p>{x["line"]}</p></div></li>' for i, (x, n) in enumerate(zip(s_["steps"], ["clipboard", "search", "sliders", "chart"])))}</ol></div>''')

# ---------------------------------------------------------------- 14 local
sec("local", "ctc-white", f'''{head("Adapting the programme for India", LOCAL["heading"], LOCAL["intro"])}
<div class="ctc-split ctc-split--r">{photo("IMG-07", pos="75% 30%")}<div class="ctc-grid2 ctc-g2">{"".join(card(n, t, l, i, "ctc-stp") for i, (n, t, l) in enumerate(LOCAL["points"]))}</div></div>''')

# ---------------------------------------------------------------- 15 custom
cs = F["custom"]
sec("custom", "ctc-rasp", f'''{head("Course customisation", cs["heading"], cs["intro"], hand("Your context.", "Our expertise."))}
<div class="ctc-grid2 ctc-g3 ctc-g3x">{"".join(card(n, x["title"], x["line"], i) for i, (x, n) in enumerate(zip(cs["options"], ["target", "building", "users", "monitor", "layers", "headset"])))}</div>
{band("sliders", cs["banner"]["heading"], "Design training around your people, priorities and workplace.", btn(CUSTOM, cs["banner"]["button"]))}''')

# ---------------------------------------------------------------- 16 formats
fm = F["formats"]
sec("formats", "ctc-white", f'''{head("Choose your training format", fm["heading"], fm["intro"])}
<div class="ctc-split ctc-split--l">{photo("IMG-08", pos="50% 14%")}<div class="ctc-grid2 ctc-g2">{"".join(f'<div class="ctc-card ctc-fmt ctc-hover {rot(i)}">{ic(n)}<div><h3>{x["title"]}</h3><p>{R(x["line"])}</p></div></div>' for i, (x, n) in enumerate(zip(fm["formats"], ["building", "laptop", "cal", "users"])))}</div></div>''')

# ---------------------------------------------------------------- 17 learn, 27 process: step cards
def steps(items, icons_, num):
    return "".join(f'<li class="ctc-step {rot(i)}"><div class="ctc-card ctc-hover">{ic(icons_[i])}<div>' + (f"<small>{i + 1:02d}</small>" if num else "") + f'<h3>{x["title"]}</h3><p>{R(x["line"])}</p></div></div>'
                   + (f'<span class="ctc-sarr" aria-hidden="true">{I("arrow")}</span>' if i < len(items) - 1 else "") + "</li>" for i, x in enumerate(items))
le = F["learn"]
sec("learn", "ctc-cream", f'''{head("How participants learn", le["heading"], le["intro"])}
<ol class="ctc-steps">{steps(le["steps"], ["play", "users", "gear", "search", "sprout"], False)}</ol>
{band("users", LEARN_BAND[0], LEARN_BAND[1], btn(CUSTOM, cs["banner"]["button"]), "tl")}''', backdrop("BG-06", "learn"))

# ---------------------------------------------------------------- 18 agenda
ag = F["agenda"]
def mins(t): return int(t[:2]) * 60 + int(t[3:])
def rows(d):
    out = []
    for x in d["sessions"]:
        m = x.get("module")
        n, k = (MOD_ICONS[m - 1], MOD_COL[m - 1]) if m else (("users", "in") if x["start"] == "09:00" else ("doc", "in"))
        g_ = {"rs": "rose"}.get(k, k)
        out.append((mins(x["start"]), f'<div class="ctc-row" style="--g:var(--{g_})" data-session="{E(x["name"])}"><time>{x["start"]} – {x["end"]}</time><div>{I(n)}<div>' + (f"<small>Module {m}</small>" if m else "") + f'<b>{E(x["name"])}</b></div></div></div>'))
    for b in ag["breaks"]:
        out.append((mins(b["start"]), f'<div class="ctc-row ctc-row--brk" data-break="{b["name"]}"><time>{b["start"]} – {b["end"]}</time><div>{I("fork" if "Lunch" in b["name"] else "cup")}<b>{b["name"]}</b></div></div>'))
    return "".join(r for _, r in sorted(out))
def day(n, d, col):
    return (f'<div class="ctc-day c-{col}"><div class="ctc-day__b">{ic("cal")}<div><h3>Day {n}</h3><p>{E(d["title"])}</p></div></div>'
            f'<div class="ctc-row ctc-row--h"><div>Time</div><div>Session</div></div>{rows(d)}</div>')
assert [x["name"] for d in ("day1", "day2") for x in c["agenda"][d]["sessions"] if "module" in x] == cu["modules"]
sec("agenda", "ctc-white", f'''{head("Two-day course agenda", ag["heading"], R(ag["intro"]), hand("Two days. Real skills.", "Lasting impact."))}
<div class="ctc-days">{day(1, c["agenda"]["day1"], "tl")}{day(2, c["agenda"]["day2"], "rs")}</div>
<div class="ctc-strip c-in">{ic("pin")}<div><h3>Group size and venue</h3><p>{R(ag["group_and_venue"])}</p></div></div>''')

# ---------------------------------------------------------------- 19 resources
re_ = F["resources"]
sec("resources", "ctc-cream", f'''{head("Participant resources", re_["heading"], re_["intro"])}
<div class="ctc-split ctc-split--r">{photo("IMG-09", pos="50% 8%")}<div class="ctc-grid2 ctc-g2 ctc-g5">{"".join(card(n, x["title"], x["line"], i) for i, (x, n) in enumerate(zip(re_["items"], ["book", "clipboard", "laptop", "doc", "cert"])))}</div></div>''')

# ---------------------------------------------------------------- 20 pricing
p = F["pricing"]
units = ["per session", "per participant", "per participant", "per participant"]
sec("pricing", "ctc-white", f'''{head("Pricing and investment", p["heading"], p["intro"])}
<div class="ctc-prices">{"".join(f'<div class="ctc-price ctc-hover c-{k}"><div class="ctc-price__h">{ic(n_)}<h3>{n}</h3></div><div class="ctc-price__b"><b>SGD {v}</b><span>{u}</span><p>{l}</p></div></div>' for n, l, v, u, n_, k in zip(p["formats"], p["lines"], PRICES, units, ["cup", "users", "chart", "cal"], ["rs", "tl", "in", "am"]))}</div>
{band("percent", "Team discounts", p["discounts"], btn("#ctc-enquire", "Request a quote"))}''', backdrop("BG-07", "price"))

# ---------------------------------------------------------------- 21 evidence
sec("evidence", "ctc-indigo", f'''{head("Our track record", EVIDENCE["heading"], EVIDENCE["intro"], hand("Skilled people,", "stronger India"))}
<div class="ctc-split ctc-split--l">{photo("IMG-10", pos="50% 30%")}<div class="ctc-grid2 ctc-g2">{"".join(card(n, x["title"], x["line"], i, "ctc-plain ctc-stp") for i, (x, n) in enumerate(zip(F["evidence"]["points"], ["star", "gear", "chart", "handshake"])))}</div></div>''')

# ---------------------------------------------------------------- 22 reviews (real, word for word)
def review(r, k):
    f = r.get("logo")      # a review without a logo file shows a neutral icon, marked data-placeholder
    logo = f'<img src="{UP}{f}" alt="{E(r["company"])} logo" loading="lazy" decoding="async">' if f else f'<span class="ctc-nolog" data-placeholder="logo: {E(r["company"])}">{I("building")}</span>'
    return (f'<figure class="ctc-review ctc-hover c-{k}"><span class="ctc-review__q">{I("quote")}</span><blockquote>“{E(r["quote"])}”</blockquote>'
            f'<figcaption><span class="ctc-review__l">{logo}</span><cite><b>{E(r["company"])}</b></cite></figcaption></figure>')
REVS = c["reviews"]["items"]
sec("reviews", "ctc-cream", f'''{head("In their own words", "What participants tell us", "Feedback from organisations that have trained with Knowles, word for word. Read more on our " + kb.ext(REVIEWS, "reviews page") + ".")}
<div class="ctc-revs">{"".join(review(r, k) for r, k in zip(REVS, ["rs", "tl", "in"]))}</div>''')

# ---------------------------------------------------------------- 23 faq (3 course + 7 fixed)
fq = [(x["q"], x["a"]) for x in c["faq"]["course_answers"]] + [(R(x["q"]), R(x["a"])) for x in F["faq_fixed"]]
def faq(n, q, an):
    return (f'<details class="ctc-faq {rot(n - 1)}" name="ctc-faq"><summary><b>{n}</b><span>{E(q)}</span>{I("plus")}</summary><div class="ctc-faq__a"><p>{E(an)}</p></div></details>')
sec("faq", "ctc-mist", f'''{head("Questions and answers", E(c["faq"]["heading"]), E(c["faq"]["intro"]))}
<div class="ctc-faqs"><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5))}</div><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5, 10))}</div></div>''', backdrop("BG-08", "faq"))

# ---------------------------------------------------------------- 24 top 6 categories
co = F["courses"]
def course(i, name, u):
    icon, line = TOP6_LOOK[name]
    return (f'<a class="ctc-course ctc-hover {rot(i)}" href="{SITE}{u}" target="_blank" rel="noopener"><span class="ctc-course__h">{ic(icon)}<small>Training courses</small><i aria-hidden="true">{I(icon)}</i></span>'
            f'<span class="ctc-course__b"><h3>{name}</h3><p>{line}</p><span class="ctc-course__go">Explore courses {I("arrow")}</span></span></a>')
sec("courses", "ctc-white", f'''{head("Top 6 corporate training courses", co["heading"], R(co["intro"]), hand("More skills, stronger", "organisations"))}
<div class="ctc-cgrid">{"".join(course(i, n.strip(), u) for i, (n, u) in enumerate(TOP6))}</div>
{band("book", "Looking for something else?", f"Browse every corporate training course we deliver in {COUNTRY}.", btn(HUB, co["button"]))}''')

# ---------------------------------------------------------------- 25 locations (real borders, true positions)
K = 21.0
xy, _cx = kb.projection(68.0, 37.2, K, 22.5)
def dp(pts, tol):                       # Douglas-Peucker
    if len(pts) < 3: return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1) or 1
    k, d = max(((i, abs((y2 - y1) * p[0] - (x2 - x1) * p[1] + x2 * y1 - y2 * x1) / L) for i, p in enumerate(pts[1:-1], 1)), key=lambda q: q[1])
    return pts[:1] + pts[-1:] if d <= tol else dp(pts[:k + 1], tol)[:-1] + dp(pts[k:], tol)
def path(rings, tol):
    out = []
    for r in rings:
        pts = [xy(*q) for q in r]
        if len(pts) > 4:
            h_ = max(range(len(pts)), key=lambda i: math.hypot(pts[i][0] - pts[0][0], pts[i][1] - pts[0][1]))
            pts = dp(pts[:h_ + 1], tol)[:-1] + dp(pts[h_:], tol)
        pts = [(round(x), round(y)) for x, y in pts]
        if len({*pts}) < 4: continue
        (px, py), s = pts[0], f"M{pts[0][0]} {pts[0][1]}l"
        for x, y in pts[1:]:
            if (x, y) == (px, py): continue
            s += f"{x - px} {y - py} "; px, py = x, y
        out.append(s.strip().replace(" -", "-") + "z")
    return "".join(out)
COLOR = {"rs": "rose", "tl": "tl", "in": "in", "am": "am", "sl": "sl"}
pins = []
for _, col, _, names in REGIONS:
    for name in names:
        x, y = xy(*MAP["places"][name])
        dx, dy, anc = LABEL.get(name, (11, -6, "s"))
        far = abs(dx) > 20
        lab = (f'<path class="ctc-ld" d="M{x:.0f} {y - 6:.0f}L{x + dx * .84:.0f} {y + dy - 4:.0f}" stroke="#5B6374" stroke-width="1" fill="none"/>' if far else "")
        mark = (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.600" fill="var(--{COLOR[col]})" stroke="#fff" stroke-width="1"/>' if far else
                f'<path d="M{x:.0f} {y:.0f}c-5-7-8-11-8-16a8 8 0 0 1 16 0c0 5-3 9-8 16z" fill="var(--{COLOR[col]})" stroke="#fff" stroke-width="1.2"/><circle cx="{x:.0f}" cy="{y - 16:.0f}" r="3" fill="#fff"/>')
        pins.append(f'<g class="ctc-pin{"" if name in BIG else " is-minor"}" data-city="{name}">{lab.replace(f"{y - 6:.0f}L", f"{y:.0f}L")}{mark}'
                    f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" text-anchor="{"start" if anc == "s" else "end"}">{name}</text></g>')
svg = (f'<svg viewBox="-34 -6 640 660" role="img" aria-label="Map of {COUNTRY} showing {", ".join(CITIES)}">'
       f'<path d="{path(MAP["country"], .6)}" fill="#EBDFCB" stroke="#B49E7C" stroke-width="1.2" stroke-linejoin="round"/>'
       f'<path d="{path([r for m in MAP["municipalities"] for r in m["rings"] if len(r) > 10], 1.6)}" fill="none" stroke="#fff" stroke-width=".9" stroke-linejoin="round"/>' + "".join(pins) + "</svg>")
sec("locations", "ctc-cream", f'''{head("Nationwide delivery", LOCATIONS["heading"], LOCATIONS["intro"])}
<div class="ctc-split"><div class="ctc-map">{svg}</div>
<div class="ctc-grid2 ctc-g2 ctc-regs">{"".join(f'<div class="ctc-card ctc-hover ctc-reg c-{k}">{I(n)}<div><h3>{t}</h3><p>{", ".join(SHOW.get(x, x) for x in l)}</p></div></div>' for t, k, n, l in REGIONS)}</div></div>''')

# ---------------------------------------------------------------- 26 cta
ct = c["cta"]
tr = [("users", "Develop your people", E(ct["point_course"])), ("chart", F["cta"]["points_fixed"]["2"], F["cta"]["point2_line"]),
      ("flag", "A stronger India", "Capable people help organisations across India move forward.")]
H.append(f'''<section id="ctc-cta" class="ctc-cta"><div class="ctc-cta__main">{backdrop("BG-01", "cta")}{photo("IMG-11", "ctc-cta__bg", pos="50% 18%")}<div class="ctc-wrap"><div class="ctc-cta__copy"><div class="ctc-head"><p class="ctc-eyebrow">Take the next step</p><h2 class="ctc-h2">{E(ct["heading"]).replace("future-ready", '<span class="ctc-nb">future-ready</span>')}</h2><p class="ctc-intro">{E(ct["intro"])}</p></div>
<div class="ctc-btns">{btn("#ctc-enquire", BTN_E, "inv")}{btn(HUB, BTN_H, "ghost", False)}</div></div></div></div>
<div class="ctc-pts"><div class="ctc-wrap">{"".join(f'<div class="ctc-pt">{I(i)}<div><b>{t}</b><span>{l}</span></div></div>' for i, t, l in tr)}</div></div></section>''')

# ---------------------------------------------------------------- 27 process
po = F["process"]
sec("process", "ctc-white", f'''{head("From enquiry to delivery", po["heading"], po["intro"], hand("Partners in", "people progress"))}
<ol class="ctc-steps">{steps(po["steps"], ["chat", "search", "doc", "board", "chart"], True)}</ol>''')

# ---------------------------------------------------------------- 28 enquire
en = F["enquire"]
en_intro = R(en["intro"]).split(" It's quick")[0]      # section map §28: "no obligation" is not a published promise on this site
pts = [("bolt", "Fast response", "We reply within 1 working day.", "rs"), ("target", "Tailored to your team", "We recommend the best approach for your goals.", "in"),
       ("pin", "Anywhere in India", "Training delivered across India, onsite or online.", "am")]
sec("enquire", "ctc-cream", f'''{head("Get in touch", en["heading"], en_intro)}
<div class="ctc-enq"><div class="ctc-fcard"><p class="ctc-eyebrow">Enquiry form</p><h3>Tell us your training requirements.</h3><p>We reply within one working day.</p>
<div class="ctc-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ctc-priv">We use your details only to respond to this enquiry. See our {kb.ext(SITE + "/privacy-policy/", "privacy policy")}.</p></div>
<div class="ctc-aside">{backdrop("BG-03", "aside")}<div><h3>Tell us what your team needs</h3><p>Share your team's goals, size and preferred dates, and our training team will come back with a recommendation.</p></div>
<ul>{"".join(f'<li class="c-{k}">{ic(i)}<div><h4>{ttl}</h4><p>{l}</p></div></li>' for i, ttl, l, k in pts)}</ul>
<div class="ctc-ways"><a class="c-rs" href="mailto:contact@knowlesti.sg">{ic("mail")}<span><small>Email us</small><b>contact@knowlesti.sg</b></span></a><a class="c-tl" href="tel:{PHONE.replace(" ", "")}">{ic("phone")}<span><small>Call us</small><b>{PHONE}</b></span></a></div></div></div>''', backdrop("BG-02", "enq"))

# ---------------------------------------------------------------- footer (shared/rules/footer.md; category links = the six in DOMAIN.md, most category pages are blank)
quick = [("Home", SITE + "/"), ("Corporate Training Courses", HUB), ("Lunch Talks", TALKS), ("Customised Training", CUSTOM),
         ("About Us", SITE + "/about-us/"), ("Contact Us", CONTACT)]
def flink(u, t): return f'<a href="{u}">{t}</a>' if u.startswith("#") else kb.ext(u, t)
H.append(f'''<footer id="ctc-footer" class="ctc-footer"><div class="ctc-wrap"><div class="ctc-fgrid">
<div class="ctc-fgcol"><a class="ctc-flogo" href="{SITE}/" target="_blank" rel="noopener" aria-label="Knowles Training Institute {COUNTRY} home (opens in a new tab)"><img src="{UP}2021/02/Knowles-Training-Institute-India-logo.png" alt="" width="200" height="200" loading="lazy" decoding="async"><span><b>KNOWLES</b><span>Training Institute {COUNTRY}</span></span></a>
<p>Empowering organisations in {COUNTRY} with world-class corporate training solutions that build skills, drive performance and support business growth.</p>
<h3>Follow Us</h3><div class="ctc-social"><a href="https://www.linkedin.com/company/knowles-training-institute/mycompany/" target="_blank" rel="noopener" aria-label="Knowles Training Institute on LinkedIn (opens in a new tab)">{I("linkedin")}</a><a href="https://www.facebook.com/KnowlesTrainingInstitute" target="_blank" rel="noopener" aria-label="Knowles Training Institute on Facebook (opens in a new tab)">{I("facebook")}</a></div></div>
<div class="ctc-fgcol"><h3>Quick Links</h3><ul>{"".join(f"<li>{flink(u, t)}</li>" for t, u in quick)}</ul></div>
<div class="ctc-fgcol"><h3>Course Categories</h3><ul>{"".join(f"<li>{kb.ext(SITE + u, FOOT_NAMES.get(t.strip(), t.strip()))}</li>" for t, u in TOP6)}</ul>{kb.ext(HUB, "View All Categories " + I("arrow"), "ctc-more")}</div>
<div class="ctc-fgcol"><h3>Contact Us</h3><ul><li>{I("mail")}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li><li>{I("globe")}{kb.ext(SITE + "/", "india.knowlesti.com")}</li>
<li>{I("pin")}<span>Training delivered across {COUNTRY}, onsite or online</span></li><li>{I("clock")}<span>We reply in less than 1 working day</span></li></ul>{kb.ext(CONTACT, "Send an Enquiry " + I("arrow"), "ctc-more")}</div>
</div></div><div class="ctc-fbar">© {YEAR} Knowles Training Institute {COUNTRY}. All rights reserved.</div></footer>''')

_at = [i for i, x in enumerate(H) if "ctc-hand" in x]   # user, 2026-11-25: 2 or 3 sections without a handwritten line between two that have one
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"handwritten lines in sections {[i + 1 for i in _at]}"
H = [re.sub(r">[^<]*", lambda m: m.group(0).replace("'", "’"), x) for x in H]   # typographic apostrophes in text only
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@300..800&family=Kalam:wght@400&display=swap" rel="stylesheet">\n')
n = ks.write_page(OUT, X, re.sub(r"\n+", "\n", CSS), H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
