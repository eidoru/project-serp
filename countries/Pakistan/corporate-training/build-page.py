#!/usr/bin/env python3
"""Course page builder for pakistan.knowlesti.com (Corporate Training Courses).

Usage:  python3 -I countries/Pakistan/corporate-training/build-page.py [out.html]
        (default out: page-copy.html in this folder)

Reads three kinds of words (products/corporate-training/COURSE-PAGE.md → Where the words live):
  fixed       products/corporate-training/fixed-content.json   (every course page, every domain)
  per country the constants below (= countries/Pakistan/DOMAIN.md, decisions) + countries/Pakistan/map/pakistan-map.json
  per course  the *Course facts* JSON block at the end of section-map.md (this folder)
Look: DESIGN.md (this folder). Techniques (hero, map, reviews, FAQ, form, footer) from
countries/Pakistan/customized-corporate/build-page.py; the look is
this domain's course templates, not the Customized page. Spelling: UK (decision 4).
Markup contract: tools/ctc-browser-helpers.js → ctcCheck (ids ctc-*, .ctc-module, [data-session], [data-break],
.ctc-price, .ctc-review, .ctc-pin, details.ctc-faq, data-standin, data-placeholder, data-img).
Written 2026-11-20 (first course: 21st-century-skills)."""
import html, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "page-copy.html")
_m = re.search(r"^## Course facts.*?^```json\n(.*?)^```", open(os.path.join(HERE, "section-map.md"), encoding="utf-8").read(), re.S | re.M)
if not _m:
    sys.exit("section-map.md has no '## Course facts' JSON block")
C = json.loads(_m.group(1))
F = json.load(open(os.path.join(ROOT, "products", "corporate-training", "fixed-content.json")))
MAP = json.load(open(os.path.join(HERE, "..", "map", "pakistan-map.json")))

# ---------------------------------------------------------------- per country (DOMAIN.md, 2026-11-20)
COUNTRY = "Pakistan"
SITE = "https://pakistan.knowlesti.com"
UP = SITE + "/wp-content/uploads/"
HUB = SITE + "/corporate-training-courses-in-pakistan/"
CUSTOM = SITE + "/customized-corporate-training-in-pakistan/"
REVIEWS = SITE + "/knowles-training-institute-reviews-pakistan/"
CONTACT = SITE + "/contact-us/"
FORM_ID = 84425          # Forminator "Course Enquiry (Pakistan)" (DOMAIN.md → Course form ID)
YEAR = "2026&ndash;2027"  # footer © range, as the Customized Pakistan page (user, 2026-11-20)
CURRENCY = "SGD"
PRICES = [("Lunch Talk", "889.97", "per 1-hour session"), ("Half Day", "389.97", "per participant"),
          ("Full Day", "589.97", "per participant"), ("2 Day", "789.97", "per participant")]
PHONE = "+65 6714 6663"
CITIES = ["Karachi", "Lahore", "Islamabad", "Rawalpindi", "Faisalabad", "Multan", "Peshawar", "Quetta", "Sialkot", "Hyderabad"]
TAB = {"cs": "#tab-71c77aff1ee6eda6508", "sales": "#tab-2e8a1b482ba5be537cb", "ps": "#tab-00648c0cedb1c9c94d5",
       "team": "#tab-2a50de5ad2da7f3d9cf", "pd": "#tab-f932085f08a537d2624", "conf": "#tab-973aa04b98330fb13e3"}
TOP6 = [("people", "Leadership Training", "Inspire people. Create lasting impact.", SITE + "/leadership-training-courses-in-pakistan/"),
        ("chat", "Communication Skills", "Clearer messages. Stronger relationships.", SITE + "/communication-skills-training-courses-workshops-in-pakistan/"),
        ("headset", "Customer Service", "Serve better. Build loyalty.", HUB + TAB["cs"]),
        ("handshake", "Sales Skills", "Build trust. Win business.", HUB + TAB["sales"]),
        ("bulb", "Problem Solving &amp; Decision Making", "Better questions. Brighter solutions.", HUB + TAB["ps"]),
        ("users", "Teamwork and Collaboration", "Work better together. Go further.", HUB + TAB["team"])]
WHY_LABEL = "Why it matters in Pakistan"
LOCAL = {"heading": "Local relevance. Global best practice.",
         "intro": "We adapt every course to how organisations in Pakistan work: their sectors, their culture and the country's priorities.",
         "points": [("building", "Pakistan's business context", "Examples from IT and digital services, textiles and export manufacturing, banking, energy and agriculture."),
                    ("handshake", "Cultural alignment", "Respectful, relationship-based ways of working, in teams that mix generations and backgrounds."),
                    ("doc", "Local case studies", "Situations set in Karachi, Lahore, Islamabad and other cities your people recognise."),
                    ("flag", "Supporting national priorities", "Skills that serve Uraan Pakistan's goals for exports, E-Pakistan and a more productive workforce.")]}
EVIDENCE = {"heading": "Trusted by organisations across Pakistan",
            "intro": "Knowles Training Institute delivers practical corporate training for organisations in Pakistan and across the region."}
REVIEWS_HEAD = ("In their own words", "What participants tell us",
                f'Post-course feedback published word for word on our <a href="{REVIEWS}" target="_blank" rel="noopener">Pakistan reviews page</a>.')
LOCATIONS = {"heading": "Corporate training wherever your team is based",
             "intro": "We deliver across Pakistan: onsite at your premises, live online, or at a venue we arrange, so it is easy to build skills wherever your people work."}
REGIONS = [("building", "Karachi &amp; Sindh", "Karachi, Hyderabad and surrounding areas."),
           ("flag", "Lahore &amp; Central Punjab", "Lahore, Faisalabad, Sialkot and nearby cities."),
           ("pin", "Islamabad &amp; Rawalpindi", "Islamabad, Rawalpindi and surrounding areas."),
           ("route", "South Punjab", "Multan and surrounding areas."),
           ("globe", "Khyber Pakhtunkhwa, Balochistan &amp; beyond", "Peshawar, Quetta and all other locations across Pakistan.")]
REGION_CITIES = [["Karachi", "Hyderabad"], ["Lahore", "Faisalabad", "Sialkot"], ["Islamabad", "Rawalpindi"], ["Multan"], ["Peshawar", "Quetta", "All other locations"]]
CTA_POINT3 = ("A stronger Pakistan", "Capable people and teams that help the country compete and grow.")
TAGS = {"hero": "Better People, Brighter Pakistan", "glance": "Invest in People, Invest in Pakistan",
        "apply": "Real Skills, Real Work", "framework": "People · Skills · Progress", "audience": "Different Roles, A Shared Future",
        "agenda": "Two Days, Real Skills", "pricing": "Invest in People", "faq": "Real Questions, Practical Answers",
        "process": "From Need to Real Impact", "enquire": "Let's Build Stronger Teams Together"}

# images: stand-ins until the domain library exists (DOMAIN.md → Stand-in images; Country image library)
S_MEET = ("2024/06/Leadership-Training-Courses-in-Pakistan.png", 83823, 2000, 1167)
S_TEAM = ("2024/03/Corporate-Courses-in-Pakistan.png", 82865, 300, 200)
LIB = {   # country image library (DOMAIN.md → Country image library; alt text from image-prompts.md; uploaded 2026-11-20)
 "IMG-01": ("2026/11/course-pakistan-hero.webp", 84445, 1600, 1600, "Pakistani professionals taking part in a corporate training workshop led by a facilitator in a modern Islamabad office"),
 "IMG-02": ("2026/11/course-pakistan-apply.webp", 84438, 1600, 900, "A team leader guiding a discussion with colleagues around a meeting table in a Lahore office"),
 "IMG-03": ("2026/11/course-pakistan-scenarios.webp", 84448, 1200, 1600, "A diverse Pakistani team working through a business problem together at a whiteboard"),
 "IMG-04": ("2026/11/course-pakistan-choose.webp", 84441, 1200, 1800, "Minar-e-Pakistan rising above the green lawns of Greater Iqbal Park in Lahore at golden hour"),
 "IMG-05": ("2026/11/course-pakistan-audience.webp", 84440, 1600, 1200, "A Pakistani team leader with colleagues at different career stages talking in an open-plan office"),
 "IMG-06": ("2026/11/course-pakistan-assess.webp", 84439, 1600, 900, "A facilitator reviewing progress with a small team of Pakistani professionals in a training room"),
 "IMG-07": ("2026/11/course-pakistan-local.webp", 84446, 1200, 1600, "Two Pakistani business professionals talking on an office terrace above Karachi's business district"),
 "IMG-08": ("2026/11/course-pakistan-formats.webp", 84444, 1280, 1600, "A facilitator delivering an in-house training session to a team at a client's office in Lahore"),
 "IMG-09": ("2026/11/course-pakistan-resources.webp", 84447, 1280, 1600, "A Pakistani participant using her course workbook to plan how she will apply new skills at work"),
 "IMG-10": ("2026/11/course-pakistan-evidence.webp", 84443, 2100, 800, "The Karachi skyline at dusk, with the business district lit against the evening sky"),
 "IMG-11": ("2026/11/course-pakistan-cta.webp", 84442, 2400, 1200, "The Badshahi Mosque in Lahore at golden hour"),
}
GIF = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"

# ---------------------------------------------------------------- guards
def tbd_in(node):
    if isinstance(node, dict): return any(tbd_in(v) for k, v in node.items() if not k.startswith("_"))
    if isinstance(node, list): return any(tbd_in(v) for v in node)
    return isinstance(node, str) and "TBD" in node
bad = [k for k, v in F.items() if not k.startswith("_") and tbd_in(v)]
if bad:
    sys.exit(f"fixed-content.json still has TBD in: {', '.join(bad)}")

COURSE = C["course"]
def R(s):
    """Fill the placeholders of fixed text and escape nothing (fixed text is plain, trusted)."""
    return (s.replace("[Country]", COUNTRY).replace("[Course]", COURSE)
             .replace("[Cities]", ", ".join(CITIES[:-1]) + " and " + CITIES[-1]))
def E(s): return html.escape(s, quote=False)

# ---------------------------------------------------------------- icons (24×24 line icons)
P = {
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M18 14.4c2.2.6 3.5 2.6 3.5 5.6"/>',
 "people": '<circle cx="12" cy="7" r="3"/><circle cx="5" cy="9" r="2.3"/><circle cx="19" cy="9" r="2.3"/><path d="M6.5 20c0-3.4 2.4-6 5.5-6s5.5 2.6 5.5 6M1.5 18c0-2.6 1.5-4.4 3.5-4.4M22.5 18c0-2.6-1.5-4.4-3.5-4.4"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "sprout": '<path d="M12 21v-9"/><path d="M12 12c0-4-3-7-8-7 0 4 3 7 8 7zM12 12c0-3 2.5-6 7-6 0 3.5-2.5 6-7 6z"/>',
 "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 15.5h6M9 19h4"/>',
 "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
 "chat": '<path d="M4 4.5h16v11H9.5L4 20z"/><path d="M8 9h8M8 12h5"/>',
 "handshake": '<path d="M2 11l4-5 4 2"/><path d="M22 11l-4-5-6 2-3.5 3.5a1.5 1.5 0 0 0 2.1 2.1L13 11.5l5.5 5.5"/><path d="M6 6l-4 5 6.5 6.5a1.5 1.5 0 0 0 2.1-2.1"/><path d="M10.6 15.4l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1M14.1 14.7l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "phone": '<path d="M5 3.5h3.5l1.8 4.6-2.3 1.4a11 11 0 0 0 6.5 6.5l1.4-2.3 4.6 1.8V19a2 2 0 0 1-2 2A17 17 0 0 1 3 5.5a2 2 0 0 1 2-2z"/>',
 "building": '<path d="M4 21V5l8-2v18M12 8h8v13M2 21h20M7 8h2M7 12h2M7 16h2M15 12h2M15 16h2"/>',
 "monitor": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/><path d="M10.5 8l3.5 2-3.5 2z"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 12.5l9 5 9-5M3 16.5l9 5 9-5"/>',
 "book": '<path d="M3 5.5C5.5 4 9 4 12 6c3-2 6.5-2 9-.5V19c-2.5-1.5-6-1.5-9 .5-3-2-6.5-2-9-.5z"/><path d="M12 6v13.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "cal": '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 "route": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>',
 "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2M3 12.5h18"/>',
 "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/><path d="M19 19c0 1.5-2 2.5-5 2.5"/>',
 "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
 "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5"/>',
 "arrows": '<path d="M4 8h14M14 4l4 4-4 4M20 16H6M10 12l-4 4 4 4"/>',
 "refresh": '<path d="M20 11a8 8 0 0 0-14.3-4.8L4 8"/><path d="M4 3v5h5"/><path d="M4 13a8 8 0 0 0 14.3 4.8L20 16"/><path d="M20 21v-5h-5"/>',
 "chart": '<path d="M4 20h16"/><rect x="5.5" y="12" width="3" height="6"/><rect x="10.5" y="8" width="3" height="10"/><rect x="15.5" y="4" width="3" height="14"/>',
 "network": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M10.8 7.2l-4.6 8.6M13.2 7.2l4.6 8.6M7.5 18h9"/>',
 "award": '<circle cx="12" cy="9" r="6"/><path d="M8.5 13.8L7 21l5-2.5 5 2.5-1.5-7.2"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-4.5"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "cup": '<path d="M4 8h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 10h1.5a2.5 2.5 0 0 1 0 5H16M7 3v2M11 3v2"/>',
 "fork": '<path d="M7 3v7a2 2 0 0 0 2 2v9M11 3v7a2 2 0 0 1-2 2M5 3v7"/><path d="M17 21V3c-2 1-3 3.5-3 6v4h3"/>',
 "pen": '<path d="M4 20l1-4L16 5l3 3L8 19z"/><path d="M14 7l3 3"/>',
 "question": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><path d="M12 17h.01"/>',
 "books": '<path d="M4 4h4v16H4zM10 4h4v16h-4z"/><path d="M15.5 5.2l3.8-1 3 15.4-3.8 1z"/>',
 "folder": '<path d="M3 6.5A1.5 1.5 0 0 1 4.5 5H9l2 2.5h8.5A1.5 1.5 0 0 1 21 9v9.5a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5z"/>',
}
FILLED = {
 "linkedin": '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
 "facebook": '<path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.6v3.6h2.7V21h3.7v-8.9h2.8l.4-3.6H14z"/>',
 "quote": '<path fill="currentColor" d="M3 18.5V13c0-5 2.6-8.2 7-9.5l.9 1.9C8.3 6.5 7 8.4 6.9 11H10v7.5zm11 0V13c0-5 2.6-8.2 7-9.5l.9 1.9c-2.6 1.1-3.9 3-4 5.6H21v7.5z"/>',
}
ROT = ["t", "g", "b", "p", "o"]   # icon colour rotation (DESIGN.md)
_gd = re.search(r'<path d="([^"]+)"', P["gear"]).group(1)
FILLED.update({   # solid icons for the framework timeline (user, 2026-11-20)
 "f-search": '<path fill="currentColor" fill-rule="evenodd" d="M10.5 2.5a8 8 0 0 1 6.32 12.9l4.14 4.14a1.4 1.4 0 0 1-1.98 1.98l-4.14-4.14A8 8 0 1 1 10.5 2.5zm0 3.2a4.8 4.8 0 1 0 0 9.6 4.8 4.8 0 0 0 0-9.6z"/>',
 "f-bulb": '<g fill="currentColor"><path d="M12 2a7 7 0 0 0-4.2 12.6c.7.5 1.2 1.3 1.2 2.2V18h6v-1.2c0-.9.5-1.7 1.2-2.2A7 7 0 0 0 12 2z"/><rect x="9" y="19.2" width="6" height="1.6" rx=".8"/><rect x="10" y="21.6" width="4" height="1.4" rx=".7"/></g><path d="M9.6 9.8a2.6 2.6 0 0 1 2.2-2.3" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>',
 "f-chat": '<path fill="currentColor" d="M4 3h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-9.5L5 21.5V17H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/><path d="M7 8.5h10M7 12h6" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>',
 "f-gear": f'<path fill="currentColor" d="{_gd}"/><circle cx="12" cy="12" r="3.2" fill="#fff"/>',
 "f-target": '<circle cx="12" cy="12" r="10" fill="currentColor"/><circle cx="12" cy="12" r="7" fill="#fff"/><circle cx="12" cy="12" r="4.4" fill="currentColor"/><circle cx="12" cy="12" r="1.8" fill="#fff"/>',
})

FILLED.update({   # solid icons for the hero facts strip (user, 2026-11-20)
 "f-cal": '<path fill="currentColor" d="M7 1.8a1.1 1.1 0 0 1 1.1 1.1V4h7.8V2.9a1.1 1.1 0 1 1 2.2 0V4h.9A3 3 0 0 1 22 7v12a3 3 0 0 1-3 3H5a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3h.9V2.9A1.1 1.1 0 0 1 7 1.8z"/><rect x="2" y="8.6" width="20" height="1.1" fill="#fff"/><g fill="#fff"><circle cx="7" cy="13" r="1.35"/><circle cx="12" cy="13" r="1.35"/><circle cx="17" cy="13" r="1.35"/><circle cx="7" cy="17.4" r="1.35"/><circle cx="12" cy="17.4" r="1.35"/></g>',
 "f-users": '<g fill="currentColor"><circle cx="16.4" cy="7.4" r="3.1" opacity=".5"/><path opacity=".5" d="M11.6 13.9c1.2-.9 2.9-1.4 4.8-1.4 3.4 0 6.1 2.3 6.1 6.1V20h-6.3c-.3-2.6-1.9-4.8-4.6-6.1z"/><circle cx="8.6" cy="7.6" r="3.9"/><path d="M1.5 20.2c0-4.3 3.2-7.4 7.1-7.4s7.1 3.1 7.1 7.4v.8H1.5z"/></g>',
 "f-badge": '<polygon fill="currentColor" points="12.00,1.40 15.33,3.96 19.50,4.50 20.04,8.67 22.60,12.00 20.04,15.33 19.50,19.50 15.33,20.04 12.00,22.60 8.67,20.04 4.50,19.50 3.96,15.33 1.40,12.00 3.96,8.67 4.50,4.50 8.67,3.96"/><path d="M7.9 12.3l2.8 2.8 5.5-5.6" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>',
 "f-pin": '<path fill="currentColor" fill-rule="evenodd" d="M12 1.6a7.9 7.9 0 0 1 7.9 7.9c0 5.7-6.5 11.8-7.2 12.4a1 1 0 0 1-1.4 0c-.7-.6-7.2-6.7-7.2-12.4A7.9 7.9 0 0 1 12 1.6zm0 4.7a3.2 3.2 0 1 0 0 6.4 3.2 3.2 0 0 0 0-6.4z"/>',
})

def I(name):
    if name in FILLED:
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{FILLED[name]}</svg>'
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P.get(name, P["spark"])}</svg>')

def ext(href, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{href}" target="_blank" rel="noopener">{text}</a>'

def btn(href, text, kind="gold"):
    if href.startswith("#"):
        return f'<a class="ctc-btn ctc-btn--{kind}" href="{href}">{text} {I("arrow")}</a>'
    return ext(href, f'{text} {I("arrow")}', f"ctc-btn ctc-btn--{kind}")

def tag(key):
    return f'<p class="ctc-tagline" aria-hidden="true">{TAGS[key]}</p>' if key in TAGS else ""

def head(label, h2, intro=None, tg=None, cls=""):
    h2 = re.sub(rf"\b({COUNTRY}\w*)", r'<em class="ctc-acc">\1</em>', h2, count=1)   # accent the country word (whole word)
    s = f'<p class="ctc-eyebrow">{label}</p><h2 class="ctc-h2">{h2}</h2>'
    if intro: s += f'<p class="ctc-intro">{intro}</p>'
    return f'<div class="ctc-head{(" " + cls) if cls else ""}"><div class="ctc-head__main">{s}</div>{tag(tg) if tg else ""}</div>'

def img(slot, ratio=None, stand=S_MEET, hero=False, pos="center", cls=""):
    """Library image if LIB has the slot, else a stand-in (empty alt + data-standin). Hidden on phones (D11)."""
    if slot in LIB:
        src, mid, w, h, alt = LIB[slot]; tagattr = f'alt="{alt}" data-media="{mid}"'
    else:
        src, mid, w, h = stand; tagattr = f'alt="" data-standin="{mid}"'
    load = 'fetchpriority="high" decoding="async"' if hero else 'loading="lazy" decoding="async"'
    st = f' style="aspect-ratio:{ratio}"' if ratio else ""
    return (f'<figure class="ctc-img ctc-lowhide {cls}" data-img="{slot}"{st}>'
            f'<picture><source media="(max-width:767px)" srcset="{GIF}">'
            f'<img src="{UP}{src}" {tagattr} width="{w}" height="{h}" {load} '
            f'style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></picture></figure>')

def card(icon, title, line, i, cls="", h="h3"):
    return (f'<div class="ctc-card ctc-hover c-{ROT[i % len(ROT)]} {cls}"><span class="ctc-ic">{I(icon)}</span>'
            f'<{h}>{title}</{h}><p>{line}</p></div>')

def band(icon, heading, line, buttons):
    return (f'<div class="ctc-band"><span class="ctc-band__ic">{I(icon)}</span><div class="ctc-band__txt"><h3>{heading}</h3><p>{line}</p></div>'
            f'<div class="ctc-band__btns">{buttons}</div></div>')

def side(words):
    return '<p class="ctc-side" aria-hidden="true">' + "".join(f"<span>{w}</span>" for w in words) + "</p>"

# faint line art: Faisal Mosque (tent roof + 4 minarets) over a mountain ridge (DESIGN.md motif 3)
ART = ('<svg class="ctc-art" viewBox="0 0 320 120" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round">'
       '<path d="M0 112l40-30 22 14 34-40 30 26 26-20 40 34"/><path d="M190 112l18-6"/>'
       '<path d="M150 112l40-46 40 46z"/><path d="M168 112l22-26 22 26M190 66v46"/>'
       '<path d="M134 112V48m-3 0h6l-3-12-3 12M246 112V48m-3 0h6l-3-12-3 12M118 112V60m-2.5 0h5l-2.5-10-2.5 10M262 112V60m-2.5 0h5l-2.5-10-2.5 10"/>'
       '<path d="M226 112l30-22 26 16 38-28"/><path d="M0 116h320"/></svg>')

# ---------------------------------------------------------------- CSS
CSS = r"""
.ctc-page{--dg:#0e4340;--t:#135652;--t2:#0b3d3a;--gold:#ca8e2d;--gold2:#b07722;--n:#07161b;--ink:#3d4a4f;--mut:#66727a;
 --line:#e3e8e4;--pg:#fafbf8;--sage:#eef3ef;--sand:#f7f4ef;--mint:#e8f2f0;--sky:#e6f1f9;--lilac:#edeaf4;
 --b:#26659a;--p:#603b6b;--o:#d0552b;--hf:'Plus Jakarta Sans',system-ui,'Segoe UI',Arial,sans-serif;--bf:Inter,system-ui,'Segoe UI',Arial,sans-serif;
 container:ctc / inline-size;font-family:var(--bf);color:var(--ink);font-size:16.5px;line-height:1.6;background:var(--pg);overflow-x:clip;-webkit-font-smoothing:antialiased}
html:has(.ctc-page){scroll-behavior:smooth}
body:has(.ctc-page) .fusion-footer{display:none!important}
body:has(.ctc-page) .avada-page-titlebar-wrapper,body:has(.ctc-page) .fusion-page-title-bar{display:none!important}
body:has(.ctc-page) #main{padding:0!important}
/* the page had the 'Promotion' sidebar under Site Width: hide it so the preview matches the 100% Width template */
body:has(.ctc-page) #sidebar{display:none!important}
body:has(.ctc-page) #content{width:100%!important;max-width:none!important;float:none!important;margin:0!important}
body:has(.ctc-page) #main>.fusion-row,.fusion-fullwidth:has(.ctc-page),.fusion-fullwidth:has(.ctc-page) .fusion-builder-row{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
.fusion-layout-column:has(.ctc-page),.fusion-layout-column:has(.ctc-page)>.fusion-column-wrapper{margin:0!important;padding:0!important;width:100%!important}
.ctc-page *,.ctc-page *::before,.ctc-page *::after{box-sizing:border-box}
.ctc-page h1,.ctc-page h2,.ctc-page h3,.ctc-page h4{font-family:var(--hf)!important;color:var(--n);margin:0;padding:0;letter-spacing:-.015em;line-height:1.2;text-transform:none;font-weight:700}
.ctc-page p{margin:0 0 12px}
.ctc-page p:last-child{margin-bottom:0}
.ctc-page ul,.ctc-page ol{margin:0;padding:0;list-style:none}
.ctc-page li{margin:0}
.ctc-page a{text-decoration:none;color:var(--t)}
.ctc-page svg{display:block}
.ctc-page img{max-width:100%;border:0}
.ctc-page figure{margin:0}
.ctc-page blockquote{background:transparent!important;border:0!important;margin:0!important;padding:0!important;box-shadow:none!important;quotes:none;font-size:inherit}
.ctc-page blockquote::before,.ctc-page blockquote::after{content:none!important}
/* layout */
.ctc-section{position:relative;padding:64px 0}
.ctc-sage{background:var(--sage)}
.ctc-white{background:#fff}
.ctc-dark{background:var(--dg);color:#d9e6e3}
.ctc-wrap{max-width:1200px;margin:0 auto;padding:0 32px;position:relative}
.ctc-head{display:flex;justify-content:space-between;align-items:flex-start;gap:24px;margin-bottom:32px}
.ctc-head__main{max-width:760px}
.ctc-eyebrow{display:flex;align-items:center;gap:14px;font-size:11.5px!important;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:var(--ink);margin:0 0 14px!important}
.ctc-eyebrow::before{content:"";width:32px;height:1.5px;background:currentColor;opacity:.6}
.ctc-page .ctc-h2{font-size:clamp(28px,3.4cqi,42px)!important;font-weight:800;line-height:1.1;letter-spacing:-.02em;margin-bottom:12px}
.ctc-intro{font-size:17px;color:var(--ink);max-width:68ch}
.ctc-tagline{font-family:Caveat,'Segoe Script',cursive;font-size:30px;line-height:1.05;color:rgba(7,22,27,.72);transform:rotate(-6deg);margin:6px 8px 0 0!important;max-width:240px;text-align:center;flex:none;position:relative;padding-bottom:10px}
.ctc-tagline::after{content:"";position:absolute;left:30%;right:15%;bottom:0;height:2px;background:var(--gold);border-radius:2px;transform:rotate(-4deg)}
.ctc-dark .ctc-tagline{color:rgba(255,255,255,.8)}
.ctc-dark h2,.ctc-dark h3{color:#fff}
.ctc-dark .ctc-eyebrow,.ctc-dark .ctc-intro{color:#cfe0dc}
/* cards and icons */
.ctc-card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px;box-shadow:0 1px 2px rgba(7,22,27,.04),0 8px 22px -18px rgba(7,22,27,.25)}
.ctc-white .ctc-card{background:var(--pg)}
.ctc-card h3{font-size:17.5px;margin-bottom:6px}
.ctc-card p{font-size:15px;color:var(--mut);line-height:1.5}
.ctc-ic{display:block;width:38px;height:38px;color:var(--ic,var(--t));margin-bottom:14px}
.ctc-ic svg{width:100%;height:100%}
.c-t{--ic:#135652;--icbg:#e8f2f0}.c-g{--ic:#ca8e2d;--icbg:#f7f0e2}.c-b{--ic:#26659a;--icbg:#e6f1f9}.c-p{--ic:#603b6b;--icbg:#edeaf4}.c-o{--ic:#d0552b;--icbg:#fbebe4}
.ctc-page .ctc-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ctc-page .ctc-hover:hover{transform:translateY(-3px);box-shadow:0 16px 30px -16px var(--ic,rgba(7,22,27,.35))}
@media (prefers-reduced-motion:reduce){.ctc-page .ctc-hover:hover{transform:none}}
.ctc-grid{display:grid;gap:22px}
.g2{grid-template-columns:repeat(2,minmax(0,1fr))}.g3{grid-template-columns:repeat(3,minmax(0,1fr))}.g4{grid-template-columns:repeat(4,minmax(0,1fr))}.g5{grid-template-columns:repeat(5,minmax(0,1fr))}
/* buttons and card bands */
.ctc-btns{display:flex;flex-wrap:wrap;gap:14px}
.ctc-page .ctc-btn{display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 18px;border-radius:8px;font-family:var(--bf);font-weight:600;font-size:14.5px;white-space:nowrap;transition:background .2s,color .2s,border-color .2s}
.ctc-btn svg{width:18px;height:18px}
.ctc-page .ctc-btn--gold{background:var(--gold);color:#fff;border:1.5px solid var(--gold)}
.ctc-page .ctc-btn--gold:hover{background:var(--gold2);border-color:var(--gold2);color:#fff}
.ctc-page .ctc-btn--line{background:#fff;color:var(--n);border:1.5px solid var(--t)}
.ctc-page .ctc-btn--line:hover{background:var(--mint)}
.ctc-band{display:flex;flex-wrap:wrap;align-items:center;gap:20px;margin-top:28px;padding:22px 26px;border-radius:12px;background:#fff;border:1px solid var(--line)}
.ctc-white .ctc-band{background:var(--sage)}
.ctc-band__ic{flex:none;width:52px;height:52px;border-radius:50%;background:var(--mint);color:var(--t);display:grid;place-items:center}
.ctc-band__ic svg{width:26px;height:26px}
.ctc-band__txt{flex:1 1 280px;min-width:0}
.ctc-band__txt h3{font-size:19px;margin-bottom:4px}
.ctc-band__txt p{font-size:15px;color:var(--mut)}
.ctc-band__btns{display:flex;gap:12px;flex-wrap:wrap}
.ctc-band--dark{background:var(--dg)!important;border-color:var(--dg)}
.ctc-band--dark h3{color:#fff}.ctc-band--dark p{color:#cfe0dc}.ctc-band--dark .ctc-band__ic{background:rgba(255,255,255,.1);color:var(--gold)}
.ctc-img{position:relative;overflow:hidden;border-radius:14px;background:var(--sage)}
.ctc-img img{display:block}
/* 1 hero */
.ctc-hero{background:var(--pg);padding:0}
.ctc-hero__grid{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);min-height:520px}
.ctc-hero__txt{padding:56px 20px 40px max(32px,calc((100cqi - 1200px)/2 + 32px));display:flex;flex-direction:column;justify-content:center}
.ctc-page .ctc-hero h1{font-size:clamp(32px,3.6cqi,46px)!important;font-weight:800;line-height:1.08;letter-spacing:-.025em;margin-bottom:14px}
.ctc-hero__sub{font-family:var(--hf);font-size:clamp(19px,1.8cqi,23px);font-weight:700;color:var(--t);line-height:1.3;margin-bottom:14px!important}
.ctc-hero__desc{font-size:17px;margin-bottom:26px!important;max-width:60ch}
.ctc-hero__photo{position:relative}
.ctc-hero__photo .ctc-img{position:absolute;inset:0;border-radius:0 0 0 28px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 14%);mask-image:linear-gradient(90deg,transparent 0,#000 14%)}
.ctc-facts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;border-top:1px solid var(--line);background:#fff}
.ctc-facts li{display:flex;gap:12px;align-items:center;padding:18px 20px;border-right:1px solid var(--line)}
.ctc-facts li:last-child{border-right:0}
.ctc-facts .ctc-ic{width:30px;height:30px;margin:0;flex:none}
.ctc-facts b{display:block;font-family:var(--hf);color:var(--n);font-size:15.5px;line-height:1.25}
.ctc-facts small{display:block;font-size:13.5px;color:var(--mut)}
/* 2 glance */
.ctc-answer{font-size:17.5px;color:var(--n);margin-bottom:22px!important}
/* 3 why */
/* 4 challenges flow */
/* 5 outcomes, generic icon-left cards */
.ctc-row{display:flex;gap:14px;align-items:flex-start}
.ctc-row .ctc-ic{flex:none;margin:0}
/* 6 apply */
.ctc-apply__top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.8fr);gap:32px;align-items:center;margin-bottom:28px}
.ctc-apply__top .ctc-head{margin-bottom:0}
/* 7 framework */
.ctc-steps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:30px;counter-reset:st}
.ctc-step{position:relative;background:#fff;border-radius:12px;padding:22px 18px;text-align:center}
.ctc-step:not(:last-child)::after{content:"";position:absolute;right:-24px;top:50%;width:18px;height:18px;transform:translateY(-50%);background:no-repeat center/18px url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23ca8e2d' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12h14M13 6l6 6-6 6'/%3E%3C/svg%3E")}
.ctc-step .ctc-ic{margin:0 auto 12px}
.ctc-step h3{font-size:17px;margin-bottom:6px}
.ctc-step p{font-size:14.5px;color:var(--mut);line-height:1.45}
.ctc-dark .ctc-step h3{color:var(--n)}
/* 8 curriculum */
.ctc-module{display:flex;flex-direction:column;gap:10px;padding:20px}
.ctc-module__n{font-family:var(--hf);font-weight:800;font-size:14px;color:var(--ic);display:flex;align-items:center;gap:10px}
.ctc-module__n::after{content:"";width:20px;height:1.5px;background:currentColor}
.ctc-module .ctc-ic{width:32px;height:32px;margin:0}
.ctc-module h3{font-size:16.5px!important;margin:0!important;line-height:1.3}
/* 9 scenarios, 10 choose, 13, 14, 16, 19, 21: photo beside a grid (U13: photo = grid height) */
/* 11 audience */
/* 12 prereq strip */
.ctc-strip{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));background:var(--pg);border:1px solid var(--line);border-radius:12px}
.ctc-strip>div{display:flex;gap:14px;padding:24px;border-right:1px solid var(--line)}
.ctc-strip>div:last-child{border-right:0}
.ctc-strip .ctc-ic{flex:none;margin:0}
.ctc-strip h3{font-size:17px;margin-bottom:4px}
.ctc-strip p{font-size:15px;color:var(--mut)}
/* 13 assess numbered steps */
/* 15 custom */
.ctc-opt{display:flex;gap:14px;align-items:flex-start;padding:18px 20px}
.ctc-opt .ctc-ic{flex:none;margin:0;width:30px;height:30px}
.ctc-opt h3{font-size:16.5px;margin-bottom:4px}
/* 17 learn */
.ctc-learn .ctc-step{background:#fff;border:1px solid var(--line)}
/* 18 agenda */
/* 20 pricing */
.ctc-prices{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.ctc-price{border-radius:14px;padding:24px 22px;background:var(--bg);border:1px solid rgba(7,22,27,.06);display:flex;flex-direction:column}
.ctc-price .ctc-ic{width:52px;height:52px;border-radius:12px;background:var(--ic);color:#fff;padding:12px}
.ctc-price h3{font-size:22px;margin-bottom:8px}
.ctc-price p{font-size:15px;color:var(--ink);flex:1}
.ctc-price.c-t{--bg:#e8f2f0}.ctc-price.c-g{--bg:#f7f1e6}.ctc-price.c-b{--bg:#e6f1f9}.ctc-price.c-p{--bg:#edeaf4}
/* 22 reviews */
.ctc-reviews{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.ctc-review{display:grid;grid-template-rows:subgrid;grid-row:span 3;gap:14px;padding:24px}
.ctc-review__top{display:flex;justify-content:space-between;align-items:center;height:60px}
.ctc-review__top img{max-height:56px;max-width:140px;width:auto;height:auto;object-fit:contain}
.ctc-review__top svg{width:30px;height:30px;color:var(--gold);opacity:.6}
.ctc-review blockquote{font-size:16px;color:var(--n);line-height:1.55}
.ctc-review cite{font-style:normal;border-top:1px solid var(--line);padding-top:14px;font-size:14px;color:var(--mut)}
.ctc-review cite strong{display:block;color:var(--n);font-size:15px}
.ctc-review cite span{display:block}
/* 23 faq */
.ctc-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 22px;align-items:start}
.ctc-faqcol{display:grid;gap:12px}
.ctc-faq{background:#fff;border:1px solid var(--line);border-radius:10px}
.ctc-faq summary{list-style:none;display:flex;align-items:center;gap:12px;min-height:70px;padding:12px 18px;cursor:pointer;font-family:var(--hf);font-weight:700;color:var(--n);font-size:16px;line-height:1.35}
.ctc-faq summary::-webkit-details-marker{display:none}
.ctc-faq summary b{flex:none;color:var(--gold);font-weight:800;min-width:24px}
.ctc-faq summary span{flex:1}
.ctc-faq summary svg{flex:none;width:20px;height:20px;color:var(--t);transition:transform .25s}
.ctc-faq[open] summary svg{transform:rotate(45deg)}
.ctc-faq__a{padding:0 18px 16px 54px;font-size:15.5px;color:var(--ink)}
/* 24 courses */
/* 25 locations */
.ctc-map svg{width:100%;height:auto}
.ctc-map text{font-family:var(--bf);font-size:13px;font-weight:600;fill:#07161b;paint-order:stroke;stroke:#fff;stroke-width:3.5px;stroke-linejoin:round}
/* 26 cta */
/* 27 process */
.ctc-proc{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px}
.ctc-proc .ctc-card{text-align:center;position:relative;padding-top:34px}
.ctc-proc .ctc-ic{margin:0 auto 12px}
.ctc-proc__n{position:absolute;top:-16px;left:50%;transform:translateX(-50%);width:38px;height:38px;border-radius:50%;background:var(--icbg);color:var(--ic);display:grid;place-items:center;font-family:var(--hf);font-weight:800;font-size:14px;border:3px solid #fff}
/* 28 enquire */
.ctc-formcard{background:#fff;border:1px solid var(--line);border-radius:14px;padding:30px}
.ctc-formhead{margin-bottom:18px}
.ctc-formlabel{display:flex;align-items:center;gap:12px;font-size:12px!important;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--n);margin:0 0 10px!important}
.ctc-formlabel::before{content:"";width:28px;height:2px;background:var(--gold)}
.ctc-formhead h3{font-size:23px;margin-bottom:4px}
.ctc-formhead p{font-size:15px;color:var(--mut);margin:0!important}
.ctc-privacy{font-size:13.5px;color:var(--mut);margin-top:14px!important}
/* Forminator (technique from the Customized Pakistan page) */
.ctc-page .ctc-form{container:ctcf / inline-size}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.ctc-page .ctc-form .forminator-ui .forminator-row{margin:0 -7px 14px!important}
.ctc-page .ctc-form .forminator-ui .forminator-col{padding:0 7px!important}
.ctc-page .ctc-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:600!important;color:var(--n)!important;margin:0 0 6px!important;font-family:var(--bf)!important}
.ctc-page .ctc-form .forminator-ui .forminator-required{color:var(--o)!important}
.ctc-page .ctc-form .forminator-ui input.forminator-input,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:46px!important;border:1px solid #d3dbd6!important;border-radius:8px!important;background:#fff!important;padding:0 14px!important;font-size:15.5px!important;color:var(--n)!important;font-family:var(--bf)!important;box-shadow:none!important}
.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:110px!important;padding:12px 14px!important}
.ctc-page .ctc-form .forminator-ui input.forminator-input:focus,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--t)!important;box-shadow:0 0 0 3px rgba(19,86,82,.15)!important;outline:0!important}
.ctc-page .ctc-form .forminator-ui .iti{display:block!important;width:100%!important}
.ctc-page .ctc-form .forminator-ui .iti input[type=text],.ctc-page .ctc-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.ctc-page .ctc-form .forminator-ui .forminator-checkbox-box{border-color:var(--t)!important}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:auto!important;min-width:220px;height:52px!important;padding:0 28px!important;background:var(--gold)!important;color:#fff!important;border:0!important;border-radius:8px!important;font-size:17px!important;font-weight:600!important;font-family:var(--bf)!important}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit:hover{background:var(--gold2)!important}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit::after{content:"\2192";margin-left:10px}
.ctc-page .ctc-form .forminator-module-edit-link{display:none!important}
.ctc-page .ctc-form .forminator-ui .forminator-description:has(>span[data-limit]:only-child),.ctc-page .ctc-form .forminator-ui .forminator-description>span[data-limit]{display:none!important}   /* no character counter (user, 2026-11-20) */
.ctc-page .ctc-form .forminator-ui.forminator-custom-form{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:14px}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>*{grid-column:1/-1;order:9}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>.forminator-row{margin:0 0 14px!important;gap:14px}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>.forminator-row>.forminator-col{padding:0!important}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form>.forminator-row-last{margin-bottom:0!important}
.ctc-page .ctc-form .forminator-ui .forminator-row:has(#name-1),.ctc-page .ctc-form .forminator-ui .forminator-row:has(#email-1),.ctc-page .ctc-form .forminator-ui .forminator-row:has(#number-1){display:contents!important}
.ctc-page .ctc-form .forminator-ui .forminator-response-message{order:0}
.ctc-page .ctc-form .forminator-ui #name-1,.ctc-page .ctc-form .forminator-ui #email-1,.ctc-page .ctc-form .forminator-ui #phone-1,.ctc-page .ctc-form .forminator-ui #number-1,.ctc-page .ctc-form .forminator-ui #text-1{grid-column:auto;min-width:0;padding:0!important;margin:0 0 14px!important}
.ctc-page .ctc-form .forminator-ui #name-1{order:1}
.ctc-page .ctc-form .forminator-ui #email-1{order:2}
.ctc-page .ctc-form .forminator-ui #phone-1{order:3}
.ctc-page .ctc-form .forminator-ui #number-1{order:4}
.ctc-page .ctc-form .forminator-ui #text-1{order:5;grid-column:1/-1}
@container ctcf (max-width:329px){.ctc-page .ctc-form .forminator-ui.forminator-custom-form{grid-template-columns:minmax(0,1fr)}}
.ctc-page .ctc-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
/* footer (global KTI footer, ../Lunch Talks/rules/footer.md) */
.ctc-footer{background:var(--dg);color:#cfe0dc;padding:56px 0 0}
.ctc-fgrid{display:grid;grid-template-columns:1.3fr 1fr 1.1fr 1.2fr}
.ctc-fcol{padding:0 28px;border-left:1px solid rgba(255,255,255,.14)}
.ctc-fcol:first-child{padding-left:0;border-left:0}
.ctc-fcol h3{color:#fff!important;font-size:18px;margin-bottom:16px!important}
.ctc-fcol p{font-size:14.5px;line-height:1.6}
.ctc-fcol li{padding:4px 0;font-size:14.5px}
.ctc-page .ctc-fcol a{color:#cfe0dc}
.ctc-page .ctc-fcol a:hover{color:#fff}
.ctc-flogo{display:flex;align-items:center;gap:12px;margin-bottom:16px}
.ctc-flogo img{width:54px;height:54px;object-fit:contain;background:#fff;border-radius:8px;padding:4px}
.ctc-flogo b{display:block;font-family:var(--hf);font-size:22px;letter-spacing:.06em;color:#fff;line-height:1}
.ctc-flogo span span{display:block;font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--gold);font-weight:600;margin-top:5px}
.ctc-follow{font-size:15px!important;margin:18px 0 10px!important}
.ctc-social{display:flex;gap:10px}
.ctc-page .ctc-social a{width:38px;height:38px;border-radius:8px;background:var(--gold);color:#fff;display:grid;place-items:center}
.ctc-social svg{width:18px;height:18px}
.ctc-fcontact li{display:flex;gap:10px;align-items:flex-start}
.ctc-fcontact li svg{flex:none;width:18px;height:18px;margin-top:3px;color:var(--gold)}
.ctc-page .ctc-more{display:inline-flex;align-items:center;gap:8px;margin-top:12px;font-weight:700;color:var(--gold)!important}
.ctc-more svg{width:16px;height:16px}
.ctc-fbar{margin-top:44px;padding:18px 0;border-top:1px solid rgba(255,255,255,.14);font-size:13.5px;text-align:center}
/* responsive (container queries: the page sits beside a left side header) */
@container ctc (max-width:1000px){
 .ctc-hero__grid{grid-template-columns:minmax(0,1.6fr) minmax(0,1fr)}
 .ctc-hero .ctc-btns{gap:10px}
 .ctc-page .ctc-hero .ctc-btn{padding:0 14px;font-size:14px}
 .g5{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ctc-steps,.ctc-proc{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:34px}
 .ctc-step:nth-child(3)::after{display:none}
 .ctc-prices{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ctc-fgrid{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:30px}
 .ctc-fcol:nth-child(3){padding-left:0;border-left:0}
}
@container ctc (max-width:900px){
 .ctc-section{padding:52px 0}
 .ctc-head{flex-direction:column;gap:6px}
 .ctc-tagline{align-self:flex-end;font-size:26px}
 .ctc-hero__grid{grid-template-columns:1fr}
 .ctc-hero__photo{min-height:340px;order:-1}
 .ctc-hero__photo .ctc-img{-webkit-mask-image:none;mask-image:none;border-radius:0}
 .ctc-hero__txt{padding:36px 32px}
 .ctc-facts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ctc-facts li:nth-child(2){border-right:0}
 .ctc-facts li:nth-child(-n+2){border-bottom:1px solid var(--line)}
 .g4,.g3{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ctc-apply__top{grid-template-columns:1fr}
 .ctc-strip{grid-template-columns:1fr}
 .ctc-strip>div{border-right:0;border-bottom:1px solid var(--line)}
 .ctc-strip>div:last-child{border-bottom:0}
 .ctc-reviews{grid-template-columns:1fr}
 .ctc-review{grid-row:auto;grid-template-rows:auto}
 .ctc-faqs{grid-template-columns:1fr}
 .ctc-band{flex-wrap:wrap}
 .ctc-band__btns{width:100%}
}
@container ctc (max-width:640px){
 .ctc-section{padding:44px 0}
 .ctc-wrap{padding:0 20px}
 .ctc-hero__txt{padding:32px 20px}
 .ctc-facts,.g2,.g3,.g4,.g5,.ctc-prices,.ctc-fgrid{grid-template-columns:1fr}
 .ctc-facts li{border-right:0!important;border-bottom:1px solid var(--line)}
 .ctc-steps,.ctc-proc{grid-template-columns:1fr;gap:26px}
 .ctc-step::after{display:none}
 .ctc-btns .ctc-btn,.ctc-band__btns .ctc-btn{width:100%;justify-content:center}
 .ctc-page .ctc-btn{white-space:normal;height:auto;min-height:50px;padding:12px 16px;text-align:center}
 .ctc-tagline{display:none}
 .ctc-fcol{padding:0;border-left:0}
 .ctc-formcard{padding:22px}
}
@container ctc (max-width:420px){.ctc-page .ctc-form .forminator-g-recaptcha{transform:scale(.84);transform-origin:0 0;width:256px!important;height:66px!important;overflow:visible!important}}
/* photos hidden on phones (decision 6, D11): <picture> sources a 1x1 GIF, the boxes collapse */
@media (max-width:767px){.ctc-lowhide,.ctc-hero__photo,.ctc-cta__photo,.ctc-split>.ctc-img,.ctc-apply__top>.ctc-img{display:none!important}}
/* ===== review round 1 (user, 2026-11-20) ===== */
/* 1–3 hero: no floating card / side words; facts strip full width */
.ctc-facts--full{border-bottom:1px solid var(--line)}
.ctc-facts--full li{padding:22px 32px}
.ctc-facts--full li:first-child{padding-left:max(32px,calc((100cqi - 1200px)/2 + 32px))}
/* 4 glance */
.ctc-glance2{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:40px;align-items:center}
.ctc-glance2 .ctc-head{margin-bottom:18px}
.ctc-glance2__facts{background:#fff;border:1px solid var(--line);border-radius:14px;padding:6px 24px;box-shadow:0 10px 30px -22px rgba(7,22,27,.4)}
.ctc-frow{display:flex;gap:16px;align-items:flex-start;padding:18px 0;border-top:1px solid var(--line)}
.ctc-frow:first-child{border-top:0}
.ctc-frow .ctc-ic{flex:none;margin:0;width:44px;height:44px;padding:10px;border-radius:12px;background:var(--icbg)}
.ctc-frow h3{font-size:12px!important;letter-spacing:.18em;text-transform:uppercase;color:var(--ic)!important;margin-bottom:4px!important}
.ctc-frow p{color:var(--n);font-size:15.5px;line-height:1.45}
/* 5 real impact */
.ctc-flow2{display:grid;grid-template-columns:minmax(0,1fr) 46px minmax(0,1fr) 46px minmax(0,1fr);column-gap:10px;align-items:stretch}
.ctc-flow2__arrow{position:relative;z-index:2;align-self:center;justify-self:center;width:46px;height:46px;border-radius:50%;background:var(--gold);color:#fff;display:grid;place-items:center;box-shadow:0 0 0 6px var(--sage)}
.ctc-flow2__arrow svg{width:22px;height:22px}
.ctc-fcard{border-radius:16px;background:#fff;border:1px solid var(--line);overflow:hidden;box-shadow:0 14px 34px -26px rgba(7,22,27,.45)}
.ctc-fcard__head{display:flex;align-items:center;gap:14px;padding:18px 20px;background:var(--hb)}
.ctc-fcard__head>span{flex:none;width:42px;height:42px;border-radius:50%;display:grid;place-items:center;background:var(--hc);color:#fff}
.ctc-fcard__head>span svg{width:20px;height:20px}
.ctc-fcard__head small{display:block;font-size:11.5px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--hc)}
.ctc-fcard__head h3{font-size:18px}
.ctc-fcard__head div{flex:1}
.ctc-fcard__head em{font-style:normal;font-family:var(--hf);font-weight:800;font-size:30px;color:var(--hc);opacity:.35}
.ctc-fcard ol{padding:8px 20px 14px}
.ctc-fcard li{display:grid;grid-template-columns:30px minmax(0,1fr) 18px;gap:10px;align-items:center;padding:11px 0;border-top:1px dashed var(--line);font-size:15.5px;color:var(--n);line-height:1.4}
.ctc-fcard li:first-child{border-top:0}
.ctc-fcard li b{font-family:var(--hf);font-size:13px;color:var(--hc)}
.ctc-fcard li svg{width:18px;height:18px;color:var(--hc)}
.ctc-fcard--before{--hb:#fbebe4;--hc:#d0552b}
.ctc-fcard--after{--hb:#f7f0e2;--hc:#b07722}
.ctc-fcard--skills{--hb:rgba(255,255,255,.06);--hc:var(--gold);background:var(--dg);border-color:var(--dg);transform:translateY(-10px);box-shadow:0 24px 44px -24px rgba(14,67,64,.7)}
.ctc-fcard--skills h3,.ctc-fcard--skills li{color:#fff!important}
.ctc-fcard--skills li{border-top-color:rgba(255,255,255,.14)}
.ctc-fcard--skills .ctc-fcard__head>span{color:var(--dg)}
/* 6 framework path */
.ctc-path{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:26px;position:relative;text-align:center}
.ctc-page .ctc-path{margin-top:8px}
.ctc-path::before{content:"";position:absolute;left:10%;right:10%;top:44px;height:2px;background:repeating-linear-gradient(90deg,rgba(202,142,45,.85) 0 10px,transparent 10px 18px)}
.ctc-path li{position:relative}
.ctc-path__node{position:relative;display:grid;place-items:center;width:88px;height:88px;margin:0 auto 18px;border-radius:50%;background:#0a3532;border:2px solid var(--gold);color:var(--gold);box-shadow:0 0 0 8px var(--dg)}
.ctc-path__node svg{width:36px;height:36px}
.ctc-path__node b{position:absolute;top:-6px;right:-6px;min-width:32px;height:32px;border-radius:16px;background:var(--gold);color:var(--dg);font-family:var(--hf);font-size:12.5px;font-weight:800;display:grid;place-items:center;padding:0 6px}
.ctc-path h3{color:#fff!important;font-size:19px;margin-bottom:8px}
.ctc-path p{color:#cfe0dc;font-size:14.5px;line-height:1.5;max-width:220px;margin:0 auto}
.ctc-path__axis{display:flex;align-items:center;gap:14px;margin-top:30px;font-size:11.5px;font-weight:700;letter-spacing:.24em;text-transform:uppercase;color:#cfe0dc}
.ctc-path__axis i{flex:1;height:2px;background:linear-gradient(90deg,rgba(202,142,45,.2),var(--gold))}
/* 7 two-column cards share rows */
.ctc-sub>.ctc-card{display:grid;grid-template-rows:subgrid;grid-row:span 3;row-gap:0;align-content:start}
.ctc-sub>.ctc-card .ctc-ic{margin-bottom:14px}
/* 9 scenarios: case-file rows + tall photo */
.ctc-cases{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:26px;align-items:stretch}
.ctc-cases__list{display:grid;gap:14px}
.ctc-case{display:grid;grid-template-columns:150px minmax(0,1fr) 170px;gap:20px;align-items:center;background:#fff;border:1px solid var(--line);border-left:5px solid var(--ic);border-radius:12px;padding:18px 20px}
.ctc-case__city small{display:block;font-size:11px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--mut);margin-bottom:6px}
.ctc-case__city b{display:flex;align-items:center;gap:6px;font-family:var(--hf);font-size:18px;color:var(--ic)}
.ctc-case__city svg{width:18px;height:18px}
.ctc-case__body h3{font-size:17px;margin-bottom:4px}
.ctc-case__body p{font-size:14.5px;color:var(--mut);line-height:1.45}
.ctc-case__skill{justify-self:end;text-align:center;font-size:12.5px;font-weight:600;color:var(--ic);background:var(--icbg);border-radius:10px;padding:8px 12px;line-height:1.35}
.ctc-cases__photo{height:100%;min-height:320px;border-radius:18px}
/* 10 why choose: arch photo + editorial numbered list */
.ctc-edit{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.5fr);gap:44px;align-items:stretch}
.ctc-edit__photo{height:100%;min-height:420px;border-radius:999px 999px 18px 18px}
.ctc-edit .ctc-head{margin-bottom:22px}
.ctc-edit__list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:34px}
.ctc-edit__list li{display:flex;gap:16px;padding:18px 0;border-top:2px solid var(--line)}
.ctc-edit__n{flex:none;font-family:var(--hf);font-weight:800;font-size:30px;line-height:1;color:var(--gold);min-width:44px}
.ctc-edit__list h3{font-size:17px;margin-bottom:4px}
.ctc-edit__list p{font-size:15px;color:var(--mut);line-height:1.5}
/* 11 audience */
.ctc-aud2{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.3fr);gap:30px;align-items:start}
.ctc-aud2__media .ctc-img{border-radius:18px}
.ctc-range{position:relative;z-index:1;margin:-70px 20px 0;background:#fff;border-radius:14px;padding:20px 22px;box-shadow:0 20px 40px -22px rgba(7,22,27,.5)}
.ctc-range__top{display:flex;gap:12px;align-items:center;margin-bottom:16px}
.ctc-range__top>span{flex:none;width:42px;height:42px;border-radius:50%;background:var(--dg);color:#fff;display:grid;place-items:center}
.ctc-range__top>span svg{width:20px;height:20px}
.ctc-range__top b{display:block;font-family:var(--hf);color:var(--n);font-size:17px}
.ctc-range__top small{display:block;font-size:13px;color:var(--mut)}
.ctc-range__bar{position:relative;height:10px;border-radius:5px;background:var(--mint)}
.ctc-range__bar i{position:absolute;left:0;right:0;top:0;bottom:0;border-radius:5px;background:linear-gradient(90deg,var(--t),var(--gold))}
.ctc-range__bar::before,.ctc-range__bar::after{content:"";position:absolute;top:50%;width:20px;height:20px;margin-top:-10px;border-radius:50%;background:#fff;border:3px solid var(--t);z-index:1}
.ctc-range__bar::before{left:-4px}.ctc-range__bar::after{right:-4px;border-color:var(--gold)}
.ctc-range__ends{display:flex;justify-content:space-between;margin-top:12px;font-size:13px;color:var(--mut)}
.ctc-range__ends b{font-family:var(--hf);font-size:24px;color:var(--n);margin-right:6px}
.ctc-aud2__lists{display:grid;gap:22px}
.ctc-roles h3,.ctc-goals h3{font-size:17px;margin-bottom:14px!important}
.ctc-roles ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.ctc-roles li{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-weight:600;color:var(--n);font-size:15px;line-height:1.35}
.ctc-roles li:last-child:nth-child(odd){grid-column:1/-1}
.ctc-roles .ctc-ic{flex:none;margin:0;width:40px;height:40px;padding:9px;border-radius:10px;background:var(--icbg)}
.ctc-goals{background:var(--dg);border-radius:14px;padding:22px 24px}
.ctc-goals h3{color:#fff!important}
.ctc-goals li{display:flex;gap:10px;align-items:flex-start;padding:7px 0;font-size:15.5px;color:#e3eeeb;line-height:1.4}
.ctc-goals li svg{flex:none;width:18px;height:18px;margin-top:2px;color:var(--gold)}
/* 13 assessment: intro + photo, then a horizontal stepper */
.ctc-assess2{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:40px;align-items:center;margin-bottom:40px}
.ctc-assess2 .ctc-head{margin-bottom:0}
.ctc-assess2 .ctc-img{border-radius:18px}
.ctc-stepper{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px;position:relative}
.ctc-stepper::before{content:"";position:absolute;left:12%;right:12%;top:22px;height:2px;background:var(--gold);opacity:.5}
.ctc-stepper li{display:grid;grid-template-rows:subgrid;grid-row:span 2;row-gap:16px;justify-items:center;position:relative}
.ctc-stepper__dot{width:46px;height:46px;border-radius:50%;background:#fff;border:2px solid var(--gold);display:grid;place-items:center;font-family:var(--hf);font-weight:800;color:var(--gold);box-shadow:0 0 0 6px var(--sage)}
.ctc-stepper__card{width:100%;background:#fff;border:1px solid var(--line);border-top:4px solid var(--ic);border-radius:12px;padding:20px}
.ctc-stepper__card h3{font-size:17px;margin-bottom:6px}
.ctc-stepper__card p{font-size:14.5px;color:var(--mut);line-height:1.5}
/* 14 adapting: photo bleeds to the section's right edge */
.ctc-bleed{overflow:hidden}
.ctc-bleed__photo{position:absolute;top:0;bottom:0;right:0;width:40%}
.ctc-bleed__photo .ctc-img{height:100%;border-radius:200px 0 0 0}
.ctc-bleed__txt{width:56%}
/* 16 formats: photo in the centre, two cards each side */
.ctc-flank{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr) minmax(0,1fr);gap:24px;align-items:stretch}
.ctc-flank__col{display:grid;grid-template-rows:1fr 1fr;gap:24px}
.ctc-flank__photo{height:100%;min-height:440px;border-radius:200px 200px 18px 18px}
.ctc-fmt{border-top:4px solid var(--ic);display:flex;flex-direction:column;justify-content:center}
/* 19 resources: framed photo + kit panel */
.ctc-kit{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.3fr);gap:44px;align-items:stretch}
.ctc-kit__photo{height:100%;min-height:380px;border-radius:18px;box-shadow:18px 18px 0 0 #e9dcc0;margin:0 18px 18px 0}
.ctc-kit__panel{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.ctc-kit__head{display:flex;gap:14px;align-items:center;padding:18px 24px;background:var(--dg);color:#cfe0dc}
.ctc-kit__head>span{flex:none;width:42px;height:42px;border-radius:10px;background:rgba(255,255,255,.1);color:var(--gold);display:grid;place-items:center}
.ctc-kit__head>span svg{width:22px;height:22px}
.ctc-kit__head b{display:block;font-family:var(--hf);color:#fff;font-size:17px}
.ctc-kit__head small{font-size:13px}
.ctc-kit__panel ul{padding:6px 24px 10px}
.ctc-kit__panel li{display:grid;grid-template-columns:44px minmax(0,1fr) 24px;gap:14px;align-items:center;padding:14px 0;border-top:1px solid var(--line)}
.ctc-kit__panel li:first-child{border-top:0}
.ctc-kit__panel .ctc-ic{margin:0;width:44px;height:44px;padding:10px;border-radius:12px;background:var(--icbg)}
.ctc-kit__panel h3{font-size:16.5px;margin-bottom:2px}
.ctc-kit__panel p{font-size:14.5px;color:var(--mut)}
.ctc-kit__tick{width:24px;height:24px;border-radius:50%;background:var(--mint);color:var(--t);display:grid;place-items:center}
.ctc-kit__tick svg{width:14px;height:14px}
/* 21 evidence: wide banner + proof bar */
.ctc-banner .ctc-img{border-radius:18px}
.ctc-proof{position:relative;z-index:1;margin:-80px 28px 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));background:#fff;border-radius:16px;box-shadow:0 24px 48px -26px rgba(7,22,27,.5)}
.ctc-proof>div{padding:24px 22px;border-left:1px solid var(--line)}
.ctc-proof>div:first-child{border-left:0}
.ctc-proof .ctc-ic{width:36px;height:36px;margin-bottom:12px}
.ctc-proof h3{font-size:17px;margin-bottom:6px}
.ctc-proof p{font-size:14.5px;color:var(--mut);line-height:1.5}
/* 24 related courses: equal cards (subgrid rows) */
.ctc-courses2>.ctc-course2{display:grid;grid-template-rows:subgrid;grid-row:span 4;row-gap:0;border-radius:16px;overflow:hidden;background:#fff;border:1px solid var(--line);color:inherit!important}
.ctc-course2__art{position:relative;display:grid;place-items:center;height:150px;background:var(--icbg);overflow:hidden}
.ctc-course2__art::before,.ctc-course2__art::after{content:"";position:absolute;border-radius:50%;border:2px solid var(--ic);opacity:.15}
.ctc-course2__art::before{width:220px;height:220px;right:-70px;top:-90px}
.ctc-course2__art::after{width:140px;height:140px;left:-50px;bottom:-70px}
.ctc-course2__art>span{position:relative;width:76px;height:76px;border-radius:22px;background:#fff;color:var(--ic);display:grid;place-items:center;box-shadow:0 12px 26px -16px var(--ic)}
.ctc-course2__art>span svg{width:40px;height:40px}
.ctc-course2 h3{font-size:19px;padding:20px 22px 6px;color:var(--n)}
.ctc-course2 p{font-size:15px;color:var(--mut);padding:0 22px 18px;margin:0!important}
.ctc-course2__foot{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:14px 22px;border-top:1px solid var(--line);font-size:14px;color:var(--mut)}
.ctc-course2__foot>span{display:flex;align-items:center;gap:8px}
.ctc-course2__foot>span svg{width:16px;height:16px;color:var(--ic)}
.ctc-course2__foot>svg{width:30px;height:30px;padding:6px;border-radius:50%;background:var(--ic);color:#fff;flex:none}
/* 18 agenda: day timelines */
/* 26 CTA: full-bleed photo, solid card, points strip */
/* round-1 responsive */
@container ctc (max-width:1000px){
 .ctc-path{grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}
 .ctc-path__node{width:72px;height:72px}.ctc-path__node svg{width:30px;height:30px}
 .ctc-path::before{top:36px}
 .ctc-case{grid-template-columns:130px minmax(0,1fr)}
 .ctc-case__skill{grid-column:2;justify-self:start}
 .ctc-edit__list{grid-template-columns:1fr}
 .ctc-proof{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ctc-proof>div:nth-child(3){border-left:0}
 .ctc-proof>div:nth-child(n+3){border-top:1px solid var(--line)}
}
@container ctc (max-width:900px){
 .ctc-facts--full li,.ctc-facts--full li:first-child{padding:18px 32px}
 .ctc-glance2,.ctc-aud2,.ctc-assess2,.ctc-kit{grid-template-columns:1fr}
 .ctc-flow2{grid-template-columns:1fr;row-gap:18px}
 .ctc-flow2__arrow{transform:rotate(90deg)}
 .ctc-fcard--skills{transform:none}
 .ctc-path{grid-template-columns:1fr;text-align:left;gap:22px}
 .ctc-path::before{left:43px;right:auto;top:20px;bottom:20px;width:2px;height:auto;background:repeating-linear-gradient(180deg,rgba(202,142,45,.85) 0 10px,transparent 10px 18px)}
 .ctc-path li{display:grid;grid-template-columns:88px minmax(0,1fr);column-gap:20px;align-items:center}
 .ctc-path__node{grid-row:span 2;margin:0;width:88px;height:88px}
 .ctc-path h3{margin:0 0 4px!important;align-self:end}
 .ctc-path p{margin:0;max-width:none;align-self:start}
 .ctc-cases{grid-template-columns:1fr}
 .ctc-cases__photo{min-height:0;aspect-ratio:16/9;height:auto;order:-1}
 .ctc-edit{grid-template-columns:1fr}
 .ctc-edit__photo{min-height:0;aspect-ratio:16/10;height:auto;border-radius:200px 200px 18px 18px}
 .ctc-stepper{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:28px}
 .ctc-stepper::before{display:none}
 .ctc-bleed__photo{position:relative;width:auto;height:auto;margin:-52px 0 32px}
 .ctc-bleed__photo .ctc-img{aspect-ratio:16/9;height:auto;border-radius:0 0 0 120px}
 .ctc-bleed__txt{width:100%}
 .ctc-flank{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ctc-flank__photo{grid-column:1/-1;grid-row:1;min-height:0;aspect-ratio:16/9;height:auto;border-radius:18px}
 .ctc-kit__photo{min-height:0;aspect-ratio:16/9;height:auto}
 .ctc-proof{margin:-50px 16px 0}
}
@container ctc (max-width:640px){
 .ctc-facts--full li,.ctc-facts--full li:first-child{padding:16px 20px}
 .ctc-glance2__facts{padding:4px 18px}
 .ctc-case{grid-template-columns:1fr;gap:10px}
 .ctc-case__skill{grid-column:auto}
 .ctc-roles ul,.ctc-stepper,.ctc-flank,.ctc-flank__col,.ctc-proof{grid-template-columns:1fr}
 .ctc-flank__col{grid-template-rows:auto}
 .ctc-proof>div{border-left:0!important;border-top:1px solid var(--line)}
 .ctc-proof>div:first-child{border-top:0}
}
/* phones: the photos are hidden (decision 6), so overlapping cards no longer overlap */
@media (max-width:767px){
 .ctc-range,.ctc-proof{margin-top:0}
 .ctc-bleed__photo{display:none!important}
 .ctc-kit__photo{margin:0}
}
/* ===== review round 2 (user, 2026-11-20) ===== */
/* 1 facts strip: four equal parts */
.ctc-facts--full li,.ctc-facts--full li:first-child{padding:22px 20px;justify-content:center}
/* 2 real impact: equal, top-aligned cards with a shared header row */
.ctc-flow2{grid-template-rows:auto 1fr;row-gap:0}
.ctc-fcard{display:grid;grid-template-rows:subgrid;grid-row:span 2;transform:none!important}
.ctc-flow2__arrow{grid-row:1/span 2}
.ctc-flow2>:nth-child(1){grid-column:1}.ctc-flow2>:nth-child(2){grid-column:2}.ctc-flow2>:nth-child(3){grid-column:3}.ctc-flow2>:nth-child(4){grid-column:4}.ctc-flow2>:nth-child(5){grid-column:5}
.ctc-fcard ol{display:flex;flex-direction:column}
.ctc-fcard li{flex:1}
/* 3 framework nodes on white */
.ctc-path__node{background:#fff;color:var(--dg)}
/* 4 prices emphasised */
.ctc-prices>.ctc-price{display:grid;grid-template-rows:subgrid;grid-row:span 3;row-gap:0}
.ctc-price__top{display:flex;align-items:center;gap:12px}
.ctc-price__top .ctc-ic{margin:0;flex:none;width:46px;height:46px;padding:11px}
.ctc-price__top h3{margin:0!important;font-size:20px}
.ctc-price__box{margin:18px 0 16px;padding:18px 18px 16px;background:#fff;border-radius:14px;box-shadow:0 14px 30px -22px var(--ic);border:1px solid rgba(7,22,27,.06)}
.ctc-price__box small{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.16em;color:#fff;background:var(--ic);border-radius:6px;padding:3px 8px;margin-bottom:8px}
.ctc-price__box b{display:block;font-family:var(--hf);font-weight:800;font-size:clamp(34px,3.2cqi,44px);line-height:1;color:var(--ic);letter-spacing:-.02em}
.ctc-price__box span{display:block;margin-top:6px;font-size:13.5px;font-weight:600;color:var(--mut);text-transform:uppercase;letter-spacing:.1em}
/* 6 locations */
.ctc-map text{font-size:13.5px;font-weight:700}
/* 7 CTA: centred on teal, panoramic horizon photo */
.ctc-page .ctc-btn--ghost{background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,.55)}
.ctc-page .ctc-btn--ghost:hover{background:rgba(255,255,255,.1);color:#fff}
@container ctc (max-width:900px){
 .ctc-flow2{grid-template-rows:none;row-gap:18px}
 .ctc-fcard,.ctc-flow2__arrow{grid-row:auto}
 .ctc-flow2>*{grid-column:auto!important}
 .ctc-fcard{grid-template-rows:auto auto}
 .ctc-prices>.ctc-price{grid-row:span 3}
}
@container ctc (max-width:640px){
 .ctc-facts--full li,.ctc-facts--full li:first-child{justify-content:flex-start;padding:16px 20px}
 .ctc-prices>.ctc-price{grid-row:auto;grid-template-rows:auto}
}
@media (max-width:767px){.ctc-cta3__horizon{display:none!important}.ctc-cta3__pts{margin-bottom:44px}}
/* ===== review round 3 (user, 2026-11-20) ===== */
/* framework: solid, multicolour icons on white nodes */
.ctc-path__node{background:#fff!important;color:var(--ic)!important;border-color:var(--ic)!important}
.ctc-path__node svg{width:38px;height:38px}
/* agenda redo */
.ctc-agbar{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));background:var(--sage);border-radius:14px}
.ctc-page .ctc-agbar{margin-bottom:28px}
.ctc-agbar li{display:flex;align-items:center;gap:14px;padding:18px 22px;border-left:1px solid rgba(7,22,27,.08)}
.ctc-agbar li:first-child{border-left:0}
.ctc-agbar .ctc-ic{margin:0;flex:none;width:44px;height:44px;padding:10px;border-radius:12px;background:#fff}
.ctc-agbar b{display:block;font-family:var(--hf);font-weight:800;font-size:20px;color:var(--n);line-height:1.1}
.ctc-agbar small{display:block;font-size:13.5px;color:var(--mut)}
.ctc-days2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px;align-items:start}
.ctc-dayx{border:1px solid var(--line);border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 20px 44px -34px rgba(7,22,27,.45)}
.ctc-dayx__head{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:22px 24px;background:var(--dg)}
.ctc-dayx--2 .ctc-dayx__head{background:#1d4f6b}
.ctc-dayx__n{display:block;font-size:11.5px;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin-bottom:4px}
.ctc-dayx__head h3{color:#fff!important;font-size:21px}
.ctc-dayx__time{display:flex;align-items:center;gap:7px;padding:7px 12px;border-radius:99px;background:rgba(255,255,255,.1);color:#e3eeeb;font-size:13.5px;font-weight:600;white-space:nowrap}
.ctc-dayx__time svg{width:15px;height:15px}
.ctc-page .ctc-dayx__list{padding:6px 0}
.ctc-arow{display:grid;grid-template-columns:76px minmax(0,1fr);gap:18px;align-items:center;padding:14px 24px;border-top:1px solid var(--line)}
.ctc-arow:first-child{border-top:0}
.ctc-arow time{font-family:var(--hf);font-weight:700;font-size:15px;color:var(--n);line-height:1.2;font-variant-numeric:tabular-nums}
.ctc-arow time span{display:block;font-family:var(--bf);font-weight:500;font-size:13px;color:var(--mut)}
.ctc-arow b{font-weight:600;font-size:15.5px;color:var(--ink);line-height:1.35}
.ctc-arow--mod{box-shadow:inset 3px 0 0 var(--t)}
.ctc-dayx--2 .ctc-arow--mod{box-shadow:inset 3px 0 0 #1d4f6b}
.ctc-arow--mod small{display:block;font-size:11px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);margin-bottom:3px}
.ctc-arow--mod b{font-family:var(--hf);font-weight:700;color:var(--n);font-size:16px}
.ctc-arow--break{padding:9px 24px;background:var(--sand)}
.ctc-arow--break time{font-family:var(--bf);font-weight:500;font-size:12.5px;color:var(--mut)}
.ctc-arow--break div{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--ink)}
.ctc-arow--break svg{width:16px;height:16px;color:var(--gold)}
.ctc-venue2{display:flex;align-items:center;gap:12px;margin:22px 0 0!important;padding:14px 18px;border-radius:12px;background:var(--sage);font-size:15.5px;color:var(--n)}
.ctc-venue2 svg{flex:none;width:22px;height:22px;color:var(--t)}
/* locations: map on the section */
.ctc-loc3{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:40px;align-items:center}
.ctc-loc3 .ctc-head{margin-bottom:22px}
.ctc-modes3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.ctc-page .ctc-modes3{margin-bottom:22px}
.ctc-modes3 li{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding:18px 12px 16px;background:#fff;border:1px solid var(--line);border-radius:12px}
.ctc-modes3 .ctc-ic,.ctc-regions3 .ctc-ic{flex:none;margin:0;width:40px;height:40px;padding:9px;border-radius:10px;background:var(--icbg)}
.ctc-modes3 b{display:block;font-family:var(--hf);color:var(--n);font-size:15px;line-height:1.25}
.ctc-modes3 small{display:block;font-size:12.5px;color:var(--mut);line-height:1.35}
.ctc-regions3{display:grid;gap:10px}
.ctc-regions3 li{display:flex;align-items:center;gap:14px;padding:14px 16px;background:#fff;border:1px solid var(--line);border-radius:12px}
.ctc-regions3 h3{font-size:15.5px;margin:0 0 6px!important}
.ctc-regions3 p{display:flex;flex-wrap:wrap;gap:6px;margin:0!important}
.ctc-regions3 p span{font-size:12.5px;font-weight:600;color:var(--ic);background:var(--icbg);border-radius:99px;padding:3px 10px}
.ctc-loc3__chips{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-bottom:6px}
.ctc-loc3__chips span{padding:7px 14px;border-radius:99px;background:#fff;border:1px solid var(--line);font-size:13.5px;color:var(--mut)}
.ctc-loc3__chips b{font-family:var(--hf);color:var(--t);font-size:15px;margin-right:2px}
.ctc-loc3__map .ctc-map svg{filter:drop-shadow(0 18px 24px rgba(14,67,64,.14))}
.ctc-loc3__legend{display:flex;align-items:center;justify-content:center;gap:10px;margin:8px 0 0!important;font-size:13.5px;color:var(--mut)}
.ctc-loc3__legend i{width:12px;height:12px;border-radius:50%;background:var(--t);box-shadow:0 0 0 4px rgba(19,86,82,.16)}
/* CTA: polished round-1 layout */
@container ctc (max-width:1000px){
 .ctc-agbar{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ctc-agbar li:nth-child(3){border-left:0}
 .ctc-agbar li:nth-child(n+3){border-top:1px solid rgba(7,22,27,.08)}
 .ctc-modes3{grid-template-columns:1fr}
}
@container ctc (max-width:900px){
 .ctc-days2,.ctc-loc3{grid-template-columns:1fr}
}
@container ctc (max-width:640px){
 .ctc-agbar{grid-template-columns:1fr}
 .ctc-agbar li{border-left:0!important}
 .ctc-agbar li+li{border-top:1px solid rgba(7,22,27,.08)}
 .ctc-arow{grid-template-columns:62px minmax(0,1fr);gap:12px;padding:12px 16px}
 .ctc-arow--break{padding:8px 16px}
 .ctc-dayx__head{flex-wrap:wrap;padding:18px}
}
@media (max-width:767px){.ctc-cta4__bg{display:none!important}}
/* ===== review round 4 (user, 2026-11-20) ===== */
/* agenda: space under the summary bar; both days share their rows (subgrid) */
.ctc-days2--sync{grid-template-rows:auto repeat(var(--n),auto);row-gap:0}
.ctc-days2--sync>.ctc-dayx{display:grid;grid-template-rows:subgrid;grid-row:span calc(var(--n) + 1)}
.ctc-days2--sync .ctc-dayx__list{display:grid;grid-template-rows:subgrid;grid-row:span var(--n)}
/* depth: accent word, gold eyebrow rule, geometric ornament on sage sections */
.ctc-page .ctc-acc{font-style:normal;color:var(--t)}
.ctc-dark .ctc-acc{color:var(--gold)}
.ctc-eyebrow::before{background:var(--gold);opacity:1}
/* motion: content fades up into view (added by the page script only) */
/* CTA after the Nigeria course page (user, 2026-11-20) */
.ctc-cta5{position:relative;overflow:hidden;background:linear-gradient(100deg,#0a3532,#0e4340 50%,#135652);padding:96px 0}
.ctc-cta5__bg{position:absolute;inset:0}
.ctc-cta5__bg .ctc-img{height:100%;border-radius:0}
.ctc-cta5__bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,53,50,.95) 0,rgba(10,53,50,.88) 40%,rgba(10,53,50,.45) 75%,rgba(10,53,50,.28) 100%)}
.ctc-cta5__inner{position:relative;max-width:640px;color:#dcebe8}
.ctc-cta5__kick{display:flex;align-items:center;gap:16px;margin:0 0 18px!important;font-size:11.5px;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:#a8dcc8;line-height:1.7}
.ctc-cta5__kick::before{content:"";flex:none;width:56px;height:1.5px;background:var(--gold)}
.ctc-cta5__kick span{display:block}
.ctc-cta5__kick{flex-wrap:wrap}
.ctc-cta5 h2{color:#fff!important;font-size:clamp(30px,3.4cqi,44px)!important;font-weight:800;line-height:1.1;letter-spacing:-.02em;margin-bottom:14px!important}
.ctc-cta5__lead{font-size:18px;line-height:1.6;color:#dcebe8;margin-bottom:26px!important}
.ctc-page .ctc-cta5__pts{display:grid;gap:12px;margin-top:28px}
.ctc-cta5__pts li{display:flex;gap:12px;align-items:flex-start}
.ctc-cta5__pts li>span{flex:none;width:36px;height:36px;border-radius:10px;display:grid;place-items:center;background:rgba(255,255,255,.1);color:var(--gold)}
.ctc-cta5__pts li>span svg{width:19px;height:19px}
.ctc-cta5__pts b{display:block;font-family:var(--hf);color:#fff;font-size:15.5px;line-height:1.3}
.ctc-cta5__pts small{display:block;font-size:14px;line-height:1.5;color:#cfe0dc}
@container ctc (max-width:900px){
 .ctc-days2--sync{grid-template-rows:none}
 .ctc-days2--sync>.ctc-dayx,.ctc-days2--sync .ctc-dayx__list{display:block;grid-row:auto}
 .ctc-cta5{padding:72px 0}
}
@container ctc (max-width:640px){
 .ctc-cta5{padding:52px 0}
 .ctc-cta5__kick::before{width:36px}
}
@media (max-width:767px){.ctc-cta5__bg{display:none!important}}
@media (prefers-reduced-motion:reduce){.ctc-anim .ctc-rv{opacity:1;transform:none;transition:none}}
/* ===== review round 5 (user, 2026-11-20): background rotation + decorations ===== */
.ctc-section{--sec:#fff}
.ctc-sage{--sec:#eef3ef}
.ctc-bg-sand{background:#f8f3e9;--sec:#f8f3e9}
.ctc-bg-mint{background:#e7f2ee;--sec:#e7f2ee}
.ctc-bg-sky{background:#ecf2f7;--sec:#ecf2f7}
.ctc-flow2__arrow{box-shadow:0 0 0 6px var(--sec)}
.ctc-stepper__dot{box-shadow:0 0 0 6px var(--sec)}
.ctc-white .ctc-faq,.ctc-white .ctc-regions3 li,.ctc-white .ctc-modes3 li{background:var(--pg)}
.ctc-deco-star{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200' fill='none' stroke='%23135652' stroke-opacity='.13' stroke-width='1.3'%3E%3Crect x='45' y='45' width='110' height='110'/%3E%3Crect x='45' y='45' width='110' height='110' transform='rotate(45 100 100)'/%3E%3Ccircle cx='100' cy='100' r='36'/%3E%3Ccircle cx='100' cy='100' r='82'/%3E%3Cpath d='M100 18v164M18 100h164'/%3E%3C/svg%3E");background-repeat:no-repeat;background-size:380px;background-position:right -120px top -70px}
.ctc-deco-star:nth-of-type(odd){background-position:left -130px bottom -90px}
.ctc-deco-mtn{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 520 120' fill='none' stroke='%23135652' stroke-opacity='.16' stroke-width='1.4' stroke-linejoin='round'%3E%3Cpath d='M0 118l60-42 34 20 52-58 44 38 40-30 60 50 30-18 48 36 40-30 46 26 66-52 V118'/%3E%3Cpath d='M0 118l40-22 30 12 44-30 36 22' stroke-opacity='.10'/%3E%3Cpath d='M300 118l38-24 26 14 40-28 34 20 42-26 40 44' stroke-opacity='.10'/%3E%3C/svg%3E");background-repeat:no-repeat;background-size:min(620px,70%) auto;background-position:right -10px bottom -2px}
.ctc-deco-dots{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='280' height='200'%3E%3Cdefs%3E%3Cpattern id='p' width='18' height='18' patternUnits='userSpaceOnUse'%3E%3Ccircle cx='3' cy='3' r='1.6' fill='%23135652' fill-opacity='.22'/%3E%3C/pattern%3E%3CradialGradient id='g' cx='0' cy='0' r='1'%3E%3Cstop offset='0' stop-color='white'/%3E%3Cstop offset='1' stop-color='white' stop-opacity='0'/%3E%3C/radialGradient%3E%3Cmask id='m'%3E%3Crect width='280' height='200' fill='url(%23g)'/%3E%3C/mask%3E%3C/defs%3E%3Crect width='280' height='200' fill='url(%23p)' mask='url(%23m)'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:left 0 top 0;background-size:280px 200px}
.ctc-deco-dots:nth-of-type(odd){background-position:right 0 bottom 0}
.ctc-deco-glow{background-image:radial-gradient(560px 380px at 100% 0%,rgba(202,142,45,.13),transparent 70%),radial-gradient(520px 360px at 0% 100%,rgba(19,86,82,.10),transparent 70%)}
/* map: stands out from its section */
.ctc-loc3__map .ctc-map svg{filter:drop-shadow(0 22px 28px rgba(14,67,64,.22))}
/* ===== round 8 (user, 2026-11-20) ===== */
/* hero facts: solid icons on tinted tiles */
.ctc-facts--full .ctc-ic{width:48px;height:48px;padding:11px;border-radius:14px;background:var(--icbg);color:var(--ic);margin:0;flex:none}
/* second decoration layer (DESIGN.md → round 8) */
.ctc-d2{overflow:clip}
.ctc-d2::before{content:"";position:absolute;z-index:0;pointer-events:none;background-repeat:no-repeat;background-position:center;background-size:contain}
.ctc-d2>.ctc-wrap{z-index:1}
.ctc-d2-ring::before{width:300px;height:300px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 300 300' fill='none'%3E%3Ccircle cx='150' cy='150' r='140' stroke='%23ca8e2d' stroke-opacity='.4' stroke-width='1.6'/%3E%3Ccircle cx='150' cy='150' r='112' stroke='%23135652' stroke-opacity='.22' stroke-width='1.4' stroke-dasharray='3 7'/%3E%3Ccircle cx='150' cy='150' r='84' stroke='%23ca8e2d' stroke-opacity='.22' stroke-width='1.2'/%3E%3Ccircle cx='150' cy='10' r='5' fill='%23ca8e2d' fill-opacity='.55'/%3E%3Ccircle cx='262' cy='150' r='4' fill='%23135652' fill-opacity='.35'/%3E%3C/svg%3E")}
.ctc-d2-wave::before{width:420px;height:110px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 420 110' fill='none' stroke-width='1.6' stroke-linecap='round'%3E%3Cpath d='M0 22 C 52 2, 88 42, 140 22 S 228 2, 280 22 S 368 42, 420 22' stroke='%23135652' stroke-opacity='.18'/%3E%3Cpath d='M0 42 C 52 22, 88 62, 140 42 S 228 22, 280 42 S 368 62, 420 42' stroke='%23ca8e2d' stroke-opacity='.45'/%3E%3Cpath d='M0 62 C 52 42, 88 82, 140 62 S 228 42, 280 62 S 368 82, 420 62' stroke='%23135652' stroke-opacity='.18'/%3E%3Cpath d='M0 82 C 52 62, 88 102, 140 82 S 228 62, 280 82 S 368 102, 420 82' stroke='%23135652' stroke-opacity='.18'/%3E%3C/svg%3E")}
.ctc-d2-plus::before{width:200px;height:150px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 150' fill='none' stroke-width='2' stroke-linecap='round'%3E%3Cpath d='M15 20h10M20 15v10' stroke='%23135652' stroke-opacity='.25'/%3E%3Cpath d='M65 20h10M70 15v10' stroke='%23ca8e2d' stroke-opacity='.5'/%3E%3Cpath d='M115 20h10M120 15v10' stroke='%23135652' stroke-opacity='.18'/%3E%3Cpath d='M40 60h10M45 55v10' stroke='%23135652' stroke-opacity='.3'/%3E%3Cpath d='M90 60h10M95 55v10' stroke='%23135652' stroke-opacity='.18'/%3E%3Cpath d='M140 60h10M145 55v10' stroke='%23ca8e2d' stroke-opacity='.4'/%3E%3Cpath d='M15 100h10M20 95v10' stroke='%23ca8e2d' stroke-opacity='.35'/%3E%3Cpath d='M65 100h10M70 95v10' stroke='%23135652' stroke-opacity='.22'/%3E%3Cpath d='M115 100h10M120 95v10' stroke='%23135652' stroke-opacity='.3'/%3E%3Cpath d='M165 100h10M170 95v10' stroke='%23135652' stroke-opacity='.15'/%3E%3Cpath d='M40 135h10M45 130v10' stroke='%23135652' stroke-opacity='.18'/%3E%3Cpath d='M90 135h10M95 130v10' stroke='%23ca8e2d' stroke-opacity='.3'/%3E%3C/svg%3E")}
.ctc-d2-arc::before{width:320px;height:320px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 320 320' fill='none'%3E%3Ccircle cx='320' cy='320' r='230' fill='%23135652' fill-opacity='.05'/%3E%3Ccircle cx='320' cy='320' r='270' stroke='%23ca8e2d' stroke-opacity='.45' stroke-width='1.6' stroke-dasharray='2 9' stroke-linecap='round'/%3E%3Ccircle cx='320' cy='320' r='190' stroke='%23135652' stroke-opacity='.16' stroke-width='1.4'/%3E%3C/svg%3E")}
.ctc-d2-jaali::before{width:260px;height:180px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='180'%3E%3Cdefs%3E%3Cpattern id='j' width='40' height='40' patternUnits='userSpaceOnUse' patternTransform='translate(0 -5)'%3E%3Cpath d='M20 2l5.4 7.6 9.2-1.6-1.6 9.2L40.6 20 33 25.4l1.6 9.2-9.2-1.6L20 40.6 14.6 33l-9.2 1.6 1.6-9.2L-.6 20 7 14.6 5.4 5.4l9.2 1.6z' fill='none' stroke='%23135652' stroke-opacity='.45' stroke-width='1.25'/%3E%3Ccircle cx='20' cy='21' r='2.2' fill='%23ca8e2d' fill-opacity='.6'/%3E%3C/pattern%3E%3CradialGradient id='g' cx='0' cy='0' r='1'%3E%3Cstop offset='.25' stop-color='%23fff'/%3E%3Cstop offset='1' stop-color='%23fff' stop-opacity='0'/%3E%3C/radialGradient%3E%3Cmask id='m'%3E%3Crect width='260' height='180' fill='url(%23g)'/%3E%3C/mask%3E%3C/defs%3E%3Crect width='260' height='180' fill='url(%23j)' mask='url(%23m)'/%3E%3C/svg%3E")}
.ctc-d2--tr::before{top:-70px;right:-70px}
.ctc-d2--tl::before{top:-40px;left:-40px}
.ctc-d2--br::before{bottom:-60px;right:-60px}
.ctc-d2--bl::before{bottom:-30px;left:-30px}
.ctc-d2-wave.ctc-d2--tr::before{top:28px;right:0}.ctc-d2-wave.ctc-d2--br::before{bottom:28px;right:0}.ctc-d2-wave.ctc-d2--bl::before{bottom:28px;left:0}
.ctc-d2-plus.ctc-d2--tl::before{top:36px;left:24px}.ctc-d2-plus.ctc-d2--br::before{bottom:28px;right:24px}
.ctc-d2-jaali.ctc-d2--tl::before{top:0;left:0}
.ctc-d2-arc.ctc-d2--br::before{bottom:0;right:0}
@container ctc (max-width:640px){.ctc-d2::before{transform:scale(.6);opacity:.8}.ctc-d2--tr::before,.ctc-d2--br::before{transform-origin:right}.ctc-d2--tl::before,.ctc-d2--bl::before{transform-origin:left}}
/* skills in practice: framed photo with a count chip, colour-block tiles */
.ctc-apply__photo{position:relative;padding:0 18px 18px 0}
.ctc-apply__photo::before{content:"";position:absolute;inset:18px 0 0 18px;border-radius:20px;background:linear-gradient(135deg,rgba(202,142,45,.55),rgba(19,86,82,.4))}
.ctc-apply__photo::after{content:"";position:absolute;left:-24px;top:-24px;width:112px;height:112px;background:radial-gradient(circle,rgba(19,86,82,.38) 1.6px,transparent 1.9px) 0 0/14px 14px}
.ctc-apply__photo .ctc-img{position:relative;z-index:1;border-radius:20px;box-shadow:0 26px 44px -26px rgba(7,22,27,.5)}
.ctc-page .ctc-apply__chip{position:absolute;z-index:2;left:-20px;bottom:40px;display:flex;align-items:center;gap:10px;margin:0;padding:10px 18px 10px 10px;background:#fff;border-radius:14px;box-shadow:0 16px 32px -14px rgba(7,22,27,.4);font-size:14px;line-height:1.2;color:var(--ink)}
.ctc-apply__chip span{width:36px;height:36px;padding:7px;border-radius:10px;background:var(--gold);color:#fff;flex:none}
.ctc-apply__chip svg{width:100%;height:100%;display:block}
.ctc-apply__chip b{font-family:var(--hf);font-size:22px;font-weight:800;color:var(--n)}
.ctc-areas2{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:1fr;gap:18px;list-style:none}
.ctc-page .ctc-areas2{margin:8px 0 0;padding:0}
.ctc-areas2>li{position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:flex-start;gap:16px;background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 1px 2px rgba(7,22,27,.04),0 10px 24px -18px rgba(7,22,27,.3)}
.ctc-page .ctc-areas2>li{margin:0;padding:22px 22px 26px}
.ctc-areas2>li::after{content:"";position:absolute;left:0;right:0;bottom:0;height:4px;background:var(--ic);transform:scaleX(.22);transform-origin:left;transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.ctc-areas2>li:hover::after{transform:scaleX(1)}
.ctc-areas2__ic{display:grid;place-items:center;width:50px;height:50px;border-radius:14px;background:var(--ic);color:#fff;box-shadow:0 12px 20px -12px var(--ic)}
.ctc-areas2__ic svg{width:25px;height:25px}
.ctc-page .ctc-areas2 h3{margin:0;font-size:17px;line-height:1.3;padding-right:34px}
.ctc-areas2__n{position:absolute;top:14px;right:18px;font-family:var(--hf);font-weight:800;font-size:34px;line-height:1;color:var(--ic);opacity:.14}
@container ctc (max-width:900px){.ctc-areas2{grid-template-columns:repeat(2,minmax(0,1fr))}.ctc-apply__photo{max-width:620px}}
@container ctc (max-width:560px){.ctc-areas2{grid-template-columns:1fr;gap:12px}.ctc-areas2>li{flex-direction:row;align-items:center;gap:14px}.ctc-page .ctc-areas2>li{padding:14px 16px 16px}
 .ctc-areas2__ic{width:44px;height:44px;flex:none}.ctc-areas2__n{top:50%;transform:translateY(-50%);font-size:26px}}
@media (prefers-reduced-motion:reduce){.ctc-areas2>li::after{transition:none}}
/* ===== round 9 (user, 2026-11-20): Get in touch aside, light card ===== */
/* ===== round 10 (user, 2026-11-20): Get in touch in two columns, nothing stretched ===== */
.ctc-enq2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);grid-template-areas:"head form" "why form" "contact form" "sign form";grid-template-rows:auto auto auto 1fr;column-gap:48px;row-gap:22px;align-items:start}
.ctc-enq2>.ctc-head{grid-area:head;margin:0}
.ctc-enq2>.ctc-formcard{grid-area:form}
.ctc-enq2__why{grid-area:why;position:relative;overflow:hidden;background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px 24px 24px;box-shadow:0 1px 2px rgba(7,22,27,.04),0 14px 30px -22px rgba(7,22,27,.35)}
.ctc-enq2__why::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:linear-gradient(90deg,var(--gold),var(--t))}
.ctc-page .ctc-enq2__why>p{margin:0 0 6px;font-size:11.5px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--gold2)}
.ctc-page .ctc-enq2__why h3{margin:0 0 20px;font-size:19px;line-height:1.3}
.ctc-enq2__list{display:grid;gap:18px;list-style:none}
.ctc-page .ctc-enq2__list{margin:0;padding:0}
.ctc-enq2__list li{position:relative;display:flex;gap:14px;align-items:flex-start}
.ctc-page .ctc-enq2__list li{margin:0;padding:0}
.ctc-enq2__list li:not(:last-child)::before{content:"";position:absolute;left:19px;top:46px;bottom:-14px;border-left:2px dashed #a9c4b9}
.ctc-enq2__list li>span{flex:none;display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--ic);color:#fff;box-shadow:0 8px 16px -8px var(--ic)}
.ctc-enq2__list li>span svg{width:19px;height:19px}
.ctc-enq2__list b{display:block;font-family:var(--hf);font-size:15.5px;color:var(--n);line-height:1.3;margin:1px 0 2px}
.ctc-enq2__list small{display:block;font-size:14px;line-height:1.45;color:var(--mut)}
.ctc-enq2__contact{grid-area:contact;display:grid;gap:10px}
.ctc-enq2__contact a{display:flex;align-items:center;gap:14px;padding:13px 16px;border-radius:14px;background:#fff;border:1px solid var(--line);color:var(--n)!important;text-decoration:none!important;transition:transform .3s cubic-bezier(.2,.7,.2,1),box-shadow .3s,border-color .3s}
.ctc-enq2__contact a:hover{transform:translateY(-2px);border-color:var(--ic);box-shadow:0 14px 24px -16px var(--ic)}
.ctc-enq2__contact a>span{flex:none;display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:var(--ic);color:#fff}
.ctc-enq2__contact a>span svg{width:20px;height:20px}
.ctc-enq2__contact div{flex:1;min-width:0}
.ctc-enq2__contact small{display:block;font-size:11.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ic)}
.ctc-enq2__contact b{display:block;font-family:var(--hf);font-size:16px;overflow-wrap:anywhere}
.ctc-enq2__contact a>svg{flex:none;width:18px;height:18px;color:var(--ic);transition:transform .3s}
.ctc-enq2__contact a:hover>svg{transform:translateX(3px)}
.ctc-page .ctc-enq2__sign{grid-area:sign;max-width:none;margin:10px 0 0 6px!important;text-align:left;transform:rotate(-4deg);transform-origin:left}
@container ctc (max-width:900px){.ctc-enq2{grid-template-columns:1fr;grid-template-areas:"head" "form" "why" "contact";grid-template-rows:auto}.ctc-enq2__sign{display:none}}
@container ctc (max-width:640px){.ctc-enq2__why{padding:22px 18px 20px}}
@media (prefers-reduced-motion:reduce){.ctc-enq2__contact a,.ctc-enq2__contact a>svg{transition:none}}
"""

H = []
c = C

# ---------------------------------------------------------------- 1 HERO
fx = F["hero"]["facts"]
fact_ic = ["f-cal", "f-users", "f-badge", "f-pin"]   # solid (user, 2026-11-20)
H.append(f'''<section id="ctc-hero" class="ctc-hero">
<div class="ctc-hero__grid">
 <div class="ctc-hero__txt">
  <p class="ctc-eyebrow">{F["hero"]["label"]}</p>
  <h1>{E(COURSE)} Training Course in {COUNTRY}</h1>
  <p class="ctc-hero__sub">{E(c["hero"]["subtitle"])}</p>
  <p class="ctc-hero__desc">{E(c["hero"]["description"])}</p>
  <div class="ctc-btns">{btn("#ctc-enquire", F["hero"]["buttons"]["enquire"])}{btn(HUB, F["hero"]["buttons"]["hub"], "line")}</div>
 </div>
 <div class="ctc-hero__photo">{img("IMG-01", None, S_MEET, hero=True, pos="60% 40%")}</div>
</div>
<ul class="ctc-facts ctc-facts--full">{"".join(f'<li class="c-{ROT[i]}"><span class="ctc-ic">{I(fact_ic[i])}</span><span><b>{R(f["title"])}</b><small>{R(f["line"])}</small></span></li>' for i, f in enumerate(fx))}</ul>
</section>''')

# ---------------------------------------------------------------- 2 GLANCE
g = F["glance"]; gf = c["glance"]["facts"]
gh = g["heading"] if c["glance"]["heading_style"] == "glance" else f"What is the {E(COURSE)} Training Course?"
facts = [(g["fact_names"][0], gf["focus"], "target"), (g["fact_names"][1], gf["designed_for"], "users"), (g["fact_names"][2], gf["outcomes"], "chart")]
H.append(f'''<section id="ctc-glance" class="ctc-section ctc-sage">
<div class="ctc-wrap">
 <div class="ctc-glance2">
  <div>{head(g["label"], gh, E(c["glance"]["intro"]), "glance")}<p class="ctc-answer">{E(c["glance"]["answer"])}</p></div>
  <div class="ctc-glance2__facts">{"".join(f'<div class="ctc-frow c-{ROT[i]}"><span class="ctc-ic">{I(ic)}</span><div><h3>{n}</h3><p>{E(v)}</p></div></div>' for i, (n, v, ic) in enumerate(facts))}</div>
 </div>
 {band("book", "Explore the course", "See the ten modules, the two-day timetable, or ask us about your team.", btn("#ctc-curriculum", "See curriculum", "line") + btn("#ctc-agenda", "See agenda", "line") + btn("#ctc-enquire", "Request training"))}
</div>
</section>''')

# ---------------------------------------------------------------- 3 WHY IT MATTERS
w = c["why"]
H.append(f'''<section id="ctc-why" class="ctc-section ctc-white ctc-why">
<div class="ctc-wrap">
{head(WHY_LABEL, E(w["heading"]), E(w["intro"]))}
<div class="ctc-grid g4">{"".join(card(p["icon"], E(p["title"]), E(p["line"]), i) for i, p in enumerate(w["points"]))}</div>
</div>
</section>''')

# ---------------------------------------------------------------- 4 CHALLENGES → SKILLS → OUTCOMES
ch = c["challenges"]
def fcard(kind, small, title, icon, items, item_icon):
    rows = "".join(f'<li><b>{i + 1:02d}</b><span>{E(x)}</span>{I(item_icon)}</li>' for i, x in enumerate(items))
    return (f'<div class="ctc-fcard ctc-fcard--{kind}"><div class="ctc-fcard__head"><span>{I(icon)}</span><div><small>{small}</small><h3>{title}</h3></div>'
            f'<em>{len(items)}</em></div><ol>{rows}</ol></div>')
arrow = f'<span class="ctc-flow2__arrow" aria-hidden="true">{I("arrow")}</span>'
H.append(f'''<section id="ctc-challenges" class="ctc-section ctc-sage">
<div class="ctc-wrap">
{head("Real impact", E(ch["heading"]), E(ch["intro"]), "challenges")}
<div class="ctc-flow2">{fcard("before", "Before", "Common challenges", "x", ch["challenges"], "x")}{arrow}{fcard("skills", "The bridge", "Skills you build", "spark", ch["skills"], "spark")}{arrow}{fcard("after", "After", "Business outcomes", "check", ch["outcomes"], "check")}</div>
</div>
</section>''')

# ---------------------------------------------------------------- 5 OUTCOMES
o = c["outcomes"]
H.append(f'''<section id="ctc-outcomes" class="ctc-section ctc-white">
<div class="ctc-wrap">
{head("Learning outcomes", E(o["heading"]), E(o["intro"]))}
<div class="ctc-grid g3">{"".join(f'<div class="ctc-card ctc-hover ctc-row c-{ROT[i % 5]}"><span class="ctc-ic">{I(x["icon"])}</span><div><h3>{E(x["title"])}</h3><p>{E(x["line"])}</p></div></div>' for i, x in enumerate(o["items"]))}</div>
</div>
</section>''')

# ---------------------------------------------------------------- 6 APPLY
a = c["apply"]
H.append(f'''<section id="ctc-apply" class="ctc-section ctc-sage">
<div class="ctc-wrap">
<div class="ctc-apply__top">{head("Skills in practice", E(a["heading"]), E(a["intro"]))}<div class="ctc-apply__photo ctc-lowhide">{img("IMG-02", "16/9", S_TEAM, pos="center")}<p class="ctc-apply__chip"><span>{I("f-badge")}</span><b>{len(a["areas"])}</b> everyday work settings</p></div></div>
<ul class="ctc-areas2">{"".join(f'<li class="ctc-hover c-{ROT[i % 5]}"><span class="ctc-areas2__ic">{I(x["icon"])}</span><h3>{E(x["label"])}</h3><span class="ctc-areas2__n" aria-hidden="true">{i + 1:02d}</span></li>' for i, x in enumerate(a["areas"]))}</ul>
</div>
</section>''')

# ---------------------------------------------------------------- 7 FRAMEWORK
fw = c["framework"]
fw_ic = ["f-search", "f-bulb", "f-chat", "f-gear", "f-target"]
H.append(f'''<section id="ctc-framework" class="ctc-section ctc-dark ctc-fw">
<div class="ctc-wrap">
{head(E(fw["label"]), E(fw["heading"]), E(fw["intro"]), "framework")}
<ol class="ctc-path">{"".join(f'<li><span class="ctc-path__node c-{ROT[i % 5]}">{I(fw_ic[i % 5])}<b>{i + 1:02d}</b></span><h3>{E(b["name"])}</h3><p>{E(b["line"])}</p></li>' for i, b in enumerate(fw["blocks"]))}</ol>
<div class="ctc-path__axis" aria-hidden="true"><span>Foundation</span><i></i><span>Result</span></div>
</div>
</section>''')

# ---------------------------------------------------------------- 8 CURRICULUM
cu = c["curriculum"]; cb = F["curriculum_band"]
mod_ic = ["chart", "bulb", "chat", "people", "spark", "gear", "laptop", "shield", "refresh", "target"]
H.append(f'''<section id="ctc-curriculum" class="ctc-section ctc-white">
<div class="ctc-wrap">
{head("Course modules", E(cu["heading"]), E(cu["intro"]))}
<ol class="ctc-grid g5">{"".join(f'<li class="ctc-card ctc-hover ctc-module c-{ROT[i % 5]}" data-module="{E(m)}"><span class="ctc-module__n">{i + 1:02d}</span><span class="ctc-ic">{I(mod_ic[i % 10])}</span><h3>{E(m)}</h3></li>' for i, m in enumerate(cu["modules"]))}</ol>
{band("cal", cb["heading"], cb["line"], btn("#ctc-agenda", cb["button"]))}
</div>
</section>''')

# ---------------------------------------------------------------- 9 SCENARIOS
sc = c["scenarios"]
H.append(f'''<section id="ctc-scenarios" class="ctc-section ctc-sage">
<div class="ctc-wrap">
{head("Real workplace scenarios", E(sc["heading"]), E(sc["intro"]))}
<div class="ctc-cases">
 <ol class="ctc-cases__list">{"".join(f'<li class="ctc-case ctc-hover c-{ROT[i % 5]}"><div class="ctc-case__city"><small>Scenario {i + 1:02d}</small><b>{I("pin")}{E(x["city"])}</b></div><div class="ctc-case__body"><h3>{E(x["title"])}</h3><p>{E(x["line"])}</p></div><span class="ctc-case__skill">{E(x["skill"])}</span></li>' for i, x in enumerate(sc["cards"]))}</ol>
 {img("IMG-03", None, S_MEET, pos="25% 55%", cls="ctc-cases__photo")}
</div>
</div>
</section>''')

# ---------------------------------------------------------------- 10 WHY CHOOSE
ck = F["choose"]
H.append(f'''<section id="ctc-choose" class="ctc-section ctc-white">
<div class="ctc-wrap">
<div class="ctc-edit">
 {img("IMG-04", None, S_MEET, pos="50% 50%", cls="ctc-edit__photo")}
 <div>
  {head("Why organisations choose us", R(ck["heading"]), " ".join(R(p) for p in ck["intro"]))}
  <ol class="ctc-edit__list">{"".join(f'<li><span class="ctc-edit__n">{i + 1:02d}</span><div><h3>{R(r["title"])}</h3><p>{R(r["line"])}</p></div></li>' for i, r in enumerate(ck["reasons"]))}</ol>
 </div>
</div>
</div>
</section>''')

# ---------------------------------------------------------------- 11 AUDIENCE
au = F["audience"]
role_ic = ["briefcase", "award", "spark", "sprout", "network"]
H.append(f'''<section id="ctc-audience" class="ctc-section ctc-sage">
<div class="ctc-wrap">
{head("Audience and teams", au["heading"], R(au["intro"]), "audience")}
<div class="ctc-aud2">
 <div class="ctc-aud2__media">{img("IMG-05", "4/3", S_TEAM, pos="center")}
  <div class="ctc-range"><div class="ctc-range__top"><span>{I("users")}</span><div><b>Class size</b><small>Per group, in every format</small></div></div>
   <div class="ctc-range__bar" aria-hidden="true"><i></i></div>
   <div class="ctc-range__ends"><span><b>1</b>minimum</span><span><b>25</b>maximum</span></div></div>
 </div>
 <div class="ctc-aud2__lists">
  <div class="ctc-roles"><h3>Ideal for</h3><ul>{"".join(f'<li class="c-{ROT[i % 5]}"><span class="ctc-ic">{I(role_ic[i % 5])}</span><span>{R(x)}</span></li>' for i, x in enumerate(au["ideal_for"]))}</ul></div>
  <div class="ctc-goals"><h3>{au["consider_label"]}:</h3><ul>{"".join(f'<li>{I("check")}<span>{E(x)}</span></li>' for x in c["audience"]["goals"])}</ul></div>
 </div>
</div>
{band("question", au["band"]["heading"], R(au["band"]["line"]), btn("#ctc-enquire", au["band"]["help"]) + btn(HUB, au["band"]["hub"], "line"))}
</div>
</section>''')

# ---------------------------------------------------------------- 12 PREREQUISITES
pq = F["prereq"]; pq_ic = ["doc", "chart", "users"]
H.append(f'''<section id="ctc-prereq" class="ctc-section ctc-white">
<div class="ctc-wrap">
{head("Getting started", pq["heading"], R(pq["intro"]))}
<div class="ctc-strip">{"".join(f'<div class="c-{ROT[i]}"><span class="ctc-ic">{I(pq_ic[i])}</span><div><h3>{p["title"]}</h3><p>{R(p["line"])}</p></div></div>' for i, p in enumerate(pq["points"]))}</div>
</div>
</section>''')

# ---------------------------------------------------------------- 13 ASSESSMENT
asx = F["assess"]; as_ic = ["pen", "search", "gear", "chart"]
H.append(f'''<section id="ctc-assess" class="ctc-section ctc-sage">
<div class="ctc-wrap">
<div class="ctc-assess2">{head("Assessment and learning diagnostic", asx["heading"], R(asx["intro"]))}{img("IMG-06", "16/9", S_MEET, pos="70% 50%")}</div>
<ol class="ctc-stepper">{"".join(f'<li class="c-{ROT[i]}"><span class="ctc-stepper__dot">{i + 1}</span><div class="ctc-stepper__card ctc-hover"><span class="ctc-ic">{I(as_ic[i])}</span><h3>{s["title"]}</h3><p>{R(s["line"])}</p></div></li>' for i, s in enumerate(asx["steps"]))}</ol>
</div>
</section>''')

# ---------------------------------------------------------------- 14 LOCAL
H.append(f'''<section id="ctc-local" class="ctc-section ctc-white ctc-bleed">
<div class="ctc-bleed__photo">{img("IMG-07", None, S_MEET, pos="50% 50%")}</div>
<div class="ctc-wrap"><div class="ctc-bleed__txt">
{head(f"Adapting the programme for {COUNTRY} organisations", LOCAL["heading"], LOCAL["intro"])}
<div class="ctc-grid g2 ctc-sub">{"".join(card(ic, t, l, i) for i, (ic, t, l) in enumerate(LOCAL["points"]))}</div>
</div></div>
</section>''')

# ---------------------------------------------------------------- 15 CUSTOMISATION
cs = F["custom"]; cs_ic = ["target", "building", "users", "monitor", "layers", "handshake"]
H.append(f'''<section id="ctc-custom" class="ctc-section ctc-sage">
<div class="ctc-wrap">
{head("Flexible by design", cs["heading"], R(cs["intro"]))}
<div class="ctc-grid g3">{"".join(f'<div class="ctc-card ctc-hover ctc-opt c-{ROT[i % 5]}"><span class="ctc-ic">{I(cs_ic[i])}</span><div><h3>{o["title"]}</h3><p>{R(o["line"])}</p></div></div>' for i, o in enumerate(cs["options"]))}</div>
<div class="ctc-band ctc-band--dark"><span class="ctc-band__ic">{I("gear")}</span><div class="ctc-band__txt"><h3>{cs["banner"]["heading"]}</h3><p>Need more than a few adjustments? We build fully customised programmes around your organisation.</p></div><div class="ctc-band__btns">{btn(CUSTOM, cs["banner"]["button"])}</div></div>
</div>
</section>''')

# ---------------------------------------------------------------- 16 FORMATS
fm = F["formats"]; fm_ic = ["building", "monitor", "cal", "people"]
fcards = [f'<div class="ctc-card ctc-fmt ctc-hover c-{ROT[i]}"><span class="ctc-ic">{I(fm_ic[i])}</span><h3>{f["title"]}</h3><p>{R(f["line"])}</p></div>' for i, f in enumerate(fm["formats"])]
H.append(f'''<section id="ctc-formats" class="ctc-section ctc-white">
<div class="ctc-wrap">
{head("Training formats", fm["heading"], R(fm["intro"]))}
<div class="ctc-flank">
 <div class="ctc-flank__col">{fcards[0]}{fcards[1]}</div>
 {img("IMG-08", None, S_MEET, pos="40% 40%", cls="ctc-flank__photo")}
 <div class="ctc-flank__col">{fcards[2]}{fcards[3]}</div>
</div>
</div>
</section>''')

# ---------------------------------------------------------------- 17 HOW PARTICIPANTS LEARN
le = F["learn"]; le_ic = ["chat", "gear", "target", "bulb", "sprout"]
H.append(f'''<section id="ctc-learn" class="ctc-section ctc-sage ctc-learn">
<div class="ctc-wrap">
{head("Learning experience", le["heading"], R(le["intro"]))}
<ol class="ctc-steps">{"".join(f'<li class="ctc-step c-{ROT[i % 5]}"><span class="ctc-ic">{I(le_ic[i])}</span><h3>{s["title"]}</h3><p>{R(s["line"])}</p></li>' for i, s in enumerate(le["steps"]))}</ol>
</div>
</section>''')

# ---------------------------------------------------------------- 18 AGENDA
ag = F["agenda"]
def mins(t): h, m = t.split(":"); return int(h) * 60 + int(m)
def day_rows(d):
    rows = []
    for s_ in d["sessions"]:
        mod = s_.get("module")
        lab = f'<small>Module {mod:02d}</small>' if mod else ""
        cls = "ctc-arow ctc-arow--mod" if mod else "ctc-arow"
        rows.append((mins(s_["start"]), f'<li class="{cls}" data-session="{E(s_["name"])}"' + (f' data-module="{mod}"' if mod else "") +
                     f'><time>{s_["start"]}<span>{s_["end"]}</span></time><div>{lab}<b>{E(s_["name"])}</b></div></li>'))
    for b in ag["breaks"]:
        rows.append((mins(b["start"]), f'<li class="ctc-arow ctc-arow--break" data-break="{b["name"]}"><time>{b["start"]}<span>{b["end"]}</span></time>'
                     f'<div>{I("fork" if "Lunch" in b["name"] else "cup")}<span>{b["name"]}</span></div></li>'))
    return [r for _, r in sorted(rows, key=lambda x: x[0])]
def day_card(n, d, rows):
    return (f'<div class="ctc-dayx ctc-dayx--{n}"><div class="ctc-dayx__head"><div><span class="ctc-dayx__n">Day {n}</span><h3>{E(d["title"])}</h3></div>'
            f'<span class="ctc-dayx__time">{I("clock")}{ag["day_start"]}&ndash;{ag["day_end"]}</span></div><ol class="ctc-dayx__list">{"".join(rows)}</ol></div>')
r1, r2 = day_rows(c["agenda"]["day1"]), day_rows(c["agenda"]["day2"])
sync = f' ctc-days2--sync" style="--n:{len(r1)}' if len(r1) == len(r2) else ""   # rows line up across both days
nmods = len(c["curriculum"]["modules"])
summ = [("cal", "2", "days"), ("layers", str(nmods), "modules"), ("clock", f'{ag["day_start"]}&ndash;{ag["day_end"]}', "each day"), ("cup", str(len(ag["breaks"])), "breaks, same times")]
H.append(f'''<section id="ctc-agenda" class="ctc-section ctc-white">
<div class="ctc-wrap">
{head("Course agenda", ag["heading"], R(ag["intro"]), "agenda")}
<ul class="ctc-agbar">{"".join(f'<li class="c-{ROT[i]}"><span class="ctc-ic">{I(ic)}</span><div><b>{v}</b><small>{t}</small></div></li>' for i, (ic, v, t) in enumerate(summ))}</ul>
<div class="ctc-days2{sync}">{day_card(1, c["agenda"]["day1"], r1)}{day_card(2, c["agenda"]["day2"], r2)}</div>
<p class="ctc-venue2">{I("pin")}<span>{R(ag["group_and_venue"])}</span></p>
</div>
</section>''')

# ---------------------------------------------------------------- 19 RESOURCES
rs = F["resources"]; rs_ic = ["book", "pen", "laptop", "doc", "award"]
H.append(f'''<section id="ctc-resources" class="ctc-section ctc-sage">
<div class="ctc-wrap">
{head("Continued learning", rs["heading"], R(rs["intro"]))}
<div class="ctc-kit">
 {img("IMG-09", None, S_TEAM, pos="center", cls="ctc-kit__photo")}
 <div class="ctc-kit__panel">
  <div class="ctc-kit__head"><span>{I("folder")}</span><div><b>Every participant receives</b><small>{len(rs["items"])} resources to keep after the course</small></div></div>
  <ul>{"".join(f'<li class="c-{ROT[i % 5]}"><span class="ctc-ic">{I(rs_ic[i])}</span><div><h3>{x["title"]}</h3><p>{R(x["line"])}</p></div><span class="ctc-kit__tick">{I("check")}</span></li>' for i, x in enumerate(rs["items"]))}</ul>
 </div>
</div>
{band("sprout", "Put learning into action", "Every participant leaves with a personal action plan to use back at work.", btn("#ctc-enquire", "Plan your team's course"))}
</div>
</section>''')

# ---------------------------------------------------------------- 20 PRICING
pr = F["pricing"]; pr_ic = ["chat", "clock", "briefcase", "cal"]; pr_c = ["t", "g", "b", "p"]
H.append(f'''<section id="ctc-pricing" class="ctc-section ctc-white">
<div class="ctc-wrap">
{head("Formats and pricing", pr["heading"], R(pr["intro"]), "pricing")}
<div class="ctc-prices">{"".join(f'<div class="ctc-price ctc-hover c-{pr_c[i]}"><div class="ctc-price__top"><span class="ctc-ic">{I(pr_ic[i])}</span><h3>{name}</h3></div><div class="ctc-price__box"><small>{CURRENCY}</small><b>{amt}</b><span>{per}</span></div><p>{pr["lines"][i]}</p></div>' for i, (name, amt, per) in enumerate(PRICES))}</div>
{band("users", "Group discounts available up to 40%", R(pr["discounts"]), btn("#ctc-enquire", "Ask about team pricing"))}
</div>
</section>''')

# ---------------------------------------------------------------- 21 EVIDENCE
ev = F["evidence"]; ev_ic = ["award", "target", "chart", "handshake"]
H.append(f'''<section id="ctc-evidence" class="ctc-section ctc-sage">
<div class="ctc-wrap">
{head("Corporate evidence", EVIDENCE["heading"], EVIDENCE["intro"])}
<div class="ctc-banner">{img("IMG-10", "21/8", S_MEET, pos="50% 40%")}
 <div class="ctc-proof">{"".join(f'<div class="c-{ROT[i]}"><span class="ctc-ic">{I(ev_ic[i])}</span><h3>{p["title"]}</h3><p>{R(p["line"])}</p></div>' for i, p in enumerate(ev["points"]))}</div>
</div>
</div>
</section>''')

# ---------------------------------------------------------------- 22 REVIEWS (real, word for word)
def review(r):
    logo = r.get("logo")
    lg = f'<img src="{UP}{logo}" alt="{E(r["company"])} logo" loading="lazy" decoding="async">' if logo else ""
    ph = "" if logo else ' data-placeholder="testimonial"'
    return (f'<figure class="ctc-card ctc-review ctc-hover c-g"{ph}><div class="ctc-review__top">{lg}{I("quote")}</div>'
            f'<blockquote>“{E(r["quote"])}”</blockquote><cite><strong>{E(r["company"])}</strong><span>{E(r["course"])}</span><span>{E(r["date"])}</span></cite></figure>')
H.append(f'''<section id="ctc-reviews" class="ctc-section ctc-white">
<div class="ctc-wrap">
{head(REVIEWS_HEAD[0], REVIEWS_HEAD[1], REVIEWS_HEAD[2])}
<div class="ctc-reviews">{"".join(review(r) for r in c["reviews"]["items"])}</div>
</div>
</section>''')

# ---------------------------------------------------------------- 23 FAQ (3 course + 7 fixed)
fq = [(x["q"], x["a"]) for x in c["faq"]["course_answers"]] + [(R(x["q"]), R(x["a"])) for x in F["faq_fixed"]]
def faq(n, q, a):
    return f'<details class="ctc-faq" name="ctc-faq"><summary><b>{n}.</b><span>{E(q)}</span>{I("plus")}</summary><div class="ctc-faq__a"><p>{E(a)}</p></div></details>'
H.append(f'''<section id="ctc-faq" class="ctc-section ctc-sage">
<div class="ctc-wrap">
{head("FAQs", E(c["faq"]["heading"]), E(c["faq"]["intro"]), "faq")}
<div class="ctc-faqs"><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5))}</div><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5, 10))}</div></div>
</div>
</section>''')

# ---------------------------------------------------------------- 24 TOP 6 COURSES
co = F["courses"]
H.append(f'''<section id="ctc-courses" class="ctc-section ctc-white">
<div class="ctc-wrap">
{head("Related courses", co["heading"], R(co["intro"]))}
<div class="ctc-grid g3 ctc-courses2">{"".join(f'<a class="ctc-course2 ctc-hover c-{ROT[i % 5]}" href="{u}" target="_blank" rel="noopener"><span class="ctc-course2__art" aria-hidden="true"><span>{I(ic)}</span></span><h3>{t}</h3><p>{tl}</p><span class="ctc-course2__foot"><span>{I("cal")}2 days · All levels</span>{I("arrow")}</span></a>' for i, (ic, t, tl, u) in enumerate(TOP6))}</div>
{band("books", "Looking for something else?", f"Browse every corporate training course we deliver in {COUNTRY}.", btn(HUB, co["button"]))}
</div>
</section>''')

# ---------------------------------------------------------------- 25 LOCATIONS (accurate map)
LON0, LAT0, K = 60.6, 37.3, 33.0
CX = math.cos(math.radians(30.5))
def xy(lon, lat): return ((lon - LON0) * CX * K, (LAT0 - lat) * K)
def path(rings):
    out = []
    for r in rings:
        pts = [tuple(round(v) for v in xy(*p)) for p in r]
        s_, (px, py) = [f"M{pts[0][0]},{pts[0][1]}"], pts[0]
        for x, y in pts[1:]:
            if (x, y) == (px, py): continue
            s_.append(f"l{x-px},{y-py}"); px, py = x, y
        out.append("".join(s_) + "z")
    return "".join(out)
W = round((77.4 - LON0) * CX * K) + 20
HH = round((LAT0 - 23.5) * K) + 10
LBL = {"Peshawar": ("l", 0), "Islamabad": ("r", -7), "Rawalpindi": ("r", 11), "Lahore": ("r", 4), "Sialkot": ("r", 0),
       "Faisalabad": ("l", 0), "Multan": ("r", 0), "Quetta": ("r", 0), "Karachi": ("l", 4), "Hyderabad": ("r", 0)}
FILLS = {"Punjab": "#8fc1ad", "Sindh": "#a9d0bf", "Khyber Pakhtunkhwa": "#9cc8b6", "Balochistan": "#c4e0d3",
         "Islamabad Capital Territory": "#5f9f89", "Gilgit-Baltistan": "#b6d8c9", "Azad Kashmir": "#a3ccbb"}   # deep enough to stand out (user, 2026-11-20)
pins = []
for name in CITIES:
    lon, lat = MAP["places"][name]
    x, y = xy(lon, lat); side_, dy = LBL[name]
    tx, anchor = (x + 11, "start") if side_ == "r" else (x - 11, "end")
    pins.append(f'<g class="ctc-pin" data-city="{name}"><circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#0e4340" opacity=".2"/>'
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.6" fill="#0e4340" stroke="#fff" stroke-width="2.2"/>'
                f'<text x="{tx:.1f}" y="{y + 4.5 + dy:.1f}" text-anchor="{anchor}">{name}</text></g>')
svg = (f'<svg viewBox="0 0 {W} {HH}" role="img" aria-label="Map of {COUNTRY} showing {", ".join(CITIES)}">'
       f'<path d="{path(MAP["country"])}" fill="#c4e0d3" stroke="#0e4340" stroke-width="2" stroke-linejoin="round"/>'
       + "".join(f'<path d="{path(p["rings"])}" fill="{FILLS.get(p.get("name"), "#e3eee8")}" stroke="#fff" stroke-width="1.2" stroke-linejoin="round"/>' for p in MAP["provinces"])
       + "".join(pins) + '</svg>')
modes = [("building", "Onsite", "At your premises"), ("monitor", "Live online", "Interactive virtual class"), ("pin", "Arranged venue", "In a city of your choice")]
regions = "".join(f'<li class="c-{ROT[i % 5]}"><span class="ctc-ic">{I(ic)}</span><div><h3>{t}</h3><p>{"".join(f"<span>{c_}</span>" for c_ in REGION_CITIES[i])}</p></div></li>' for i, (ic, t, l) in enumerate(REGIONS))
H.append(f'''<section id="ctc-locations" class="ctc-section ctc-sage">
<div class="ctc-wrap">
<div class="ctc-loc3">
 <div>
  {head("Our locations", LOCATIONS["heading"], LOCATIONS["intro"])}
  <ul class="ctc-modes3">{"".join(f'<li class="c-{ROT[i]}"><span class="ctc-ic">{I(ic)}</span><div><b>{t}</b><small>{d}</small></div></li>' for i, (ic, t, d) in enumerate(modes))}</ul>
  <ol class="ctc-regions3">{regions}</ol>
 </div>
 <div class="ctc-loc3__map">
  <div class="ctc-loc3__chips"><span><b>{len(CITIES)}</b> cities</span><span><b>{len(REGIONS)}</b> regions</span><span><b>3</b> ways to deliver</span></div>
  <div class="ctc-map">{svg}</div>
  <p class="ctc-loc3__legend"><i></i>Training city · onsite, live online or at an arranged venue</p>
 </div>
</div>
</div>
</section>''')

# ---------------------------------------------------------------- 26 CTA
ct = c["cta"]
pts = [("people", "Develop your people", E(ct["point_course"])), ("chart", F["cta"]["points_fixed"]["2"], F["cta"]["point2_line"]), ("flag", *CTA_POINT3)]
H.append(f'''<section id="ctc-cta" class="ctc-cta5">
<div class="ctc-cta5__bg">{img("IMG-11", None, S_MEET, pos="85% 40%")}</div>
<div class="ctc-wrap">
 <div class="ctc-cta5__inner">
  <p class="ctc-cta5__kick"><span>Invest in {COUNTRY}</span></p>
  <h2>{E(ct["heading"])}</h2>
  <p class="ctc-cta5__lead">{E(ct["intro"])}</p>
  <div class="ctc-btns">{btn("#ctc-enquire", F["hero"]["buttons"]["enquire"])}{btn(HUB, F["cta"]["button"], "ghost")}</div>
  <ul class="ctc-cta5__pts">{"".join(f'<li><span>{I(ic)}</span><div><b>{t}</b><small>{l}</small></div></li>' for ic, t, l in pts)}</ul>
 </div>
</div>
</section>''')

# ---------------------------------------------------------------- 27 PROCESS
pc = F["process"]; pc_ic = ["chat", "doc", "check", "people", "chart"]
H.append(f'''<section id="ctc-process" class="ctc-section ctc-white">
<div class="ctc-wrap">
{head("How it works", pc["heading"], R(pc["intro"]), "process")}
<ol class="ctc-proc">{"".join(f'<li class="ctc-card ctc-hover c-{ROT[i % 5]}"><span class="ctc-proc__n">{i + 1:02d}</span><span class="ctc-ic">{I(pc_ic[i])}</span><h3>{s["title"]}</h3><p>{R(s["line"])}</p></li>' for i, s in enumerate(pc["steps"]))}</ol>
</div>
</section>''')

# ---------------------------------------------------------------- 28 ENQUIRE (form 84425 + contact panel)
en = F["enquire"]
promises = [("bolt", "Fast response", "We reply within 1 working day."),
            ("shield", "No obligation", "Get expert advice and a tailored recommendation, with no commitment."),
            ("people", "Tailored recommendation", "We suggest the best approach for your team's goals and context.")]
H.append(f'''<section id="ctc-enquire" class="ctc-section ctc-sage">
<div class="ctc-wrap">
<div class="ctc-enq2">
 {head("Get in touch", en["heading"], R(en["intro"]))}
 <div class="ctc-enq2__why">
  <p>Why work with us</p><h3>A trusted training partner for {COUNTRY}'s organisations</h3>
  <ol class="ctc-enq2__list">{"".join(f'<li class="c-{c_}"><span>{I(ic)}</span><div><b>{t}</b><small>{l}</small></div></li>' for c_, (ic, t, l) in zip(("t", "g", "b"), promises))}</ol>
 </div>
 <div class="ctc-enq2__contact">
  <a class="c-t" href="mailto:contact@knowlesti.sg"><span>{I("mail")}</span><div><small>Email us</small><b>contact@knowlesti.sg</b></div>{I("arrow")}</a>
  <a class="c-g" href="tel:{PHONE.replace(" ", "")}"><span>{I("phone")}</span><div><small>Call us</small><b>{PHONE}</b></div>{I("arrow")}</a>
 </div>
 {tag("enquire").replace('class="ctc-tagline"', 'class="ctc-tagline ctc-enq2__sign"')}
 <div class="ctc-formcard">
  <div class="ctc-formhead"><p class="ctc-formlabel">Enquiry form</p><h3>Tell us your training requirements.</h3><p>We reply within one working day.</p></div>
  <div class="ctc-form">[forminator_form id="{FORM_ID}"]</div>
  <p class="ctc-privacy">We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</p>
 </div>
</div>
</div>
</section>''')

# ---------------------------------------------------------------- GLOBAL FOOTER
quick = [("Home", SITE + "/"), ("Corporate Training Courses", HUB), ("Lunch Talks", SITE + "/lunch-talks-in-pakistan/"),
         ("Customised Training", CUSTOM), ("About Us", SITE + "/about-us/"), ("Contact Us", CONTACT)]
cats = [("Leadership Training", SITE + "/leadership-training-courses-in-pakistan/"),
        ("Communication Skills", SITE + "/communication-skills-training-courses-workshops-in-pakistan/"),
        ("Customer Service", HUB + TAB["cs"]), ("Sales Skills", HUB + TAB["sales"]), ("Problem Solving", HUB + TAB["ps"]),
        ("Teamwork and Collaboration", HUB + TAB["team"]), ("Personal Development", HUB + TAB["pd"]), ("Conflict Resolution", HUB + TAB["conf"])]
H.append(f'''<footer id="ctc-footer" class="ctc-footer"><div class="ctc-wrap"><div class="ctc-fgrid">
<div class="ctc-fcol"><a class="ctc-flogo" href="{SITE}/" target="_blank" rel="noopener" aria-label="Knowles Training Institute {COUNTRY} home"><img src="{UP}2021/02/Knowles-Training-Institute-Pakistan-logo.png" alt="" width="54" height="54" loading="lazy" decoding="async"><span><b>KNOWLES</b><span>Training Institute {COUNTRY}</span></span></a>
<p>Empowering organisations in {COUNTRY} with world-class corporate training solutions that build skills, drive performance and support business growth.</p>
<h3 class="ctc-follow">Follow Us</h3><div class="ctc-social"><a href="https://www.linkedin.com/company/knowles-training-institute/" target="_blank" rel="noopener" aria-label="Knowles Training Institute on LinkedIn (opens in a new tab)">{I("linkedin")}</a><a href="https://www.facebook.com/KnowlesTrainingInstitute" target="_blank" rel="noopener" aria-label="Knowles Training Institute on Facebook (opens in a new tab)">{I("facebook")}</a></div></div>
<div class="ctc-fcol"><h3>Quick Links</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in quick)}</ul></div>
<div class="ctc-fcol"><h3>Course Categories</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in cats)}</ul>{ext(HUB, "View All Categories " + I("arrow"), "ctc-more")}</div>
<div class="ctc-fcol ctc-fcontact"><h3>Contact Us</h3><ul>
<li>{I("mail")}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>
<li>{I("globe")}{ext(SITE + "/", "pakistan.knowlesti.com")}</li>
<li>{I("pin")}<span>Training delivered across {COUNTRY}, onsite or online</span></li>
<li>{I("clock")}<span>We reply in less than 1 working day</span></li></ul>
{ext(CONTACT, "Send an Enquiry " + I("arrow"), "ctc-more")}</div>
</div>
<div class="ctc-fbar">© {YEAR} Knowles Training Institute {COUNTRY}. All rights reserved.</div>
</div></footer>''')

JS = r"""<script>
(function(){var root=document.querySelector('.ctc-page');if(!root)return;
root.addEventListener('click',function(e){var a=e.target.closest('a[href^="#ctc-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});if(history.replaceState)history.replaceState(null,'',a.getAttribute('href'));});
var faqs=root.querySelectorAll('details.ctc-faq');faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d&&o.open)o.open=false;});});});
if('IntersectionObserver' in window&&!(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)){
root.classList.add('ctc-anim');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -6% 0px',threshold:0.06});
root.querySelectorAll('.ctc-head,.ctc-card,.ctc-areas2>li,.ctc-apply__photo,.ctc-fcard,.ctc-price,.ctc-course2,.ctc-case,.ctc-path>li,.ctc-stepper>li,.ctc-steps>li,.ctc-edit__list>li,.ctc-dayx,.ctc-agbar,.ctc-faq,.ctc-regions3>li,.ctc-modes3>li,.ctc-img,.ctc-band,.ctc-kit__panel,.ctc-proof,.ctc-map,.ctc-cta5__inner,.ctc-flow2__arrow').forEach(function(el){
 if(el.closest('#ctc-hero')||el.closest('.ctc-cta5__bg'))return;
 var i=Array.prototype.indexOf.call(el.parentElement.children,el);el.style.setProperty('--rd',Math.min(i,6)*70+'ms');el.classList.add('ctc-rv');
 el.addEventListener('transitionend',function h(ev){if(ev.target!==el||ev.propertyName!=='opacity')return;el.classList.remove('ctc-rv','is-in');el.style.removeProperty('--rd');el.removeEventListener('transitionend',h);});
 io.observe(el);});
}
})();
</script>"""

# section backgrounds + one light decoration each (user, 2026-11-20: no two neighbours alike, never bland)
LOOK = {"glance": "ctc-sage ctc-deco-star", "why": "ctc-white ctc-deco-dots", "challenges": "ctc-bg-sand ctc-deco-glow",
        "outcomes": "ctc-white ctc-deco-mtn", "apply": "ctc-bg-mint ctc-deco-star", "curriculum": "ctc-white ctc-deco-dots",
        "scenarios": "ctc-bg-sand ctc-deco-glow", "choose": "ctc-white ctc-deco-mtn", "audience": "ctc-bg-sky ctc-deco-star",
        "prereq": "ctc-white ctc-deco-dots", "assess": "ctc-sage ctc-deco-glow", "local": "ctc-white",
        "custom": "ctc-bg-sand ctc-deco-star", "formats": "ctc-white ctc-deco-dots", "learn": "ctc-bg-mint ctc-deco-mtn",
        "agenda": "ctc-white ctc-deco-glow", "resources": "ctc-bg-sand ctc-deco-star", "pricing": "ctc-white ctc-deco-dots",
        "evidence": "ctc-sage ctc-deco-mtn", "reviews": "ctc-bg-sky ctc-deco-glow", "faq": "ctc-white ctc-deco-dots",
        "courses": "ctc-bg-sand ctc-deco-star", "locations": "ctc-white ctc-deco-mtn", "process": "ctc-white ctc-deco-glow",
        "enquire": "ctc-sage ctc-deco-star"}
# a second, lighter decoration on some sections (user, 2026-11-20: "add more decorations … avoid being bland")
D2 = {"why": "ring ctc-d2--tr", "outcomes": "plus ctc-d2--tl", "curriculum": "wave ctc-d2--br", "choose": "jaali ctc-d2--tl",
      "prereq": "plus ctc-d2--br", "formats": "arc ctc-d2--br", "pricing": "ring ctc-d2--br", "faq": "jaali ctc-d2--tl",
      "locations": "ring ctc-d2--tl", "process": "wave ctc-d2--tr", "agenda": "wave ctc-d2--bl"}
for _k, _v in D2.items():
    LOOK[_k] += " ctc-d2 ctc-d2-" + _v

def _look(m):
    sid, cls = m.group(1), m.group(2).split()
    if sid[4:] in LOOK:
        cls = [x for x in cls if x not in ("ctc-white", "ctc-sage")] + LOOK[sid[4:]].split()
    return f'<section id="{sid}" class="{" ".join(cls)}"'
H = [re.sub(r'<section id="(ctc-[\w-]+)" class="([^"]*)"', _look, h_) for h_ in H]

page = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500&family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet">\n'
        f'<style>{CSS.strip()}</style>\n<div class="ctc-page">\n' + "\n".join(H) + '\n</div>\n' + JS + "\n")
# guards: one H1, no placeholders left, ids unique
assert page.count("<h1") == 1, "exactly one H1"
assert not re.search(r"\[(Country|Course|Cities|City)\]|TBD|Lorem|undefined", page), "placeholder left"
ids = re.findall(r'\sid="([^"]+)"', page)
assert len(ids) == len(set(ids)), "duplicate ids"
open(OUT, "w").write(page)
print(f"{OUT}: {len(page)} bytes")
