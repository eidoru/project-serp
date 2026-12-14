#!/usr/bin/env python3
"""Greece · Leadership mother page ("Leadership Training Courses in Greece", products/motherpages-leadership).

  python3 -I countries/Greece/motherpages-leadership/build-page.py [out.html]
  default out: shared/tools/.bridge/out/greece-motherpages-leadership.html

Stage 2, 2026-12-14. From the starter (products/motherpages-leadership/tools/starter-build.py) by way of the closest
finished builder of the same mock-up family (the mock-ups' layouts in the house finish, signed off 2026-12-08: its
section code and its CSS layers, kept below as NG and recoloured to Greece), changed as the section map says
(approved 2026-12-14, user: "1. Include Greek-inspired decorations and designs as well. Aside from that, I approve the
build."):
- the LOOK (DESIGN.md → Look): every section's layout from the Greece mock-ups (templates/sections/), the house finish
  (Style D icons on tinted tiles, eyebrows + two-tone H2s, full-width tinted sections, navy card bands) in the Greece
  palette, the mock-ups' serif headings (Source Serif 4 + Inter), a LIGHT hero (cream, the photo fading in on the right,
  4 fact tiles in a white strip), the 3px coloured foot line on cards; plus the GREEK LAYER (Q1): Greek key (meander)
  lines on the tinted panels, the card bands and the CTA, olive sprigs beside the centred lines and at a few section
  corners, the column (bank) glyph for "Organisation", one Acropolis vignette slot (BG-01, empty until Stage 4, U22);
- the WORDS: the checklist, then the live page 5705's facts (44 courses, available online and face to face, half a day
  to five days), DOMAIN.md (40 places, the reviews, the reply time), then the mock-ups' wording (their statistics,
  reviewers and case-study results dropped: Q2, Q4, Q6);
- the ENQUIRY: Forminator 9422 in an enquiry section after the CTA (Q11); every enquiry button → #ml-enquire. Elementor:
  three widget parts joined by markers (kti.elCreate / kti.elPut), the site's own footer (Q8: it already is the global
  KTI footer, 4 columns, © 2026–2027; data-site-footer).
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
FORM_ID = S.number("enquiry form id")
assert FORM_ID == 9422, FORM_ID
ENQ = "#ml-enquire"
REVIEWS = "https://knowlesti.sg/knowles-training-institute-reviews/"
_c = S.field("cities")
CITIES = [re.sub(r"\s*\(.*?\)", "", c).strip() for c in _c.split("): ", 1)[1].split(". (", 1)[0].rstrip(".").split(",")]
assert len(CITIES) == 40, CITIES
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
assert N == 44 and len(AREAS) == 6, (N, len(AREAS))
C = COURSES.__getitem__

# ---------------------------------------------------------------- photos (stand-ins: DOMAIN.md → Stand-in images; section-map.md → Photos)
# 2026-12-14 (Stage 2): the section map's BG-02 stand-in 7030 is a 1024px portrait, too narrow for the CTA band
# (layout-rules.md → Wide enough for its slot): 7039 (1914 × 822, a Greek CTA backdrop of this site) stands in instead
PHOTOS = {"IMG-01": ("2026/11/customized-corporate-training-greece-hero.webp", 7001, 1914, 822),                  # §1 hero
          "IMG-02": ("2026/11/21st-century-skills-greece-training-session-athens.webp", 7026, 1672, 941),         # §11 Greek workplace
          "IMG-03": ("2026/11/customized-corporate-training-greece-tailoring-session.webp", 7005, 1122, 1402),    # §17 card 1
          "IMG-04": ("2026/11/21st-century-skills-greece-whiteboard-patras.webp", 7028, 1024, 1536),             # §17 card 2
          "IMG-05": ("2026/11/21st-century-skills-greece-action-plan-thessaloniki.webp", 7027, 1024, 1536),      # §17 card 3
          "BG-02": ("2026/11/fear-of-networking-lunch-talk-greece-cta.webp", 7039, 1914, 822)}                   # §21 CTA
# §16: the knowlesti.sg reviewers' logos, as this site's Customized page 6936 shows them
LOGO = {"Alexandra Hospital": ("2026/11/alexandra-hospital-logo.webp", 6981, 200, 150),
        "Singapore Police Force": ("2026/11/singapore-police-force-logo.webp", 6983, 200, 150),
        "Gammon Construction": ("2026/11/gammon-construction-logo.webp", 6982, 200, 150)}


def pic(slot, pos="center", hero=False, cls="klw-img"):
    """A photo slot (D11: a 1×1 GIF on phones, so it is not downloaded there). Stand-in: data-standin."""
    src, mid, w, h = PHOTOS[slot]
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img class="{cls}" src="{UP}{src}" alt="" data-standin="{mid}" '
            f'width="{w}" height="{h}" {load} decoding="async" style="object-position:{pos}"></picture>')


def vignette(slot, where):
    """A line-drawn Acropolis vignette (DESIGN.md → Greek decorations): an image slot only (U22), empty until Stage 4,
    absolute behind the content at a corner (U24: no height of its own), a faint wash meanwhile"""
    return f'<div class="gr-vig gr-vig--{where}" data-img="{slot}" data-standin="empty" aria-hidden="true"></div>'


# ---------------------------------------------------------------- icons: line icons (24×24) for arrows, chevrons, search and the small meta glyphs
P = {
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "chart": '<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
 "msg": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 "check": '<path d="M20 6L9 17l-5-5"/>',
 "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "chevr": '<path d="M9 18l6-6-6-6"/>',
 "chevl": '<path d="M15 18l-6-6 6-6"/>',
 "search": '<circle cx="11" cy="11" r="8"/><path d="M21 21l-4.3-4.3"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 7l-10 6L2 7"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
}
BIG = {}   # no picture-card banners on this page (the featured cards are the mock-up's icon cards)


def BIGI(k, size=64):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 256 256" fill="#fff" aria-hidden="true">{BIG[k]}</svg>')


def _LINE_I(name, size=22):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')


def I(name, size=22):
    if name == "check":   # the two-tone tick
        return (f'<svg class="pt-tk" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
                '<circle cx="12" cy="12" r="11" fill="currentColor" opacity=".16"/><path d="M7 12.4l3.2 3.2L17.2 9" fill="none" '
                'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return _LINE_I(name, size)


# tone names (DESIGN.md → ROT: sky · olive · gold · teal · coral, + navy) → the colour variables of the page layer
TV = {"sky": "ptsky", "teal": "ptteal", "olive": "ptolive", "gold": "ptgold", "coral": "ptcoral", "navy": "ptnavy"}
def cv(t):
    return f' style="--c:var(--{TV[t]})"'
# every content icon is a two-tone SVG Style D icon (shared/icons, drawn by shared/tools/kti_cardart.py): a navy glyph,
# its second tone in the card's accent, the cut-outs in the tile's tint; on navy grounds white + gold
import kti_cardart as ca
SD = {"users": "people", "user": "mindset", "chart": "chart", "msg": "chat", "msgs": "chat", "cycle": "cycle", "crown": "crown",
      "book": "book", "compass": "compass", "sprout": "plant", "target": "target", "clock": "clock", "monitor": "monitor",
      "gear": "gears", "building": "org-chart", "pin": "map-pin", "star": "star", "cal": "calendar", "coffee": "coffee",
      "layers": "layers", "trophy": "trophy", "bulb": "bulb", "doc": "clipboard", "trend": "summit", "cap": "cap",
      "share": "handshake", "network": "network", "factory": "factory", "megaphone": "megaphone", "headset": "headset",
      "tools": "tools", "sliders": "puzzle", "signpost": "signpost", "flag": "summit", "spark": "rocket", "zap": "paper-plane",
      "heart": "heart", "briefcase": "briefcase", "column": "bank", "medal": "medal", "scales": "scales", "globe": "globe",
      "link": "chain", "lectern": "lectern", "eye": "eye"}
TONE = {"sky": "#004A80", "teal": "#039298", "olive": "#52671C", "gold": "#CE7E00", "coral": "#DB4F35", "navy": "#093257"}
INK = "#093257"        # the glyph on light tiles
def tint(t):
    return ca.mix(TONE[t], "#FFFFFF", 0.88)
def sd(icon, size, g, g2, d, cls="pt-sd"):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[SD.get(icon, icon)](g, g2, d)}</svg>')
def bic(icon, t, size=26):
    """a Style D icon on its tinted tile (the tile's flat tint = the icon's cut-out colour)"""
    return f'<span class="pt-ic" style="--c:var(--{TV[t]});--tile:{tint(t)}">{sd(icon, size, INK, TONE[t], tint(t))}</span>'
gic = bic
def dic(icon, size=28, d="#072845"):
    """a Style D icon on a navy ground: white glyph, gold second tone, cut-outs in the ground's colour `d`"""
    return sd(icon, size, "#FFFFFF", "#F2B94B", d, "pt-sd pt-sd--dk")
def two(a, b):
    """the two-tone H2: the second half in coral"""
    return f'{a} <span class="klw-grad">{b}</span>'
def head(eye, h2, lead=None, side=""):
    return (f'<div class="klw-head pt-head{" gr-head--side" if side else ""}"><div><p class="klw-eyebrow">{eye}</p><h2>{h2}</h2>'
            + (f'<p class="klw-lead">{lead}</p>' if lead else "") + f"</div>{side}</div>")
def tag(text, t, up=False):
    return f'<span class="pt-tag{" pt-tag--up" if up else ""}"{cv(t)}>{text}</span>'
def link(href, text, cls, tone=None):
    a = ext(href, text, cls)
    return a.replace("<a ", f"<a{cv(tone)} ", 1) if tone else a
def gband(icon, title, line, text, href):
    """the navy card band (D8: buttons outside the hero and CTA sit in one): icon · title + line · white button; a Greek key on its foot"""
    label = f'{text} {I("arrow", 18)}'
    a = f'<a class="klw-gband__btn" href="{href}">{label}</a>' if href.startswith("#") else ext(href, label, "klw-gband__btn")
    return (f'<div class="klw-gband pt-band gr-band"><div class="klw-gband__in"><span class="klw-gband__ic">{dic(icon, 48, "#072845")}</span>'
            f'<span class="klw-gband__t"><b>{title}</b>{line}</span>{a}</div></div>')
LV = {"Foundation": "f", "Intermediate": "i", "Advanced": "a"}
def lvchip(lv, word=""):
    return f'<span class="pt-lv pt-lv--{LV[lv]}">{lv}{word}</span>'


# ---------------------------------------------------------------- the Greek layer's ornaments (DESIGN.md → Greek decorations)
def sprig(size=40, flip=False, cls="gr-sprig"):
    return ""   # Tweaks 3 (user, 2026-12-14: "Remove the leafy decorations"): no olive sprigs or branches anywhere
    """an olive sprig (the mock-ups' own accent): a curved stem with seven leaves, olive #52671C; decorative only"""
    leaves = [(14, 30, -38), (20, 24, 32), (25, 21, -30), (31, 15, 36), (35, 13, -26), (41, 8, 30), (45, 5, -18)]
    lv = "".join(f'<ellipse cx="{x}" cy="{y}" rx="6.4" ry="2.4" transform="rotate({r} {x} {y})"/>' for x, y, r in leaves)
    tr = ' transform="matrix(-1 0 0 1 52 0)"' if flip else ""
    return (f'<svg class="{cls}" width="{size}" height="{round(size * 36 / 52)}" viewBox="0 0 52 36" aria-hidden="true" focusable="false">'
            f'<g{tr}><path d="M3 35C14 27 30 16 49 3" fill="none" stroke="#52671C" stroke-width="1.6" stroke-linecap="round"/>'
            f'<g fill="#52671C">{lv}</g></g></svg>')
def laurel(text, tag_="p", cls="gr-line"):
    """a centred line between two olive sprigs (U34: a line with no button is a statement line, not a band)"""
    return f'<{tag_} class="{cls}">{sprig(34)}<span>{text}</span>{sprig(34, True)}</{tag_}>'
def corner(where):
    return ""   # Tweaks 3: the leaves removed
    """a large olive branch at a section corner, absolute behind the content (U24)"""
    return f'<span class="gr-branch gr-branch--{where}" aria-hidden="true">{sprig(150, where.endswith("r"), "gr-sprig gr-sprig--big")}</span>'
# the Greek key (meander): one 16 × 12 tile, repeated along a line (CSS background; the page's <style> block, not style="")
KEY_SVG = ("<svg xmlns='http://www.w3.org/2000/svg' width='16' height='12' viewBox='0 0 16 12' fill='none' stroke='{c}' stroke-width='1.3' "
           "stroke-linecap='square'><path d='M0 .75H16M0 11.25H16'/><path d='M2.5 11.25V3.5H12.5V8.6H5.6V6H9.6'/></svg>")
def key_url(c):
    return 'url("data:image/svg+xml,' + quote(KEY_SVG.replace("{c}", c), safe=" =:/'.,-()") + '")'


H1, H2 = [], []
H = H1
def sec(sid, body, cls="klw-sec", wrap=True):
    H.append(f'<section id="ml-{sid}" class="{cls}">' + (f'<div class="klw-wrap">{body}</div>' if wrap else body) + "</section>")


# ================================================================ §1 HERO: light (cream), copy left, the photo right fading into the cream, 4 fact tiles in a white strip
htiles = [("layers", "sky", f"{N} courses", f"in {len(AREAS)} capability areas"), ("chart", "olive", "All levels", "Foundation to Advanced"),
          ("monitor", "teal", "3 formats", "Onsite / Virtual / Blended"), ("users", "gold", "Customised to", "your organisation")]
sec("hero", f'''<div class="pt-hero__ph" data-img="IMG-01">{pic("IMG-01", "60% 35%", hero=True)}</div>
<div class="klw-wrap pt-hero__in"><div class="pt-hero__copy">
<p class="klw-eyebrow">Leadership development for Greek organisations</p>
<h1 id="ml-h1"><span class="ml-l">Leadership Training</span> <span class="ml-l">Courses <span>in {COUNTRY}</span></span></h1>
<p class="pt-hero__sub">Build better leaders. Drive real business results.</p>
<p class="pt-hero__p">Practical leadership training that helps organisations strengthen managers, develop leaders and improve business performance, available both online and face to face across {COUNTRY}.</p>
<div class="pt-btns"><a class="pt-btn pt-btn--fill" href="#ml-catalogue">Browse all courses</a><a class="pt-btn pt-btn--light" href="{ENQ}">Help me choose a course</a></div></div>
<ul class="pt-htiles">{"".join(f'<li>{bic(i, t, 34)}<span><b>{a}</b><small>{b}</small></span></li>' for i, t, a, b in htiles)}</ul></div>''',
    "klw-sec pt-hero", wrap=False)

# ================================================================ §2 WHAT IS: the trust-line slot (a real fact between olive sprigs) · copy left · 4 capability cards right · the 6 facts · the course-count link
caps = [("user", "coral", "Lead yourself", "Self-awareness, confidence and personal effectiveness."),
        ("users", "sky", "Lead a team", "Clear direction, delegation and a team that performs."),
        ("sprout", "olive", "Develop others", "Coaching, feedback and growing the next leaders."),
        ("cycle", "teal", "Lead change", "Bringing people with you through change and uncertainty.")]
capA = ('<ul class="pt-capa">' + "".join(f'<li class="klw-card"{cv(t)}>{bic(i, t, 36)}<span><small>{k + 1:02d}</small><h3>{a}</h3><p>{d}</p></span></li>'
                                        for k, (i, t, a, d) in enumerate(caps)) + "</ul>")
facts = [("target", "coral", "Best for", "Managers, team leaders and high-potential talent."),
         ("flag", "sky", "Common goals", "Stronger leadership, higher performance, greater engagement."),
         ("layers", "olive", "Learning levels", "Foundation, Intermediate and Advanced."),
         ("clock", "gold", "Typical duration", "Half a day to 5 days, depending on the course."),
         ("monitor", "teal", "Delivery options", f"Onsite in {COUNTRY}, virtual (live online) or blended."),
         ("sliders", "coral", "Customisation", "Tailored to your industry, people and business priorities.")]
sec("what", laurel(f"Leadership training available both online and face to face, in {len(CITIES)} places across {COUNTRY}.", "p", "gr-line gr-trust")
    + f'''<div class="pt-what"><div class="pt-what__txt">{head("From individual contributor to organisational leader", two("What leadership training", "builds"))}
<p class="pt-what__p1"><b>Leadership training for organisations</b> equips managers and emerging leaders with the practical mindset, skills and tools to lead people, deliver results and create a positive, high-performance culture.</p>
<p><b>It matters</b> because stronger leadership drives higher engagement, better collaboration and more consistent business results, all essential for organisations in {COUNTRY}’s competitive and fast-changing environment.</p>
<p>Through structured, practical learning, your people build leadership capability, improve team performance and gain the confidence to lead through change, uncertainty and new business challenges.</p></div>
<div class="pt-capsx">{capA}</div></div>
<ul class="pt-facts klw-card">{"".join(f'<li{cv(t)}>{bic(i, t, 32)}<span><b>{a}</b>{b}</span></li>' for i, t, a, b in facts)}</ul>
<p class="pt-avail"><a href="#ml-catalogue">{sd("layers", 28, INK, TONE["coral"], "#FFFFFF")}<span>Available courses: {N} courses across {len(AREAS)} capability areas</span>{I("arrow", 18)}</a></p>''' + corner("bl"))

# ================================================================ §3 PROBLEMS: 6 cards (icon left · tag · problem · line · a real course) + the card band
probs = [("flag", "sky", "New managers", "New managers struggle after promotion.", "Help them build confidence, key leadership skills and a clear game plan.", "Leadership Skills for New Managers"),
         ("doc", "olive", "Delegation", "Managers avoid delegation.", "Build trust, let go of the right work and grow team ownership.", "Delegation and Empowerment"),
         ("users", "gold", "Coaching", "Leaders do not coach their people.", "Equip leaders with practical coaching skills to develop and retain talent.", "Coaching and Mentoring Skills"),
         ("network", "teal", "Team alignment", "Teams lack alignment and pull in different directions.", "Create clarity, strengthen collaboration and get everyone focused on shared goals.", "Leading High-Performance Teams"),
         ("msgs", "coral", "Difficult conversations", "Difficult conversations are avoided.", "Build the confidence and skills to have honest, constructive and productive conversations.", "Conflict Resolution for Leaders"),
         ("cycle", "teal", "Change", "Change efforts stall or lose momentum.", "Help leaders and teams navigate change, maintain engagement and deliver results.", "Change Management and Leadership")]
def prob(i, t, g, p, l, c):
    return (f'<li class="klw-card pt-prob"{cv(t)}>{bic(i, t, 34)}{tag(g, t, up=True)}<h3>{p}</h3><p>{l}</p>'
            + ext(C(c)["url"], f'View {c} {I("arrow", 16)}', "pt-go pt-prob__go") + "</li>")
sec("problems", head("Start with the problem", two("What are you trying to fix", "in your team?"))
    + '<ul class="pt-g3 pt-probs">' + "".join(prob(*p) for p in probs) + "</ul>"
    + gband("signpost", "Not sure which course is right?", "Tell us about your goals, team challenges or leadership priorities, and we’ll recommend the most relevant courses for your organisation.", "Get a recommendation", ENQ))

# ================================================================ §4 FEATURED: 6 cards (icon · tag · course · line; audience | level; View course)
feat = [("layers", "sky", "Leadership basics", "Foundations of Leadership", "Build a strong leadership mindset, core skills and the confidence to lead people effectively.", "New & aspiring leaders"),
        ("msgs", "olive", "Communication", "Leadership Communication", "Communicate with clarity and impact, build trust and engagement, and handle tough conversations with confidence.", "All leaders"),
        ("target", "coral", "Strategy", "Strategic Leadership", "Strengthen strategic thinking, make better decisions and lead your team towards long-term business goals.", "Experienced managers"),
        ("cycle", "teal", "Change & transformation", "Change Management and Leadership", "Lead change with clarity, engage your people and turn uncertainty into opportunity for your organisation.", "All leaders"),
        ("users", "gold", "Coaching & development", "Coaching and Mentoring Skills", "Develop your people’s potential through effective coaching, mentoring and development conversations.", "Managers & team leaders"),
        ("chart", "sky", "People performance", "Performance Management", "Set clear goals, give effective feedback and drive higher performance in a fair and motivating way.", "Team leaders & managers")]
def fcard(i, t, g, c, l, a):
    inner = (f'{bic(i, t, 40)}{tag(g, t)}<b class="pt-fc__t">{c}</b><small class="pt-fc__l">{l}</small>'
             f'<span class="pt-fc__m"><span>{I("users", 17)}{a}</span><span>{I("chart", 17)}{C(c)["level"]}</span></span>'
             f'<span class="pt-go pt-fc__go">View course {I("arrow", 16)}</span>')
    return "<li>" + link(C(c)["url"], inner, "klw-card pt-fc", t) + "</li>"
sec("featured", head("High-demand programmes", two("Six leadership courses", "teams start with"),
                     f"Proven, practical leadership programmes that build core capabilities, drive team performance and create real business impact in Greek organisations.")
    + '<ul class="pt-fcs">' + "".join(fcard(*f) for f in feat) + "</ul>")

# ================================================================ §5 CATALOGUE: the mock-up's accordion (the open bar navy, course cards 4-up inside; one open at a time)
AREA_IC = [("layers", "sky"), ("users", "olive"), ("msgs", "coral"), ("sprout", "gold"), ("chart", "sky"), ("cycle", "teal")]   # one per area of course-catalogue.md
assert len(AREA_IC) == len(AREAS), len(AREAS)
def ccourse(c, t):
    return ("<li>" + ext(c["url"], f'<b>{c["name"]}</b><small>{c["line"]}</small><em>View course {I("arrow", 16)}</em>', "klw-card pt-cc")
            .replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}"{cv(t)} ', 1) + "</li>")
acc = "".join(f'''<div class="pt-acc__it{" is-open" if k == 0 else ""}"{cv(t)}><h3 class="pt-acc__hh"><button type="button" class="pt-acc__h" aria-expanded="{"true" if k == 0 else "false"}" aria-controls="ml-area{k + 1}"><span class="pt-acc__ic">{bic(i, t, 30)}</span><span class="pt-acc__t">{a["name"]}</span><span class="pt-acc__n">{len(a["courses"])} courses</span><span class="pt-acc__chev">{I("chev", 22)}</span></button></h3>
<div class="pt-acc__p" id="ml-area{k + 1}" role="region"{"" if k == 0 else " hidden"}><p class="pt-acc__line">{a["line"]}</p><ul class="pt-acc__g">{"".join(ccourse(c, t) for c in a["courses"])}</ul></div></div>'''
              for k, (a, (i, t)) in enumerate(zip(AREAS, AREA_IC)))
sec("catalogue", head("Explore by capability", two("Browse all", "leadership courses"),
                      "Find the right leadership training for your team by capability area, from first-time leadership to strategic transformation. Open an area to see its courses.",
                      side=laurel(f"{N} leadership courses across {len(AREAS)} capability areas", "p", "gr-line gr-count"))
    + f'<div class="pt-acc">{acc}</div>')

# ================================================================ §6 PATHWAYS: 3 tinted columns (icon · title · line · level pill · 3 numbered real courses with level chips · the pathway link) + the legend
paths = [("sprout", "sky", "f", "New and aspiring leaders", "For new managers, team leaders and high-potential people taking on leadership responsibility for the first time.", "Foundation",
          ["Transitioning to Leadership", "Team Building for New Leaders", "Leadership Communication"]),
         ("users", "olive", "i", "Experienced managers", "For managers and team leaders who want to strengthen their impact, develop their people and drive higher performance.", "Intermediate",
          ["Performance Management", "Coaching and Mentoring Skills", "Leading High-Performance Teams"]),
         ("crown", "coral", "a", "Senior leaders", "For senior managers, function heads and business leaders who lead strategically and shape long-term success.", "Advanced",
          ["Adaptive Leadership", "Strategic Leadership", "Transformational Leadership"])]
def path(i, t, k_, nm, d, lv, cs):
    ol = "".join("<li>" + ext(C(c)["url"], f'<span class="pt-num">{n + 1}</span><span class="pt-pc">{c}</span>{lvchip(C(c)["level"])}') + "</li>" for n, c in enumerate(cs))
    return (f'<li class="klw-card pt-path pt-path--{k_}"{cv(t)}><div class="pt-path__top">{bic(i, t, 40)}<h3>{nm}</h3></div><p class="pt-path__d">{d}</p>'
            f'<p class="pt-path__lv">{lvchip(lv, " level")}<span class="gr-path__h">Your 3-step course pathway</span></p><ol>{ol}</ol>'
            + ext(C(cs[0])["url"], f'View recommended pathway {I("arrow", 16)}', "pt-go gr-path__go") + "</li>")
legend = [("f", "Foundation", "build essential leadership skills and confidence"), ("i", "Intermediate", "develop and apply key leadership capabilities in practice"),
          ("a", "Advanced", "tackle greater complexity, lead strategically and drive organisation-wide impact")]
lvsA = ('<div class="pt-lvs"><p class="pt-lvs__l">Course level legend</p><ol class="pt-g3">'
        + "".join(f'<li class="pt-lvs__s pt-lvs__s--{k}"><span class="pt-lvs__n">{n + 1}</span><span><strong>{a}</strong>{x[0].upper() + x[1:]}</span></li>' for n, (k, a, x) in enumerate(legend))
        + "</ol></div>")
sec("pathways", head("Choose your starting level", two("Who it’s for and", "where to start"),
                     "Different experience levels, a clear next step. Choose the pathway that fits you or your team and build leadership capability in a structured, practical way.")
    + '<ul class="pt-g3 pt-paths">' + "".join(path(*p) for p in paths) + "</ul>" + lvsA)

# ================================================================ §7 COMPARE: the mock-up's table, a navy head row (icon + course); phones: 4 stacked cards
cmp = [("layers", "Foundations of Leadership", "When you’re new to leadership or want to build a strong foundation.", "Build a core leadership mindset, skills and practical tools.", "First-time and emerging leaders."),
       ("msgs", "Leadership Communication", "When you want to communicate more clearly, confidently and with greater impact.", "Strengthen leadership communication and key conversations.", "Team leaders and managers who want to influence and engage better."),
       ("users", "Coaching and Mentoring Skills", "When you want to develop others and build a more capable, engaged team.", "Build coaching and mentoring skills to grow people’s capability and performance.", "Managers and leaders who support and develop others."),
       ("flag", "Strategic Leadership", "When you need to think longer term, align people and lead through complex change.", "Develop a strategic leadership mindset to set direction and drive organisational results.", "Senior leaders and high-potential leaders with broader responsibility.")]
RQ = ["When to choose", "Main purpose", "Best for"]
thead = '<tr><th scope="col">Aspect</th>' + "".join(f'<th scope="col">' + ext(C(c)["url"], f'{dic(i, 32, "#0D3757")}<span>{c}</span>') + "</th>" for i, c, *_ in cmp) + "</tr>"
tbody = ('<tr><th scope="row">Level</th>' + "".join(f"<td>{lvchip(C(c)['level'])}</td>" for _, c, *_ in cmp) + "</tr>"
         + "".join(f'<tr><th scope="row">{q}</th>' + "".join(f"<td>{row[2 + k]}</td>" for row in cmp) + "</tr>" for k, q in enumerate(RQ)))
ccards = "".join("<li>" + ext(C(c)["url"], f'<span class="pt-ccard__h">{dic(i, 30, "#0D3757")}<b>{c}</b></span><span class="pt-ccard__b"><span><small>Level</small>{lvchip(C(c)["level"])}</span>'
                              + "".join(f"<span><small>{q}</small>{v}</span>" for q, v in zip(RQ, (w, pu, b))) + "</span>", "klw-card pt-ccard") + "</li>"
                 for i, c, w, pu, b in cmp)
sec("compare", head("Compare before you choose", two("Compare popular", "leadership courses"))
    + f'<div class="pt-cmp klw-card"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div><ul class="pt-ccards">{ccards}</ul>')

# ================================================================ §8 JOURNEY: 5 steps down a coloured line through numbered circles (U26), the outcomes card beside them; the vignette slot
steps = [("user", "sky", "Self", "Build self-awareness, confidence and a leader’s mindset."),
         ("users", "olive", "Team", "Lead and develop a high-performing, collaborative team."),
         ("chart", "gold", "Performance", "Drive focus, accountability and stronger business results."),
         ("share", "teal", "Influence", "Build trust, engage others and lead across the organisation."),
         ("column", "navy", "Organisation", "Think bigger, set direction and lead sustainable change.")]
outcomes = ["Set a clear direction and priorities", "Communicate expectations with clarity and purpose", "Delegate effectively and build ownership",
            "Coach and develop people’s capability", "Manage performance and drive results", "Lead change with confidence and resilience"]
st = "".join(f'<li class="klw-card pt-jy"{cv(t)}><span class="pt-jy__n">{k + 1}</span>{bic(i, t, 34)}<h3>{nm}</h3><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(steps))
sec("journey", head("Leadership is built in stages", two("From first-time manager to", "organisational leader"))
    + f'<div class="pt-journey"><ol class="pt-jys">{st}</ol><div class="klw-card pt-outc"><div class="pt-outc__h">{bic("target", "coral", 30)}<span><h3>Leaders become better able to</h3><p class="pt-outc__p">What the training aims for</p></span></div><ul>'
    + "".join(f'<li>{I("check", 20)}<span>{o}</span></li>' for o in outcomes) + "</ul></div></div>" + vignette("BG-01", "br"))

# ================================================================ §9 SKILLS: 6 cards 3 × 2 (icon · stage tag · title · line) + the card band
skills = [("user", "sky", "Stage: Self", "Self-awareness", "Understand your strengths, drivers and impact as a leader."),
          ("msgs", "coral", "Stage: Team", "Communication", "Communicate with clarity, purpose and credibility."),
          ("signpost", "olive", "Stage: Performance", "Decision-making", "Make timely, balanced decisions that drive progress."),
          ("users", "teal", "Stage: Team", "People management", "Lead, engage and develop people to do their best work."),
          ("megaphone", "gold", "Stage: Influence", "Influence", "Build trust, gain commitment and bring others with you."),
          ("cycle", "teal", "Stage: Organisation", "Change leadership", "Lead through uncertainty and turn change into new opportunities.")]
sec("skills", head("What leaders actually need", two("Six capabilities that", "strengthen leadership"))
    + '<ul class="pt-skills gr-skills">' + "".join(f'<li class="klw-card pt-skill"{cv(t)}>{bic(i, t, 40)}{tag(lv, t, up=True)}<h3>{nm}</h3><p>{d}</p></li>' for i, t, lv, nm, d in skills) + "</ul>"
    + gband("book", "From knowledge to capability", "Practical, structured learning that turns leadership knowledge into real-world capability and lasting impact across your organisation.",
            "Explore leadership courses", "#ml-catalogue"))

# ================================================================ §10 APPLICATIONS: 6 function cards 3 × 2 (icon + title, 4 bullets in the accent) + a centred button row (U39: no band next to §9's)
apps = [("gear", "sky", "Operations", ["Lead process improvements", "Manage change and disruptions", "Build a high-performance routine", "Drive quality and service excellence"]),
        ("chart", "olive", "Sales", ["Lead with influence and trust", "Coach for higher performance", "Maintain focus and resilience", "Collaborate effectively with other teams"]),
        ("headset", "gold", "Customer service", ["Lead service teams with clarity", "Turn challenges into better outcomes", "Build a customer-focused mindset", "Keep teams motivated and engaged"]),
        ("users", "teal", "HR", ["Support and develop team leaders", "Drive a culture of feedback and growth", "Lead people initiatives with impact", "Strengthen engagement and retention"]),
        ("layers", "coral", "Projects", ["Lead through complexity and change", "Align stakeholders and expectations", "Keep teams focused and accountable", "Deliver results with greater collaboration"]),
        ("network", "sky", "Cross-functional teams", ["Build alignment across departments", "Lead with influence, not authority", "Resolve conflicts and remove barriers", "Turn diverse expertise into shared results"])]
def crow_(lead, line, text, href):
    """U39's centred row: a bold lead-in, the line, an outline button (no card)"""
    a = f'<a class="pt-btn gr-obtn" href="{href}">{text} {I("arrow", 18)}</a>' if href.startswith("#") else ext(href, f'{text} {I("arrow", 18)}', "pt-btn gr-obtn")
    return f'<div class="gr-row"><p><b>{lead}</b> {line}</p>{a}</div>'
sec("applications", head("Where leadership shows up", two("Leadership skills in", "everyday work"))
    + '<ul class="pt-g3 gr-apps">' + "".join(f'<li class="klw-card gr-app"{cv(t)}><div class="gr-app__h">{bic(i, t, 40)}<h3>{nm}</h3></div><ul>'
                                            + "".join(f"<li>{x}</li>" for x in bs) + "</ul></li>" for i, t, nm, bs in apps) + "</ul>"
    + crow_("Leadership for every team.", "Tell us which teams you want to develop, and we’ll show how the training applies to their work.", "Discuss your use cases", ENQ)
    + corner("br"))

# ================================================================ §11 THE GREEK WORKPLACE: the Athens photo left, 4 cards 2 × 2 right (as tall as the photo, U13); a white strip: 2 fact tiles + the small map
MAP = kb.country_map(os.path.dirname(HERE))
assert MAP.cities == ["Thessaloniki", "Athens", "Patras", "Heraklion"], MAP.cities
local = [("factory", "sky", "Industry-relevant examples", "Realistic workplace scenarios from Greek industries and organisations."),
         ("users", "olive", "Leading across cultures", "Practical tools to lead diverse teams and collaborate effectively across cultures."),
         ("briefcase", "coral", "Local workplace context", "Tailored to the realities of Greek businesses, teams and organisational dynamics."),
         ("pin", "teal", "Regional reach", "Leadership training across Greece, including Athens, Thessaloniki, Patras and Heraklion, onsite or live online.")]
ltiles = [("book", "sky", str(N), "leadership courses"), ("pin", "olive", str(len(CITIES)), f"places across {COUNTRY}")]
sec("local", head("Built for organisations in Greece", two("Leadership development in the", "Greek workplace"))
    + f'''<div class="gr-local"><div class="gr-local__ph" data-img="IMG-02">{pic("IMG-02", "55% 45%")}</div>
<ul class="gr-local__cards">{"".join(f'<li class="klw-card"{cv(t)}>{bic(i, t, 36)}<span><h3>{a}</h3><p>{b}</p></span></li>' for i, t, a, b in local)}</ul></div>
<div class="klw-card gr-lstrip">{"".join(f'<div class="gr-lstrip__t">{bic(i, t, 40)}<span><b>{a}</b>{b}</span></div>' for i, t, a, b in ltiles)}
<div class="gr-lmap">{MAP.svg("gr-map", label=f"Map of {COUNTRY} showing {MAP.sentence()}")}<ul>{"".join(f"<li>{I('pin', 16)}{x}</li>" for x in ["Athens", "Thessaloniki", "Patras", "Heraklion"])}</ul></div></div>''')

# ================================================================ §12 DELIVERY: 5 step cards with arrows in the gaps (U26) + "What you can expect"
dsteps = [("target", "sky", "Understand", "Clarify your goals, challenges and team needs."),
          ("sliders", "olive", "Configure", "Shape the programme to your context, roles and priorities."),
          ("cal", "coral", "Prepare", "Tailor content, examples and exercises for your teams."),
          ("monitor", "teal", "Deliver", "Run engaging, practical and interactive sessions: onsite, virtual or blended."),
          ("chart", "gold", "Apply", "Turn learning into action at work, with clear next steps and support.")]
expect = ["Practical, hands-on exercises", "Real workplace scenarios and cases", "Structured, ready-to-use materials", f"Onsite across {COUNTRY} or live online",
          "Active participation and team discussion", "Action planning for real impact", "Follow-up recommendations to sustain progress", "Courses at every level, Foundation to Advanced"]
xt = "".join(f"<li>{I('check', 22)}<span>{x}</span></li>" for x in expect)
dlA = ('<ol class="pt-dla">' + "".join(f'<li{cv(t)}><span class="pt-dla__n">{k + 1}</span><div class="klw-card pt-dla__c">{bic(i, t, 40)}<h3>{nm}</h3><p>{d}</p></div></li>'
                                      for k, (i, t, nm, d) in enumerate(dsteps)) + "</ol>"
       + f'<div class="pt-dlx"><div class="pt-dlx__h">{dic("doc", 56, "#072845")}<h3>What you can expect</h3></div><ul>{xt}</ul></div>')
sec("delivery", head("From brief to workplace application", two("How leadership training", "is delivered")) + dlA)

# ================================================================ §13 FORMATS: the mock-up's table, a navy head row with icons; no prices + the card band
fmts = [("coffee", "sky", "Lunch and learn", "45–90 minutes", "Quick, focused leadership insights with minimal time.", "ov", ["High-impact, time-efficient learning that sparks action."]),
        ("clock", "olive", "Half-day", "3–4 hours", "Focused skill building on a key leadership topic.", "ovb", ["Practical learning with immediate relevance."]),
        ("cal", "sky", "1-day", "6–7 hours", "Deeper development with practice and application.", "ovb", ["Builds skills, confidence and a clear plan for action."]),
        ("cal", "olive", "2-day", "2 consecutive days", "More comprehensive development for lasting change.", "ob", ["Greater depth, more practice and stronger behaviour change."]),
        ("layers", "sky", "Multi-session", "3–8 sessions<small>e.g. weekly</small>", "Sustained learning and real-world application over time.", "ovb", ["Builds momentum, reinforces new habits and drives results."]),
        ("sliders", "coral", "Custom pathway", "Flexible<small>by design</small>", "Specific organisational goals, roles or leadership journeys.", "ovb", ["Fully tailored to your context, priorities and desired outcomes."])]
DEL = {"o": "Onsite", "v": "Virtual", "b": "Blended"}
fh = [("layers", "Programme format"), ("clock", "Duration"), ("users", "Best for"), ("monitor", "Delivery options"), ("target", "Key benefits")]
def frow(i, t, nm, du, bf, dl, kbs):
    chips = "".join(f'<span class="pt-chip pt-chip--{x}">{DEL[x]}</span>' for x in dl)
    return (f'<tr><th scope="row"><span class="pt-fmt">{bic(i, t, 24)}{nm}</span></th><td data-l="Duration">{du}</td><td data-l="Best for">{bf}</td>'
            f'<td data-l="Delivery">{chips}</td><td data-l="Key benefits"><ul>' + "".join(f"<li>{I('check', 16)}<span>{x}</span></li>" for x in kbs) + "</ul></td></tr>")
sec("formats", head("Find the right format", two("Leadership training", "formats"))
    + '<div class="klw-cmp klw-fmt pt-fmtt"><table><thead><tr>' + "".join(f'<th scope="col"><span>{dic(i, 26, "#0D3757")}{x}</span></th>' for i, x in fh)
    + "</tr></thead><tbody>" + "".join(frow(*f) for f in fmts) + "</tbody></table></div>"
    + gband("signpost", "Not sure which format fits?", "Tell us about your goals, time available and audience, and we’ll help you choose the most effective format.", "Help me choose a format", ENQ))

# ================================================================ §14 STANDARD VS CUSTOMISED: 2 panels (blue-ticked · olive-ticked) + the 5 ways with the centred button (no photo: Q5)
std = ["<b>Clearly defined learning objectives</b> aligned to leadership outcomes.", "<b>A robust, research-based</b> core framework that every programme is built on.",
       "<b>High quality standards</b> for design, delivery and the learning experience.", "<b>A practical, interactive methodology</b> that drives engagement and application.",
       "<b>The essential principles</b> that ensure a strong and consistent learning foundation."]
cus = ["<b>Company scenarios</b> and real business situations that reflect your context.", "<b>Terminology and language</b> to match your industry, culture and ways of working.",
       "<b>Emphasis and audience level</b>, from new managers to senior leaders.", "<b>Exercises</b> such as cases, discussions and simulations tailored to your reality.",
       f"<b>Examples</b>, including relevant Greek and international organisational practice."]
ways = [("target", "sky", "Contextualise", "for your business"), ("users", "olive", "Personalise", "for your people"),
        ("pin", "coral", "Localise", f"for the Greek context"), ("link", "sky", "Align", "with your goals"), ("chart", "olive", "Measure", "the impact")]
def stdbox(title, sub, icon, t, k, items):
    return (f'<div class="klw-card pt-std__box pt-std__box--{k}"{cv(t)}><div class="pt-std__h">{bic(icon, t, 40)}<span><h3>{title}</h3><p class="gr-std__sub">{sub}</p></span></div><ul>'
            + "".join(f"<li>{I('check', 20)}<span>{x}</span></li>" for x in items) + "</ul></div>")
waysB = ('<div class="pt-wb klw-card"><p class="pt-wb__t">How we tailor every course</p><ol class="pt-wb__l">'
         + "".join(f'<li{cv(t)}><span class="pt-wb__c">{dic(i, 30, "#072845")}<i>{k + 1}</i></span><h4>{nm}</h4><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(ways))
         + f'</ol><p class="pt-wb__b">{ext(CUSTOM, "Discuss customised training " + I("arrow", 18), "klw-gband__btn pt-wb__btn")}</p></div>')
sec("custom", head("Standard or tailored", two("What stays standard and", "what we customise"))
    + f'<div class="pt-std">{stdbox("What stays standard", "A proven foundation that ensures quality, consistency and impact across all programmes.", "layers", "sky", "s", std)}'
      f'{stdbox("What we customise", "Targeted adjustments that make the programme relevant to your people, business and goals.", "sliders", "olive", "c", cus)}</div>'
    + waysB + corner("bl"))

# ================================================================ §15 FACILITATORS: 6 small cards in one row (icon · title · line · coloured foot line) + the italic line between olive sprigs (no band: U39)
crit = [("target", "coral", "Leadership expertise", "Deep knowledge of leadership models and current practice."),
        ("users", "sky", "Management experience", "Facilitators who have led people and teams themselves."),
        ("factory", "olive", "Industry relevance", "Examples and context that fit your sector."),
        ("lectern", "sky", "Facilitation skill", "Engaging, interactive sessions that keep people involved."),
        ("gear", "gold", "Practical application", "Tools and exercises participants can use at work."),
        ("layers", "teal", "Audience fit", "Matched to your participants’ level and roles.")]
sec("facilitators", head("Matched to your goals", two("The right expertise for", "the programme"))
    + '<ul class="gr-facs">' + "".join(f"<li class='klw-card gr-fac'{cv(t)}>{bic(i, t, 40)}<h3>{a}</h3><p>{b}</p></li>" for i, t, a, b in crit) + "</ul>"
    + laurel("<em>We match facilitator expertise to the programme objectives, participant level and organisational context.</em>", "p", "gr-line gr-facline"))

# ================================================================ §16 TESTIMONIALS: the 3 real knowlesti.sg reviews this site already quotes (home page, Customized page 6936), word for word (Q4)
revs = [("sky", "Alexandra Hospital", "Yes, since it covers highly practical communication techniques that you can use immediately in your daily customer interactions."),
        ("olive", "Singapore Police Force", "Yes, I definitely would. The program teaches you exactly how to approach closing deals and handle tough discussions with confidence."),
        ("gold", "Gammon Construction", "Yes, the communication strategies are practical enough to be used immediately in our everyday project work.")]
def rev(t, nm, q):
    f, _, w, h = LOGO[nm]
    return (f'<li class="klw-card pt-rv"{cv(t)}><span class="pt-rv__q" aria-hidden="true">“</span><blockquote>{q}</blockquote>'
            f'<p class="pt-rv__by"><span class="pt-rv__logo"><img src="{UP}{f}" alt="{nm} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
            f'<span><b>{nm}</b><small>Post-course feedback</small></span></p></li>')
sec("testimonials", head("Results in participants’ own words", two("What participants", "say"), "Written feedback from Knowles Training Institute participants, published word for word on our reviews page.")
    + '<ul class="pt-g3 pt-rvs">' + "".join(rev(*r) for r in revs) + "</ul>"
    + f'<p class="pt-more gr-line gr-more">{sprig(34)}{ext(REVIEWS, "Read all reviews " + I("arrow", 18), "pt-go")}{sprig(34, True)}</p>')

# ================================================================ §17 TRAINING IN PRACTICE: example programmes (no results claimed: Q6), a photo head with the pill and the title over it
prac = [("IMG-03", "From silos to collaboration",
         "Departments worked in silos, leading to delays and duplicated effort.",
         "Department managers in a manufacturing company.",
         "A focused leadership programme on cross-functional collaboration and influence.",
         "Designed to help managers set shared goals and hold regular cross-team check-ins."),
        ("IMG-04", "Building a stronger first-line leadership team",
         "New team leaders lacked confidence and a consistent leadership approach.",
         "Newly appointed team leaders in a retail organisation.",
         "Leadership fundamentals with practical tools for delegation, feedback and team development.",
         "Designed to give team leaders one shared approach they can use with their teams from day one."),
        ("IMG-05", "Leading through change",
         "A major organisational change created uncertainty and lowered morale.",
         "Leaders and key change champions in a services group.",
         "Change leadership training focused on communication, resilience and team support.",
         "Designed to help leaders explain the change clearly and keep their teams focused through the transition.")]
PROWS = [("target", "coral", "Challenge"), ("users", "teal", "Audience"), ("layers", "olive", "Solution"), ("monitor", "sky", "Application")]
def case(slot, nm, *vals):
    dl = "".join(f"<div><dt>{bic(ri, rt, 22)}{rk}</dt><dd>{v}</dd></div>" for (ri, rt, rk), v in zip(PROWS, vals))
    return (f'<li class="klw-card pt-case"><div class="pt-case__ph" data-img="{slot}">{pic(slot, "50% 30%")}'
            f'<span class="pt-case__tag">Example programme</span><h3>{nm}</h3></div><dl>{dl}</dl></li>')
sec("practice", head("From course to workplace", two("Leadership training", "in practice"), "Examples of how a leadership programme can be shaped around an organisation’s challenge.")
    + '<ul class="pt-g3 pt-cases">' + "".join(case(*p) for p in prac) + "</ul>")

# ================================================================ §18 INSIGHTS: 5 cards in a row (icon · title · line), no links (no real articles)
ins = [("chart", "sky", "Why good performers struggle as new managers", "Technical expertise isn’t enough. Leading people requires a different skill set."),
       ("building", "olive", "Delegation is a development skill", "It’s not just about handing over tasks: it’s about building capability and trust."),
       ("msgs", "gold", "Coaching vs managing", "Management drives results today. Coaching builds capability for tomorrow."),
       ("cycle", "teal", "Leadership during change", "Provide clarity, keep people engaged and help your team adapt with confidence."),
       ("target", "coral", "Measuring leadership behaviour after training", "Go beyond satisfaction scores. Track real changes in day-to-day leadership behaviour.")]
sec("insights", head("Think before you train", two("Leadership development", "insights"))
    + '<ul class="pt-ins5">' + "".join(f"<li class='klw-card pt-ins'{cv(t)}>{bic(i, t, 38)}<h3>{a}</h3><p>{b}</p></li>" for i, t, a, b in ins) + "</ul>")

# ================================================================ §19 RELATED TOPICS → the corporate hub 47's tabs (section-map.md, checked 2026-12-14); no brochure band (no PDF: Q7)
rel = [("users", "sky", "Organisational skills", "Build strong management capabilities and lead high-performing teams.", "1929"),
       ("msgs", "olive", "Communication skills", "Enhance clarity, influence and collaboration across your organisation.", "1922"),
       ("heart", "gold", "Personal development skills", "Strengthen self-awareness, empathy and relational leadership.", "19210"),
       ("compass", "teal", "Strategy tools", "Plan with clarity and confidence, and lead for sustainable business impact.", "19213"),
       ("share", "coral", "Conflict resolution and mediation", "Build the skills to resolve disagreements and reach better agreements.", "1923"),
       ("bulb", "sky", "Problem solving skills", "Work through complex problems and make better, more confident decisions.", "19211")]
sec("related", head("Build the next capability", two("Related corporate", "training topics"))
    + '<ul class="pt-g3 pt-rels">' + "".join("<li>" + link(f"{HUB}#elementor-tab-title-{n_}", f'{bic(i, t, 38)}<span class="pt-rel__t"><h3>{a}</h3><p>{b}</p><em>Explore {a[0].lower() + a[1:]} {I("arrow", 16)}</em></span>', "klw-card pt-rel", t) + "</li>"
                                           for i, t, a, b, n_ in rel) + "</ul>")

# ================================================================ §20 FAQ: exactly 10 (the mock-up's 4 groups set the order: definition · selection · comparison · commercial), two columns of five
QA = [
 ("What is corporate leadership training?", "A structured development programme that builds the leadership capabilities, mindset and practical skills managers and future leaders need to lead people, drive performance and support business goals."),
 ("Who is it designed for?", "New and aspiring leaders, experienced managers and team leaders, and senior leaders. Our courses are marked Foundation, Intermediate or Advanced, so each group gets the right depth."),
 ("What topics does it typically include?", "Self-awareness, communication, delegation, coaching, performance management, decision-making, influence and leading change, practised through tools and exercises your people can use at work."),
 ("How do I choose the right leadership training for my team?", "Start with the problem you want to fix and the experience of your participants. Tell us about both in the enquiry form and we will recommend the courses, level and format that fit."),
 ("Can it be tailored to our organisation?", "Yes. Every course can be contextualised with examples, scenarios and exercises from your industry and organisation, and aligned to your goals. For a programme built entirely around you, see our customised corporate training."),
 ("Do you offer different levels?", "Yes: Foundation for new and aspiring leaders, Intermediate for managers and team leaders, and Advanced for senior leaders, so you can build a pathway from one level to the next."),
 ("How is it different from general management training?", "Leadership training focuses on direction, influence and bringing people with you; management training covers planning, organising and day-to-day execution. Most managers need both."),
 ("What does a programme cost?", "It depends on the format and duration, the number of participants and how much customisation you need. Send us your requirements and we will reply with a tailored quote."),
 ("How long are the programmes?", "From a half-day session to an intensive 5-day programme. Multi-session programmes can run over several weeks."),
 (f"Can you deliver it at our premises in {COUNTRY}?", f"Yes. Our courses are available both online and face to face: onsite at your premises in {len(CITIES)} places across {COUNTRY}, including Athens, Thessaloniki, Patras and Heraklion, live online, or as a blended programme.")]
assert len(QA) == 10
def faq(k, q, a):
    return (f'<details class="klw-faq ml-faq" name="ml-faq"><summary><span class="ml-qn">{k:02d}</span><span>{q}</span><span class="ml-qc">{I("chev", 18)}</span></summary>'
            f'<div class="klw-faq__a"><p>{a}</p></div></details>')
sec("faq", head("Common questions", two("Frequently asked", "questions"), f"Quick answers about our leadership training courses in {COUNTRY}, from choosing a course to cost, duration and onsite delivery.")
    + '<div class="kaf-faq2"><div>' + "".join(faq(k + 1, *x) for k, x in enumerate(QA[:5])) + "</div><div>" + "".join(faq(k + 6, *x) for k, x in enumerate(QA[5:])) + "</div></div>",
    # Tweaks 3 (user): the "Still have a question? · Ask us anything" row removed. Tweaks 4: the comma after the body was
    # missing, so this class string was glued onto the content and the section lost ml-faqsec (user: "Fix the ml-faq section")
    "klw-sec ml-faqsec")

# ================================================================ §21 CTA: navy band, copy left (the photo on the right, no heading over it), 3 points, white + white-outline buttons (no arrows, U32), 4 service points; a Greek key on its top edge
cpts = [("book", f"{N} leadership courses"), ("target", "Practical and relevant"), ("medal", "Experienced facilitators"), ("monitor", "Onsite or live online")]   # Tweaks 4: 4 points (user)
serv = [("zap", "Fast response"), ("sliders", "Tailored recommendations"), ("monitor", "Flexible delivery"), ("headset", "End-to-end support")]
sec("cta", f'''<div class="pt-cta__ph pt-cta__ph--r" data-img="BG-02">{pic("BG-02", "70% 50%")}</div>
<div class="klw-wrap pt-cta__in"><p class="klw-eyebrow">Start the conversation</p><h2>Build better leaders <span>across your organisation</span></h2>
<p>Tell us what needs to improve and get the right programme, format and starting point for your team.</p>
<div class="pt-btns pt-ctas">{ext(HUB, "Explore our corporate training courses", "pt-btn pt-btn--fill")}<a class="pt-btn pt-btn--light" href="{ENQ}">Get a recommendation</a></div>
<ul class="pt-cpts gr-cpts">{"".join(f"<li>{dic(i, 30, '#072845')}<span>{x}</span></li>" for i, x in cpts)}</ul></div>''',
    "klw-sec pt-cta", wrap=False)

# ================================================================ ENQUIRY (the shortcode widget, Q11): navy panel + the white form card, Forminator 9422
H = H2
contacts = [("mail", "Email us", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'), ("clock", "Quick reply", "In less than 1 working day")]
rfacts = [(str(N), "leadership courses"), (str(len(CITIES)), f"places across {COUNTRY}"), ("3", "ways to train: onsite, online, blended")]
nxt = [("Send your enquiry", "Your goals, team size and preferred format."), ("We reply within 1 working day", "With questions or a first recommendation."),
       ("Receive a tailored proposal", "Courses, format, duration and a quote for your team."), ("Training delivered", f"Onsite, online or blended, anywhere in {COUNTRY}.")]
sec("enquire", f'''<div class="klw-wrap"><div class="kaf-req__grid"><div class="kaf-req__card klw-card"><p class="kw-eye">Enquiry form</p><h2 class="kw-h2">Let’s plan training for your leaders</h2>
<p class="kw-sub">Tell us about your team and your goals. We’ll get back to you in less than 1 working day.</p>
<div class="ml-form">[forminator_form id="{FORM_ID}"]</div><p class="ml-formnote">We use your details only to respond to this enquiry.</p></div>
<div class="kaf-req__side kaf-req__panel"><p class="kaf-req__eye">Get a recommendation</p>
<h3>Tell us about <span>your leaders</span></h3>
<p class="ml-reqp">One short form is all it takes. We’ll reply with the courses, format and duration that fit your team.</p>
<ul class="ml-reqf">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in rfacts)}</ul>
<p class="ml-reqnh">What happens next</p><ol class="ml-next">{"".join(f"<li><span class='ml-nn'>{k + 1}</span><span><b>{a}</b>{b}</span></li>" for k, (a, b) in enumerate(nxt))}</ol>
<ul class="ml-reqc">{"".join(f"<li><span class='gr-rc'>{I(i, 20)}</span><span><b>{a}</b>{b}</span></li>" for i, a, b in contacts)}</ul></div></div></div>''', "kaf-req gr-req", wrap=False)

# ================================================================ TWEAKS 2 (user, 2026-12-14): 14 sections redesigned, "Redesign ml-what … ml-related"
# (no replacement named → PIPELINE.md → Stage 3: two labelled options, A and B, in each section, one under the other; the
# section head stays, then Option A, then Option B; the words and links are the same as above). §17: SVG icons replace
# the photos in both options (user: "Redesign ml-practice to use SVG icons instead of images"). ml-popular = §7 (its
# H2 "Compare popular leadership courses"; the section's id is ml-compare). The next round keeps the picks.
def opt(letter, name, body):
    return f'<div class="t2-opt"><p class="t2-opt__l"><b>Option {letter}</b>{name}</p>{body}</div>'
def swap(sid, body):
    k = next(n for n, h in enumerate(H1) if h.startswith(f'<section id="ml-{sid}"'))
    cls = re.match(r'<section id="ml-[a-z]+" class="([^"]+)"', H1[k]).group(1)
    H1[k] = f'<section id="ml-{sid}" class="{cls}"><div class="klw-wrap">{body}</div></section>'
def clink(c, inner, cls, t=None):
    """a course link (new tab) with the course page's title, as §5 has it"""
    a = ext(c["url"], inner, cls).replace("<a ", f'<a title="{c["name"]} Training Course in {COUNTRY}" ', 1)
    return a.replace("<a ", f"<a{cv(t)} ", 1) if t else a
def tk(n=20):
    return I("check", n)
ARR = I("arrow", 16)

def chips(dl):
    return "".join(f'<span class="pt-chip pt-chip--{x}">{DEL[x]}</span>' for x in dl)
CT = ["sky", "olive", "gold", "coral"]
# ---- Tweaks 3 (user, 2026-12-14): the picks kept (featured A, journey A, skills B, applications B, local A, formats B,
# custom A, practice A, related A), with the user's fixes; new options A / B (t3-*) for what, catalogue, pathways,
# compare and delivery ("For the ones I don't like, find me other designs"). Tweaks 2's other options removed.
def opt3(letter, name, body):
    return opt(letter, name, body)

# §2 what · NEW options (rejected so far: the original, Tweaks 2 A editorial + navy panel, Tweaks 2 B ladder)
P3 = [("What it is", "book", "sky", "<b>Leadership training for organisations</b> equips managers and emerging leaders with the practical mindset, skills and tools to lead people, deliver results and create a positive, high-performance culture."),
      ("Why it matters", "target", "coral", f"Stronger leadership drives higher engagement, better collaboration and more consistent business results, all essential for organisations in {COUNTRY}’s competitive and fast-changing environment."),
      ("What changes", "chart", "olive", "Through structured, practical learning, your people build leadership capability, improve team performance and gain the confidence to lead through change, uncertainty and new business challenges.")]
P2 = "".join(f"<p>{x}</p>" for *_, x in P3).replace("<p>Stronger", "<p><b>It matters</b> because stronger")
AVAIL = f'<p class="pt-avail"><a href="#ml-catalogue">{sd("layers", 28, INK, TONE["coral"], "#FFFFFF")}<span>Available courses: {N} courses across {len(AREAS)} capability areas</span>{I("arrow", 18)}</a></p>'
# §4 featured · PICKED A (numbered index)
def fA(k, i, t, g, c, l, a):
    inner = (f'<span class="t2-fa__n">{k + 1:02d}</span><span class="t2-fa__b"><span class="t2-fa__tg">{g}</span><b>{c}</b><small>{l}</small>'
             f'<span class="t2-fa__m"><span>{I("users", 16)}{a}</span>{lvchip(C(c)["level"])}</span></span><span class="t2-fa__go">{I("arrow", 18)}</span>')
    return "<li>" + clink(C(c), inner, "t2-fa__row", t) + "</li>"
swap("featured", head("High-demand programmes", two("Six leadership courses", "teams start with"),
                      "Proven, practical leadership programmes that build core capabilities, drive team performance and create real business impact in Greek organisations.")
     + '<ol class="t2-fa">' + "".join(fA(k, *f) for k, f in enumerate(feat)) + "</ol>")

# §5, §6, §7: Tweaks 4 options (below)

# §8 journey: Tweaks 4 (below)

# §9 skills · PICKED B (tinted tiles)
swap("skills", head("What leaders actually need", two("Six capabilities that", "strengthen leadership"))
     + '<ul class="t2-sb">' + "".join(f'<li style="--c:var(--{TV[t]});--tile:{tint(t)}"><div class="t2-sb__top">{tag(lv, t, up=True)}{sd(i, 60, INK, TONE[t], tint(t))}</div><h3>{nm}</h3><p>{d}</p></li>' for i, t, lv, nm, d in skills) + "</ul>"
     + gband("book", "From knowledge to capability", "Practical, structured learning that turns leadership knowledge into real-world capability and lasting impact across your organisation.",
             "Explore leadership courses", "#ml-catalogue"))

# §10 applications · PICKED B (navy-headed cards)
swap("applications", head("Where leadership shows up", two("Leadership skills in", "everyday work"))
     + '<ul class="t2-ab">' + "".join(f'<li class="klw-card"{cv(t)}><div class="t2-ab__h">{dic(i, 32, "#093257")}<h3>{nm}</h3></div><ul>' + "".join(f"<li>{tk(18)}<span>{x}</span></li>" for x in bs) + "</ul></li>"
                                     for i, t, nm, bs in apps) + "</ul>"
     + crow_("Leadership for every team.", "Tell us which teams you want to develop, and we’ll show how the training applies to their work.", "Discuss your use cases", ENQ))

# §11 local · PICKED A (map-led, no photo: IMG-02 leaves the page)
CITY4 = ["Athens", "Thessaloniki", "Patras", "Heraklion"]
PIN = I("pin", 16)
swap("local", head("Built for organisations in Greece", two("Leadership development in the", "Greek workplace"))
     + f'<div class="t2-la"><div class="t2-la__map"><p class="t2-la__eye">Across {COUNTRY}</p>{MAP.svg("gr-map", label=f"Map of {COUNTRY} showing {MAP.sentence()}")}'
       f'<ul class="t2-la__cities">{"".join(f"<li>{PIN}{x}</li>" for x in CITY4)}</ul>'
       f'<div class="t2-la__nums">{"".join(f"<span><b>{a}</b>{b}</span>" for i, t, a, b in ltiles)}</div></div>'
       '<ol class="t2-la__pts">' + "".join(f'<li{cv(t)}>{bic(i, t, 36)}<span><h3>{a}</h3><p>{b}</p></span></li>' for i, t, a, b in local) + "</ol></div>")

# §12 delivery: Tweaks 4 (below)

# §13 formats: Tweaks 4 (below)

# §14 custom · PICKED A (split card); every check item two lines (user: "each check item must wrap to 2 lines")
SUB_S, SUB_C = "A proven foundation that ensures quality, consistency and impact across all programmes.", "Targeted adjustments that make the programme relevant to your people, business and goals."
swap("custom", head("Standard or tailored", two("What stays standard and", "what we customise"))
     + f'<div class="t2-xa"><div class="t2-xa__s"><div class="t2-xa__hd">{dic("layers", 40, "#093257")}<span><h3>What stays standard</h3><p>{SUB_S}</p></span></div><ul>{"".join(f"<li>{tk(20)}<span>{x}</span></li>" for x in std)}</ul></div>'
       f'<span class="t2-xa__plus" aria-hidden="true">+</span>'
       f'<div class="t2-xa__c"><div class="t2-xa__hd">{bic("sliders", "olive", 40)}<span><h3>What we customise</h3><p>{SUB_C}</p></span></div><ul>{"".join(f"<li>{tk(20)}<span>{x}</span></li>" for x in cus)}</ul></div></div>'
       '<p class="t2-xa__wl">How we tailor every course</p><ol class="t2-xa__ways">'
     + "".join(f'<li class="klw-card"{cv(t)}>{bic(i, t, 34)}<b>{nm}</b><span>{d}</span></li>' for i, t, nm, d in ways)
     + f'</ol><p class="t2-xa__btn">{ext(CUSTOM, "Discuss customised training " + I("arrow", 18), "pt-btn gr-obtn")}</p>')

# §17 practice · PICKED A (icon-headed cards; no photos: IMG-03–05 leave the page)
PIC = {"IMG-03": ("network", "sky"), "IMG-04": ("flag", "olive"), "IMG-05": ("cycle", "coral")}
def pdl(vals):
    return "".join(f"<div><dt>{bic(ri, rt, 22)}{rk}</dt><dd>{v}</dd></div>" for (ri, rt, rk), v in zip(PROWS, vals))
swap("practice", head("From course to workplace", two("Leadership training", "in practice"), "Examples of how a leadership programme can be shaped around an organisation’s challenge.")
     + '<ul class="t2-pa3">' + "".join(f'<li class="klw-card t2-pc"{cv(PIC[s][1])}><div class="t2-pc__h" style="--tile:{tint(PIC[s][1])}"><span class="t2-pc__pill">Example programme</span>{sd(PIC[s][0], 88, INK, TONE[PIC[s][1]], tint(PIC[s][1]))}</div><h3>{nm}</h3><dl>{pdl(v)}</dl></li>'
                                       for s, nm, *v in prac) + "</ul>")

# §19 related · PICKED A (link list)
swap("related", head("Build the next capability", two("Related corporate", "training topics"))
     + '<ul class="t2-ra">' + "".join("<li>" + link(f"{HUB}#elementor-tab-title-{n_}", f'{bic(i, t, 36)}<span><h3>{a}</h3><p>{b}</p></span><span class="t2-ra__go">{I("arrow", 18)}</span>', "t2-ra__r", t) + "</li>"
                                     for i, t, a, b, n_ in rel) + "</ul>")

# ================================================================ TWEAKS 4 (user, 2026-12-14): "Generate 5 options for ml-what · more design options for
# ml-catalogue · I still don't like ml-pathways · more design options for ml-compare · redesign t2-ja__out in ml-journey · option B in
# ml-delivery · redesign ml-formats · fix the ml-faq section · the CTA's points: 4, across the content width, equal spacing".
# New options (t4-*) replace Tweaks 3's in §2, 5, 6, 7; the §8 outcomes panel and §13 get options; §12 keeps Tweaks 3's B.
def cvt(t):
    return f' style="--c:var(--{TV[t]});--tile:{tint(t)}"'
ROMAN = ["I", "II", "III", "IV"]
def dux(du):
    """a duration on one line: '3–8 sessions<small>e.g. weekly</small>' → '3–8 sessions · e.g. weekly'"""
    return du.replace("<small>", " · ").replace("</small>", "")

# §2 what · five options (rejected: the original, Tweaks 2 A editorial / B ladder, Tweaks 3 A three answers / B colour mosaic)
w4A = ('<div class="t4-wd"><div class="t4-wd__entry klw-card"><p class="t4-wd__hw"><b>leadership training</b><i>/ˈliːdəʃɪp ˈtreɪnɪŋ/</i><em>noun</em></p><ol>'
       + "".join(f'<li{cv(t)}><span class="t4-wd__q">{k + 1}. {q}</span><p>{x}</p></li>' for k, (q, i, t, x) in enumerate(P3)) + "</ol></div>"
       + '<div class="t4-wd__side"><p class="t4-wd__l">It builds four capabilities</p><ol>'
       + "".join(f'<li{cv(t)}><span class="t4-wd__rn">{ROMAN[k]}</span><span><b>{a}</b>{d}</span></li>' for k, (i, t, a, d) in enumerate(caps)) + "</ol></div></div>"
       + '<dl class="t4-wd__fx">' + "".join(f'<div{cv(t)}><dt>{a}</dt><dd>{b}</dd></div>' for i, t, a, b in facts) + "</dl>" + AVAIL)
w4B = (f'<div class="t4-wt"><div class="t4-wt__ped" aria-hidden="true">{dic("column", 38, "#093257")}</div><p class="t4-wt__arch">{P3[0][3]}</p>'
       '<ul class="t4-wt__cols">' + "".join(f'<li{cv(t)}><span class="t4-wt__cap" aria-hidden="true"></span><div class="t4-wt__shaft">{bic(i, t, 40)}<h3>{a}</h3><p>{d}</p></div></li>' for i, t, a, d in caps)
       + '</ul><dl class="t4-wt__base">' + "".join(f'<div{cv(t)}><dt>{sd(i, 24, INK, TONE[t], "#FFFFFF")}{a}</dt><dd>{b}</dd></div>' for i, t, a, b in facts)
       + '</dl><span class="t4-wt__step" aria-hidden="true"></span><span class="t4-wt__step t4-wt__step--2" aria-hidden="true"></span></div>'
       + '<div class="t4-wt__why">' + "".join(f'<div{cv(t)}><p class="t4-wt__q">{bic(i, t, 30)}{q}</p><p>{x}</p></div>' for q, i, t, x in P3[1:]) + "</div>" + AVAIL)
w4C = (f'<p class="t4-ws__big">{P3[0][3]}</p><div class="t4-ws__two">'
       + "".join(f'<div{cv(t)}><p class="t4-ws__q">{q}</p><p>{x}</p></div>' for q, i, t, x in P3[1:]) + "</div>"
       + '<ul class="t4-ws__caps">' + "".join(f'<li{cv(t)}>{bic(i, t, 52)}<b>{a}</b><span>{d}</span></li>' for i, t, a, d in caps) + "</ul>"
       + '<dl class="t4-ws__fx">' + "".join(f'<div><dt>{dic(i, 26, "#0D3757")}{a}</dt><dd>{b}</dd></div>' for i, t, a, b in facts) + "</dl>" + AVAIL)
WT = [("What it is", "book", "sky"), ("Why it matters", "target", "coral"), ("What changes", "chart", "olive"), ("What it builds", "layers", "teal"), ("At a glance", "doc", "gold")]
wxp = [f'<div class="t4-wx__ph">{bic(i, t, 56)}<h3>{q}</h3></div><p class="t4-wx__lead">{x}</p>' for q, i, t, x in P3]
wxp.append('<div class="t4-wx__ph">' + bic("layers", "teal", 56) + '<h3>Four capabilities it builds</h3></div><ul class="t4-wx__caps">'
           + "".join(f'<li{cv(t)}>{bic(i, t, 34)}<span><b>{a}</b>{d}</span></li>' for i, t, a, d in caps) + "</ul>")
wxp.append('<div class="t4-wx__ph">' + bic("doc", "gold", 56) + '<h3>Leadership training at a glance</h3></div><dl class="t4-wx__fx">'
           + "".join(f'<div{cv(t)}><dt>{sd(i, 24, INK, TONE[t], "#FFFFFF")}{a}</dt><dd>{b}</dd></div>' for i, t, a, b in facts) + "</dl>")
w4D = ('<div class="t4-wx" data-tabs><div class="t4-wx__tabs" role="tablist" aria-label="About leadership training" aria-orientation="vertical">'
       + "".join(f'<button type="button" role="tab" class="t4-wx__tab" aria-selected="{"true" if k == 0 else "false"}"{cv(t)}>{bic(i, t, 28)}<span><small>{k + 1:02d}</small><b>{q}</b></span>{I("chevr", 18)}</button>'
                 for k, (q, i, t) in enumerate(WT))
       + '</div><div class="t4-wx__ps">' + "".join(f'<div class="t4-wx__p" role="tabpanel"{"" if k == 0 else " hidden"}{cv(WT[k][2])}>{x}</div>' for k, x in enumerate(wxp)) + "</div></div>" + AVAIL)
w4E = ('<div class="t4-wb"><div class="t4-wb__top"><div class="t4-wb__t t4-wb__t--main">' + f'<p class="t4-wb__l">{P3[0][0]}</p><p class="t4-wb__big">{P3[0][3]}</p>{dic("column", 64, "#093257")}</div><div class="t4-wb__side">'
       + "".join(f'<div class="t4-wb__t t4-wb__t--{("why", "chg")[k]}"{cv(t)}><p class="t4-wb__l">{bic(i, t, 30)}{q}</p><p>{x}</p></div>' for k, (q, i, t, x) in enumerate(P3[1:]))
       + '</div></div><div class="t4-wb__caps">' + "".join(f'<div class="t4-wb__t t4-wb__t--cap"{cvt(t)}>{sd(i, 48, INK, TONE[t], tint(t))}<h3>{a}</h3><p>{d}</p></div>' for i, t, a, d in caps)
       + '</div><div class="t4-wb__fxs">' + "".join(f'<div class="t4-wb__t t4-wb__t--fx"{cv(t)}><b>{a}</b><span>{b}</span></div>' for i, t, a, b in facts) + "</div></div>" + AVAIL)
swap("what", laurel(f"Leadership training available both online and face to face, in {len(CITIES)} places across {COUNTRY}.", "p", "gr-line gr-trust")
     + head("From individual contributor to organisational leader", two("What leadership training", "builds"))
     + opt("A", "Dictionary entry: the three answers as the numbered senses of a definition; the four capabilities as Roman numerals beside it; the facts as a spec sheet", w4A)
     + opt("B", "Greek temple: the definition as the architrave, the four capabilities as columns, the six facts on the base steps; why it matters and what changes under it", w4B)
     + opt("C", "Statement: the definition as one large serif line, two short columns under it, the capabilities as an open icon row, the facts in a navy band", w4C)
     + opt("D", "Explorer: five tabs down the left (what it is, why it matters, what changes, what it builds, at a glance); one answer at a time on the right", w4D)
     + opt("E", "Bento grid: the definition in a large navy tile, why and what changes beside it, then four capability tiles and six fact tiles", w4E))

# §5 catalogue · three new options (rejected: the accordion, Tweaks 2 tabs / directory, Tweaks 3 area rows / filter grid)
BY_LV = {lv: [(c, a, t) for a, (i, t) in zip(AREAS, AREA_IC) for c in a["courses"] if c["level"] == lv] for lv in LV}
assert sum(len(v) for v in BY_LV.values()) == N, {k: len(v) for k, v in BY_LV.items()}
c4A = ('<div class="t4-cb">' + "".join(
    f'<div class="t4-cb__{k_} t4-cb__col"><div class="t4-cb__h"><span class="pt-lv pt-lv--{k_}">{lv}</span><b>{len(BY_LV[lv])} courses</b><p>{x[0].upper() + x[1:]}.</p></div><ul>'
    + "".join("<li>" + clink(c, f'<small>{a["name"]}</small><b>{c["name"]}</b>', "t4-cb__c", t) + "</li>" for c, a, t in BY_LV[lv]) + "</ul></div>"
    for k_, lv, x in legend) + "</div>")
c4B = ('<div class="t4-cs">' + "".join(
    f'<div class="t4-cs__r"{cv(t)}><div class="t4-cs__a">{bic(i, t, 40)}<h3>{a["name"]}</h3><small>{len(a["courses"])} courses</small><p>{a["line"]}</p>'
    f'<span class="t4-cs__nav"><button type="button" class="t4-cs__b" data-d="-1" aria-label="Scroll back">{I("chevl", 18)}</button><button type="button" class="t4-cs__b" data-d="1" aria-label="Scroll on">{I("chevr", 18)}</button></span></div>'
    '<ul class="t4-cs__track">' + "".join("<li>" + clink(c, f'<b>{c["name"]}</b><small>{c["line"]}</small>{lvchip(c["level"])}', "klw-card t4-cs__c", t) + "</li>" for c in a["courses"]) + "</ul></div>"
    for a, (i, t) in zip(AREAS, AREA_IC)) + "</div>")
AZ = sorted(((c, a, t) for a, (i, t) in zip(AREAS, AREA_IC) for c in a["courses"]), key=lambda x: x[0]["name"].lower())
AZG = {}
for c, a, t in AZ:
    AZG.setdefault(c["name"][0].upper(), []).append((c, a, t))
def azq(c, a):
    return re.sub(r"[^a-z0-9 ]", "", f'{c["name"]} {a["name"]} {c["level"]} {c["line"]}'.lower())
c4C = ('<div class="t4-cz" data-search><div class="t4-cz__bar"><label class="t4-cz__lab" for="ml-cz-q">Find a course</label>'
       f'<span class="t4-cz__in">{I("search", 20)}<input id="ml-cz-q" type="search" placeholder="Type a topic, e.g. coaching or change" autocomplete="off"></span>'
       f'<p class="t4-cz__n" aria-live="polite"><b>{N}</b> of {N} courses, A to Z</p></div><div class="t4-cz__g">'
       + "".join(f'<div class="t4-cz__grp"><p class="t4-cz__L">{L}</p><ul>' + "".join(f'<li data-q="{azq(c, a)}">' + clink(c, f'<i class="t4-dot"></i><span><b>{c["name"]}</b><small>{a["name"]} · {c["level"]}</small></span>', "t4-cz__c", t) + "</li>" for c, a, t in its) + "</ul></div>"
                 for L, its in AZG.items())
       + '</div><p class="t4-cz__none" hidden>No course matches that word. Try another, or <a href="#ml-enquire">ask us for a recommendation</a>.</p></div>')
swap("catalogue", head("Explore by capability", two("Browse all", "leadership courses"),
                       "Find the right leadership training for your team by capability area, from first-time leadership to strategic transformation.",
                       side=laurel(f"{N} leadership courses across {len(AREAS)} capability areas", "p", "gr-line gr-count"))
     + opt("A", "Level board: three columns, Foundation, Intermediate and Advanced, every course listed under its level with its area", c4A)
     + opt("B", "Shelves: one row per area, its courses on a shelf you scroll sideways (arrows or swipe)", c4B)
     + opt("C", "Search and A to Z: type a word to filter; every course listed alphabetically under its letter", c4C))

# §6 pathways · three new options (rejected: 3 columns, Tweaks 2 rising levels / arrow rows, Tweaks 3 level switcher / matrix)
p4A = ('<div class="t4-px klw-card">' + "".join(
    f'<div class="t4-px__r"{cv(t)}><div class="t4-px__l">{bic(i, t, 40)}<span><small>{lv} line</small><h3>{nm}</h3><p>{d}</p></span></div>'
    '<ol class="t4-px__st">' + "".join("<li>" + clink(C(c), f'<span class="t4-px__dot" aria-hidden="true"></span><small>Stop {n + 1}</small><b>{c}</b>', "t4-px__c") + "</li>" for n, c in enumerate(cs)) + "</ol>"
    + ext(C(cs[0])["url"], f"Start here {ARR}", "pt-go t4-px__go") + "</div>"
    for i, t, k_, nm, d, lv, cs in paths) + "</div>")
p4B = ('<p class="t4-pr__cap">One road from first-time leader to senior leader: start at the step that fits.</p><div class="t4-pr">' + "".join(
    f'<div class="t4-pr__seg"{cvt(t)}><div class="t4-pr__h">{bic(i, t, 36)}<span><h3>{nm}</h3>{lvchip(lv, " level")}</span></div><p class="t4-pr__d">{d}</p>'
    '<ol class="t4-pr__road">' + "".join("<li>" + clink(C(c), f'<span class="t4-pr__n">{3 * k + n + 1}</span><b>{c}</b>', "t4-pr__c") + "</li>" for n, c in enumerate(cs)) + "</ol>"
    + ext(C(cs[0])["url"], f"Start at step {3 * k + 1} {ARR}", "pt-go t4-pr__go") + "</div>"
    for k, (i, t, k_, nm, d, lv, cs) in enumerate(paths)) + "</div>")
p4C = ('<ul class="t4-pt">' + "".join(
    f'<li{cvt(t)}><div class="t4-pt__main"><p class="t4-pt__eye">Leadership pathway {k + 1} of 3</p><h3>{nm}</h3><p class="t4-pt__d">{d}</p><ol class="t4-pt__route">'
    + "".join("<li>" + clink(C(c), f'<small>Stop {n + 1}</small><b>{c}</b>', "t4-pt__c") + "</li>" for n, c in enumerate(cs)) + "</ol></div>"
    f'<div class="t4-pt__stub">{bic(i, t, 44)}<dl><div><dt>Level</dt><dd>{lvchip(lv)}</dd></div><div><dt>Courses</dt><dd>3</dd></div></dl>'
    + ext(C(cs[0])["url"], f"View pathway {ARR}", "pt-btn t4-pt__btn") + "</div></li>"
    for k, (i, t, k_, nm, d, lv, cs) in enumerate(paths)) + "</ul>")
swap("pathways", head("Choose your starting level", two("Who it’s for and", "where to start"),
                      "Different experience levels, a clear next step. Choose the pathway that fits you or your team and build leadership capability in a structured, practical way.")
     + opt("A", "Metro map: one coloured line per audience, its three courses as the stops, “Start here” at the end of each line", p4A)
     + opt("B", "One road: the nine courses as one numbered road from step 1 to 9, in three coloured stretches (one per audience)", p4B)
     + opt("C", "Boarding passes: one ticket per audience, the three courses as the route, a tear-off stub with the level and the button", p4C))

# §7 compare · three new options (rejected: the table, Tweaks 2 navy heads / situations, Tweaks 3 colour-head cards / compare rows)
R7 = ["When to choose", "Main purpose", "Best for"]
def h2h(side):
    out = []
    for k, ((i, c, w, pu, b), t) in enumerate(zip(cmp, CT)):
        cells = [f'<div class="t4-mh__x t4-mh__x--h s{side} r1"{cv(t)}>{dic(i, 36, TONE[t])}<span><b>{c}</b>{lvchip(C(c)["level"])}</span></div>']
        cells += [f'<div class="t4-mh__x s{side} r{n + 2}"><small>{q}</small><p>{v}</p></div>' for n, (q, v) in enumerate(zip(R7, (w, pu, b)))]
        cells.append(f'<div class="t4-mh__x t4-mh__x--f s{side} r5">' + clink(C(c), f"View course {ARR}", "pt-btn t4-mh__btn", t) + "</div>")
        out.append(f'<div class="t4-mh__g" data-s="{side}" data-i="{k}"{"" if k == side else " hidden"}>' + "".join(cells) + "</div>")
    return "".join(out)
def h2hsel(side):
    return (f'<label class="t4-mh__sel"><span>{("Compare", "with")[side]}</span><select data-s="{side}">'
            + "".join(f'<option value="{k}"{" selected" if k == side else ""}>{c}</option>' for k, (i, c, *_) in enumerate(cmp)) + "</select></label>")
m4A = ('<div class="t4-mh" data-h2h><div class="t4-mh__bar">' + h2hsel(0) + '<span class="t4-mh__vs" aria-hidden="true"></span>' + h2hsel(1) + '</div><div class="t4-mh__grid">'
       + '<span class="t4-mh__lab t4-mh__lab--vs r1" aria-hidden="true">vs</span>' + "".join(f'<span class="t4-mh__lab r{n + 2}" aria-hidden="true">{q}</span>' for n, q in enumerate(R7))
       + h2h(0) + h2h(1) + "</div></div>")
m4B = ('<div class="t4-msp"><p class="t4-msp__axis" aria-hidden="true"><span>New to leadership</span><span>Senior leadership</span></p><ol>'
       + "".join(f'<li{cv(t)}><span class="t4-msp__mk" aria-hidden="true">{k + 1}</span><div class="klw-card t4-msp__c"><div class="t4-msp__h">{bic(i, t, 34)}{lvchip(C(c)["level"])}</div><h3>{c}</h3>'
                 f'<p class="t4-msp__w"><small>Choose it when</small>{w}</p><dl><div><dt>Main purpose</dt><dd>{pu}</dd></div><div><dt>Best for</dt><dd>{b}</dd></div></dl>'
                 + clink(C(c), f"View course {ARR}", "pt-go") + "</div></li>" for k, ((i, c, w, pu, b), t) in enumerate(zip(cmp, CT))) + "</ol></div>")
m4C = ('<ul class="t4-mf">' + "".join(
    f'<li class="t4-mf__it"{cv(t)}><div class="t4-mf__in"><div class="t4-mf__fr t4-mf__f">{sd(i, 64, "#FFFFFF", "#F2B94B", TONE[t])}{lvchip(C(c)["level"])}<h3>{c}</h3>'
    f'<p class="t4-mf__w"><small>Choose it when</small>{w}</p><button type="button" class="t4-mf__flip">Purpose and audience {ARR}</button></div>'
    f'<div class="t4-mf__bk t4-mf__f" inert><p class="t4-mf__bt">{c}</p><dl><div><dt>Main purpose</dt><dd>{pu}</dd></div><div><dt>Best for</dt><dd>{b}</dd></div></dl>'
    + clink(C(c), f"View course {ARR}", "pt-btn t4-mf__btn") + f'<button type="button" class="t4-mf__flip t4-mf__flip--back">{I("chevl", 16)} Back</button></div></div></li>'
    for (i, c, w, pu, b), t in zip(cmp, CT)) + "</ul>")
swap("compare", head("Compare before you choose", two("Compare popular", "leadership courses"))
     + opt("A", "Head to head: pick any two of the four courses and read them side by side, row by row", m4A)
     + opt("B", "Spectrum: the four courses placed along a line from new to senior leadership, a card under each point", m4B)
     + opt("C", "Flip cards: the front says when to choose the course; turn a card for its purpose, audience and link", m4C))

# §8 journey · the timeline kept; the outcomes panel (t2-ja__out) redesigned as three options; one line each kept (user, Tweaks 3)
OUTC = list(zip(outcomes, ["target", "msgs", "share", "sprout", "chart", "cycle"], ["sky", "olive", "gold", "teal", "coral", "sky"]))
j4A = ('<div class="t4-jc"><p class="t4-jc__e">What the training aims for</p><p class="t4-jc__h">Leaders become better able to</p><ul>'
       + "".join(f'<li{cvt(t)}>{bic(i, t, 24)}<span>{o}</span></li>' for o, i, t in OUTC) + "</ul></div>")
j4B = ('<div class="t4-jl klw-card"><div class="t4-jl__h"><p class="t4-jl__e">What the training aims for</p><p class="t4-jl__t">Leaders become better able to…</p></div><ol>'
       + "".join(f'<li{cv(t)}><span class="t4-jl__n">{k + 1:02d}</span><span>{o}</span></li>' for k, (o, i, t) in enumerate(OUTC)) + "</ol></div>")
j4C = ('<div class="t4-jm"><ul class="t4-jm__s t4-jm__s--l">' + "".join(f'<li{cvt(t)}>{bic(i, t, 28)}<span>{o}</span></li>' for o, i, t in OUTC[:3])
       + f'</ul><div class="t4-jm__md"><span>{dic("target", 40, "#093257")}<b>Leaders become better able to</b><small>What the training aims for</small></span></div>'
       + '<ul class="t4-jm__s t4-jm__s--r">' + "".join(f'<li{cvt(t)}>{bic(i, t, 28)}<span>{o}</span></li>' for o, i, t in OUTC[3:]) + "</ul></div>")
swap("journey", head("Leadership is built in stages", two("From first-time manager to", "organisational leader"))
     + '<ol class="t2-ja">' + "".join(f'<li{cv(t)}><span class="t2-ja__n">{k + 1}</span><div class="klw-card t2-ja__c"{cv(t)}>{bic(i, t, 34)}<h3>{nm}</h3><p>{d}</p></div></li>' for k, (i, t, nm, d) in enumerate(steps)) + "</ol>"
     + opt("A", "Outcome chips: the heading centred, the six outcomes as one-line pills under it", j4A)
     + opt("B", "Light split card: a large serif heading on the left, the six outcomes numbered down the right, one line each", j4B)
     + opt("C", "Medallion: a navy medallion in the centre, three outcomes either side pointing to it", j4C)
     + vignette("BG-01", "br"))

# §12 delivery · Tweaks 3's B kept (user: "Option B in ml-delivery"): number tiles + the promises in a tinted card
XP = "".join(f"<li>{tk(20)}<span>{x}</span></li>" for x in expect)
swap("delivery", head("From brief to workplace application", two("How leadership training", "is delivered"))
     + '<ol class="t3-dn">' + "".join(f'<li class="klw-card"{cv(t)}><span class="t3-dn__n" aria-hidden="true">{k + 1:02d}</span>{bic(i, t, 38)}<h3>{nm}</h3><p>{d}</p></li>' for k, (i, t, nm, d) in enumerate(dsteps)) + "</ol>"
     + f'<div class="t3-dc"><div class="t3-dc__h">{bic("doc", "coral", 40)}<h3>What you can expect</h3><p>In every programme</p></div><ul>{XP}</ul></div>')

# §13 formats · three new options (rejected: the table, Tweaks 2 A, Tweaks 2 B time-block rows)
FW = [9, 20, 34, 55, 80, 100]   # the time bars (C): a relative length, shortest to longest; the custom pathway striped (flexible)
f4A = ('<div class="t4-fa"><p class="t4-fa__rule" aria-hidden="true"><span>Shorter</span><span>Longer</span></p><ol>' + "".join(
    f'<li{cv(t)}><span class="t4-fa__mk">{dic(i, 26, TONE[t])}</span><div class="klw-card t4-fa__c"><p class="t4-fa__du">{dux(du)}</p><h3>{nm}</h3><p class="t4-fa__bf">{bf}</p>'
    f'<p class="t4-fa__dl">{chips(dl)}</p><p class="t4-fa__kb">{tk(18)}<span>{kbs[0]}</span></p></div></li>' for i, t, nm, du, bf, dl, kbs in fmts) + "</ol></div>")
f4B = ('<ul class="t4-fb">' + "".join(
    f'<li class="klw-card"{cvt(t)}><div class="t4-fb__top"><p class="t4-fb__du">{du}</p>{bic(i, t, 36)}</div><h3>{nm}</h3><p class="t4-fb__bf"><small>Best for</small>{bf}</p>'
    f'<p class="t4-fb__dl">{chips(dl)}</p><p class="t4-fb__kb">{tk(18)}<span>{kbs[0]}</span></p></li>' for i, t, nm, du, bf, dl, kbs in fmts) + "</ul>")
f4C = ('<div class="t4-fc klw-card"><p class="t4-fc__key" aria-hidden="true"><span>Format</span><span>Time it takes · best for</span><span>Delivery · key benefit</span></p><ol>' + "".join(
    f'<li{cv(t)}><div class="t4-fc__n">{bic(i, t, 32)}<span><h3>{nm}</h3><small>{dux(du)}</small></span></div>'
    f'<div class="t4-fc__bar"><span class="t4-fc__tr{" t4-fc__tr--flex" if w == 100 else ""}"><i style="width:{w}%"></i></span><p>{bf}</p></div>'
    f'<div class="t4-fc__r"><p class="t4-fc__dl">{chips(dl)}</p><p class="t4-fc__kb">{tk(16)}<span>{kbs[0]}</span></p></div></li>'
    for (i, t, nm, du, bf, dl, kbs), w in zip(fmts, FW)) + "</ol></div>")
swap("formats", head("Find the right format", two("Leadership training", "formats"))
     + opt("A", "Time ruler: the six formats along a line from shortest to longest, a card under each stop", f4A)
     + opt("B", "Duration cards: six cards, 3 × 2, the duration large on top, then the format, best for, delivery and the key benefit", f4B)
     + opt("C", "Time bars: one row per format with a bar showing how much time it takes, delivery and the key benefit on the right", f4C)
     + gband("signpost", "Not sure which format fits?", "Tell us about your goals, time available and audience, and we’ll help you choose the most effective format.", "Help me choose a format", ENQ))

# ---------------------------------------------------------------- order: the mock-ups' 01–21 (section-map.md), the enquiry after the CTA (Q11)
ORDER = ["hero", "what", "problems", "featured", "catalogue", "pathways", "compare", "journey", "skills", "applications", "local",
         "delivery", "formats", "custom", "facilitators", "testimonials", "practice", "insights", "related", "faq", "cta"]
_id = lambda h: re.match(r'<section id="ml-([a-z]+)"', h).group(1)
assert [_id(h) for h in H1] == ORDER and [_id(h) for h in H2] == ["enquire"], [_id(h) for h in H1 + H2]
# U37: never one background for every section. The light hero · then plain (the cream page) and a panel by turns, the
# panels pale Aegean blue (b) or warm sand (s), never two of a kind in a row (the hero's own warm wash counts as its own) · navy CTA
PANEL = {"what": "s", "problems": "b", "catalogue": "s", "compare": "b", "skills": "s", "local": "b", "formats": "s", "facilitators": "b",
         "practice": "s", "related": "b"}
H1[:] = [h.replace('class="klw-sec', f'class="klw-sec pt-panel pt-panel--{PANEL[_id(h)]}', 1) if _id(h) in PANEL else h for h in H1]
_k = [PANEL.get(i, {"hero": "h", "cta": "n"}.get(i, "p")) for i in ORDER]
assert all(a != b for a, b in zip(_k, _k[1:])), _k
# U39: card bands 2–3 sections apart or more, never in adjacent sections
_bands = [i for i, h in enumerate(H1) if "klw-gband " in h or "klw-gband\"" in h]
assert all(b - a >= 2 for a, b in zip(_bands, _bands[1:])), _bands


# ================================================================ CSS: the reference stylesheet, recoloured to the Greece palette (DESIGN.md → Build values)
def _hex(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _out(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in rgb)
def _hls(h, l, s):
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h / 360, l, s))
FIXED = {   # the reference's named colours → Greece (navy #093257, ink #2E3647, mut #5D626B, coral #DB4F35, the accents)
    "#0f2922": "#093257", "#0f2821": "#093257", "#1d2a27": "#093257",
    "#3b4d44": "#2e3647", "#4f645a": "#464c58", "#4d6258": "#464c58", "#56625f": "#464c58",
    "#64796e": "#5d626b", "#6e8378": "#5d626b", "#91a49a": "#8d919a",
    "#24584a": "#093257", "#be562d": "#db4f35", "#173d34": "#0d3757", "#14362d": "#093257", "#13342b": "#093257", "#0e251f": "#072845",
    "#5c7a34": "#52671c", "#c98a26": "#ce7e00", "#6d4c6e": "#004a80", "#2f7d6d": "#039298", "#b9542c": "#db4f35", "#a8432f": "#db4f35",
    "#f3ebdc": "#f3eae0", "#fcfaf5": "#fdfbf7", "#f8f4eb": "#f9f5ee",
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
    if 90 <= hue <= 179:                            # the reference's greens → navy (pale tints → pale Aegean blue)
        return _out(_hls(208, light if light > .8 else light * .92, min(.8, sat * 1.5)))
    if hue < 30 and light < .6:                     # rust → coral (buttons, highlights)
        return _out(_hls(10, min(light, .53), .7))
    if 30 <= hue <= 50 and light < .8:              # gold → the Greece amber
        return _out(_hls(37, min(light, .4), 1.0))
    return h                                        # creams and beiges stay: the Greece page is warm cream too
def recolour_rgba(m):
    new = _hex(recolour_hex(_out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
    return f"rgba({new[0]},{new[1]},{new[2]},{m.group(4)})"
ref = open(REF, encoding="utf-8").read()
REFCSS = ref[ref.index("<style>") + 7:ref.index("</style>")]
REFCSS = re.sub(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])", lambda m: recolour_hex(m.group(0)), REFCSS)
REFCSS = re.sub(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([\d.]+)\s*\)", recolour_rgba, REFCSS)

# NG: the page layers of the base builder (the starter's layer, the mock-up layouts, U37, the craft pass C1–C15, the house
# finish and its later rounds), written in the base palette and recoloured below by BASE2GR; the Greek layer (GR) comes last
NG = r"""
/* ---------------------------------------------------------------- the starter's layer (its round 3, 2026-12-02), recoloured to the base page (from an earlier page's copy, its colours swapped) */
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
/* ---------------------------------------------------------------- the base page layer (Stage 2, 2026-12-08): the mock-ups' layouts in the mixed finish (DESIGN.md → Look) */
.ml-page.klw{--ptsky:#1870bc;--ptteal:#008880;--ptolive:#687c2c;--ptgold:#c08c1c;--ptcoral:#c4542c;--ptnavy:#032949;--navy:#032949;--ink:#032949;--text:#37405b;--muted:#535c73;--line:#e6e0d6;--bg:#fbf8f5;--bg2:#f8f4ec;background:#fbf8f5;color:#37405b;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.ml-page .klw-sec{background:#fbf8f5}
.ml-page h1,.ml-page h2{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.01em}
.ml-page h2,.ml-page h3{color:#032949}
.ml-page h3{font-family:Inter,system-ui,sans-serif}
.ml-page .pt-serif,.ml-page .pt-caps h3,.ml-page .pt-path h3,.ml-page .pt-jy h3,.ml-page .pt-outc h3,.ml-page .pt-skill h3,.ml-page .pt-app__h h3,.ml-page .pt-dsteps h3,.ml-page .pt-expect h3,.ml-page .pt-std__h h3,.ml-page .pt-fac h3,.ml-page .pt-case__ph h3,.ml-page .pt-ins h3,.ml-page .pt-rel h3,.ml-page .pt-acc__t,.ml-page .pt-band .klw-gband__t b{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.005em}
/* section heads: the mock-ups' serif H2 at the house's size and spacing, no eyebrow, no line */
.ml-page .pt-head{max-width:none;margin:0 0 22px;padding:0;text-align:left}
.ml-page .pt-head h2{margin:0;font-size:clamp(28px,2.9cqw,40px);line-height:1.12;color:#032949}
.ml-page .pt-head h2::after,.ml-page .pt-head h2::before{display:none}
.ml-page .pt-head .klw-lead{margin:10px 0 0;max-width:820px;font-size:17px;line-height:1.6;color:#37405b}
/* bare coloured icons (the mock-ups'), cards with the house's radius and shadow and the mock-ups' thin warm border */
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
/* buttons: the house's shape, the mock-ups' coral and white outline; no arrows in the hero and CTA (U32) */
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

/* §1 hero: dark navy, copy left, the photo right fading in over a smooth S-curve (U27), the tile hanging from the top */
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

/* §5 the catalogue accordion: the open bar navy, closed bars white; course cards 4-up inside (the house's accordion mechanics) */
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

/* §11 the base page context: the photo from the page's left edge, 4 cards + 2 solid fact tiles + the towns on the right */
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

/* §21 CTA: deep navy, centred serif H2, the points, the buttons (no arrows, U32), the service line; the city at both sides */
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

/* ---------------------------------------------------------------- U37 (user, 2026-12-08) in the house's finish (Tweaks 1, same day): plain sections (white)
   alternate with full-width tinted sections, pale tile blue (b) or warm sand (s), never two of a kind in a row; hero and CTA navy */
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

/* ---------------------------------------------------------------- Tweaks 1 (user, 2026-12-08: "follow the house's finish for the leadership page …
   Keep the structure but the finish in the base page colors"): the same layouts in the house's finish: Plus Jakarta Sans, eyebrows with a
   short bar, two-tone H2s, tinted tag pills, icons on tinted tiles, dark navy card bands with a coral glow, glass hero facts, a white page;
   no serif, no tile corners */
.ml-page.klw,.ml-page .klw-card{font-family:"Plus Jakarta Sans",Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.ml-page.klw,.ml-page .klw-sec{background:#fff}
.ml-page h1,.ml-page h2,.ml-page h3{font-family:"Plus Jakarta Sans",Inter,system-ui,sans-serif;font-weight:800;letter-spacing:-.02em}
.ml-page .klw-eyebrow{display:flex;align-items:center;gap:10px;margin:0 0 10px;font-size:13px;font-weight:800;line-height:1.3;letter-spacing:.14em;text-transform:uppercase;color:#b0461f}
.ml-page .klw-eyebrow::before{content:"";flex:none;width:3px;height:16px;border-radius:2px;background:#c08c1c}
.ml-page .pt-head h2{font-size:clamp(28px,2.9cqw,40px);line-height:1.15;color:#032949}
.ml-page .klw-grad{color:#c4542c}
.ml-page .klw-card{border-color:#dfe8f1}
/* icons on a tinted tile (the house's), in the accent colours */
.ml-page .pt-ic{padding:10px;border-radius:12px;background:color-mix(in srgb,var(--c) 12%,#fff)}
/* tag pills: pale tint, coloured capitals */
.ml-page .pt-tag,.ml-page .pt-tag--up{padding:4px 10px;border-radius:999px;background:color-mix(in srgb,var(--c) 13%,#fff);color:color-mix(in srgb,var(--c) 72%,#000);font-size:12px!important;font-weight:800;letter-spacing:.08em;text-transform:uppercase}
/* buttons: the house's shape and the glass outline on dark */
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
/* hero and CTA: the house's navy gradient, the eyebrow, "in the base page" in gold, the facts as glass chips */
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
@container klw (max-width:820px){.ml-page .pt-dir__body{grid-template-columns:minmax(0,1fr)}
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
/* 9 · the base page context, inside the content width. Option A: a wide photo with the two facts on it, four cards, the places */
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
   specificity and painted every section white; white sections alternate with pale tile blue and warm sand */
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
/* Tweaks 4 follow-up (user, 2026-12-08): the cards together exactly as tall as the area list (the list takes no height of
   its own, contain:size, so it fills the area list's row: five equal rows, six ≤1100); the count and the pager in the row
   under it, so the cards keep their size with or without a pager */
@container klw (min-width:821px){.ml-page .pt-dir__list{contain:size}}
.ml-page .pt-dir__c{position:relative;padding:12px 16px 12px 18px}
.ml-page .pt-dir__m{display:block;margin-bottom:4px}
.ml-page .pt-dir__m small{display:block}
@container klw (max-width:1100px){.ml-page .pt-dir__c{padding:10px 14px 10px 16px}}
/* the level on its own line under the name (option A); the number in a fixed-width column (user: "the kerning of the numbers
   seem to change the position of the course titles"), so every title starts at the same x */
.ml-page .pt-dir__n{box-sizing:border-box;width:34px;font-variant-numeric:tabular-nums;text-align:center}
.ml-page .pt-dlA{display:flex;align-items:center;gap:7px;margin-top:6px;font-size:13px;font-weight:700;line-height:1.2}
.ml-page .pt-dlA .pt-dot{width:9px;height:9px}
/* the pager keeps its place when there is one page only (user, 2026-12-08: "The padding should be fixed when the pagination
   is gone"): hidden but not removed, so the space under the cards stays the same */
.ml-page .pt-dir__pg[hidden]{display:flex!important;visibility:hidden}
.ml-page .pt-dir__c--a{padding-top:10px;padding-bottom:10px}
.ml-page .pt-dlA--f{color:#0d4f86}.ml-page .pt-dlA--i{color:#4c5a14}.ml-page .pt-dlA--a{color:#97391a}
@container klw (max-width:1100px){.ml-page .pt-dir__list{grid-template-rows:repeat(6,minmax(0,1fr))}}
/* Tweaks 4: up to 820px the directory stacks (the area list above), as on phones: beside the area list the rows would be too
   short for a two-line name */
@container klw (max-width:820px){.ml-page .pt-dir__body{grid-template-rows:none}
 .ml-page .pt-dir__c{padding:14px 16px 14px 18px}.ml-page .pt-dir__m{margin-bottom:6px}
 .ml-page .pt-dir__areas,.ml-page .pt-dir__list,.ml-page .pt-dir__empty,.ml-page .pt-dir__ft{grid-column:1}
 .ml-page .pt-dir__list,.ml-page .pt-dir__empty{grid-row:2}.ml-page .pt-dir__ft{grid-row:3}
 .ml-page .pt-dir__list{grid-template-rows:none;grid-auto-rows:104px}}
@container klw (max-width:420px){.ml-page .pt-dir__c{padding:14px}.ml-page .pt-dir__list{grid-auto-rows:112px}.ml-page .pt-dir__c b{font-size:16.5px}.ml-page .pt-dir__ft{justify-content:center}.ml-page .pt-dir__pg{margin:0}}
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
/* 3 · the ways strip redone (Tweaks 4: option B kept) */
/* the stepper: five numbered steps on one line, the button under them */
.ml-page .pt-wb__l>li::before{display:none}
.ml-page .pt-wb h4{margin:14px 0 6px;font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:19px;font-weight:700;line-height:1.25;color:#032949}
.ml-page .pt-wb__l p{margin:0;font-size:15px;line-height:1.5;color:#535c73}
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
/* 4 · the global KTI footer in the page (the theme's one-line footer hidden on this page) */
.ml-page{--bf:Inter,system-ui,sans-serif;--hf:"Bricolage Grotesque",Inter,sans-serif;--n:#032949}
.ml-page .ml-footer{border-top:1px solid #e3e3e3}
.ml-page .ml-footer ul{margin:0;padding:0;list-style:none}
.ml-page .ml-footer li::before{display:none}
.ml-page .ml-fcol h3{color:#032949}
@container (max-width:960px){.ml-page .ml-fgrid{column-gap:32px}}
"""

# the base palette → Greece (DESIGN.md → Palette and Build values)
BASE2GR = {
    "#032949": "#093257", "#002444": "#072845", "#001a33": "#061f38", "#0b3d6b": "#0f4270", "#0b3459": "#0d3757", "#103e67": "#12406a",
    "#c4542c": "#db4f35", "#a8431f": "#b83d26", "#97391a": "#a3361f", "#b0461f": "#3a4c1f",
    "#c08c1c": "#ce7e00", "#1870bc": "#004a80", "#1660a8": "#003d6b", "#0d4f86": "#0a4373", "#0b4a7f": "#0a4373",
    "#008880": "#039298", "#687c2c": "#52671c", "#4c5a14": "#3f5013",
    "#37405b": "#2e3647", "#535c73": "#5d626b", "#8a97a8": "#8d919a",
    "#ebe5dc": "#e9e0d2", "#e6e0d6": "#e4dacb", "#dcd6cc": "#d9cfbf", "#dfe8f1": "#ebe3d6", "#cfdbe7": "#d6e2ec", "#dfe6ef": "#dde6ee",
    "#eaf2fa": "#e3edf3", "#f4f8fc": "#f3f7fa", "#edf3fa": "#e8f0f5", "#e6eff9": "#dfeaf1", "#f1f6fc": "#f1f6fa", "#e9f1fa": "#e6eef4",
    "#e3eef8": "#dfeaf1", "#f3f8fc": "#f1f6fa", "#eef3f8": "#edf2f6", "#f3f7fb": "#f2f6f9", "#eaf2fa": "#e3edf3",
    "#f6ecdc": "#f3eae0", "#fbf6ee": "#f9f5ee", "#f7eee1": "#f5ede3", "#f7efe2": "#f3eae0", "#fbf7f0": "#faf6f0", "#f8f1e6": "#f6efe5",
    "#d3e6f6": "#d7eefa", "#e4e8c6": "#edeccf", "#fbe6dc": "#fbe0d4", "#edf0da": "#edeccf", "#fae5d8": "#fbe0d4",
}
BASE2GR_RGB = {"3,41,73": "9,50,87", "196,84,44": "219,79,53", "0,26,51": "6,31,56", "0,36,68": "7,40,69", "11,61,107": "15,66,112", "11,52,89": "13,55,87"}
def to_greece(css):
    css = re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: BASE2GR.get(m.group(0).lower(), m.group(0)), css)
    css = re.sub(r"rgba\((\d+),(\d+),(\d+)", lambda m: "rgba(" + BASE2GR_RGB.get(f"{m.group(1)},{m.group(2)},{m.group(3)}", f"{m.group(1)},{m.group(2)},{m.group(3)}"), css)
    return css.replace('"Bricolage Grotesque"', '"Source Serif 4"').replace('"Plus Jakarta Sans"', "Inter")

# ---------------------------------------------------------------- the Greece layer (DESIGN.md → Look and Greek decorations): last, so it wins
GR = r"""
/* ---------------------------------------------------------------- Greece layer (Stage 2, 2026-12-14) */
.ml-page{--ptsky:#004a80;--ptteal:#039298;--ptolive:#52671c;--ptgold:#ce7e00;--ptcoral:#db4f35;--ptnavy:#093257;--n:#093257;--hf:"Source Serif 4",Georgia,serif;--bf:Inter,system-ui,sans-serif}
/* type: the mock-ups' serif for H1, H2 and card titles (700), Inter for every text */
.ml-page h1,.ml-page h2,.ml-page h3,.ml-page h4,.ml-page .pt-fc__t,.ml-page .klw-gband__t b,.ml-page .pt-acc__t,.ml-page .pt-htiles b,.ml-page .gr-lstrip b,.ml-page .ml-reqf b,.ml-page .kaf-req__panel h3,.ml-page .kw-h2{font-family:"Source Serif 4",Georgia,serif!important;font-weight:700;letter-spacing:-.005em}
.ml-page h1,.ml-page h2{letter-spacing:-.012em}
.ml-page .pt-hero h1{font-size:clamp(38px,4.4cqw,62px);line-height:1.04;letter-spacing:-.015em}
.ml-page .klw-grad{color:#db4f35}
/* section heads: a 3 × 16px coral bar, the eyebrow in dark olive, sentence case as drawn */
.ml-page .klw-eyebrow{font-size:14px;font-weight:700;letter-spacing:0;text-transform:none;color:#3a4c1f}
.ml-page .klw-eyebrow::before{background:#db4f35}
/* plain sections on the cream page; the panels warm sand and pale Aegean blue, full width, square (U37, U38) */
.ml-page .klw-sec:not(.pt-hero):not(.pt-cta):not(.pt-panel){background:#f9f5ee}
.ml-page .klw-sec.pt-panel--b{background:linear-gradient(170deg,#dfeaf1 0,#f1f6fa 70%,#eaf1f6 100%)}
.ml-page .klw-sec.pt-panel--s{background:linear-gradient(170deg,#f3eae0 0,#f9f5ee 70%,#f5ede3 100%)}
.ml-page .klw-sec{position:relative}
/* the Greek key along the top edge of every tinted panel (absolute: no height of its own, U24) */
.ml-page .klw-sec.pt-panel::before{content:"";position:absolute;left:0;right:0;top:0;height:12px;background:__KEY_NAVY__ repeat-x 0 0/16px 12px;opacity:.16;pointer-events:none}
/* cards: white, the 3px foot line in the card's accent (the mock-ups' signature edge) */
.ml-page .klw-card[style*="--c"]{border-bottom:3px solid var(--c)}
.ml-page .pt-fc,.ml-page .pt-rel{border-bottom:3px solid var(--c)}
/* §1 hero: light, the photo fading into the cream, the fact tiles in one white strip */
.ml-page .pt-hero{background:radial-gradient(60% 120% at 0% 0%,#fdfbf7 0,rgba(253,251,247,0) 60%),linear-gradient(180deg,#f9f5ee 0,#f3eae0 100%)}
.ml-page .pt-hero h1{color:#093257}
.ml-page .pt-hero h1 .ml-l span{color:#db4f35}
.ml-page .pt-hero .klw-eyebrow{color:#3a4c1f}
.ml-page .pt-hero .klw-eyebrow::before{background:#db4f35}
.ml-page .pt-hero__sub{color:#093257}
.ml-page .pt-hero__p{color:#2e3647}
.ml-page .pt-hero .pt-btn--fill{background:#093257;color:#fff!important;box-shadow:0 14px 28px -16px rgba(9,50,87,.9)}
.ml-page .pt-hero .pt-btn--fill:hover{background:#0d3757}
.ml-page .pt-hero .pt-btn--light{border:2px solid #093257;background:rgba(255,255,255,.7);color:#093257!important}
.ml-page .pt-hero .pt-btn--light:hover{background:#093257;color:#fff!important}
.ml-page .pt-hero a:focus-visible{outline-color:#093257}
.ml-page .pt-htiles{gap:0;padding:8px 6px;border:1px solid #ebe3d6;border-radius:16px;background:#fff;box-shadow:0 1px 2px rgba(9,50,87,.06),0 10px 28px rgba(9,50,87,.09)}
.ml-page .pt-htiles li,.ml-page .pt-htiles li:first-child,.ml-page .pt-htiles li:nth-child(3){padding:12px 18px;border:0;border-left:1px solid #ebe3d6;border-radius:0;background:none;-webkit-backdrop-filter:none;backdrop-filter:none;box-shadow:none;color:#093257}   /* Tweaks 3 (user): no shadow on a tile inside the strip card */
.ml-page .pt-htiles li:first-child{border-left:0}
.ml-page .pt-htiles b{color:#093257}
.ml-page .pt-htiles small{color:#5d626b}
@container klw (max-width:1000px){.ml-page .pt-htiles li:nth-child(3){border-left:0}.ml-page .pt-htiles li:nth-child(n+3){border-top:1px solid #ebe3d6}}
@container klw (max-width:420px){.ml-page .pt-htiles li{border-left:0!important}.ml-page .pt-htiles li+li{border-top:1px solid #ebe3d6}}
/* card bands: navy, a Greek key along the foot in coral */
.ml-page .gr-band{position:relative}
.ml-page .gr-band::after{content:"";position:absolute;left:0;right:0;bottom:0;height:12px;background:__KEY_CORAL__ repeat-x 0 0/16px 12px;opacity:.5;pointer-events:none}
/* olive sprigs: beside centred lines, and large ones at a few section corners (absolute, behind the content) */
.ml-page .gr-sprig{flex:none;display:block}
.ml-page .gr-line{display:flex;align-items:center;justify-content:center;gap:14px;margin:0;text-align:center}
.ml-page .gr-line .gr-sprig:last-child{transform:none}
.ml-page .gr-trust{margin:0 0 24px;font-family:"Source Serif 4",Georgia,serif;font-style:italic;font-size:clamp(17px,1.5cqw,20px);color:#093257}
.ml-page .gr-count{gap:10px;font-family:"Source Serif 4",Georgia,serif;font-size:16px;font-weight:600;color:#093257;white-space:nowrap}
.ml-page .gr-count .gr-sprig{width:26px;height:18px}
.ml-page .gr-head--side{display:flex;align-items:flex-end;justify-content:space-between;gap:16px 32px;flex-wrap:wrap}
.ml-page .gr-head--side>div{flex:1 1 520px;min-width:0}
.ml-page .gr-head--side>.gr-line{flex:none;margin-bottom:4px}
.ml-page .gr-facline{margin-top:24px;font-family:"Source Serif 4",Georgia,serif;font-size:17px;color:#093257}
.ml-page .gr-more{gap:16px}
.ml-page .gr-branch{position:absolute;z-index:0;opacity:.3;pointer-events:none}
.ml-page .gr-branch--bl{left:0;bottom:4px}
.ml-page .gr-branch--br{right:0;bottom:4px}
.ml-page .gr-sprig--big{width:150px;height:auto}
.ml-page .klw-sec>.klw-wrap{position:relative;z-index:1}
.ml-page .klw-wrap>.gr-branch{position:absolute}
.ml-page .klw-wrap>.gr-branch--bl{left:-150px;bottom:-20px}
.ml-page .klw-wrap>.gr-branch--br{right:-150px;bottom:-20px}
@container klw (max-width:1500px){.ml-page .gr-branch{display:none}}
/* the Acropolis vignette slot (BG-01): empty until Stage 4, a faint warm wash at the corner, behind the content (U22, U24) */
.ml-page .gr-vig{position:absolute;right:calc(50% - 50cqw);bottom:-24px;z-index:-1;width:min(460px,34cqw);aspect-ratio:2/1;background:radial-gradient(60% 70% at 70% 80%,rgba(206,126,0,.08),rgba(206,126,0,0) 70%);pointer-events:none}
/* U39's centred rows: a bold lead-in, the line, an outline button */
.ml-page .gr-row{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:12px 24px;margin:24px 0 0;text-align:center}
.ml-page .gr-row p{margin:0;max-width:60ch;font-size:16px;line-height:1.55;color:#2e3647}
.ml-page .gr-row b{color:#093257}
.ml-page .gr-row--faq p{font-family:"Source Serif 4",Georgia,serif;font-size:20px}
.ml-page .gr-obtn{gap:10px;border:2px solid #093257;background:transparent;color:#093257!important}
.ml-page .gr-obtn:hover{background:#093257;color:#fff!important}
/* §6 pathways: the link at each column's foot (one more shared row) */
.ml-page .pt-path{grid-row:span 5}
.ml-page .gr-path__h{display:block;margin-top:14px;font-size:15px;font-weight:700;color:#093257}
.ml-page .gr-path__go{align-self:end;margin-top:14px}
@container klw (max-width:640px){.ml-page .pt-path{grid-row:auto}}
/* §9 skills: 3 × 2 as drawn */
.ml-page .gr-skills{grid-template-columns:repeat(3,minmax(0,1fr))}
.ml-page .gr-skills .pt-tag{margin-top:12px}
.ml-page .gr-skills h3{margin-top:10px}
@container klw (max-width:767px){.ml-page .gr-skills{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:480px){.ml-page .gr-skills{grid-template-columns:minmax(0,1fr)}}
/* §10 applications: icon + serif title, four bullets in the accent */
.ml-page .gr-app{padding:22px 22px 20px}
.ml-page .gr-app__h{display:flex;align-items:center;gap:14px}
.ml-page .gr-app__h h3{margin:0;font-size:clamp(19px,1.6cqw,22px);line-height:1.2;color:#093257}
.ml-page .gr-app ul{display:grid;gap:8px;margin:16px 0 0;padding:0;list-style:none}
.ml-page .gr-app li{position:relative;margin:0;padding:0 0 0 20px;font-size:15px;line-height:1.5;color:#2e3647}
.ml-page .gr-app li::before{content:"";position:absolute;left:2px;top:.58em;width:8px;height:8px;border-radius:50%;background:var(--c)}
/* §11 the Greek workplace: photo left as tall as the 2 × 2 cards (U13), the strip under them */
.ml-page .gr-local{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:16px;align-items:stretch}
.ml-page .gr-local__ph{position:relative;min-height:320px;border-radius:16px;overflow:hidden}
.ml-page .gr-local__ph picture,.ml-page .gr-local__ph img{position:absolute;inset:0;display:block;width:100%;height:100%;max-width:none;object-fit:cover}
/* each card: icon left, the title and line rows shared across a row (U14: descriptions start level) */
.ml-page .gr-local__cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(2,auto 1fr);column-gap:16px;row-gap:0;align-content:stretch;margin:0;padding:0;list-style:none}
.ml-page .gr-local__cards li{display:grid;grid-template-columns:auto minmax(0,1fr);grid-row:span 2;grid-template-rows:subgrid;column-gap:14px;align-items:start;margin:0 0 16px;padding:20px}
.ml-page .gr-local__cards li:nth-child(n+3){margin-bottom:0}
.ml-page .gr-local__cards li>.pt-ic{grid-row:1/3}
.ml-page .gr-local__cards li>span{display:contents}
.ml-page .gr-local__cards h3{margin:4px 0 6px;font-size:19px;line-height:1.2;color:#093257}
.ml-page .gr-local__cards p{margin:0;font-size:15px;line-height:1.5;color:#2e3647}
.ml-page .gr-lstrip{display:grid;grid-template-columns:auto auto minmax(0,1fr);align-items:center;gap:0;margin:16px 0 0;padding:14px 8px}
.ml-page .gr-lstrip__t{display:flex;align-items:center;gap:14px;padding:6px 28px;border-right:1px solid #ebe3d6;white-space:nowrap}
.ml-page .gr-lstrip b{display:block;font-size:30px;line-height:1;color:#093257}
.ml-page .gr-lstrip__t span{font-size:15px;color:#5d626b}
.ml-page .gr-lmap{display:flex;align-items:center;justify-content:center;gap:20px;padding:0 24px}
.ml-page .gr-lmap .kti-map{width:150px;max-width:150px;margin:0;flex:none}
.ml-page .gr-lmap .km-label{display:none}
.ml-page .gr-lmap ul{display:grid;gap:6px;margin:0;padding:0;list-style:none}
.ml-page .gr-lmap li{display:flex;align-items:center;gap:8px;margin:0;font-size:15px;font-weight:600;color:#093257}
.ml-page .gr-lmap li svg{color:#039298}
@container klw (max-width:1000px){.ml-page .gr-local{grid-template-columns:minmax(0,1fr)}.ml-page .gr-local__ph{min-height:0;aspect-ratio:16/9}
 .ml-page .gr-lstrip{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .gr-lstrip__t:nth-child(2){border-right:0}.ml-page .gr-lmap{grid-column:1/-1;padding-top:14px;border-top:1px solid #ebe3d6;margin-top:10px}}
@container klw (max-width:767px){.ml-page .gr-local__ph{display:none}}
@container klw (max-width:560px){.ml-page .gr-local__cards{grid-template-columns:minmax(0,1fr);grid-template-rows:none}.ml-page .gr-local__cards li{grid-row:auto;grid-template-rows:none;margin-bottom:16px}.ml-page .gr-lmap{flex-wrap:wrap;padding:12px}.ml-page .gr-lstrip{grid-template-columns:minmax(0,1fr)}
 .ml-page .gr-lstrip__t{border-right:0;padding:8px 12px}.ml-page .gr-lstrip__t+.gr-lstrip__t{border-top:1px solid #ebe3d6}}
/* §7 compare: the serif course names need room; up to 900px the four stacked cards (2 across), as the formats table */
@container klw (max-width:900px){.ml-page .pt-cmp{display:none}.ml-page .pt-ccards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}
@container klw (max-width:600px){.ml-page .pt-ccards{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:640px){.ml-page .gr-head--side>.gr-line{flex:1 1 100%;justify-content:flex-start}}
/* §14 the boxes' sub-line under the title */
.ml-page .gr-std__sub{margin:4px 0 0;font-size:15px;line-height:1.45;color:#5d626b}
.ml-page .pt-std__box li b{color:#093257}
/* §15 facilitators: six small cards in one row */
.ml-page .gr-facs{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.ml-page .gr-fac{display:grid;grid-row:span 3;grid-template-rows:subgrid;justify-items:center;row-gap:0;margin:0;padding:22px 14px 18px;text-align:center}
.ml-page .gr-fac h3{margin:12px 0 0;font-size:18px;line-height:1.2;color:#093257}
.ml-page .gr-fac p{margin:8px 0 0;font-size:15px;line-height:1.5;color:#5d626b}
@container klw (max-width:1150px){.ml-page .gr-facs{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:640px){.ml-page .gr-facs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:420px){.ml-page .gr-facs{grid-template-columns:minmax(0,1fr)}.ml-page .gr-fac{grid-row:auto;grid-template-rows:none}}
@container klw (max-width:640px){.ml-page .gr-line{gap:8px}.ml-page .gr-line>span,.ml-page .gr-line>a{min-width:0}.ml-page .gr-count{white-space:normal;text-align:left}.ml-page .gr-line .gr-sprig{width:22px;height:auto}.ml-page .gr-row--faq .gr-sprig{display:none}}
/* §21 CTA: navy, the Greek key on its top edge in white; the white solid button, the white outline */
.ml-page .pt-cta::before{content:"";position:absolute;left:0;right:0;top:0;height:12px;z-index:2;background:__KEY_WHITE__ repeat-x 0 0/16px 12px;opacity:.28;pointer-events:none}
.ml-page .pt-cta .pt-btn--fill{background:#fff;color:#093257!important;box-shadow:0 14px 28px -16px rgba(0,0,0,.6)}
.ml-page .pt-cta .pt-btn--fill:hover{background:#f3eae0;color:#093257!important}
.ml-page .gr-cpts{display:flex;flex-wrap:wrap;gap:12px 28px;margin:22px 0 0;padding:0;list-style:none}
.ml-page .gr-cpts li{display:flex;align-items:center;gap:10px;margin:0;padding:0;font-size:16px;font-weight:700;color:#fff}
/* the enquiry: the navy panel's icons on white tiles */
.ml-page .gr-rc{display:grid;place-items:center;flex:none;width:42px;height:42px;border-radius:12px;background:rgba(255,255,255,.12);color:#f2b94b}
.ml-page .kaf-req__panel h3 span{color:#f2b94b}
.ml-page .ml-form .forminator-ui .forminator-button-submit{background:#093257!important;box-shadow:0 16px 30px -16px rgba(9,50,87,.9)}
.ml-page .ml-form .forminator-ui .forminator-button-submit:hover{background:#db4f35!important}
"""

# ---------------------------------------------------------------- Tweaks 2 layer (2026-12-14): the A / B options of the 14 redesigned sections
SF = '"Source Serif 4",Georgia,serif'
T2 = r"""
.ml-page ol[class*="t2-"],.ml-page ul[class*="t2-"],.ml-page [class*="t2-"] dl{margin:0;padding:0;list-style:none}
.ml-page [class*="t2-"] li{margin:0}
.ml-page [class*="t2-"] h3{margin:0;font-size:19px;line-height:1.25;color:#093257}
.ml-page [class*="t2-"] p{margin:0;font-size:15px;line-height:1.55;color:#2e3647}
.ml-page [class*="t2-"] a{text-decoration:none}
.ml-page [class*="t2-"] .pt-tk{flex:none;color:var(--c,#52671c)}
/* §4 A */
.ml-page .t2-fa{position:relative;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(3,auto);grid-auto-flow:column;padding:4px 0!important;border:1px solid #e9e0d2;border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(9,50,87,.45)}
.ml-page .t2-fa::before{content:"";position:absolute;left:50%;top:22px;bottom:22px;width:1px;background:#e9e0d2}
.ml-page .t2-fa>li{padding:0 28px}
.ml-page .t2-fa>li:not(:nth-child(3n+1)) .t2-fa__row{border-top:1px solid #efe7da}
.ml-page .t2-fa__row{display:grid;grid-template-columns:52px minmax(0,1fr) 40px;gap:16px;align-items:start;height:100%;padding:22px 0;color:inherit;box-sizing:border-box}
.ml-page .t2-fa__n{font-family:__SF__;font-size:40px;font-weight:700;line-height:1;color:var(--c)}
.ml-page .t2-fa__tg{display:block;font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--c)}
.ml-page .t2-fa__row b{display:block;margin:4px 0 6px;font-family:__SF__;font-size:21px;line-height:1.2;color:#093257;transition:color .2s}
.ml-page .t2-fa__row small{display:block;font-size:15px;line-height:1.5;color:#2e3647}
.ml-page .t2-fa__m{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin-top:10px;font-size:13.5px;font-weight:600;color:#5d626b}
.ml-page .t2-fa__m>span:first-child{display:inline-flex;align-items:center;gap:6px}
.ml-page .t2-fa__m svg{color:var(--c)}
.ml-page .t2-fa__go{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;border:1.5px solid color-mix(in srgb,var(--c) 40%,#fff);color:var(--c);transition:background .2s,color .2s}
.ml-page .t2-fa__row:hover .t2-fa__go{background:var(--c);color:#fff}
.ml-page .t2-fa__row:hover b{color:var(--c)}
/* §8 A */
.ml-page .t2-ja{position:relative;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}
.ml-page .t2-ja::before{content:"";position:absolute;left:10%;right:10%;top:21px;height:2px;background:linear-gradient(90deg,#004a80,#52671c,#ce7e00,#039298,#093257);opacity:.45}
.ml-page .t2-ja>li{position:relative;display:flex;flex-direction:column;align-items:center;gap:16px}
.ml-page .t2-ja__n{position:relative;display:grid;place-items:center;flex:none;width:44px;height:44px;border-radius:50%;background:var(--c);color:#fff;font-family:__SF__;font-size:20px;font-weight:700;box-shadow:0 0 0 6px #f9f5ee}
.ml-page .t2-ja__c{display:flex;flex:1;flex-direction:column;align-items:center;gap:8px;width:100%;padding:20px 16px;text-align:center;box-sizing:border-box}
.ml-page .t2-ja__c h3{margin-top:4px;font-size:20px}
.ml-page .t2-ab ul li,.ml-page .t2-xa li{display:flex;align-items:flex-start;gap:10px}
/* §9 B */
.ml-page .t2-sb{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.ml-page .t2-sb>li{display:flex;flex-direction:column;padding:20px 22px 24px;border:1px solid color-mix(in srgb,var(--c) 22%,#fff);border-radius:16px;background:var(--tile);transition:transform .22s,box-shadow .22s}
.ml-page .t2-sb>li:hover{transform:translateY(-3px);box-shadow:0 18px 34px -24px rgba(9,50,87,.55)}
.ml-page .t2-sb__top{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:18px}
.ml-page .t2-sb__top .pt-tag{margin:0}
.ml-page .t2-sb h3{margin-bottom:6px;font-size:21px}
/* §10 B */
.ml-page .t2-ab{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.ml-page .t2-ab>li{padding:0;overflow:hidden}
.ml-page .t2-ab__h{display:flex;align-items:center;gap:12px;padding:16px 20px;background:#093257}
.ml-page .t2-ab__h h3{color:#fff}
.ml-page .t2-ab ul{display:grid;gap:10px;padding:18px 20px 20px!important}
.ml-page .t2-ab ul li{font-size:15px;line-height:1.45;color:#2e3647}
/* §11 A */
.ml-page .t2-la{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:20px;align-items:stretch}
.ml-page .t2-la__map{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;align-content:center;gap:14px 20px;align-items:center;padding:30px 26px 24px;border-radius:16px;background:#093257;overflow:hidden}
.ml-page .t2-la__map::before{content:"";position:absolute;left:0;right:0;top:0;height:12px;background:__KEY_WHITE__ repeat-x 0 0/16px 12px;opacity:.22}
.ml-page .t2-la__map p.t2-la__eye{grid-column:1/-1;font-family:__SF__;font-size:22px;font-weight:700;color:#fff}
.ml-page .t2-la__map .kti-map{width:100%;max-width:250px;margin:0}
.ml-page .t2-la__map .km-label{display:none}
.ml-page .t2-la__cities{display:grid;gap:10px}
.ml-page .t2-la__cities li{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600}
.ml-page .t2-la__cities li{color:#fff}
.ml-page .t2-la__cities svg{color:#f2b94b}
.ml-page .t2-la__nums{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;gap:12px;padding-top:16px;border-top:1px solid rgba(255,255,255,.16)}
.ml-page .t2-la__nums span{font-size:14px;color:rgba(255,255,255,.8)}
.ml-page .t2-la__nums b{display:block;margin-bottom:4px;font-family:__SF__;font-size:34px;line-height:1;color:#fff}
.ml-page .t2-la__pts{display:grid;align-content:space-around;padding:6px 26px!important;border:1px solid #e9e0d2;border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(9,50,87,.45)}
.ml-page .t2-la__pts li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:16px;align-items:start;padding:18px 0}
.ml-page .t2-la__pts li+li{border-top:1px solid #efe7da}
.ml-page .t2-la__pts h3{margin:2px 0 4px}
/* §13 B */
/* §14 A */
.ml-page .t2-xa{position:relative;display:grid;grid-template-columns:1fr 1fr;border:1px solid #e9e0d2;border-radius:18px;overflow:hidden;box-shadow:0 14px 30px -24px rgba(9,50,87,.45)}
.ml-page .t2-xa__s{padding:30px 40px 30px 30px;background:#093257}
.ml-page .t2-xa__c{padding:30px 30px 30px 44px;background:#fff}
.ml-page .t2-xa__hd{display:flex;align-items:center;gap:14px;margin-bottom:18px}
.ml-page .t2-xa__hd h3{font-size:22px}
.ml-page .t2-xa__hd p{margin-top:4px;font-size:14.5px;line-height:1.45;color:#5d626b}
.ml-page .t2-xa__s .t2-xa__hd h3{color:#fff}
.ml-page .t2-xa__s .t2-xa__hd p{color:rgba(255,255,255,.75)}
.ml-page .t2-xa ul{display:grid;gap:12px}
.ml-page .t2-xa li{font-size:15px;line-height:1.5;color:#2e3647}
.ml-page .t2-xa li b{color:#093257}
.ml-page .t2-xa__s li{color:rgba(255,255,255,.88)}
.ml-page .t2-xa__s li b{color:#fff}
.ml-page .t2-xa__s .pt-tk{color:#f2b94b}
.ml-page .t2-xa__plus{position:absolute;left:50%;top:50%;z-index:1;display:grid;place-items:center;width:52px;height:52px;margin:-26px 0 0 -26px;border-radius:50%;background:#db4f35;color:#fff;font-family:__SF__;font-size:30px;font-weight:700;line-height:1;box-shadow:0 0 0 6px #fff}
.ml-page p.t2-xa__wl{margin:28px 0 14px;text-align:center;font-family:__SF__;font-size:21px;font-weight:700;color:#093257}
.ml-page .t2-xa__ways{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}
.ml-page .t2-xa__ways li{display:flex;flex-direction:column;align-items:center;gap:8px;padding:18px 14px;text-align:center}
.ml-page .t2-xa__ways b{font-family:__SF__;font-size:18px;color:#093257}
.ml-page .t2-xa__ways span:last-child{font-size:14.5px;line-height:1.45;color:#5d626b}
.ml-page p.t2-xa__btn{display:flex;justify-content:center;margin:22px 0 0}
/* §17 A: an icon head instead of the photo */
.ml-page .t2-pa3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.ml-page .t2-pc{display:flex;flex-direction:column;padding:0;overflow:hidden}
.ml-page .t2-pc__h{position:relative;display:grid;place-items:center;height:160px;background:radial-gradient(circle at 50% 50%,#fff 0,var(--tile) 62%)}
.ml-page .t2-pc__h::after{content:"";position:absolute;left:0;right:0;bottom:0;height:12px;background:__KEY_NAVY__ repeat-x 0 0/16px 12px;opacity:.16}
.ml-page .t2-pc__pill{position:absolute;left:16px;top:16px;padding:4px 10px;border-radius:6px;background:#093257;color:#fff;font-size:12.5px;font-weight:700}
.ml-page .t2-pc h3{margin:18px 22px 6px;font-size:21px}
.ml-page .t2-pc dl{padding:0 22px 20px!important}
.ml-page .t2-pc dl>div{padding:10px 0;border-top:1px solid #efe7da}
.ml-page .t2-pc dt{display:flex;align-items:center;gap:8px;font-size:12.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#5d626b}
.ml-page .t2-pc dt .pt-ic{padding:4px;border-radius:8px}
.ml-page .t2-pc dd{margin:6px 0 0;font-size:15px;line-height:1.5;color:#2e3647}
/* §19 A */
.ml-page .t2-ra{position:relative;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(3,auto);grid-auto-flow:column;padding:4px 0!important;border:1px solid #e9e0d2;border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(9,50,87,.45)}
.ml-page .t2-ra::before{content:"";position:absolute;left:50%;top:22px;bottom:22px;width:1px;background:#e9e0d2}
.ml-page .t2-ra>li{margin:0 26px}
.ml-page .t2-ra>li:not(:nth-child(3n+1)){border-top:1px solid #efe7da}
.ml-page .t2-ra__r{display:grid;grid-template-columns:auto minmax(0,1fr) 38px;gap:16px;align-items:center;height:100%;padding:18px 0;color:inherit;box-sizing:border-box}
.ml-page .t2-ra__r h3{margin-bottom:4px;transition:color .2s}
.ml-page .t2-ra__r p{font-size:14.5px;color:#5d626b}
.ml-page .t2-ra__go{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:color-mix(in srgb,var(--c) 12%,#fff);color:var(--c);transition:background .2s,color .2s}
.ml-page .t2-ra__r:hover .t2-ra__go{background:var(--c);color:#fff}
.ml-page .t2-ra__r:hover h3{color:var(--c)}
/* ---------------- Tweaks 2 · narrower widths */
@container klw (max-width:1000px){.ml-page .t2-ja{grid-template-columns:minmax(0,1fr);gap:12px;padding-left:64px!important}.ml-page .t2-ja::before{left:21px;right:auto;top:22px;bottom:22px;width:2px;height:auto;background:linear-gradient(180deg,#004a80,#52671c,#ce7e00,#039298,#093257)}.ml-page .t2-ja>li{display:block}.ml-page .t2-ja__n{position:absolute;left:-64px;top:50%;margin-top:-22px}.ml-page .t2-ja__c{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 16px;align-items:center;text-align:left}.ml-page .t2-ja__c .pt-ic{grid-row:1/3}.ml-page .t2-ja__c h3{margin:0}.ml-page .t2-sb{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .t2-ab{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .t2-xa__ways{grid-template-columns:repeat(3,minmax(0,1fr))}.ml-page .t2-pa3{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:900px){.ml-page .t2-la{grid-template-columns:minmax(0,1fr)}.ml-page .t2-xa{grid-template-columns:minmax(0,1fr)}.ml-page .t2-xa__plus{display:none}.ml-page .t2-xa__s,.ml-page .t2-xa__c{padding:26px 24px}}
@container klw (max-width:767px){.ml-page .t2-fa,.ml-page .t2-ra{grid-template-columns:minmax(0,1fr);grid-template-rows:none;grid-auto-flow:row}.ml-page .t2-fa::before,.ml-page .t2-ra::before{display:none}.ml-page .t2-fa>li:nth-child(n) .t2-fa__row,.ml-page .t2-ra>li:nth-child(n){border-top:1px solid #efe7da}.ml-page .t2-fa>li:first-child .t2-fa__row,.ml-page .t2-ra>li:first-child{border-top:0}}
@container klw (max-width:640px){.ml-page .t2-sb,.ml-page .t2-ab,.ml-page .t2-pa3{grid-template-columns:minmax(0,1fr)}.ml-page .t2-xa__ways{grid-template-columns:repeat(2,minmax(0,1fr))}.ml-page .t2-fa>li,.ml-page .t2-ra>li{padding:0 18px;margin:0}}
@container klw (max-width:560px){.ml-page .t2-fa__row{grid-template-columns:40px minmax(0,1fr)}.ml-page .t2-fa__n{font-size:30px}.ml-page .t2-fa__go{display:none}.ml-page .t2-la__map{grid-template-columns:minmax(0,1fr)}.ml-page .t2-la__map .kti-map{max-width:220px;justify-self:center}.ml-page .t2-la__pts{padding:4px 18px!important}.ml-page .t2-ra__r{grid-template-columns:auto minmax(0,1fr)}.ml-page .t2-ra__go{display:none}.ml-page .t2-ja{padding-left:0!important}.ml-page .t2-ja::before{display:none}.ml-page .t2-ja__n{position:static;margin:0 0 10px;box-shadow:none}}
@container klw (max-width:420px){.ml-page .t2-xa__ways{grid-template-columns:minmax(0,1fr)}}
@container klw (min-width:641px){.ml-page .t2-pa3{row-gap:0}.ml-page .t2-pc{display:grid;grid-row:span 6;grid-template-rows:subgrid;row-gap:0}.ml-page .t2-pc dl{display:contents}.ml-page .t2-pc dl>div{margin:0 22px}.ml-page .t2-pc dl>div:last-child{padding-bottom:20px}.ml-page .t2-pa3>li{margin-bottom:16px}}
""".replace("__SF__", SF)
XAW = "440px"   # §14: the measure that wraps every one of the ten items to two lines at 1440 and 1920 (measured, Tweaks 3)
T3 = r"""
/* ---------------------------------------------------------------- Tweaks 3 (2026-12-14): the option labels, the picks' fixes, the new t3 options */
.ml-page .t2-opt{margin:28px 0 0}
.ml-page .t2-opt+.t2-opt{margin-top:44px;padding-top:32px;border-top:2px dashed #d6c9b4}
.ml-page .t2-opt>p.t2-opt__l{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:0 0 16px;font-size:14px;font-weight:600;line-height:1.4;color:#5d626b}
.ml-page .t2-opt>p.t2-opt__l b{padding:4px 10px;border-radius:6px;background:#db4f35;color:#fff;font-size:12.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase}
.ml-page ol[class*="t3-"],.ml-page ul[class*="t3-"],.ml-page [class*="t3-"] ol,.ml-page [class*="t3-"] ul,.ml-page [class*="t3-"] dl{margin:0;padding:0;list-style:none}
.ml-page [class*="t3-"] li{margin:0}
.ml-page [class*="t3-"] .pt-tk{flex:none;color:var(--c,#52671c)}
/* §14 custom (picked A): every check item two lines (user): one measure for all ten */
.ml-page .t2-xa li>span{max-width:__XAW__}
.ml-page .t3-dc ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 24px}
.ml-page .t3-dc li{display:flex;align-items:flex-start;gap:10px;font-size:15px;line-height:1.45;color:#2e3647}
.ml-page .t3-dc .pt-tk{color:#52671c}
/* §12 B · number tiles */
.ml-page .t3-dn{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}
.ml-page .t3-dn>li{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:10px;padding:22px 18px 22px;overflow:hidden}
.ml-page .t3-dn__n{position:absolute;right:10px;top:2px;font-family:__SF__;font-size:68px;font-weight:700;line-height:1;color:transparent;-webkit-text-stroke:1.5px color-mix(in srgb,var(--c) 45%,#fff)}
.ml-page .t3-dn h3{margin:6px 0 0;font-size:20px;line-height:1.25;color:#093257}
.ml-page .t3-dn p{margin:0;font-size:15px;line-height:1.5;color:#2e3647}
.ml-page .t3-dc{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:24px;align-items:center;margin:18px 0 0;padding:24px 26px;border:1px solid color-mix(in srgb,#db4f35 22%,#fff);border-radius:16px;background:color-mix(in srgb,#db4f35 6%,#fff)}
.ml-page .t3-dc__h{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:14px;align-items:center}
.ml-page .t3-dc__h .pt-ic{grid-row:1/3}
.ml-page .t3-dc__h h3{margin:0;font-size:22px;line-height:1.2;color:#093257}
.ml-page .t3-dc__h p{margin:2px 0 0;font-size:14px;color:#5d626b}
/* ---------------- Tweaks 3 · narrower widths */
@container klw (max-width:1150px){.ml-page .t3-dn{grid-template-columns:repeat(3,minmax(0,1fr))}}
@container klw (max-width:1000px){ .ml-page .t3-dc{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:767px){   .ml-page .t3-dn{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container klw (max-width:640px){ .ml-page .t3-dc ul{grid-template-columns:minmax(0,1fr)}}
@container klw (max-width:560px){.ml-page .t3-dn{grid-template-columns:minmax(0,1fr)}    .ml-page .t3-dc{padding:18px}}
/* ---------------------------------------------------------------- Tweaks 4 (2026-12-14): new options for §2, 5, 6, 7, the §8 outcomes, §13; the CTA's points */
.ml-page ol[class*="t4-"],.ml-page ul[class*="t4-"],.ml-page [class*="t4-"] ol,.ml-page [class*="t4-"] ul,.ml-page [class*="t4-"] dl{margin:0;padding:0;list-style:none}
.ml-page [class*="t4-"] li{margin:0}
.ml-page [class*="t4-"] dd{margin:0}
.ml-page [class*="t4-"] .pt-tk{flex:none;color:var(--c,#52671c)}
.ml-page [class*="t4-"] h3{font-family:__SF__}
.ml-page [class*="t4-"] a{text-decoration:none}
.ml-page .t2-opt .pt-avail{margin-top:22px}
/* §2 A · dictionary entry */
.ml-page .t4-wd{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:20px;align-items:stretch}
.ml-page .t4-wd__entry{position:relative;padding:30px 32px 28px;overflow:hidden}
.ml-page .t4-wd__entry::before{content:"";position:absolute;left:0;right:0;top:0;height:12px;background:__KEY_NAVY__ repeat-x 0 0/16px 12px;opacity:.5}
.ml-page p.t4-wd__hw{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px;margin:6px 0 18px;padding-bottom:16px;border-bottom:1px solid #efe7da}
.ml-page .t4-wd__hw b{font-family:__SF__;font-size:34px;line-height:1.1;color:#093257}
.ml-page .t4-wd__hw i{font-size:16px;color:#5d626b}
.ml-page .t4-wd__hw em{font-family:__SF__;font-size:17px;font-style:italic;color:#db4f35}
.ml-page .t4-wd__entry li+li{margin-top:16px}
.ml-page .t4-wd__q{display:block;margin-bottom:4px;font-family:__SF__;font-size:19px;font-weight:700;color:var(--c)}
.ml-page .t4-wd__entry li p{margin:0;font-size:15.5px;line-height:1.65;color:#2e3647}
.ml-page .t4-wd__entry li p b{color:#093257}
.ml-page .t4-wd__side{display:flex;flex-direction:column;padding:28px 28px 24px;border-radius:16px;background:#093257;color:#fff}
.ml-page p.t4-wd__l{margin:0 0 14px;font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#f2b94b}
.ml-page .t4-wd__side ol{display:flex;flex:1;flex-direction:column;justify-content:space-between;gap:14px}
.ml-page .t4-wd__side li{display:grid;grid-template-columns:56px minmax(0,1fr);gap:14px;align-items:center}
.ml-page .t4-wd__rn{font-family:__SF__;font-size:34px;font-weight:700;line-height:1;text-align:center;color:color-mix(in srgb,var(--c) 45%,#fff)}
.ml-page .t4-wd__side li span:last-child{font-size:14.5px;line-height:1.45;color:#d7e1ec}
.ml-page .t4-wd__side li b{display:block;font-family:__SF__;font-size:20px;color:#fff}
.ml-page .t4-wd__fx{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:40px;margin:20px 0 0!important;padding:10px 28px!important;border:1px solid #e9e0d2;border-radius:16px;background:#fff}
.ml-page .t4-wd__fx>div{display:flex;align-items:baseline;gap:12px;padding:12px 0;border-bottom:1px dotted #cfc2ad}
.ml-page .t4-wd__fx>div:nth-last-child(-n+2){border-bottom:0}
.ml-page .t4-wd__fx dt{flex:none;width:150px;font-size:12.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-wd__fx dd{font-size:15px;line-height:1.5;color:#2e3647}
/* §2 B · Greek temple */
.ml-page .t4-wt{max-width:1080px;margin:0 auto}
.ml-page .t4-wt__ped{display:grid;place-items:end center;height:96px;margin:0 -10px;padding-bottom:12px;background:#093257;clip-path:polygon(50% 0,100% 100%,0 100%)}
.ml-page p.t4-wt__arch{position:relative;margin:0 -10px;padding:18px 40px 30px;background:#0d3757;font-family:__SF__;font-size:19px;line-height:1.55;text-align:center;color:#e6edf5}
.ml-page p.t4-wt__arch b{color:#fff}
.ml-page p.t4-wt__arch::after{content:"";position:absolute;left:0;right:0;bottom:6px;height:12px;background:__KEY_WHITE__ repeat-x 0 0/16px 12px;opacity:.35}
.ml-page .t4-wt__cols{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:34px;padding:0 18px}
.ml-page .t4-wt__cols>li{display:flex;flex-direction:column}
.ml-page .t4-wt__cap{display:block;height:16px;margin:0 -12px;border-radius:0 0 6px 6px;background:#e9e0d2;box-shadow:inset 0 -3px 0 var(--c)}
.ml-page .t4-wt__shaft{display:flex;flex:1;flex-direction:column;align-items:center;gap:8px;padding:24px 16px 26px;background:repeating-linear-gradient(90deg,#fff 0 14px,#f6f0e6 14px 16px);border-left:1px solid #e9e0d2;border-right:1px solid #e9e0d2;text-align:center}
.ml-page .t4-wt__shaft h3{margin:4px 0 0;font-size:21px;line-height:1.2;color:#093257}
.ml-page .t4-wt__shaft p{margin:0;padding:6px 8px;border-radius:8px;background:rgba(255,255,255,.92);font-size:14.5px;line-height:1.5;color:#2e3647}
.ml-page .t4-wt__base{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));row-gap:14px;margin:0 -10px!important;padding:16px 8px!important;border:1px solid #e0d4c2;background:#f3eae0}
.ml-page .t4-wt__base>div{padding:4px 12px;border-left:1px solid #e0d4c2}
.ml-page .t4-wt__base>div:nth-child(3n+1){border-left:0}
.ml-page .t4-wt__base dt{display:flex;align-items:center;gap:6px;font-size:12px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-wt__base dd{margin-top:4px;font-size:14.5px;line-height:1.45;color:#2e3647}
.ml-page .t4-wt__step{display:block;height:12px;margin:0 -22px;background:#e9dccb}
.ml-page .t4-wt__step--2{margin:0 -34px;background:#dccbb4;border-radius:0 0 6px 6px}
.ml-page .t4-wt__why{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px;max-width:1080px;margin:28px auto 0}
.ml-page p.t4-wt__q{display:flex;align-items:center;gap:12px;margin:0 0 8px;font-family:__SF__;font-size:20px;font-weight:700;color:#093257}
.ml-page .t4-wt__why p:not([class]){margin:0;font-size:15.5px;line-height:1.65;color:#2e3647}
/* §2 C · statement */
.ml-page p.t4-ws__big{max-width:980px;margin:0;font-family:__SF__;font-size:clamp(22px,2.2cqw,30px);line-height:1.45;color:#093257}
.ml-page p.t4-ws__big b{color:#db4f35}
.ml-page .t4-ws__two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px;max-width:980px;margin:22px 0 0;padding-top:20px;border-top:1px solid #e0d4c2}
.ml-page .t4-ws__two>div+div{padding-left:40px;border-left:1px solid #e0d4c2}
.ml-page p.t4-ws__q{margin:0 0 6px;font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-ws__two p:not([class]){margin:0;font-size:15.5px;line-height:1.65;color:#2e3647}
.ml-page .t4-ws__caps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin:34px 0 0!important}
.ml-page .t4-ws__caps li{display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:0 24px;border-left:1px solid #e0d4c2}
.ml-page .t4-ws__caps li:first-child{padding-left:0;border-left:0}
.ml-page .t4-ws__caps b{margin-top:6px;font-family:__SF__;font-size:21px;color:#093257}
.ml-page .t4-ws__caps span{font-size:14.5px;line-height:1.5;color:#5d626b}
.ml-page .t4-ws__fx{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px 28px;margin:34px 0 0!important;padding:30px 30px 26px!important;border-radius:16px;background:#0d3757;overflow:hidden}
.ml-page .t4-ws__fx::before{content:"";position:absolute;left:0;right:0;top:0;height:12px;background:__KEY_WHITE__ repeat-x 0 0/16px 12px;opacity:.22}
.ml-page .t4-ws__fx dt{display:flex;align-items:center;gap:10px;font-size:12.5px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:#f2b94b}
.ml-page .t4-ws__fx dd{margin-top:6px;font-size:15px;line-height:1.5;color:#e6edf5}
/* §2 D · explorer (tabs) */
.ml-page .t4-wx{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:20px;align-items:stretch}
.ml-page .t4-wx__tabs{display:flex;flex-direction:column;gap:8px}
.ml-page .t4-wx__tab{display:flex;align-items:center;gap:14px;width:100%;margin:0;padding:12px 16px;border:1.5px solid #e9e0d2;border-radius:14px;background:#fff;color:#093257;font:inherit;text-align:left;cursor:pointer;transition:border-color .2s,background .2s}
.ml-page .t4-wx__tab>span:nth-child(2){flex:1}
.ml-page .t4-wx__tab small{display:block;font-size:12px;font-weight:800;letter-spacing:.08em;color:var(--c)}
.ml-page .t4-wx__tab b{display:block;font-family:__SF__;font-size:19px;line-height:1.2;color:#093257}
.ml-page .t4-wx__tab>svg{flex:none;color:#b9ab95;transition:transform .2s}
.ml-page .t4-wx__tab:hover,.ml-page .t4-wx__tab:focus{background:#fff;border-color:var(--c);color:#093257}
.ml-page .t4-wx__tab[aria-selected="true"]{border-color:var(--c);background:color-mix(in srgb,var(--c) 8%,#fff);box-shadow:inset 4px 0 0 var(--c)}
.ml-page .t4-wx__tab[aria-selected="true"]>svg{color:var(--c);transform:translateX(3px)}
.ml-page .t4-wx__tab:focus-visible{outline:2px solid #db4f35;outline-offset:2px}
.ml-page .t4-wx__p{height:100%;padding:32px 34px;border:1px solid #e9e0d2;border-top:4px solid var(--c);border-radius:16px;background:#fff;box-shadow:0 14px 30px -24px rgba(9,50,87,.45);box-sizing:border-box}
.ml-page .t4-wx__p[hidden]{display:none}
.ml-page .t4-wx__ph{display:flex;align-items:center;gap:16px;margin-bottom:18px}
.ml-page .t4-wx__ph h3{margin:0;font-size:28px;line-height:1.2;color:#093257}
.ml-page p.t4-wx__lead{margin:0;font-family:__SF__;font-size:21px;line-height:1.6;color:#2e3647}
.ml-page p.t4-wx__lead b{color:#093257}
.ml-page .t4-wx__caps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 24px}
.ml-page .t4-wx__caps li{display:flex;align-items:flex-start;gap:12px;font-size:14.5px;line-height:1.5;color:#5d626b}
.ml-page .t4-wx__caps b{display:block;font-family:__SF__;font-size:19px;color:#093257}
.ml-page .t4-wx__fx{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 28px}
.ml-page .t4-wx__fx dt{display:flex;align-items:center;gap:8px;font-size:12.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-wx__fx dd{margin-top:4px;font-size:15px;line-height:1.5;color:#2e3647}
/* §2 E · bento */
.ml-page .t4-wb{display:grid;gap:14px}
.ml-page .t4-wb__top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}
.ml-page .t4-wb__side{display:grid;grid-template-rows:1fr 1fr;gap:14px}
.ml-page .t4-wb__caps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.ml-page .t4-wb__fxs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.ml-page .t4-wb__t{position:relative;padding:22px 24px;border:1px solid #e9e0d2;border-radius:18px;background:#fff;overflow:hidden}
.ml-page .t4-wb__t--main{display:flex;flex-direction:column;padding:22px 30px 30px;border:0;background:#093257}
.ml-page .t4-wb__t--main>svg{position:absolute;right:24px;bottom:20px;opacity:.18}
.ml-page .t4-wb__t--main p.t4-wb__l{color:#f2b94b}
.ml-page p.t4-wb__big{position:relative;margin:0;font-family:__SF__;font-size:clamp(20px,1.8cqw,25px);line-height:1.5;color:#e6edf5}
.ml-page p.t4-wb__big b{color:#fff}
.ml-page .t4-wb__t--why{border:0;background:#f3eae0}
.ml-page .t4-wb__t--chg{border:0;background:#dfeaf1}
.ml-page p.t4-wb__l{display:flex;align-items:center;gap:10px;margin:0 0 10px;font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#093257}
.ml-page .t4-wb__t p:not([class]){margin:0;font-size:15px;line-height:1.6;color:#2e3647}
.ml-page .t4-wb__t--cap{border:0;background:var(--tile)}
.ml-page .t4-wb__t--cap h3{margin:8px 0 4px;font-size:20px;color:#093257}
.ml-page .t4-wb__t--cap p{font-size:14.5px;color:#2e3647}
.ml-page .t4-wb__t--fx{display:flex;flex-direction:column;gap:6px;padding:16px 18px;border-top:3px solid var(--c)}
.ml-page .t4-wb__t--fx b{font-size:12.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-wb__t--fx span{font-size:14px;line-height:1.5;color:#2e3647}
/* §5 A · level board */
.ml-page .t4-cb{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr) minmax(0,1fr);gap:16px;align-items:start}
.ml-page .t4-cb__i ul{columns:2;column-gap:8px}.ml-page .t4-cb__i li{break-inside:avoid}
.ml-page .t4-cb__col{border-radius:18px;background:#fff;border:1px solid #e9e0d2;overflow:hidden}
.ml-page .t4-cb__h{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;padding:18px 20px 16px;border-bottom:1px solid #efe7da}
.ml-page .t4-cb__f .t4-cb__h{background:#eef6fc}.ml-page .t4-cb__i .t4-cb__h{background:#f6f5e6}.ml-page .t4-cb__a .t4-cb__h{background:#fdf0e9}
.ml-page .t4-cb__h .pt-lv{font-size:14px;padding:5px 16px}
.ml-page .t4-cb__h b{font-family:__SF__;font-size:19px;color:#093257}
.ml-page .t4-cb__h p{flex-basis:100%;margin:0;font-size:14px;line-height:1.5;color:#5d626b}
.ml-page .t4-cb ul{padding:6px 8px!important}
.ml-page .t4-cb__c{display:flex;flex-direction:column;gap:2px;padding:10px 12px 10px 14px;border-left:3px solid var(--c);border-radius:4px 10px 10px 4px;color:inherit;transition:background .2s}
.ml-page .t4-cb li{padding-bottom:4px}
.ml-page .t4-cb__c small{font-size:11.5px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-cb__c b{font-size:15.5px;line-height:1.35;color:#093257}
.ml-page .t4-cb__c:hover{background:#faf6f0}
.ml-page .t4-cb__c:hover b{color:var(--c)}
/* §5 B · shelves */
.ml-page .t4-cs{display:grid;gap:14px}
.ml-page .t4-cs__r{display:grid;grid-template-columns:270px minmax(0,1fr);border:1px solid #e9e0d2;border-radius:18px;background:#fff;overflow:hidden}
.ml-page .t4-cs__a{display:flex;flex-direction:column;align-items:flex-start;gap:6px;padding:20px;background:color-mix(in srgb,var(--c) 7%,#fff);border-right:4px solid var(--c)}
.ml-page .t4-cs__a h3{margin:4px 0 0;font-size:19px;line-height:1.25;color:#093257}
.ml-page .t4-cs__a small{font-size:13px;font-weight:800;color:var(--c)}
.ml-page .t4-cs__a p{margin:0;font-size:13.5px;line-height:1.5;color:#5d626b}
.ml-page .t4-cs__nav{display:flex;gap:8px;margin-top:auto;padding-top:8px}
.ml-page .t4-cs__b{display:grid;place-items:center;width:38px;height:38px;margin:0;padding:0;border:1.5px solid color-mix(in srgb,var(--c) 40%,#fff);border-radius:50%;background:#fff;color:var(--c);cursor:pointer}
.ml-page .t4-cs__b:hover,.ml-page .t4-cs__b:focus{background:var(--c);border-color:var(--c);color:#fff}
.ml-page .t4-cs__b:focus-visible{outline:2px solid #db4f35;outline-offset:2px}
.ml-page .t4-cs__track{display:flex;gap:12px;padding:16px!important;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:thin;scroll-padding:16px}
.ml-page .t4-cs__track>li{flex:0 0 230px;scroll-snap-align:start}
.ml-page a.t4-cs__c.klw-card{display:flex;flex-direction:column;align-items:flex-start;gap:6px;height:100%;padding:14px 16px;border-top:3px solid var(--c);box-sizing:border-box;color:inherit}
.ml-page .t4-cs__c b{font-family:__SF__;font-size:16.5px;line-height:1.3;color:#093257}
.ml-page .t4-cs__c small{display:-webkit-box;margin-bottom:auto;padding-bottom:6px;overflow:hidden;-webkit-line-clamp:3;-webkit-box-orient:vertical;font-size:13.5px;line-height:1.45;color:#5d626b}
/* §5 C · search + A to Z */
.ml-page .t4-cz{padding:24px 26px 26px;border:1px solid #e9e0d2;border-radius:18px;background:#fff}
.ml-page .t4-cz__bar{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:16px;padding-bottom:20px;border-bottom:1px solid #efe7da}
.ml-page .t4-cz__lab{font-family:__SF__;font-size:20px;font-weight:700;color:#093257}
.ml-page .t4-cz__in{position:relative;display:block}
.ml-page .t4-cz__in svg{position:absolute;left:16px;top:50%;transform:translateY(-50%);color:#5d626b;pointer-events:none}
.ml-page .t4-cz__in input{width:100%;height:52px;margin:0;padding:0 18px 0 48px!important;border:1.5px solid #ddd2c1;border-radius:12px;background:#faf6f0;font:inherit;font-size:16px;color:#093257;box-sizing:border-box}
.ml-page .t4-cz__in input:focus{border-color:#093257;background:#fff;outline:2px solid #db4f35;outline-offset:1px}
.ml-page p.t4-cz__n{margin:0;font-size:14.5px;color:#5d626b;white-space:nowrap}
.ml-page p.t4-cz__n b{color:#093257}
.ml-page .t4-cz__g{columns:3 260px;column-gap:34px;margin-top:18px}
.ml-page .t4-cz__grp{break-inside:avoid;padding:0 0 12px}
.ml-page .t4-cz__grp[hidden],.ml-page .t4-cz__g li[hidden]{display:none}
.ml-page p.t4-cz__L{margin:0 0 4px;padding-bottom:2px;border-bottom:2px solid #f3eae0;font-family:__SF__;font-size:24px;font-weight:700;color:#db4f35}
.ml-page .t4-cz__c{display:flex;align-items:flex-start;gap:10px;padding:7px 4px;border-radius:8px;color:inherit;transition:background .2s}
.ml-page .t4-cz__c:hover{background:#faf6f0}
.ml-page .t4-dot{flex:none;width:10px;height:10px;margin-top:6px;border-radius:50%;background:var(--c)}
.ml-page .t4-cz__c b{display:block;font-size:15px;line-height:1.35;color:#093257}
.ml-page .t4-cz__c small{display:block;font-size:12.5px;color:#5d626b}
.ml-page .t4-cz__c:hover b{color:var(--c)}
.ml-page p.t4-cz__none{margin:16px 0 0;font-size:15px;color:#5d626b}
.ml-page p.t4-cz__none[hidden]{display:none}
/* §6 A · metro map */
.ml-page .t4-px{padding:8px 26px}
.ml-page .t4-px__r{display:grid;grid-template-columns:300px minmax(0,1fr) auto;gap:28px;align-items:center;padding:24px 0}
.ml-page .t4-px__r+.t4-px__r{border-top:1px dashed #ddd0bd}
.ml-page .t4-px__l{display:flex;align-items:flex-start;gap:14px}
.ml-page .t4-px__l small{display:block;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-px__l h3{margin:2px 0 4px;font-size:21px;line-height:1.2;color:#093257}
.ml-page .t4-px__l p{margin:0;font-size:13.5px;line-height:1.5;color:#5d626b}
.ml-page .t4-px__st{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.ml-page .t4-px__st::before{content:"";position:absolute;left:0;right:0;top:11px;height:8px;border-radius:8px;background:var(--c)}
.ml-page .t4-px__c{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px;padding:0 8px;text-align:center;color:inherit}
.ml-page .t4-px__dot{width:30px;height:30px;border:6px solid var(--c);border-radius:50%;background:#fff;box-sizing:border-box;transition:transform .2s}
.ml-page .t4-px__c small{margin-top:4px;font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#5d626b}
.ml-page .t4-px__c b{font-size:15px;line-height:1.35;color:#093257}
.ml-page .t4-px__c:hover .t4-px__dot{transform:scale(1.15)}
.ml-page .t4-px__c:hover b{color:var(--c)}
.ml-page .t4-px__go{padding:10px 16px;border:2px solid var(--c);border-radius:99px;white-space:nowrap}
.ml-page .t4-px__go:hover{background:var(--c);color:#fff!important}
/* §6 B · one road */
.ml-page p.t4-pr__cap{margin:0 0 14px;font-family:__SF__;font-style:italic;font-size:18px;color:#5d626b}
.ml-page .t4-pr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:auto auto auto auto}
.ml-page .t4-pr__seg{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;padding:0 14px}
.ml-page .t4-pr__h{display:flex;align-items:center;gap:12px;padding:16px 16px 12px;border-radius:16px 16px 0 0;background:var(--tile)}
.ml-page .t4-pr__h h3{margin:0 0 4px;font-size:20px;line-height:1.2;color:#093257}
.ml-page p.t4-pr__d{margin:0;padding:0 16px 18px;border-radius:0 0 16px 16px;background:var(--tile);font-size:14px;line-height:1.5;color:#2e3647}
.ml-page .t4-pr__road{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin:22px -14px 0!important}
.ml-page .t4-pr__road::before{content:"";position:absolute;left:0;right:0;top:17px;height:10px;background:var(--c)}
.ml-page .t4-pr__seg:first-child .t4-pr__road::before{left:14px;border-radius:10px 0 0 10px}
.ml-page .t4-pr__seg:last-child .t4-pr__road::before{right:14px;border-radius:0 10px 10px 0}
.ml-page .t4-pr__c{position:relative;display:flex;flex-direction:column;align-items:center;gap:8px;padding:0 6px;text-align:center;color:inherit}
.ml-page .t4-pr__n{display:grid;place-items:center;width:44px;height:44px;border:4px solid var(--c);border-radius:50%;background:#fff;font-family:__SF__;font-size:18px;font-weight:700;color:#093257;box-sizing:border-box;transition:background .2s,color .2s}
.ml-page .t4-pr__c b{font-size:14.5px;line-height:1.35;color:#093257}
.ml-page .t4-pr__c:hover .t4-pr__n{background:var(--c);color:#fff}
.ml-page .t4-pr__go{justify-self:center;margin-top:14px}
/* §6 C · boarding passes */
.ml-page .t4-pt{display:grid;gap:16px}
.ml-page .t4-pt>li{position:relative;display:grid;grid-template-columns:minmax(0,1fr) 240px;border-radius:18px;background:#fff;box-shadow:0 16px 34px -26px rgba(9,50,87,.55);filter:drop-shadow(0 1px 0 #e9e0d2)}
.ml-page .t4-pt__main{padding:24px 28px;border-left:8px solid var(--c);border-radius:18px 0 0 18px}
.ml-page p.t4-pt__eye{margin:0;font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-pt__main h3{margin:4px 0 6px;font-size:25px;line-height:1.2;color:#093257}
.ml-page p.t4-pt__d{max-width:640px;margin:0 0 16px;font-size:14.5px;line-height:1.55;color:#5d626b}
.ml-page .t4-pt__route{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.ml-page .t4-pt__route li{position:relative}
.ml-page .t4-pt__route li+li::before{content:"";position:absolute;left:-10px;top:50%;width:8px;height:8px;border-top:2px solid var(--c);border-right:2px solid var(--c);transform:translate(-50%,-50%) rotate(45deg)}
.ml-page .t4-pt__c{display:flex;flex-direction:column;gap:2px;height:100%;padding:10px 14px;border:1.5px dashed color-mix(in srgb,var(--c) 45%,#fff);border-radius:12px;background:var(--tile);box-sizing:border-box;color:inherit}
.ml-page .t4-pt__c small{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-pt__c b{font-size:15px;line-height:1.35;color:#093257}
.ml-page .t4-pt__c:hover{border-style:solid;border-color:var(--c)}
.ml-page .t4-pt__stub{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:14px;padding:24px 24px 22px;border-left:2px dashed #d6c9b4;border-radius:0 18px 18px 0;background:color-mix(in srgb,var(--c) 6%,#fff)}
.ml-page .t4-pt__stub::before,.ml-page .t4-pt__stub::after{content:"";position:absolute;left:-13px;width:24px;height:24px;border-radius:50%;background:var(--pg,#f9f5ee)}
.ml-page .t4-pt__stub::before{top:-12px}.ml-page .t4-pt__stub::after{bottom:-12px}
.ml-page .t4-pt__stub dl{display:grid;grid-template-columns:auto auto;gap:4px 18px}
.ml-page .t4-pt__stub dt{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#5d626b}
.ml-page .t4-pt__stub dd{font-family:__SF__;font-size:18px;font-weight:700;color:#093257}
.ml-page .t4-pt__stub div{display:flex;flex-direction:column;gap:4px}
.ml-page .t4-pt__btn{height:46px;margin-top:auto;padding:0 18px;gap:8px;background:#093257;color:#fff!important}
.ml-page .t4-pt__btn:hover{background:var(--c)}
/* §7 A · head to head */
.ml-page .t4-mh__bar{display:grid;grid-template-columns:minmax(0,1fr) 170px minmax(0,1fr);align-items:end;margin-bottom:14px}
.ml-page .t4-mh__sel{display:flex;flex-direction:column;gap:6px}
.ml-page .t4-mh__sel span{font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#5d626b}
.ml-page .t4-mh__sel select{width:100%;height:50px;margin:0;padding:0 16px;border:1.5px solid #ddd2c1;border-radius:12px;background:#fff;font:inherit;font-size:16px;font-weight:700;color:#093257;cursor:pointer}
.ml-page .t4-mh__sel select:focus{border-color:#093257;outline:2px solid #db4f35;outline-offset:1px}
.ml-page .t4-mh__vs{justify-self:center;align-self:center;margin-top:20px;font-family:__SF__;font-style:italic;font-size:22px;color:#db4f35}
.ml-page .t4-mh__grid{display:grid;grid-template-columns:minmax(0,1fr) 170px minmax(0,1fr)}
.ml-page .t4-mh__g{display:contents}
.ml-page .t4-mh__g[hidden]{display:none}
.ml-page .r1{grid-row:1}.ml-page .r2{grid-row:2}.ml-page .r3{grid-row:3}.ml-page .r4{grid-row:4}.ml-page .r5{grid-row:5}
.ml-page .s0{grid-column:1}.ml-page .s1{grid-column:3}
.ml-page .t4-mh__lab{grid-column:2;align-self:center;padding:0 12px;font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;text-align:center;color:#5d626b}
.ml-page .t4-mh__lab--vs{font-family:__SF__;font-style:italic;font-size:26px;font-weight:700;letter-spacing:0;text-transform:none;color:#db4f35}
.ml-page .t4-mh__x{padding:16px 24px;border:1px solid #e9e0d2;border-width:0 1px;background:#fff}
.ml-page .t4-mh__x small{display:none}
.ml-page .t4-mh__x p{margin:0;font-size:15.5px;line-height:1.55;color:#2e3647}
.ml-page .t4-mh__x.r2 p{font-family:__SF__;font-style:italic;font-size:18px;color:#093257}
.ml-page .t4-mh__x+.t4-mh__x:not(.r5),.ml-page .t4-mh__x.r3,.ml-page .t4-mh__x.r4{border-top:1px solid #efe7da}
.ml-page .t4-mh__x--h{display:flex;align-items:center;gap:14px;padding:20px 24px;border:0;border-radius:16px 16px 0 0;background:var(--c)}
.ml-page .t4-mh__x--h b{display:block;margin-bottom:6px;font-family:__SF__;font-size:22px;line-height:1.2;color:#fff}
.ml-page .t4-mh__x--f{padding-bottom:22px;border-bottom-width:1px;border-radius:0 0 16px 16px}
.ml-page .t4-mh__btn{height:46px;gap:8px;padding:0 20px;background:#093257;color:#fff!important}
.ml-page .t4-mh__btn:hover{background:var(--c)}
/* §7 B · spectrum */
.ml-page p.t4-msp__axis{position:relative;display:flex;justify-content:space-between;margin:0 0 20px;padding-bottom:16px;font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#5d626b}
.ml-page p.t4-msp__axis::after{content:"";position:absolute;left:0;right:8px;bottom:0;height:6px;border-radius:6px;background:linear-gradient(90deg,#004a80,#52671c,#ce7e00,#db4f35)}
.ml-page p.t4-msp__axis::before{content:"";position:absolute;right:0;bottom:-5px;border:8px solid transparent;border-left:12px solid #db4f35;border-right:0}
.ml-page .t4-msp ol{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.ml-page .t4-msp li{display:flex;flex-direction:column;align-items:center}
.ml-page .t4-msp__mk{display:grid;place-items:center;width:34px;height:34px;margin-top:-41px;border:4px solid #f9f5ee;border-radius:50%;background:var(--c);color:#fff;font-weight:800;font-size:14px}
.ml-page .t4-msp__mk::after{content:"";position:absolute}
.ml-page .t4-msp__c{display:flex;flex:1;flex-direction:column;gap:10px;width:100%;margin-top:18px;padding:20px 20px 22px;border-top:4px solid var(--c);box-sizing:border-box}
.ml-page .t4-msp__h{display:flex;align-items:center;justify-content:space-between;gap:10px}
.ml-page .t4-msp__c h3{margin:0;font-size:21px;line-height:1.2;color:#093257}
.ml-page p.t4-msp__w{margin:0;font-family:__SF__;font-style:italic;font-size:17px;line-height:1.45;color:#093257}
.ml-page .t4-msp__w small,.ml-page .t4-mf__w small{display:block;margin-bottom:4px;font-family:Inter,system-ui,sans-serif;font-style:normal;font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--c)}
.ml-page .t4-msp dl,.ml-page .t4-mf dl{display:grid;gap:10px;margin-bottom:auto!important}
.ml-page .t4-msp dt,.ml-page .t4-mf dt{font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#5d626b}
.ml-page .t4-msp dd,.ml-page .t4-mf dd{margin-top:2px;font-size:14.5px;line-height:1.5;color:#2e3647}
/* §7 C · flip cards */
.ml-page .t4-mf{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.ml-page .t4-mf__it{perspective:1400px}
.ml-page .t4-mf__in{display:grid;height:100%;transform-style:preserve-3d;transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.ml-page .t4-mf__it.is-flip .t4-mf__in{transform:rotateY(180deg)}
.ml-page .t4-mf__f{grid-area:1/1;display:flex;flex-direction:column;align-items:flex-start;gap:12px;min-height:420px;padding:24px 22px;border-radius:18px;-webkit-backface-visibility:hidden;backface-visibility:hidden;box-sizing:border-box}
.ml-page .t4-mf__fr{background:var(--c);box-shadow:0 18px 34px -24px rgba(9,50,87,.7)}
.ml-page .t4-mf__fr .pt-lv{background:rgba(255,255,255,.92)}
.ml-page .t4-mf__fr h3{margin:0;font-size:24px;line-height:1.2;color:#fff}
.ml-page p.t4-mf__w{margin:0 0 auto;font-family:__SF__;font-style:italic;font-size:17.5px;line-height:1.45;color:#fff}
.ml-page .t4-mf__fr .t4-mf__w small{color:rgba(255,255,255,.75)}
.ml-page .t4-mf__bk{border:1px solid #e9e0d2;border-top:5px solid var(--c);background:#fff;transform:rotateY(180deg)}
.ml-page p.t4-mf__bt{margin:0;font-family:__SF__;font-size:20px;font-weight:700;line-height:1.25;color:#093257}
.ml-page .t4-mf__flip{display:inline-flex;align-items:center;gap:8px;margin:0;padding:10px 14px;border:1.5px solid rgba(255,255,255,.55);border-radius:99px;background:transparent;color:#fff;font:inherit;font-size:14px;font-weight:700;cursor:pointer}
.ml-page .t4-mf__flip:hover,.ml-page .t4-mf__flip:focus{background:#fff;border-color:#fff;color:#093257}
.ml-page .t4-mf__flip:focus-visible{outline:2px solid #f2b94b;outline-offset:2px}
.ml-page .t4-mf__flip--back{padding:6px 10px;border-color:#ddd2c1;color:#5d626b}
.ml-page .t4-mf__flip--back:hover,.ml-page .t4-mf__flip--back:focus{background:#f3eae0;border-color:#ddd2c1;color:#093257}
.ml-page .t4-mf__btn{height:46px;gap:8px;padding:0 18px;background:#093257;color:#fff!important}
.ml-page .t4-mf__btn:hover{background:var(--c)}
@media (prefers-reduced-motion:reduce){.ml-page .t4-mf__in{transition:none}}
/* §8 journey · outcome options (one line each above 560px: user, Tweaks 3) */
.ml-page .t2-ja+.t2-opt{margin-top:34px}
.ml-page .t4-jc{text-align:center}
.ml-page p.t4-jc__e{margin:0;font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#3a4c1f}
.ml-page p.t4-jc__h{margin:4px 0 18px;font-family:__SF__;font-size:28px;font-weight:700;color:#093257}
.ml-page .t4-jc ul{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.ml-page .t4-jc li{display:inline-flex;align-items:center;gap:10px;padding:6px 18px 6px 6px;border:1.5px solid color-mix(in srgb,var(--c) 35%,#fff);border-radius:99px;background:#fff;font-size:15.5px;font-weight:600;white-space:nowrap;color:#093257;box-shadow:0 10px 22px -18px rgba(9,50,87,.5)}
.ml-page .t4-jc li .pt-ic{padding:6px;border-radius:50%}
.ml-page .t4-jl{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:36px;align-items:center;padding:30px 34px}
.ml-page .t4-jl__h{padding-left:18px;border-left:4px solid #db4f35}
.ml-page p.t4-jl__e{margin:0;font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#3a4c1f}
.ml-page p.t4-jl__t{margin:6px 0 0;font-family:__SF__;font-size:clamp(28px,2.6cqw,38px);font-weight:700;line-height:1.15;color:#093257}
.ml-page .t4-jl li{display:flex;align-items:center;gap:16px;padding:10px 0;font-size:16px;font-weight:600;white-space:nowrap;color:#2e3647}
.ml-page .t4-jl li+li{border-top:1px solid #efe7da}
.ml-page .t4-jl__n{flex:none;width:34px;font-family:__SF__;font-size:20px;font-weight:700;color:var(--c)}
.ml-page .t4-jm{display:grid;grid-template-columns:minmax(0,1fr) 230px minmax(0,1fr);gap:30px;align-items:center}
.ml-page .t4-jm__s{display:grid;gap:14px}
.ml-page .t4-jm__s li{position:relative;display:flex;align-items:center;gap:12px;padding:10px 14px;border:1px solid #e9e0d2;border-radius:14px;background:#fff;font-size:15.5px;font-weight:600;white-space:nowrap;color:#093257}
.ml-page .t4-jm__s--l li{flex-direction:row-reverse;text-align:right}
.ml-page .t4-jm__s li::after{content:"";position:absolute;top:50%;width:30px;height:2px;background:color-mix(in srgb,var(--c) 50%,#fff)}
.ml-page .t4-jm__s--l li::after{right:-31px}.ml-page .t4-jm__s--r li::after{left:-31px}
.ml-page .t4-jm__md{display:grid;place-items:center;width:230px;height:230px;border-radius:50%;background:#093257;box-shadow:0 0 0 8px #f9f5ee,0 0 0 10px #d6c9b4,0 24px 40px -22px rgba(9,50,87,.8)}
.ml-page .t4-jm__md>span{display:flex;flex-direction:column;align-items:center;gap:6px;padding:0 26px;text-align:center}
.ml-page .t4-jm__md b{font-family:__SF__;font-size:21px;line-height:1.2;color:#fff}
.ml-page .t4-jm__md small{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#f2b94b}
/* §13 A · time ruler */
.ml-page p.t4-fa__rule{position:relative;display:flex;justify-content:space-between;margin:0 0 -14px;padding:0 0 30px;font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#5d626b}
.ml-page .t4-fa ol{position:relative;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px}
.ml-page .t4-fa ol::before{content:"";position:absolute;left:0;right:0;top:21px;height:4px;border-radius:4px;background:repeating-linear-gradient(90deg,#093257 0 2px,transparent 2px 14px),#d6c9b4;opacity:.8}
.ml-page .t4-fa li{position:relative;display:flex;flex-direction:column;align-items:center}
.ml-page .t4-fa__mk{display:grid;place-items:center;width:46px;height:46px;border:4px solid #f9f5ee;border-radius:50%;background:var(--c);box-sizing:border-box}
.ml-page .t4-fa__c{display:flex;flex:1;flex-direction:column;gap:8px;width:100%;margin-top:12px;padding:16px 16px 18px;border-top:4px solid var(--c);box-sizing:border-box}
.ml-page p.t4-fa__du{margin:0;font-size:13px;font-weight:800;color:var(--c)}
.ml-page .t4-fa__c h3{margin:0;font-size:19px;line-height:1.2;color:#093257}
.ml-page p.t4-fa__bf{margin:0 0 auto;font-size:14px;line-height:1.5;color:#2e3647}
.ml-page p.t4-fa__dl{margin:0}
.ml-page p.t4-fa__kb,.ml-page p.t4-fb__kb,.ml-page p.t4-fc__kb{display:flex;align-items:flex-start;gap:8px;margin:0;font-size:13.5px;font-weight:600;line-height:1.45;color:#093257}
.ml-page .t4-fa .pt-chip,.ml-page .t4-fc .pt-chip{margin:2px 4px 2px 0;padding:3px 10px;font-size:12.5px}
/* §13 B · duration cards */
.ml-page .t4-fb{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.ml-page .t4-fb>li{display:flex;flex-direction:column;gap:10px;padding:0 0 0;overflow:hidden}
.ml-page .t4-fb__top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:20px 22px 16px;background:var(--tile)}
.ml-page p.t4-fb__du{margin:0;font-family:__SF__;font-size:26px;font-weight:700;line-height:1.1;color:var(--c)}
.ml-page p.t4-fb__du small{display:inline;margin-left:8px;font-family:Inter,system-ui,sans-serif;font-size:13px;font-weight:700;color:#5d626b}
.ml-page .t4-fb h3{margin:6px 22px 0;font-size:21px;line-height:1.2;color:#093257}
.ml-page p.t4-fb__bf{margin:0 22px;font-size:14.5px;line-height:1.5;color:#2e3647}
.ml-page .t4-fb__bf small{display:block;margin-bottom:2px;font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#5d626b}
.ml-page p.t4-fb__dl{margin:0 22px auto}
.ml-page p.t4-fb__kb{margin:6px 0 0;padding:14px 22px;border-top:1px solid #efe7da;background:#fcfaf6}
/* §13 C · time bars */
.ml-page .t4-fc{padding:8px 26px 10px}
.ml-page p.t4-fc__key{display:grid;grid-template-columns:270px minmax(0,1fr) 330px;gap:28px;margin:0;padding:12px 0;border-bottom:2px solid #efe7da;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#5d626b}
.ml-page .t4-fc li{display:grid;grid-template-columns:270px minmax(0,1fr) 330px;gap:28px;align-items:center;padding:16px 0}
.ml-page .t4-fc li+li{border-top:1px solid #efe7da}
.ml-page .t4-fc__n{display:flex;align-items:center;gap:12px}
.ml-page .t4-fc__n h3{margin:0;font-size:19px;line-height:1.2;color:#093257}
.ml-page .t4-fc__n small{display:block;margin-top:2px;font-size:13.5px;font-weight:700;color:var(--c)}
.ml-page .t4-fc__tr{display:block;height:14px;border-radius:14px;background:#f1ebe1;overflow:hidden}
.ml-page .t4-fc__tr i{display:block;height:100%;border-radius:14px;background:linear-gradient(90deg,color-mix(in srgb,var(--c) 55%,#fff),var(--c))}
.ml-page .t4-fc__tr--flex i{background:repeating-linear-gradient(135deg,var(--c) 0 10px,color-mix(in srgb,var(--c) 55%,#fff) 10px 20px)}
.ml-page .t4-fc__bar p{margin:8px 0 0;font-size:14px;line-height:1.45;color:#2e3647}
.ml-page .t4-fc__r{display:flex;flex-direction:column;align-items:flex-end;gap:8px;text-align:right}
.ml-page .t4-fc__r .pt-chip{margin:2px 0 2px 4px}
.ml-page p.t4-fc__dl{margin:0}
.ml-page p.t4-fc__kb{justify-content:flex-end}
/* §21 CTA · the four points across the content width, equal columns (user); a navy glass strip where it crosses the photo */
.ml-page .pt-cta__in>.gr-cpts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;max-width:none;margin:30px 0 0;padding:16px 0;border:1px solid rgba(255,255,255,.16);border-radius:14px;background:rgba(0,26,51,.78);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.ml-page .pt-cta__in>.gr-cpts li,.ml-page .pt-cta__in>.gr-cpts li:first-child{justify-content:center;padding:6px 16px;border-left:1px solid rgba(255,255,255,.18);text-align:left}
.ml-page .pt-cta__in>.gr-cpts li:first-child{border-left:0}
/* ---------------- Tweaks 4 · narrower widths */
@container klw (max-width:1150px){.ml-page .t4-fa ol{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:22px}.ml-page .t4-fa ol::before,.ml-page p.t4-fa__rule{display:none}
 .ml-page .t4-jm{grid-template-columns:minmax(0,1fr);row-gap:14px;max-width:640px;margin:0 auto}.ml-page .t4-jm__md{grid-column:1/-1;grid-row:1;justify-self:center}.ml-page .t4-jm__s li::after{display:none}.ml-page .t4-jm__s--l li{flex-direction:row;text-align:left}
 .ml-page .t4-px__r{grid-template-columns:240px minmax(0,1fr);row-gap:14px}.ml-page .t4-px__go{grid-column:2;justify-self:end}
 .ml-page .t4-fc li,.ml-page p.t4-fc__key{grid-template-columns:230px minmax(0,1fr) 280px;gap:20px}}
@container klw (max-width:1000px){.ml-page .t4-wd,.ml-page .t4-wx,.ml-page .t4-jl{grid-template-columns:minmax(0,1fr)}.ml-page .t4-wx__tabs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .t4-wb__top{grid-template-columns:minmax(0,1fr)}.ml-page .t4-wb__caps,.ml-page .t4-wb__fxs{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .t4-ws__caps{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:24px}.ml-page .t4-ws__caps li:nth-child(3){padding-left:0;border-left:0}.ml-page .t4-ws__fx{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .t4-wt__cols{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:22px}.ml-page .t4-cb{grid-template-columns:minmax(0,1fr)}
 .ml-page .t4-mf,.ml-page .t4-msp ol{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:30px}.ml-page .t4-fb{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ml-page .t4-fc li,.ml-page p.t4-fc__key{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.ml-page p.t4-fc__key span:nth-child(3){display:none}.ml-page .t4-fc__r{grid-column:1/-1;flex-direction:row;flex-wrap:wrap;justify-content:space-between;align-items:center;text-align:left}
 .ml-page .t4-pr{grid-template-columns:minmax(0,1fr);grid-template-rows:none;row-gap:20px}.ml-page .t4-pr__seg{grid-row:auto;grid-template-rows:none;padding:0}.ml-page .t4-pr__road{margin:18px 0 0!important}.ml-page .t4-pr__seg .t4-pr__road::before,.ml-page .t4-pr__seg:first-child .t4-pr__road::before,.ml-page .t4-pr__seg:last-child .t4-pr__road::before{left:16%;right:16%;border-radius:10px}
 .ml-page .t4-msp__mk{margin-top:0}.ml-page p.t4-msp__axis{display:none}}
@container klw (max-width:900px){.ml-page .t4-cs__r{grid-template-columns:minmax(0,1fr)}.ml-page .t4-cs__a{border-right:0;border-bottom:4px solid var(--c)}.ml-page .t4-cs__nav{display:none}
 .ml-page .t4-mh__bar,.ml-page .t4-mh__grid{grid-template-columns:minmax(0,1fr) 110px minmax(0,1fr)}.ml-page .t4-pt>li{grid-template-columns:minmax(0,1fr)}.ml-page .t4-pt__stub{flex-direction:row;flex-wrap:wrap;align-items:center;border-left:0;border-top:2px dashed #d6c9b4;border-radius:0 0 18px 18px}.ml-page .t4-pt__stub::before,.ml-page .t4-pt__stub::after{display:none}.ml-page .t4-pt__main{border-radius:18px 18px 0 0}.ml-page .t4-pt__btn{margin:0 0 0 auto}
 .ml-page .t4-wt__ped,.ml-page p.t4-wt__arch,.ml-page .t4-wt__base{margin-left:0;margin-right:0}.ml-page .t4-wt__step,.ml-page .t4-wt__step--2{margin:0 -6px}.ml-page .t4-wt__why,.ml-page .t4-ws__two{grid-template-columns:minmax(0,1fr);gap:18px}.ml-page .t4-ws__two>div+div{padding-left:0;border-left:0}}
@container klw (max-width:767px){.ml-page .t4-px__r{grid-template-columns:minmax(0,1fr)}.ml-page .t4-px__go{grid-column:1;justify-self:start}
 .ml-page .t4-wd__fx{grid-template-columns:minmax(0,1fr)}.ml-page .t4-wd__fx>div:nth-last-child(2){border-bottom:1px dotted #cfc2ad}
 .ml-page .t4-cz__bar{grid-template-columns:minmax(0,1fr)}.ml-page .t4-pt__route{grid-template-columns:minmax(0,1fr)}.ml-page .t4-pt__route li+li::before{left:24px;top:-6px;transform:translate(-50%,-50%) rotate(135deg)}
 .ml-page .t4-mh__bar,.ml-page .t4-mh__grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:10px}.ml-page .t4-mh__vs,.ml-page .t4-mh__lab{display:none}.ml-page .s1{grid-column:2}.ml-page .t4-mh__x small{display:block;margin-bottom:4px;font-size:11px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#5d626b}.ml-page .t4-mh__x{padding:14px}.ml-page .t4-mh__x--h{flex-direction:column;align-items:flex-start}.ml-page .t4-mh__x--h b{font-size:18px}.ml-page .t4-mh__btn{width:100%;padding:0 10px;white-space:normal;text-align:center}
 .ml-page .t4-jc li,.ml-page .t4-jm__s li{white-space:normal}.ml-page .t4-jm{grid-template-columns:minmax(0,1fr)}.ml-page .t4-jm__md{grid-column:1}}
@container klw (max-width:640px){.ml-page .t4-fa ol,.ml-page .t4-fb{grid-template-columns:minmax(0,1fr)}.ml-page .t4-cb__i ul{columns:1}.ml-page .t4-fc li,.ml-page p.t4-fc__key{grid-template-columns:minmax(0,1fr)}.ml-page p.t4-fc__key{display:none}
 .ml-page .t4-wt__cols{grid-template-columns:minmax(0,1fr);padding:0}.ml-page .t4-wt__cap{margin:0}.ml-page .t4-wt__base,.ml-page .t4-ws__fx,.ml-page .t4-wx__caps,.ml-page .t4-wx__fx,.ml-page .t4-ws__caps{grid-template-columns:minmax(0,1fr)}.ml-page .t4-wt__base>div{border-left:0}.ml-page .t4-ws__caps li{padding-left:0;border-left:0}
 .ml-page .t4-wb__caps,.ml-page .t4-wb__fxs{grid-template-columns:minmax(0,1fr)}.ml-page .t4-wb__side{grid-template-rows:none}.ml-page .t4-mf,.ml-page .t4-msp ol{grid-template-columns:minmax(0,1fr)}.ml-page .t4-wx__tabs{grid-template-columns:minmax(0,1fr)}
 .ml-page .t4-jl li{white-space:normal}.ml-page .t4-jl{padding:22px 20px}.ml-page .t4-wd__entry,.ml-page .t4-wd__side,.ml-page .t4-wx__p,.ml-page .t4-cz{padding:20px 18px}.ml-page .t4-wd__fx{padding:6px 18px!important}.ml-page .t4-wd__fx>div{flex-direction:column;gap:2px}
 .ml-page .t4-pr__road{grid-template-columns:minmax(0,1fr);row-gap:14px}.ml-page .t4-pr__seg .t4-pr__road::before,.ml-page .t4-pr__seg:first-child .t4-pr__road::before,.ml-page .t4-pr__seg:last-child .t4-pr__road::before{left:21px;right:auto;top:6px;bottom:6px;width:8px;height:auto}.ml-page .t4-pr__c{flex-direction:row;text-align:left;gap:14px}
 .ml-page .t4-px__st{grid-template-columns:minmax(0,1fr);row-gap:12px}.ml-page .t4-px__st::before{left:11px;right:auto;top:6px;bottom:6px;width:8px;height:auto}.ml-page .t4-px__c{flex-direction:row;flex-wrap:wrap;align-items:center;text-align:left;gap:4px 12px;padding:0}.ml-page .t4-px__c small{margin:0}.ml-page .t4-px__c b{flex-basis:100%;padding-left:42px}
 .ml-page .pt-cta__in>.gr-cpts{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:10px}.ml-page .pt-cta__in>.gr-cpts li:nth-child(3){border-left:0}
 .ml-page .t4-fc__r{flex-direction:column;align-items:flex-start}.ml-page .t4-fc__r .pt-chip{margin:2px 4px 2px 0}.ml-page p.t4-fc__kb{justify-content:flex-start}}
.ml-page .t2-ab ul{grid-template-columns:minmax(0,1fr)}.ml-page .t2-ab ul li>span,.ml-page .t2-ab__h h3{min-width:0;overflow-wrap:anywhere}
@container klw (max-width:420px){.ml-page .t2-sb .pt-tag{white-space:normal}.ml-page .t4-mh__x--h b{font-size:16px;-webkit-hyphens:auto;hyphens:auto;overflow-wrap:anywhere}.ml-page .pt-cta__in>.gr-cpts{grid-template-columns:minmax(0,1fr)}.ml-page .pt-cta__in>.gr-cpts li{justify-content:flex-start;border-left:0!important}.ml-page .t4-mh__bar,.ml-page .t4-mh__grid{column-gap:6px}.ml-page .t4-mh__x{padding:12px 10px}}
""".replace("__SF__", SF).replace("__XAW__", XAW)

JS = r"""<script>
(function(){
if(window.mlT2)return;window.mlT2=1;
/* the tabs ([data-tabs]: §2 option D, Tweaks 4) */
document.querySelectorAll('.ml-page [data-tabs]').forEach(function(w){var tb=[].slice.call(w.querySelectorAll('[role=tab]')),ps=w.querySelectorAll('[role=tabpanel]');
 tb.forEach(function(b,i){b.addEventListener('click',function(){tb.forEach(function(o,j){o.setAttribute('aria-selected',j===i?'true':'false');ps[j].hidden=j!==i;});});});});
/* Tweaks 4 · §5 C: the course search; §5 B: the shelf arrows; §7 A: head to head; §7 C: flip cards */
document.querySelectorAll('.ml-page [data-search]').forEach(function(w){var q=w.querySelector('input'),its=[].slice.call(w.querySelectorAll('.t4-cz__g li')),gs=w.querySelectorAll('.t4-cz__grp'),n=w.querySelector('.t4-cz__n b'),no=w.querySelector('.t4-cz__none');
 q.addEventListener('input',function(){var v=q.value.trim().toLowerCase().replace(/[^a-z0-9 ]/g,''),k=0;its.forEach(function(li){var on=!v||li.getAttribute('data-q').indexOf(v)>-1;li.hidden=!on;if(on)k++;});
  gs.forEach(function(g){g.hidden=!g.querySelector('li:not([hidden])');});n.textContent=k;no.hidden=k>0;});});
document.querySelectorAll('.ml-page .t4-cs__r').forEach(function(r){var tr=r.querySelector('.t4-cs__track');r.querySelectorAll('.t4-cs__b').forEach(function(b){b.addEventListener('click',function(){tr.scrollBy({left:(+b.getAttribute('data-d'))*tr.clientWidth*.8,behavior:'smooth'});});});});
document.querySelectorAll('.ml-page [data-h2h]').forEach(function(w){w.querySelectorAll('select').forEach(function(sl){sl.addEventListener('change',function(){var s=sl.getAttribute('data-s');
 w.querySelectorAll('.t4-mh__g[data-s="'+s+'"]').forEach(function(g){g.hidden=g.getAttribute('data-i')!==sl.value;});});});});
document.querySelectorAll('.ml-page .t4-mf__it').forEach(function(it){var f=it.querySelector('.t4-mf__fr'),bk=it.querySelector('.t4-mf__bk');
 it.querySelectorAll('.t4-mf__flip').forEach(function(b){b.addEventListener('click',function(){var on=!it.classList.contains('is-flip');it.classList.toggle('is-flip',on);f.inert=on;bk.inert=!on;(on?bk:f).querySelector('a,button').focus({preventScroll:true});});});});
})();
(function(){
if(window.mlInit)return;window.mlInit=1;
var faqs=document.querySelectorAll('.ml-page details.klw-faq');
faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});});});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.ml-page a[href^="#ml-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;
 e.preventDefault();var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+10;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});});
/* the catalogue accordion: one area open at a time */
var its=[].slice.call(document.querySelectorAll('.ml-page .pt-acc__it'));
its.forEach(function(it){it.querySelector('.pt-acc__h').addEventListener('click',function(){var open=!it.classList.contains('is-open');
 its.forEach(function(o){var on=o===it&&open;o.classList.toggle('is-open',on);o.querySelector('.pt-acc__h').setAttribute('aria-expanded',on?'true':'false');o.querySelector('.pt-acc__p').hidden=!on;});});});
})();
(function(){
if(window.mlDialInit)return;window.mlDialInit=1;
function fit(){document.querySelectorAll('.ml-page .ml-form .iti').forEach(function(it){var dc=it.querySelector('.iti__selected-dial-code');if(!dc)return;var o=it.querySelector('input.ml-dial');if(!o){o=document.createElement('input');o.type='text';o.className='ml-dial';o.readOnly=true;o.tabIndex=-1;o.setAttribute('aria-hidden','true');it.appendChild(o);it.classList.add('ml-dialx');new MutationObserver(fit).observe(dc,{childList:true,characterData:true,subtree:true});}
o.value=dc.textContent.trim();var num=it.querySelector('input[type=tel],input.forminator-input:not(.ml-dial)'),cs=num?getComputedStyle(num):null;
if(cs){['fontFamily','fontSize','fontWeight','lineHeight','letterSpacing'].forEach(function(k){o.style[k]=cs[k];});}
o.style.setProperty('padding-left','0','important');o.style.setProperty('padding-right','0','important');
var ir=it.getBoundingClientRect(),r=dc.getBoundingClientRect();o.style.left=(r.left-ir.left)+'px';o.style.width=(r.width+4)+'px';});}
var n=0,iv=setInterval(function(){fit();if(document.querySelector('.ml-page .ml-form input.ml-dial')||++n>60)clearInterval(iv);},250);
window.addEventListener('load',fit);window.addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
})();
</script>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n')
# the smootherstep fade (U27): transparent at 0, solid at 55% of the photo's width
MASK = ("transparent 0,rgba(0,0,0,.004) 4.2%,rgba(0,0,0,.029) 8.5%,rgba(0,0,0,.084) 12.7%,rgba(0,0,0,.173) 16.9%,rgba(0,0,0,.291) 21.2%,"
        "rgba(0,0,0,.428) 25.4%,rgba(0,0,0,.572) 29.6%,rgba(0,0,0,.709) 33.8%,rgba(0,0,0,.827) 38.1%,rgba(0,0,0,.916) 42.3%,rgba(0,0,0,.972) 46.5%,"
        "rgba(0,0,0,.996) 50.8%,#000 55%")
ZONE = ["olive", "sky", "coral", "teal"]   # the map's pins, one per region of map-config.json (North · Attica · West · Crete)
MAPCSS = ks.map_css("ml", ZONE, land="#E7DFD2", edge="#B5A68E", text="#093257")
for k, v in {"olive": "#52671C", "sky": "#004A80", "coral": "#DB4F35", "teal": "#039298"}.items():
    MAPCSS = MAPCSS.replace(f"var(--{k})", v)
CSS = (REFCSS + to_greece(NG) + ca.css(".ml-page") + MAPCSS + GR + T2 + T3).replace("__MASK__", MASK) \
    .replace("__KEY_NAVY__", key_url("#093257")).replace("__KEY_CORAL__", key_url("#F2B94B")).replace("__KEY_WHITE__", key_url("#FFFFFF"))
assert "__" not in re.sub(r"__[a-z]", "", CSS) or "__KEY" not in CSS and "__MASK__" not in CSS, "a placeholder left in the CSS"
assert "#colophon{display:none" not in CSS, "the site's own footer stays (Q8)"

# ---------------------------------------------------------------- write: three widget parts joined by the markers (kti.elCreate / kti.elPut)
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
OTHERS = [d.replace("-", " ") for d in os.listdir(os.path.join(ROOT, "countries")) if d != COUNTRY]
assert not [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", page, re.I)], [o for o in OTHERS if re.search(r"\b" + re.escape(o) + r"\b", page, re.I)]
ids = re.findall(r'\sid="([^"]+)"', body)
assert len(ids) == len(set(ids)), "duplicate ids"
for h in re.findall(r'href="(#[^"]+)"', body):
    assert h[1:] in ids, h
assert "[forminator_form" not in part1 + part3 and part2.count(f'[forminator_form id="{FORM_ID}"]') == 1
assert "hand" not in re.findall(r'class="[^"]*"', body).__str__(), "no handwritten lines"
assert "contact@knowlesti.sg" in body and not re.search(r"[\w.]+@(?!knowlesti\.sg)[\w-]+\.\w+", body), "only contact@knowlesti.sg"
open(OUT, "w", encoding="utf-8").write(page)
print(f"{OUT}: {len(page.encode())} bytes · {len(H1) + len(H2)} sections ({', '.join(map(_id, H1 + H2))})")
