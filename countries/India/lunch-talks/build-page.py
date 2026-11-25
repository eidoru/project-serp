#!/usr/bin/env python3
"""Generates countries/India/lunch-talks/page-copy.html (the exact block pasted into the Avada Code Block).
Usage: python3 -I countries/India/lunch-talks/build-page.py [out.html]
Look: DESIGN.md (warm cream, serif headings, rust connector line with dots, curve-cut photos, line-art monuments).
Words: section-map.md (approved 2026-11-25). Container queries: the site has a left side header. Every selector below is
prefixed with `.lt-page` by scope(), so the theme's list, heading and blockquote rules never win."""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "page-copy.html")
YEAR = "2026&ndash;2027"   # shared/rules/footer.md (user, 2026-11-24)
S = kb.site(HERE)
D = kb.design(HERE)
SITE, HUB, COURSES, CONTACT = S.url_site, S.url("lunch talks hub"), S.url("corporate training courses hub"), S.url("contact ·")
CUSTOM = None              # no Customized page on this site yet (decision 10): section 8 goes to #lt-contact, no footer link
UP = SITE + "/wp-content/uploads/"
FORM_ID = S.number("lunch talk form id")
ROT = D["ROT"]
ext = kb.ext
A = "&amp;"

# ---------------------------------------------------------------- icons (24x24 line icons)
P = {
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M18 14.4c2.2.6 3.5 2.6 3.5 5.6"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
 "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
 "gear": '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M18.5 5.5l-2.1 2.1M7.6 16.4l-2.1 2.1"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "head": '<path d="M6 21v-3.5A7.5 7.5 0 1 1 18.5 12l1.5 3h-2v3a2 2 0 0 1-2 2h-2v1"/><path d="M9 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .7-1 1.5M11.5 16v.1"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "chat": '<path d="M12 4c5 0 9 3.3 9 7.5S17 19 12 19c-1.1 0-2.2-.2-3.2-.5L4 20.5l1.3-3.8C3.8 15.4 3 13.5 3 11.5 3 7.3 7 4 12 4z"/><path d="M8.5 11.5h.1M12 11.5h.1M15.5 11.5h.1"/>',
 "handshake": '<path d="M2 11l4-5 4 2"/><path d="M22 11l-4-5-6 2-3.5 3.5a1.5 1.5 0 0 0 2.1 2.1L13 11.5l5.5 5.5"/><path d="M6 6l-4 5 6.5 6.5a1.5 1.5 0 0 0 2.1-2.1"/><path d="M10.6 15.4l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1M14.1 14.7l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "leaf": '<path d="M4 20c1-9 6-15 16-16 0 10-5 15-12 14"/><path d="M4 20c3-5 6-8 10-10"/>',
 "warn": '<path d="M12 4l9 16H3z"/><path d="M12 10v4.5M12 17.3v.1"/>',
 "repeat": '<path d="M4 11a8 8 0 0 1 14-4.5L20.5 9M20.5 4v5h-5M20 13a8 8 0 0 1-14 4.5L3.5 15M3.5 20v-5h5"/>',
 "call": '<path d="M6 3.5h3.5l1.5 4.5-2.2 1.6a12 12 0 0 0 5.6 5.6l1.6-2.2 4.5 1.5V18a2.5 2.5 0 0 1-2.7 2.5A16 16 0 0 1 3.5 6.2 2.5 2.5 0 0 1 6 3.5z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "network": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M12 7.5v4M12 11.5l-5.2 4.6M12 11.5l5.2 4.6"/>',
 "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 "star": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.9l-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/>',
 "cup": '<path d="M4 9h13v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 10.5h1.5a2.5 2.5 0 0 1 0 5H16.5M8 3v3M12 3v3"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "building": '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
 "sliders": '<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M7.5 14h2M11 14h2M14.5 14h2M7.5 17.5h2M11 17.5h2"/>',
 "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "bolt": '<path d="M13 2.5L4.5 13.5H11l-1 8 8.5-11H12z"/>',
 "form": '<rect x="5" y="3.5" width="14" height="17.5" rx="2"/><path d="M9 8.5h6M9 12.5h6M9 16.5h3"/>',
 "screen": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/><circle cx="12" cy="8.5" r="1.8"/><path d="M8.5 13.5c.6-1.7 1.9-2.5 3.5-2.5s2.9.8 3.5 2.5"/>',
 "tag": '<path d="M3.500 11.500V4.500a1 1 0 0 1 1-1h7l9 9a1.600 1.600 0 0 1 0 2.300l-5.700 5.700a1.600 1.600 0 0 1-2.300 0z"/><circle cx="8" cy="8" r="1.600"/>',
 "chart": '<path d="M4 20.500V15M9.500 20.500V11.500M15 20.500V8M20.500 20.500V4"/><path d="M3.500 10L9 6l4 1.500L18.500 2.500" opacity=".85"/>',
 "ear": '<path d="M7 9.500a5.500 5.500 0 1 1 11 0c0 3.500-3 4.500-3.500 7.500-.4 2.400-1.700 3.800-3.500 3.800a3.300 3.300 0 0 1-3.200-2.500"/><path d="M9.800 10a2.700 2.700 0 1 1 5.200 1c-.5 1.300-2.300 1.600-2.300 3.300"/>',
 "door": '<path d="M14 4H6.500A1.500 1.500 0 0 0 5 5.500v13A1.500 1.500 0 0 0 6.500 20H14"/><path d="M10 12h10.500M17 8.300l3.500 3.700-3.500 3.700"/>',
 "idcard": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.700" cy="10.700" r="2"/><path d="M5.700 16c.4-1.700 1.600-2.500 3-2.500s2.600.8 3 2.500M14.500 10h3.500M14.500 13.500h3.500"/>',
 "cap": '<path d="M2 9.500L12 5l10 4.500L12 14z"/><path d="M6.500 11.700V16c1.600 1.500 3.500 2.200 5.500 2.200s3.900-.7 5.500-2.200v-4.300M22 9.500v5"/>',
 "heart": '<path d="M12 20.500S3.500 15.500 3.500 9.300A4.700 4.700 0 0 1 12 6.600a4.700 4.700 0 0 1 8.500 2.700c0 6.200-8.500 11.200-8.500 11.200z"/>',
 "pencil": '<path d="M4 20l1-4.500L16.500 4a2.100 2.100 0 0 1 3 0l.5.5a2.100 2.100 0 0 1 0 3L8.500 19z"/><path d="M14.500 6l3.500 3.500"/>',
}
FILLED = {
 "linkedin": '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
 "facebook": '<path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.6v3.6h2.7V21h3.7v-8.9h2.8l.4-3.6H14z"/>',
}
I = kb.icons(P, FILLED)

# ---------------------------------------------------------------- line-art monuments (drawn here, generic, no image files)
def _crenel(x, y, w, n):
    s = w / (2 * n)
    return f"M{x} {y}v-6" + "".join(f"h{s:g}v6h{s:g}v-6" for _ in range(n)) + "v6"
ART = {   # name: (width, path) on a 130-high box, baseline 128
 "gateway": (220, "M14 128V66h34V52h124v14h34v62zM10 66h38M172 66h38M44 52h132M14 76h34M172 76h34M48 72h124"
   + "".join(f"M{x} 52V31h11v21M{x - 2} 31q7.500-15 15 0zM{x + 5.5} 23v-6" for x in (49, 84, 125, 160))
   + "M91 128V94c0-14 8-22 19-27 11 5 19 13 19 27v34M56 128V99c0-7 5-11 10-14 5 3 10 7 10 14v29M144 128V99c0-7 5-11 10-14 5 3 10 7 10 14v29"
   + "M22 128v-25c0-5 4-8 8-10 4 2 8 5 8 10v25M182 128v-25c0-5 4-8 8-10 4 2 8 5 8 10v25M2 128h216"),
 "gate": (160, "M26 128V40h108v88zM20 40h120v-6H20zM34 34v-9h92v9zM44 25v-7h72v7zM58 18q22-15 44 0zM56 128V80c0-18 11-27 24-27s24 9 24 27v48M62 128V82c0-15 8-22 18-22s18 7 18 22v46M26 60h31M103 60h31M34 70h14v12H34zM112 70h14v12h-14zM12 128V86h14M148 128V86h-14M4 128h152"),
 "taj": (240, "M18 128V44h8v84zM15 70h14M15 98h14M17 44q5-13 10 0zM22 35v-7M214 128V44h8v84zM211 70h14M211 98h14M213 44q5-13 10 0zM218 35v-7M40 128v-10h160v10M62 118V68h116v50M98 118V78h44v40M106 118V98q14-23 28 0v20"
   "M72 96V86q7-11 14 0v10zM154 96V86q7-11 14 0v10zM72 118v-11q7-10 14 0v11M154 118v-11q7-10 14 0v11M100 68c-14-18-4-37 20-51 24 14 34 33 20 51zM120 17V5M66 68q12-22 24 0zM150 68q12-22 24 0zM78 57v-7M162 57v-7M4 128h232"),
 "fort": (240, "M10 128V78h220v50M40 128V54h26v74M174 128V54h26v74M38 54q15-23 30 0zM172 54q15-23 30 0zM53 42v-8M187 42v-8M96 128V48h48v80M107 128V88q13-21 26 0v40M94 48q8-15 16 0zM110 48q10-22 20 0zM130 48q8-15 16 0zM120 36v-8M14 78V62h12v16M12 62q8-13 16 0zM214 78V62h12v16M212 62q8-13 16 0z"
   "M74 96q7-10 14 0v12H74zM152 96q7-10 14 0v12h-14zM46 70q7-10 14 0v10H46zM180 70q7-10 14 0v10h-14zM2 128h236" + _crenel(66, 78, 30, 3) + _crenel(144, 78, 30, 3)),
 "tower": (60, "M18 128l4-84h16l4 84M16 44h28v-6H16zM22 38V14h16v24M20 14q10-16 20 0zM30 6V1M20.500 72h19M19.500 100h21M4 128h52"),
 "gopuram": (96, "M6 128L26 46h44l20 82M22 62h52M18 78h60M14 94h68M10 110h76M28 46q20-20 40 0M48 36v-8M40 128v-18h16v18M36 78V66h24v12M2 128h92"),
}
def skyline():
    """One repeat of the faint skyline as an SVG data URI (used in <style> only)."""
    x, g = 20, []
    for name, gap in (("tower", 30), ("gate", 70), ("taj", 60), ("gopuram", 50), ("gateway", 60), ("tower", 40), ("fort", 60)):
        w, d = ART[name]
        g.append(f"%3Cpath transform='translate({x} 0)' d='{d}'/%3E"); x += w + gap
    return (f"url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {x} 130' width='{x}' height='130' "
            f"fill='%23FBE8D6' fill-opacity='.55' stroke='%23E5B68E' stroke-width='1.2' stroke-linejoin='round'%3E"
            f"%3Cpath d='M0 128h{x}' /%3E{''.join(g)}%3C/svg%3E\")")
PALM = ('<path d="M0 0C-3 -20 3 -38 1 -56" fill="none" stroke="#A87A4E" stroke-width="3.2" stroke-linecap="round"/><g fill="none" stroke="#5F9C7E" stroke-width="3.4" stroke-linecap="round">'
        '<path d="M1 -56q-11 -13 -25 -2M1 -56q-16 -2 -22 14M1 -56q-5 -16 -18 -19M1 -56q11 -13 25 -2M1 -56q16 -2 22 14M1 -56q5 -16 18 -19M1 -56q0 8 -5 17M1 -56q2 9 7 16"/></g>')
def motif(name):
    """One faint monument as an SVG data URI (the hero's, beside the label)."""
    w, d = ART[name]
    return (f"url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} 130' width='{w}' height='130' fill='%23FBE8D6' fill-opacity='.55' "
            f"stroke='%23E5B68E' stroke-width='1.3' stroke-linejoin='round'%3E%3Cpath d='{d}'/%3E%3C/svg%3E\")")
SCENES = {   # backdrop images (user, 2026-11-25): slot -> final (file, media id, width, height), None = drawn stand-in: the Media Library has no India illustration
 "IMG-02": None, "IMG-03": None, "IMG-06": None, "IMG-07": None, "IMG-09": None,
}
def scene(slot, name, far=("tower", "gopuram")):
    """A watercolour scene behind a section's heading, bleeding to the right edge, its base tucked behind the cards (the mock-up's backdrops)."""
    if SCENES[slot]:
        src, mid, w, h = SCENES[slot]
        inner = (f'<picture><source media="(max-width:767px)" srcset="{kb.GIF}"><img src="{UP}{src}" alt="" data-media="{mid}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture>')
        tag = ""
    else:
        w, d = ART[name]; k = min(1.38, 256 / w); x = 252 - w * k / 2
        fw, fd = ART[far[0]]; gw, gd = ART[far[1]]
        inner = (f'<svg viewBox="0 0 420 230" preserveAspectRatio="xMaxYMax meet"><g fill="#FBE3CC" stroke="#DCA77B" stroke-width="1.2" stroke-linejoin="round" opacity=".6">'
                 f'<path transform="translate({x - fw * .72:.0f} 110) scale(.75)" d="{fd}"/><path transform="translate({x + w * k - 18:.0f} 96) scale(.85)" d="{gd}"/></g>'
                 f'<path transform="translate({x:.0f} {206 - 128 * k:.0f}) scale({k:.3f})" d="{d}" fill="#F5D2AE" stroke="#A9673C" stroke-width="1.15" stroke-linejoin="round"/>'
                 f'<path d="M60 230V210q40 -7 90 -4t120 -1 90 2 60 -3V230z" fill="#BFDDE0" opacity=".8"/><path d="M110 214h60M200 219h80M300 213h70M150 224h50" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>'
                 f'<g transform="translate({x - 20:.0f} 208) scale(1.05)">{PALM}</g><g transform="translate({x + w * k + 16:.0f} 208) scale(1.25)">{PALM}</g><g transform="translate({x + w * k + 48:.0f} 210) scale(.8)">{PALM}</g></svg>')
        tag = ' data-standin="drawn"'
    return f'<div class="lt-scene lt-lowhide" aria-hidden="true"><figure class="lt-scene__img{"" if SCENES[slot] else " lt-scene__img--svg"}" data-img="{slot}"{tag}>{inner}</figure></div>'
def curve(i=0):
    """The connector line with coloured dots, beside a heading that has no drawing."""
    ds = ["M4 74C44 92 62 24 110 46S176 70 216 14", "M4 24C40 4 66 78 112 58S170 4 216 40"][i % 2]
    pts = [[(4, 74, "a"), (87, 41, "t"), (150, 54, "k"), (216, 14, "c0")], [(4, 24, "t"), (84, 56, "k"), (150, 35, "a"), (216, 40, "p")]][i % 2]
    return (f'<svg class="lt-curve" viewBox="0 0 224 92" aria-hidden="true"><path d="{ds}"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="6.500" style="fill:var(--{c})"/>' for x, y, c in pts) + "</svg>")

# curve-cut photo shapes (objectBoundingBox units): (closed clip path, the open edge drawn as a thin line, dots on the edge: x%, y%, colour)
CUT = {
 "hero": ("M.02 0C.1 .12 .085 .28 .085 .42C.085 .66 .11 .8 .17 .87C.28 .9 .36 1 .52 1C.7 1 .62 .66 1 .62L1 0Z",
          "M.02 0C.1 .12 .085 .28 .085 .42C.085 .66 .11 .8 .17 .87C.28 .9 .36 1 .52 1C.7 1 .62 .66 1 .62", [(8.5, 42, "k"), (17, 87, "t"), (65.7, 87.8, "a"), (91, 63.5, "c0")]),
 "cta": ("M.1 0C.2 .2 .02 .4 .04 .62C.06 .84 .18 .9 .22 1L1 1L1 0Z", "M.1 0C.2 .2 .02 .4 .04 .62C.06 .84 .18 .9 .22 1", [(12.5, 14, "t"), (4, 62, "k"), (14, 88, "a")]),
}
DEFS = ('<svg class="lt-defs" width="0" height="0" aria-hidden="true"><defs>' + "".join(
    f'<clipPath id="lt-cp-{k}" clipPathUnits="objectBoundingBox"><path d="{v[0]}"/></clipPath>' for k, v in CUT.items()) + '</defs></svg>')
def edge(k):
    return (f'<svg class="lt-edge" viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true"><path d="{CUT[k][1]}" vector-effect="non-scaling-stroke"/></svg>'
            + "".join(f'<i class="lt-dot" style="left:{x}%;top:{y}%;background:var(--{c})"></i>' for x, y, c in CUT[k][2]))

def hand(*lines, cls=""):
    return f'<p class="lt-hand {cls}" aria-hidden="true">' + "<br>".join(lines) + "</p>"

def head(label, h2, intro=None, extra=""):
    s = f'<p class="lt-eyebrow"><i class="lt-lead"></i>{label}</p><h2 class="lt-h2">{h2}</h2>'
    if intro: s += f'<p class="lt-intro">{intro}</p>'
    return f'<div class="lt-head{" lt-head--sc" if "lt-scene" in extra else ""}"><div>{s}</div>{extra}</div>'

PHOTOS = {  # stand-ins (Media Library, DOMAIN.md); the three 300x200 ones look soft until the final photos arrive (Stage 6)
 "IMG-01": ("2024/06/Leadership-Training-Courses-in-India.png", 81946, 2000, 1167, ""),
 "IMG-04": ("2025/04/Live-Talks-300x200-1.jpeg", 82302, 300, 200, ""),
 "IMG-05": ("2025/04/Live-Talk-4-300x200-1.jpeg", 82305, 300, 200, ""),
 "IMG-08": ("2025/04/Live-Talk-2-300x200-1.jpeg", 82304, 300, 200, ""),
}
def photo(slot, cut, pos="center", hero=False):
    src, mid, w, h, alt = PHOTOS[slot]
    tag = f'alt="{alt}" data-media="{mid}"' if alt else f'alt="" data-standin="{mid}"'
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<div class="lt-ph lt-ph--{cut} lt-lowhide"><figure class="lt-img" data-img="{slot}"><picture>'
            f'<source media="(max-width:767px)" srcset="{kb.GIF}"><img src="{UP}{src}" {tag} width="{w}" height="{h}" {load} '
            f'decoding="async" style="object-position:{pos}"></picture></figure>{edge(cut) if cut in CUT else ""}</div>')

def ic(name, cls=""):
    return f'<span class="lt-ic {cls}">{I(name)}</span>'

def band(icon, c, title, text, btn, href, external=False):
    t = ' target="_blank" rel="noopener"' if external else ""
    return (f'<div class="lt-band lt-hover c-{c}">{ic(icon, "lt-ic--lg")}<div class="lt-band__txt"><h3>{title}</h3><p>{text}</p></div>'
            f'<a class="lt-btn lt-btn--solid" href="{href}"{t}>{btn} {I("arrow")}</a></div>')

BTNS = (f'<div class="lt-btns"><a class="lt-btn lt-btn--solid" href="#lt-contact">Request This Lunch Talk {I("arrow")}</a>'
        f'{ext(HUB, "Browse Lunch Talk Topics " + I("arrow"), "lt-btn lt-btn--outline")}</div>')

# ---------------------------------------------------------------- CSS
RAW = r"""
html:has(.lt-page){scroll-behavior:smooth}
body:has(.lt-page) .fusion-footer,body:has(.lt-page) .avada-page-titlebar-wrapper,body:has(.lt-page) .fusion-page-title-bar,body:has(.lt-page) #sidebar{display:none!important}
body:has(.lt-page) #main{padding:0!important}
body:has(.lt-page) #content{width:100%!important;max-width:none!important;float:none!important;margin:0!important}
body:has(.lt-page) #main>.fusion-row,.fusion-fullwidth:has(.lt-page),.fusion-fullwidth:has(.lt-page) .fusion-builder-row{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
.fusion-fullwidth:has(.lt-page){padding-top:0!important;padding-bottom:0!important}
.fusion-layout-column:has(.lt-page),.fusion-layout-column:has(.lt-page)>.fusion-column-wrapper{margin:0!important;padding:0!important;width:100%!important}
.lt-page{@@VARS@@--pad:48px;--lab:#B84512;--line:#F0DCC6;--gl:#EFC9A6;--hf:'Newsreader',Georgia,'Times New Roman',serif;--bf:'Hind',system-ui,-apple-system,'Segoe UI',Arial,sans-serif;container:lt / inline-size;position:relative;font-family:var(--bf);color:var(--ink);font-size:16.5px;line-height:1.55;overflow-x:clip;-webkit-font-smoothing:antialiased;background:var(--cr)}
.lt-page *,.lt-page *::before,.lt-page *::after{box-sizing:border-box}
.lt-page h1,.lt-page h2,.lt-page h3,.lt-page h4{font-family:var(--hf)!important;color:var(--n);margin:0;padding:0;letter-spacing:-.02em;line-height:1.2;text-transform:none;font-weight:700}
.lt-page p{margin:0 0 12px}
.lt-page p:last-child{margin-bottom:0}
.lt-page ul,.lt-page ol{margin:0;padding:0;list-style:none}
.lt-page li{margin:0}
.lt-page a{text-decoration:none;transition:color .2s,background .2s,border-color .2s}
.lt-page svg{display:block}
.lt-page img{max-width:100%;border:0}
.lt-page figure{margin:0}
.lt-page .c-k{--c:var(--k);--d:#C0491A;--tt:#FBE4D6}.lt-page .c-t{--c:var(--t);--d:#046C74;--tt:#E0EFE9}.lt-page .c-c{--c:var(--c0);--d:#CB3640;--tt:#FDE1DC}.lt-page .c-a{--c:var(--a);--d:#A06706;--tt:#FDEDC8}.lt-page .c-p{--c:var(--p);--d:#5C3CA4;--tt:#E8E3F5}.lt-page .c-b{--c:#2E86C1;--d:#1F6FA6;--tt:#DDEEF8}
"""
CSS = r"""
.lt-defs{position:absolute}
.lt-wrap{--gp:74px;--gut:calc(max(0px,(100cqi - 1144px - 2*var(--gp))/2) + var(--gp));max-width:calc(1144px + 2*var(--gp));margin:0 auto;padding:0 var(--gp);position:relative;z-index:1}
.lt-section{padding:var(--pad) 0;position:relative;scroll-margin-top:80px;border-top:1px solid var(--gl)}
.lt-hero{border-top:0}
.lt-s1{background:var(--cr)}
.lt-s2{background:linear-gradient(180deg,#FBF0E1 0%,#FCF7EE 100%)}
.lt-sky{padding-bottom:calc(var(--pad) + 62px)}
.lt-sky::before{content:"";position:absolute;left:0;right:0;bottom:0;height:92px;background:@@SKY@@ repeat-x left bottom/auto 92px;pointer-events:none}
/* header: connector line + dot, small label, serif heading */
.lt-head{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:28px;align-items:end;margin:0 0 26px;position:relative}
.lt-eyebrow{font-size:13px!important;font-weight:600;letter-spacing:.15em;text-transform:uppercase;color:var(--lab)!important;margin:0 0 8px!important;line-height:1.4!important;position:relative}
.lt-lead{position:absolute;right:100%;top:1px;margin-right:14px;width:58px;height:16px}
.lt-lead::before{content:"";position:absolute;right:6px;top:7px;width:var(--gut);height:2px;background:linear-gradient(90deg,var(--t),var(--k) 70%)}
.lt-lead::after{content:"";position:absolute;right:0;top:1px;width:14px;height:14px;border-radius:50%;background:var(--pe);border:2px solid #fff;box-shadow:0 0 0 1.5px var(--k)}
.lt-lead{background:radial-gradient(circle at 9px 8px,var(--k) 0 6px,transparent 6.5px)}
.lt-h2{font-size:clamp(29px,3.9cqi,45px)!important;font-weight:700!important;letter-spacing:-.028em!important;line-height:1.1!important;margin:0 0 8px!important;text-wrap:balance}
.lt-intro{font-size:17.5px;max-width:760px;line-height:1.5;text-wrap:pretty}
.lt-card p,.lt-hero__desc,.lt-band p{text-wrap:pretty}
.lt-hand{font-family:'Caveat','Segoe Script',cursive!important;font-weight:600;font-size:27px!important;line-height:1.05!important;color:#1C2E52;transform:rotate(-6deg);margin:0 14px 4px 0!important;white-space:nowrap;position:relative}
.lt-hand::after{content:"";display:block;width:46px;height:0;margin:7px 0 0 4px;border-top:2.5px solid var(--k);border-radius:2px;transform:rotate(-4deg)}
.lt-head--sc{--sw:clamp(320px,36cqi,620px);grid-template-columns:minmax(0,1fr) max(0px,calc(var(--sw) - var(--gut) - 78px))}
.lt-scene{position:absolute;z-index:-1;right:calc(-1*var(--gut));width:var(--sw);top:calc(-1*var(--pad));bottom:-46px;pointer-events:none}
.lt-scene__img{position:absolute;inset:0;-webkit-mask-image:linear-gradient(90deg,transparent 6%,#000 42%),linear-gradient(0deg,transparent 4px,#000 48px);mask-image:linear-gradient(90deg,transparent 6%,#000 42%),linear-gradient(0deg,transparent 4px,#000 48px);-webkit-mask-composite:source-in;mask-composite:intersect}
.lt-scene__img img{width:100%;height:100%;object-fit:cover;object-position:100% 100%;display:block}
.lt-scene__img--svg svg{position:absolute;right:0;bottom:0;width:100%;height:auto;aspect-ratio:420/230;max-height:100%;background:radial-gradient(closest-side at 66% 36%,rgba(170,210,224,.6),transparent),radial-gradient(closest-side at 46% 70%,rgba(252,216,184,.85),transparent),radial-gradient(closest-side at 88% 64%,rgba(252,216,184,.55),transparent)}
.lt-curve{width:224px;height:92px;overflow:visible}
.lt-curve path{fill:none;stroke:var(--k);stroke-width:1.8}
.lt-curve circle{stroke:#fff;stroke-width:2}
/* icons */
.lt-ic{width:52px;height:52px;border-radius:50%;background:var(--c,var(--k));color:#fff;display:inline-flex;align-items:center;justify-content:center;flex:none}
.lt-ic svg{width:27px;height:27px}
.lt-ic--sm{width:44px;height:44px}
.lt-ic--sm svg{width:23px;height:23px}
.lt-ic--lg{width:62px;height:62px}
.lt-ic--lg svg{width:31px;height:31px}
/* buttons */
.lt-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:2px 20px 0;border-radius:12px;font-family:var(--bf);font-weight:600;font-size:16px;line-height:1.2;border:1.5px solid var(--k);white-space:nowrap}
.lt-btn svg{width:18px;height:18px;transition:transform .2s;flex:none}
.lt-btn:hover svg{transform:translateX(3px)}
.lt-btn--solid{background:linear-gradient(180deg,#CE5620,#BF4714);color:#fff;box-shadow:0 12px 22px -14px rgba(184,69,18,.95)}
.lt-btn--solid:hover{background:#A63C0E;border-color:#A63C0E;color:#fff}
.lt-btn--outline{background:#fff;color:var(--n);border-color:var(--n)}
.lt-btn--outline:hover{background:var(--n);color:#fff}
.lt-btns{display:flex;flex-wrap:nowrap;gap:14px}
/* cards */
.lt-card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px;position:relative;box-shadow:0 10px 26px -18px rgba(90,48,16,.45)}
.lt-tint{background:var(--tt);border-color:color-mix(in srgb,var(--c) 26%,#fff)}
.lt-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.lt-hover:hover{transform:translateY(-3px);box-shadow:0 18px 30px -14px color-mix(in srgb,var(--c,var(--k)) 62%,transparent)}
.lt-grid{display:grid;gap:16px}
.lt-g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.lt-g5{grid-template-columns:repeat(5,minmax(0,1fr))}
.lt-card h3{font-size:20px;margin:0 0 6px;text-wrap:balance;line-height:1.15}
.lt-card p{font-size:15.5px;line-height:1.45}
.lt-band{display:flex;align-items:center;gap:20px;background:#fff;border:1px solid var(--gl);border-radius:16px;padding:18px 22px;margin-top:22px;box-shadow:0 12px 26px -20px rgba(90,48,16,.6)}
.lt-band h3{font-size:22px;margin:0 0 2px}
.lt-band p{font-size:15.5px;margin:0}
.lt-band__txt{flex:1 1 auto;min-width:0;padding-right:20px;border-right:1.5px solid var(--gl)}
.lt-band .lt-btn{flex:none}
.lt-num{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:50%;background:var(--d);color:#fff;font-family:var(--bf);font-weight:600;font-size:17px;line-height:1;padding-top:2px;flex:none}
/* curve-cut photos */
.lt-ph{position:absolute;z-index:0}
.lt-img{position:absolute;inset:0;background:linear-gradient(135deg,#F6E2CC,#FBF0E3)}
.lt-img picture{display:block;width:100%;height:100%}
.lt-img img{display:block;width:100%;height:100%;object-fit:cover}
.lt-ph--hero .lt-img{clip-path:url(#lt-cp-hero)}.lt-ph--cta .lt-img{clip-path:url(#lt-cp-cta)}
.lt-edge{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none;transform:translate(-5px,5px)}
.lt-edge path{fill:none;stroke:var(--k);stroke-width:1.8}
.lt-dot{position:absolute;width:15px;height:15px;border-radius:50%;margin:-3px 0 0 -13px;border:2px solid #fff;box-shadow:0 2px 5px rgba(90,48,16,.3)}

/* 1 HERO */
.lt-hero{overflow:hidden;background:linear-gradient(100deg,#FDF9F2 0%,#FBF1E2 100%);padding-bottom:calc(var(--pad) - 14px)}
.lt-hero__top{margin-top:calc(-1*var(--pad));padding-top:var(--pad);position:relative;z-index:1}
.lt-hero__text::after{content:"";position:absolute;right:5%;top:-46px;width:128px;height:70px;background:@@TAJ@@ no-repeat right bottom/contain;pointer-events:none}
.lt-ph--hero{right:0;top:0;bottom:-22px;width:50%}
.lt-hero__text{width:53%;padding:8px 0 25px;position:relative}
.lt-hero .lt-eyebrow{margin-bottom:12px!important}
.lt-hero h1{font-size:clamp(34px,4.4cqi,58px)!important;font-weight:700!important;letter-spacing:-.032em!important;line-height:1.04!important;margin:0 0 14px!important;max-width:94%;text-wrap:balance}
.lt-hero__desc{font-size:18px;line-height:1.5;max-width:88%;margin:0 0 20px!important}
.lt-hero .lt-hand{position:absolute;right:18px;bottom:22px;margin:0!important;z-index:2;font-size:clamp(21px,2.1cqi,27px)!important}
.lt-hero__foot{position:relative;z-index:2;margin-top:-1px}
.lt-facts{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 20px 40px -24px rgba(90,48,16,.6);padding:16px 8px}
.lt-facts li{display:flex;align-items:center;gap:11px;padding:4px 8px 4px 13px;border-left:1px solid var(--gl);font-weight:600;font-size:15.5px;line-height:1.25;color:var(--n)}
.lt-facts li:first-child{border-left:0}
.lt-facts .lt-ic{width:42px;height:42px}
.lt-facts .lt-ic svg{width:22px;height:22px}

/* 2 ABOUT */
.lt-known{padding:16px 20px 20px}
.lt-ctop{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.lt-ctop h3{margin:0}
.lt-card .lt-ctop h3{font-size:22px}
.lt-ctop .lt-ic{width:44px;height:44px}
.lt-ctop .lt-ic svg{width:23px;height:23px}
.lt-pills{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}
.lt-pills li{background:var(--tt);border-radius:14px;min-height:62px;padding:10px 12px 8px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:600;font-size:15.5px;line-height:1.25;color:var(--n);text-wrap:balance}
.lt-panel{margin-top:16px}
.lt-panels{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.lt-why{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.lt-why li{display:flex;gap:13px;padding:2px 16px;border-left:1px solid color-mix(in srgb,var(--t) 30%,transparent);font-size:15px;line-height:1.4}
.lt-why li:first-child{border-left:0;padding-left:0}
.lt-why b{display:block;color:var(--n);font-size:16.5px;line-height:1.2;font-weight:600;margin-bottom:3px}
.lt-why .lt-ic{width:44px;height:44px}
.lt-why .lt-ic svg{width:23px;height:23px}
.lt-ticks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 18px}
.lt-ticks li{display:flex;gap:10px;align-items:flex-start;font-size:15.5px;line-height:1.35;color:var(--n)}
.lt-ticks svg{width:20px;height:20px;padding:3.5px;border-radius:50%;background:var(--c);color:#fff;flex:none;margin-top:1px;stroke-width:3.4}

/* 3 FRAMEWORK */
.lt-steps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));grid-auto-rows:1fr;gap:46px 18px;padding-top:24px!important;position:relative}
.lt-step{text-align:center;padding:30px 14px 18px}
.lt-step>.lt-num{position:absolute;left:50%;top:-22px;margin-left:-22px;width:44px;height:44px;border:3px solid var(--cr);box-sizing:content-box;margin-left:-25px;top:-25px;z-index:2}
.lt-flowbox{position:relative}
.lt-step__i{display:block;color:var(--d);margin:0 0 6px}
.lt-step__i svg{width:40px;height:40px;margin:0 auto}
.lt-step h3{font-size:18.5px;line-height:1.15;margin-bottom:5px}
.lt-step p{font-size:15px;line-height:1.4}

/* 4 AGENDA */
.lt-flow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px;position:relative;padding-top:46px!important}
.lt-flow li{text-align:center;padding:46px 14px 18px}
.lt-flow li>.lt-ic{position:absolute;left:50%;top:-40px;margin-left:-40px;width:80px;height:80px;border:7px solid #fff;background-clip:padding-box;box-shadow:0 8px 16px -8px rgba(90,48,16,.45);z-index:2}
.lt-flow li>.lt-ic svg{width:33px;height:33px}
.lt-wavy{position:absolute!important;left:0;top:2px;width:100%;height:46px;overflow:visible;pointer-events:none;z-index:0}
.lt-wavy path{fill:none;stroke:var(--k);stroke-width:2;stroke-dasharray:1 6;stroke-linecap:round}
.lt-flow li:not(:nth-child(5))::after{content:"";position:absolute;right:-16px;top:-6px;width:13px;height:13px;border-radius:50%;background:#fff;border:3px solid var(--c);z-index:2}
.lt-flow h3{font-size:21px;margin-bottom:4px}
.lt-flow p{font-size:15.5px;line-height:1.4}
.lt-durs{display:grid;grid-template-columns:138px repeat(5,minmax(0,1fr));gap:12px;padding:16px;margin-top:20px}
.lt-durs__l{display:flex;flex-direction:column;justify-content:center;gap:10px;font-weight:600;font-size:17px;line-height:1.25;color:var(--n);padding:0 4px}
.lt-dur{background:var(--tt);border-radius:14px;padding:20px 12px 14px;text-align:center;position:relative;border:1.5px solid transparent}
.lt-dur b{display:block;font-family:var(--hf);font-weight:700;font-size:30px;line-height:1;letter-spacing:-.02em;color:color-mix(in srgb,var(--d) 55%,var(--n))}
.lt-dur small{display:block;font-size:14.5px;font-weight:600;line-height:1.2;color:var(--n);margin-top:3px}
.lt-dur small::after{content:"";display:block;width:54px;height:2px;margin:9px auto 10px;background:linear-gradient(90deg,transparent,var(--c),transparent)}
.lt-card .lt-dur h3{font-size:17.5px;margin-bottom:4px}
.lt-card .lt-dur p{font-size:14.5px;line-height:1.35}
.lt-dur--pop{border-color:var(--c);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--c) 90%,transparent)}
.lt-pop{position:absolute;left:50%;top:-13px;transform:translateX(-50%);white-space:nowrap;background:var(--k2);color:#fff;font-size:12.5px;font-weight:600;border-radius:20px;padding:5px 12px 3px;line-height:1.2}

/* 5 AUDIENCE */
.lt-aud{text-align:center;padding:20px 14px}
.lt-aud .lt-ic,.lt-opt .lt-ic{width:66px;height:66px;margin:0 auto 12px}
.lt-aud .lt-ic svg,.lt-opt .lt-ic svg{width:33px;height:33px}
.lt-aud h3::after{content:"";display:block;width:54px;height:2px;margin:9px auto 9px;background:linear-gradient(90deg,transparent,var(--c),transparent)}
.lt-card.lt-aud h3{font-size:18.5px;min-height:2.3em;display:flex;flex-direction:column;align-items:center;justify-content:space-between;margin-bottom:0}

/* 6 WORKPLACE */
.lt-wp{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1.02fr);gap:14px}
.lt-wp__photo{position:relative}
.lt-ph--wp{inset:0}
.lt-ph--wp .lt-img{border-radius:16px;border:1px solid var(--line);overflow:hidden;box-shadow:0 10px 26px -18px rgba(90,48,16,.45)}
.lt-wp__cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;gap:14px}
.lt-sit{display:flex;gap:14px;align-items:flex-start;padding:17px 16px}
.lt-sit h3{font-size:18.5px;line-height:1.15;margin-bottom:4px}
.lt-sit p{font-size:15px;line-height:1.4}

/* 7 DELIVERY */
.lt-del__top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.82fr);gap:34px;align-items:center;margin-bottom:24px}
.lt-del__top .lt-head{margin:0 0 16px}
.lt-del__photo{position:relative;aspect-ratio:16/9}
.lt-ph--del{inset:0}
.lt-ph--del .lt-img{border-radius:16px 120px 16px 120px;overflow:hidden}
.lt-notes{display:grid;gap:8px}
.lt-notes li{display:flex;align-items:center;gap:11px;font-weight:600;font-size:16px;line-height:1.3;color:var(--n)}
.lt-notes svg{width:22px;height:22px;color:var(--lab);flex:none}
.lt-mode{display:flex;flex-direction:column;padding:20px}
.lt-mode .lt-ctop{margin-bottom:10px}
.lt-mode .lt-ctop h3{font-size:27px}
.lt-mode .lt-ctop .lt-ic{width:60px;height:60px}
.lt-mode .lt-ctop .lt-ic svg{width:30px;height:30px}
.lt-mode>p{margin-bottom:16px}
.lt-ben{background:rgba(255,255,255,.88);border-radius:14px;padding:8px 13px;margin-top:auto!important}
.lt-ben li{display:flex;align-items:center;gap:11px;padding:8px 0;font-size:15px;line-height:1.3;color:var(--n);font-weight:500}
.lt-ben svg{width:25px;height:25px;color:var(--d);flex:none}

/* 8 CUSTOMISE */
.lt-opt .lt-ic{margin:0 0 14px}

/* 9 LOCATIONS */
.lt-loc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:16px;align-items:stretch}
.lt-mapcard{display:flex;align-items:center;padding:16px;background:radial-gradient(closest-side at 50% 46%,#fff,transparent),linear-gradient(160deg,#E6F1F6,#F1F3EE)}
.lt-map{width:100%;height:auto;max-width:540px;margin:0 auto;overflow:visible}
.lt-map text{font-family:var(--bf);font-size:17px;font-weight:600;fill:#0B1030;paint-order:stroke;stroke:#FEF8EF;stroke-width:4.5px;stroke-linejoin:round}
.lt-map .pn{fill:var(--c);stroke:#fff;stroke-width:1.3}
.lt-map .ld{stroke:#7A5A40;stroke-width:1.1;fill:none}
.lt-locr{display:flex;flex-direction:column;gap:14px}
.lt-regions{flex:1;display:flex;flex-direction:column;padding:4px 20px}
.lt-page ul.lt-regions{padding:4px 20px}
.lt-regions li{flex:1;display:grid;grid-template-columns:auto minmax(0,1fr);gap:14px;align-items:center;padding:11px 0;border-top:1px solid var(--line)}
.lt-regions li:first-child{border-top:0}
.lt-card.lt-regions h3{font-size:20px;margin:0 0 5px}
.lt-regions p{display:flex;flex-wrap:wrap;gap:6px}
.lt-regions p span{background:var(--tt);color:var(--n);font-weight:500;font-size:15px;line-height:1.2;border-radius:20px;padding:6px 10px 4px}
.lt-how{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.lt-how li{display:flex;flex-direction:column;gap:9px;align-items:center;justify-content:center;text-align:center;padding:14px 10px;font-weight:600;font-size:15px;line-height:1.25;color:var(--n);text-wrap:balance}

/* 10 RELATED */
.lt-rels{grid-auto-rows:1fr}
.lt-rel{display:flex;flex-direction:column;padding:0;overflow:hidden;color:inherit}
.lt-rel__top{height:96px;position:relative;background:radial-gradient(circle at 78% 18%,rgba(255,255,255,.75) 0 34px,transparent 35px),linear-gradient(150deg,color-mix(in srgb,var(--c) 22%,#fff),color-mix(in srgb,var(--c) 42%,#fff));display:flex;align-items:center;justify-content:center}
.lt-rel__top>svg{position:absolute;left:0;bottom:-1px;width:100%;height:34px}
.lt-rel__top>svg path{fill:var(--tt)}
.lt-rel__top>svg path+path{fill:none;stroke:#fff;stroke-width:1.6;opacity:.9}
.lt-rel__top .lt-ic{position:relative;z-index:1;width:64px;height:64px;box-shadow:0 0 0 6px rgba(255,255,255,.65)}
.lt-rel__top .lt-ic svg{width:33px;height:33px}
.lt-rel__body{padding:12px 18px 18px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 14px;align-items:center;flex:1}
.lt-card.lt-rel h3{font-size:21px;margin:0 0 4px}
.lt-rel__body p{margin:0;color:var(--ink)}
.lt-rel__go{width:40px;height:40px;border-radius:50%;border:1.6px solid var(--d);color:var(--d);display:flex;align-items:center;justify-content:center;transition:background .2s,color .2s}
.lt-rel__go svg{width:19px;height:19px}
.lt-rel:hover .lt-rel__go{background:var(--d);color:#fff}

/* 11 CTA */
.lt-cta{overflow:hidden;background:linear-gradient(100deg,#FDF8F0,#FBEBD8);padding-bottom:calc(var(--pad) + 66px)}
.lt-ph--cta{right:0;top:0;bottom:0;width:43%}
.lt-cta__text{width:57%;min-height:300px;display:flex;flex-direction:column;justify-content:center}
.lt-cta .lt-intro{max-width:560px}
.lt-cta .lt-head{margin:0 0 20px}
.lt-cta .lt-hand{align-self:flex-start;margin:24px 0 0 6px!important;font-size:25px!important;transform:rotate(-2deg)}

/* 12 FAQ */
.lt-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 18px;align-items:start}
.lt-faqcol{display:grid;gap:10px}
.lt-faq{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 8px 18px -16px rgba(90,48,16,.6);transition:box-shadow .25s,border-color .25s}
.lt-faq[open]{border-color:color-mix(in srgb,var(--c) 55%,#fff);background:var(--tt)}
.lt-faq summary{display:flex;align-items:center;gap:14px;padding:11px 16px;min-height:68px;cursor:pointer;list-style:none}
.lt-faq summary::-webkit-details-marker{display:none}
.lt-faq__q{font-weight:600;font-size:17px;color:var(--n);line-height:1.3;flex:1}
.lt-faq summary>svg{width:20px;height:20px;color:var(--n);flex:none;transition:transform .25s}
.lt-faq[open] summary>svg{transform:rotate(180deg)}
.lt-faq__a{padding:0 18px 16px 70px;font-size:15.5px;line-height:1.5}
.lt-faq__a a{color:var(--k2);font-weight:600;text-decoration:underline!important}

/* 13 CONTACT */
.lt-ct{display:grid;grid-template-columns:minmax(0,1.62fr) minmax(0,1fr);gap:18px;align-items:stretch}
.lt-form{padding:24px 26px}
.lt-form .lt-ctop h3{font-size:28px;white-space:nowrap}
.lt-form .lt-ctop .lt-ic{width:58px;height:58px}
.lt-form .lt-ctop .lt-ic svg{width:29px;height:29px}
.lt-form .lt-ctop i{flex:1;height:2px;background:var(--k);opacity:.7;position:relative;margin-right:8px}
.lt-form .lt-ctop i::after{content:"";position:absolute;right:-8px;top:-5px;width:12px;height:12px;border-radius:50%;background:var(--pe)}
.lt-side{padding:22px 22px 0;display:flex;flex-direction:column;gap:12px;overflow:hidden}
.lt-side .lt-ctop{margin:0 0 2px}
.lt-side .lt-ctop h3{font-size:24px}
.lt-prom{flex:3 1 auto;display:grid;grid-auto-rows:1fr;gap:10px}
.lt-prom li{display:flex;gap:14px;align-items:center;background:var(--tt);border-radius:14px;padding:9px 14px;font-size:15.5px;line-height:1.3}
.lt-prom b{display:block;font-family:var(--hf);font-size:19px;line-height:1.2;color:var(--n);margin-bottom:2px}
.lt-side h4{font-size:20px;margin:0 0 10px;color:var(--n)}
.lt-adv{padding:2px}
.lt-hlp{display:grid;gap:7px}
.lt-hlp li{display:flex;gap:12px;align-items:center;font-size:15px;line-height:1.25}
.lt-hlp svg{width:24px;height:24px;color:var(--lab);flex:none}
.lt-hlp b{display:block;color:var(--n)}
.lt-direct{flex:1 0 auto;display:flex;flex-direction:column;justify-content:center;margin:0 -22px;padding:14px 22px 16px;background:linear-gradient(180deg,#FBE4D6,#FCEBDD);border-top:1px solid var(--gl)}
.lt-dir{display:grid;gap:9px}
.lt-dir li{display:flex;gap:14px;align-items:center;font-size:14.5px;line-height:1.3}
.lt-dir a{display:block;font-weight:600;font-size:17px;color:var(--n);overflow-wrap:anywhere}
.lt-dir a:hover{color:var(--k2)}
.lt-form .lt-privacy{font-size:14px;color:var(--mut);margin:14px 0 0!important;display:flex;gap:10px;align-items:flex-start}
.lt-privacy svg{width:20px;height:20px;color:var(--n);flex:none}
.lt-privacy a{color:var(--k2);text-decoration:underline!important}

/* FOOTER (shared/rules/footer.md) */
.lt-footer{background:#fff;color:#5B6576;padding:30px 0 18px;position:relative;border-top:3px solid var(--k)}
.lt-fgrid{display:grid;grid-template-columns:1.25fr 1fr 1.1fr 1.2fr}
.lt-fcol{padding:8px 26px;border-left:1px solid #E5E1DA}
.lt-fcol:first-child{border-left:0;padding-left:0}
.lt-fcol:last-child{padding-right:0}
.lt-fcol h3{font-family:var(--bf)!important;font-size:18px;letter-spacing:0;margin-bottom:14px;color:var(--n)}
.lt-fcol p,.lt-fcol li{font-size:15.5px;line-height:1.5;color:#5B6576}
.lt-fcol li{margin:0 0 8px}
.lt-fcol a{color:#5B6576}
.lt-fcol a:hover{color:var(--k2)}
.lt-logo{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.lt-logo img{width:56px;height:56px;object-fit:contain}
.lt-logo b{display:block;font-family:var(--bf);font-size:22px;letter-spacing:.04em;color:var(--n);line-height:1}
.lt-logo span{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--k2);font-weight:600;margin-top:4px;line-height:1.35}
.lt-fcol h3.lt-fol{margin:16px 0 10px}
.lt-social{display:flex;gap:10px}
.lt-social a{width:40px;height:40px;border-radius:10px;background:var(--k);color:#fff;display:inline-flex;align-items:center;justify-content:center}
.lt-social a:hover{background:var(--k2);color:#fff}
.lt-social svg{width:19px;height:19px}
.lt-fcol .lt-more{color:var(--k2);font-weight:600}
.lt-fcon li{display:flex;gap:12px;align-items:flex-start}
.lt-fcon svg{width:20px;height:20px;color:var(--k);flex:none;margin-top:1px}
.lt-fbar{margin-top:20px;padding:16px 28px 0;border-top:1px solid #E5E1DA;font-size:14px;color:#5B6576;text-align:center}

/* Forminator (form 82394) */
.lt-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.lt-form .forminator-ui .forminator-row{margin:0 -8px 15px!important}
.lt-form .forminator-ui .forminator-col{padding:0 8px!important}
.lt-form .forminator-ui .forminator-row-last{margin-bottom:0!important}
.lt-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:600!important;color:var(--n)!important;margin:0 0 6px!important;line-height:1.3!important;font-family:'Hind',sans-serif!important}
.lt-form .forminator-ui .forminator-required{color:#C8372D!important}
.lt-form .forminator-ui input.forminator-input,.lt-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:48px!important;border:1px solid #D9CDBF!important;border-radius:10px!important;background:#fff!important;padding:0 14px!important;font-size:15px!important;color:var(--n)!important;font-family:'Hind',sans-serif!important;box-shadow:none!important;transition:border-color .2s,box-shadow .2s}
.lt-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:256px!important;padding:12px 14px!important;resize:vertical}
.lt-form .forminator-ui input.forminator-input:focus,.lt-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--k)!important;box-shadow:0 0 0 3px rgba(200,80,28,.18)!important;outline:0!important}
.lt-form .forminator-ui .iti{display:block!important;width:100%!important}
.lt-form .forminator-ui .iti input[type=text],.lt-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.lt-form .forminator-ui .forminator-description{margin-top:4px!important;font-size:12.5px!important;color:var(--mut)!important}
.lt-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.lt-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:12.5px!important;color:#C8372D!important}
.lt-form .forminator-ui .forminator-has_error .forminator-input,.lt-form .forminator-ui .forminator-has_error textarea,.lt-form .forminator-ui .forminator-has_error .select2-selection{border-color:#C8372D!important}
.lt-form .forminator-ui .forminator-response-message{margin:0 0 14px!important;border-radius:10px!important;font-size:14px!important}
.lt-form .forminator-ui .select2-container{width:100%!important}
.lt-form .forminator-ui .select2-selection{height:48px!important;border:1px solid #D9CDBF!important;border-radius:10px!important;background:#fff!important;display:flex!important;align-items:center}
.lt-form .forminator-ui .select2-selection__rendered{padding:0 14px!important;font-size:15px!important;color:var(--n)!important;line-height:46px!important}
.lt-form .forminator-ui form,.lt-form form.forminator-ui{display:flex!important;flex-wrap:wrap;justify-content:space-between}
.lt-form form.forminator-ui>.forminator-row{flex:0 0 calc(100% + 16px);max-width:none!important}
.lt-form form.forminator-ui>.forminator-row:has(.forminator-field-captcha){flex:0 0 320px;margin-bottom:0!important;width:auto!important}
.lt-form form.forminator-ui>.forminator-row-last{flex:1 1 0;width:auto!important;margin-left:8px!important}
.lt-form form.forminator-ui>.forminator-response-message{flex:0 0 100%}
.lt-form .forminator-ui .forminator-checkbox__label,.lt-form .forminator-ui .forminator-checkbox__label p{font-size:14px!important;color:var(--ink)!important;line-height:1.45!important;margin:0!important}
.lt-form .forminator-ui .forminator-checkbox__label{margin:0 0 0 10px!important}
.lt-form .forminator-ui .forminator-checkbox-box{border-color:var(--k)!important}
.lt-form .forminator-ui .forminator-button-submit,.lt-form .forminator-ui .forminator-button-submit:focus{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:76px!important;margin:1px 0 0!important;background:linear-gradient(180deg,#CE5620,#BF4714)!important;color:#fff!important;border:0!important;border-radius:12px!important;padding:0 16px!important;font-size:17px!important;font-weight:700!important;font-family:'Hind',sans-serif!important;box-shadow:0 14px 24px -14px rgba(184,69,18,.95)!important;cursor:pointer;transition:background .2s}
.lt-form .forminator-ui .forminator-button-submit:hover{background:#A63C0E!important}
.lt-form .forminator-ui .forminator-button-submit::after{content:"\2192";margin-left:12px;font-size:20px}
.lt-form .forminator-module-edit-link{display:none!important}
.lt-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@media (max-width:767px){.lt-lowhide,.lt-wp__photo,.lt-del__photo{display:none!important}.lt-hero .lt-hero__foot{margin-top:2px}}

/* RESPONSIVE (container queries: left side header; the column is ~1095px at a 1440px window) */
@container lt (max-width:1200px){
.lt-hero .lt-btn,.lt-cta .lt-btn{padding:2px 14px 0}
.lt-hero .lt-btns,.lt-cta .lt-btns{gap:12px}
.lt-regions p{gap:5px}
.lt-regions p span{padding:6px 9px 4px}
}
@container lt (max-width:1060px){
.lt-wrap{--gp:40px}
.lt-loc{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-page ul.lt-regions{padding:4px 16px}
.lt-regions .lt-ic{width:38px;height:38px}
.lt-regions li{gap:12px}
.lt-ct{grid-template-columns:minmax(0,1fr)}
.lt-prom,.lt-hlp{grid-template-columns:repeat(3,minmax(0,1fr))}
.lt-prom li,.lt-hlp li{align-items:flex-start}
.lt-dir{grid-template-columns:auto auto auto;justify-content:space-between}
.lt-dir li{gap:10px}
.lt-dir a{font-size:16px}
.lt-regions p span{font-size:14px;padding:5px 8px 3px}
.lt-ph--hero{width:46%}
.lt-hero__text::after{display:none}
.lt-hero__text{width:56%}
.lt-hero .lt-btns{gap:10px}
.lt-hero .lt-btn{padding:2px 15px 0}
.lt-map text{font-size:20px}
.lt-form .forminator-ui textarea.forminator-textarea{min-height:170px!important}
}
@container lt (max-width:980px){
.lt-g5,.lt-flow,.lt-facts{grid-template-columns:repeat(6,minmax(0,1fr))}
.lt-facts{row-gap:18px}
.lt-flow{row-gap:62px}
.lt-g5>*,.lt-flow>li,.lt-facts>*{grid-column:span 2}
.lt-g5>:nth-child(4),.lt-flow>li:nth-of-type(4),.lt-facts>:nth-child(4){grid-column:2/span 2}
.lt-facts li:nth-child(4){border-left:0}
.lt-flow li::after,.lt-wavy{display:none}
.lt-steps{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-durs{grid-template-columns:repeat(6,minmax(0,1fr));row-gap:22px}
.lt-durs__l{grid-column:1/-1;flex-direction:row;align-items:center;justify-content:flex-start}
.lt-dur{grid-column:span 2}
.lt-dur:nth-child(5){grid-column:2/span 2}
.lt-pills{grid-template-columns:repeat(6,minmax(0,1fr))}
.lt-pills li{grid-column:span 2}
.lt-pills li:nth-child(4){grid-column:2/span 2}
.lt-why{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 0}
.lt-why li:nth-child(odd){border-left:0;padding-left:0}
.lt-aud h3{min-height:0}
}
@container lt (max-width:920px){
.lt-head{grid-template-columns:minmax(0,1fr)}
.lt-head .lt-hand,.lt-head .lt-scene,.lt-head .lt-curve,.lt-hero .lt-hand,.lt-cta .lt-hand{display:none}
.lt-hero__text,.lt-cta__text{width:100%;min-height:0;padding:0 0 22px}
.lt-hero h1,.lt-hero__desc{max-width:none}
.lt-ph{position:relative;left:auto;right:auto;top:auto;bottom:auto;inset:auto;width:100%;height:auto;aspect-ratio:16/9}
.lt-ph--hero,.lt-ph--cta{width:calc(100% - 80px);margin:0 40px}
.lt-ph--hero .lt-img,.lt-ph--cta .lt-img{clip-path:none;border-radius:20px 20px 110px 20px;overflow:hidden}
.lt-edge,.lt-dot{display:none}
.lt-hero__foot{margin-top:18px}
.lt-wp,.lt-loc,.lt-del__top{grid-template-columns:minmax(0,1fr);gap:20px}
.lt-del__photo{aspect-ratio:auto}
.lt-g3{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-modes{grid-template-columns:minmax(0,1fr)}
.lt-faq summary{min-height:58px}
.lt-faqs,.lt-panels{grid-template-columns:minmax(0,1fr)}
.lt-fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-fcol:nth-child(3){border-left:0;padding-left:0}
.lt-fcol:nth-child(even){padding-right:0}
.lt-fcol:nth-child(n+3){border-top:1px solid #E5E1DA;padding-top:20px;margin-top:12px}
.lt-form .forminator-ui textarea.forminator-textarea{min-height:140px!important}
}
@container lt (max-width:720px){
.lt-band{flex-wrap:wrap}
.lt-band__txt{flex:1 1 60%;border-right:0;padding-right:0}
}
@container lt (max-width:600px){
.lt-section{padding:36px 0}
.lt-sky{padding-bottom:104px}
.lt-cta{padding-bottom:96px}
.lt-hero__top{margin-top:-36px;padding-top:36px}
.lt-wrap{--gp:18px}
.lt-lead{width:40px;margin-right:6px}
.lt-lead::after{width:8px;height:8px;top:4px;border-width:1px;box-shadow:0 0 0 1px var(--k)}
.lt-eyebrow{letter-spacing:.1em}
.lt-g3,.lt-g5,.lt-flow,.lt-steps,.lt-wp__cards,.lt-pills,.lt-why,.lt-ticks,.lt-durs,.lt-how,.lt-facts{grid-template-columns:minmax(0,1fr)}
.lt-g5>*,.lt-g5>:nth-child(4),.lt-flow>li,.lt-flow>li:nth-of-type(4),.lt-dur,.lt-dur:nth-child(5),.lt-pills li,.lt-pills li:nth-child(4),.lt-facts>*,.lt-facts>:nth-child(4){grid-column:auto}
.lt-pills li{min-height:48px}
.lt-steps{gap:40px}
.lt-wp__cards,.lt-steps{grid-auto-rows:auto}
.lt-regions li{align-items:flex-start}
.lt-how li{flex-direction:row;justify-content:flex-start;text-align:left;padding:12px 16px}
.lt-mapcard{padding:14px 10px}
.lt-facts{row-gap:0;padding:6px 16px}
.lt-facts li{border-left:0;border-top:1px solid var(--line);padding:10px 0}
.lt-facts li:first-child{border-top:0}
.lt-why li{border-left:0;padding:0}
.lt-btns{flex-wrap:wrap}
.lt-btns .lt-btn{flex:1 1 100%}
.lt-btn{white-space:normal;text-align:center;padding:12px 20px}
.lt-band{flex-direction:column;align-items:flex-start}
.lt-band .lt-btn{width:100%}
.lt-form,.lt-side{padding:20px 16px}
.lt-side{padding-bottom:0}
.lt-prom,.lt-hlp,.lt-dir{grid-template-columns:minmax(0,1fr)}
.lt-prom li,.lt-hlp li{align-items:center}
.lt-direct{margin:0 -16px;padding:18px 16px 20px}
.lt-form form.forminator-ui>.forminator-row-last{flex:0 0 calc(100% + 16px);margin:14px -8px 0!important}
.lt-form form.forminator-ui>.forminator-row:has(.forminator-field-captcha){flex:0 0 calc(100% + 16px)}
.lt-form .forminator-ui .forminator-button-submit,.lt-form .forminator-ui .forminator-button-submit:focus{height:54px!important}
.lt-form .lt-ctop h3{white-space:normal}
.lt-form .lt-ctop i{display:none}
.lt-faq__a{padding-left:18px}
.lt-map text{font-size:24px}
.lt-fgrid{grid-template-columns:minmax(0,1fr)}
.lt-fcol,.lt-fcol:first-child{border-left:0;padding:16px 0;margin:0}
.lt-fcol+.lt-fcol{border-top:1px solid #E5E1DA}
}
@container lt (max-width:420px){
.lt-form .forminator-g-recaptcha{transform:scale(.84);transform-origin:0 0;width:256px!important;height:66px!important;overflow:visible!important}
}
@media (prefers-reduced-motion:reduce){.lt-page *{transition:none!important;scroll-behavior:auto!important}}

"""

def scope(css):
    """Prefix every selector with .lt-page (so the theme's own rules never win), inside @media/@container too."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    def rule(m):
        sels = [s.strip() for s in m.group(1).split(",")]
        return ",".join(s if s.startswith((".lt-page", "html", "body")) else ".lt-page " + s for s in sels) + "{" + m.group(2) + "}"
    out = re.sub(r"([^{}@;]+)\{([^{}]*)\}", lambda m: rule(m) if m.group(1).strip() else m.group(0), css)
    return re.sub(r"\n\s*", "\n", out).strip()

V = dict(D["VARS"]); V["c0"] = V.pop("c")          # --c is the card colour in this CSS, so coral is --c0
CSS = scope(CSS).replace("@@SKY@@", "var(--m-sky)").replace("@@TAJ@@", "var(--m-taj)")       # the motif goes in once, as a custom property (url(data:) stays inside <style>)
RAW = kb.with_vars(RAW, V).replace("--lab:", f"--m-sky:{skyline()};--m-taj:{motif('taj')};--lab:", 1)
CSS = RAW.strip() + "\n" + CSS

# ---------------------------------------------------------------- sections
H = [DEFS]

# 1 HERO
facts = [("clock", "k", "30–120 Minutes"), ("laptop", "t", "Onsite / Virtual / Hybrid"), ("users", "c", "All Employee Levels"),
         ("gear", "a", "Customisable"), ("pin", "p", "Delivered Across India")]
H.append(f'''<section id="lt-hero" class="lt-section lt-hero">
<div class="lt-hero__top"><div class="lt-wrap"><div class="lt-hero__text">
<p class="lt-eyebrow"><i class="lt-lead"></i>Lunch Talk · Networking Confidence</p>
<h1>10 Ways to Overcome a Fear of Networking Lunch Talk in India</h1>
<p class="lt-hero__desc">Help your people in India approach professional conversations more confidently and build meaningful work relationships.</p>
{BTNS}
</div></div>
{photo("IMG-01", "hero", "42% 30%", hero=True)}{hand("Conversations", "Create", "Opportunities")}</div>
<div class="lt-wrap lt-hero__foot"><ul class="lt-facts">{"".join(f'<li class="c-{c}">{ic(i)}<span>{t}</span></li>' for i, c, t in facts)}</ul></div>
</section>''')

# 2 ABOUT
known = [("t", "Networking Confidence"), ("c", "Overcoming Networking Anxiety"), ("b", "Professional Networking Skills"),
         ("a", "Business Networking Confidence"), ("p", "Building Confidence at Networking Events")]
why = [("users", "k", "Stronger Internal Collaboration", "Build better relationships across teams."),
       ("chart", "a", "Greater Career Development", "Open the door to new opportunities."),
       ("handshake", "t", "More Client Relationships", "Build trust that leads to business."),
       ("star", "c", "Higher Professional Visibility", "Be seen, heard and remembered.")]
probs = ["Nerves before events and introductions", "Not knowing how to start a conversation", "Feeling lost in group discussions", "New contacts that are never followed up"]
able = ["Manage anxiety and start conversations", "Listen actively and build rapport", "Join and leave group conversations politely", "Exchange details and follow up with purpose"]
ticks = lambda xs: "".join(f"<li>{I('check')}<span>{x}</span></li>" for x in xs)
H.append(f'''<section id="lt-about" class="lt-section lt-s1">
<div class="lt-wrap">
{head("What is this lunch talk about?", "What Is This Lunch Talk Really About?", "Fear of networking is the nervousness or discomfort many people feel when meeting and speaking with someone new at work. In India's fast-growing, relationship-led workplaces, from IT and manufacturing to financial services and healthcare, one good conversation often opens the next door. This lunch talk turns that discomfort into practical habits people can use straight away.", scene("IMG-02", "gateway"))}
<div class="lt-card lt-hover lt-known c-k"><div class="lt-ctop">{ic("tag")}<h3>Commonly known as</h3></div><ul class="lt-pills">{"".join(f'<li class="c-{c}">{t}</li>' for c, t in known)}</ul></div>
<div class="lt-card lt-tint lt-hover lt-panel c-t"><div class="lt-ctop">{ic("target")}<h3>Why it matters at work</h3></div><ul class="lt-why">{"".join(f'<li class="c-{c}">{ic(i)}<span><b>{t}</b>{d}</span></li>' for i, c, t, d in why)}</ul></div>
<div class="lt-panels lt-panel">
<div class="lt-card lt-tint lt-hover c-c"><div class="lt-ctop">{ic("warn")}<h3>Problems it addresses</h3></div><ul class="lt-ticks">{ticks(probs)}</ul></div>
<div class="lt-card lt-tint lt-hover c-p"><div class="lt-ctop">{ic("bulb")}<h3>Participants leave able to</h3></div><ul class="lt-ticks">{ticks(able)}</ul></div></div>
</div></section>''')

# 3 FRAMEWORK (the staging page's 10 objectives, before → during → after: section-map question 4)
steps = [("bulb", "Adopt a Growth Mindset", "See every conversation as a chance to learn."),
         ("shield", "Build Confidence in Your Skills", "Know the strengths you already bring."),
         ("leaf", "Manage Networking Anxiety", "Use breathing and positive self-talk to stay calm."),
         ("globe", "Understand the Cultural Context", "Read etiquette and adapt with respect."),
         ("chat", "Prepare Conversation Starters", "Keep a few easy openers ready to use."),
         ("ear", "Listen Actively", "Build rapport by hearing what matters to others."),
         ("users", "Navigate Group Conversations", "Notice social cues and include everyone."),
         ("door", "Join and Leave Conversations", "Enter, contribute and step away politely."),
         ("idcard", "Exchange Details Gracefully", "Share contacts without seeming pushy."),
         ("mail", "Follow Up After the Event", "Send a short, personal note that keeps it going.")]
H.append(f'''<section id="lt-framework" class="lt-section lt-s2 lt-sky">
<div class="lt-wrap">
{head("The framework", "The 10-Step Networking Confidence Framework", "Ten practical steps that carry people from the nerves before an event, through the conversations, to the follow-up after it.", hand("Small Conversations,", "Big Opportunities"))}
<ol class="lt-steps">{"".join(f'<li class="lt-card lt-hover lt-step c-{ROT[i % 5]}"><span class="lt-num">{i + 1}</span><span class="lt-step__i">{I(n)}</span><h3>{t}</h3><p>{d}</p></li>' for i, (n, t, d) in enumerate(steps))}</ol>
</div></section>''')

# 4 AGENDA
flow = [("cup", "Open", "Settle in and name what makes networking feel hard."),
        ("head", "Understand", "See where the nerves come from and the 10 steps."),
        ("chat", "Practise", "Try openers, listening and introductions in pairs."),
        ("users", "Discuss", "Talk through real situations from your workplace."),
        ("target", "Commit", "Choose one or two actions for the next event.")]
durs = [("30", "Awareness Boost", "A quick confidence lift for busy teams."),
        ("45", "Explore and Discuss", "The 10 steps plus guided discussion for mixed teams."),
        ("60", "Apply and Practise", "Paired practice and Q&amp;A. Suits most teams."),
        ("90", "Deepen and Develop", "More practice rounds for client-facing teams."),
        ("120", "Custom and Comprehensive", "A tailored session for leaders and sales teams.")]
DC = ["k", "t", "b", "c", "a"]
H.append(f'''<section id="lt-agenda" class="lt-section lt-s1">
<div class="lt-wrap">
{head("Session formats", "Flexible Agenda. Practical Learning.", "Choose 30, 45, 60, 90 or 120 minutes. Every length follows the same five steps, with practical takeaways your people can use at work.", scene("IMG-03", "gate", ("gopuram", "tower")))}
<div class="lt-flowbox"><svg class="lt-wavy" viewBox="0 0 1000 46" preserveAspectRatio="none" aria-hidden="true"><path vector-effect="non-scaling-stroke" d="M0 34C30 20 60 6 100 8S170 44 200 44S260 8 300 8S370 44 400 44S460 8 500 8S570 44 600 44S660 8 700 8S770 44 800 44S860 6 900 8S970 20 1000 4"/></svg>
<ol class="lt-flow">{"".join(f'<li class="lt-card lt-hover c-{ROT[i]}">{ic(n)}<h3>{t}</h3><p>{d}</p></li>' for i, (n, t, d) in enumerate(flow))}</ol></div>
<div class="lt-card lt-durs"><div class="lt-durs__l c-k">{ic("clock")}<span>Choose the session length that fits you</span></div>{"".join(f'<div class="lt-dur lt-hover c-{DC[i]}{" lt-dur--pop" if m == "60" else ""}">{"<span class=lt-pop>Most popular</span>" if m == "60" else ""}<b>{m}</b><small>Minutes</small><h3>{n}</h3><p>{d}</p></div>' for i, (m, n, d) in enumerate(durs))}</div>
</div></section>''')

# 5 AUDIENCE
aud = [("cap", "k", "Early-Career Professionals", "Build confidence and a first professional network."),
       ("handshake", "t", "Client-Facing Employees", "Strengthen relationships and leave a lasting impression."),
       ("chart", "c", f"Sales {A} Business Development Teams", "Open new conversations and widen their network."),
       ("user", "a", f"Managers {A} Emerging Leaders", "Connect across the organisation and lead by example."),
       ("network", "b", f"Cross-Functional {A} Project Teams", "Break silos and work together more easily.")]
H.append(f'''<section id="lt-audience" class="lt-section lt-s2">
<div class="lt-wrap">
{head("Who should attend?", "Who Will Get the Most From This Session?", "For professionals at every stage who want to feel more at ease meeting new people, build stronger work relationships and open up new opportunities.", curve(0))}
<div class="lt-grid lt-g5">{"".join(f'<div class="lt-card lt-tint lt-hover lt-aud c-{c}">{ic(n)}<h3>{t}</h3><p>{d}</p></div>' for n, c, t, d in aud)}</div>
</div></section>''')

# 6 WORKPLACE
sits = [("calendar", "k", "Industry Events", "Meet new people, hear about trends and find opportunities."),
        ("building", "t", "Internal Company Events", "Connect across teams and locations, beyond your own desk."),
        ("handshake", "c", "Client Meetings", "Build rapport and trust before getting to business."),
        ("screen", "a", f"Conferences {A} Seminars", "Make useful connections outside your organisation."),
        ("gear", "t", "Cross-Team Projects", "Get to know colleagues early and work together better."),
        ("laptop", "c", "Online Professional Networking", "Make a good impression in messages and video calls.")]
H.append(f'''<section id="lt-workplace" class="lt-section lt-s1">
<div class="lt-wrap">
{head("Workplace application", "From Lunch Talk to Real Conversations", "The techniques go straight into the situations people meet in Indian workplaces, in the office, with clients and online.")}
<div class="lt-wp"><div class="lt-wp__cards">{"".join(f'<div class="lt-card lt-hover lt-sit c-{c}">{ic(n, "lt-ic--sm")}<div><h3>{t}</h3><p>{d}</p></div></div>' for n, c, t, d in sits)}</div>
<div class="lt-wp__photo">{photo("IMG-04", "wp", "50% 30%")}</div></div>
{band("bulb", "a", "Want Real Workplace Examples?", "We build the practice around situations your team actually meets.", "See How We Tailor It", "#lt-customise")}
</div></section>''')

# 7 DELIVERY
modes = [("users", "c", "Onsite", "We come to your workplace and deliver the lunch talk in person, for a lively, interactive session.", [("users", "Face-to-face interaction"), ("pin", "At your office"), ("handshake", "Builds team connection")]),
         ("laptop", "t", "Virtual", "Teams anywhere in India join the same interactive session live online, with time to practise and discuss.", [("screen", "Live, interactive session"), ("globe", "Join from any location"), ("check", "Inclusive and convenient")]),
         ("network", "a", "Hybrid", "Office and remote colleagues take part together in one session, wherever they are based.", [("users", "In-person and virtual participants"), ("network", "One connected experience"), ("star", "Flexible for every team")])]
notes = [("lock", "Private to your organisation"), ("clock", "30 to 120 minutes, around your working day"), ("sliders", "Tailored to your people and goals")]
H.append(f'''<section id="lt-delivery" class="lt-section lt-s2">
<div class="lt-wrap">
<div class="lt-del__top"><div>{head("Delivery options", "Choose How Your Team Joins", "Bring meaningful conversations to your people in the format that works best for your team. Each one is led live by a trainer and keeps everyone involved.")}
<ul class="lt-notes">{"".join(f"<li>{I(n)}{t}</li>" for n, t in notes)}</ul></div>
<div class="lt-del__photo">{photo("IMG-05", "del", "50% 60%")}</div></div>
<div class="lt-grid lt-g3 lt-modes">{"".join(f'<div class="lt-card lt-tint lt-hover lt-mode c-{c}"><div class="lt-ctop">{ic(n)}<h3>{t}</h3></div><p>{d}</p><ul class="lt-ben">{"".join(f"<li>{I(i)}<span>{b}</span></li>" for i, b in bs)}</ul></div>' for n, c, t, d, bs in modes)}</div>
</div></section>''')

# 8 CUSTOMISE (button → the form until the Customized page is live: section-map question 5)
opts = [("target", "k", "Your Objectives", "We align the session with your business goals and what you want people to do differently."),
        ("users", "t", "Your Audience", "Language, pace and depth to suit your team's roles and experience levels."),
        ("brief", "b", "Your Industry Examples", "Examples your people recognise from their own sector and market."),
        ("building", "a", "Your Workplace Situations", "Practise with the real events, meetings and introductions your team faces."),
        ("sliders", "p", f"Your Session Length {A} Interaction", "From 30 to 120 minutes, from a focused talk to a hands-on workshop.")]
H.append(f'''<section id="lt-customise" class="lt-section lt-s1">
<div class="lt-wrap">
{head("Customisable for you", "Built Around Your People and Context", "Every organisation is different. We tailor each lunch talk to your goals, people and workplace, so the conversations feel relevant and practical.", scene("IMG-06", "taj"))}
<div class="lt-grid lt-g5">{"".join(f'<div class="lt-card lt-tint lt-hover lt-opt c-{c}">{ic(n)}<h3>{t}</h3><p>{d}</p></div>' for n, c, t, d in opts)}</div>
{band("form", "c", "We'll Customise It for Your Team.", "Tell us about your people and goals, and we will suggest the right setup.", "Explore Customisation Options", CUSTOM or "#lt-contact", external=bool(CUSTOM))}
</div></section>''')

# 9 LOCATIONS: real borders (../map/india-map.json: geoBoundaries + Nominatim)
MAP = json.load(open(os.path.join(HERE, "..", "map", "india-map.json")))
LON0, LAT0, K = 68.0, 37.1, 22.0
xy, CX = kb.projection(LON0, LAT0, K, MAP["mid_lat"])
def dp(pts, tol):
    """Douglas–Peucker, so the outline stays true but light."""
    if len(pts) < 3: return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1)
    best, bi = 0, 0
    for i in range(1, len(pts) - 1):
        x, y = pts[i]
        dist = abs((x2 - x1)*(y1 - y) - (x1 - x)*(y2 - y1))/L if L else math.hypot(x - x1, y - y1)
        if dist > best: best, bi = dist, i
    if best <= tol: return [pts[0], pts[-1]]
    return dp(pts[:bi + 1], tol)[:-1] + dp(pts[bi:], tol)
def mpath(rings, tol, close=True):
    out = []
    for r in rings:
        pts = [xy(*p) for p in r]
        if len(pts) > 4:
            h = max(range(len(pts)), key=lambda i: math.hypot(pts[i][0] - pts[0][0], pts[i][1] - pts[0][1]))
            pts = dp(pts[:h + 1], tol)[:-1] + dp(pts[h:], tol)
        pts = [(round(x), round(y)) for x, y in pts]
        s, (px, py) = [f"M{pts[0][0]} {pts[0][1]}"], pts[0]
        for x, y in pts[1:]:
            if (x, y) == (px, py): continue
            s.append(f"l{x - px} {y - py}".replace(" -", "-")); px, py = x, y
        if len(s) > 2: out.append("".join(s) + "z")
    return "".join(out)
REG = [("North", "k", ["New Delhi", "Gurugram", "Noida", "Jaipur"]), ("West", "t", ["Mumbai", "Pune", "Ahmedabad"]),
       ("South", "c", ["Bengaluru", "Hyderabad", "Chennai", "Kochi"]), ("East", "a", ["Kolkata"]), ("Central", "p", ["Bhopal", "Indore", "Raipur", "Nagpur"])]
SHOW = {"New Delhi": "Delhi NCR"}
LAB = {"Jaipur": "l", "Ahmedabad": "u", "Kochi": "l", "Bengaluru": "l", "Mumbai": "lu", "Indore": "b", "Nagpur": "b"}   # label side: left, up, left-up, below (default right)
DENSE = {"New Delhi": (52, -54), "Noida": (78, -22), "Gurugram": (-86, -34)}     # about 30 km apart: true dots, labels on leader lines
def inmap():
    pins = []
    for _, c, cities in REG:
        g = []
        for n in cities:
            x, y = xy(*MAP["places"][n])
            t = SHOW.get(n, n)
            if n in DENSE:
                dx, dy = DENSE[n]
                an = ' text-anchor="end"' if dx < 0 else ""
                g.append(f'<path class="ld" d="M{x:.1f} {y:.1f}L{x + dx:.0f} {y + dy:.0f}"/><circle class="pn" cx="{x:.1f}" cy="{y:.1f}" r="3.600" style="stroke-width:.8"/>'
                         f'<text x="{x + dx + (-4 if dx < 0 else 4):.0f}" y="{y + dy + 5:.0f}"{an}>{t}</text>')
                continue
            tx, ty, an = {"l": (x - 11, y - 7, ' text-anchor="end"'), "lu": (x - 9, y - 15, ' text-anchor="end"'), "u": (x, y - 27, ' text-anchor="middle"'), "b": (x, y + 16, ' text-anchor="middle"')}.get(LAB.get(n), (x + 11, y - 7, ""))
            g.append(f'<path class="pn" d="M{x:.1f} {y:.1f}c-1.600-5-8-8.500-8-14.500a8 8 0 0 1 16 0c0 6-6.400 9.500-8 14.500z"/>'
                     f'<circle cx="{x:.1f}" cy="{y - 14.5:.1f}" r="3" fill="#fff"/><text x="{tx:.0f}" y="{ty:.0f}"{an}>{t}</text>')
        pins.append(f'<g class="c-{c}">{"".join(g)}</g>')
    names = ", ".join(SHOW.get(n, n) for _, _, c in REG for n in c)
    return (f'<svg class="lt-map" viewBox="-6 -6 618 678" role="img" aria-label="Map of India showing {names}">'
            f'<path d="{mpath(MAP["country"], .9)}" fill="#FBDDC1" stroke="#CE8F62" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<path d="{mpath([r for m in MAP["municipalities"] for r in m["rings"] if len(r) > 12], 1.3)}" fill="none" stroke="#fff" stroke-width="1.1" stroke-linejoin="round" opacity=".85"/>'
            + "".join(pins) + "</svg>")
how = [("building", "k", "Onsite at your workplace"), ("pin", "t", "At a venue we arrange in your city"), ("laptop", "c", "Live online, anywhere in India")]
H.append(f'''<section id="lt-locations" class="lt-section lt-s2">
<div class="lt-wrap">
{head("Lunch talks across India", "Lunch Talks Across India", "We deliver lunch talks at your office, at an arranged venue or live online, so teams in different cities can share the same practical session.")}
<div class="lt-loc"><div class="lt-card lt-mapcard">{inmap()}</div>
<div class="lt-locr"><ul class="lt-card lt-regions">{"".join(f'<li class="c-{c}">{ic("pin", "lt-ic--sm")}<div><h3>{t}</h3><p>{"".join(f"<span>{SHOW.get(n, n)}</span>" for n in cs)}</p></div></li>' for t, c, cs in REG)}</ul>
<ul class="lt-how">{"".join(f'<li class="lt-card lt-tint c-{c}">{ic(n, "lt-ic--sm")}<span>{t}</span></li>' for n, c, t in how)}</ul></div></div>
</div></section>''')

# 10 RELATED (decision 5; all six pages checked for content 2026-11-25, DOMAIN.md)
rel = [("chat", "k", "Communication Strategies", "Speak clearly, listen well and be understood.", "communication-strategies-lunch-talk-in-india"),
       ("users", "t", "Teamwork and Team Building", "Build trust and bring people closer together.", "teamwork-and-team-building-lunch-talk-in-india"),
       ("heart", "c", "Emotional Intelligence", "Understand emotions and respond thoughtfully.", "emotional-intelligence-lunchtime-talk-in-india"),
       ("repeat", "b", f"Adaptability {A} Flexibility", "Stay open and steady when work changes.", "adaptability-flexibility-corporate-talk-in-india"),
       ("bulb", "a", "Problem-Solving", "Work through challenges step by step.", "problem-solving-lunch-learn-talk-in-india"),
       ("handshake", "p", "Conflict Resolution", "Turn difficult conversations into progress.", "conflict-resolution-lunch-talk-in-india")]
RTOP = '<svg viewBox="0 0 400 34" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22C90 -6 170 40 260 22S360 4 400 14V34H0z"/><path vector-effect="non-scaling-stroke" d="M0 15C90 -13 170 33 260 15S360 -3 400 7"/></svg>'
H.append(f'''<section id="lt-related" class="lt-section lt-s1">
<div class="lt-wrap">
{head("Top 6 lunch talks for India", "Keep Building Your People Skills", "More lunch talks that help your people communicate better, work together more easily and build professional relationships.", scene("IMG-07", "fort", ("gopuram", "tower")))}
<div class="lt-grid lt-g3 lt-rels">{"".join(f'<a class="lt-card lt-tint lt-hover lt-rel c-{c}" href="{SITE}/{u}/" target="_blank" rel="noopener"><span class="lt-rel__top">{RTOP}{ic(n)}</span><span class="lt-rel__body"><span><h3>{t}</h3><p>{d}</p></span><span class="lt-rel__go">{I("arrow")}</span></span></a>' for n, c, t, d, u in rel)}</div>
{band("head", "t", "Not Sure Which Topic Is Right for Your Team?", "Browse every lunch talk we deliver in India and find the right fit.", "View All Lunch Talk Topics", HUB, external=True)}
</div></section>''')

# 11 CTA (before the FAQ: decision 3)
H.append(f'''<section id="lt-cta" class="lt-section lt-sky lt-cta">
{photo("IMG-08", "cta", "30% 20%")}
<div class="lt-wrap"><div class="lt-cta__text">
{head("Take the next step", "Turn Networking Anxiety Into Confident Connection", "Give the people in your Indian organisation practical tools, a fresh perspective and a supportive space to feel confident in professional conversations.")}
{BTNS}{hand("More Confident Conversations, Brighter Opportunities")}</div></div></section>''')

# 12 FAQ (KTI's published Lunch Talk answers, localised)
cities = [SHOW.get(n, n) for _, _, c in REG for n in c]
faqs = [("What is the 10 Ways to Overcome a Fear of Networking Lunch Talk?", "A practical, interactive lunch talk of 30 to 120 minutes that helps teams in India build networking confidence, start conversations more naturally and create stronger professional relationships."),
        ("What will participants learn?", "The 10 steps: adopting a growth mindset, building confidence in their skills, managing networking anxiety, understanding the cultural context, preparing conversation starters, listening actively, navigating group conversations, joining and leaving conversations, exchanging details gracefully and following up after the event."),
        ("Who is this lunch talk suitable for?", "All employees, at any level or department, including early-career professionals, client-facing employees, sales and business development teams, managers and emerging leaders, and cross-functional teams. No networking experience is needed, and the low-pressure approach suits quieter participants too."),
        ("What are the duration options?", "30, 45, 60, 90 or 120 minutes, with 60 minutes the most popular. Every format is interactive; the longer formats add more practice, discussion and action planning."),
        ("Can you deliver it onsite, virtually or in a hybrid format?", "Yes. We deliver at your workplace or an arranged venue in India, as a live virtual session, or as a hybrid session that brings onsite and online participants together."),
        ("Can the content be customised for our organisation?", "Yes. We tailor the session to your business objectives, your audience's level, examples from your industry, real scenarios from your workplace, and the session length and interaction level you choose."),
        ("What is the ideal group size, and can you run multiple sessions?", "We run the talk for small teams and large groups, onsite or virtual. Smaller groups allow more practice, and for larger teams we can run several sessions so every group stays interactive. Tell us your numbers and we will suggest a schedule."),
        ("Can you deliver outside Delhi, Mumbai and Bengaluru?", f"Yes. We deliver across India, including {', '.join(cities[:-1])} and {cities[-1]}, subject to logistics. Live virtual sessions reach teams anywhere in India."),
        ("How far in advance should we book?", "As early as you can, especially for onsite sessions, specific dates or sessions outside the main cities. Send an enquiry with your preferred dates and we will confirm availability."),
        ("How do we request a proposal?", 'Use the enquiry form below or email <a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>, and tell us your team size, preferred format and session length. We will reply within 1 working day with a recommended setup.')]
def faq(i, q, a):
    return f'<details class="lt-faq c-{["k", "t", "c", "a"][(i - 1) % 4]}" name="lt-faq"><summary><span class="lt-num">{i}</span><span class="lt-faq__q">{q}</span>{I("chev")}</summary><div class="lt-faq__a"><p>{a}</p></div></details>'
H.append(f'''<section id="lt-faq" class="lt-section lt-s1">
<div class="lt-wrap">
{head("Frequently asked questions", "Questions Indian Organisations Ask Before Booking", "Quick answers about the talk, delivery options, customisation, group sizes and how to book.")}
<div class="lt-faqs"><div class="lt-faqcol">{"".join(faq(i + 1, q, a) for i, (q, a) in enumerate(faqs[:5]))}</div><div class="lt-faqcol">{"".join(faq(i + 6, q, a) for i, (q, a) in enumerate(faqs[5:]))}</div></div>
</div></section>''')

# 13 CONTACT (decision 4: full heading + intro + 3 promises)
prom = [("bolt", "t", "Fast Response", "We reply within 1 business day."), ("users", "c", "No Obligation", "Ask questions and explore options at your own pace."),
        ("gear", "a", "Tailored Solution", "We suggest the right format and approach for your team.")]
help_ = [("laptop", "Delivery format", "Onsite, virtual or hybrid"), ("calendar", "Scheduling", "Dates, times and multiple sessions"), ("sliders", "Customisation", "Goals, examples and situations")]
H.append(f'''<section id="lt-contact" class="lt-section lt-s2">
<div class="lt-wrap">
{head("Get in touch", "Tell Us What Your Team Needs", "Share a few details about your team and goals, and we will come back to you with a tailored recommendation.", scene("IMG-09", "gateway", ("tower", "tower")))}
<div class="lt-ct">
<div class="lt-card lt-form"><div class="lt-ctop c-k">{ic("pencil")}<h3>Enquiry Form</h3><i></i></div>
[forminator_form id="{FORM_ID}"]
<p class="lt-privacy">{I("lock")}<span>We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</span></p></div>
<aside class="lt-card lt-side"><div class="lt-ctop c-k">{ic("handshake")}<h3>We're Here to Help</h3></div>
<ul class="lt-prom">{"".join(f'<li class="c-{c}">{ic(n)}<span><b>{t}</b>{d}</span></li>' for n, c, t, d in prom)}</ul>
<div class="lt-adv"><h4>We can advise on</h4><ul class="lt-hlp">{"".join(f'<li>{I(n)}<span><b>{t}</b>{d}</span></li>' for n, t, d in help_)}</ul></div>
<div class="lt-direct"><h4>Get in Touch Directly</h4><ul class="lt-dir"><li class="c-t">{ic("globe", "lt-ic--sm")}<span>Website{ext(SITE + "/", "india.knowlesti.com")}</span></li><li class="c-c">{ic("mail", "lt-ic--sm")}<span>Enquiries<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></span></li><li class="c-a">{ic("call", "lt-ic--sm")}<span>Phone<a href="tel:+6567146663">+65 6714 6663</a></span></li></ul></div></aside>
</div></div></section>''')

# FOOTER (shared/rules/footer.md; URLs from DOMAIN.md: only filled pages and hub tabs, most category pages are blank)
quick = [("Home", SITE + "/"), ("Corporate Training Courses", COURSES), ("Lunch Talks", HUB)] + ([("Customized Training", CUSTOM)] if CUSTOM else []) + [
         ("About Us", SITE + "/about-us/"), ("Contact Us", CONTACT)]
cats = [("Leadership Training", SITE + "/leadership-training-courses-in-india/"), ("Communication Skills", COURSES + S.tab("Communication")),
        ("Customer Service", COURSES + S.tab("Customer Service")), ("Soft Skills", SITE + "/interpersonal-communication-skills-training-courses-workshops-in-india/"),
        ("Problem Solving", COURSES + S.tab("Problem Solving & Decision Making")), ("Teamwork and Collaboration", COURSES + S.tab("Teamwork")),
        ("Personal Development", COURSES + S.tab("Personal Development")), ("Conflict Resolution", COURSES + S.tab("Conflict Resolution"))]
H.append(f'''<footer id="lt-footer" class="lt-footer"><div class="lt-wrap"><div class="lt-fgrid">
<div class="lt-fcol"><div class="lt-logo"><img src="{UP}2021/02/Knowles-Training-Institute-India-logo.png" alt="Knowles Training Institute India logo" width="56" height="56" loading="lazy"><div><b>KNOWLES</b><span>Training Institute India</span></div></div>
<p>Empowering organisations in India with world-class corporate training solutions that build skills, drive performance and support business growth.</p>
<h3 class="lt-fol">Follow Us</h3><div class="lt-social"><a href="https://www.linkedin.com/company/knowles-training-institute/mycompany/" target="_blank" rel="noopener" aria-label="LinkedIn">{I("linkedin")}</a><a href="https://www.facebook.com/KnowlesTrainingInstitute" target="_blank" rel="noopener" aria-label="Facebook">{I("facebook")}</a></div></div>
<div class="lt-fcol"><h3>Quick Links</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in quick)}</ul></div>
<div class="lt-fcol"><h3>Course Categories</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in cats)}<li>{ext(COURSES, "View All Categories &rarr;", "lt-more")}</li></ul></div>
<div class="lt-fcol lt-fcon"><h3>Contact Us</h3><ul>
<li>{I("mail")}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>
<li>{I("globe")}{ext(SITE + "/", "india.knowlesti.com")}</li>
<li>{I("pin")}<span>Training delivered across India, onsite or online</span></li>
<li>{I("clock")}<span>We reply in less than 1 working day</span></li>
<li>{ext(CONTACT, "Send an Enquiry &rarr;", "lt-more")}</li></ul></div>
</div></div><div class="lt-fbar">© {YEAR} Knowles Training Institute India. All rights reserved.</div></footer>''')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Hind:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,600;6..72,700&display=swap" rel="stylesheet">\n')
n = ks.write_page(OUT, "lt", CSS, H, ks.base_js("lt"), FONTS)
print(f"{OUT}: {n} bytes")
