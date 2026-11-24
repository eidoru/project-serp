#!/usr/bin/env python3
"""Course page builder for newzealand.knowlesti.com (Corporate Training Courses, page 85460).

Usage:  python3 -I countries/New-Zealand/corporate-training/build-page.py [out.html]
        (default out: page-copy.html in this folder)

Words: fixed = products/corporate-training/fixed-content.json · per country = DOMAIN.md + the constants below ·
per course = the *Course facts* JSON block of section-map.md. Map: countries/New-Zealand/map/new-zealand-map.json.
Look, icons and wording gaps: draft page 86989 (user, 2026-11-24), brought up to the 28-section checklist; DESIGN.md
holds the palette (VARS, ROT). Base CSS, theme fixes and script: shared/tools/kti_starter.py. Spelling: UK.
Markup contract: shared/tools/kti-browser.js → kti.check. Written 2026-11-24 (Stage 2)."""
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
MAP = json.load(open(os.path.join(HERE, "..", "map", "new-zealand-map.json"), encoding="utf-8"))

# ---------------------------------------------------------------- per country (DOMAIN.md)
COUNTRY = "New Zealand"
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
CUSTOM = S.url("customized page")
TALKS = S.url("lunch talks hub")
REVIEWS = S.url("reviews (real")
CONTACT = S.url("contact · about")
FORM_ID = S.number("course form id")
PHONE = re.search(r"\+65 [\d ]+\d", S.field("contact details")).group(0)
YEAR = "2026&ndash;2027"   # shared/rules/footer.md (user, 2026-11-24)
PRICES = re.findall(r"SGD (\d+\.\d\d)", S.field("prices", "product"))   # Lunch Talk · Half Day · Full Day · 2 Day
assert len(PRICES) == 4, PRICES
TOP6 = re.findall(r"([A-Z][A-Za-z ]+?) `(/[\w-]+/)`", S.field("top 6", "product"))
assert len(TOP6) == 6, TOP6
_f = re.search(r"### Footer course links(.*?)(?=^## |^### |\Z)", S.parts["Country part"], re.S | re.M).group(1)
FOOT = re.findall(r"([A-Z][A-Za-z ]+?)\s`(/[\w-]+/)`", re.sub(r"\s+", " ", _f))[:8]
assert len(FOOT) == 8, FOOT
# map data name → name on the page, pin colour = its region, label side (section map, Q6: 14 pins, Gisborne off)
PLACES = [("Whangarei", "Whangārei", "g", "r"), ("Auckland", "Auckland", "g", "r"), ("Hamilton", "Hamilton", "bl", "l"),
          ("Tauranga", "Tauranga", "bl", "r"), ("Rotorua", "Rotorua", "bl", "r"), ("New Plymouth", "New Plymouth", "go", "l"),
          ("Napier", "Napier-Hastings", "go", "r"), ("Palmerston North", "Palmerston North", "go", "r"),
          ("Wellington", "Wellington", "go", "r"), ("Nelson", "Nelson", "tl", "l"), ("Christchurch", "Christchurch", "tl", "r"),
          ("Queenstown", "Queenstown", "pu", "r"), ("Dunedin", "Dunedin", "pu", "r"), ("Invercargill", "Invercargill", "pu", "r")]
CITIES = [p[1] for p in PLACES]
REGIONS = [("tower", "g", "Auckland &amp; Upper North Island", ["Auckland", "Whangārei", "Northland region"]),
           ("waves", "bl", "Waikato &amp; Bay of Plenty", ["Hamilton", "Tauranga", "Rotorua", "Bay of Plenty region"]),
           ("building", "go", "Central &amp; Lower North Island", ["Wellington", "Palmerston North", "Napier-Hastings", "New Plymouth", "Manawatū-Whanganui region"]),
           ("range", "tl", "Upper &amp; Central South Island", ["Christchurch", "Nelson", "Marlborough region", "West Coast region"]),
           ("range2", "pu", "Otago &amp; Southland", ["Queenstown", "Dunedin", "Invercargill", "Otago region", "Southland region"])]
LOCAL = {"heading": "Local relevance. Global best practice.",
         "intro": "The course keeps its structure and speaks to the way people work in New Zealand.",
         "points": [("building", "New Zealand business context", "Examples drawn from food and primary industries, technology, construction and infrastructure, tourism and hospitality, and health care."),
                    ("users", "Cultural alignment", "Discussion and examples that fit diverse New Zealand teams and an open, collaborative way of working."),
                    ("doc", "Local case studies", "Situations set in New Zealand workplaces, adapted to your organisation where useful."),
                    ("flag", "Supporting national priorities", "Skills that sit alongside Going for Growth, the Government's economic growth plan, and its Developing Talent pillar.")]}
LOCATIONS = {"heading": "Training across New Zealand",
             "intro": "We deliver training at your premises, at arranged venues, or live online across New Zealand. Wherever you are, we'll help your people build the skills for a brighter tomorrow."}
BUTTONS = {"enquire": "Start Your Enquiry", "hub": "Browse Corporate Courses"}   # as the Customised pages (user, 2026-11-24); hero and CTA
EVIDENCE = {"heading": "Experience your organisation can build on",      # section map, Q3
            "intro": "What stands behind the course when you bring it to your people in New Zealand."}
# course-card photos CARD-01…06 (image-prompts.md), in card order
TOP6_PHOTO = {"Leadership": ("2026/11/course-new-zealand-card-leadership.webp", 87059, 600, 600, "A senior manager listening with a confident smile"),
              "Corporate Communication": ("2026/11/course-new-zealand-card-communication.webp", 87056, 600, 600, "A professional explaining an idea with an open hand gesture"),
              "Customer Service": ("2026/11/course-new-zealand-card-customer-service.webp", 87057, 600, 600, "A customer service professional with a headset smiling during a call"),
              "Sales": ("2026/11/course-new-zealand-card-sales.webp", 87061, 600, 600, "A sales professional greeting a client with a friendly smile"),
              "Personal Development": ("2026/11/course-new-zealand-card-personal-development.webp", 87060, 600, 600, "A young professional looking up from a notebook in thought"),
              "Interpersonal Skills": ("2026/11/course-new-zealand-card-interpersonal.webp", 87058, 600, 600, "A professional laughing warmly during a conversation")}
TOP6_LOOK = {"Leadership": ("manager", "Inspire people and drive change."), "Corporate Communication": ("chat", "Connect, influence and be heard."),
             "Customer Service": ("star", "Serve better and build loyalty."), "Sales": ("handshake", "Build trust and win business."),
             "Personal Development": ("sprout", "Grow confidence and everyday effectiveness."),
             "Interpersonal Skills": ("users", "Build stronger relationships at work.")}

# photos: slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in until Stage 6 (section map → Images)
PHOTOS = {"IMG-01": ("2026/11/knowles-21st-century-skills-training-new-zealand-hero.webp", 87041, 2560, 1270, "Facilitator presenting to a small team in an Auckland office overlooking the Sky Tower and harbour"),
          "IMG-02": ("2026/11/course-new-zealand-apply.webp", 87053, 1600, 1200, "A team leader in Wellington guiding a discussion with three colleagues at a meeting table"),
          "IMG-03": ("2026/11/knowles-21st-century-skills-learning-by-doing-stand-in.webp", 87004, 753, 831, "Trainer talking with a small team beside a whiteboard reading Real people, Real skills, Real impact"),
          "IMG-04": ("2026/11/course-new-zealand-choose.webp", 87062, 2400, 600, "Aoraki / Mount Cook above the still water of Lake Pukaki at dusk"),
          "IMG-05": ("2026/11/course-new-zealand-audience.webp", 87055, 1600, 1200, "A team leader in an Auckland office talking with colleagues at different career stages"),
          "IMG-06": ("2026/11/course-new-zealand-assess.webp", 87054, 1400, 1400, "A facilitator in Christchurch reviewing progress with two members of a small team"),
          "IMG-07": ("2026/11/course-new-zealand-local.webp", 87065, 1400, 1400, "New Zealand professionals in conversation on a riverside terrace in central Christchurch"),
          "IMG-08": ("2026/11/course-new-zealand-formats.webp", 87064, 1400, 1400, "A facilitator delivering an in-house training session to a team at a client's office in Auckland"),
          "IMG-09": ("2026/11/course-new-zealand-resources.webp", 87066, 1500, 1200, "A participant using a course workbook to plan how to apply new skills at work"),
          "IMG-10": ("2026/11/course-new-zealand-evidence.webp", 87063, 1500, 1200, "The red Wellington Cable Car above the city and harbour"),
          "IMG-11": ("2026/11/knowles-21st-century-skills-get-started-stand-in.webp", 87036, 968, 730, "Trainer talking with colleagues at a meeting table in an office overlooking Auckland")}

# ---------------------------------------------------------------- helpers
E = ks.esc
ROT = D["ROT"]
def R(s):
    return (s.replace("[Country]", COUNTRY).replace("[Course]", c["course"])
             .replace("[Cities]", ", ".join(CITIES[:-1]) + " and " + CITIES[-1]))
def rot(i): return "c-" + ROT[i % len(ROT)]
def lines(cls, words, sw=True):
    return f'<p class="{cls}" aria-hidden="true">' + " ".join(f"<span>{w}</span>" for w in words) + (I("swoosh") if sw else "") + "</p>"
def hand(words, style): return lines('ctc-hand" style="' + style, words)
def head(label, h2, intro=None, note=None):
    s = f'<p class="ctc-eyebrow">{label}</p><h2 class="ctc-h2">{h2}</h2>' + (f'<p class="ctc-intro">{intro}</p>' if intro else "")
    return f'<div class="ctc-top"><div class="ctc-head">{s}</div>' + (f'<p class="ctc-note">{note}</p>' if note else "") + "</div>"
def ic(name): return f'<span class="ctc-ic">{I(name)}</span>'
def card(icon, title, line, i, cls=""):
    return f'<div class="ctc-card ctc-hover {rot(i)} {cls}">{ic(icon)}<div><h3>{title}</h3><p>{line}</p></div></div>'
def btn(href, text, kind=""):
    cls = "ctc-btn" + (f" ctc-btn--{kind}" if kind else "")
    if href.startswith("#"): return f'<a class="{cls}" href="{href}">{text} {I("arrow")}</a>'
    return kb.ext(href, f'{text} {I("arrow")}', cls)
def band(icon, h, line, buttons):
    return (f'<div class="ctc-band">{ic(icon)}<div class="ctc-band__t"><h3>{h}</h3><p>{line}</p></div><div class="ctc-btns">{buttons}</div></div>')
def photo(slot, cls="", hero=False, pos="center"):
    s = ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)
    return s.replace(f'class="{X}-img {X}-lowhide"', f'class="{X}-img {X}-lowhide {cls}"') if cls else s
def steps(items, icons_):
    """One step list, two shapes (CSS): a vertical stepper, and from 900px (ctc-flowc--5) a ribbon of interlocking arrows."""
    return "".join(f'<li class="ctc-fs {rot(i)}"><span class="ctc-fs__i">{I(icons_[i])}<b>{i + 1:02d}</b></span>'
                   f'<div class="ctc-card ctc-fs__b"><h3>{x["title"]}</h3><p>{R(x["line"])}</p></div></li>' for i, x in enumerate(items))
def sec(sid, cls, body, after=""):
    H.append(f'<section id="{X}-{sid}" class="{X}-section {X}-s-{sid} {cls}"><div class="{X}-wrap">\n{body}\n</div>{after}</section>')

# a simple fern leaf of our own (section map, Q4): a curved stem with paired leaflets, used twice at most
def fern():
    d = []
    n = 9
    for k in range(n):
        t = k / (n - 1)
        x, y = 10 + 34 * t + 8 * t * t, 54 - 46 * t
        a = math.atan2(-46, 34 + 16 * t)
        L = 15 * (1 - t) ** .8 + 4
        for sgn in (-1, 1):
            b = a + sgn * .95
            d.append(f"M{x:.0f} {y:.0f}q{L * .55 * math.cos(b):.0f} {L * .55 * math.sin(b) - 1:.0f} {L * math.cos(b - sgn * .25):.0f} {L * math.sin(b - sgn * .25):.0f}")
    return ('<svg viewBox="0 0 60 60" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">'
            f'<path d="M6 59C18 44 36 30 53 7"/><path d="{"".join(d)}"/></svg>')

# ---------------------------------------------------------------- icons (from draft 86989)
LINE = {
    'cal': '<rect x="3.5" y="5" width="17" height="16" rx="2"/><path d="M8 3v4M16 3v4M3.5 10h17"/><path d="M8 14h.01M12 14h.01M16 14h.01M8 17.5h.01M12 17.5h.01" stroke-width="2.4"/>',
    'laptop': '<rect x="4.5" y="5" width="15" height="10.5" rx="1.4"/><path d="M2 19h20"/>',
    'arrow': '<path d="M4 12h15M13 6l6 6-6 6"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5.2l3.4 2"/>',
    'monitor': '<rect x="3" y="4" width="18" height="12.5" rx="1.5"/><path d="M12 16.5V20M8 20h8"/>',
    'doc': '<path d="M7 3h7.5L19 7.5V21H7z" transform="translate(-1 0)"/><path d="M13.5 3v5H18M9 12.5h6M9 16h6"/>',
    'bulb': '<path d="M9.2 18h5.6M10.2 21h3.6M12 3a6.2 6.2 0 0 0-4 11c.8.7 1.2 1.5 1.2 2.2v.3h5.6v-.3c0-.7.4-1.5 1.2-2.2A6.2 6.2 0 0 0 12 3z"/>',
    'chat': '<path d="M12 4c-5 0-9 3.2-9 7.2 0 2 1 3.8 2.7 5.1L5 20l4-1.8c1 .3 2 .4 3 .4 5 0 9-3.2 9-7.2S17 4 12 4z"/>',
    'arrows': '<path d="M12 21V4M8 8l4-4 4 4M3 14h6M5.5 11.5 3 14l2.5 2.5M21 14h-6M18.5 11.5 21 14l-2.5 2.5"/>',
    'chip': '<rect x="7" y="7" width="10" height="10" rx="1"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>',
    'scales': '<path d="M12 3.5V20.5M7.5 20.5h9M5 7h14M5 7l-3 6.8a3.2 3.2 0 0 0 6 0zM19 7l-3 6.8a3.2 3.2 0 0 0 6 0z"/>',
    'tick': '<path d="m5 12.5 4.5 4.5L19 7.5" stroke-width="2.6"/>',
    'sprout': '<path d="M12 21v-9M12 12c0-4.2 3-6.8 8-6.8 0 4.8-3.2 6.8-8 6.8zM12 15.5c0-3-2.5-5.1-7-5.1 0 3.7 2.6 5.1 7 5.1z"/>',
    'target': '<circle cx="11" cy="13" r="8.4"/><circle cx="11" cy="13" r="4.4"/><path d="M11 13 20 4M16.6 4.4v3h3"/>',
    'question': '<path d="M8.4 8.8a3.8 3.8 0 1 1 5.9 3.2c-1.4.9-2.3 1.8-2.3 3.4M12 20h.01" stroke-width="2.8"/>',
    'binoculars': '<circle cx="6.5" cy="15.5" r="4"/><circle cx="17.5" cy="15.5" r="4"/><path d="M10.5 15a2 2 0 0 1 3 0M3 14l2.5-8h3l1.5 5M21 14l-2.5-8h-3L14 11M10 11h4"/>',
    'refresh': '<path d="M20 12a8 8 0 0 1-13.9 5.4M4 12A8 8 0 0 1 17.9 6.6M18.4 2.8v4.2h-4.2M5.6 21.2V17h4.2"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="m16.2 16.2 4.8 4.8"/>',
    'clipboard': '<path d="M8 4H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2h-2"/><rect x="8" y="2.5" width="8" height="4" rx="1"/><path d="M8 12h8M8 16h8"/>',
    'chatline': '<path d="M4 4h16v12H9l-5 4z"/><path d="m8 12 3-3 2 2 3-3"/>',
    'network': '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 10.5 6.8-4M8.6 13.5l6.8 4"/>',
    'fork': '<path d="M6 3v6a2.5 2.5 0 0 0 5 0V3M8.5 3v18M17.5 21V3c-2.2 1.5-3.5 4.2-3.5 7.5V14h3.5"/>',
    'chev': '<path d="m9 6 6 6-6 6"/>',
    'sliders': '<path d="M4 7h9M18 7h2M4 12h3M12 12h8M4 17h10M19 17h1"/><circle cx="15.5" cy="7" r="2.2"/><circle cx="9.5" cy="12" r="2.2"/><circle cx="16.5" cy="17" r="2.2"/>',
    'cert': '<path d="M13.5 21H6V3h8.5L18 6.5V10"/><path d="M14 3v4h4M9 9h4M9 13h2"/><circle cx="16" cy="15" r="3.2"/><path d="M14.6 18v4l1.4-1 1.4 1v-4"/>',
    'board': '<rect x="3.5" y="4" width="17" height="11" rx="1"/><path d="M12 15v3M8 21l4-3 4 3M8 11l2.5-2.5 2 2L16 7"/>',
    'percent': '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.6"/><circle cx="17" cy="17" r="2.6"/>',
    'tower': '<path d="M12 2v6M10 8h4l-.6 3h-2.8zM9.5 11h5l-.7 2h-3.6zM11 13l-1.5 8M13 13l1.5 8M8 21h8"/>',
    'waves': '<path d="M3 9c2-2 4-2 6 0s4 2 6 0 4-2 6 0M3 14c2-2 4-2 6 0s4 2 6 0 4-2 6 0M3 19c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/>',
    'range': '<path d="m3 19 6-10 3 4 3-6 6 12z"/>',
    'handshake': '<path d="m2 8.5 4-2.5 4.5 1 2.5-1 4.5.500 4.5 2.5M4 7l-2 8 3.5 3M20 7.5l2 7.5-3.5 3M8.5 11.5l3-2.5 7 6.5a1.5 1.5 0 0 1-2.1 2.1L13 14.5M16.3 17.7a1.5 1.5 0 0 1-2.1 2.1L11.5 17M14 19.7a1.5 1.5 0 0 1-2.1.400L8 17"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 2.8 4 6 4 9s-1 6.2-4 9c-3-2.8-4-6-4-9s1-6.2 4-9z"/>',
}
FILL = {
    'pin': '<path fill="currentColor" fill-rule="evenodd" d="M12 2a7.6 7.6 0 0 0-7.6 7.6C4.4 15.1 12 22.2 12 22.2s7.6-7.1 7.6-12.6A7.6 7.6 0 0 0 12 2zm0 10.4a2.8 2.8 0 1 1 0-5.6 2.8 2.8 0 0 1 0 5.6z"/>',
    'gear': '<path fill="currentColor" fill-rule="evenodd" d="M19.12 8.82L22.19 9.93L22.19 14.07L19.12 15.18L19.29 14.79L20.67 17.75L17.75 20.67L14.79 19.29L15.18 19.12L14.07 22.19L9.93 22.19L8.82 19.12L9.21 19.29L6.25 20.67L3.33 17.75L4.71 14.79L4.88 15.18L1.81 14.07L1.81 9.93L4.88 8.82L4.71 9.21L3.33 6.25L6.25 3.33L9.21 4.71L8.82 4.88L9.93 1.81L14.07 1.81L15.18 4.88L14.79 4.71L17.75 3.33L20.67 6.25L19.29 9.21ZM12 8.4a3.6 3.6 0 1 0 0 7.2 3.6 3.6 0 0 0 0-7.2z"/>',
    'users2': '<circle cx="8.6" cy="8" r="3.6"/><path d="M1.6 20c0-4.2 3-7 7-7s7 2.8 7 7z"/><circle cx="17" cy="8.8" r="2.9"/><path d="M17.2 13c3 0 5.2 2.3 5.2 5.6V20h-5c0-2.6-.8-4.9-2.3-6.5.6-.3 1.3-.5 2.1-.5z"/>',
    'book': '<path d="M11.2 6.3C9.2 4.9 6.4 4.3 2.6 4.3v14.4c3.6 0 6.5.6 8.6 2zM12.8 6.3v14.4c2.1-1.4 5-2 8.6-2V4.3c-3.8 0-6.6.6-8.6 2z"/>',
    'chart': '<rect x="4" y="13" width="4.4" height="7" rx=".8"/><rect x="9.8" y="9" width="4.4" height="11" rx=".8"/><rect x="15.6" y="4.5" width="4.4" height="15.5" rx=".8"/>',
    'users': '<circle cx="12" cy="8.2" r="3.2"/><path d="M6.4 19.5c0-3.5 2.4-6 5.6-6s5.6 2.5 5.6 6z"/><circle cx="4.9" cy="10" r="2.3"/><path d="M1 18.6c0-2.7 1.6-4.6 3.9-4.6.5 0 1 .1 1.4.3-.9 1.2-1.5 2.7-1.6 4.3z"/><circle cx="19.1" cy="10" r="2.3"/><path d="M23 18.6c0-2.7-1.6-4.6-3.9-4.6-.5 0-1 .1-1.4.3.9 1.2 1.5 2.7 1.6 4.3z"/>',
    'palette': '<path fill="currentColor" fill-rule="evenodd" d="M12 2.8a9.2 9.2 0 1 0 0 18.4c1.5 0 2.2-1 2.2-2 0-.6-.3-1-.6-1.5-.4-.5-.6-1-.2-1.6.3-.5.9-.7 1.6-.7h2a4.4 4.4 0 0 0 4.2-4.3c0-4.6-4.2-8.3-9.2-8.3zM7.2 13.2a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zm2.7-4.4a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zm4.8 0a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zm3 3.4a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3z"/>',
    'compass': '<path fill="currentColor" fill-rule="evenodd" d="M12 2.6a9.4 9.4 0 1 0 0 18.8 9.4 9.4 0 0 0 0-18.8zm4.6 4.8-2.6 6.6-6.6 2.6 2.6-6.6z"/>',
    'head': '<path fill="currentColor" fill-rule="evenodd" d="M11.8 2.5a7.7 7.7 0 0 0-7.7 7.7c0 2.2.8 3.9 2.2 5.3v6h7.6v-2.8h2a2 2 0 0 0 2-2V14l1.8-.9-1.9-3.4a7.7 7.7 0 0 0-6-7.2zm0 4.6a3.1 3.1 0 1 1 0 6.2 3.1 3.1 0 0 1 0-6.2z"/>',
    'funnel': '<path d="M3 4.5h18l-7 8.6v6.7l-4-2.2v-4.5z"/>',
    'bolt': '<path d="M13.6 2 4.8 13.6h6L9.4 22l9.8-12.6h-6.4z"/>',
    'gears': '<g fill="currentColor" fill-rule="evenodd"><path transform="translate(-1.5 -1.5) scale(.68)" d="M19.12 8.82L22.19 9.93L22.19 14.07L19.12 15.18L19.29 14.79L20.67 17.75L17.75 20.67L14.79 19.29L15.18 19.12L14.07 22.19L9.93 22.19L8.82 19.12L9.21 19.29L6.25 20.67L3.33 17.75L4.71 14.79L4.88 15.18L1.81 14.07L1.81 9.93L4.88 8.82L4.71 9.21L3.33 6.25L6.25 3.33L9.21 4.71L8.82 4.88L9.93 1.81L14.07 1.81L15.18 4.88L14.79 4.71L17.75 3.33L20.67 6.25L19.29 9.21ZM12 8.4a3.6 3.6 0 1 0 0 7.2 3.6 3.6 0 0 0 0-7.2z"/><path transform="translate(11.5 11.5) scale(.5)" d="M19.12 8.82L22.19 9.93L22.19 14.07L19.12 15.18L19.29 14.79L20.67 17.75L17.75 20.67L14.79 19.29L15.18 19.12L14.07 22.19L9.93 22.19L8.82 19.12L9.21 19.29L6.25 20.67L3.33 17.75L4.71 14.79L4.88 15.18L1.81 14.07L1.81 9.93L4.88 8.82L4.71 9.21L3.33 6.25L6.25 3.33L9.21 4.71L8.82 4.88L9.93 1.81L14.07 1.81L15.18 4.88L14.79 4.71L17.75 3.33L20.67 6.25L19.29 9.21ZM12 8.4a3.6 3.6 0 1 0 0 7.2 3.6 3.6 0 0 0 0-7.2z"/></g>',
    'star': '<path d="m12 2.6 2.9 6.2 6.7.8-5 4.6 1.4 6.7L12 17.5l-6 3.4 1.4-6.7-5-4.6 6.7-.8z"/>',
    'plane': '<path d="M22 2.5 2 10.5l6.8 2.8L19 5.5l-8 9.3v6.2l3.7-4.3 3.8 1.8z"/>',
    'person': '<circle cx="12" cy="8" r="4.3"/><path d="M3.8 21c0-4.7 3.6-8 8.2-8s8.2 3.3 8.2 8z"/>',
    'play': '<path d="M7 4.2v15.6L20 12z"/>',
    'flag': '<path d="M6 2.5h1.8v19H6zM9 3.5h11l-3 4.5 3 4.5H9z"/>',
    'manager': '<circle cx="9" cy="7.5" r="3.6"/><path d="M2.5 20c0-4.3 2.9-7 6.5-7 1.3 0 2.5.4 3.5 1v6z"/><rect x="14" y="15" width="2.2" height="5"/><rect x="17.1" y="12" width="2.2" height="8"/><rect x="20.2" y="9" width="2.2" height="11"/>',
    'cap': '<path d="M12 4 1.5 9.5 12 15l8.5-4.5V16h2V9.5zM6 13.5V17c0 1.7 2.8 3 6 3s6-1.3 6-3v-3.5l-6 3.2z"/>',
    'cup': '<path d="M4 6h13v7a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM17 8h1.5a2.5 2.5 0 0 1 0 5H17zM3 19.5h15V21H3z"/>',
    'building': '<path fill="currentColor" fill-rule="evenodd" d="M5 3h14v18h-4.5v-4h-5v4H5zm3 3v2h2.2V6zm5.8 0v2H16V6zM8 10v2h2.2v-2zm5.8 0v2H16v-2z"/>',
    'wrench': '<path d="M21 6.5a5.2 5.2 0 0 1-6.9 4.9l-7.3 7.3a2.4 2.4 0 0 1-3.5-3.5l7.3-7.3A5.2 5.2 0 0 1 17.5 1.9l-3.1 3.1.8 3 3 .8 3.1-3.1c.2.3.2.5.2.8z"/>',
    'quote': '<path d="M10 5C5.8 6.5 3 10 3 14.6V19h7v-7H6.6c.5-2.5 2-4.3 4.2-5.3zM21 5c-4.2 1.5-7 5-7 9.6V19h7v-7h-3.4c.5-2.5 2-4.3 4.2-5.3z"/>',
    'range2': '<path d="M1.5 20 9 7.5l3.5 5L16 8l6.5 12z"/>',
    'phone': '<path d="M6.6 2.5h3l1.5 4.8-2.1 1.8a13 13 0 0 0 5.9 5.9l1.8-2.1 4.8 1.5v3c0 1.9-1.6 3.3-3.5 3.1C10.2 19.7 4.3 13.8 3.5 6c-.2-1.9 1.2-3.5 3.1-3.5z"/>',
    'linkedin': '<path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zM9.5 9.75h3.8v1.6h.06c.53-.95 1.83-1.95 3.77-1.95 4.03 0 4.77 2.55 4.77 5.86v5.49h-4v-4.87c0-1.16-.02-2.66-1.67-2.66-1.67 0-1.93 1.27-1.93 2.58v4.95h-4z"/>',
    'facebook': '<path d="M13.5 21v-7.5h2.53l.38-2.95H13.5V8.67c0-.85.24-1.43 1.46-1.43h1.56V4.6c-.27-.04-1.19-.12-2.27-.12-2.25 0-3.79 1.37-3.79 3.89v2.18H7.92v2.95h2.54V21z"/>',
}
RAW = {
    'peaks': '<svg viewBox="0 0 60 34" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 32 22 7l8 9 6-11 22 27"/><path d="m22 7-4 11 5-3 3 5 4-4"/><path d="m36 5 3 9-4-2-3 3" opacity=".8"/></svg>',
    'swoosh': '<svg viewBox="0 0 80 12"><path d="M3 10C24 6 50 3 77 2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    'lines': '<svg viewBox="0 0 495 295" fill="none" stroke="#7fa8b0" stroke-width="1.2"><path vector-effect="non-scaling-stroke" d="M204 29H215Q223 29 223 37V86M280 29H272Q264 29 264 37V86M159 105H194M343 105H296M153 188H185M337 188H306M204 265H215Q223 265 223 257V220M288 267H272Q264 267 264 259V220"/></svg>',
}
def I(name):
    if name in RAW: return RAW[name].replace("<svg ", '<svg aria-hidden="true" ', 1)
    if name in FILL: return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{FILL[name]}</svg>'
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{LINE[name]}</svg>')

# decorative mountain shapes (CSS backgrounds, from the draft)
def uri(svg): return 'url("data:image/svg+xml,' + svg.replace("%", "%25").replace("#", "%23").replace("<", "%3C").replace(">", "%3E").replace('"', "'") + '")'
PEAKS = uri('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 76" preserveAspectRatio="xMaxYMax slice"><path d="M150 76 216 44 250 56 306 22 336 40 372 10 410 36 432 24 460 44V76Z" fill="#7fb0c0" opacity=".32"/><path d="M372 10l10 11-7-2-5 6-5-5-6 4zM306 22l9 10-6-2-4 5-4-4-6 3z" fill="#fff" opacity=".4"/><path d="M90 76 190 60 270 66 340 46 420 58 460 50V76Z" fill="#0c3a4b" opacity=".6"/></svg>')
RANGE = uri('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 222" preserveAspectRatio="none"><path d="M0 104 75 86 150 66 220 86 290 100 360 73 430 40 515 70 600 96 695 83 790 62 875 87 960 100 1055 73 1150 34 1250 74 1350 98 1455 77 1560 58 1660 77 1760 96 1860 67 1960 24 2004 48 2048 56V222H0Z" fill="#dbe8f2"/><path d="M430 40l26 30-13-5-9 13-9-11-11 9-9-8-13 6zM1150 34l26 30-13-5-9 13-9-11-11 9-9-8-13 6zM1960 24l26 30-13-5-9 13-9-11-11 9-9-8-13 6z" fill="#fff" opacity=".85"/><path d="M0 132 100 126 200 112 310 121 420 136 530 125 640 104 760 116 880 138 1000 126 1120 110 1250 123 1380 138 1510 126 1640 106 1750 122 1860 134 1954 126 2048 110V222H0Z" fill="#c9dde9"/><path d="M0 160 160 150 320 142 490 150 660 158 830 145 1000 138 1180 145 1360 158 1540 146 1720 140 1884 147 2048 156V222H0Z" fill="#bcd4e4"/><path d="M0 222V188C240 150 470 214 760 196S1240 150 1500 188 1880 208 2048 170V222Z" fill="#fff"/></svg>')

# ---------------------------------------------------------------- CSS (this page's own look; the base CSS is in kti_starter)
CSS = r"""
/* ---- page frame */
body:has(.ctc-page) .avada-page-titlebar-wrapper,body:has(.ctc-page) .fusion-page-title-bar,body:has(.ctc-page) .fusion-footer{display:none!important}
#main:has(.ctc-page){padding:0!important}
.post-content:has(.ctc-page)>p:empty{display:none!important}
.ctc-page{--pad:64px;container-name:ctc;background:#fff;letter-spacing:0}
.ctc-page svg{width:100%;height:100%}
.ctc-page p,.ctc-page li,.ctc-page cite,.ctc-page blockquote{font-family:var(--bf);letter-spacing:0}
.ctc-page .ctc-section{overflow:hidden}
.ctc-page .ctc-wrap{position:relative;z-index:1;max-width:1268px;padding:0 44px}
.ctc-page .ctc-white{background:#fff}
.ctc-page .ctc-pale{background:#f3f6f3}
.ctc-page .ctc-sky{background:#eaf2f5}
.ctc-page .ctc-dark{background:#0f3d4e linear-gradient(180deg,#134a5e,#0f3d4e 60%,#0d3648);color:#fff}
.ctc-page .c-or{--c:var(--or)}
.ctc-page .c-n{--c:var(--n)}
/* ---- section header */
.ctc-page .ctc-top{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:12px 32px;margin-bottom:32px}
.ctc-page .ctc-head{flex:1 1 560px;min-width:0;border-left:1px solid #9db4b4;padding-left:24px}
.ctc-page .ctc-eyebrow{font:500 12px/1.4 var(--bf);letter-spacing:.2em;color:#3f5a64;margin:0}
.ctc-page .ctc-h2{font-size:clamp(28px,3.4cqw,40px)!important;line-height:1.14!important;font-weight:800!important;letter-spacing:-.025em!important;color:var(--n)!important;margin:12px 0 0!important;text-wrap:balance}
.ctc-page .ctc-intro{font-size:16px;line-height:1.55;color:var(--ink);margin-top:12px;max-width:760px}
.ctc-page .ctc-intro a{color:#1c6e8c;text-decoration:underline}
.ctc-page .ctc-note{display:flex;align-items:center;gap:12px;font-size:14px;line-height:1.4;color:var(--ink);margin:0 0 8px}
.ctc-page .ctc-note::before{content:"";width:34px;height:2px;background:#307159;flex:none}
.ctc-page .ctc-dark .ctc-eyebrow{color:#d4e3e8}
.ctc-page .ctc-dark .ctc-head{border-left-color:rgba(255,255,255,.55)}
.ctc-page .ctc-dark .ctc-h2{color:#fff!important}
.ctc-page .ctc-dark .ctc-intro,.ctc-page .ctc-dark .ctc-note{color:rgba(255,255,255,.92)}
.ctc-page .ctc-dark .ctc-note::before{background:#fff}
.ctc-page .ctc-hand{position:absolute;z-index:2;margin:0;transform:rotate(-12deg);font:600 27px/.98 Caveat,cursive!important;color:#54716e;text-align:center;pointer-events:none}
.ctc-page .ctc-hand span{display:block}
.ctc-page .ctc-hand svg{width:80px;height:12px;margin:2px auto 0}
/* ---- shared parts */
.ctc-page .ctc-ic{flex:none;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--c);color:#fff}
.ctc-page .ctc-ic svg{width:50%;height:50%}
.ctc-page h3{font-size:16px!important;line-height:1.28!important;font-weight:700!important;color:var(--n)!important}
.ctc-page .ctc-grid2{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-card{display:flex;align-items:flex-start;gap:14px;background:#fff;border:1px solid #e6ecec;border-radius:4px;padding:18px;box-shadow:0 4px 14px rgba(10,60,73,.04);min-width:0}
.ctc-page .ctc-white .ctc-card{background:color-mix(in srgb,var(--c,#0a3c49) 6%,#fff);border-color:color-mix(in srgb,var(--c,#0a3c49) 16%,#fff)}
.ctc-page .ctc-card p{font-size:14px;line-height:1.42;color:var(--mut);margin:6px 0 0}
.ctc-page .ctc-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ctc-page .ctc-btn{justify-content:center;gap:10px;min-height:46px;padding:10px 22px;border-radius:4px;font:600 15px/1.2 var(--bf)!important;background:var(--or);color:#fff!important;transition:background .2s,color .2s,transform .2s}
.ctc-page .ctc-btn:hover{background:var(--orh);transform:translateY(-1px)}
.ctc-page .ctc-btn svg{width:18px;height:18px;flex:none}
.ctc-page .ctc-btn--line{background:transparent;border:1.5px solid rgba(255,255,255,.9)}
.ctc-page .ctc-btn--line:hover{background:#fff;color:var(--n)!important}
.ctc-page .ctc-btn--out{background:#fff;border:1.5px solid var(--g);color:var(--n)!important}
.ctc-page .ctc-btn--out:hover{background:var(--g);color:#fff!important}
.ctc-page .ctc-btns{display:flex;flex-wrap:wrap;gap:10px}
.ctc-page .ctc-band{display:flex;flex-wrap:wrap;align-items:center;gap:14px 18px;margin-top:20px;padding:16px 20px;background:var(--mint);border:1px solid #d3e3dd;border-radius:4px;--c:var(--g)}
.ctc-page .ctc-band__t{flex:1 1 240px;min-width:0}
.ctc-page .ctc-band__t h3{font-size:18px!important;line-height:1.2!important}
.ctc-page .ctc-band__t p{font-size:14px;line-height:1.4;color:var(--ink);margin:4px 0 0}
.ctc-page .ctc-dark .ctc-band{background:#fff;border-color:#fff}
.ctc-page .ctc-img{position:relative;border-radius:6px;min-width:0;aspect-ratio:16/9}
.ctc-page .ctc-img picture{position:absolute;inset:0;display:block}
.ctc-page .ctc-img img{display:block;max-width:none}
.ctc-page .ctc-split{display:grid;grid-template-columns:minmax(0,1fr);gap:22px}
.ctc-page .ctc-arr{display:none}
.ctc-page .ctc-mt::after{content:"";position:absolute;left:0;right:0;bottom:0;pointer-events:none}
/* ---- 1 hero */
.ctc-page .ctc-hero{position:relative;background:#144355;border-bottom:8px solid #134254;color:#fff;overflow:hidden}
.ctc-page .ctc-hero__grid{display:grid;grid-template-columns:minmax(0,1fr)}
.ctc-page .ctc-hero__copy{position:relative;padding:48px 44px;background:linear-gradient(180deg,#144355 0%,#1b4b5c 42%,#1f5060 70%,#17404d 100%)}
.ctc-page .ctc-hero__copy::after{content:"";position:absolute;inset:auto 0 0 0;height:34%;opacity:.55;pointer-events:none;background:@@PEAKS@@ no-repeat right bottom/cover}
.ctc-page .ctc-hero__copy>*{position:relative;z-index:1}
.ctc-page .ctc-hero .ctc-eyebrow{color:#c6d8de}
.ctc-page .ctc-hero h1{font-size:clamp(32px,4.4cqw,54px)!important;line-height:1.06!important;font-weight:800!important;letter-spacing:-.025em!important;color:#fff!important;margin:12px 0 14px!important;text-wrap:balance}
.ctc-page .ctc-hero__sub{font:700 clamp(17px,1.7cqw,20px)/1.35 var(--hf)!important;color:#f3cf9f;margin:0 0 10px}
.ctc-page .ctc-hero__lead{font-size:clamp(16px,1.5cqw,18px);line-height:1.5;color:rgba(255,255,255,.95);max-width:560px;margin:0 0 26px}
.ctc-page .ctc-hero__photo{position:relative}
.ctc-page .ctc-hero__photo .ctc-img{border-radius:0;height:100%;aspect-ratio:16/10}
.ctc-page .ctc-hero__photo img{width:206%!important;margin-left:-106%}
.ctc-page .ctc-call{position:absolute;right:0;bottom:0;width:190px;padding:14px 18px 18px;background:#0e3a48;color:#fff;font:500 14px/1.3 var(--bf)!important;margin:0!important}
.ctc-page .ctc-call svg{width:40px;height:40px;margin:0 0 6px auto}
.ctc-page .ctc-facts{display:grid;grid-template-columns:minmax(0,1fr);padding-top:10px;padding-bottom:10px}
.ctc-page .ctc-fact{display:flex;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid #e3e9e8;color:var(--c)}
.ctc-page .ctc-fact:last-child{border-bottom:0}
.ctc-page .ctc-fact>svg{flex:none;width:36px;height:36px}
.ctc-page .ctc-fact b{display:block;font:600 15px/1.25 var(--bf);color:var(--n)}
.ctc-page .ctc-fact div span{display:block;font-size:13px;line-height:1.4;color:var(--mut);margin-top:3px}
/* ---- 2 glance */
.ctc-page .ctc-answer{font-size:16px;line-height:1.6;color:var(--ink);margin:0;padding-left:25px;max-width:560px}
.ctc-page .ctc-note--go{margin:14px 0 0;padding-left:25px}
.ctc-page .ctc-note--go::before{background:#c9913a}
.ctc-page .ctc-s-glance .ctc-top{margin-bottom:12px}
.ctc-page .ctc-mapw{container:ctcm/inline-size;min-width:0;width:100%;max-width:640px;margin:0 auto}
.ctc-page .ctc-mm{position:relative}
.ctc-page .ctc-mm>svg{display:none}
.ctc-page .ctc-hub{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;width:176px;height:176px;margin:0 auto 20px;border-radius:50%;background:var(--n);color:#fff;box-shadow:0 0 0 7px rgba(10,60,73,.08);padding:12px}
.ctc-page .ctc-hub svg{width:42px;height:26px;margin-bottom:6px}
.ctc-page .ctc-hub b{font:600 15px/1.2 var(--bf)}
.ctc-page .ctc-hub span{font-size:12px;line-height:1.25;margin-top:6px;color:rgba(255,255,255,.9)}
.ctc-page .ctc-nodes{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
.ctc-page .ctc-node{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--c);border-radius:3px;padding:9px 12px;min-height:56px;font:600 14px/1.25 var(--bf);color:var(--n)}
.ctc-page .ctc-node i{flex:none;width:38px;height:38px;border-radius:50%;background:var(--c);color:#fff;display:flex;align-items:center;justify-content:center}
.ctc-page .ctc-node svg{width:58%;height:58%}
.ctc-page .ctc-gfacts{margin-top:20px}
/* ---- 3 why */
.ctc-page .ctc-s-why .ctc-split{align-items:stretch}
.ctc-page .ctc-panel{background:#fff;border:1px solid #e2eae8;border-radius:6px;padding:8px 22px;box-shadow:0 8px 24px rgba(10,60,73,.05)}
.ctc-page .ctc-panel li{display:flex;align-items:center;gap:16px;padding:16px 0;border-bottom:1px solid #e6ecec}
.ctc-page .ctc-panel li:last-child{border-bottom:0}
.ctc-page .ctc-panel li p{font-size:14px;line-height:1.42;color:var(--mut);margin:4px 0 0}
.ctc-page .ctc-panel li.is-goal{margin:8px -10px 0;padding:14px 10px;background:var(--mint);border-radius:4px;border-bottom:0}
/* ---- 4 challenges */
.ctc-page .ctc-flow{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
.ctc-page .ctc-fcol{display:flex;flex-direction:column;border-radius:5px;padding:10px;min-width:0}
.ctc-page .ctc-fcol--0{background:#fbeeee}
.ctc-page .ctc-fcol--1{background:#e5f2f9}
.ctc-page .ctc-fcol--2{background:#e6f4ec}
.ctc-page .ctc-fcol h3{padding:6px 8px 12px;text-align:center;font:600 12px/1.25 var(--bf)!important;letter-spacing:.14em!important;text-transform:uppercase!important}
.ctc-page .ctc-fcol ul{flex:1;display:flex;flex-direction:column;gap:8px}
.ctc-page .ctc-fcol li{flex:1 1 0;display:flex;align-items:center;gap:13px;background:#fff;border:1px solid rgba(10,60,73,.07);border-radius:4px;padding:9px 12px;min-height:58px;font:600 14px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-fcol .ctc-ic{width:40px;height:40px}
.ctc-page .ctc-flow__arr{display:flex;align-items:center;justify-content:center;color:#2f7096}
.ctc-page .ctc-flow__arr svg{width:26px;height:26px;transform:rotate(90deg)}
/* ---- 6 apply */
.ctc-page .ctc-areas{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.ctc-page .ctc-areas .ctc-card{flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:18px 10px;gap:12px}
.ctc-page .ctc-areas b{font:700 14.5px/1.25 var(--bf);color:var(--n)}
/* ---- 7 framework */
.ctc-page .ctc-steps{position:relative;display:grid;grid-template-columns:minmax(0,1fr);gap:18px;isolation:isolate}
.ctc-page .ctc-step{position:relative;display:flex;align-items:flex-start;gap:16px}
.ctc-page .ctc-step .ctc-ic{width:64px;height:64px;box-shadow:0 0 0 4px #fff,0 4px 12px rgba(10,60,73,.14)}
.ctc-page .ctc-step small{display:block;font:700 15px/1.2 var(--bf);color:#1c6e8c}
.ctc-page .ctc-step h3{font-size:19px!important;font-weight:800!important;margin-top:2px}
.ctc-page .ctc-step p{font-size:14.5px;line-height:1.4;color:var(--ink);margin:6px 0 0}
/* ---- 8 curriculum */
.ctc-page .ctc-mods{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
.ctc-page .ctc-module{display:flex;align-items:center;gap:12px;background:#fff;border-radius:3px;padding:14px;min-width:0}
.ctc-page .ctc-module small{display:block;font:500 14px/1.2 var(--bf);color:#2c5a68}
.ctc-page .ctc-module h3{font-size:15px!important;margin-top:2px}
.ctc-page .ctc-foot{display:flex;align-items:center;justify-content:space-between;gap:20px;margin-top:22px}
.ctc-page .ctc-foot__c{display:flex;align-items:center;gap:14px;font-size:16px;line-height:1.3;color:#fff;margin:0}
.ctc-page .ctc-foot__c svg{flex:none;width:48px;height:48px}
.ctc-page .ctc-foot__c span span{display:block}
.ctc-page .ctc-foot .ctc-hand{position:static;color:#fff;margin:0 8px 0 0}
/* ---- 9 scenarios */
.ctc-page .ctc-scen{flex-direction:column;gap:0}
.ctc-page .ctc-scen__city{display:inline-flex;align-items:center;gap:6px;padding:4px 11px 4px 8px;border-radius:999px;background:color-mix(in srgb,var(--c) 12%,#fff);color:var(--n);font:600 13px/1.3 var(--bf);margin-bottom:12px}
.ctc-page .ctc-scen__city svg{width:15px;height:15px;color:var(--c)}
.ctc-page .ctc-scen h3{font-size:17px!important}
.ctc-page .ctc-scen__s{display:flex;align-items:center;gap:8px;width:100%;margin-top:auto!important;padding-top:12px;font:600 13px/1.3 var(--bf)!important;color:var(--n)!important}
.ctc-page .ctc-scen__s svg{flex:none;width:16px;height:16px;color:var(--c)}
.ctc-page .ctc-scen p+p{border-top:1px solid #e6ecec}
.ctc-page .ctc-scen>p:nth-of-type(1){padding-bottom:12px}
/* ---- 10 choose */
.ctc-page .ctc-s-choose{background:#083c51 linear-gradient(180deg,#0b4158,#083c51)}
.ctc-page .ctc-s-choose .ctc-card,.ctc-page .ctc-s-choose .ctc-module{border-color:transparent;align-items:center;gap:18px}
.ctc-page .ctc-choose__bg{position:absolute!important;left:0;right:0;bottom:0;height:clamp(170px,17cqw,340px);border-radius:0!important;aspect-ratio:auto!important;-webkit-mask-image:linear-gradient(180deg,transparent,#000 30%);mask-image:linear-gradient(180deg,transparent,#000 30%)}
.ctc-page .ctc-tagl{padding-left:18px;border-left:1px solid rgba(255,255,255,.7);margin:0;font-size:15px;line-height:1.35;color:#fff;text-shadow:0 1px 6px rgba(4,30,42,.85)}
.ctc-page .ctc-tagl b{display:block;font:500 12px/1.4 var(--bf);letter-spacing:.2em;text-transform:uppercase;margin-bottom:4px}
.ctc-page .ctc-s-choose .ctc-hand{text-shadow:0 1px 6px rgba(4,30,42,.85)}
/* ---- 11 audience */
.ctc-page .ctc-aud{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-box{display:flex;flex-direction:column;border-radius:6px;padding:20px;min-width:0}
.ctc-page .ctc-box--a{background:#eef4ee}
.ctc-page .ctc-box--b{background:#e8f2f8}
.ctc-page .ctc-box h3{font-size:17px!important;margin-bottom:14px}
.ctc-page .ctc-box ul{display:grid;gap:8px;flex:1;grid-auto-rows:1fr}
.ctc-page .ctc-box li{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid #e6ecec;border-radius:4px;padding:8px 12px;min-height:54px;font-size:14.5px;line-height:1.3;color:var(--ink)}
.ctc-page .ctc-box .ctc-ic{width:38px;height:38px}
.ctc-page .ctc-box--b .ctc-ic{width:28px;height:28px}
.ctc-page .ctc-cls{display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px;margin-top:14px;padding:14px 20px;background:#dcecf9;border:1px solid #c6dff0;border-radius:4px;color:#124a80;font:700 17px/1.25 var(--bf)}
.ctc-page .ctc-cls>svg{flex:none;width:42px;height:42px;color:#2470a6}
.ctc-page .ctc-cls span{flex:0 1 auto}
.ctc-page .ctc-cls span+span,.ctc-page .ctc-cls p{padding-left:18px;border-left:1px solid #a9cbe4}
.ctc-page .ctc-cls p{flex:1 1 220px;font-size:14px;line-height:1.35;font-weight:400;color:var(--ink);margin:0}
/* ---- 12 prereq */
.ctc-page .ctc-pre{display:grid;grid-template-columns:minmax(0,1fr);background:#fff;border:1px solid #e0e8e7;border-radius:4px}
.ctc-page .ctc-pre>div{display:flex;align-items:center;gap:14px;padding:18px 20px;border-bottom:1px solid #e0e8e7}
.ctc-page .ctc-pre>div:last-child{border-bottom:0}
.ctc-page .ctc-pre p{font-size:14.5px;line-height:1.4;color:var(--mut);margin:3px 0 0}
.ctc-page .ctc-mint{display:flex;align-items:center;gap:16px;background:var(--mint);border:1px solid #cfe0d9;border-radius:4px;padding:14px 18px;margin-top:12px}
.ctc-page .ctc-mint>svg{flex:none;width:32px;height:32px;color:var(--g)}
.ctc-page .ctc-mint p{font-size:14.5px;line-height:1.45;color:var(--n);margin:0}
/* ---- 13, 17, 27 step cards */
.ctc-page .ctc-flowc{display:grid;grid-template-columns:minmax(0,1fr)}
.ctc-page .ctc-fs{position:relative;display:grid;grid-template-columns:64px minmax(0,1fr);align-items:center;column-gap:18px;padding-bottom:14px;transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.ctc-page .ctc-fs:last-child{padding-bottom:0}
.ctc-page .ctc-fs:hover{transform:translateY(-3px)}
.ctc-page .ctc-fs::before{content:"";position:absolute;left:31px;top:50%;height:100%;width:2px;background:#bcd0d4}
.ctc-page .ctc-fs:last-child::before{display:none}
.ctc-page .ctc-fs__i{position:relative;z-index:1;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--c);color:#fff;box-shadow:0 0 0 5px #fff}
.ctc-page .ctc-fs__i svg{width:30px;height:30px}
.ctc-page .ctc-fs__i b{position:absolute;right:-5px;bottom:-3px;min-width:27px;padding:4px 5px;border-radius:999px;background:#fff;border:2px solid var(--c);color:var(--n);font:700 12px/1.1 var(--bf);text-align:center}
.ctc-page .ctc-fs__b{display:block;transition:box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ctc-page .ctc-fs:hover .ctc-fs__b{box-shadow:0 16px 30px -14px color-mix(in srgb,var(--c) 60%,transparent)}
.ctc-page .ctc-fs__b h3{font-size:17px!important}
.ctc-page .ctc-fs__b p{margin-top:4px}
/* ---- 15 custom */
.ctc-page .ctc-opts{display:grid;grid-template-columns:minmax(0,1fr);gap:10px;background:#f4f2ea;border-radius:6px;padding:14px}
.ctc-page .ctc-opts li{display:flex;align-items:center;gap:14px;background:#fff;border:1px solid #ebe8dd;border-radius:4px;padding:12px 16px}
.ctc-page .ctc-opts .ctc-ic{width:46px;height:46px}
.ctc-page .ctc-opts p{font-size:14px;line-height:1.38;color:var(--mut);margin:3px 0 0}
/* ---- 16 formats */
.ctc-page .ctc-fmts{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
.ctc-page .ctc-fmt{display:flex;flex-direction:column;gap:14px;border-radius:6px;padding:20px}
.ctc-page .ctc-fmt--0{background:#deeee5}
.ctc-page .ctc-fmt--1{background:#dcebf6}
.ctc-page .ctc-fmt--2{background:#f6ead6}
.ctc-page .ctc-fmt--3{background:#e8e2f4}
.ctc-page .ctc-fmt .ctc-ic{width:60px;height:60px}
.ctc-page .ctc-fmt h3{font-size:17px!important}
.ctc-page .ctc-fmt p{font-size:14.5px;line-height:1.42;color:var(--ink);margin:5px 0 0}
/* ---- 18 agenda */
.ctc-page .ctc-days{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-day{background:#fff;border:1px solid #dbe5e8;border-radius:5px;overflow:hidden;min-width:0}
.ctc-page .ctc-day__b{display:flex;align-items:center;gap:16px;padding:14px 20px;color:#fff;background:@@PEAKS@@ no-repeat right bottom/auto 100%,linear-gradient(90deg,#134a5e,#1b5468)}
.ctc-page .ctc-day__b>span{flex:none;width:50px;height:50px;border-radius:50%;background:#fff;color:#1f6fb5;display:flex;align-items:center;justify-content:center}
.ctc-page .ctc-day__b>span svg{width:28px;height:28px}
.ctc-page .ctc-day__b h3{font-size:21px!important;color:#fff!important}
.ctc-page .ctc-day__b p{font-size:14.5px;line-height:1.3;color:#fff;margin:2px 0 0}
.ctc-page .ctc-row{display:grid;grid-template-columns:116px minmax(0,1fr);min-height:56px}
.ctc-page .ctc-row--h{min-height:0;background:#e1edf2;font:600 13.5px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-row--h>div{padding:7px 8px 7px 14px}
.ctc-page .ctc-row:nth-child(2n+1):not(.ctc-row--h){background:#f4f8f9}
.ctc-page .ctc-row>div+div{border-left:1px solid #dfe7ea}
.ctc-page .ctc-row time{display:flex;align-items:center;white-space:nowrap;padding:8px 4px 8px 14px;font-size:13.5px;line-height:1.25;color:var(--n);font-variant-numeric:tabular-nums}
.ctc-page .ctc-row>div:last-child:not(:first-child){display:flex;align-items:center;gap:12px;padding:7px 10px 7px 12px}
.ctc-page .ctc-row--h>div:last-child:not(:first-child){padding:7px 8px 7px 14px}
.ctc-page .ctc-row .ctc-ic{width:38px;height:38px}
.ctc-page .ctc-row small{display:block;font:700 13.5px/1.25 var(--bf);color:var(--n)}
.ctc-page .ctc-row b{display:block;font:400 14px/1.3 var(--bf);color:var(--ink)}
.ctc-page .ctc-row--brk{min-height:44px}
.ctc-page .ctc-row--brk .ctc-ic{background:none;color:var(--mut)}
.ctc-page .ctc-row--brk .ctc-ic svg{width:24px;height:24px}
/* ---- 19 resources */
.ctc-page .ctc-res{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
/* ---- 20 pricing */
.ctc-page .ctc-prices{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
.ctc-page .ctc-price{flex-direction:column;align-items:stretch;gap:0;border-top:4px solid var(--c)}
.ctc-page .ctc-price__t{display:flex;align-items:center;gap:14px}
.ctc-page .ctc-price__t .ctc-ic{width:60px;height:60px}
.ctc-page .ctc-price h3{font-size:18px!important;text-wrap:balance}
.ctc-page .ctc-price__l{font-size:14.5px!important;color:var(--ink)!important;margin:14px 0 0!important;padding-bottom:14px;border-bottom:1px solid #e3e9e8}
.ctc-page .ctc-price__p{margin:auto 0 0!important;padding-top:14px;color:var(--mut)!important}
.ctc-page .ctc-price__p b{display:block;font:800 clamp(24px,2.5cqw,30px)/1.1 var(--hf);letter-spacing:-.02em;color:var(--n)}
.ctc-page .ctc-price__p span{font-size:13.5px}
.ctc-page .ctc-price .ctc-btn{width:100%;margin-top:14px;background:var(--c)}
.ctc-page .ctc-price .ctc-btn:hover{filter:brightness(.92)}
/* ---- 22 reviews */
.ctc-page .ctc-revs{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
.ctc-page .ctc-review{display:grid;grid-template-rows:auto 1fr auto;gap:0;margin:0;padding:20px}
.ctc-page .ctc-review>span{width:30px;height:30px;color:var(--c)}
.ctc-page .ctc-review blockquote{font-size:17px!important;line-height:1.45;color:var(--ink);padding:10px 0 16px!important;font-style:normal}
.ctc-page .ctc-review figcaption{display:flex;align-items:center;gap:16px;padding-top:14px;border-top:1px solid #e3e9e8}
.ctc-page .ctc-review figcaption img{flex:none;width:92px;height:52px;object-fit:contain;border-radius:0}
.ctc-page .ctc-review cite{font-style:normal;font-size:13.5px;line-height:1.35;color:var(--mut)}
.ctc-page .ctc-review cite b{display:block;font:700 14.5px/1.28 var(--bf);color:var(--n);margin-bottom:3px}
.ctc-page .ctc-review cite span{display:block}
/* ---- 23 faq */
.ctc-page .ctc-faqs{display:grid;grid-template-columns:minmax(0,1fr);gap:8px 12px}
.ctc-page .ctc-faqcol{display:grid;gap:8px;align-content:start;min-width:0}
.ctc-page .ctc-faq{margin:0;border:1px solid #dde7ea;border-radius:4px}
.ctc-page .ctc-faq summary{gap:12px;min-height:58px;padding:8px 14px;font:600 15px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-faq summary b{flex:none;width:32px;height:32px;border-radius:50%;background:var(--c);color:#fff;display:flex;align-items:center;justify-content:center;font:600 14px/1 var(--bf)}
.ctc-page .ctc-faq summary span{flex:1 1 auto;min-width:0}
.ctc-page .ctc-faq summary>svg{flex:none;width:18px;height:18px;color:#2f6d8a;transform:rotate(90deg);transition:transform .2s}
.ctc-page .ctc-faq[open] summary>svg{transform:rotate(-90deg)}
.ctc-page .ctc-faq__a{margin:0 14px 14px;padding:12px 16px;background:#f1f6f9;border-radius:4px}
.ctc-page .ctc-faq__a p{font-size:15px;line-height:1.5;color:var(--ink)}
/* ---- 24 courses */
.ctc-page .ctc-courses{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
.ctc-page .ctc-course{align-items:center;gap:14px;padding:0 14px 0 0;min-height:128px;overflow:hidden;color:var(--ink)}
.ctc-page .ctc-course__p{position:relative;flex:0 0 36%;align-self:stretch}
.ctc-page .ctc-course__p img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 25%}
.ctc-page .ctc-course .ctc-ic{position:relative;width:52px;height:52px;margin-left:-40px;box-shadow:0 0 0 3px #fff}
.ctc-page .ctc-course>div{flex:1;min-width:0;padding:14px 0}
@media (max-width:767px){.ctc-page .ctc-course{padding:16px;min-height:0}.ctc-page .ctc-course .ctc-ic{margin-left:0}}
/* ---- 25 locations */
.ctc-page .ctc-regs{background:#fff;border:1px solid #e0e8e6;border-radius:6px;padding:4px 20px;box-shadow:0 8px 24px rgba(10,60,73,.05)}
.ctc-page .ctc-regs li{display:flex;align-items:center;gap:14px;padding:9px 0;border-bottom:1px solid #e6ecec}
.ctc-page .ctc-regs li:last-child{border-bottom:0}
.ctc-page .ctc-regs .ctc-ic{width:44px;height:44px}
.ctc-page .ctc-regs h3{font-size:15.5px!important}
.ctc-page .ctc-regs p{display:flex;flex-wrap:wrap;gap:5px;margin:5px 0 0}
.ctc-page .ctc-regs p span{padding:2px 9px;border-radius:999px;background:color-mix(in srgb,var(--c) 11%,#fff);font-size:13px;line-height:1.35;color:var(--n)}
.ctc-page .ctc-map{max-width:440px;margin:0 auto;width:100%}
.ctc-page .ctc-map svg{height:auto}
.ctc-page .ctc-map text{font:600 15px Inter,sans-serif;fill:#173a46;paint-order:stroke;stroke:#f3f6f3;stroke-width:4px;stroke-linejoin:round}
/* ---- 26 cta */
.ctc-page .ctc-cta{position:relative;overflow:hidden;background:#0d3b4d linear-gradient(135deg,#0f3e50,#0b3b4d 60%,#113a4a);color:#fff}
.ctc-page .ctc-cta__main{position:relative;overflow:hidden}
.ctc-page .ctc-cta__bg{position:absolute!important;right:0;top:0;bottom:0;width:49%;border-radius:0!important;aspect-ratio:auto!important;-webkit-mask-image:linear-gradient(90deg,transparent,#000 16%);mask-image:linear-gradient(90deg,transparent,#000 16%)}
.ctc-page .ctc-cta__bg img{width:142%!important;height:142%!important;margin-left:-24%}
.ctc-page .ctc-cta .ctc-wrap{padding-top:64px;padding-bottom:36px}
.ctc-page .ctc-cta .ctc-head{flex:none}
.ctc-page .ctc-cta .ctc-h2{color:#fff!important;font-size:clamp(28px,3.5cqw,46px)!important}
.ctc-page .ctc-cta .ctc-eyebrow{color:#d4e3e8}
.ctc-page .ctc-cta .ctc-head{border-left-color:rgba(255,255,255,.55)}
.ctc-page .ctc-cta .ctc-intro{font-size:clamp(16px,1.6cqw,18px);color:rgba(255,255,255,.95)}
.ctc-page .ctc-cta .ctc-btns{margin-top:26px}
.ctc-page .ctc-trust{position:relative;z-index:1;display:grid;grid-template-columns:minmax(0,1fr);gap:16px;padding:20px 44px 22px;background:#0a3443}
.ctc-page .ctc-trust>div{display:flex;align-items:center;gap:14px}
.ctc-page .ctc-trust>div>svg{flex:none;width:38px;height:38px;color:#bfe0ea}
.ctc-page .ctc-trust b{display:block;font:700 15px/1.3 var(--bf);color:#fff}
.ctc-page .ctc-trust span{display:block;font-size:13.5px;line-height:1.35;color:rgba(255,255,255,.88);margin-top:2px}
/* ---- 28 enquire */
.ctc-page .ctc-enq{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-fcard{background:#fff;border:1px solid #e2e9e9;border-radius:4px;padding:24px;min-width:0}
.ctc-page .ctc-fcard>.ctc-eyebrow{color:#1c6e8c}
.ctc-page .ctc-fcard>h3{font-size:21px!important;margin-top:6px}
.ctc-page .ctc-fcard>p{font-size:14px;color:var(--mut);margin:4px 0 16px}
.ctc-page .ctc-fcard>p.ctc-priv{font-size:13px;margin:12px 0 0}
.ctc-page .ctc-priv a{color:#1c6e8c;text-decoration:underline}
.ctc-page .ctc-aside{position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;gap:22px;border-radius:4px;padding:26px;color:#fff;background:linear-gradient(160deg,#16566a,#0f3d4e 60%,#0b3344)}
.ctc-page .ctc-aside>*{position:relative;z-index:1}
.ctc-page .ctc-aside h3{font-size:18px!important;color:#fff!important}
.ctc-page .ctc-aside h4{font:700 15px/1.3 var(--bf)!important;color:#fff!important}
.ctc-page .ctc-aside p{font-size:14px;line-height:1.42;color:rgba(255,255,255,.9);margin:3px 0 0}
.ctc-page .ctc-aside__p{display:grid;gap:14px;margin-top:16px}
.ctc-page .ctc-aside__p li{display:flex;align-items:center;gap:14px}
.ctc-page .ctc-aside .ctc-ic{width:46px;height:46px}
.ctc-page .ctc-aside__h{padding:18px;border-radius:4px;background:rgba(255,255,255,.1)}
.ctc-page .ctc-aside__h ul{display:grid;gap:9px;margin-top:12px}
.ctc-page .ctc-aside__h li{display:flex;align-items:flex-start;gap:10px;font-size:14px;line-height:1.4;color:#fff}
.ctc-page .ctc-aside__h svg{flex:none;width:18px;height:18px;margin-top:1px;color:#8fd3b6}
.ctc-page .ctc-aside__c{display:grid;gap:10px;margin-top:14px}
.ctc-page .ctc-aside__c a{display:flex;align-items:center;gap:14px;padding:11px 14px;border-radius:4px;background:#fff;color:var(--n)}
.ctc-page .ctc-aside__c small{display:block;font-size:12.5px;line-height:1.3;color:var(--mut)}
.ctc-page .ctc-aside__c b{display:block;font:600 15.5px/1.3 var(--bf);color:var(--n);overflow-wrap:anywhere}
.ctc-page .ctc-aside__c .ctc-ic{width:40px;height:40px}
.ctc-page .ctc-aside .ctc-hand{display:none}
.ctc-page .ctc-form{container:ctcf/inline-size}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important;font-family:var(--bf)}
.ctc-page .ctc-form .forminator-ui .forminator-row{margin:0 -7px 13px!important}
.ctc-page .ctc-form .forminator-ui .forminator-row-last{margin-bottom:0!important}
.ctc-page .ctc-form .forminator-ui .forminator-col{padding:0 7px!important;min-width:0}
.ctc-page .ctc-form .forminator-ui .forminator-label{display:block!important;font:600 13.5px/1.3 var(--bf)!important;color:var(--n)!important;margin:0 0 5px!important}
.ctc-page .ctc-form .forminator-ui .forminator-required{color:#d23b3b!important}
.ctc-page .ctc-form .forminator-ui input.forminator-input,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:auto!important;min-height:44px;border:1px solid #d5dfe2!important;border-radius:3px!important;padding:10px 12px!important;font:400 15px/1.4 var(--bf)!important;color:var(--ink)!important;background:#fff!important;box-shadow:none!important}
.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{min-height:104px!important;resize:vertical}
.ctc-page .ctc-form .forminator-ui input.forminator-input:focus,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea:focus{border-color:#1c6e8c!important;box-shadow:0 0 0 3px rgba(28,110,140,.14)!important;outline:0!important}
.ctc-page .ctc-form .forminator-ui .iti{display:block!important;width:100%!important}
.ctc-page .ctc-form .forminator-ui .iti input.forminator-input{padding-left:92px!important}
.ctc-page .ctc-form .forminator-ui .forminator-checkbox-box{border-color:#1c6e8c!important}
.ctc-page .ctc-form .forminator-ui .forminator-description:has(>span[data-limit]:only-child),.ctc-page .ctc-form .forminator-ui .forminator-description>span[data-limit]{display:none!important}
.ctc-page .ctc-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:13px!important;color:#c22f2f!important}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit{display:inline-flex!important;align-items:center;justify-content:center;gap:10px;min-height:48px;height:auto!important;padding:10px 30px!important;border:0!important;border-radius:4px!important;background:var(--or)!important;color:#fff!important;font:600 15px/1.2 var(--bf)!important;text-transform:none!important;box-shadow:none!important;cursor:pointer}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit::after{content:"\2192";font-size:18px;line-height:1}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit:hover{background:var(--orh)!important}
.ctc-page .ctc-form .forminator-module-edit-link{display:none!important}
.ctc-page .ctc-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:14px}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>*{grid-column:1/-1;order:9}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>.forminator-row{margin:0 0 13px!important}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>.forminator-row>.forminator-col{padding:0!important}
.ctc-page .ctc-form .forminator-ui .forminator-row:has(#name-1),.ctc-page .ctc-form .forminator-ui .forminator-row:has(#email-1),.ctc-page .ctc-form .forminator-ui .forminator-row:has(#number-1){display:contents!important}
.ctc-page .ctc-form .forminator-ui .forminator-response-message{order:0}
.ctc-page .ctc-form .forminator-ui #name-1,.ctc-page .ctc-form .forminator-ui #email-1,.ctc-page .ctc-form .forminator-ui #phone-1,.ctc-page .ctc-form .forminator-ui #number-1,.ctc-page .ctc-form .forminator-ui #text-1{grid-column:auto;min-width:0;padding:0!important;margin:0 0 13px!important;width:auto!important;max-width:none!important;flex:none!important}
.ctc-page .ctc-form .forminator-ui #name-1{order:1}
.ctc-page .ctc-form .forminator-ui #email-1{order:2}
.ctc-page .ctc-form .forminator-ui #phone-1{order:3}
.ctc-page .ctc-form .forminator-ui #number-1{order:4}
.ctc-page .ctc-form .forminator-ui #text-1{order:5;grid-column:1/-1}
@container ctcf (max-width:399px){.ctc-page .ctc-form .forminator-ui.forminator-custom-form{grid-template-columns:minmax(0,1fr)}}
@container ctcf (max-width:303px){.ctc-page .ctc-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:244px!important;height:63px!important;overflow:visible!important}}
/* ---- footer */
.ctc-page .ctc-footer{background:#fff;border-top:1px solid #e3e9e8;padding-top:40px}
.ctc-page .ctc-fgrid{display:grid;grid-template-columns:minmax(0,1fr);gap:28px}
.ctc-page .ctc-flogo{display:flex;align-items:center;gap:14px;margin-bottom:14px}
.ctc-page .ctc-flogo img{width:64px;height:64px;object-fit:contain}
.ctc-page .ctc-flogo b{display:block;font:800 20px/1.1 var(--hf);color:var(--n);letter-spacing:.02em}
.ctc-page .ctc-flogo span span{display:block;font:600 12px/1.3 var(--bf);letter-spacing:.08em;text-transform:uppercase;color:#1c6e8c;margin-top:3px}
.ctc-page .ctc-fgcol p{font-size:15px;line-height:1.55;color:var(--mut);margin:0 0 14px}
.ctc-page .ctc-footer h3{font-size:18px!important;margin:0 0 12px}
.ctc-page .ctc-fgcol li{display:flex;gap:10px;align-items:flex-start;font-size:15px;line-height:1.45;margin:0 0 8px;color:var(--mut)}
.ctc-page .ctc-fgcol li a{color:var(--mut);overflow-wrap:anywhere}
.ctc-page .ctc-fgcol li a:hover,.ctc-page .ctc-more:hover{color:#1c6e8c;text-decoration:underline}
.ctc-page .ctc-fgcol li>svg{flex:none;width:19px;height:19px;margin-top:2px;color:#1c6e8c}
.ctc-page .ctc-more{display:inline-flex;align-items:center;gap:8px;margin-top:6px;font:700 15px/1.3 var(--bf);color:#1c6e8c}
.ctc-page .ctc-more svg{width:17px;height:17px}
.ctc-page .ctc-social{display:flex;gap:10px}
.ctc-page .ctc-social a{width:38px;height:38px;border-radius:6px;background:#1c6e8c;color:#fff;display:flex;align-items:center;justify-content:center}
.ctc-page .ctc-social svg{width:20px;height:20px}
.ctc-page .ctc-fbar{margin-top:32px;padding:16px 20px;border-top:1px solid #e3e9e8;text-align:center;font-size:14px;line-height:1.4;color:var(--mut)}
/* ---- wider pages */
@container ctc (min-width:480px){
.ctc-page .ctc-g2,.ctc-page .ctc-g3,.ctc-page .ctc-mods,.ctc-page .ctc-courses,.ctc-page .ctc-fmts,.ctc-page .ctc-prices,.ctc-page .ctc-res{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-res>:last-child{grid-column:1/-1}
}
@container ctc (min-width:640px){
.ctc-page .ctc-facts{grid-template-columns:repeat(2,minmax(0,1fr));column-gap:24px}
.ctc-page .ctc-fact:nth-child(3){border-bottom:0}
.ctc-page .ctc-areas{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-opts{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-pre{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-pre>div{border-bottom:0;border-right:1px solid #e0e8e7}
.ctc-page .ctc-pre>div:last-child{border-right:0}
.ctc-page .ctc-steps{grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}
.ctc-page .ctc-step{flex-direction:column;align-items:center;text-align:center;gap:14px}
.ctc-page .ctc-step .ctc-ic{width:clamp(64px,8.4cqw,88px);height:clamp(64px,8.4cqw,88px);box-shadow:0 0 0 5px #fff,0 4px 12px rgba(10,60,73,.14)}
.ctc-page .ctc-step p{font-size:clamp(13px,1.45cqw,15px)}
.ctc-page .ctc-step .ctc-arr{display:block;position:absolute;left:calc(100% + 7px);top:clamp(32px,4.2cqw,44px);width:26px;height:26px;transform:translate(-50%,-50%);color:#2f7096}
.ctc-page .ctc-fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@container ctc (min-width:640px){.ctc-page .ctc-cta__copy{max-width:calc(60cqw - 26px)}.ctc-page .ctc-cta__bg{width:40%}.ctc-page .ctc-cta .ctc-btns{flex-wrap:nowrap;gap:8px}.ctc-page .ctc-cta .ctc-btn{padding:10px;gap:7px;font-size:13.5px!important}}
@container ctc (min-width:900px){.ctc-page .ctc-cta__bg{width:49%}.ctc-page .ctc-cta .ctc-btns{gap:10px}.ctc-page .ctc-cta .ctc-btn{padding:10px 22px;gap:10px;font-size:15px!important}}
@container ctc (max-width:639px){.ctc-page .ctc-cta__bg{display:none}}
@container ctc (min-width:760px){
.ctc-page .ctc-flow{grid-template-columns:minmax(0,1fr) 30px minmax(0,1fr) 30px minmax(0,1fr);gap:6px}
.ctc-page .ctc-flow__arr svg{transform:none}
.ctc-page .ctc-mods,.ctc-page .ctc-courses,.ctc-page .ctc-revs{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-mods>:last-child{grid-column:2}
.ctc-page .ctc-mods:has(>:nth-child(10):last-child)>:last-child{grid-column:2}
.ctc-page .ctc-trust{grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.ctc-page .ctc-trust>div{gap:12px}
.ctc-page .ctc-trust>div+div{padding-left:16px;border-left:1px solid rgba(255,255,255,.4)}
.ctc-page .ctc-aud{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-aud .ctc-img{grid-column:1/-1;aspect-ratio:5/2}
.ctc-page .ctc-faqs{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-revs{grid-template-rows:auto 1fr auto}
.ctc-page .ctc-review{grid-row:span 3;grid-template-rows:subgrid;row-gap:0}
.ctc-page .ctc-revs{row-gap:0}
}
@container ctc (min-width:900px){
.ctc-page .ctc-hero__grid{grid-template-columns:53% 47%;align-items:stretch}
.ctc-page .ctc-hero__copy{padding:60px 22px 60px max(44px,calc((100cqw - 1180px)/2))}
.ctc-page .ctc-hero .ctc-btns,.ctc-page .ctc-cta .ctc-btns{flex-wrap:nowrap}
.ctc-page .ctc-hero__photo .ctc-img{aspect-ratio:auto}
.ctc-page .ctc-s-glance .ctc-split{grid-template-columns:46fr 54fr;gap:28px;align-items:center}
.ctc-page .ctc-s-glance .ctc-h2{font-size:clamp(26px,2.9cqw,34px)!important}
.ctc-page .ctc-s-glance .ctc-mapw{max-width:570px}
.ctc-page .ctc-s-why .ctc-split{grid-template-columns:46fr 54fr;gap:28px}
.ctc-page .ctc-split--l{grid-template-columns:34fr 66fr}
.ctc-page .ctc-split--r{grid-template-columns:66fr 34fr}
.ctc-page .ctc-split--l>.ctc-img,.ctc-page .ctc-split--r>.ctc-img{aspect-ratio:auto;min-height:100%}
.ctc-page .ctc-split--r>.ctc-img{order:2}
.ctc-page .ctc-mods{grid-template-columns:repeat(5,minmax(0,1fr))}
.ctc-page .ctc-mods>:last-child,.ctc-page .ctc-mods:has(>:nth-child(10):last-child)>:last-child{grid-column:auto}
.ctc-page .ctc-module{flex-direction:column;align-items:flex-start;gap:12px;padding:16px}
.ctc-page .ctc-prices{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-flowc--5{grid-template-columns:repeat(5,minmax(0,1fr));column-gap:10px}
.ctc-page .ctc-flowc--5 .ctc-fs{display:flex;flex-direction:column;align-items:stretch;padding:0}
.ctc-page .ctc-flowc--5 .ctc-fs::before{display:none}
.ctc-page .ctc-flowc--5 .ctc-fs__i{flex:none;width:calc(100% + 18px);height:66px;margin-right:-18px;padding-left:14px;border-radius:0;gap:12px;flex-direction:row-reverse;background:color-mix(in srgb,var(--c) 90%,#06222b);box-shadow:none;clip-path:polygon(0 0,calc(100% - 18px) 0,100% 50%,calc(100% - 18px) 100%,0 100%,18px 50%)}
.ctc-page .ctc-flowc--5 .ctc-fs:first-child .ctc-fs__i{padding-left:0;clip-path:polygon(0 0,calc(100% - 18px) 0,100% 50%,calc(100% - 18px) 100%,0 100%);border-top-left-radius:6px}
.ctc-page .ctc-flowc--5 .ctc-fs:last-child .ctc-fs__i{width:100%;margin-right:0;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,18px 50%);border-top-right-radius:6px}
.ctc-page .ctc-flowc--5 .ctc-fs__i svg{width:32px;height:32px}
.ctc-page .ctc-flowc--5 .ctc-fs__i b{position:static;min-width:0;padding:0;border:0;background:none;color:#fff;font:700 22px/1 var(--hf)}
.ctc-page .ctc-flowc--5 .ctc-fs__b{flex:1;border-top:0;border-radius:0 0 4px 4px;padding:18px 16px 20px;text-align:center}
.ctc-page .ctc-flowc--5 .ctc-fs__b p{margin-top:8px}
.ctc-page .ctc-days{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-cta__copy{max-width:calc(51cqw - max(44px,(100cqw - 1180px)/2) - 18px)}
.ctc-page .ctc-trust{padding:24px max(44px,calc((100cqw - 1180px)/2))}
.ctc-page .ctc-enq{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);align-items:stretch}
.ctc-page .ctc-loc{grid-template-columns:minmax(0,1fr) 38%;gap:20px;align-items:center}
.ctc-page .ctc-loc .ctc-top{margin-bottom:20px}
.ctc-page .ctc-fgrid{grid-template-columns:1.35fr 1fr 1.1fr 1.25fr;gap:0}
.ctc-page .ctc-fgcol{padding:0 26px;border-left:1px solid #e3e9e8}
.ctc-page .ctc-fgcol:first-child{padding-left:0;border-left:0}
.ctc-page .ctc-fgcol:last-child{padding-right:0}
}
@container ctc (min-width:1000px){
.ctc-page .ctc-facts{grid-template-columns:.78fr 1fr 1fr 1.24fr;column-gap:0}
.ctc-page .ctc-fact,.ctc-page .ctc-fact:nth-child(3){gap:10px;margin:8px 0;padding:6px 0 6px 16px;border-bottom:0;border-left:1px solid #dfe7e6}
.ctc-page .ctc-fact:first-child{padding-left:0;border-left:0}
.ctc-page .ctc-fact>svg{width:32px;height:32px}
}
@container ctc (min-width:1240px){
.ctc-page .ctc-facts{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-fact,.ctc-page .ctc-fact:nth-child(3){gap:14px;padding-left:24px}
.ctc-page .ctc-fact:first-child{padding-left:0}
.ctc-page .ctc-fact>svg{width:36px;height:36px}
}
@container ctc (min-width:1060px){
.ctc-page .ctc-aud{grid-template-columns:28fr 34fr 38fr}
.ctc-page .ctc-aud .ctc-img{grid-column:auto;aspect-ratio:auto;min-height:100%}
.ctc-page .ctc-res{grid-template-columns:repeat(6,minmax(0,1fr))}
.ctc-page .ctc-res>*{grid-column:span 2}
.ctc-page .ctc-res>:nth-child(n+4),.ctc-page .ctc-res>:last-child{grid-column:span 3}
}
@container ctcm (min-width:400px){.ctc-page .ctc-nodes{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container ctcm (min-width:455px){
.ctc-page .ctc-mm{aspect-ratio:495/295}
.ctc-page .ctc-mm>svg{display:block;position:absolute;inset:0;overflow:visible}
.ctc-page .ctc-hub{position:absolute;left:35.35%;top:28.1%;width:28.3%;height:auto;aspect-ratio:1;margin:0;z-index:2;padding:8px}
.ctc-page .ctc-hub svg{width:clamp(32px,8.4cqw,48px);height:auto;margin-bottom:5px}
.ctc-page .ctc-hub b{font-size:clamp(13px,2.8cqw,17px)}
.ctc-page .ctc-hub span{margin-top:4px;line-height:1.2;font-size:clamp(12px,2.1cqw,13px)}
.ctc-page .ctc-nodes{display:block}
.ctc-page .ctc-node{position:absolute;left:calc(var(--x)/495*100%);top:calc(var(--y)/295*100%);width:calc(var(--w)/495*100%);height:calc(58/295*100%);min-height:0;justify-content:center;padding:0 6px;gap:clamp(7px,1.8cqw,12px);font-size:clamp(12px,2.55cqw,16px)}
.ctc-page .ctc-node i{width:clamp(28px,6.6cqw,42px);height:clamp(28px,6.6cqw,42px)}
}
/* ---- decoration on wide screens only (not downloaded on phones) */
@media (min-width:1024px){
.ctc-page .ctc-hero__copy{background:#12495c url(@@UP@@2026/11/knowles-21st-century-skills-training-new-zealand-hero.webp) no-repeat 0 62%/200% auto}
.ctc-page .ctc-hero__copy::after{display:none}
.ctc-page .ctc-aside::after{content:"";position:absolute;left:0;right:0;bottom:0;height:190px;z-index:0;pointer-events:none;background:url(@@UP@@2026/11/knowles-new-zealand-dark-lake-snowy-peaks-stand-in.webp) no-repeat 50% 100%/cover;-webkit-mask-image:linear-gradient(180deg,transparent,#000 60%);mask-image:linear-gradient(180deg,transparent,#000 60%)}
.ctc-page .ctc-mt::after{aspect-ratio:2048/302;background:var(--mt) no-repeat center bottom/100% auto;mix-blend-mode:multiply;-webkit-mask-image:linear-gradient(180deg,transparent,#000 22%);mask-image:linear-gradient(180deg,transparent,#000 22%)}
.ctc-page .ctc-s-glance{--mt:url(@@UP@@2026/11/knowles-new-zealand-pale-mountains-band-1-stand-in.webp)}
.ctc-page .ctc-s-outcomes{--mt:url(@@UP@@2026/11/knowles-new-zealand-pale-mountains-band-2-stand-in.webp)}
.ctc-page .ctc-s-learn{--mt:url(@@UP@@2026/11/knowles-new-zealand-pale-mountains-band-2-stand-in.webp)}
.ctc-page .ctc-s-prereq{--mt:url(@@UP@@2026/11/knowles-new-zealand-pale-mountains-band-1-stand-in.webp)}
.ctc-page .ctc-s-resources{--mt:url(@@UP@@2026/11/knowles-new-zealand-pale-mountains-band-1-stand-in.webp)}
.ctc-page .ctc-s-locations{--mt:url(@@UP@@2026/11/knowles-new-zealand-pale-mountains-band-2-stand-in.webp)}
.ctc-page .ctc-mt--flip::after{transform:scaleX(-1)}
.ctc-page .ctc-mt>.ctc-wrap{padding-bottom:14px}
.ctc-page .ctc-s-outcomes>.ctc-wrap{padding-bottom:110px}
.ctc-page .ctc-s-why::after{content:"";position:absolute;left:0;bottom:0;width:clamp(420px,46%,760px);aspect-ratio:1116/486;pointer-events:none;background:url(@@UP@@2026/11/knowles-new-zealand-misty-mountains-forest-stand-in.webp) no-repeat left bottom/100% auto;-webkit-mask-image:linear-gradient(90deg,#000 62%,transparent),linear-gradient(0deg,#000 62%,transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,#000 62%,transparent),linear-gradient(0deg,#000 62%,transparent);mask-composite:intersect}
.ctc-page .ctc-s-curriculum::after{content:"";position:absolute;left:0;right:0;bottom:0;height:clamp(140px,14cqw,240px);pointer-events:none;background:url(@@UP@@2026/11/knowles-new-zealand-lake-mountains-forest-dark-stand-in.webp) no-repeat center bottom/cover;-webkit-mask-image:linear-gradient(180deg,transparent,#000 40%);mask-image:linear-gradient(180deg,transparent,#000 40%)}
.ctc-page .ctc-s-choose>.ctc-wrap{padding-bottom:30px}
}
@container ctc (min-width:900px){.ctc-page .ctc-foot .ctc-hand{margin-right:-30px}.ctc-page .ctc-aside{padding-bottom:20px}.ctc-page .ctc-aside .ctc-hand{display:block;position:static;align-self:flex-end;color:#fff;margin:30px 4px 6px 0}}
@media (max-width:1023px){.ctc-page .ctc-hand{display:none}.ctc-page .ctc-foot .ctc-hand{display:block}}
@container ctc (max-width:899px){.ctc-page .ctc-mt .ctc-hand{display:none}}
.ctc-page .ctc-steps::before{content:"";position:absolute;left:calc(50% - 50cqw);width:100cqw;top:-34px;height:clamp(150px,10cqw,160px);z-index:-1;pointer-events:none;background:@@RANGE@@ no-repeat center/100% 100%;-webkit-mask-image:linear-gradient(180deg,transparent,#000 30%);mask-image:linear-gradient(180deg,transparent,#000 30%)}
@container ctc (max-width:639px){.ctc-page .ctc-steps::before{display:none}}
/* ---- phones */
.ctc-page .ctc-lowhide{display:block}
@media (max-width:767px){.ctc-page .ctc-lowhide{display:none!important}}
@container ctc (max-width:767px){
.ctc-page .ctc-section{padding:48px 0}
.ctc-page .ctc-wrap{padding:0 20px}
.ctc-page .ctc-hero__copy{padding:48px 20px}
.ctc-page .ctc-head{padding-left:18px}
.ctc-page .ctc-note{margin:0 0 0 19px}
.ctc-page .ctc-answer,.ctc-page .ctc-note--go{padding-left:19px;margin-left:0}
.ctc-page .ctc-note--go{margin-top:18px}
.ctc-page .ctc-dark .ctc-top .ctc-note::before{background:#fff}
.ctc-page .ctc-cta .ctc-wrap{padding-top:48px}
.ctc-page .ctc-trust{padding-left:20px;padding-right:20px}
.ctc-page .ctc-fcard{padding:20px 16px}
.ctc-page .ctc-aside{padding:24px 18px}
}
@container ctc (max-width:520px){
.ctc-page .ctc-btns .ctc-btn,.ctc-page .ctc-band .ctc-btn{width:100%}
.ctc-page .ctc-band .ctc-btns{width:100%}
.ctc-page .ctc-foot{flex-wrap:wrap}
.ctc-page .ctc-review figcaption{align-items:flex-start;flex-direction:column;gap:10px}
}
@media (prefers-reduced-motion:reduce){.ctc-page .ctc-hover,.ctc-page .ctc-btn{transition:none}.ctc-page .ctc-btn:hover{transform:none}}
"""

H = []
BTNS = btn("#ctc-enquire", BUTTONS["enquire"]) + btn(HUB, BUTTONS["hub"], "line")
CSS = (ks.base_css(X, D["VARS"], ROT, ("Inter", "Plus Jakarta Sans")) + CSS).replace("@@UP@@", UP).replace("@@PEAKS@@", PEAKS).replace("@@RANGE@@", RANGE)

# ---------------------------------------------------------------- 1 hero
h = F["hero"]
facts = [("cal", "g"), ("users2", "bl"), ("target", "go"), ("pin", "g")]
H.append(f'''<section id="ctc-hero" class="ctc-hero"><div class="ctc-hero__grid"><div class="ctc-hero__copy">
<p class="ctc-eyebrow">{h["label"]}</p><h1>{E(c["course"])} Training Course in {COUNTRY}</h1>
<p class="ctc-hero__sub">{E(c["hero"]["subtitle"])}</p><p class="ctc-hero__lead">{E(c["hero"]["description"])}</p>
<div class="ctc-btns">{BTNS}</div></div>
<div class="ctc-hero__photo">{photo("IMG-01", hero=True, pos="50% 30%")}<p class="ctc-call ctc-lowhide">{fern()}Capability today. Opportunities tomorrow.</p></div></div>
<div style="background:#fff"><div class="ctc-wrap ctc-facts">{"".join(f'<div class="ctc-fact c-{k}">{I(i)}<div><b>{R(x["title"])}</b><span>{R(x["line"])}</span></div></div>' for (i, k), x in zip(facts, h["facts"]))}</div></div>
</section>''')

# ---------------------------------------------------------------- 2 glance
g = c["glance"]
nodes = [("bulb", "Critical<br>Thinking", "#2f7d61", 64, 0, 140), ("chat", "Communication", "#2470a6", 280, 0, 165), ("users", "Collaboration", "#cf6a3a", 18, 77, 141),
         ("arrows", "Adaptability", "#c9913a", 343, 77, 147), ("laptop", "Digital Fluency", "#298791", 0, 160, 153), ("chip", "AI Awareness", "#6d599b", 337, 158, 158),
         ("palette", "Creativity", "#c8374f", 55, 236, 149), ("scales", "Ethical Judgement", "#2e7d61", 288, 238, 176)]
mind = (f'<div class="ctc-mapw"><div class="ctc-mm">{I("lines")}<div class="ctc-hub">{I("peaks")}<b>Future Ready People</b><span>Skills for a Stronger<br>New Zealand</span></div>'
        '<div class="ctc-nodes">' + "".join(f'<div class="ctc-node ctc-hover" style="--c:{k};--x:{x};--y:{y};--w:{w}"><i>{I(i)}</i>{t}</div>' for i, t, k, x, y, w in nodes) + "</div></div></div>")
gf = [("target", g["facts"]["focus"]), ("users", g["facts"]["designed_for"]), ("chart", g["facts"]["outcomes"])]
sec("glance", "ctc-white ctc-mt", f'''<div class="ctc-split"><div>{head(F["glance"]["label"], E(g["heading"]), E(g["intro"]))}<p class="ctc-answer">{E(g["answer"])}</p><p class="ctc-note ctc-note--go">Relevant skills. Real workplace impact.</p></div>{mind}</div>
<div class="ctc-grid2 ctc-g3 ctc-gfacts">{"".join(card(i, n, E(t), k) for k, ((i, t), n) in enumerate(zip(gf, F["glance"]["fact_names"])))}</div>''')

# ---------------------------------------------------------------- 3 why
w = c["why"]
WIC = {"flag": "flag", "laptop": "laptop", "users": "users", "layers": "network"}
sec("why", "ctc-pale", f'''<div class="ctc-split"><div>{head("Why it matters in " + COUNTRY, E(w["heading"]), E(w["intro"]))}</div>
<ul class="ctc-panel">{"".join(f'<li class="{rot(i)}{" is-goal" if p["national_goal"] else ""}">{ic(WIC[p["icon"]])}<div><h3>{E(p["title"])}</h3><p>{E(p["line"])}</p></div></li>' for i, p in enumerate(w["points"]))}</ul></div>''')

# ---------------------------------------------------------------- 4 challenges → skills → outcomes
ch = c["challenges"]
def fcol(k, title, items, icons_, colors):
    return (f'<div class="ctc-fcol ctc-fcol--{k}"><h3>{title}</h3><ul>' + "".join(f'<li class="c-{q}">{ic(i)}{E(t)}</li>' for t, i, q in zip(items, icons_, colors)) + "</ul></div>")
fa = f'<div class="ctc-flow__arr">{I("arrow")}</div>'
sec("challenges", "ctc-white", f'''{head("Real-world impact", E(ch["heading"]), E(ch["intro"]))}
<div class="ctc-flow">{fcol(0, "Common challenges", ch["challenges"], ["doc", "users", "bolt", "laptop", "question"], ["rs", "rd", "bl", "pu", "g"])}{fa}{fcol(1, "Skills that bridge them", ch["skills"], ["head", "chat", "users", "gears", "chip", "palette"], ["bl", "pu", "g", "go", "tl", "rs"])}{fa}{fcol(2, "Business outcomes", ch["outcomes"], ["target", "handshake", "chart", "monitor", "star"], ["g", "go", "bl", "tl", "pu"])}</div>''')

# ---------------------------------------------------------------- 5 outcomes
o = c["outcomes"]
IC = {"search": "search", "chat": "chat", "users": "users", "arrows": "compass", "laptop": "laptop", "bulb": "bulb"}
sec("outcomes", "ctc-pale ctc-mt ctc-mt--flip", f'''{head("Learning outcomes", E(o["heading"]), E(o["intro"]), "Practical skills. Real workplace impact.")}
<div class="ctc-grid2 ctc-g3">{"".join(card(IC[x["icon"]], E(x["title"]), E(x["line"]), i) for i, x in enumerate(o["items"]))}</div>''',
    hand(["Stronger people", "Brighter New Zealand"], "right:4%;bottom:74px;color:var(--n)"))

# ---------------------------------------------------------------- 6 apply
a = c["apply"]
AIC = {"users": "users", "doc": "clipboard", "chat": "chatline", "refresh": "refresh", "monitor": "chip", "chart": "chart", "bulb": "bulb", "network": "network"}
sec("apply", "ctc-sky", f'''{head("Workplace application", E(a["heading"]), E(a["intro"]), "Everyday situations, practical skills")}
<div class="ctc-split ctc-split--l">{photo("IMG-02", pos="60% 10%")}<ul class="ctc-areas">{"".join(f'<li class="ctc-card ctc-hover {rot(i)}">{ic(AIC[x["icon"]])}<b>{E(x["label"])}</b></li>' for i, x in enumerate(a["areas"]))}</ul></div>''')

# ---------------------------------------------------------------- 7 framework
fw = c["framework"]
sec("framework", "ctc-white", f'''{head(E(fw["label"]), E(fw["heading"]), E(fw["intro"]), "From foundation to real impact")}
<ol class="ctc-steps">{"".join(f'<li class="ctc-step {k}">{ic(i)}' + (f'<span class="ctc-arr">{I("arrow")}</span>' if n < 4 else "") + f'<div><small>{n + 1:02d}</small><h3>{E(b["name"])}</h3><p>{E(b["line"])}</p></div></li>' for n, (b, i, k) in enumerate(zip(fw["blocks"], ["binoculars", "chart", "users", "gear", "plane"], ["c-g", "c-bl", "c-go", "c-pu", "c-tl"])))}</ol>''')

# ---------------------------------------------------------------- 8 curriculum
cu, cb = c["curriculum"], F["curriculum_band"]
MOD_ICONS = ["person", "chat", "users", "bulb", "palette", "refresh", "laptop", "wrench", "scales", "target"]
assert len(cu["modules"]) == 10
sec("curriculum", "ctc-dark", f'''{head("Course curriculum", E(cu["heading"]), E(cu["intro"]), "People capability for a brighter tomorrow")}
<ol class="ctc-mods">{"".join(f'<li class="ctc-module ctc-hover {rot(i)}" data-module="{E(m)}">{ic(MOD_ICONS[i])}<div><small>{i + 1:02d}</small><h3>{E(m)}</h3></div></li>' for i, m in enumerate(cu["modules"]))}</ol>
{band("cal", cb["heading"], cb["line"], btn("#ctc-agenda", cb["button"]))}
<div class="ctc-foot"><p class="ctc-foot__c">{fern()}<span><span>Capability today.</span> <span>Opportunities tomorrow.</span></span></p>{lines("ctc-hand", ["A more capable", "New Zealand"])}</div>''')

# ---------------------------------------------------------------- 9 scenarios
sc = c["scenarios"]
sec("scenarios", "ctc-pale", f'''{head("Real workplace scenarios", E(sc["heading"]), E(sc["intro"]), "Real people. Real situations.")}
<div class="ctc-split ctc-split--r">{photo("IMG-03", pos="50% 30%")}<div class="ctc-grid2 ctc-g2">{"".join(f'<div class="ctc-card ctc-hover ctc-scen {rot(i)}"><span class="ctc-scen__city">{I("pin")}{E(x["city"])}</span><h3>{E(x["title"])}</h3><p>{E(x["line"])}</p><p class="ctc-scen__s">{I("tick")}{E(x["skill"])}</p></div>' for i, x in enumerate(sc["cards"]))}</div></div>''')

# ---------------------------------------------------------------- 10 choose
cho = F["choose"]
sec("choose", "ctc-dark", f'''{head("Why choose this course", R(cho["heading"]), R(cho["intro"][0]), "Practical. Relevant. People-focused.")}
<div class="ctc-grid2 ctc-g3">{"".join(card(i, R(x["title"]), R(x["line"]), k) for k, (x, i) in enumerate(zip(cho["reasons"], ["pin", "wrench", "chart", "star", "users", "handshake"])))}</div>
<div class="ctc-foot" style="margin-top:44px"><p class="ctc-tagl"><b>{E(c["hero"]["subtitle"])}</b>A more capable New Zealand</p></div>''',
    photo("IMG-04", "ctc-choose__bg", pos="50% 100%"))

# ---------------------------------------------------------------- 11 audience
au = F["audience"]
sec("audience", "ctc-white", f'''{head("Who should attend", au["heading"], R(au["intro"]), "Different roles. A stronger organisation.")}
<div class="ctc-aud">{photo("IMG-05", pos="10% 8%")}<div class="ctc-box ctc-box--a"><h3>Ideal for</h3><ul>{"".join(f'<li class="{rot(i)}">{ic(n)}{E(t)}</li>' for i, (t, n) in enumerate(zip(au["ideal_for"], ["manager", "person", "star", "cap", "users"])))}</ul></div>
<div class="ctc-box ctc-box--b"><h3>{au["consider_label"]}</h3><ul>{"".join(f'<li class="c-g">{ic("tick")}{E(t)}</li>' for t in c["audience"]["goals"])}</ul></div></div>
<div class="ctc-cls">{I("users")}<span>Minimum 1 participant</span><span>Maximum 25 participants</span><p>Run this course for your team, department or across your organisation.</p></div>
{band("question", au["band"]["heading"], au["band"]["line"], btn("#ctc-enquire", au["band"]["help"]) + btn(HUB, au["band"]["hub"], "out"))}''')

# ---------------------------------------------------------------- 12 prereq
pr = F["prereq"]
sec("prereq", "ctc-sky ctc-mt ctc-mt--flip", f'''{head("Prerequisites and experience level", pr["heading"], pr["intro"], "Accessible and practical")}
<div class="ctc-pre">{"".join(f'<div class="c-{k}">{ic(i)}<div><h3>{x["title"]}</h3><p>{x["line"]}</p></div></div>' for x, i, k in zip(pr["points"], ["cap", "chart", "users"], ["g", "bl", "go"]))}</div>
<div class="ctc-mint">{I("book")}<p><strong>This is a broad workplace capability course,</strong> not specialist technical training. It helps individuals and teams build the human, digital and thinking skills needed to thrive in today's and tomorrow's workplaces.</p></div>''')

# ---------------------------------------------------------------- 13 assess
s_ = F["assess"]
sec("assess", "ctc-white", f'''{head("Assessment and learning diagnostic", s_["heading"], s_["intro"])}
<div class="ctc-split ctc-split--l">{photo("IMG-06", pos="8% 25%")}<ol class="ctc-flowc ctc-flowc--4">{steps(s_["steps"], ["clipboard", "search", "sliders", "chart"])}</ol></div>''')

# ---------------------------------------------------------------- 14 local
sec("local", "ctc-pale", f'''{head("Adapting the programme for New Zealand", LOCAL["heading"], LOCAL["intro"])}
<div class="ctc-split ctc-split--r">{photo("IMG-07", pos="0% 25%")}<ul class="ctc-panel">{"".join(f'<li class="{rot(i)}">{ic(n)}<div><h3>{t}</h3><p>{l}</p></div></li>' for i, (n, t, l) in enumerate(LOCAL["points"]))}</ul></div>''')

# ---------------------------------------------------------------- 15 custom
cs = F["custom"]
sec("custom", "ctc-white", f'''{head("Course customisation", cs["heading"], cs["intro"], "Flexible and relevant")}
<ul class="ctc-opts">{"".join(f'<li class="{rot(i)}">{ic(n)}<div><h3>{x["title"]}</h3><p>{x["line"]}</p></div></li>' for i, (x, n) in enumerate(zip(cs["options"], ["target", "building", "users", "monitor", "sliders", "handshake"])))}</ul>
{band("gears", cs["banner"]["heading"], "Design training around your people, priorities and workplace.", btn(CUSTOM, cs["banner"]["button"]))}''')

# ---------------------------------------------------------------- 16 formats
fm = F["formats"]
sec("formats", "ctc-pale", f'''{head("Choose your training format", fm["heading"], fm["intro"])}
<div class="ctc-split ctc-split--r">{photo("IMG-08", pos="50% 15%")}<div class="ctc-fmts">{"".join(f'<div class="ctc-fmt ctc-fmt--{i} ctc-hover c-{k}">{ic(n)}<div><h3>{x["title"]}</h3><p>{R(x["line"])}</p></div></div>' for i, (x, n, k) in enumerate(zip(fm["formats"], ["building", "laptop", "cal", "users"], ["g", "bl", "go", "pu"])))}</div></div>''')

# ---------------------------------------------------------------- 17 learn
le = F["learn"]
sec("learn", "ctc-white ctc-mt", f'''{head("How participants learn", le["heading"], le["intro"], "Learning by doing, not just listening")}
<ol class="ctc-flowc ctc-flowc--5">{steps(le["steps"], ["play", "users", "gear", "search", "flag"])}</ol>''')

# ---------------------------------------------------------------- 18 agenda
ag = F["agenda"]
def mins(t): return int(t[:2]) * 60 + int(t[3:])
def rows(d):
    out = []
    for x in d["sessions"]:
        m = x.get("module")
        i, k = (MOD_ICONS[m - 1], rot(m - 1)) if m else (("users", "c-g") if x["start"] == "09:00" else ("clipboard", "c-bl"))
        out.append((mins(x["start"]), f'<div class="ctc-row {k}" data-session="{E(x["name"])}"><time>{x["start"]} – {x["end"]}</time><div>{ic(i)}<div>' + (f"<small>Module {m}</small>" if m else "") + f'<b>{E(x["name"])}</b></div></div></div>'))
    for b in ag["breaks"]:
        out.append((mins(b["start"]), f'<div class="ctc-row ctc-row--brk" data-break="{b["name"]}"><time>{b["start"]} – {b["end"]}</time><div>{ic("fork" if "Lunch" in b["name"] else "cup")}<b>{b["name"]}</b></div></div>'))
    return "".join(r for _, r in sorted(out))
def day(n, d):
    return (f'<div class="ctc-day"><div class="ctc-day__b"><span>{I("cal")}</span><div><h3>Day {n}</h3><p>{E(d["title"])}</p></div></div>'
            f'<div class="ctc-row ctc-row--h"><div>Time</div><div>Session</div></div>{rows(d)}</div>')
assert [x["name"] for d in ("day1", "day2") for x in c["agenda"][d]["sessions"] if "module" in x] == cu["modules"]
sec("agenda", "ctc-sky", f'''{head("Two-day course agenda", ag["heading"], R(ag["intro"]), "A practical, interactive learning experience")}
<div class="ctc-days">{day(1, c["agenda"]["day1"])}{day(2, c["agenda"]["day2"])}</div>
<div class="ctc-mint">{I("pin")}<p>{R(ag["group_and_venue"])}</p></div>''')

# ---------------------------------------------------------------- 19 resources
re_ = F["resources"]
sec("resources", "ctc-pale ctc-mt ctc-mt--flip", f'''{head("Participant resources", re_["heading"], re_["intro"], "Practical resources for real-world application")}
<div class="ctc-split ctc-split--r">{photo("IMG-09", pos="45% 5%")}<div class="ctc-res">{"".join(card(n, x["title"], x["line"], i) for i, (x, n) in enumerate(zip(re_["items"], ["book", "clipboard", "laptop", "doc", "cert"])))}</div></div>''')

# ---------------------------------------------------------------- 20 pricing
p = F["pricing"]
units = ["per session", "per participant", "per participant", "per participant"]
sec("pricing", "ctc-sky", f'''{head("Pricing and investment", p["heading"], p["intro"], "Flexible options for your team")}
<div class="ctc-prices">{"".join(f'<div class="ctc-card ctc-hover ctc-price c-{k}"><div class="ctc-price__t">{ic(i)}<h3>{n}</h3></div><p class="ctc-price__l">{l}</p><p class="ctc-price__p"><b>SGD {v}</b><span>{u}</span></p>{btn("#ctc-enquire", "Enquire now")}</div>' for n, l, v, u, i, k in zip(p["formats"], p["lines"], PRICES, units, ["users", "board", "clock", "cal"], ["g", "bl", "or", "pu"]))}</div>
{band("percent", "Team discounts", p["discounts"], btn("#ctc-enquire", "Request a quote", "out"))}''')

# ---------------------------------------------------------------- 21 evidence
sec("evidence", "ctc-white", f'''{head("Our track record", EVIDENCE["heading"], EVIDENCE["intro"])}
<div class="ctc-split ctc-split--l">{photo("IMG-10", pos="45% 60%")}<div class="ctc-grid2 ctc-g2">{"".join(card(n, x["title"], x["line"], i) for i, (x, n) in enumerate(zip(F["evidence"]["points"], ["star", "wrench", "chart", "handshake"])))}</div></div>''')

# ---------------------------------------------------------------- 22 reviews (real, word for word)
def review(r, k):
    if not r.get("logo"): raise SystemExit("review without a logo")
    return (f'<figure class="ctc-card ctc-hover ctc-review c-{k}"><span>{I("quote")}</span><blockquote>“{E(r["quote"])}”</blockquote>'
            f'<figcaption><img src="{UP}{r["logo"]}" alt="{E(r["company"])} logo" loading="lazy" decoding="async"><cite><b>{E(r["company"])}</b><span>{E(r["course"])}</span><span>{E(r["date"])}</span></cite></figcaption></figure>')
sec("reviews", "ctc-pale", f'''{head("In their own words", "What participants tell us", "Feedback from organisations that have trained with Knowles, word for word. Read more on our " + kb.ext(REVIEWS, "reviews page") + ".")}
<div class="ctc-revs">{"".join(review(r, k) for r, k in zip(c["reviews"]["items"], ["bl", "tl", "go"]))}</div>''')

# ---------------------------------------------------------------- 23 faq (3 course + 7 fixed)
fq = [(x["q"], x["a"]) for x in c["faq"]["course_answers"]] + [(R(x["q"]), R(x["a"])) for x in F["faq_fixed"]]
def faq(n, q, an):
    return (f'<details class="ctc-faq {rot(n - 1)}" name="ctc-faq"><summary><b>{n}</b><span>{E(q)}</span>{I("chev")}</summary><div class="ctc-faq__a"><p>{E(an)}</p></div></details>')
sec("faq", "ctc-sky", f'''{head("Frequently asked questions", E(c["faq"]["heading"]), E(c["faq"]["intro"]), "Straight answers")}
<div class="ctc-faqs"><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5))}</div><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5, 10))}</div></div>''')

# ---------------------------------------------------------------- 24 top 6 categories
co = F["courses"]
def course(i, name, u):
    icon, line = TOP6_LOOK[name]
    src, mid, w_, h_, alt_ = TOP6_PHOTO[name]
    pic = (f'<span class="ctc-course__p ctc-lowhide"><picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img src="{UP}{src}" alt="{E(alt_)}" data-media="{mid}" width="{w_}" height="{h_}" loading="lazy" decoding="async"></picture></span>')
    return (f'<a class="ctc-card ctc-hover ctc-course {rot(i)}" href="{SITE}{u}" target="_blank" rel="noopener">{pic}{ic(icon)}<div><h3>{name}</h3><p>{line}</p></div></a>')
sec("courses", "ctc-white", f'''{head("Top 6 corporate training courses", co["heading"], R(co["intro"]))}
<div class="ctc-courses">{"".join(course(i, n.strip(), u) for i, (n, u) in enumerate(TOP6))}</div>
{band("book", "Looking for something else?", f"Browse every corporate training course we deliver in {COUNTRY}.", btn(HUB, co["button"]))}''')

# ---------------------------------------------------------------- 25 locations (accurate map)
K = 48.0
xy, _cx = kb.projection(166.0, -34.2, K, -40.84)
def path(rings):
    out = []
    for r in rings:
        pts = [tuple(round(v) for v in xy(*q)) for q in r]
        if len({*pts}) < 4: continue
        (px, py), s = pts[0], [f"M{pts[0][0]} {pts[0][1]}l"]
        for x, y in pts[1:]:
            if (x, y) == (px, py): continue
            s.append(f"{x - px},{y - py} "); px, py = x, y
        out.append("".join(s).strip() + "z")
    return "".join(out)
pins = []
for key, name, col, side in PLACES:
    x, y = xy(*MAP["places"][key])
    tx, anc = (x + 11, "start") if side == "r" else (x - 11, "end")
    pins.append(f'<g class="ctc-pin" data-city="{name}"><path d="M{x:.0f} {y:.0f}c-5-7-8-11-8-16a8 8 0 0 1 16 0c0 5-3 9-8 16z" fill="var(--{col})" stroke="#fff" stroke-width="1.5"/>'
                f'<circle cx="{x:.0f}" cy="{y - 16:.0f}" r="3" fill="#fff"/><text x="{tx:.0f}" y="{y - 10:.0f}" text-anchor="{anc}">{name}</text></g>')
svg = (f'<svg viewBox="0 0 530 640" role="img" aria-label="Map of {COUNTRY} showing {", ".join(CITIES)}">'
       f'<path d="{path(MAP["country"])}" fill="#b5d0de"/>' + "".join(pins) + "</svg>")
sec("locations", "ctc-pale ctc-mt", f'''<div class="ctc-split ctc-loc"><div>{head("Nationwide delivery", LOCATIONS["heading"], LOCATIONS["intro"], "Onsite, at a venue or live online")}
<ul class="ctc-regs">{"".join(f'<li class="c-{k}">{ic(n)}<div><h3>{ttl}</h3><p>{"".join(f"<span>{x}</span>" for x in l)}</p></div></li>' for n, k, ttl, l in REGIONS)}</ul></div>
<div class="ctc-map">{svg}</div></div>''', hand(["A more capable", "New Zealand"], "right:max(3%,calc((100cqw - 1180px)/2 - 44px));top:40px"))

# ---------------------------------------------------------------- 26 cta
ct = c["cta"]
tr = [("people", "Develop your people", E(ct["point_course"])), ("chart", F["cta"]["points_fixed"]["2"], F["cta"]["point2_line"]),
      ("flag", "A stronger New Zealand", "Capable people help organisations nationwide move forward.")]
H.append(f'''<section id="ctc-cta" class="ctc-cta"><div class="ctc-cta__main">{photo("IMG-11", "ctc-cta__bg", pos="50% 0")}<div class="ctc-wrap"><div class="ctc-cta__copy"><div class="ctc-head"><p class="ctc-eyebrow">Take the next step</p><h2 class="ctc-h2">{E(ct["heading"])}</h2><p class="ctc-intro">{E(ct["intro"])}</p></div>
<div class="ctc-btns">{BTNS}</div></div></div></div>
<div class="ctc-trust">{"".join(f"<div>{I('users' if i == 'people' else i)}<div><b>{t}</b><span>{l}</span></div></div>" for i, t, l in tr)}</div></section>''')

# ---------------------------------------------------------------- 27 process
po = F["process"]
sec("process", "ctc-sky", f'''{head("From enquiry to delivery", po["heading"], po["intro"])}
<ol class="ctc-flowc ctc-flowc--5">{steps(po["steps"], ["chat", "users", "doc", "gear", "chart"])}</ol>''')

# ---------------------------------------------------------------- 28 enquire
en = F["enquire"]
HELP = ["Your team, its roles and its goals", "The number of participants", "Preferred format, dates and location", "Any skills or situations to focus on"]
pts = [("bolt", "Fast response", "We reply within 1 working day.", "g"), ("handshake", "No-obligation enquiry", "Get expert advice with no commitment.", "bl"),
       ("target", "Tailored to your objectives", "We'll recommend the best approach for your team's needs.", "rd")]
sec("enquire", "ctc-pale", f'''{head("Get in touch", en["heading"], R(en["intro"]), "We'll help you find the right solution")}
<div class="ctc-enq"><div class="ctc-fcard"><p class="ctc-eyebrow">Enquiry form</p><h3>Tell us your training requirements.</h3><p>We reply within one working day.</p>
<div class="ctc-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ctc-priv">We use your details only to respond to this enquiry. See our {kb.ext(SITE + "/privacy-policy/", "privacy policy")}.</p></div>
<div class="ctc-aside"><div><h3>When you enquire</h3><ul class="ctc-aside__p">{"".join(f'<li class="c-{k}">{ic(i)}<div><h4>{ttl}</h4><p>{l}</p></div></li>' for i, ttl, l, k in pts)}</ul></div>
<div class="ctc-aside__h"><h3>Helpful to include</h3><ul>{"".join(f"<li>{I('tick')}<span>{x}</span></li>" for x in HELP)}</ul></div>
<div><h3>Get in touch directly</h3><div class="ctc-aside__c"><a class="c-bl" href="mailto:contact@knowlesti.sg">{ic("mail")}<span><small>Email us</small><b>contact@knowlesti.sg</b></span></a><a class="c-g" href="tel:{PHONE.replace(" ", "")}">{ic("phone")}<span><small>Call us</small><b>{PHONE}</b></span></a></div></div>
{lines("ctc-hand", ["A more capable", "New Zealand"])}</div></div>''')

# ---------------------------------------------------------------- footer (shared/rules/footer.md)
quick = [("Home", SITE + "/"), ("Corporate Training Courses", HUB), ("Lunch Talks", TALKS), ("Customised Training", CUSTOM),
         ("About Us", SITE + "/about-us/"), ("Contact Us", CONTACT)]
H.append(f'''<footer id="ctc-footer" class="ctc-footer"><div class="ctc-wrap"><div class="ctc-fgrid">
<div class="ctc-fgcol"><a class="ctc-flogo" href="{SITE}/" target="_blank" rel="noopener" aria-label="Knowles Training Institute {COUNTRY} home (opens in a new tab)"><img src="{UP}2021/02/Knowles-Training-Institute-New-Zealand-logo.png" alt="" width="200" height="200" loading="lazy" decoding="async"><span><b>KNOWLES</b><span>Training Institute {COUNTRY}</span></span></a>
<p>Empowering organisations in {COUNTRY} with world-class corporate training solutions that build skills, drive performance and support business growth.</p>
<h3>Follow Us</h3><div class="ctc-social"><a href="https://www.linkedin.com/company/knowles-training-institute/" target="_blank" rel="noopener" aria-label="Knowles Training Institute on LinkedIn (opens in a new tab)">{I("linkedin")}</a><a href="https://www.facebook.com/KnowlesTrainingInstitute" target="_blank" rel="noopener" aria-label="Knowles Training Institute on Facebook (opens in a new tab)">{I("facebook")}</a></div></div>
<div class="ctc-fgcol"><h3>Quick Links</h3><ul>{"".join(f"<li>{kb.ext(u, t)}</li>" for t, u in quick)}</ul></div>
<div class="ctc-fgcol"><h3>Course Categories</h3><ul>{"".join(f"<li>{kb.ext(SITE + u, t.strip())}</li>" for t, u in FOOT)}</ul>{kb.ext(HUB, "View All Categories " + I("arrow"), "ctc-more")}</div>
<div class="ctc-fgcol"><h3>Contact Us</h3><ul><li>{I("mail")}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li><li>{I("globe")}{kb.ext(SITE + "/", "newzealand.knowlesti.com")}</li>
<li>{I("pin")}<span>Training delivered across {COUNTRY}, onsite or online</span></li><li>{I("clock")}<span>We reply in less than 1 working day</span></li></ul>{kb.ext(CONTACT, "Send an Enquiry " + I("arrow"), "ctc-more")}</div>
</div></div><div class="ctc-fbar">© {YEAR} Knowles Training Institute {COUNTRY}. All rights reserved.</div></footer>''')

H = [re.sub(r">[^<]*", lambda m: m.group(0).replace("'", "’"), x) for x in H]   # typographic apostrophes in text only
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Inter:wght@300;400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet">\n')
n = ks.write_page(OUT, X, re.sub(r"\n+", "\n", CSS), H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
