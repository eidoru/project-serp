"""SVG Style D card art: one flat topic icon on a drawn backdrop, the banner of a card (written 2026-12-03).

The user's two references (shared/rules/reference/svg-style-d-hills.png and svg-style-d-city.png, 2026-12-03) and the
rules: shared/rules/svg-style-guide.md → Style D. Every product's builder can use it.

The 209 icons here (set 5: 53 Greek subjects in kti_greek.py, 2026-12-14; set 1: 40, ten of them redrawn from the reference cards; set 2: 36, drawn independently of
them; set 3: 40, independent of the references and of sets 1-2; set 4: 40, new subjects again, with its own palettes
in PRESETS4) are a REFERENCE for the style, not the icon set to use (user, 2026-12-03): draw each card's icon for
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

  python3 -I shared/tools/kti_cardart.py export                                     rebuild shared/icons/ (run after
                                                                                    any icon change, then commit it)
  python3 -I shared/tools/kti_cardart.py gallery <out.html> [deep ground [glyph]]   a gallery in a domain's colours
  python3 -I shared/tools/kti_cardart.py icons                                      the icon names

The shared copy for every product: shared/icons/ (svg/<name>.svg, icons.json, gallery.html, README.md).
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


# ---------------------------------------------------------------- icons, set 2 (2026-12-03): independent of the
# user's reference cards (no chess, trophy, arrows-and-gear, heart, shield, bubbles, hourglass, bulb, screen, gears)
def crescent(cx, cy, R, ox, oy, r):
    """The part of circle (cx, cy, R) outside circle (ox, oy, r), as a path (the two circles must cross)."""
    dx, dy = ox - cx, oy - cy
    dd = math.hypot(dx, dy)
    a = (R * R - r * r + dd * dd) / (2 * dd)
    h = math.sqrt(max(R * R - a * a, 0))
    mx, my = cx + a * dx / dd, cy + a * dy / dd
    p1 = (mx + h * dy / dd, my - h * dx / dd)
    p2 = (mx - h * dy / dd, my + h * dx / dd)
    return (f"M{_f(p1[0])} {_f(p1[1])} A{_f(R)} {_f(R)} 0 1 0 {_f(p2[0])} {_f(p2[1])} "
            f"A{_f(r)} {_f(r)} 0 0 1 {_f(p1[0])} {_f(p1[1])} Z")


def _i_key(g, g2, d):
    return (f'<g transform="rotate(-32 50 50)"><rect x="38" y="44" width="56" height="12" rx="4" fill="{g}"/>'
            f'<rect x="72" y="55" width="9" height="16" rx="2" fill="{g2}"/>'
            f'<rect x="84" y="55" width="8" height="11" rx="2" fill="{g2}"/>'
            f'<circle cx="24" cy="50" r="21" fill="{g}"/><circle cx="24" cy="50" r="9" fill="{d}"/>'
            f'<circle cx="24" cy="50" r="15" fill="none" stroke="{g2}" stroke-width="2.5" stroke-dasharray="2 4.5" '
            f'stroke-linecap="round"/></g>')


def _i_anchor(g, g2, d):
    return (f'<circle cx="50" cy="14" r="8" fill="none" stroke="{g}" stroke-width="6"/>'
            f'<rect x="45" y="22" width="10" height="64" rx="3" fill="{g}"/>'
            f'<path d="M18 58 Q20 88 50 90 Q80 88 82 58" fill="none" stroke="{g}" stroke-width="8" '
            f'stroke-linecap="round"/>'
            f'<polygon points="8,64 18,46 28,64" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<polygon points="72,64 82,46 92,64" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="28" y="32" width="44" height="9" rx="4.5" fill="{g2}"/>')


def _i_lighthouse(g, g2, d):
    return (f'<polygon points="61,27 97,15 97,41" fill="{g2}" opacity=".5"/>'
            f'<polygon points="39,27 3,15 3,41" fill="{g2}" opacity=".5"/>'
            f'<path d="M38 40 H62 L68 90 H32 Z" fill="{g}"/>'
            f'<polygon points="36.3,54 63.7,54 64.6,62 35.4,62" fill="{g2}"/>'
            f'<polygon points="34.4,71 65.6,71 66.5,79 33.5,79" fill="{g2}"/>'
            f'<rect x="39" y="20" width="22" height="16" rx="2" fill="{d}"/><circle cx="50" cy="28" r="5" fill="{g2}"/>'
            f'<polygon points="34,21 50,8 66,21" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="32" y="35" width="36" height="6" rx="2" fill="{g}"/>'
            f'<path d="M45 90 V82 Q45 77 50 77 Q55 77 55 82 V90 Z" fill="{d}"/>'
            f'<rect x="22" y="88" width="56" height="7" rx="3.5" fill="{g2}"/>')


def _i_magnifier(g, g2, d):
    return (f'<line x1="64" y1="64" x2="88" y2="88" stroke="{g}" stroke-width="13" stroke-linecap="round"/>'
            f'<line x1="61" y1="61" x2="67" y2="67" stroke="{g2}" stroke-width="15"/>'
            f'<circle cx="42" cy="42" r="32" fill="{g}"/><circle cx="42" cy="42" r="24" fill="{d}"/>'
            f'<rect x="27" y="44" width="7" height="12" rx="2" fill="{g2}"/>'
            f'<rect x="38" y="36" width="7" height="20" rx="2" fill="{g2}"/>'
            f'<rect x="49" y="28" width="7" height="28" rx="2" fill="{g}"/>')


def _i_paper_plane(g, g2, d):
    return (f'<path d="M4 88 Q18 72 34 78" fill="none" stroke="{g}" stroke-width="3" stroke-dasharray="4 6" '
            f'stroke-linecap="round" opacity=".8"/>'
            f'<polygon points="6,46 94,10 40,58" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<polygon points="40,58 94,10 64,88" fill="{g2}" stroke="{g2}" stroke-width="3" stroke-linejoin="round"/>'
            f'<polygon points="40,58 46,80 56,67" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>')


def _i_ladder(g, g2, d):
    rungs = "".join(f'<rect x="30" y="{y}" width="32" height="7" rx="2" fill="{g2}"/>' for y in (22, 40, 58, 76))
    return (rungs + f'<rect x="22" y="8" width="9" height="88" rx="3" fill="{g}"/>'
            f'<rect x="61" y="8" width="9" height="88" rx="3" fill="{g}"/>'
            f'<path d="M86 62 V26" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<polygon points="78,30 86,17 94,30" fill="{g2}" stroke="{g2}" stroke-width="3" stroke-linejoin="round"/>')


def _i_signpost(g, g2, d):
    return (f'<rect x="46" y="12" width="8" height="80" rx="2" fill="{g}"/>'
            f'<rect x="32" y="88" width="36" height="7" rx="3.5" fill="{g2}"/>'
            f'<path d="M16 18 H76 L88 29 L76 40 H16 Z" fill="{g}" stroke="{g}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M84 48 H24 L12 59 L24 70 H84 Z" fill="{g2}" stroke="{g2}" stroke-width="4" '
            f'stroke-linejoin="round"/>'
            f'<path d="M26 29 H64 M36 59 H74" stroke="{d}" stroke-width="3.5" stroke-linecap="round" opacity=".55"/>'
            f'<circle cx="50" cy="11" r="5" fill="{g}"/>')


def _i_funnel(g, g2, d):
    return (f'<path d="M10 20 H90 L58 56 V80 L42 88 V56 Z" fill="{g}" stroke="{g}" stroke-width="3" '
            f'stroke-linejoin="round"/>'
            f'<rect x="6" y="10" width="88" height="12" rx="6" fill="{g2}"/>'
            f'<path d="M24 34 H76 M36 47 H64" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M50 90 Q56 96 50 100 Q44 96 50 90 Z" fill="{g2}"/>'
            f'<circle cx="30" cy="5" r="3.5" fill="{g2}"/><circle cx="52" cy="3" r="3" fill="{g2}"/>'
            f'<circle cx="72" cy="6" r="3.5" fill="{g2}"/>')


def _i_briefcase(g, g2, d):
    return (f'<path d="M36 26 V18 Q36 12 42 12 H58 Q64 12 64 18 V26" fill="none" stroke="{g2}" stroke-width="6"/>'
            f'<rect x="8" y="24" width="84" height="64" rx="9" fill="{g}"/>'
            f'<path d="M8 52 H92" stroke="{d}" stroke-width="3"/>'
            f'<rect x="41" y="44" width="18" height="16" rx="3" fill="{g2}" stroke="{d}" stroke-width="2.5"/>')


def _i_id_badge(g, g2, d):
    return (f'<path d="M28 2 L50 20 L72 2" fill="none" stroke="{g2}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="20" y="24" width="60" height="72" rx="9" fill="{g}"/>'
            f'<rect x="41" y="17" width="18" height="12" rx="3" fill="{g2}" stroke="{d}" stroke-width="2.5"/>'
            f'<circle cx="50" cy="49" r="10" fill="{d}"/>'
            f'<path d="M33 78 Q33 62 50 62 Q67 62 67 78 Z" fill="{d}"/>'
            f'<rect x="32" y="84" width="36" height="5" rx="2.5" fill="{g2}"/>')


def _i_org_chart(g, g2, d):
    boxes = "".join(f'<rect x="{x}" y="60" width="26" height="24" rx="6" fill="{g}"/>'
                    f'<circle cx="{x + 13}" cy="72" r="5" fill="{d}"/>' for x in (5, 37, 69))
    return (f'<path d="M50 32 V46 M18 46 H82 M18 46 V60 M50 46 V60 M82 46 V60" fill="none" stroke="{g2}" '
            f'stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="34" y="6" width="32" height="28" rx="7" fill="{g}"/><circle cx="50" cy="20" r="6" fill="{d}"/>'
            + boxes)


def _i_medal(g, g2, d):
    return (f'<polygon points="26,4 44,4 58,44 40,44" fill="{g2}"/>'
            f'<polygon points="74,4 56,4 42,44 60,44" fill="{g}"/>'
            f'<circle cx="50" cy="66" r="28" fill="{g}"/>'
            f'<circle cx="50" cy="66" r="20" fill="none" stroke="{d}" stroke-width="3"/>'
            f'<polygon points="{star(50, 67, 12, 5)}" fill="{g2}" stroke="{g2}" stroke-width="2" '
            f'stroke-linejoin="round"/>')


def _i_thumbs_up(g, g2, d):
    return (f'<rect x="8" y="44" width="20" height="48" rx="5" fill="{g2}"/>'
            f'<path d="M32 46 L46 16 Q50 7 58 11 Q64 15 61 27 L57 42 H83 Q93 42 91 53 L85 84 Q83 92 73 92 H32 Z" '
            f'fill="{g}" stroke="{g}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M60 56 H86 M60 69 H84 M60 81 H81" stroke="{d}" stroke-width="3" stroke-linecap="round" '
            f'opacity=".5"/><circle cx="18" cy="82" r="3.5" fill="{d}"/>' + sparks(66, 14, g, 0.8))


def _i_umbrella(g, g2, d):
    return (f'<rect x="48" y="4" width="4" height="10" rx="2" fill="{g}"/>'
            f'<path d="M50 52 V82 Q50 92 41 92 Q33 92 33 84" fill="none" stroke="{g2}" stroke-width="6" '
            f'stroke-linecap="round"/>'
            f'<path d="M6 52 Q8 12 50 12 Q92 12 94 52 Q83 44 72 52 Q61 44 50 52 Q39 44 28 52 Q17 44 6 52 Z" '
            f'fill="{g}"/>'
            f'<path d="M50 13 Q38 28 28 51 M50 13 Q62 28 72 51" fill="none" stroke="{d}" stroke-width="2.5" '
            f'opacity=".5"/>')


def _i_battery(g, g2, d):
    cells = "".join(f'<rect x="{x}" y="38" width="12" height="26" rx="2.5" fill="{g2}"/>' for x in (18, 34, 50))
    return (f'<rect x="6" y="26" width="78" height="50" rx="9" fill="{g}"/>'
            f'<rect x="84" y="39" width="9" height="24" rx="3" fill="{g}"/>'
            f'<rect x="13" y="33" width="64" height="36" rx="5" fill="{d}"/>' + cells +
            f'<polygon points="58,10 46,24 54,24 48,36 62,20 54,20" fill="{g2}" stroke="{g2}" stroke-width="2" '
            f'stroke-linejoin="round" transform="translate(16 -6)"/>')


def _i_magnet(g, g2, d):
    return (f'<path d="M26 26 V50 Q26 76 50 76 Q74 76 74 50 V26" fill="none" stroke="{g}" stroke-width="20"/>'
            f'<rect x="16" y="8" width="20" height="20" rx="3" fill="{g2}"/>'
            f'<rect x="64" y="8" width="20" height="20" rx="3" fill="{g2}"/>'
            f'<path d="M30 92 Q50 100 70 92" fill="none" stroke="{g2}" stroke-width="4" stroke-linecap="round" '
            f'opacity=".8"/>'
            f'<path d="M6 40 Q2 54 8 68 M94 40 Q98 54 92 68" fill="none" stroke="{g}" stroke-width="3.5" '
            f'stroke-linecap="round" opacity=".7"/>')


def _i_telescope(g, g2, d):
    return (f'<path d="M50 52 L32 94 M50 52 L68 94 M50 52 V90" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<g transform="rotate(-24 50 46)"><rect x="14" y="37" width="62" height="18" rx="4" fill="{g}"/>'
            f'<rect x="5" y="40" width="11" height="12" rx="2" fill="{g2}"/>'
            f'<rect x="74" y="32" width="16" height="28" rx="4" fill="{g2}"/>'
            f'<rect x="40" y="37" width="5" height="18" fill="{d}" opacity=".6"/></g>'
            f'<circle cx="50" cy="52" r="5" fill="{g}"/>'
            f'<polygon points="{star(86, 82, 8, 2.6, 4)}" fill="{g}"/>'
            f'<polygon points="{star(14, 14, 6, 2, 4)}" fill="{g2}"/>')


def _i_map_pin(g, g2, d):
    return (f'<polygon points="6,32 34,22 66,32 94,22 94,84 66,94 34,84 6,94" fill="{g2}" stroke="{g2}" '
            f'stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M34 22 V84 M66 32 V94" stroke="{d}" stroke-width="2.5" opacity=".35"/>'
            f'<path d="M14 80 Q26 66 40 74 Q52 80 58 70" fill="none" stroke="{d}" stroke-width="3" '
            f'stroke-dasharray="4 5" stroke-linecap="round" opacity=".6"/>'
            f'<path d="M58 6 C44 6 36 16 36 28 C36 46 58 64 58 64 C58 64 80 46 80 28 C80 16 72 6 58 6 Z" fill="{g}"/>'
            f'<circle cx="58" cy="28" r="8" fill="{d}"/>')


def _i_cloud(g, g2, d):
    return (f'<g fill="{g}"><circle cx="30" cy="60" r="19"/><circle cx="54" cy="44" r="25"/>'
            f'<circle cx="76" cy="60" r="18"/><rect x="30" y="54" width="46" height="25"/></g>'
            f'<path d="M54 74 V50" stroke="{d}" stroke-width="7" stroke-linecap="round"/>'
            f'<polygon points="43,54 54,40 65,54" fill="{d}" stroke="{d}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M16 90 H40 M50 90 H62 M72 90 H86" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>')


def _i_smartphone(g, g2, d):
    return (f'<rect x="26" y="4" width="48" height="92" rx="10" fill="{g}"/>'
            f'<rect x="31" y="14" width="38" height="68" rx="3" fill="{d}"/>'
            f'<rect x="44" y="8" width="12" height="3" rx="1.5" fill="{d}"/><circle cx="50" cy="89" r="3.5" fill="{d}"/>'
            f'<rect x="35" y="20" width="22" height="10" rx="4" fill="{g2}"/>'
            f'<rect x="43" y="34" width="22" height="10" rx="4" fill="{g}"/>'
            f'<rect x="35" y="58" width="13" height="13" rx="3" fill="{g2}"/>'
            f'<rect x="52" y="58" width="13" height="13" rx="3" fill="{g2}"/>' + sparks(80, 10, g, 0.8))


def _i_robot(g, g2, d):
    return (f'<path d="M50 9 V20" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle cx="50" cy="8" r="5" fill="{g2}"/>'
            f'<rect x="8" y="36" width="10" height="20" rx="4" fill="{g2}"/>'
            f'<rect x="82" y="36" width="10" height="20" rx="4" fill="{g2}"/>'
            f'<path d="M28 96 Q28 76 50 76 Q72 76 72 96 Z" fill="{g2}"/>'
            f'<rect x="17" y="18" width="66" height="54" rx="15" fill="{g}"/>'
            f'<circle cx="36" cy="42" r="8" fill="{d}"/><circle cx="64" cy="42" r="8" fill="{d}"/>'
            f'<circle cx="38" cy="40" r="2.8" fill="{g2}"/><circle cx="66" cy="40" r="2.8" fill="{g2}"/>'
            f'<rect x="38" y="56" width="24" height="6" rx="3" fill="{d}"/>')


def _i_coffee(g, g2, d):
    steam = "".join(f'<path d="M{x} 28 Q{x - 6} 22 {x} 16 Q{x + 6} 10 {x} 4" fill="none" stroke="{g2}" '
                    f'stroke-width="4" stroke-linecap="round"/>' for x in (32, 46, 60))
    return (steam + f'<path d="M70 42 H76 Q88 42 88 54 Q88 66 74 66" fill="none" stroke="{g}" stroke-width="7"/>'
            f'<path d="M16 34 H72 V62 Q72 86 48 86 H40 Q16 86 16 62 Z" fill="{g}"/>'
            f'<rect x="16" y="44" width="56" height="10" fill="{g2}"/>'
            f'<rect x="6" y="86" width="84" height="8" rx="4" fill="{g2}"/>')


def _i_cloche(g, g2, d):
    return (f'<rect x="47" y="28" width="6" height="8" fill="{g}"/><circle cx="50" cy="26" r="6" fill="{g}"/>'
            f'<path d="M12 78 Q12 36 50 36 Q88 36 88 78 Z" fill="{g}"/>'
            f'<path d="M24 68 Q26 52 40 46" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" '
            f'opacity=".3"/>'
            f'<rect x="4" y="77" width="92" height="9" rx="4.5" fill="{g2}"/>' + sparks(74, 12, g, 0.85))


def _i_folder(g, g2, d):
    return (f'<path d="M8 22 Q8 16 14 16 H38 L46 24 H86 Q92 24 92 30 V80 Q92 86 86 86 H14 Q8 86 8 80 Z" '
            f'fill="{g2}"/>'
            f'<rect x="18" y="28" width="64" height="30" rx="3" fill="{g}" stroke="{d}" stroke-width="2.5"/>'
            f'<path d="M26 36 H58 M26 43 H50" stroke="{d}" stroke-width="3" stroke-linecap="round" opacity=".55"/>'
            f'<path d="M6 48 Q6 42 12 42 H88 Q94 42 94 48 L90 80 Q89 86 83 86 H17 Q11 86 10 80 Z" fill="{g}"/>'
            f'<rect x="40" y="56" width="20" height="6" rx="3" fill="{d}" opacity=".45"/>')


def _i_cube(g, g2, d):
    return (f'<polygon points="50,10 88,30 50,50 12,30" fill="{g}"/>'
            f'<polygon points="12,30 50,50 50,92 12,72" fill="{g2}"/>'
            f'<polygon points="88,30 50,50 50,92 88,72" fill="{mix(g, d, 0.22)}"/>'
            f'<path d="M50 50 V92 M12 30 L50 50 L88 30" fill="none" stroke="{d}" stroke-width="2.5" '
            f'stroke-linejoin="round"/>' + sparks(80, 6, g, 0.8))


def _i_infinity(g, g2, d):
    return (f'<path d="M50 50 C38 30 10 30 10 50 C10 70 38 70 50 50" fill="none" stroke="{g}" stroke-width="12" '
            f'stroke-linecap="round"/>'
            f'<path d="M50 50 C62 30 90 30 90 50 C90 70 62 70 50 50" fill="none" stroke="{g2}" stroke-width="12" '
            f'stroke-linecap="round"/>'
            f'<polygon points="{star(50, 18, 7, 2.4, 4)}" fill="{g}"/>'
            f'<polygon points="{star(50, 84, 5, 1.8, 4)}" fill="{g2}"/>')


def _i_balance(g, g2, d):
    stones = [(50, 84, 38, 11, g2), (50, 63, 28, 10, g), (50, 45, 19, 8, g2), (50, 30, 11, 7, g)]
    return ("".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" stroke="{d}" stroke-width="2.5"/>'
                    for x, y, rx, ry, c in stones) +
            f'<path d="M62 22 Q66 10 80 8 Q80 22 66 24 Z" fill="{g2}"/>'
            f'<polygon points="{star(18, 18, 7, 2.4, 4)}" fill="{g}"/>')


def _i_moon(g, g2, d):
    return (f'<path d="{crescent(46, 54, 38, 68, 36, 30)}" fill="{g}"/>'
            f'<polygon points="{star(78, 24, 9, 3, 4)}" fill="{g2}"/>'
            f'<polygon points="{star(90, 50, 5, 1.8, 4)}" fill="{g}"/>'
            f'<polygon points="{star(62, 8, 4.5, 1.6, 4)}" fill="{g2}"/>')


def _i_dumbbell(g, g2, d):
    return (f'<g transform="rotate(-22 50 50)"><rect x="24" y="46" width="52" height="8" rx="3" fill="{g2}"/>'
            f'<rect x="7" y="31" width="12" height="38" rx="4" fill="{g}"/>'
            f'<rect x="18" y="23" width="11" height="54" rx="4" fill="{g}" stroke="{d}" stroke-width="2"/>'
            f'<rect x="71" y="23" width="11" height="54" rx="4" fill="{g}" stroke="{d}" stroke-width="2"/>'
            f'<rect x="81" y="31" width="12" height="38" rx="4" fill="{g}"/></g>')


def _i_eye(g, g2, d):
    return (f'<path d="M4 50 Q50 2 96 50 Q50 98 4 50 Z" fill="{g}"/>'
            f'<circle cx="50" cy="50" r="21" fill="{g2}"/><circle cx="50" cy="50" r="10" fill="{d}"/>'
            f'<circle cx="57" cy="43" r="4.5" fill="{g}"/>'
            f'<path d="M22 20 L17 12 M50 12 V3 M78 20 L83 12" stroke="{g}" stroke-width="3.5" stroke-linecap="round"/>')


def _i_fingerprint(g, g2, d):
    rows = [("M42 62 Q42 50 50 50 Q58 50 58 62 Q58 76 52 86", g),
            ("M34 64 Q34 42 50 42 Q66 42 66 62 Q66 80 60 92", g2),
            ("M26 70 Q24 34 50 34 Q76 34 74 62 Q74 74 70 82", g),
            ("M20 56 Q24 26 50 26 Q76 26 80 50", g2),
            ("M28 16 Q50 6 72 16", g),
            ("M50 60 Q50 74 44 88", g2), ("M26 82 Q30 76 31 68", g2)]
    return "".join(f'<path d="{p}" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
                   for p, c in rows)


def _i_sticky_notes(g, g2, d):
    return (f'<rect x="8" y="14" width="46" height="46" rx="4" fill="{g2}" transform="rotate(-9 31 37)"/>'
            f'<rect x="38" y="34" width="50" height="50" rx="4" fill="{g}" transform="rotate(6 63 59)"/>'
            f'<path d="M50 54 H76 M49 64 H72 M48 74 H64" stroke="{d}" stroke-width="3.5" stroke-linecap="round" '
            f'opacity=".6" transform="rotate(6 63 59)"/>'
            f'<circle cx="64" cy="36" r="6" fill="{g2}" stroke="{d}" stroke-width="2.5"/>' + sparks(84, 10, g, 0.8))


def _i_hard_hat(g, g2, d):
    return (f'<path d="M14 70 Q14 26 50 24 Q86 26 86 70 Z" fill="{g}"/>'
            f'<path d="M43 25 Q50 21 57 25 V66 H43 Z" fill="{g2}"/>'
            f'<path d="M30 64 Q30 44 38 34 M70 64 Q70 44 62 34" fill="none" stroke="{d}" stroke-width="3" '
            f'stroke-linecap="round" opacity=".4"/>'
            f'<rect x="4" y="66" width="92" height="12" rx="6" fill="{g2}"/>')


def _i_first_aid(g, g2, d):
    return (f'<path d="M38 24 V16 Q38 11 43 11 H57 Q62 11 62 16 V24" fill="none" stroke="{g2}" stroke-width="6"/>'
            f'<rect x="8" y="22" width="84" height="68" rx="10" fill="{g}"/>'
            f'<rect x="8" y="22" width="84" height="12" rx="6" fill="{g2}"/>'
            f'<rect x="43" y="42" width="14" height="40" rx="3" fill="{d}"/>'
            f'<rect x="30" y="55" width="40" height="14" rx="3" fill="{d}"/>')


def _i_truck(g, g2, d):
    wheel = lambda x: (f'<circle cx="{x}" cy="78" r="11" fill="{g}" stroke="{d}" stroke-width="4"/>'
                       f'<circle cx="{x}" cy="78" r="3.5" fill="{d}"/>')
    return (f'<rect x="4" y="24" width="60" height="50" rx="5" fill="{g}"/>'
            f'<path d="M14 38 H46 M14 48 H36" stroke="{d}" stroke-width="3.5" stroke-linecap="round" opacity=".45"/>'
            f'<path d="M64 38 H80 L95 54 V74 H64 Z" fill="{g2}" stroke="{g2}" stroke-width="2" '
            f'stroke-linejoin="round"/>'
            f'<path d="M70 44 H78 L87 54 H70 Z" fill="{d}"/>' + wheel(24) + wheel(78))


def _i_price_tag(g, g2, d):
    return (f'<path d="M54 8 H92 V46 L48 92 L8 52 Z" fill="{g}" stroke="{g}" stroke-width="8" '
            f'stroke-linejoin="round"/>'
            f'<circle cx="76" cy="24" r="7" fill="{d}"/>'
            f'<path d="M76 24 Q90 2 99 9" fill="none" stroke="{g2}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="40" cy="50" r="6" fill="none" stroke="{d}" stroke-width="3.5"/>'
            f'<circle cx="58" cy="68" r="6" fill="none" stroke="{d}" stroke-width="3.5"/>'
            f'<path d="M62 44 L36 74" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')


# set 2's names, and the first set's icons that redraw the user's two reference cards (both 2026-12-03)
SET2 = ("anchor balance battery briefcase cloche cloud coffee cube dumbbell eye fingerprint first-aid folder funnel "
        "hard-hat id-badge infinity key ladder lighthouse magnet magnifier map-pin medal moon org-chart paper-plane "
        "price-tag robot signpost smartphone sticky-notes telescope thumbs-up truck umbrella").split()
FROM_REFERENCE = {"chess", "trophy", "cycle", "heart", "shield-alert", "chat", "hourglass", "bulb", "monitor", "gears"}


# ---------------------------------------------------------------- icons, set 3 (2026-12-03): independent of the
# reference cards and of sets 1-2 (new subjects only)
def _pt(cx, cy, r, a):
    t = math.radians(a)
    return cx + r * math.cos(t), cy + r * math.sin(t)


def _i_bridge(g, g2, d):
    hang = "".join(f'<line x1="{x}" y1="{y}" x2="{x}" y2="62" stroke="{g2}" stroke-width="2"/>'
                   for x, y in ((38, 30.5), (44, 34.6), (50, 36), (56, 34.6), (62, 30.5)))
    return (hang + f'<path d="M2 36 Q14 32 26 14 Q50 58 74 14 Q86 32 98 36" fill="none" stroke="{g2}" '
            f'stroke-width="3"/>'
            f'<rect x="21" y="10" width="10" height="76" rx="2" fill="{g}"/><rect x="69" y="10" width="10" '
            f'height="76" rx="2" fill="{g}"/>'
            f'<rect x="23.5" y="20" width="5" height="12" rx="2" fill="{d}"/><rect x="71.5" y="20" width="5" '
            f'height="12" rx="2" fill="{d}"/>'
            f'<rect x="2" y="60" width="96" height="9" rx="2" fill="{g}"/>'
            f'<path d="M8 84 Q16 79 24 84 Q32 89 40 84 M60 84 Q68 79 76 84 Q84 89 92 84" fill="none" '
            f'stroke="{g2}" stroke-width="3" stroke-linecap="round" opacity=".75"/>')


def _i_balloon(g, g2, d):
    return (f'<path d="M50 6 C24 6 14 24 14 40 C14 58 34 66 40 76 H60 C66 66 86 58 86 40 C86 24 76 6 50 6 Z" '
            f'fill="{g}"/>'
            f'<path d="M50 6 C38 18 36 52 44 76 H56 C64 52 62 18 50 6 Z" fill="{g2}"/>'
            f'<path d="M40 76 L43 85 M60 76 L57 85" stroke="{g}" stroke-width="2.5" stroke-linecap="round"/>'
            f'<rect x="40" y="84" width="20" height="12" rx="3" fill="{g2}"/>'
            f'<path d="M41 89 H59" stroke="{d}" stroke-width="2" opacity=".5"/>')


def _i_kite(g, g2, d):
    bow = lambda x, y: f'<polygon points="{x-6},{y-4} {x+6},{y+4} {x+6},{y-4} {x-6},{y+4}" fill="{g2}"/>'
    return (f'<path d="M50 74 C36 82 64 88 48 99" fill="none" stroke="{g}" stroke-width="2.5" '
            f'stroke-linecap="round"/>' + bow(45, 81) + bow(55, 91) +
            f'<polygon points="50,4 80,38 50,74 20,38" fill="{g}" stroke="{g}" stroke-width="3" '
            f'stroke-linejoin="round"/>'
            f'<polygon points="50,4 20,38 50,38" fill="{g2}"/><polygon points="50,38 80,38 50,74" fill="{g2}"/>'
            f'<path d="M50 5 V73 M21 38 H79" stroke="{d}" stroke-width="2.5"/>')


def _i_sailboat(g, g2, d):
    return (f'<rect x="48" y="4" width="4" height="70" fill="{g}"/>'
            f'<polygon points="52,4 63,7 52,11" fill="{g2}"/>'
            f'<polygon points="54,12 54,66 88,66" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<polygon points="46,20 46,66 18,66" fill="{g2}" stroke="{g2}" stroke-width="3" '
            f'stroke-linejoin="round"/>'
            f'<path d="M8 72 H92 L80 88 H20 Z" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M18 79 H82" stroke="{d}" stroke-width="3" opacity=".45"/>'
            f'<path d="M4 95 Q14 90 24 95 Q34 100 44 95 Q54 90 64 95 Q74 100 84 95 Q90 92 96 95" fill="none" '
            f'stroke="{g2}" stroke-width="3" stroke-linecap="round"/>')


def _i_tent(g, g2, d):
    return (f'<path d="M50 12 L44 4 M50 12 L56 4" stroke="{g}" stroke-width="3" stroke-linecap="round"/>'
            f'<polygon points="50,12 92,86 8,86" fill="{g}" stroke="{g}" stroke-width="4" stroke-linejoin="round"/>'
            f'<polygon points="50,42 66,86 34,86" fill="{d}"/><polygon points="50,42 34,86 45,86" fill="{g2}"/>'
            f'<rect x="2" y="86" width="96" height="7" rx="3.5" fill="{g2}"/>'
            f'<polygon points="{star(84, 20, 7, 2.4, 4)}" fill="{g2}"/>')


def _i_campfire(g, g2, d):
    log = lambda a: (f'<rect x="14" y="76" width="72" height="12" rx="6" fill="{g2}" stroke="{d}" '
                     f'stroke-width="2.5" transform="rotate({a} 50 82)"/>')
    return (log(16) + log(-16) +
            f'<path d="M50 8 C62 26 76 36 72 56 C70 70 60 78 50 78 C40 78 30 70 28 56 C26 42 38 36 40 22 '
            f'C46 32 48 36 50 40 C52 30 50 18 50 8 Z" fill="{g}"/>'
            f'<path d="M50 44 C58 52 62 58 60 66 C58 72 54 76 50 76 C46 76 42 72 41 66 C40 60 46 56 50 44 Z" '
            f'fill="{g2}"/>'
            f'<circle cx="72" cy="16" r="2.6" fill="{g2}"/><circle cx="28" cy="22" r="2.2" fill="{g2}"/>'
            f'<circle cx="80" cy="32" r="1.9" fill="{g}"/>')


def _i_palette(g, g2, d):
    return (f'<path d="M50 8 C76 8 94 26 94 48 C94 62 84 66 74 64 C64 62 58 68 60 78 C62 88 56 94 46 94 '
            f'C22 94 6 74 6 50 C6 26 26 8 50 8 Z" fill="{g}"/>'
            f'<circle cx="28" cy="36" r="7.5" fill="{g2}"/><circle cx="50" cy="24" r="7.5" fill="{d}"/>'
            f'<circle cx="73" cy="34" r="7.5" fill="{mix(g2, d, 0.45)}"/><circle cx="24" cy="60" r="7.5" '
            f'fill="{mix(g2, g, 0.5)}" stroke="{d}" stroke-width="2"/>'
            f'<ellipse cx="40" cy="76" rx="8" ry="6.5" fill="{d}"/>')


def _i_camera(g, g2, d):
    return (f'<path d="M32 30 L38 16 H62 L68 30 Z" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="13" y="20" width="13" height="8" rx="2" fill="{g2}"/>'
            f'<rect x="6" y="27" width="88" height="60" rx="10" fill="{g}"/>'
            f'<circle cx="50" cy="57" r="23" fill="{d}"/><circle cx="50" cy="57" r="16" fill="{g2}"/>'
            f'<circle cx="50" cy="57" r="8" fill="{d}"/><circle cx="55" cy="52" r="3" fill="{g}"/>'
            f'<rect x="74" y="35" width="12" height="8" rx="2" fill="{g2}"/>')


def _i_clapper(g, g2, d):
    def stripes(y0, y1):
        return "".join(f'<polygon points="{x},{y0} {x + 10},{y0} {x + 4},{y1} {x - 6},{y1}" fill="{d}"/>'
                       for x in (20, 40, 60, 80))
    return (f'<rect x="10" y="40" width="80" height="52" rx="6" fill="{g}"/>'
            f'<rect x="10" y="40" width="80" height="11" fill="{g2}"/>' + stripes(40, 51) +
            f'<g transform="rotate(-15 10 38)"><rect x="10" y="26" width="80" height="11" rx="2" fill="{g2}"/>'
            + stripes(26, 37) + '</g>'
            f'<circle cx="12" cy="40" r="4" fill="{d}"/>'
            f'<path d="M22 66 H62 M22 78 H48" stroke="{d}" stroke-width="3.5" stroke-linecap="round" opacity=".5"/>')


def _i_microscope(g, g2, d):
    return (f'<path d="M66 86 Q88 58 58 32" fill="none" stroke="{g}" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="28" y="62" width="44" height="7" rx="3" fill="{g2}"/>'
            f'<g transform="rotate(-25 46 36)"><rect x="39" y="12" width="14" height="44" rx="3" fill="{g}"/>'
            f'<rect x="41" y="4" width="10" height="10" rx="2" fill="{g2}"/>'
            f'<rect x="42" y="55" width="8" height="8" rx="1.5" fill="{g2}"/>'
            f'<rect x="39" y="26" width="14" height="5" fill="{d}" opacity=".5"/></g>'
            f'<circle cx="60" cy="38" r="6" fill="{g2}" stroke="{d}" stroke-width="2.5"/>'
            f'<rect x="16" y="86" width="68" height="9" rx="4" fill="{g2}"/>')


def _i_flask(g, g2, d):
    return (f'<path d="M37 8 H63 V15 H58 V38 L86 84 Q91 92 80 92 H20 Q9 92 14 84 L42 38 V15 H37 Z" fill="{g}" '
            f'stroke="{g}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M28 62 H72 L84 85 Q86 89 80 89 H20 Q14 89 16 85 Z" fill="{g2}"/>'
            f'<circle cx="42" cy="76" r="4" fill="{d}" opacity=".5"/><circle cx="58" cy="81" r="3" fill="{d}" '
            f'opacity=".5"/><circle cx="54" cy="70" r="2.5" fill="{d}" opacity=".5"/>'
            f'<path d="M58 22 H52 M58 30 H54" stroke="{d}" stroke-width="2.5" stroke-linecap="round" opacity=".45"/>'
            f'<circle cx="70" cy="18" r="4" fill="{g2}"/><circle cx="80" cy="8" r="3" fill="{g2}"/>')


def _i_stethoscope(g, g2, d):
    return (f'<path d="M28 9 V30 Q28 52 45 52 Q62 52 62 30 V9" fill="none" stroke="{g}" stroke-width="6" '
            f'stroke-linecap="round"/>'
            f'<path d="M45 52 V66 Q45 88 63 88 Q80 88 80 72 V64" fill="none" stroke="{g}" stroke-width="6" '
            f'stroke-linecap="round"/>'
            f'<circle cx="28" cy="8" r="5.5" fill="{g2}"/><circle cx="62" cy="8" r="5.5" fill="{g2}"/>'
            f'<circle cx="80" cy="52" r="13" fill="{g2}"/><circle cx="80" cy="52" r="6.5" fill="{d}"/>'
            f'<circle cx="80" cy="52" r="2.5" fill="{g}"/>')


def _i_capsule(g, g2, d):
    return (f'<g transform="rotate(-40 46 46)"><path d="M46 28 H30 Q12 28 12 46 Q12 64 30 64 H46 Z" fill="{g}"/>'
            f'<path d="M46 28 H62 Q80 28 80 46 Q80 64 62 64 H46 Z" fill="{g2}"/>'
            f'<path d="M57 36 H68" stroke="{g}" stroke-width="4" stroke-linecap="round" opacity=".7"/></g>'
            f'<circle cx="78" cy="80" r="13" fill="{g}"/><path d="M69 89 L87 71" stroke="{d}" stroke-width="3"/>'
            f'<polygon points="{star(84, 20, 7, 2.4, 4)}" fill="{g2}"/>')


def _i_wind_turbine(g, g2, d):
    blade = (f'<path d="M50 38 Q45 22 50 4 Q57 22 53 38 Z" fill="{g}"/>')
    blades = "".join(f'<g transform="rotate({a} 50 38)">{blade}</g>' for a in (0, 120, 240))
    return (f'<path d="M66 14 H86 M72 22 H94" stroke="{g2}" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
            f'<polygon points="47,40 53,40 57,92 43,92" fill="{g}"/>' + blades +
            f'<circle cx="50" cy="38" r="6" fill="{g2}" stroke="{d}" stroke-width="2"/>'
            f'<path d="M4 98 Q28 86 50 92 Q72 98 96 88 V100 H4 Z" fill="{g2}"/>')


def _i_water_drop(g, g2, d):
    return (f'<path d="M50 6 C50 6 18 44 18 64 C18 82 32 94 50 94 C68 94 82 82 82 64 C82 44 50 6 50 6 Z" '
            f'fill="{g}"/>'
            f'<path d="M34 62 Q33 75 44 81" fill="none" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M64 30 Q72 38 74 46" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round" '
            f'opacity=".25"/>'
            f'<polygon points="{star(84, 18, 7, 2.4, 4)}" fill="{g2}"/>'
            f'<polygon points="{star(16, 30, 5, 1.8, 4)}" fill="{g2}"/>')


def _i_sun(g, g2, d):
    rays = "".join(f'<rect x="46" y="3" width="8" height="16" rx="4" fill="{g2}" transform="rotate({a} 50 50)"/>'
                   for a in range(0, 360, 45))
    return (rays + f'<circle cx="50" cy="50" r="25" fill="{g}"/>'
            f'<circle cx="50" cy="50" r="17" fill="none" stroke="{d}" stroke-width="2.5" opacity=".25"/>')


def _i_hand_raised(g, g2, d):
    return (f'<path d="M14 22 Q8 31 12 41 M88 14 Q96 23 92 33" fill="none" stroke="{g2}" stroke-width="3.5" '
            f'stroke-linecap="round"/>'
            f'<rect x="31" y="16" width="11" height="44" rx="5.5" fill="{g}"/>'
            f'<rect x="44" y="9" width="11" height="50" rx="5.5" fill="{g}"/>'
            f'<rect x="57" y="13" width="11" height="46" rx="5.5" fill="{g}"/>'
            f'<rect x="70" y="24" width="10" height="36" rx="5" fill="{g}"/>'
            f'<rect x="24" y="44" width="11" height="32" rx="5.5" fill="{g}" transform="rotate(-35 32 74)"/>'
            f'<path d="M30 48 H80 V70 Q80 88 62 88 H48 Q30 88 30 72 Z" fill="{g}"/>'
            f'<rect x="38" y="86" width="38" height="12" rx="3" fill="{g2}"/>')


def _i_ballot(g, g2, d):
    return (f'<rect x="36" y="12" width="28" height="44" rx="2" fill="{g2}" transform="rotate(-6 50 34)"/>'
            f'<polyline points="42,32 47,38 56,26" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round" '
            f'stroke-linejoin="round" transform="rotate(-6 50 34)"/>'
            f'<rect x="12" y="46" width="76" height="46" rx="6" fill="{g}"/>'
            f'<rect x="28" y="51" width="44" height="6" rx="3" fill="{d}"/>'
            f'<rect x="34" y="66" width="32" height="14" rx="3" fill="{g2}"/>')


def _i_gavel(g, g2, d):
    return (f'<rect x="54" y="78" width="34" height="8" rx="3" fill="{g2}"/>'
            f'<rect x="48" y="85" width="46" height="10" rx="4" fill="{g}"/>'
            f'<g transform="rotate(40 46 40)"><rect x="43" y="48" width="7" height="46" rx="3.5" fill="{g2}"/>'
            f'<rect x="22" y="28" width="48" height="22" rx="6" fill="{g}"/>'
            f'<rect x="28" y="25" width="6" height="28" rx="2" fill="{g2}"/>'
            f'<rect x="58" y="25" width="6" height="28" rx="2" fill="{g2}"/></g>'
            f'<path d="M86 64 L93 58 M90 72 H98" stroke="{g}" stroke-width="3" stroke-linecap="round"/>')


def _i_bank(g, g2, d):
    cols = "".join(f'<rect x="{x}" y="40" width="13" height="42" rx="2" fill="{g2}"/>' for x in (15, 34, 53, 72))
    return (f'<polygon points="50,6 94,28 6,28" fill="{g}" stroke="{g}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="50" cy="19" r="5" fill="{d}"/>'
            f'<rect x="9" y="30" width="82" height="9" rx="2" fill="{g}"/>' + cols +
            f'<rect x="8" y="82" width="84" height="7" rx="2" fill="{g}"/>'
            f'<rect x="3" y="89" width="94" height="7" rx="3" fill="{g}"/>')


def _i_piggy_bank(g, g2, d):
    return (f'<circle cx="47" cy="17" r="9" fill="{g2}" stroke="{d}" stroke-width="2.5"/>'
            f'<path d="M14 56 Q5 52 9 44" fill="none" stroke="{g}" stroke-width="3" stroke-linecap="round"/>'
            f'<rect x="24" y="72" width="11" height="20" rx="3" fill="{g}"/>'
            f'<rect x="58" y="72" width="11" height="20" rx="3" fill="{g}"/>'
            f'<polygon points="62,40 70,22 78,42" fill="{g2}" stroke="{g2}" stroke-width="3" stroke-linejoin="round"/>'
            f'<ellipse cx="48" cy="58" rx="35" ry="26" fill="{g}"/>'
            f'<rect x="78" y="48" width="14" height="17" rx="5" fill="{g2}"/>'
            f'<circle cx="84" cy="54" r="1.8" fill="{d}"/><circle cx="84" cy="60" r="1.8" fill="{d}"/>'
            f'<circle cx="68" cy="50" r="3" fill="{d}"/><rect x="38" y="35" width="18" height="4" rx="2" fill="{d}"/>')


def _i_wallet(g, g2, d):
    return (f'<rect x="22" y="12" width="46" height="28" rx="3" fill="{g2}" transform="rotate(-8 45 26)"/>'
            f'<rect x="22" y="18" width="46" height="5" fill="{d}" opacity=".5" transform="rotate(-8 45 26)"/>'
            f'<rect x="8" y="30" width="84" height="60" rx="9" fill="{g}"/>'
            f'<path d="M60 46 H94 V74 H60 Q50 74 50 60 Q50 46 60 46 Z" fill="{g2}"/>'
            f'<circle cx="64" cy="60" r="4.5" fill="{d}"/>')


def _i_calculator(g, g2, d):
    keys = "".join(f'<rect x="{x}" y="{y}" width="13" height="9" rx="2.5" fill="{g2 if x == 62 else d}"/>'
                   for y in (41, 54, 67, 80) for x in (26, 44, 62))
    return (f'<rect x="18" y="6" width="64" height="88" rx="8" fill="{g}"/>'
            f'<rect x="26" y="14" width="48" height="20" rx="3" fill="{d}"/>'
            f'<rect x="48" y="20" width="20" height="8" rx="1.5" fill="{g2}"/>' + keys)


def _i_bell(g, g2, d):
    return (f'<path d="M12 26 Q7 36 12 46 M88 26 Q93 36 88 46" fill="none" stroke="{g2}" stroke-width="4" '
            f'stroke-linecap="round"/>'
            f'<circle cx="50" cy="82" r="8" fill="{g2}"/><circle cx="50" cy="10" r="5" fill="{g}"/>'
            f'<path d="M50 12 C32 12 24 28 24 44 V60 L14 74 H86 L76 60 V44 C76 28 68 12 50 12 Z" fill="{g}" '
            f'stroke="{g}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M34 56 V44 Q34 30 44 25" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round" '
            f'opacity=".3"/>')


def _i_gift(g, g2, d):
    return (f'<rect x="12" y="44" width="76" height="48" rx="4" fill="{g}"/>'
            f'<rect x="8" y="30" width="84" height="16" rx="4" fill="{g}"/>'
            f'<path d="M12 46 H88" stroke="{d}" stroke-width="2.5" opacity=".45"/>'
            f'<rect x="44" y="30" width="12" height="62" fill="{g2}"/>'
            f'<path d="M50 30 C40 14 20 16 26 26 C30 32 44 32 50 30 Z M50 30 C60 14 80 16 74 26 C70 32 56 32 50 30 Z" '
            f'fill="{g2}"/><circle cx="50" cy="30" r="5.5" fill="{g2}" stroke="{d}" stroke-width="2"/>')


def _i_dice(g, g2, d):
    pips2 = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{d}"/>' for x, y in ((56, 28), (68, 40), (80, 52)))
    pips1 = "".join(f'<circle cx="{x}" cy="{y}" r="4.3" fill="{d}"/>'
                    for x, y in ((20, 46), (44, 46), (32, 58), (20, 70), (44, 70)))
    return (f'<g transform="rotate(14 68 40)"><rect x="46" y="18" width="44" height="44" rx="9" fill="{g2}"/>'
            f'{pips2}</g>'
            f'<g transform="rotate(-12 32 58)"><rect x="8" y="34" width="48" height="48" rx="10" fill="{g}" '
            f'stroke="{d}" stroke-width="2.5"/>{pips1}</g>')


def _i_shopping_bag(g, g2, d):
    return (f'<path d="M36 36 V22 Q36 10 50 10 Q64 10 64 22 V36" fill="none" stroke="{g2}" stroke-width="5" '
            f'stroke-linecap="round"/>'
            f'<path d="M16 30 H84 L90 92 H10 Z" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M15.5 30 H84.5 L85.5 42 H14.5 Z" fill="{g2}"/>'
            f'<circle cx="36" cy="36" r="3.5" fill="{d}"/><circle cx="64" cy="36" r="3.5" fill="{d}"/>'
            f'<polygon points="{star(50, 68, 11, 4.5)}" fill="{d}" opacity=".45"/>')


def _i_storefront(g, g2, d):
    w = 88 / 6
    awn = "".join(f'<rect x="{_f(6 + i * w)}" y="22" width="{_f(w)}" height="14" fill="{g if i % 2 else g2}"/>'
                  f'<circle cx="{_f(6 + i * w + w / 2)}" cy="36" r="{_f(w / 2)}" fill="{g if i % 2 else g2}"/>'
                  for i in range(6))
    return (f'<rect x="12" y="34" width="76" height="58" fill="{g}"/>'
            f'<rect x="20" y="52" width="28" height="22" rx="3" fill="{d}"/>'
            f'<path d="M58 92 V58 Q58 52 64 52 H74 Q80 52 80 58 V92 Z" fill="{d}"/>'
            f'<circle cx="63" cy="74" r="2.5" fill="{g2}"/>'
            f'<rect x="6" y="14" width="88" height="9" rx="3" fill="{g}"/>' + awn +
            f'<rect x="4" y="90" width="92" height="6" rx="3" fill="{g2}"/>')


def _i_factory(g, g2, d):
    wins = "".join(f'<rect x="{x}" y="64" width="10" height="10" rx="2" fill="{d}"/>' for x in (14, 32, 50))
    return (f'<circle cx="84" cy="8" r="5" fill="{g2}"/><circle cx="94" cy="3" r="4" fill="{g2}"/>'
            f'<rect x="74" y="14" width="13" height="78" fill="{g}"/>'
            f'<path d="M6 92 V54 L30 40 V54 L54 40 V54 L76 42 V92 Z" fill="{g}" stroke="{g}" stroke-width="2" '
            f'stroke-linejoin="round"/>' + wins +
            f'<rect x="64" y="70" width="10" height="22" fill="{g2}"/>'
            f'<rect x="4" y="90" width="92" height="6" rx="3" fill="{g2}"/>')


def _i_tools(g, g2, d):
    a, b = _pt(50, 20, 11, 300), _pt(50, 20, 11, 240)
    return (f'<g transform="rotate(-45 50 50)"><rect x="47" y="14" width="6" height="46" fill="{g}"/>'
            f'<polygon points="47,14 53,14 50,6" fill="{g}"/>'
            f'<rect x="41" y="56" width="18" height="40" rx="8" fill="{g2}"/>'
            f'<path d="M46 66 V86 M54 66 V86" stroke="{d}" stroke-width="2.5" stroke-linecap="round" opacity=".5"/></g>'
            f'<g transform="rotate(45 50 50)">'
            f'<path d="M{_f(a[0])} {_f(a[1])} A11 11 0 1 1 {_f(b[0])} {_f(b[1])}" fill="none" stroke="{g}" '
            f'stroke-width="11"/>'
            f'<rect x="44.5" y="28" width="11" height="66" rx="5.5" fill="{g}"/>'
            f'<circle cx="50" cy="86" r="3" fill="{d}"/></g>')


def _i_database(g, g2, d):
    return (f'<rect x="16" y="18" width="68" height="64" fill="{g}"/>'
            f'<ellipse cx="50" cy="82" rx="34" ry="10" fill="{g}"/>'
            f'<path d="M16 40 A34 10 0 0 0 84 40 M16 61 A34 10 0 0 0 84 61" fill="none" stroke="{d}" '
            f'stroke-width="3"/>'
            f'<ellipse cx="50" cy="18" rx="34" ry="10" fill="{g2}"/>'
            f'<circle cx="28" cy="54" r="3" fill="{g2}"/><circle cx="28" cy="75" r="3" fill="{g2}"/>')


def _i_wifi(g, g2, d):
    def arc(r, c):
        x0, y0 = _pt(50, 80, r, 225)
        x1, y1 = _pt(50, 80, r, 315)
        return (f'<path d="M{_f(x0)} {_f(y0)} A{r} {r} 0 0 1 {_f(x1)} {_f(y1)}" fill="none" stroke="{c}" '
                f'stroke-width="9" stroke-linecap="round"/>')
    return arc(60, g2) + arc(42, g) + arc(24, g) + f'<circle cx="50" cy="80" r="8" fill="{g2}"/>'


def _i_house(g, g2, d):
    return (f'<rect x="68" y="14" width="11" height="24" rx="2" fill="{g2}"/>'
            f'<polygon points="50,8 94,46 6,46" fill="{g2}" stroke="{g2}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="16" y="44" width="68" height="48" fill="{g}"/>'
            f'<path d="M41 92 V70 Q41 64 47 64 H53 Q59 64 59 70 V92 Z" fill="{d}"/>'
            f'<rect x="23" y="54" width="14" height="13" rx="2" fill="{d}"/>'
            f'<rect x="63" y="54" width="14" height="13" rx="2" fill="{d}"/>')


def _i_traffic_light(g, g2, d):
    lit = lambda y, o: (f'<circle cx="50" cy="{y}" r="10.5" fill="{d}"/>'
                        f'<circle cx="50" cy="{y}" r="7" fill="{g2}" opacity="{o}"/>')
    return (f'<rect x="18" y="16" width="64" height="16" rx="5" fill="{g2}"/>'
            f'<rect x="30" y="4" width="40" height="88" rx="14" fill="{g}"/>'
            f'<rect x="44" y="90" width="12" height="9" rx="2" fill="{g2}"/>' +
            lit(22, 1) + lit(48, .3) + lit(74, .3))


def _i_magic_wand(g, g2, d):
    return (f'<g transform="rotate(45 50 50)"><rect x="45" y="30" width="10" height="66" rx="4" fill="{g}"/>'
            f'<rect x="45" y="30" width="10" height="12" rx="3" fill="{g2}"/></g>'
            f'<polygon points="{star(74, 24, 15, 6.5)}" fill="{g2}" stroke="{g2}" stroke-width="2.5" '
            f'stroke-linejoin="round"/>'
            f'<polygon points="{star(90, 50, 6, 2, 4)}" fill="{g}"/>'
            f'<polygon points="{star(48, 10, 6, 2, 4)}" fill="{g}"/>'
            f'<circle cx="40" cy="26" r="2.5" fill="{g2}"/><circle cx="84" cy="66" r="2.5" fill="{g2}"/>')


def _i_gem(g, g2, d):
    return (f'<polygon points="24,12 76,12 94,36 50,92 6,36" fill="{g}" stroke="{g}" stroke-width="3" '
            f'stroke-linejoin="round"/>'
            f'<polygon points="6,36 38,36 50,92" fill="{g2}"/><polygon points="24,12 50,12 38,36" fill="{g2}"/>'
            f'<polygon points="62,36 76,12 94,36" fill="{g2}"/>'
            f'<path d="M6 36 H94 M24 12 L38 36 L50 12 L62 36 L76 12 M38 36 L50 92 L62 36" fill="none" '
            f'stroke="{d}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<polygon points="{star(88, 8, 7, 2.4, 4)}" fill="{g}"/>')


def _i_kanban(g, g2, d):
    cards = "".join(f'<rect x="{x}" y="{y}" width="20" height="11" rx="2.5" fill="{g2}"/>'
                    for x, ys in ((11, (30, 45, 60)), (40, (30, 45)), (69, (30,))) for y in ys)
    return (f'<rect x="5" y="10" width="90" height="80" rx="8" fill="{g}"/>'
            f'<path d="M35 18 V82 M65 18 V82" stroke="{d}" stroke-width="2.5" opacity=".35"/>'
            f'<rect x="11" y="18" width="18" height="5" rx="2.5" fill="{d}"/>'
            f'<rect x="40" y="18" width="18" height="5" rx="2.5" fill="{d}"/>'
            f'<rect x="69" y="18" width="18" height="5" rx="2.5" fill="{d}"/>' + cards +
            f'<polyline points="73,64 77,68 85,60" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity=".6"/>')


def _i_layers(g, g2, d):
    rh = lambda y, c: (f'<polygon points="50,{y} 92,{y + 22} 50,{y + 44} 8,{y + 22}" fill="{c}" stroke="{d}" '
                       f'stroke-width="2.5" stroke-linejoin="round"/>')
    return rh(48, g) + rh(30, g2) + rh(12, g)


def _i_helm(g, g2, d):
    spokes = "".join(f'<line x1="50" y1="50" x2="{_f(_pt(50, 50, 41, a)[0])}" y2="{_f(_pt(50, 50, 41, a)[1])}" '
                     f'stroke="{g}" stroke-width="6" stroke-linecap="round"/>'
                     f'<circle cx="{_f(_pt(50, 50, 42, a)[0])}" cy="{_f(_pt(50, 50, 42, a)[1])}" r="5.5" fill="{g2}"/>'
                     for a in range(0, 360, 45))
    return (spokes + f'<circle cx="50" cy="50" r="28" fill="none" stroke="{g}" stroke-width="8"/>'
            f'<circle cx="50" cy="50" r="12" fill="{g2}"/><circle cx="50" cy="50" r="5" fill="{d}"/>')


def _i_lectern(g, g2, d):
    return (f'<path d="M72 26 Q74 12 62 9" fill="none" stroke="{g2}" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="60" cy="9" r="4.5" fill="{g2}"/>'
            f'<path d="M30 40 H70 L64 86 H36 Z" fill="{g}"/>'
            f'<polygon points="12,32 86,22 88,32 14,42" fill="{g}" stroke="{g}" stroke-width="3" '
            f'stroke-linejoin="round"/>'
            f'<circle cx="50" cy="60" r="9" fill="{d}"/>'
            f'<polygon points="{star(50, 60, 6, 2.5)}" fill="{g2}"/>'
            f'<rect x="22" y="85" width="56" height="9" rx="4" fill="{g2}"/>')


SET3 = ("balloon ballot bank bell bridge calculator camera campfire capsule clapper database dice factory flask gavel "
        "gem gift hand-raised helm house kanban kite layers lectern magic-wand microscope palette piggy-bank sailboat "
        "shopping-bag stethoscope storefront sun tent tools traffic-light wallet water-drop wifi wind-turbine").split()


# ---------------------------------------------------------------- icons, set 4 (2026-12-03): independent of the
# reference cards and of sets 1-3 (new subjects), shown in their own palettes (PRESETS4)
def _hex_pts(cx, cy, r):
    return " ".join(f"{_f(_pt(cx, cy, r, a)[0])},{_f(_pt(cx, cy, r, a)[1])}" for a in range(-90, 270, 60))


def _arc(cx, cy, r, a0, a1):
    x0, y0 = _pt(cx, cy, r, a0)
    x1, y1 = _pt(cx, cy, r, a1)
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{_f(x0)} {_f(y0)} A{_f(r)} {_f(r)} 0 {large} 1 {_f(x1)} {_f(y1)}"


def _i_passport(g, g2, d):
    return (f'<rect x="20" y="6" width="60" height="88" rx="8" fill="{g}"/>'
            f'<rect x="20" y="6" width="9" height="88" rx="4" fill="{d}" opacity=".18"/>'
            f'<circle cx="52" cy="40" r="16" fill="{g2}"/>'
            f'<polygon points="{star(52, 40, 11, 3.6, 4)}" fill="{d}"/>'
            f'<rect x="36" y="68" width="32" height="6" rx="3" fill="{g2}"/>'
            f'<rect x="42" y="79" width="20" height="4" rx="2" fill="{d}" opacity=".45"/>')


def _i_bicycle(g, g2, d):
    return (f'<circle cx="23" cy="66" r="17" fill="none" stroke="{g}" stroke-width="5"/>'
            f'<circle cx="77" cy="66" r="17" fill="none" stroke="{g}" stroke-width="5"/>'
            f'<path d="M23 66 H48 L68 40 H42 Z M42 40 L48 66 M68 40 L77 66 M68 40 L70 29 M42 40 L40 33" fill="none" '
            f'stroke="{g2}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="32" y="29" width="16" height="6" rx="3" fill="{g}"/>'
            f'<path d="M64 28 H78" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="48" cy="66" r="5" fill="{g}"/><circle cx="23" cy="66" r="3" fill="{g}"/>'
            f'<circle cx="77" cy="66" r="3" fill="{g}"/>')


def _i_tree(g, g2, d):
    return (f'<rect x="44" y="56" width="12" height="38" rx="3" fill="{g2}"/>'
            f'<path d="M50 74 L38 62 M50 66 L60 58" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<g fill="{g}"><circle cx="50" cy="28" r="22"/><circle cx="29" cy="46" r="17"/>'
            f'<circle cx="71" cy="46" r="17"/><circle cx="50" cy="50" r="18"/></g>'
            f'<circle cx="36" cy="38" r="3.8" fill="{g2}"/><circle cx="62" cy="26" r="3.8" fill="{g2}"/>'
            f'<circle cx="66" cy="52" r="3.8" fill="{g2}"/><circle cx="46" cy="56" r="3.2" fill="{g2}"/>'
            f'<rect x="28" y="91" width="44" height="6" rx="3" fill="{g2}"/>')


def _i_snowflake(g, g2, d):
    out = []
    for a in range(-90, 270, 60):
        x1, y1 = _pt(50, 50, 42, a)
        out.append(f'<line x1="50" y1="50" x2="{_f(x1)}" y2="{_f(y1)}" stroke="{g}" stroke-width="6" '
                   f'stroke-linecap="round"/>')
        bx, by = _pt(50, 50, 26, a)
        for s in (-1, 1):
            ex, ey = _pt(bx, by, 13, a + s * 45)
            out.append(f'<line x1="{_f(bx)}" y1="{_f(by)}" x2="{_f(ex)}" y2="{_f(ey)}" stroke="{g2}" '
                       f'stroke-width="5" stroke-linecap="round"/>')
    return "".join(out) + f'<polygon points="{_hex_pts(50, 50, 11)}" fill="{g2}"/><circle cx="50" cy="50" r="4" fill="{d}"/>'


def _i_fire_extinguisher(g, g2, d):
    return (f'<path d="M40 24 Q20 22 16 46 L12 52" fill="none" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<polygon points="6,50 18,50 14,62 10,62" fill="{g2}"/>'
            f'<polygon points="54,22 78,15 79,21 55,29" fill="{g2}"/>'
            f'<rect x="38" y="18" width="18" height="14" rx="2" fill="{g2}"/>'
            f'<rect x="30" y="30" width="34" height="64" rx="13" fill="{g}"/>'
            f'<rect x="36" y="52" width="22" height="20" rx="3" fill="{d}"/>'
            f'<rect x="40" y="57" width="14" height="4" rx="2" fill="{g2}"/>'
            f'<rect x="40" y="64" width="10" height="3" rx="1.5" fill="{g}" opacity=".7"/>')


def _i_apple(g, g2, d):
    return (f'<path d="M50 30 Q50 18 56 11" fill="none" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M55 19 Q66 6 79 11 Q69 25 55 19 Z" fill="{g2}"/>'
            f'<path d="M50 30 C40 22 15 22 15 50 C15 76 33 94 45 92 Q50 90 55 92 C67 94 85 76 85 50 C85 22 60 22 50 30 Z" '
            f'fill="{g}"/>'
            f'<path d="M28 46 Q27 60 33 70" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" '
            f'opacity=".25"/>')


def _i_pizza(g, g2, d):
    return (f'<path d="M12 20 Q50 6 88 20 L50 94 Z" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M9 17 Q50 0 91 17 L87 27 Q50 12 13 27 Z" fill="{g2}" stroke="{g2}" stroke-width="2" '
            f'stroke-linejoin="round"/>'
            f'<circle cx="38" cy="36" r="6.5" fill="{d}"/><circle cx="62" cy="40" r="6" fill="{d}"/>'
            f'<circle cx="50" cy="62" r="5.5" fill="{d}"/>'
            f'<circle cx="48" cy="44" r="2.2" fill="{g2}"/><circle cx="56" cy="76" r="2" fill="{g2}"/>')


def _i_noodle_bowl(g, g2, d):
    return (f'<path d="M44 46 L80 6 M54 46 L88 13" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M18 50 Q28 36 40 45 Q52 34 63 45 Q74 36 84 50 Z" fill="{g2}"/>'
            f'<path d="M8 50 H92 Q90 80 64 88 H36 Q10 80 8 50 Z" fill="{g}"/>'
            f'<path d="M17 63 Q50 73 83 63" fill="none" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="34" y="86" width="32" height="8" rx="3" fill="{g}"/>')


def _i_cupcake(g, g2, d):
    return (f'<path d="M54 18 Q56 8 63 5" fill="none" stroke="{g2}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M24 56 H76 L68 93 H32 Z" fill="{g2}" stroke="{g2}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M38 59 L41 90 M50 59 V90 M62 59 L59 90" stroke="{d}" stroke-width="2.5" opacity=".35"/>'
            f'<path d="M18 58 Q12 44 27 41 Q25 26 41 26 Q46 12 58 18 Q74 18 72 33 Q87 37 83 51 Q81 60 70 58 Z" '
            f'fill="{g}"/>'
            f'<circle cx="54" cy="16" r="6" fill="{g2}"/>'
            f'<path d="M34 41 L38 37 M57 33 L61 37 M45 49 L50 47 M66 45 L70 42 M28 52 L32 54" stroke="{d}" '
            f'stroke-width="3" stroke-linecap="round" opacity=".55"/>')


def _i_party_popper(g, g2, d):
    return (f'<path d="M52 40 Q60 26 72 32 Q84 38 88 24 M44 36 Q44 20 56 14" fill="none" stroke="{g2}" '
            f'stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="70" cy="52" r="3.2" fill="{g}"/><circle cx="86" cy="60" r="2.6" fill="{g2}"/>'
            f'<circle cx="62" cy="10" r="3" fill="{g}"/><circle cx="30" cy="22" r="2.6" fill="{g2}"/>'
            f'<rect x="74" y="12" width="6" height="10" rx="1.5" fill="{g}" transform="rotate(30 77 17)"/>'
            f'<rect x="80" y="40" width="6" height="10" rx="1.5" fill="{g2}" transform="rotate(-25 83 45)"/>'
            f'<polygon points="8,92 40,42 58,60" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M23 66 L34 77 M31 53 L46 68" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>')


def _i_music_note(g, g2, d):
    return (f'<polygon points="38,24 86,12 86,25 38,37" fill="{g2}"/>'
            f'<rect x="37" y="24" width="7" height="54" rx="2" fill="{g}"/>'
            f'<rect x="79" y="12" width="7" height="58" rx="2" fill="{g}"/>'
            f'<ellipse cx="29" cy="78" rx="13" ry="9.5" fill="{g}" transform="rotate(-20 29 78)"/>'
            f'<ellipse cx="71" cy="70" rx="13" ry="9.5" fill="{g}" transform="rotate(-20 71 70)"/>'
            f'<polygon points="{star(16, 20, 7, 2.4, 4)}" fill="{g2}"/>')


def _i_gamepad(g, g2, d):
    return (f'<path d="M24 30 H76 Q94 30 94 54 Q94 78 80 80 Q72 80 66 66 H34 Q28 80 20 80 Q6 78 6 54 Q6 30 24 30 Z" '
            f'fill="{g}"/>'
            f'<rect x="17" y="48.5" width="18" height="7" rx="2" fill="{d}"/>'
            f'<rect x="22.5" y="43" width="7" height="18" rx="2" fill="{d}"/>'
            f'<circle cx="70" cy="44" r="4.5" fill="{g2}"/><circle cx="79" cy="52" r="4.5" fill="{g2}"/>'
            f'<circle cx="61" cy="52" r="4.5" fill="{d}"/><circle cx="70" cy="60" r="4.5" fill="{d}"/>'
            f'<rect x="40" y="40" width="8" height="4" rx="2" fill="{d}" opacity=".5"/>'
            f'<rect x="52" y="40" width="8" height="4" rx="2" fill="{d}" opacity=".5"/>')


def _i_glasses(g, g2, d):
    return (f'<path d="M7 46 L2 38 M93 46 L98 38" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="6" y="38" width="38" height="30" rx="13" fill="{g2}" stroke="{g}" stroke-width="6"/>'
            f'<rect x="56" y="38" width="38" height="30" rx="13" fill="{g2}" stroke="{g}" stroke-width="6"/>'
            f'<path d="M44 49 Q50 42 56 49" fill="none" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M15 52 L22 45 M65 52 L72 45" stroke="{g}" stroke-width="3.5" stroke-linecap="round" '
            f'opacity=".8"/>')


def _i_set_square(g, g2, d):
    ticks = "".join(f'<line x1="{x}" y1="40" x2="{x}" y2="{47 if i % 2 else 51}" stroke="{d}" stroke-width="2.5"/>'
                    for i, x in enumerate(range(16, 90, 8)))
    return (f'<g transform="rotate(-30 50 50)"><rect x="6" y="40" width="88" height="19" rx="3" fill="{g2}"/>'
            f'{ticks}</g>'
            f'<path d="M18 92 V30 L80 92 Z M28 82 H56 L28 54 Z" fill="{g}" fill-rule="evenodd" stroke="{g}" '
            f'stroke-width="3" stroke-linejoin="round"/>')


def _i_watering_can(g, g2, d):
    return (f'<path d="M30 58 L9 32" stroke="{g}" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="0" y="22" width="14" height="10" rx="3" fill="{g2}" transform="rotate(-40 7 27)"/>'
            f'<circle cx="6" cy="44" r="2.5" fill="{g2}"/><circle cx="12" cy="53" r="2.5" fill="{g2}"/>'
            f'<circle cx="3" cy="58" r="2.2" fill="{g2}"/>'
            f'<path d="M34 42 Q48 16 64 42" fill="none" stroke="{g}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M26 42 H72 L68 90 H30 Z" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="28" y="58" width="42" height="10" fill="{g2}"/>')


def _i_thermometer(g, g2, d):
    return (f'<rect x="40" y="6" width="20" height="66" rx="10" fill="{g}"/><circle cx="50" cy="78" r="16" fill="{g}"/>'
            f'<rect x="46" y="30" width="8" height="48" rx="4" fill="{g2}"/><circle cx="50" cy="78" r="10" fill="{g2}"/>'
            f'<path d="M66 16 H76 M66 28 H72 M66 40 H76 M66 52 H72" stroke="{g2}" stroke-width="3.5" '
            f'stroke-linecap="round"/>'
            f'<circle cx="46" cy="74" r="3" fill="{g}" opacity=".7"/>')


def _i_scissors(g, g2, d):
    return (f'<polygon points="33,69 40,73 81,10 75,7" fill="{g}" stroke="{g}" stroke-width="2" '
            f'stroke-linejoin="round"/>'
            f'<polygon points="67,69 60,73 19,10 25,7" fill="{g2}" stroke="{g2}" stroke-width="2" '
            f'stroke-linejoin="round"/>'
            f'<circle cx="29" cy="79" r="11" fill="none" stroke="{g2}" stroke-width="6"/>'
            f'<circle cx="71" cy="79" r="11" fill="none" stroke="{g}" stroke-width="6"/>'
            f'<circle cx="50" cy="45" r="4.5" fill="{d}" stroke="{g}" stroke-width="2"/>')


def _i_paperclip(g, g2, d):
    return (f'<g transform="rotate(8 53 56)"><rect x="26" y="18" width="54" height="76" rx="5" fill="{g2}"/>'
            f'<path d="M36 50 H70 M36 60 H66 M36 70 H70 M36 80 H58" stroke="{d}" stroke-width="3" '
            f'stroke-linecap="round" opacity=".4"/></g>'
            f'<path d="M62 30 V66 Q62 82 48 82 Q34 82 34 66 V20 Q34 9 44 9 Q54 9 54 20 V62 Q54 70 48 70 Q42 70 42 62 '
            f'V32" fill="none" stroke="{g}" stroke-width="6" stroke-linecap="round"/>')


def _i_stamp(g, g2, d):
    return (f'<rect x="12" y="80" width="76" height="15" rx="4" fill="none" stroke="{g2}" stroke-width="3"/>'
            f'<polyline points="40,87 46,92 60,83" fill="none" stroke="{g2}" stroke-width="3" stroke-linecap="round" '
            f'stroke-linejoin="round"/>'
            f'<circle cx="50" cy="14" r="10" fill="{g2}"/><rect x="44" y="20" width="12" height="24" fill="{g2}"/>'
            f'<rect x="26" y="42" width="48" height="16" rx="4" fill="{g}"/>'
            f'<rect x="18" y="58" width="64" height="13" rx="3" fill="{g}"/>'
            f'<path d="M18 64.5 H82" stroke="{d}" stroke-width="2.5" opacity=".35"/>')


def _i_inbox(g, g2, d):
    return (f'<path d="M50 4 V22" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<polygon points="40,17 50,29 60,17" fill="{g2}" stroke="{g2}" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="20" y="34" width="60" height="24" rx="3" fill="{g2}" transform="rotate(-4 50 46)"/>'
            f'<rect x="24" y="42" width="52" height="20" rx="3" fill="{g}" stroke="{d}" stroke-width="2"/>'
            f'<path d="M8 54 H30 Q34 54 36 60 L38 64 H62 L64 60 Q66 54 70 54 H92 V86 Q92 92 86 92 H14 Q8 92 8 86 Z" '
            f'fill="{g}"/><path d="M8 55 H30 Q34 55 36 61 L38 65 H62 L64 61 Q66 55 70 55 H92" fill="none" '
            f'stroke="{d}" stroke-width="2.5" opacity=".35"/>')


def _i_printer(g, g2, d):
    return (f'<rect x="26" y="8" width="48" height="32" rx="3" fill="{g2}"/>'
            f'<rect x="8" y="34" width="84" height="40" rx="8" fill="{g}"/>'
            f'<rect x="22" y="58" width="56" height="5" rx="2.5" fill="{d}"/>'
            f'<circle cx="72" cy="46" r="3.5" fill="{d}"/><circle cx="82" cy="46" r="3.5" fill="{g2}"/>'
            f'<rect x="26" y="61" width="48" height="33" rx="2" fill="{g2}"/>'
            f'<path d="M34 72 H66 M34 80 H58 M34 88 H62" stroke="{d}" stroke-width="3" stroke-linecap="round" '
            f'opacity=".45"/>')


def _i_mouse(g, g2, d):
    return (f'<path d="M50 14 Q52 2 66 4 Q80 6 86 1" fill="none" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="28" y="12" width="44" height="80" rx="22" fill="{g}"/>'
            f'<path d="M50 13 V44 M29 44 Q50 50 71 44" fill="none" stroke="{d}" stroke-width="3"/>'
            f'<rect x="46" y="21" width="8" height="15" rx="4" fill="{g2}"/>'
            f'<path d="M80 54 L88 50 M82 64 H92 M80 74 L88 78" stroke="{g2}" stroke-width="3" stroke-linecap="round"/>')


def _i_qr_code(g, g2, d):
    def finder(x, y):
        return (f'<rect x="{x}" y="{y}" width="28" height="28" rx="4" fill="{g}"/>'
                f'<rect x="{x + 5}" y="{y + 5}" width="18" height="18" rx="2" fill="{d}"/>'
                f'<rect x="{x + 9}" y="{y + 9}" width="10" height="10" rx="1.5" fill="{g}"/>')
    mods = [(44, 8, g2), (54, 18, g), (44, 28, g), (8, 44, g2), (20, 44, g), (32, 54, g2), (44, 44, g),
            (56, 44, g2), (68, 44, g), (82, 44, g2), (44, 58, g2), (58, 58, g), (72, 58, g2), (84, 70, g),
            (44, 72, g), (58, 72, g2), (70, 84, g), (44, 84, g2), (84, 84, g2), (56, 84, g)]
    return (finder(6, 6) + finder(66, 6) + finder(6, 66) +
            "".join(f'<rect x="{x}" y="{y}" width="9" height="9" rx="1.5" fill="{c}"/>' for x, y, c in mods))


def _i_satellite(g, g2, d):
    panel = lambda x: (f'<rect x="{x}" y="41" width="28" height="18" rx="2" fill="{g2}"/>'
                       f'<path d="M{x + 9.3} 41 V59 M{x + 18.6} 41 V59 M{x} 50 H{x + 28}" stroke="{d}" '
                       f'stroke-width="2" opacity=".5"/>')
    return (f'<g transform="rotate(-35 50 50)">' + panel(6) + panel(66) +
            f'<rect x="34" y="47" width="32" height="6" fill="{g}"/>'
            f'<rect x="39" y="36" width="22" height="28" rx="4" fill="{g}"/>'
            f'<rect x="47" y="64" width="6" height="7" fill="{g}"/>'
            f'<path d="M40 73 Q50 84 60 73 Z" fill="{g2}"/></g>'
            f'<path d="M17 80 Q14 88 22 91 M9 76 Q4 93 22 98" fill="none" stroke="{g}" stroke-width="3" '
            f'stroke-linecap="round"/>')


def _i_planet(g, g2, d):
    return (f'<g transform="rotate(-18 50 50)"><path d="M4 50 A46 12 0 0 1 96 50" fill="none" stroke="{g2}" '
            f'stroke-width="6"/></g>'
            f'<circle cx="50" cy="50" r="27" fill="{g}"/>'
            f'<path d="M27 40 Q50 47 73 39 M25 58 Q50 64 75 55" fill="none" stroke="{d}" stroke-width="3.5" '
            f'opacity=".25"/>'
            f'<g transform="rotate(-18 50 50)"><path d="M4 50 A46 12 0 0 0 96 50" fill="none" stroke="{g2}" '
            f'stroke-width="6"/></g>'
            f'<circle cx="84" cy="14" r="5" fill="{g2}"/>'
            f'<polygon points="{star(16, 18, 6, 2, 4)}" fill="{g}"/>')


def _i_lifebuoy(g, g2, d):
    segs = "".join(f'<path d="{_arc(50, 50, 31, a - 22, a + 22)}" fill="none" stroke="{g2}" stroke-width="20"/>'
                   for a in (45, 135, 225, 315))
    return (f'<circle cx="50" cy="50" r="41" fill="{g}"/>' + segs +
            f'<circle cx="50" cy="50" r="21" fill="{d}"/>'
            f'<circle cx="50" cy="50" r="41" fill="none" stroke="{d}" stroke-width="2" opacity=".25"/>'
            f'<path d="{_arc(50, 50, 46, 200, 250)}" fill="none" stroke="{g}" stroke-width="2.5" '
            f'stroke-dasharray="1 6" stroke-linecap="round"/>')


def _i_door(g, g2, d):
    return (f'<polygon points="54,94 72,94 92,100 56,100" fill="{g2}" opacity=".55"/>'
            f'<rect x="22" y="6" width="56" height="90" rx="4" fill="{g}"/>'
            f'<rect x="30" y="14" width="40" height="82" fill="{g2}"/>'
            f'<polygon points="30,14 54,24 54,99 30,96" fill="{g}" stroke="{d}" stroke-width="2" '
            f'stroke-linejoin="round"/>'
            f'<circle cx="48" cy="58" r="3" fill="{d}"/>' + sparks(80, 10, g, 0.8))


def _i_ticket(g, g2, d):
    return (f'<g transform="rotate(-10 50 50)"><path d="M12 28 H88 Q94 28 94 34 V42 A8 8 0 0 0 94 58 V66 Q94 72 88 72 '
            f'H12 Q6 72 6 66 V58 A8 8 0 0 0 6 42 V34 Q6 28 12 28 Z" fill="{g}"/>'
            f'<path d="M66 33 V67" stroke="{d}" stroke-width="2.5" stroke-dasharray="3 4" opacity=".55"/>'
            f'<polygon points="{star(36, 50, 13, 5.4)}" fill="{g2}"/>'
            f'<rect x="72" y="42" width="14" height="4" rx="2" fill="{g2}"/>'
            f'<rect x="72" y="52" width="10" height="4" rx="2" fill="{g2}"/></g>')


def _i_newspaper(g, g2, d):
    lines = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="4" rx="2" fill="{d}" opacity=".5"/>'
                    for x, y, w in ((48, 46, 28), (48, 54, 24), (48, 62, 28), (16, 74, 60), (16, 82, 44)))
    return (f'<rect x="20" y="10" width="74" height="72" rx="4" fill="{g2}"/>'
            f'<rect x="8" y="20" width="76" height="72" rx="4" fill="{g}"/>'
            f'<rect x="16" y="28" width="60" height="10" rx="2" fill="{d}"/>'
            f'<rect x="16" y="46" width="26" height="20" rx="2" fill="{g2}"/>' + lines)


def _i_flower(g, g2, d):
    petals = "".join(f'<ellipse cx="50" cy="22" rx="11" ry="15" fill="{g}" transform="rotate({a} 50 38)"/>'
                     for a in range(0, 360, 72))
    return (f'<path d="M50 50 V94" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M50 80 Q34 64 20 72 Q34 88 50 80 Z M50 70 Q64 56 78 62 Q66 78 50 70 Z" fill="{g2}"/>' + petals +
            f'<circle cx="50" cy="38" r="11" fill="{g2}"/>'
            f'<circle cx="46" cy="35" r="2" fill="{d}"/><circle cx="54" cy="36" r="2" fill="{d}"/>'
            f'<circle cx="50" cy="42" r="2" fill="{d}"/>')


def _i_butterfly(g, g2, d):
    return (f'<path d="M49 36 Q42 22 36 17 M51 36 Q58 22 64 17" fill="none" stroke="{g}" stroke-width="2.5" '
            f'stroke-linecap="round"/><circle cx="35" cy="16" r="3" fill="{g}"/><circle cx="65" cy="16" r="3" '
            f'fill="{g}"/>'
            f'<path d="M50 52 C34 54 14 66 22 80 C30 93 46 74 50 56 Z M50 52 C66 54 86 66 78 80 C70 93 54 74 50 56 Z" '
            f'fill="{g2}"/>'
            f'<path d="M50 48 C36 18 6 14 7 34 C9 52 32 54 50 50 Z M50 48 C64 18 94 14 93 34 C91 52 68 54 50 50 Z" '
            f'fill="{g}"/>'
            f'<circle cx="25" cy="33" r="5" fill="{g2}"/><circle cx="75" cy="33" r="5" fill="{g2}"/>'
            f'<rect x="46.5" y="34" width="7" height="46" rx="3.5" fill="{d}"/>')


def _i_honeycomb(g, g2, d):
    cells = [(37, 40, g2), (63, 40, g), (24, 62.5, g), (50, 62.5, g2), (76, 62.5, g), (37, 85, g), (63, 85, g2)]
    hexes = "".join(f'<polygon points="{_hex_pts(x, y, 14.5)}" fill="{c}" stroke="{d}" stroke-width="2.5" '
                    f'stroke-linejoin="round"/>' for x, y, c in cells)
    bee = (f'<ellipse cx="79" cy="15" rx="6" ry="4.5" fill="{g}" opacity=".9" transform="rotate(-25 79 15)"/>'
           f'<ellipse cx="84" cy="22" rx="10" ry="7" fill="{g2}"/>'
           f'<path d="M81 16 V28 M87 16 V28" stroke="{d}" stroke-width="2.5"/>')
    return hexes + bee


def _i_owl(g, g2, d):
    return (f'<path d="M22 34 L24 6 L40 16 Q50 12 60 16 L76 6 L78 34 V68 Q78 94 50 94 Q22 94 22 68 Z" fill="{g}" '
            f'stroke="{g}" stroke-width="2" stroke-linejoin="round"/>'
            f'<ellipse cx="50" cy="75" rx="17" ry="14" fill="{g2}" opacity=".55"/>'
            f'<path d="M41 72 Q45.5 76 50 72 Q54.5 76 59 72 M44 81 Q47 84 50 81 Q53 84 56 81" fill="none" '
            f'stroke="{d}" stroke-width="2.5" opacity=".4"/>'
            f'<circle cx="37" cy="38" r="12" fill="{g2}"/><circle cx="63" cy="38" r="12" fill="{g2}"/>'
            f'<circle cx="37" cy="38" r="6" fill="{d}"/><circle cx="63" cy="38" r="6" fill="{d}"/>'
            f'<circle cx="39" cy="36" r="2" fill="{g}"/><circle cx="65" cy="36" r="2" fill="{g}"/>'
            f'<polygon points="46,50 54,50 50,58" fill="{g2}" stroke="{g2}" stroke-width="2" stroke-linejoin="round"/>')


def _i_chain(g, g2, d):
    return (f'<g transform="rotate(-30 50 50)">'
            f'<rect x="4" y="38" width="42" height="24" rx="12" fill="none" stroke="{g}" stroke-width="7"/>'
            f'<rect x="54" y="38" width="42" height="24" rx="12" fill="none" stroke="{g}" stroke-width="7"/>'
            f'<rect x="32" y="45.5" width="36" height="9" rx="4.5" fill="{g2}" stroke="{d}" stroke-width="2"/></g>'
            + sparks(78, 8, g, 0.8))


def _i_gauge(g, g2, d):
    nx, ny = _pt(50, 66, 30, 312)
    return (f'<path d="{_arc(50, 66, 36, 182, 238)}" fill="none" stroke="{g}" stroke-width="12"/>'
            f'<path d="{_arc(50, 66, 36, 242, 298)}" fill="none" stroke="{g}" stroke-width="12"/>'
            f'<path d="{_arc(50, 66, 36, 302, 358)}" fill="none" stroke="{g2}" stroke-width="12"/>'
            f'<line x1="50" y1="66" x2="{_f(nx)}" y2="{_f(ny)}" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="50" cy="66" r="8" fill="{g}"/><circle cx="50" cy="66" r="3.5" fill="{d}"/>'
            f'<rect x="24" y="82" width="52" height="7" rx="3.5" fill="{g2}"/>')


def _i_rainbow(g, g2, d):
    arcs = "".join(f'<path d="M{50 - r} 74 A{r} {r} 0 0 1 {50 + r} 74" fill="none" stroke="{c}" stroke-width="9"/>'
                   for r, c in ((40, g), (30, mix(g, g2, 0.5)), (20, g2)))
    cloud = lambda x: (f'<g fill="{g}"><circle cx="{x - 7}" cy="76" r="8"/><circle cx="{x + 3}" cy="71" r="10"/>'
                       f'<circle cx="{x + 12}" cy="77" r="7"/><rect x="{x - 12}" y="76" width="28" height="9" '
                       f'rx="4.5"/></g>')
    return arcs + cloud(9) + cloud(86) + f'<polygon points="{star(50, 22, 6, 2, 4)}" fill="{g2}"/>'


def _i_toggle(g, g2, d):
    return (f'<rect x="8" y="30" width="84" height="40" rx="20" fill="{g}"/>'
            f'<rect x="26" y="42" width="5" height="16" rx="2.5" fill="{d}"/>'
            f'<circle cx="71" cy="50" r="15" fill="{g2}"/>'
            f'<rect x="8" y="78" width="40" height="18" rx="9" fill="{g2}" opacity=".55"/>'
            f'<circle cx="18" cy="87" r="6" fill="{g}"/>' + sparks(80, 10, g, 0.8))


def _i_plug(g, g2, d):
    return (f'<rect x="37" y="18" width="7" height="24" rx="2" fill="{g2}"/>'
            f'<rect x="56" y="18" width="7" height="24" rx="2" fill="{g2}"/>'
            f'<path d="M50 90 Q50 99 62 98 Q74 97 76 90" fill="none" stroke="{g2}" stroke-width="5" '
            f'stroke-linecap="round"/>'
            f'<path d="M28 38 H72 V56 Q72 76 55 78 V91 H45 V78 Q28 76 28 56 Z" fill="{g}"/>'
            f'<polygon points="53,46 44,59 50,59 46,70 57,55 51,55" fill="{d}" stroke="{d}" stroke-width="1.5" '
            f'stroke-linejoin="round"/>' + sparks(78, 14, g, 0.8))


def _i_office_chair(g, g2, d):
    return (f'<path d="M50 80 L22 90 M50 80 L78 90 M50 80 V92" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="22" cy="92" r="4.5" fill="{g}"/><circle cx="78" cy="92" r="4.5" fill="{g}"/>'
            f'<circle cx="50" cy="94" r="4.5" fill="{g}"/>'
            f'<rect x="46" y="62" width="8" height="20" fill="{g2}"/>'
            f'<path d="M20 60 V44 H30 M80 60 V44 H70" fill="none" stroke="{g2}" stroke-width="5" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="30" y="6" width="40" height="46" rx="11" fill="{g}"/>'
            f'<rect x="36" y="14" width="28" height="30" rx="7" fill="none" stroke="{d}" stroke-width="2" '
            f'stroke-dasharray="3 4" opacity=".4"/>'
            f'<rect x="22" y="52" width="56" height="12" rx="6" fill="{g}"/>')


def _i_backpack(g, g2, d):
    return (f'<path d="M40 18 Q40 6 50 6 Q60 6 60 18" fill="none" stroke="{g2}" stroke-width="5" '
            f'stroke-linecap="round"/>'
            f'<path d="M24 30 Q24 16 50 16 Q76 16 76 30 V86 Q76 94 68 94 H32 Q24 94 24 86 Z" fill="{g}"/>'
            f'<path d="M26 34 Q50 44 74 34" fill="none" stroke="{d}" stroke-width="3" opacity=".35"/>'
            f'<rect x="32" y="56" width="36" height="30" rx="6" fill="{g2}"/>'
            f'<path d="M32 66 H68" stroke="{d}" stroke-width="2.5" opacity=".4"/>'
            f'<rect x="46" y="62" width="8" height="8" rx="2" fill="{g}"/>')


SET4 = ("apple backpack bicycle butterfly chain cupcake door fire-extinguisher flower gamepad gauge glasses "
        "honeycomb inbox lifebuoy mouse music-note newspaper noodle-bowl office-chair owl paperclip party-popper "
        "passport pizza planet plug printer qr-code rainbow satellite scissors set-square snowflake stamp "
        "thermometer ticket toggle tree watering-can").split()

# set 4's own palettes: none of the gallery's earlier hues (green / rust, violet, teal / coral)
PRESETS4 = {
    "ink-saffron": palette("#1F2440", "#E8A33D", "#FFF8EC", "#F2B84B"),
    "plum-rose": palette("#4A1E3D", "#D9577A", "#FFFFFF", "#F28AA8"),
    "slate-lime": palette("#26323A", "#8CC63F", "#F4F7EE", "#A6D65A"),
    "daylight": dict(palette("#D6ECF5", "#7FB7D1", "#1D3557", "#E76F51"), mid="#A8D0E2", far="#BEDDEA",
                     window="#E4F2F8", cloud="#F4FAFC", dots="#7FB7D1"),
}


ICONS = {n[3:].replace("_", "-"): f for n, f in sorted(globals().items()) if n.startswith("_i_")}

# set 5 (2026-12-14, user: Greece leadership page, "Greek-inspired icons"): 53 Greek subjects in shared/tools/kti_greek.py,
# the same f(g, g2, d) contract; MEANING there says what each stands for
import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from kti_greek import GREEK as _GREEK, MEANING as GREEK_MEANING
assert not set(_GREEK) & set(ICONS), set(_GREEK) & set(ICONS)
ICONS.update(_GREEK)
SET5 = list(_GREEK)

# keyword → icon; the first match in the title wins (lower case, whole title searched)
KEYWORDS = [
    ("health and safety", "hard-hat"), ("workplace safety", "hard-hat"), ("first aid", "first-aid"),
    ("supply chain", "truck"), ("logistic", "truck"), ("work-life", "balance"), ("burnout", "battery"),
    ("lunch", "cloche"), ("onboard", "id-badge"), ("induction", "id-badge"), ("automat", "robot"),
    ("cloud", "cloud"), ("mobile", "smartphone"), ("social media", "smartphone"), ("brainstorm", "sticky-notes"),
    ("continuous improvement", "infinity"), ("kaizen", "infinity"), ("lean", "infinity"), ("pipeline", "funnel"),
    ("prospect", "funnel"), ("lead generation", "funnel"),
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
    ("unlock", "key"), ("access", "key"), ("stabil", "anchor"), ("vision", "lighthouse"), ("mentor", "lighthouse"),
    ("research", "magnifier"), ("analysis", "magnifier"), ("audit", "magnifier"), ("investigat", "magnifier"),
    ("initiative", "paper-plane"), ("launch", "paper-plane"), ("promotion", "ladder"), ("progress", "ladder"),
    ("direction", "signpost"), ("choice", "signpost"), ("business", "briefcase"), ("professional", "briefcase"),
    ("corporate", "briefcase"), ("office", "briefcase"), ("recruit", "id-badge"), ("organi", "org-chart"),
    ("structure", "org-chart"), ("delegat", "org-chart"), ("succession", "org-chart"), ("recogni", "medal"),
    ("award", "medal"), ("reward", "medal"), ("engag", "thumbs-up"), ("positiv", "thumbs-up"),
    ("insur", "umbrella"), ("protect", "umbrella"), ("continuity", "umbrella"), ("energy", "battery"),
    ("fatigue", "battery"), ("attract", "magnet"), ("retention", "magnet"), ("influenc", "magnet"),
    ("persua", "magnet"), ("foresight", "telescope"), ("future", "telescope"), ("trend", "telescope"),
    ("travel", "map-pin"), ("location", "map-pin"), ("field", "map-pin"), ("robot", "robot"), ("break", "coffee"),
    ("coffee", "coffee"), ("hospitality", "cloche"), ("food", "cloche"), ("admin", "folder"),
    ("document", "folder"), ("record", "folder"), ("product", "cube"), ("improvement", "infinity"),
    ("balance", "balance"), ("mindful", "balance"), ("wellness", "balance"), ("sleep", "moon"), ("rest", "moon"),
    ("fitness", "dumbbell"), ("health", "dumbbell"), ("exercise", "dumbbell"), ("aware", "eye"),
    ("observ", "eye"), ("attention", "eye"), ("identity", "fingerprint"), ("biometric", "fingerprint"),
    ("fraud", "fingerprint"), ("idea", "sticky-notes"), ("workshop", "sticky-notes"), ("facilitat", "sticky-notes"),
    ("construct", "hard-hat"), ("ppe", "hard-hat"), ("medical", "first-aid"), ("deliver", "truck"),
    ("pricing", "price-tag"), ("price", "price-tag"), ("retail", "price-tag"), ("discount", "price-tag"),
    ("stakeholder", "bridge"), ("relationship", "bridge"), ("partner", "bridge"), ("aspiration", "balloon"),
    ("ambition", "balloon"), ("potential", "balloon"), ("freedom", "kite"), ("fun", "kite"), ("play", "kite"),
    ("navigat", "sailboat"), ("journey", "sailboat"), ("sail", "sailboat"), ("retreat", "tent"),
    ("outdoor", "tent"), ("team building", "tent"), ("story", "campfire"), ("art", "palette"),
    ("graphic", "palette"), ("visual", "palette"), ("colour", "palette"), ("photo", "camera"), ("media", "camera"),
    ("content", "camera"), ("video", "clapper"), ("film", "clapper"), ("science", "microscope"),
    ("lab", "microscope"), ("detail", "microscope"), ("experiment", "flask"), ("chemi", "flask"),
    ("healthcare", "stethoscope"), ("nurs", "stethoscope"), ("clinic", "stethoscope"), ("patient", "stethoscope"),
    ("pharma", "capsule"), ("medic", "capsule"), ("drug", "capsule"), ("sustainab", "wind-turbine"),
    ("renewable", "wind-turbine"), ("green", "wind-turbine"), ("esg", "wind-turbine"),
    ("environment", "wind-turbine"), ("water", "water-drop"), ("hydrat", "water-drop"), ("optimis", "sun"),
    ("happiness", "sun"), ("inclusi", "hand-raised"), ("voice", "hand-raised"), ("participat", "hand-raised"),
    ("speak up", "hand-raised"), ("vote", "ballot"), ("election", "ballot"), ("law", "gavel"), ("legal", "gavel"),
    ("contract", "gavel"), ("bank", "bank"), ("invest", "bank"), ("saving", "piggy-bank"),
    ("money", "wallet"), ("payment", "wallet"), ("tax", "calculator"), ("calculat", "calculator"),
    ("numer", "calculator"), ("notif", "bell"), ("reminder", "bell"), ("incentive", "gift"), ("gift", "gift"),
    ("bonus", "gift"), ("benefit", "gift"), ("chance", "dice"), ("uncertain", "dice"), ("probabil", "dice"),
    ("gamif", "dice"), ("shopping", "shopping-bag"), ("consumer", "shopping-bag"), ("e-commerce", "shopping-bag"),
    ("small business", "storefront"), ("shop", "storefront"), ("entrepreneur", "storefront"),
    ("startup", "storefront"), ("manufactur", "factory"), ("production", "factory"), ("industr", "factory"),
    ("operation", "factory"), ("technical", "tools"), ("maintenance", "tools"), ("repair", "tools"),
    ("engineer", "tools"), ("database", "database"), ("sql", "database"), ("storage", "database"),
    ("remote", "wifi"), ("connect", "wifi"), ("internet", "wifi"), ("home", "house"), ("hybrid", "house"),
    ("status", "traffic-light"), ("priorit", "traffic-light"), ("transform", "magic-wand"),
    ("magic", "magic-wand"), ("quality", "gem"), ("value", "gem"), ("premium", "gem"), ("kanban", "kanban"),
    ("scrum", "kanban"), ("workflow", "kanban"), ("task", "kanban"), ("architecture", "layers"),
    ("system", "layers"), ("platform", "layers"), ("steer", "helm"), ("captain", "helm"), ("command", "helm"),
    ("keynote", "lectern"), ("speech", "lectern"), ("lecture", "lectern"), ("debate", "lectern"),
    ("passport", "passport"), ("visa", "passport"), ("cycling", "bicycle"), ("bike", "bicycle"), ("commut", "bicycle"), ("tree", "tree"),
    ("icebreak", "snowflake"), ("winter", "snowflake"), ("fire", "fire-extinguisher"), ("apple", "apple"),
    ("eating", "apple"), ("nutrition", "apple"), ("pizza", "pizza"), ("noodle", "noodle-bowl"),
    ("cuisine", "noodle-bowl"), ("celebrat", "party-popper"), ("party", "party-popper"), ("birthday", "cupcake"),
    ("music", "music-note"), ("song", "music-note"), ("gaming", "gamepad"), ("game", "gamepad"),
    ("perspective", "glasses"), ("reading", "glasses"), ("drafting", "set-square"), ("measur", "set-square"),
    ("nurtur", "watering-can"), ("talent", "watering-can"), ("temperature", "thermometer"),
    ("pulse survey", "thermometer"), ("cost", "scissors"), ("attach", "paperclip"),
    ("approv", "stamp"), ("sign-off", "stamp"), ("inbox", "inbox"), ("print", "printer"), ("click", "mouse"),
    ("qr", "qr-code"), ("scan", "qr-code"), ("satellite", "satellite"), ("telecom", "satellite"),
    ("big picture", "planet"), ("space", "planet"), ("employee assistance", "lifebuoy"), ("support", "lifebuoy"),
    ("help", "lifebuoy"), ("open door", "door"), ("opportunit", "door"), ("events", "ticket"),
    ("conference", "ticket"), ("news", "newspaper"), ("public relations", "newspaper"),
    ("appreciat", "flower"), ("gratitude", "flower"), ("butterfly", "butterfly"), ("metamorph", "butterfly"),
    ("hive", "honeycomb"), ("busy", "honeycomb"), ("wisdom", "owl"), ("wise", "owl"), ("link", "chain"),
    ("depend", "chain"), ("metric", "gauge"), ("kpi", "gauge"), ("speed", "gauge"), ("pride", "rainbow"),
    ("lgbt", "rainbow"), ("switch", "toggle"), ("habit", "toggle"), ("unplug", "plug"), ("energy saving", "plug"),
    ("ergonom", "office-chair"), ("desk", "office-chair"), ("student", "backpack"), ("graduate", "backpack"),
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
    p = pal if isinstance(pal, dict) else {**PRESETS, **PRESETS4}[pal]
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
    p = pal if isinstance(pal, dict) else {**PRESETS, **PRESETS4}[pal]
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


SAMPLES4 = [("Icebreakers That Actually Work", "Team culture", "snowflake"),
            ("Fire Safety in the Office", "Safety", "fire-extinguisher"),
            ("Healthy Eating at Your Desk", "Wellbeing", "apple"),
            ("Mentoring and Growing Talent", "Development", "watering-can"),
            ("Employee Assistance and Support", "Wellbeing", "lifebuoy"),
            ("Celebrating Team Wins", "Culture", "party-popper")]


def _cards(samples, pal, scene):
    out = ['<div class="grid big">']
    for title, tag, icon in samples:
        out.append(f'<article class="card">{banner(icon, pal, scene, tag=tag, tag_icon=icon)}<div class="body">'
                   f'<h3>{html.escape(title)}</h3><p>One plain line on what the talk covers, wrapping onto a '
                   f'second line in the card.</p><span class="more">View talk</span></div></article>')
    return out + ['</div>']


def _icon_grid(head, names, pal, scene):
    out = [f'<h3 class="set">{head}</h3><div class="grid">']
    for icon in names:
        kw = ", ".join(k.strip() for k, v in KEYWORDS if v == icon) or "(no keyword)"
        mark = "◆ " if icon in FROM_REFERENCE else ""
        out.append(f'<figure>{svg(icon, pal, scene)}<figcaption><b>{mark}{icon}</b> {html.escape(kw)}'
                   '</figcaption></figure>')
    return out + ["</div>"]


def gallery(pals):
    """A check page. `pals`: name → (palette, scene, which); which = "set4" (set 4's own palettes: its sample cards
    and icons), "earlier" (the reference samples and sets 1-3) or "all"."""
    out = []
    first = [n for n in ICONS if n not in SET2 and n not in SET3 and n not in SET4 and n not in SET5]
    sets = {"set4": [("Set 5: Greek-inspired subjects (shared/tools/kti_greek.py)", SET5), ("Set 4: new subjects, in its own palettes", SET4)],
            "earlier": [("Set 3: independent of the reference cards and of sets 1–2", SET3),
                        ("Set 2: drawn independently of the reference cards", SET2),
                        ("Set 1 (◆ = redrawn from your reference cards)", first)]}
    sets["all"] = sets["set4"] + sets["earlier"]
    for name, (pal, scene, which) in pals.items():
        out.append(f'<h2>{html.escape(name.strip())} · {scene}</h2>')
        samples = SAMPLES4 if which == "set4" else [(t, tag, pick_icon(t)) for t, tag in SAMPLES]
        out += _cards(samples, pal, scene)
        for head, names in sets[which]:
            out += _icon_grid(head, names, pal, scene)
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
            'h3.set{font-size:15px;margin:22px 0 10px;color:#5A5F70}figcaption b{color:#1E2230;margin-right:4px}@media(prefers-reduced-motion:reduce){.card{transition:none}}'
            + css() + '</style></head><body><h1>SVG Style D: card art</h1><p class="lede">One flat topic icon on a '
            'drawn backdrop, for the cards of every product. Built by shared/tools/kti_cardart.py. These icons are '
            'a reference for the style, not the set to use: each page draws its own icons for its own topics. '
            'Sets 2 and 3 are drawn independently of the reference cards (set 3 of sets 1–2 too). Set 4 comes first: '
            'new subjects again, shown in four palettes of its own (ink and saffron, plum and rose, slate and lime, '
            'daylight). Each icon is shown with the title keywords that suggest it.</p>' + "".join(out) + '</body></html>')


# ---------------------------------------------------------------- export to shared/icons (2026-12-04)
EXPORT_DIR = "shared/icons"
EXPORT_PAL = "daylight"            # dark navy glyph, coral second tone, pale cut-outs: visible on light and dark


def icon_set(name):
    return 5 if name in SET5 else 4 if name in SET4 else 3 if name in SET3 else 2 if name in SET2 else 1


def default_looks():
    return {"ink-saffron": ("ink-saffron", "hills", "set4"), "plum-rose": ("plum-rose", "city", "set4"),
            "slate-lime": ("slate-lime", "waves", "set4"), "daylight": ("daylight", "hills", "set4"),
            "forest-ember": ("forest-ember", "hills", "earlier"), "violet-city": ("violet-city", "city", "earlier"),
            "palette('#0A4D5C', '#F35C46')": (palette("#0A4D5C", "#F35C46"), "waves", "earlier")}


def export(out=EXPORT_DIR):
    """Write the shared copy every product (and any agent, Python or not) can open: svg/<name>.svg (the icon alone,
    100×100, in the EXPORT_PAL colours), icons.json (sets, keywords, colours, palettes) and gallery.html."""
    import json, os
    p = {**PRESETS, **PRESETS4}[EXPORT_PAL]
    os.makedirs(os.path.join(out, "svg"), exist_ok=True)
    for old in os.listdir(os.path.join(out, "svg")):
        if old.endswith(".svg") and old[:-4] not in ICONS:
            os.remove(os.path.join(out, "svg", old))
    for name, draw in ICONS.items():
        with open(os.path.join(out, "svg", f"{name}.svg"), "w", encoding="utf-8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100" '
                    f'data-kca-g="{p["g"]}" data-kca-g2="{p["g2"]}" data-kca-d="{p["d"]}">'
                    f'{draw(p["g"], p["g2"], p["d"])}</svg>\n')
    index = {
        "about": "SVG Style D icon library: a style guide, not the icons to use (shared/rules/svg-style-guide.md). "
                 "Built by shared/tools/kti_cardart.py export; do not edit by hand.",
        "file_colours": {"g": p["g"], "g2": p["g2"], "d": p["d"]},
        "palettes": {k: v for k, v in {**PRESETS, **PRESETS4}.items()},
        "icons": [{"name": n, "set": icon_set(n), "file": f"svg/{n}.svg", "from_reference": n in FROM_REFERENCE,
                   "keywords": [k.strip() for k, v in KEYWORDS if v == n]} for n in ICONS],
    }
    with open(os.path.join(out, "icons.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(os.path.join(out, "gallery.html"), "w", encoding="utf-8") as f:
        f.write(gallery(default_looks()))
    return len(ICONS)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["icons"]:
        print(" ".join(ICONS))
    elif a[:1] == ["export"]:
        out = a[1] if len(a) > 1 else EXPORT_DIR
        print(f"{out}: {export(out)} icons → svg/, icons.json, gallery.html")
    elif a[:1] == ["gallery"] and len(a) >= 2:
        if len(a) >= 4:
            p = palette(a[2], a[3], *(a[4:5] or ["#FFFFFF"]))
            pals = {"custom": (p, "hills", "all"), "custom ": (p, "city", "all"), "custom  ": (p, "waves", "all")}
        else:
            pals = default_looks()
        open(a[1], "w", encoding="utf-8").write(gallery(pals))
        print(f"{a[1]}: {len(ICONS)} icons × {len(pals)} looks")
    else:
        print(__doc__)
