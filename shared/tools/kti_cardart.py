"""SVG Style D card art: one flat topic icon on a drawn backdrop, the banner of a card (written 2026-12-03).

The user's two references (shared/rules/reference/svg-style-d-hills.png and svg-style-d-city.png, 2026-12-03) and the
rules: shared/rules/svg-style-guide.md → Style D. Every product's builder can use it.

The 40 icons here are a REFERENCE for the style, not the icon set to use (user, 2026-12-03): draw each card's icon for
its own topic in this style (a function f(g, g2, d) → SVG markup in a 100×100 box, in the page's builder) and pass it in
place of a name. Use a library icon as it is only when it truly fits that card; `pick_icon` only suggests a starting
point.


    import kti_cardart as ca
    pal = ca.palette("#0A4D5C", "#F35C46")             # deep backdrop colour + ground accent (from DESIGN.md)
    ca.svg("chess", pal, "hills")                      # the inline <svg> alone (a library icon, by name)
    ca.svg(my_icon, pal, "hills")                      # …or the page's own icon: my_icon(g, g2, d) → markup
    ca.banner("chess", pal, "hills", tag="Strategic")  # <div class="kca"> svg + the category pill (HTML text)
    ca.css(".lt-page")                                 # the banner and pill CSS, scoped to the page wrapper
    ca.pick_icon("Time Management for Busy Professionals")   # → "hourglass" (a suggestion to look at)

Scenes: "hills" (rolling hills, dot columns, clouds), "city" (building silhouettes, a ground wave) and "waves"
(abstract rings and waves: no scenery, for pages that keep design rule U22 strictly).
Icons are drawn in a 100×100 box in three colours: g (the glyph, white or cream), g2 (a pale second tone) and d (cut-outs
and details, the deep backdrop colour). Text never goes inside the SVG: the pill and the card words stay HTML.

  python3 -I shared/tools/kti_cardart.py gallery <out.html> [deep ground [glyph]]   every icon on every scene
  python3 -I shared/tools/kti_cardart.py icons                                      the icon names
"""
import colorsys, html, math, sys, zlib

W, H = 360, 150                    # banner viewBox (2.4 : 1); the SVG fills any box with xMidYMid slice
ICON_BOX = 88                      # the icon's size in the banner
ICON_Y = 14                         # top of the icon box (its foot sits on the far ground)


# ---------------------------------------------------------------- colours
def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _hex(rgb):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(c * 255))) for c in rgb)


def mix(a, b, t):
    """t of the way from colour a to colour b."""
    ra, rb = _rgb(a), _rgb(b)
    return _hex(tuple(x + (y - x) * t for x, y in zip(ra, rb)))


def _hls(h, dl=0.0, ds=0.0, l=None, s=None):
    hh, ll, ss = colorsys.rgb_to_hls(*_rgb(h))
    ll = l if l is not None else ll + dl
    ss = s if s is not None else ss + ds
    return _hex(colorsys.hls_to_rgb(hh, max(0, min(1, ll)), max(0, min(1, ss))))


def palette(deep, ground=None, glyph="#FFFFFF", glyph2=None):
    """The banner colours from two domain colours: `deep` (the backdrop, a dark band colour of the page) and `ground`
    (the front hills / wave: an accent such as the page's coral or a bright tint of `deep`; default: a vivid `deep`).
    `glyph` is the icon colour (white, or a warm cream #F3ECE0 on warm grounds) and `glyph2` its pale second tone."""
    ground = ground or _hls(deep, dl=0.16, ds=0.25)
    return {
        "sky": _hls(deep, dl=-0.04), "sky2": _hls(deep, dl=0.05),
        "far": _hls(deep, dl=0.035), "mid": _hls(deep, dl=0.09, ds=-0.05),
        "near": ground, "near2": mix(ground, deep, 0.25),
        "dots": mix(ground, deep, 0.35), "cloud": _hls(deep, dl=0.07),
        "window": _hls(deep, dl=0.12),
        "g": glyph, "g2": glyph2 or mix(ground, "#FFFFFF", 0.55), "d": _hls(deep, dl=-0.02),
        "tagdot": ground,
    }


# The two reference looks (2026-12-03), measured from the images.
PRESETS = {
    "forest-ember": dict(palette("#2B6152", "#B6532F", "#F3ECE0", "#E2C49A"), sky="#24584A", sky2="#2E6656",
                         mid="#3B7A5F", near="#B6532F", near2="#9D5132", d="#2B6152"),
    "violet-city": dict(palette("#3D2F7B", "#6432C0", "#FFFFFF", "#B893F9"), sky="#2F3062", sky2="#4C3195",
                        far="#3A2F6E", near="#6432C0", near2="#5831AB", d="#3D2F7B"),
}


# ---------------------------------------------------------------- drawing helpers
def _f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def star(cx, cy, R, r, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        a = math.radians(rot + i * 180 / n)
        rr = R if i % 2 == 0 else r
        pts.append(f"{_f(cx + rr * math.cos(a))},{_f(cy + rr * math.sin(a))}")
    return " ".join(pts)


def gear(cx, cy, R, teeth, col, hole, hole_col, depth=None, rot=0):
    """A gear: `teeth` square teeth, outer radius R, a hole of radius `hole`."""
    depth = depth or R * 0.22
    r_in = R - depth
    pts, step = [], 360 / teeth
    for i in range(teeth):
        a0 = rot + i * step
        for ang, rad in ((a0 - step * 0.30, r_in), (a0 - step * 0.20, R), (a0 + step * 0.20, R),
                         (a0 + step * 0.30, r_in)):
            t = math.radians(ang)
            pts.append(f"{_f(cx + rad * math.cos(t))},{_f(cy + rad * math.sin(t))}")
    return (f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="{col}" stroke-width="2" '
            f'stroke-linejoin="round"/><circle cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(hole)}" fill="{hole_col}"/>')


def arc_arrow(cx, cy, r, a0, a1, w, col, head=None):
    """A circular arrow from angle a0 to a1 (degrees, clockwise on screen), arrowhead at a1."""
    head = head or w * 1.9
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    x0, y0 = p(a0)
    x1, y1 = p(a1 - (head * 0.55) / r * 180 / math.pi)
    large = 1 if (a1 - a0) % 360 > 180 else 0
    tx, ty = -math.sin(math.radians(a1)), math.cos(math.radians(a1))     # tangent
    nx, ny = -ty, tx
    ex, ey = p(a1)
    tip = (ex + tx * head * 0.6, ey + ty * head * 0.6)
    b1 = (ex - tx * head * 0.5 + nx * head * 0.75, ey - ty * head * 0.5 + ny * head * 0.75)
    b2 = (ex - tx * head * 0.5 - nx * head * 0.75, ey - ty * head * 0.5 - ny * head * 0.75)
    return (f'<path d="M{_f(x0)} {_f(y0)} A{_f(r)} {_f(r)} 0 {large} 1 {_f(x1)} {_f(y1)}" fill="none" stroke="{col}" '
            f'stroke-width="{_f(w)}" stroke-linecap="round"/>'
            f'<polygon points="{_f(tip[0])},{_f(tip[1])} {_f(b1[0])},{_f(b1[1])} {_f(b2[0])},{_f(b2[1])}" '
            f'fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')


def sparks(x, y, col, s=1.0):
    """The three short 'idea' strokes of the references, fanning up-right from (x, y)."""
    L = [((0, 0), (4, -9)), ((7, 6), (15, 1)), ((9, 15), (18, 15))]
    return "".join(f'<line x1="{_f(x + a[0] * s)}" y1="{_f(y + a[1] * s)}" x2="{_f(x + b[0] * s)}" '
                   f'y2="{_f(y + b[1] * s)}" stroke="{col}" stroke-width="{_f(3.2 * s)}" stroke-linecap="round"/>'
                   for a, b in L)


# ---------------------------------------------------------------- icons (100×100; g glyph · g2 second tone · d detail)
def _i_chess(g, g2, d):
    pawn = lambda x: (f'<rect x="{x-9}" y="84" width="18" height="8" rx="2" fill="{g2}"/>'
                      f'<path d="M{x-5} 84 L{x-2.5} 66 H{x+2.5} L{x+5} 84 Z" fill="{g2}"/>'
                      f'<rect x="{x-7}" y="62" width="14" height="5" rx="2" fill="{g2}"/>'
                      f'<circle cx="{x}" cy="55" r="7" fill="{g2}"/>')
    return (pawn(20) + pawn(80) +
            f'<rect x="33" y="84" width="34" height="8" rx="2" fill="{g}"/>'
            f'<path d="M39 84 L44 48 H56 L61 84 Z" fill="{g}"/>'
            f'<rect x="37" y="42" width="26" height="7" rx="2" fill="{g}"/>'
            f'<path d="M40 42 Q40 29 50 29 Q60 29 60 42 Z" fill="{g}"/>'
            f'<rect x="48" y="12" width="4" height="18" rx="1" fill="{g}"/>'
            f'<rect x="43" y="17" width="14" height="4" rx="1" fill="{g}"/>' + sparks(68, 18, g))


def _i_trophy(g, g2, d):
    return (f'<path d="M30 28 H18 Q15 28 15 32 Q15 46 32 49 M70 28 H82 Q85 28 85 32 Q85 46 68 49" fill="none" '
            f'stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M27 16 H73 V38 Q73 62 50 62 Q27 62 27 38 Z" fill="{g}"/>'
            f'<rect x="45" y="60" width="10" height="14" fill="{g}"/>'
            f'<rect x="35" y="72" width="30" height="7" rx="2" fill="{g}"/>'
            f'<rect x="30" y="79" width="40" height="13" rx="3" fill="{g2}"/>'
            f'<polygon points="{star(50, 38, 11, 4.6)}" fill="{d}"/>')


def _i_cycle(g, g2, d):
    return (arc_arrow(50, 52, 36, 165, 290, 7, g2) + arc_arrow(50, 52, 36, 345, 470, 7, g2) +
            gear(50, 52, 20, 8, g, 7, d))


def _i_heart(g, g2, d):
    return (f'<path d="M50 90 C22 70 7 54 7 34 C7 19 18 9 31 9 C40 9 46 14 50 21 C54 14 60 9 69 9 C82 9 93 19 93 34 '
            f'C93 54 78 70 50 90 Z" fill="{g}"/>'
            f'<polyline points="15,47 34,47 40,37 48,60 56,32 62,47 85,47" fill="none" stroke="{d}" stroke-width="5" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def _i_shield_alert(g, g2, d):
    return (f'<path d="M50 6 L85 19 V45 C85 68 70 84 50 94 C30 84 15 68 15 45 V19 Z" fill="{g}"/>'
            f'<rect x="44.5" y="26" width="11" height="36" rx="5.5" fill="{d}"/><circle cx="50" cy="74" r="6.5" '
            f'fill="{d}"/>')


def _i_shield_check(g, g2, d):
    return (f'<path d="M50 6 L85 19 V45 C85 68 70 84 50 94 C30 84 15 68 15 45 V19 Z" fill="{g}"/>'
            f'<polyline points="33,50 45,62 68,37" fill="none" stroke="{d}" stroke-width="8" stroke-linecap="round" '
            f'stroke-linejoin="round"/>')


def _i_chat(g, g2, d):
    return (f'<rect x="42" y="40" width="50" height="36" rx="12" fill="{g2}"/>'
            f'<path d="M76 74 L86 88 L66 75 Z" fill="{g2}"/>'
            f'<rect x="6" y="16" width="58" height="42" rx="13" fill="{g}"/>'
            f'<path d="M18 55 L13 70 L33 57 Z" fill="{g}"/>'
            f'<circle cx="21" cy="37" r="5" fill="{d}"/><circle cx="35" cy="37" r="5" fill="{d}"/>'
            f'<circle cx="49" cy="37" r="5" fill="{d}"/>' + sparks(74, 16, g, 0.9))


def _i_hourglass(g, g2, d):
    return (f'<path d="M28 15 H72 C72 36 57 43 57 50 C57 57 72 64 72 85 H28 C28 64 43 57 43 50 C43 43 28 36 28 15 Z" '
            f'fill="{g}"/>'
            f'<path d="M37 26 H63 Q59 38 50 44 Q41 38 37 26 Z" fill="{g2}"/>'
            f'<path d="M50 60 Q61 66 64 80 H36 Q39 66 50 60 Z" fill="{g2}"/>'
            f'<rect x="21" y="7" width="58" height="9" rx="4.5" fill="{g}"/>'
            f'<rect x="21" y="84" width="58" height="9" rx="4.5" fill="{g}"/>')


def _i_bulb(g, g2, d):
    return (f'<path d="M50 8 A29 29 0 0 1 67 61 Q62 65 62 72 H38 Q38 65 33 61 A29 29 0 0 1 50 8 Z" fill="{g}"/>'
            f'<polyline points="41,47 50,36 59,47" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" '
            f'stroke-linejoin="round"/>'
            f'<rect x="37" y="75" width="26" height="6" rx="3" fill="{g2}"/>'
            f'<rect x="39" y="83" width="22" height="6" rx="3" fill="{g2}"/>'
            f'<rect x="44" y="91" width="12" height="5" rx="2.5" fill="{g2}"/>' + sparks(76, 14, g, 0.9))


def _i_monitor(g, g2, d):
    return (f'<rect x="7" y="12" width="86" height="60" rx="7" fill="{g}"/>'
            f'<rect x="14" y="19" width="72" height="46" rx="3" fill="{d}"/>'
            f'<path d="M37 32 L28 42 L37 52 M63 32 L72 42 L63 52 M55 29 L45 55" fill="none" stroke="{g}" '
            f'stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="44" y="72" width="12" height="11" fill="{g}"/>'
            f'<rect x="29" y="83" width="42" height="8" rx="3" fill="{g2}"/>')


def _i_gears(g, g2, d):
    return gear(38, 60, 30, 9, g, 10, d) + gear(76, 26, 17, 8, g2, 5.5, d, rot=10)


def _i_target(g, g2, d):
    return (f'<circle cx="44" cy="56" r="38" fill="{g}"/><circle cx="44" cy="56" r="28" fill="{d}"/>'
            f'<circle cx="44" cy="56" r="18" fill="{g}"/><circle cx="44" cy="56" r="8" fill="{d}"/>'
            f'<line x1="46" y1="54" x2="84" y2="16" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M80 9 L82 18 L91 20 L96 11 L89 4 Z" fill="{g2}"/>')


def _i_chart(g, g2, d):
    return (f'<rect x="12" y="62" width="18" height="28" rx="3" fill="{g}"/>'
            f'<rect x="37" y="48" width="18" height="42" rx="3" fill="{g}"/>'
            f'<rect x="62" y="34" width="18" height="56" rx="3" fill="{g}"/>'
            f'<polyline points="9,50 33,32 50,40 80,14" fill="none" stroke="{g2}" stroke-width="5.5" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polygon points="70,10 88,7 85,25" fill="{g2}" stroke="{g2}" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="6" y="90" width="88" height="5" rx="2.5" fill="{g2}"/>')


def _i_people(g, g2, d):
    return (f'<circle cx="21" cy="40" r="10" fill="{g2}"/><path d="M4 88 Q4 56 21 56 Q38 56 38 88 Z" fill="{g2}"/>'
            f'<circle cx="79" cy="40" r="10" fill="{g2}"/><path d="M62 88 Q62 56 79 56 Q96 56 96 88 Z" fill="{g2}"/>'
            f'<circle cx="50" cy="30" r="13" fill="{g}" stroke="{d}" stroke-width="3"/>'
            f'<path d="M27 90 Q27 50 50 50 Q73 50 73 90 Z" fill="{g}" stroke="{d}" stroke-width="3"/>')


def _i_megaphone(g, g2, d):
    return (f'<path d="M26 60 L33 86 H43 L38 62 Z" fill="{g2}"/>'
            f'<rect x="8" y="38" width="16" height="24" rx="4" fill="{g2}"/>'
            f'<path d="M22 38 L60 20 V80 L22 62 Z" fill="{g}"/>'
            f'<rect x="58" y="15" width="9" height="70" rx="4.5" fill="{g}"/>'
            f'<path d="M77 38 Q82 50 77 62 M85 29 Q95 50 85 71" fill="none" stroke="{g}" stroke-width="4.5" '
            f'stroke-linecap="round"/>')


def _i_compass(g, g2, d):
    ticks = "".join(f'<rect x="48" y="14" width="4" height="8" rx="2" fill="{g}" transform="rotate({a} 50 50)"/>'
                    for a in (0, 90, 180, 270))
    return (f'<circle cx="50" cy="50" r="42" fill="{g}"/><circle cx="50" cy="50" r="33" fill="{d}"/>' + ticks +
            f'<polygon points="50,24 59,50 41,50" fill="{g2}"/><polygon points="41,50 59,50 50,76" fill="{g}"/>'
            f'<circle cx="50" cy="50" r="5" fill="{d}"/>')


def _i_summit(g, g2, d):
    return (f'<polygon points="42,92 70,48 98,92" fill="{g2}"/>'
            f'<polygon points="2,92 36,32 70,92" fill="{g}"/>'
            f'<polygon points="36,32 44,46 39,43 34,48 29,44" fill="{d}" opacity=".35"/>'
            f'<line x1="36" y1="33" x2="36" y2="6" stroke="{g}" stroke-width="3" stroke-linecap="round"/>'
            f'<polygon points="37,6 58,11 37,17" fill="{g2}"/>')


def _i_mic(g, g2, d):
    return (f'<path d="M27 44 Q27 70 50 70 Q73 70 73 44" fill="none" stroke="{g2}" stroke-width="5.5" '
            f'stroke-linecap="round"/>'
            f'<rect x="47" y="69" width="6" height="15" fill="{g2}"/>'
            f'<rect x="33" y="84" width="34" height="7" rx="3.5" fill="{g2}"/>'
            f'<rect x="35" y="6" width="30" height="54" rx="15" fill="{g}"/>'
            f'<path d="M42 22 H58 M42 31 H58 M42 40 H58" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
            + sparks(76, 16, g, 0.85))


def _i_book(g, g2, d):
    lines = "".join(f'<path d="M{x0} {y} Q{(x0+x1)/2} {y-3} {x1} {y+1}" fill="none" stroke="{d}" stroke-width="3" '
                    f'stroke-linecap="round" opacity=".55"/>' for x0, x1 in ((18, 41), (59, 82)) for y in (38, 50, 62))
    return (f'<path d="M50 26 Q32 15 8 19 V82 Q32 78 50 89 Z" fill="{g}"/>'
            f'<path d="M50 26 Q68 15 92 19 V82 Q68 78 50 89 Z" fill="{g}"/>'
            f'<path d="M50 27 V88" stroke="{d}" stroke-width="3"/>' + lines +
            f'<path d="M68 12 H78 V36 L73 31 L68 36 Z" fill="{g2}"/>')


def _i_lock(g, g2, d):
    return (f'<path d="M30 46 V33 Q30 11 50 11 Q70 11 70 33 V46" fill="none" stroke="{g2}" stroke-width="9"/>'
            f'<rect x="18" y="42" width="64" height="50" rx="10" fill="{g}"/>'
            f'<circle cx="50" cy="61" r="7.5" fill="{d}"/><rect x="46.5" y="62" width="7" height="17" rx="3" '
            f'fill="{d}"/>')


def _i_mindset(g, g2, d):
    return (f'<path d="M30 94 V76 Q12 66 12 44 Q12 10 48 8 Q80 8 86 38 L92 53 Q94 58 87 58 H83 V69 Q83 78 73 78 '
            f'H63 V94 Z" fill="{g}"/>' + gear(46, 41, 17, 8, g2, 6, d))


def _i_puzzle(g, g2, d):
    knob = lambda x, y, c: f'<circle cx="{x}" cy="{y}" r="7.5" fill="{c}" stroke="{d}" stroke-width="3"/>'
    return (f'<rect x="10" y="10" width="39" height="39" rx="5" fill="{g}"/>'
            f'<rect x="51" y="10" width="39" height="39" rx="5" fill="{g2}"/>'
            f'<rect x="10" y="51" width="39" height="39" rx="5" fill="{g2}"/>'
            f'<rect x="51" y="51" width="39" height="39" rx="5" fill="{g}"/>' +
            knob(50, 29, g) + knob(70, 50, g2) + knob(50, 71, g) + knob(30, 50, g2))


def _i_rocket(g, g2, d):
    return (f'<path d="M40 68 Q50 98 60 68 Z" fill="{g2}" opacity=".9"/>'
            f'<path d="M31 46 L15 70 H32 Z M69 46 L85 70 H68 Z" fill="{g2}"/>'
            f'<path d="M50 5 Q73 24 70 64 H30 Q27 24 50 5 Z" fill="{g}"/>'
            f'<circle cx="50" cy="34" r="9" fill="{d}"/><circle cx="50" cy="34" r="4" fill="{g2}"/>'
            f'<rect x="37" y="62" width="26" height="7" rx="2" fill="{g2}"/>')


def _i_clipboard(g, g2, d):
    return (f'<rect x="17" y="13" width="66" height="81" rx="7" fill="{g}"/>'
            f'<rect x="35" y="6" width="30" height="16" rx="5" fill="{g2}"/>'
            f'<polyline points="31,55 45,69 70,40" fill="none" stroke="{d}" stroke-width="8" stroke-linecap="round" '
            f'stroke-linejoin="round"/>')


def _i_calendar(g, g2, d):
    cells = "".join(f'<rect x="{x}" y="{y}" width="12" height="10" rx="2" fill="{d}"/>'
                    for y in (46, 60, 74) for x in (24, 44, 64) if (x, y) != (64, 74))
    return (f'<rect x="11" y="18" width="78" height="74" rx="8" fill="{g}"/>'
            f'<path d="M11 36 V26 Q11 18 19 18 H81 Q89 18 89 26 V36 Z" fill="{g2}"/>'
            f'<rect x="27" y="9" width="8" height="19" rx="4" fill="{d}"/>'
            f'<rect x="65" y="9" width="8" height="19" rx="4" fill="{d}"/>' + cells +
            f'<polyline points="63,79 68,84 77,74" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" '
            f'stroke-linejoin="round"/>')


def _i_scales(g, g2, d):
    return (f'<path d="M20 26 L9 57 M20 26 L31 57 M80 26 L69 57 M80 26 L91 57" stroke="{g}" stroke-width="2.5"/>'
            f'<path d="M5 57 H35 Q35 70 20 70 Q5 70 5 57 Z M65 57 H95 Q95 70 80 70 Q65 70 65 57 Z" fill="{g2}"/>'
            f'<rect x="47" y="16" width="6" height="70" fill="{g}"/>'
            f'<rect x="14" y="21" width="72" height="7" rx="3.5" fill="{g}"/>'
            f'<circle cx="50" cy="15" r="6.5" fill="{g}"/>'
            f'<rect x="30" y="84" width="40" height="8" rx="4" fill="{g}"/>')


def _i_globe(g, g2, d):
    s = f'fill="none" stroke="{d}" stroke-width="3.5"'
    return (f'<circle cx="50" cy="50" r="42" fill="{g}"/>'
            f'<ellipse cx="50" cy="50" rx="17" ry="42" {s}/><path d="M50 8 V92 M8 50 H92 M15 29 H85 M15 71 H85" {s}/>'
            f'<path d="M73 13 Q96 22 95 43" fill="none" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>')


def _i_coins(g, g2, d):
    stack = "".join(f'<rect x="6" y="{y}" width="34" height="11" rx="5.5" fill="{g2}" stroke="{d}" '
                    f'stroke-width="2.5"/>' for y in (82, 71, 60))
    return (stack + f'<circle cx="62" cy="48" r="32" fill="{g}"/><circle cx="62" cy="48" r="24" fill="none" '
            f'stroke="{d}" stroke-width="3"/>'
            f'<path d="M71 37 Q67 32 61 32 Q52 32 52 39 Q52 46 62 48 Q72 50 72 57 Q72 64 62 64 Q54 64 51 59 M62 26 V70" '
            f'fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')


def _i_star(g, g2, d):
    return (f'<polygon points="{star(50, 54, 42, 18)}" fill="{g}" stroke="{g}" stroke-width="4" '
            f'stroke-linejoin="round"/>'
            f'<polygon points="{star(86, 14, 9, 3, 4, -90)}" fill="{g2}"/>'
            f'<polygon points="{star(13, 22, 7, 2.5, 4, -90)}" fill="{g2}"/>')


def _i_plant(g, g2, d):
    return (f'<path d="M50 62 V30" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M50 48 Q29 49 20 28 Q44 22 50 48 Z" fill="{g}"/>'
            f'<path d="M50 36 Q61 12 82 12 Q83 38 50 36 Z" fill="{g}"/>'
            f'<path d="M31 66 H69 L63 93 H37 Z" fill="{g2}"/>'
            f'<rect x="26" y="58" width="48" height="10" rx="4" fill="{g2}"/>')


def _i_crown(g, g2, d):
    return (f'<path d="M12 34 L31 54 L50 22 L69 54 L88 34 L80 76 H20 Z" fill="{g}" stroke="{g}" stroke-width="3" '
            f'stroke-linejoin="round"/>'
            f'<circle cx="12" cy="31" r="6" fill="{g2}"/><circle cx="50" cy="18" r="7" fill="{g2}"/>'
            f'<circle cx="88" cy="31" r="6" fill="{g2}"/><circle cx="50" cy="60" r="6.5" fill="{d}"/>'
            f'<rect x="18" y="80" width="64" height="11" rx="4" fill="{g2}"/>')


def _i_headset(g, g2, d):
    return (f'<path d="M18 58 V48 Q18 12 50 12 Q82 12 82 48 V58" fill="none" stroke="{g}" stroke-width="7"/>'
            f'<rect x="9" y="46" width="21" height="34" rx="9" fill="{g}"/>'
            f'<rect x="70" y="46" width="21" height="34" rx="9" fill="{g}"/>'
            f'<path d="M80 79 Q80 91 62 91 H56" fill="none" stroke="{g2}" stroke-width="4.5" stroke-linecap="round"/>'
            f'<rect x="42" y="85" width="16" height="11" rx="5.5" fill="{g2}"/>')


def _i_pie(g, g2, d):
    return (f'<path d="M45 55 V16 A39 39 0 1 0 84 55 Z" fill="{g}"/>'
            f'<path d="M53 47 V8 A39 39 0 0 1 92 47 Z" fill="{g2}"/>'
            f'<circle cx="45" cy="55" r="13" fill="{d}"/>')


def _i_pen(g, g2, d):
    lines = "".join(f'<rect x="22" y="{y}" width="{w}" height="4" rx="2" fill="{d}" opacity=".55"/>'
                    for y, w in ((24, 34), (35, 28), (46, 32), (57, 20)))
    return (f'<rect x="12" y="10" width="58" height="82" rx="7" fill="{g}"/>' + lines +
            f'<g transform="rotate(38 74 56)"><rect x="67" y="14" width="14" height="58" rx="3" fill="{g2}" '
            f'stroke="{d}" stroke-width="3"/><polygon points="67,72 81,72 74,88" fill="{g2}" stroke="{d}" '
            f'stroke-width="3" stroke-linejoin="round"/><rect x="67" y="14" width="14" height="10" rx="3" '
            f'fill="{g}" stroke="{d}" stroke-width="3"/></g>')


def _i_envelope(g, g2, d):
    return (f'<rect x="7" y="24" width="86" height="60" rx="8" fill="{g}"/>'
            f'<polyline points="12,29 50,59 88,29" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" '
            f'stroke-linejoin="round"/>'
            f'<circle cx="86" cy="22" r="11" fill="{g2}" stroke="{d}" stroke-width="3"/>')


def _i_network(g, g2, d):
    nodes = [(18, 22), (84, 20), (12, 70), (88, 72), (50, 92)]
    edges = "".join(f'<line x1="50" y1="50" x2="{x}" y2="{y}" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
                    for x, y in nodes)
    ring = (f'<path d="M18 22 L84 20 L88 72 L50 92 L12 70 Z" fill="none" stroke="{g2}" stroke-width="2.5" '
            f'stroke-dasharray="3 6" stroke-linecap="round"/>')
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{g}"/>' for x, y in nodes)
    return (ring + edges + dots + f'<circle cx="50" cy="50" r="17" fill="{g}"/>'
            f'<circle cx="50" cy="50" r="7" fill="{d}"/>')


def _i_cap(g, g2, d):
    return (f'<path d="M24 46 V68 Q50 84 76 68 V46 L50 58 Z" fill="{g2}"/>'
            f'<polygon points="50,14 95,35 50,56 5,35" fill="{g}" stroke="{g}" stroke-width="3" '
            f'stroke-linejoin="round"/>'
            f'<path d="M50 35 L84 41 V64" fill="none" stroke="{g2}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<rect x="80" y="62" width="8" height="14" rx="3" fill="{g2}"/>')


def _i_board(g, g2, d):
    return (f'<path d="M30 66 L21 93 M70 66 L79 93 M50 66 V86" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="8" y="10" width="84" height="58" rx="5" fill="{g}"/>'
            f'<rect x="15" y="17" width="70" height="44" rx="2" fill="{d}"/>'
            f'<rect x="25" y="41" width="10" height="13" rx="2" fill="{g2}"/>'
            f'<rect x="40" y="33" width="10" height="21" rx="2" fill="{g2}"/>'
            f'<rect x="55" y="25" width="10" height="29" rx="2" fill="{g}"/>'
            f'<rect x="70" y="35" width="7" height="19" rx="2" fill="{g2}"/>')


def _i_clock(g, g2, d):
    ticks = "".join(f'<rect x="48" y="15" width="4" height="7" rx="2" fill="{d}" transform="rotate({a} 50 52)"/>'
                    for a in range(0, 360, 30))
    return (f'<rect x="38" y="4" width="24" height="8" rx="4" fill="{g2}"/>'
            f'<circle cx="50" cy="52" r="42" fill="{g}"/>' + ticks +
            f'<path d="M50 52 V28 M50 52 L67 62" stroke="{d}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="50" cy="52" r="6" fill="{g2}" stroke="{d}" stroke-width="3"/>')


def _i_handshake(g, g2, d):
    return (f'<path d="M4 40 L22 30 L34 58 L18 66 Z" fill="{g2}"/><path d="M96 40 L78 30 L66 58 L82 66 Z" fill="{g2}"/>'
            f'<path d="M24 36 Q40 26 52 32 L74 34 L84 58 Q76 70 64 74 L44 76 Q34 74 28 62 Z" fill="{g}"/>'
            f'<path d="M50 33 L38 46 Q42 52 50 48 L60 42 L74 56" fill="none" stroke="{d}" stroke-width="3.5" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M40 70 L33 63 M50 74 L41 64 M60 72 L51 62" stroke="{d}" stroke-width="3" '
            f'stroke-linecap="round"/>')


ICONS = {n[3:].replace("_", "-"): f for n, f in sorted(globals().items()) if n.startswith("_i_")}

# keyword → icon; the first match in the title wins (lower case, whole title searched)
KEYWORDS = [
    ("cyber", "lock"), ("password", "lock"), ("data privacy", "lock"), ("phishing", "lock"),
    ("artificial intelligence", "network"), ("ai ", "network"), (" ai", "network"), ("chatgpt", "network"),
    ("digital", "monitor"), ("technolog", "monitor"), ("excel", "pie"), ("data", "pie"), ("analytic", "pie"),
    ("emotional", "heart"), ("wellbeing", "heart"), ("well-being", "heart"), ("stress", "heart"),
    ("mental", "heart"), ("resilien", "plant"), ("crisis", "shield-alert"), ("risk", "shield-alert"),
    ("safety", "shield-check"), ("complian", "shield-check"), ("ethic", "scales"), ("negotiat", "handshake"),
    ("conflict", "scales"), ("change", "cycle"), ("agil", "cycle"), ("strateg", "chess"), ("decision", "chess"),
    ("critical think", "bulb"), ("creativ", "bulb"), ("innovat", "rocket"), ("design think", "bulb"),
    ("problem", "puzzle"), ("time", "hourglass"), ("productiv", "clock"), ("planning", "calendar"),
    ("project", "clipboard"), ("present", "board"), ("public speak", "mic"), ("speak", "mic"),
    ("communicat", "chat"), ("listen", "chat"), ("feedback", "chat"), ("email", "envelope"),
    ("writing", "pen"), ("report", "pen"), ("customer", "headset"), ("service", "headset"),
    ("sales", "target"), ("goal", "target"), ("marketing", "megaphone"), ("brand", "megaphone"),
    ("financ", "coins"), ("budget", "coins"), ("account", "coins"), ("performance", "chart"), ("growth", "chart"),
    ("team", "people"), ("collaborat", "people"), ("interpersonal", "people"), ("diversity", "globe"),
    ("cultur", "globe"), ("global", "globe"), ("coach", "trophy"), ("motivat", "trophy"), ("excellen", "star"),
    ("leader", "crown"), ("manag", "compass"), ("supervis", "compass"), ("mindset", "mindset"),
    ("personal develop", "plant"), ("career", "summit"), ("success", "summit"), ("learn", "book"),
    ("train", "cap"), ("skill", "cap"),
]


def pick_icon(title, default="star"):
    """A suggestion only: the library icon nearest a talk / course / topic title (KEYWORDS), `default` when nothing
    matches. Look at it as a guide; draw the card's own icon when the suggestion does not fit the topic exactly."""
    t = f" {title.lower()} "
    for k, icon in KEYWORDS:
        if k in t:
            return icon
    return default


# ---------------------------------------------------------------- scenes
def _clouds(p, uid):
    c = p["cloud"]
    one = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><circle cx="0" cy="0" r="9"/>'
                           f'<circle cx="11" cy="-4" r="11"/><circle cx="23" cy="1" r="8"/>'
                           f'<rect x="-6" y="0" width="34" height="9" rx="4.5"/></g>')
    return one(300, 34, 1.0) + one(18, 62, 0.75)


def _dot_columns(p, uid, y0=62, rows=6):
    """Two 3-dot-wide columns at the left and right edges (one SVG pattern, not 36 circles)."""
    pat = (f'<pattern id="{uid}d" width="8" height="8" patternUnits="userSpaceOnUse" x="8" y="{y0}">'
           f'<circle cx="4" cy="4" r="1.8" fill="{p["dots"]}"/></pattern>')
    return (f'<defs>{pat}</defs><g fill="url(#{uid}d)" opacity=".85"><rect x="8" y="{y0}" width="24" '
            f'height="{rows * 8}"/><rect x="328" y="{y0}" width="24" height="{rows * 8}"/></g>')


def _stripes():
    return ('<g fill="#FFFFFF" opacity=".035"><rect y="30" width="360" height="14"/>'
            '<rect y="58" width="360" height="22"/><rect y="94" width="360" height="10"/></g>')


def _scene_hills(p, uid):
    return (_stripes() + _clouds(p, uid) + _dot_columns(p, uid) +
            f'<path d="M0 112 C40 98 80 96 128 106 C170 115 205 102 250 100 C300 98 330 104 360 108 V150 H0 Z" '
            f'fill="{p["mid"]}"/>'
            f'<path d="M0 124 C50 114 90 120 140 128 C190 136 230 116 290 118 C320 119 340 123 360 126 V150 H0 Z" '
            f'fill="{p["near2"]}"/>'
            f'<path d="M0 138 C60 126 110 132 170 136 C230 140 280 126 360 132 V150 H0 Z" fill="{p["near"]}"/>')


def _building(x, w, h, p):
    top = 128 - h
    win = []
    for yy in range(top + 8, 120, 10):
        for xx in range(x + 5, x + w - 6, 9):
            win.append(f'<rect x="{xx}" y="{yy}" width="4" height="4"/>')
    return (f'<rect x="{x}" y="{top}" width="{w}" height="{h + 30}" fill="{p["far"]}"/>'
            f'<g fill="{p["window"]}" opacity=".7">{"".join(win)}</g>')


def _scene_city(p, uid):
    left = [(0, 26, 64), (24, 30, 46), (52, 22, 74), (72, 30, 40), (100, 18, 30)]
    right = [(248, 20, 34), (266, 30, 58), (294, 22, 80), (314, 26, 44), (338, 24, 66)]
    b = "".join(_building(x, w, h, p) for x, w, h in left + right)
    return (_stripes() + _clouds(p, uid) + b +
            f'<path d="M0 128 C70 118 120 126 180 128 C240 130 290 116 360 122 V150 H0 Z" fill="{p["near2"]}"/>'
            f'<path d="M0 138 C80 128 140 136 200 138 C260 140 300 130 360 134 V150 H0 Z" fill="{p["near"]}"/>')


def _scene_waves(p, uid):
    rings = "".join(f'<circle cx="180" cy="62" r="{r}" fill="none" stroke="#FFFFFF" stroke-width="1.5" '
                    f'opacity="{o}"/>' for r, o in ((58, .07), (84, .05), (112, .035), (142, .025)))
    return (rings + _dot_columns(p, uid, 24, 5) +
            f'<path d="M0 120 C60 108 120 128 180 122 C240 116 300 106 360 116 V150 H0 Z" fill="{p["mid"]}"/>'
            f'<path d="M0 134 C70 124 130 140 200 134 C260 128 310 126 360 132 V150 H0 Z" fill="{p["near"]}"/>')


SCENES = {"hills": _scene_hills, "city": _scene_city, "waves": _scene_waves}


# ---------------------------------------------------------------- output
def _icon(icon):
    """A library icon by name, or the page's own icon: a function f(g, g2, d) → markup in a 100×100 box."""
    if callable(icon):
        return icon
    if icon not in ICONS:
        raise KeyError(f"no library icon '{icon}' (draw the page's own and pass the function): {', '.join(ICONS)}")
    return ICONS[icon]


def svg(icon, pal, scene="hills", uid=None, label=None):
    """The banner as one inline <svg> (decorative: aria-hidden unless a `label` is given).
    `icon`: a library icon's name or the page's own icon function (see the module notes)."""
    draw = _icon(icon)
    p = pal if isinstance(pal, dict) else PRESETS[pal]
    key = icon if isinstance(icon, str) else draw(p["g"], p["g2"], p["d"])
    uid = uid or "kca%x" % (zlib.crc32(f"{key}|{scene}|{sorted(p.items())}".encode()) & 0xFFFFFF)
    s = ICON_BOX / 100
    x = (W - ICON_BOX) / 2
    aria = f'role="img" aria-label="{html.escape(label)}"' if label else 'aria-hidden="true" focusable="false"'
    return (f'<svg class="kca-art" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" {aria} '
            f'xmlns="http://www.w3.org/2000/svg">'
            f'<defs><linearGradient id="{uid}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["sky"]}"/>'
            f'<stop offset="1" stop-color="{p["sky2"]}"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#{uid}s)"/>' + SCENES[scene](p, uid) +
            f'<g transform="translate({_f(x)} {ICON_Y}) scale({_f(s)})">{draw(p["g"], p["g2"], p["d"])}</g>'
            '</svg>')


def banner(icon, pal, scene="hills", tag=None, tag_icon=None):
    """The card's banner: the SVG plus the category pill (real HTML text) at the top left."""
    p = pal if isinstance(pal, dict) else PRESETS[pal]
    pill = ""
    if tag:
        dot = (f'<svg viewBox="0 0 100 100" aria-hidden="true">{_icon(tag_icon)(p["d"], p["tagdot"], p["g"])}</svg>'
               if tag_icon else "")
        pill = f'<span class="kca-tag"><i style="--kca-dot:{p["tagdot"]}">{dot}</i>{html.escape(tag)}</span>'
    return f'<div class="kca">{svg(icon, p, scene)}{pill}</div>'


def css(scope=""):
    """Banner + pill CSS, scoped to the page wrapper (e.g. ".lt-page"). The card itself is styled by its builder."""
    s = f"{scope} " if scope else ""
    return (f"{s}.kca{{position:relative;overflow:hidden;aspect-ratio:12/5;line-height:0}}"
            f"{s}.kca-art{{display:block;width:100%;height:100%}}"
            f"{s}.kca-tag{{position:absolute;top:10px;left:10px;display:inline-flex;align-items:center;gap:6px;"
            f"padding:4px 11px 4px 5px;border-radius:999px;background:rgba(255,255,255,.62);"
            f"border:1px solid rgba(255,255,255,.75);font-size:12px;font-weight:600;line-height:1.3;color:#1E2230;"
            f"-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}}"
            f"{s}.kca-tag i{{display:inline-grid;place-items:center;width:18px;height:18px;border-radius:50%;"
            f"background:color-mix(in srgb,var(--kca-dot) 28%,#fff)}}"
            f"{s}.kca-tag i svg{{width:12px;height:12px}}")


# ---------------------------------------------------------------- gallery (a check page, not for the site)
SAMPLES = [("Effective Workplace Communication", "Communication"), ("Time Management for Busy Professionals",
           "Productivity"), ("Critical Thinking and Problem-Solving", "Productivity"),
           ("Emotional Intelligence for Teams", "Mindset & Teamwork"), ("Cybersecurity Awareness", "Technology"),
           ("AI Tools for Workplace Productivity", "Technology")]


def gallery(pals):
    """A check page: six sample cards per look (as the references), then every icon on every look."""
    out = []
    for name, (pal, scene) in pals.items():
        out.append(f'<h2>{html.escape(name)} · {scene}</h2><div class="grid big">')
        for title, tag in SAMPLES:
            icon = pick_icon(title)
            out.append(f'<article class="card">{banner(icon, pal, scene, tag=tag, tag_icon=icon)}<div class="body">'
                       f'<h3>{html.escape(title)}</h3><p>One plain line on what the talk covers, wrapping onto a '
                       f'second line in the card.</p><span class="more">View talk</span></div></article>')
        out.append('</div><div class="grid">')
        for icon in ICONS:
            kw = ", ".join(k.strip() for k, v in KEYWORDS if v == icon) or "(no keyword)"
            out.append(f'<figure>{svg(icon, pal, scene)}<figcaption><b>{icon}</b> {html.escape(kw)}</figcaption>'
                       '</figure>')
        out.append("</div>")
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" '
            'content="width=device-width,initial-scale=1"><title>SVG Style D gallery</title><style>'
            '*{box-sizing:border-box;min-width:0}body{font:16px/1.5 system-ui,sans-serif;margin:0;padding:24px '
            'max(4vw,16px);background:#F6F6F8;color:#1E2230}h1{font-size:32px;line-height:1.1;margin:8px 0 4px}'
            '.lede{margin:0 0 8px;color:#5A5F70;max-width:70ch}'
            'h2{font-size:18px;margin:36px 0 14px}.grid{display:grid;grid-template-columns:repeat(auto-fill,'
            'minmax(min(100%,220px),1fr));gap:14px;margin-bottom:14px}.grid.big{grid-template-columns:repeat(auto-fill,'
            'minmax(min(100%,320px),1fr));gap:20px}.card{background:#fff;border:1px solid #E4E4EC;border-radius:14px;'
            'overflow:hidden;transition:transform .2s,box-shadow .2s}.card:hover{transform:translateY(-3px);'
            'box-shadow:0 10px 24px rgba(30,34,48,.12)}.body{padding:14px 18px 18px}h3{margin:0 0 6px;font-size:17px;'
            'line-height:1.3}p{margin:0 0 10px;font-size:14px;color:#5A5F70}.more{color:#E5533D;font-weight:600;'
            'font-size:14px}figure{margin:0;background:#fff;border:1px solid #E4E4EC;border-radius:10px;overflow:hidden}'
            'figure svg{display:block;width:100%;height:auto}figcaption{padding:6px 10px;font-size:13px;color:#5A5F70}'
            'figcaption b{color:#1E2230;margin-right:4px}@media(prefers-reduced-motion:reduce){.card{transition:none}}'
            + css() + '</style></head><body><h1>SVG Style D: card art</h1><p class="lede">One flat topic icon on a '
            'drawn backdrop, for the cards of every product. Built by shared/tools/kti_cardart.py. These icons are '
            'a reference for the style, not the set to use: each page draws its own icons for its own topics. '
            'Each icon is shown with the title keywords that suggest it.</p>' + "".join(out) + '</body></html>')


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["icons"]:
        print(" ".join(ICONS))
    elif a[:1] == ["gallery"] and len(a) >= 2:
        if len(a) >= 4:
            p = palette(a[2], a[3], *(a[4:5] or ["#FFFFFF"]))
            pals = {"custom": (p, "hills"), "custom ": (p, "city"), "custom  ": (p, "waves")}
        else:
            pals = {"forest-ember": ("forest-ember", "hills"), "violet-city": ("violet-city", "city"),
                    "palette('#0A4D5C', '#F35C46')": (palette("#0A4D5C", "#F35C46"), "waves")}
        open(a[1], "w", encoding="utf-8").write(gallery(pals))
        print(f"{a[1]}: {len(ICONS)} icons × {len(pals)} looks")
    else:
        print(__doc__)
