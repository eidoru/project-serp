"""SVG Style D, set 5: Greek-inspired icons (user, 2026-12-14, Greece leadership mother page, Tweaks 7: "Change all
existing SVG icons with Greek-inspired icons. Scaffold high quality SVG icons for this.").

The same drawing contract as every Style D icon (shared/tools/kti_cardart.py): f(g, g2, d) → SVG markup in a 100×100
box; g = the glyph, g2 = the second tone, d = cut-outs and details (the backdrop's colour). Flat shapes, rounded joins,
no gradients, no ids (they repeat on a page). kti_cardart.py registers them in ICONS (set 5), so `ca.svg`,
`ca.banner`, the gallery and `export` take them like any other icon.

Subjects are Greek and new to the gallery (no owl, sun, scales, bank, crown, medal, trophy: those are sets 1-4).
GREEK lists them; MEANING says what each stands for, so a page can pick by topic.
"""
import math


def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _arc(cx, cy, r, a0, a1):
    """an open arc path (degrees, 0 = right, clockwise in SVG)"""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{_f(x0)} {_f(y0)} A{_f(r)} {_f(r)} 0 {large} 1 {_f(x1)} {_f(y1)}"


def _star(cx, cy, R, r, n=4, rot=-90):
    pts = []
    for k in range(2 * n):
        a = math.radians(rot + k * 180 / n)
        rr = R if k % 2 == 0 else r
        pts.append(f"{_f(cx + rr * math.cos(a))},{_f(cy + rr * math.sin(a))}")
    return " ".join(pts)


def _gear(cx, cy, R, teeth, col, depth=5):
    pts = []
    for k in range(teeth * 4):
        a = math.radians(k * 360 / (teeth * 4) - 90)
        rr = R if k % 4 in (1, 2) else R - depth
        pts.append(f"{_f(cx + rr * math.cos(a))},{_f(cy + rr * math.sin(a))}")
    return f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="{col}" stroke-width="1.5" stroke-linejoin="round"/>'


def _sparks(x, y, col, s=1.0):
    L = [((0, 0), (4, -9)), ((7, 6), (15, 1)), ((9, 15), (18, 15))]
    return "".join(f'<line x1="{_f(x + a[0] * s)}" y1="{_f(y + a[1] * s)}" x2="{_f(x + b[0] * s)}" y2="{_f(y + b[1] * s)}" '
                   f'stroke="{col}" stroke-width="{_f(3.2 * s)}" stroke-linecap="round"/>' for a, b in L)


def _leaf(cx, cy, ang, col, rx=7.5, ry=3.4):
    return f'<ellipse cx="{_f(cx)}" cy="{_f(cy)}" rx="{rx}" ry="{ry}" transform="rotate({_f(ang)} {_f(cx)} {_f(cy)})" fill="{col}"/>'


# ---------------------------------------------------------------- architecture and objects
def ionic_column(g, g2, d):
    flutes = "".join(f'<line x1="{x}" y1="41" x2="{x}" y2="79" stroke="{d}" stroke-width="2.4" stroke-linecap="round"/>' for x in (40, 46.7, 53.3, 60))
    return (f'<rect x="20" y="12" width="60" height="7" rx="2" fill="{g}"/>'
            f'<rect x="27" y="19" width="46" height="10" rx="3" fill="{g}"/>'
            + "".join(f'<circle cx="{x}" cy="27" r="10" fill="{g}"/><circle cx="{x}" cy="27" r="6" fill="{d}"/>'
                      f'<circle cx="{x}" cy="27" r="2.6" fill="{g2}"/>' for x in (25, 75)) +
            f'<rect x="33" y="35" width="34" height="47" rx="1.5" fill="{g}"/>{flutes}'
            f'<rect x="28" y="82" width="44" height="6" rx="2" fill="{g2}"/>'
            f'<rect x="21" y="88" width="58" height="7" rx="2.5" fill="{g2}"/>')


def parthenon(g, g2, d):
    cols = "".join(f'<rect x="{x}" y="40" width="10" height="38" rx="1" fill="{g}"/>'
                   f'<line x1="{x + 5}" y1="44" x2="{x + 5}" y2="74" stroke="{d}" stroke-width="2" stroke-linecap="round"/>'
                   for x in (14, 30, 45, 60, 76))
    return (f'<polygon points="50,8 93,29 7,29" fill="{g}" stroke="{g}" stroke-width="4" stroke-linejoin="round"/>'
            f'<polygon points="50,16 79,27 21,27" fill="{d}"/><circle cx="50" cy="22.5" r="3.2" fill="{g2}"/>'
            f'<rect x="9" y="30" width="82" height="8" rx="1.5" fill="{g2}"/>'
            + "".join(f'<rect x="{x}" y="32.5" width="3" height="3" fill="{d}"/>' for x in range(14, 88, 9)) + cols +
            f'<rect x="8" y="79" width="84" height="6" rx="1.5" fill="{g}"/><rect x="3" y="86" width="94" height="8" rx="2.5" fill="{g2}"/>')


def amphora(g, g2, d):
    return (f'<path d="M42 21 C28 16 22 30 34 40" fill="none" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M58 21 C72 16 78 30 66 40" fill="none" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="36" y="7" width="28" height="7" rx="3" fill="{g}"/><rect x="42" y="13" width="16" height="13" fill="{g}"/>'
            f'<path d="M42 25 C22 31 18 52 27 69 C32 79 39 85 43 88 H57 C61 85 68 79 73 69 C82 52 78 31 58 25 Z" fill="{g}"/>'
            f'<path d="M21.5 46 H78.5 Q79.5 51 79 56 H21 Q20.5 51 21.5 46 Z" fill="{g2}"/>'
            + "".join(f'<path d="M{x} 54 V49 H{x + 5} V52 H{x + 2.5}" fill="none" stroke="{d}" stroke-width="1.8"/>' for x in range(26, 72, 8)) +
            f'<path d="M30 63 Q50 71 70 63" fill="none" stroke="{d}" stroke-width="2.4" stroke-linecap="round" opacity=".7"/>'
            f'<rect x="39" y="87" width="22" height="8" rx="2.5" fill="{g2}"/>')


def laurel(g, g2, d):
    """a victory wreath: two stems on one circle, a pair of leaves at each node pointing up the stem, tied at the foot"""
    cx, cy, r = 50, 50, 34
    out = [f'<path d="{_arc(cx, cy, r, 108, 236)}" fill="none" stroke="{g}" stroke-width="3" stroke-linecap="round"/>',
           f'<path d="{_arc(cx, cy, r, -56, 72)}" fill="none" stroke="{g}" stroke-width="3" stroke-linecap="round"/>']
    for k, a in enumerate(range(116, 236, 15)):
        for side in (1, -1):                      # 1 = the left stem, -1 = the right stem (mirrored)
            ang = a if side == 1 else 180 - a
            t = math.radians(ang)
            nx, ny = math.cos(t), math.sin(t)     # outward
            tang = ang + 90 if side == 1 else ang - 90
            tx, ty = math.cos(math.radians(tang)), math.sin(math.radians(tang))
            x, y = cx + r * nx + 4 * tx, cy + r * ny + 4 * ty
            out.append(_leaf(x + 4.2 * nx, y + 4.2 * ny, tang - 32 * side, g, 8, 3.3))
            out.append(_leaf(x - 4.2 * nx, y - 4.2 * ny, tang + 32 * side, g2, 7, 3))
    tie = (f'<path d="M50 84 L42 96 M50 84 L58 96" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
           f'<circle cx="50" cy="84" r="5" fill="{g}"/>')
    return "".join(out) + tie


def corinthian_helmet(g, g2, d):
    return (f'<path d="M14 34 C12 2 88 2 86 34 L77 33 C75 13 25 13 23 33 Z" fill="{g2}"/>'
            + "".join(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{d}" stroke-width="1.8" opacity=".55"/>'
                      for x, y, x2, y2 in ((30, 9, 33, 18), (42, 5, 43, 15), (58, 5, 57, 15), (70, 9, 67, 18))) +
            f'<path d="M22 58 C19 30 32 16 50 16 C68 16 81 30 78 58 L78 82 C78 89 71 91 65 88 L60 70 H40 L35 88 C29 91 22 89 22 82 Z" fill="{g}"/>'
            f'<path d="M27 47 Q37 40 46.5 46 L46.5 52 Q37 55 27 50 Z" fill="{d}"/>'
            f'<path d="M73 47 Q63 40 53.5 46 L53.5 52 Q63 55 73 50 Z" fill="{d}"/>'
            f'<rect x="46.5" y="58" width="7" height="34" rx="2" fill="{d}"/>'
            f'<path d="M26 36 Q50 26 74 36" fill="none" stroke="{g2}" stroke-width="3" stroke-linecap="round"/>')


def aspis(g, g2, d):
    rivets = "".join(f'<circle cx="{_f(50 + 36.5 * math.cos(math.radians(a)))}" cy="{_f(50 + 36.5 * math.sin(math.radians(a)))}" r="1.8" fill="{d}"/>'
                     for a in range(0, 360, 30))
    return (f'<circle cx="50" cy="50" r="42" fill="{g}"/>{rivets}<circle cx="50" cy="50" r="32" fill="{g2}"/>'
            f'<circle cx="50" cy="50" r="26" fill="{g}"/>'
            f'<path d="M37 66 L50 34 L63 66" fill="none" stroke="{d}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')


def trireme(g, g2, d):
    oars = "".join(f'<line x1="{x}" y1="70" x2="{x - 8}" y2="92" stroke="{g2}" stroke-width="3" stroke-linecap="round"/>' for x in range(22, 80, 9))
    return (oars + f'<rect x="47" y="10" width="4" height="48" rx="1.5" fill="{g}"/>'
            f'<path d="M29 15 H69 Q66 33 70 48 H28 Q32 33 29 15 Z" fill="{g2}"/>'
            + "".join(f'<line x1="{x}" y1="18" x2="{x}" y2="45" stroke="{d}" stroke-width="2.4" opacity=".6"/>' for x in (38, 49, 60)) +
            f'<path d="M4 54 H84 L95 42 L91 58 C85 70 69 74 50 74 H22 C13 74 6 66 4 54 Z" fill="{g}"/>'
            f'<path d="M84 63 L98 66 L84 70 Z" fill="{g}"/><circle cx="80" cy="60" r="3" fill="{d}"/>'
            f'<path d="M10 60 H76" stroke="{d}" stroke-width="2.4" stroke-linecap="round" opacity=".6"/>')


def lyre(g, g2, d):
    strings = "".join(f'<line x1="{x}" y1="27" x2="{x}" y2="79" stroke="{g2}" stroke-width="2.2"/>' for x in (39, 45, 51, 57, 63))
    return (strings +
            f'<path d="M33 84 C14 68 16 38 24 20 C26 14 33 14 33 20 C29 40 30 62 42 80 Z" fill="{g}"/>'
            f'<path d="M67 84 C86 68 84 38 76 20 C74 14 67 14 67 20 C71 40 70 62 58 80 Z" fill="{g}"/>'
            f'<rect x="20" y="22" width="60" height="7" rx="3.5" fill="{g2}"/>'
            f'<circle cx="20" cy="25.5" r="5" fill="{g}"/><circle cx="80" cy="25.5" r="5" fill="{g}"/>'
            f'<path d="M26 78 H74 Q74 94 50 94 Q26 94 26 78 Z" fill="{g}"/><circle cx="50" cy="85" r="4" fill="{d}"/>')


def scroll(g, g2, d):
    lines = "".join(f'<line x1="30" y1="{y}" x2="{x2}" y2="{y}" stroke="{d}" stroke-width="3.2" stroke-linecap="round"/>'
                    for y, x2 in ((34, 70), (42, 64), (50, 70), (58, 60), (66, 68)))
    return (f'<rect x="20" y="22" width="60" height="56" fill="{g2}"/>{lines}'
            f'<rect x="7" y="14" width="16" height="72" rx="8" fill="{g}"/><rect x="77" y="14" width="16" height="72" rx="8" fill="{g}"/>'
            f'<ellipse cx="15" cy="20" rx="4" ry="2.4" fill="{d}"/><ellipse cx="85" cy="20" rx="4" ry="2.4" fill="{d}"/>'
            f'<rect x="12" y="6" width="6" height="10" rx="2" fill="{g2}"/><rect x="82" y="6" width="6" height="10" rx="2" fill="{g2}"/>'
            f'<rect x="12" y="84" width="6" height="10" rx="2" fill="{g2}"/><rect x="82" y="84" width="6" height="10" rx="2" fill="{g2}"/>')


def torch(g, g2, d):
    return (f'<path d="M50 4 C59 16 70 22 66 35 C63 42 58 45 50 45 C42 45 37 42 34 35 C30 22 41 16 50 4 Z" fill="{g}"/>'
            f'<path d="M50 20 C55 27 59 31 56 38 Q50 43 44 38 C41 31 45 27 50 20 Z" fill="{g2}"/>'
            f'<path d="M32 44 H68 L61 58 H39 Z" fill="{g2}"/><rect x="34" y="47" width="32" height="3" fill="{d}" opacity=".6"/>'
            f'<path d="M43 58 H57 L54 94 H46 Z" fill="{g}"/>'
            f'<rect x="42" y="68" width="16" height="4" rx="2" fill="{g2}"/><rect x="43" y="80" width="14" height="4" rx="2" fill="{g2}"/>'
            + _sparks(70, 10, g2, 0.8))


def labyrinth(g, g2, d):
    rings = (f'<path d="{_arc(50, 50, 40, -70, 250)}" fill="none" stroke="{g}" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="{_arc(50, 50, 28, 110, 430)}" fill="none" stroke="{g}" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="{_arc(50, 50, 16, -70, 250)}" fill="none" stroke="{g}" stroke-width="7" stroke-linecap="round"/>'
             f'<line x1="50" y1="10" x2="50" y2="22" stroke="{g}" stroke-width="7" stroke-linecap="round"/>'
             f'<line x1="50" y1="78" x2="50" y2="90" stroke="{g}" stroke-width="7" stroke-linecap="round"/>')
    thread = (f'<path d="M64 4 Q62 12 56 12 Q44 14 44 24 Q40 34 34 40 Q30 48 34 56 Q40 64 50 62" fill="none" stroke="{g2}" '
              f'stroke-width="3" stroke-dasharray="1 5" stroke-linecap="round"/>')
    return rings + thread + f'<circle cx="50" cy="50" r="6" fill="{g2}"/>'


def sundial(g, g2, d):
    """a dial plate on a column: hour lines, the gnomon and its shadow"""
    hrs = "".join(f'<line x1="50" y1="50" x2="{_f(50 + 31 * math.cos(math.radians(a)))}" y2="{_f(50 + 10.5 * math.sin(math.radians(a)))}" '
                  f'stroke="{d}" stroke-width="2" stroke-linecap="round"/>' for a in (150, 175, 200, 225, 250, 275, 300, 325, 350, 15, 40))
    return (f'<rect x="40" y="64" width="20" height="22" fill="{g}"/><rect x="32" y="60" width="36" height="6" rx="2" fill="{g2}"/>'
            f'<rect x="27" y="86" width="46" height="8" rx="2.5" fill="{g2}"/>'
            f'<ellipse cx="50" cy="50" rx="43" ry="15" fill="{g}"/>{hrs}'
            f'<ellipse cx="50" cy="50" rx="36" ry="12" fill="none" stroke="{d}" stroke-width="1.6" opacity=".5"/>'
            f'<line x1="50" y1="51" x2="20" y2="56" stroke="{g2}" stroke-width="4.5" stroke-linecap="round" opacity=".65"/>'
            f'<polygon points="49,51 52,14 68,51" fill="{g2}" stroke="{g2}" stroke-width="2" stroke-linejoin="round"/>')


def discus(g, g2, d):
    return (f'<path d="M6 40 H30 M4 52 H26 M8 64 H30" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<g transform="rotate(-22 58 52)"><ellipse cx="58" cy="52" rx="34" ry="28" fill="{g}"/>'
            f'<ellipse cx="58" cy="52" rx="25" ry="20" fill="{d}"/><ellipse cx="58" cy="52" rx="19" ry="15" fill="{g}"/>'
            f'<ellipse cx="58" cy="52" rx="7" ry="5.5" fill="{g2}"/></g>' + _sparks(80, 10, g2, 0.8))


def tripod(g, g2, d):
    """the Delphic tripod: a bronze bowl of sacred fire on three long legs (insight, know thyself)"""
    return (f'<path d="M50 4 C58 13 66 18 63 28 C61 33 56 35 50 35 C44 35 39 33 37 28 C34 18 42 13 50 4 Z" fill="{g2}"/>'
            f'<path d="M50 16 C54 21 57 25 54 30 Q50 33 46 30 C43 25 46 21 50 16 Z" fill="{g}"/>'
            f'<line x1="34" y1="50" x2="18" y2="93" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<line x1="66" y1="50" x2="82" y2="93" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<line x1="50" y1="54" x2="50" y2="93" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<ellipse cx="50" cy="74" rx="23" ry="4.5" fill="none" stroke="{g2}" stroke-width="3.5"/>'
            f'<path d="M22 34 H78 C77 48 65 56 50 56 C35 56 23 48 22 34 Z" fill="{g}"/>'
            f'<rect x="18" y="31" width="64" height="7" rx="3.5" fill="{g2}"/>'
            + "".join(f'<rect x="{x}" y="43" width="4" height="4" fill="{d}"/>' for x in range(32, 68, 8)) +
            f'<path d="M14 93 H22 M46 93 H54 M78 93 H86" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>')


def winged_sandal(g, g2, d):
    """Hermes' winged sandal: a sole, crossed straps up to an ankle ring, a three-feather wing at the ankle"""
    return (f'<path d="M34 46 C22 40 10 40 2 44 C10 49 18 52 30 54 Z" fill="{g}"/>'
            f'<path d="M34 42 C24 31 13 26 4 27 C9 35 18 43 30 49 Z" fill="{g}"/>'
            f'<path d="M36 40 C32 27 26 16 17 10 C16 23 22 34 32 44 Z" fill="{g}"/>'
            f'<path d="M10 44 L26 51 M12 31 L28 45 M20 18 L30 39" stroke="{d}" stroke-width="2" stroke-linecap="round" opacity=".6"/>'
            f'<ellipse cx="38" cy="48" rx="10" ry="4.5" fill="none" stroke="{g2}" stroke-width="4"/>'
            f'<path d="M30 72 L44 50 M48 72 L34 52 M52 72 L66 58 M68 72 L56 60" stroke="{g2}" stroke-width="4.5" stroke-linecap="round"/>'
            f'<path d="M22 72 Q20 62 28 56" fill="none" stroke="{g2}" stroke-width="4.5" stroke-linecap="round"/>'
            f'<path d="M10 80 Q10 72 20 72 H70 Q90 72 90 80 Q90 87 80 87 H18 Q10 87 10 80 Z" fill="{g}"/>'
            f'<path d="M18 80 H82" stroke="{d}" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="2 5" opacity=".7"/>')


def asclepius_rod(g, g2, d):
    return (f'<rect x="46" y="8" width="8" height="86" rx="4" fill="{g}"/>'
            f'<path d="M50 86 C28 80 28 67 50 62 C72 57 72 45 50 41 C30 37 32 25 50 22 C57 21 61 17 60 13" fill="none" '
            f'stroke="{g2}" stroke-width="7" stroke-linecap="round"/>'
            f'<ellipse cx="62" cy="11" rx="7" ry="5" fill="{g2}" transform="rotate(-20 62 11)"/><circle cx="64" cy="10" r="1.6" fill="{d}"/>')


def caduceus(g, g2, d):
    return (f'<path d="M46 18 C34 10 20 12 10 20 C22 24 34 24 46 24 Z" fill="{g2}"/>'
            f'<path d="M54 18 C66 10 80 12 90 20 C78 24 66 24 54 24 Z" fill="{g2}"/>'
            f'<path d="M16 21 L38 21 M84 21 L62 21" stroke="{d}" stroke-width="1.8" opacity=".55"/>'
            f'<rect x="46" y="12" width="8" height="82" rx="4" fill="{g}"/><circle cx="50" cy="10" r="6" fill="{g}"/>'
            f'<path d="M50 88 C32 82 32 70 50 64 C68 58 68 46 50 40 C36 35 38 30 44 28" fill="none" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M50 88 C68 82 68 70 50 64 C32 58 32 46 50 40 C64 35 62 30 56 28" fill="none" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="44" cy="28" r="3.5" fill="{g2}"/><circle cx="56" cy="28" r="3.5" fill="{g2}"/>')


def ostrakon(g, g2, d):
    return (f'<path d="M18 30 L44 13 L79 21 L89 52 L72 85 L34 89 L11 62 Z" fill="{g}" stroke="{g}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M60 18 L56 34 L64 44" fill="none" stroke="{g2}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M26 64 L33 44 L40 64 M28.5 57 H37.5" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M57 44 H46 L52 54 L46 64 H57" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M63 64 H68 Q62 58 64 51 Q67 45 72 51 Q75 58 69 64 H74" fill="none" stroke="{d}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M28 74 H70" stroke="{g2}" stroke-width="3.4" stroke-linecap="round"/>')


def meander_tile(g, g2, d):
    return (f'<rect x="10" y="10" width="80" height="80" rx="10" fill="{g}"/>'
            f'<rect x="16" y="16" width="68" height="68" rx="6" fill="none" stroke="{d}" stroke-width="2" opacity=".5"/>'
            f'<path d="M26 74 V26 H74 V66 H38 V38 H62 V54 H50" fill="none" stroke="{g2}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')


def abacus(g, g2, d):
    rods = (34, 48, 62, 76)
    beads = {34: (24, 33, 42, 66), 48: (24, 50, 59, 68), 62: (24, 33, 59, 68, 77), 76: (24, 42, 68)}
    return (f'<rect x="8" y="14" width="84" height="76" rx="7" fill="{g}"/><rect x="15" y="21" width="70" height="62" rx="3" fill="{d}"/>'
            + "".join(f'<line x1="15" y1="{y}" x2="85" y2="{y}" stroke="{g}" stroke-width="2.4"/>' for y in rods)
            + "".join(f'<rect x="{x - 4}" y="{y - 5}" width="8" height="10" rx="3" fill="{g2}"/>' for y, xs in beads.items() for x in xs)
            + f'<line x1="15" y1="27" x2="85" y2="27" stroke="{g}" stroke-width="3"/>'
            f'<rect x="4" y="88" width="14" height="6" rx="2" fill="{g2}"/><rect x="82" y="88" width="14" height="6" rx="2" fill="{g2}"/>')


def _mask(cx, cy, col, d, smile, s=1.0):
    def P(x, y):
        return f"{_f(cx + x * s)} {_f(cy + y * s)}"
    face = (f'<path d="M{P(-21, -22)} Q{P(0, -31)} {P(21, -22)} Q{P(25, 2)} {P(14, 19)} Q{P(0, 30)} {P(-14, 19)} '
            f'Q{P(-25, 2)} {P(-21, -22)} Z" fill="{col}"/>')
    brow = 3 if smile else -3
    eyes = (f'<path d="M{P(-15, -6 + brow)} Q{P(-9, -13)} {P(-3, -6 + brow)} Q{P(-9, -2)} {P(-15, -6 + brow)} Z" fill="{d}"/>'
            f'<path d="M{P(3, -6 + brow)} Q{P(9, -13)} {P(15, -6 + brow)} Q{P(9, -2)} {P(3, -6 + brow)} Z" fill="{d}"/>')
    mouth = (f'<path d="M{P(-11, 8)} Q{P(0, 21)} {P(11, 8)} Q{P(0, 13)} {P(-11, 8)} Z" fill="{d}"/>' if smile else
             f'<path d="M{P(-10, 15)} Q{P(0, 4)} {P(10, 15)} Q{P(0, 10)} {P(-10, 15)} Z" fill="{d}"/>')
    return face + eyes + mouth


def theatre_masks(g, g2, d):
    return (f'<path d="M80 52 Q90 66 84 82 M74 56 Q80 70 72 84" fill="none" stroke="{g2}" stroke-width="3.5" stroke-linecap="round"/>'
            + _mask(62, 36, g2, d, False, 0.95)
            + f'<path d="M22 72 Q12 84 20 96 M28 76 Q22 88 30 96" fill="none" stroke="{g}" stroke-width="3.5" stroke-linecap="round"/>'
            + _mask(38, 60, g, d, True, 1.0))


def clepsydra(g, g2, d):
    return (f'<rect x="64" y="12" width="7" height="80" rx="2.5" fill="{g2}"/><rect x="40" y="12" width="31" height="6" rx="3" fill="{g2}"/>'
            f'<path d="M14 18 H56 L51 38 Q35 47 19 38 Z" fill="{g}"/><path d="M17 24 H53" stroke="{g2}" stroke-width="3" stroke-linecap="round"/>'
            f'<rect x="33" y="42" width="5" height="7" rx="1.5" fill="{g}"/>'
            f'<circle cx="35.5" cy="55" r="2.6" fill="{g2}"/><circle cx="35.5" cy="62" r="2" fill="{g2}"/>'
            f'<path d="M18 66 H54 V86 Q54 92 48 92 H24 Q18 92 18 86 Z" fill="{g}"/>'
            f'<rect x="40" y="70" width="9" height="18" rx="2" fill="{d}"/><rect x="40" y="79" width="9" height="9" rx="2" fill="{g2}"/>'
            + "".join(f'<line x1="23" y1="{y}" x2="31" y2="{y}" stroke="{d}" stroke-width="2.2" stroke-linecap="round"/>' for y in (72, 78, 84)) +
            f'<rect x="10" y="91" width="70" height="5" rx="2.5" fill="{g2}"/>')


def philosopher_bust(g, g2, d):
    return (f'<path d="M24 88 Q28 71 42 70 H58 Q72 71 76 88 Z" fill="{g}"/>'
            f'<path d="M40 14 C56 9 71 18 72 32 L77 41 L72 43 L72 47 Q74 52 70 54 L68 58 Q63 63 57 62 L55 70 H38 L37 59 Q27 50 28 36 Q29 19 40 14 Z" fill="{g}"/>'
            f'<path d="M55 52 Q66 55 68 61 Q66 74 54 75 Q43 75 40 64 Q46 58 55 52 Z" fill="{g2}"/>'
            f'<path d="M46 62 Q50 67 47 72 M54 62 Q58 68 55 73 M61 60 Q64 66 62 71" fill="none" stroke="{d}" stroke-width="1.8" stroke-linecap="round" opacity=".6"/>'
            f'<path d="M31 30 Q45 20 66 23" fill="none" stroke="{d}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<circle cx="62" cy="37" r="2.2" fill="{d}"/>'
            f'<rect x="20" y="88" width="60" height="7" rx="2.5" fill="{g2}"/>')


def phalanx(g, g2, d):
    spears = "".join(f'<line x1="{x}" y1="96" x2="{x}" y2="16" stroke="{g}" stroke-width="3.5" stroke-linecap="round"/>'
                     f'<polygon points="{x - 5},18 {x},4 {x + 5},18" fill="{g}" stroke="{g}" stroke-width="2" stroke-linejoin="round"/>' for x in (24, 50, 76))
    def sh(cx, cy, col):
        return (f'<circle cx="{cx}" cy="{cy}" r="20" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="14" fill="none" stroke="{d}" stroke-width="2.4"/>'
                f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="{d}"/>')
    return spears + sh(27, 62, g) + sh(73, 62, g) + sh(50, 58, g2)


def oil_lamp(g, g2, d):
    return (f'<path d="M88 38 C81 30 85 20 91 11 C94 21 98 28 94 35 Q92 39 88 38 Z" fill="{g2}"/>'
            f'<circle cx="16" cy="56" r="9" fill="none" stroke="{g}" stroke-width="6"/>'
            f'<path d="M14 64 Q14 49 40 47 H62 Q75 47 83 40 L90 42 Q88 54 75 60 Q64 72 40 72 Q14 72 14 64 Z" fill="{g}"/>'
            f'<circle cx="42" cy="57" r="5" fill="{d}"/><path d="M26 66 Q40 70 60 66" fill="none" stroke="{d}" stroke-width="2.2" stroke-linecap="round" opacity=".6"/>'
            f'<rect x="28" y="72" width="28" height="7" rx="2.5" fill="{g2}"/>' + _sparks(70, 8, g2, 0.7))


def dolphin(g, g2, d):
    return (f'<path d="M8 86 Q22 78 34 86 T60 86 T86 86" fill="none" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M46 32 Q52 16 64 14 Q59 25 59 34 Z" fill="{g}"/>'
            f'<path d="M12 72 C18 40 58 24 82 40 Q90 45 97 45 Q91 52 82 52 C70 52 58 48 44 53 C31 57 22 65 19 76 Z" fill="{g}"/>'
            f'<path d="M12 72 L3 64 Q10 66 15 62 Z M19 76 L13 86 Q18 82 23 82 Z" fill="{g}"/>'
            f'<path d="M26 62 C38 51 58 48 80 49" fill="none" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle cx="78" cy="42" r="2.4" fill="{d}"/>')


def mosaic(g, g2, d):
    grid = ["gbgb", "bggb", "bggb", "gbgb"]
    pat = {(0, 0): g, (0, 3): g, (3, 0): g, (3, 3): g, (1, 1): g2, (1, 2): g2, (2, 1): g2, (2, 2): g2}
    out = []
    for r in range(4):
        for c in range(4):
            col = pat.get((r, c), g2 if (r + c) % 2 else g)
            out.append(f'<rect x="{9 + c * 21}" y="{9 + r * 21}" width="19" height="19" rx="4" fill="{col}"/>')
    return "".join(out) + f'<polygon points="50,33 67,50 50,67 33,50" fill="{d}"/><polygon points="50,42 58,50 50,58 42,50" fill="{g}"/>'


def lever(g, g2, d):
    return (f'<rect x="28" y="86" width="48" height="7" rx="3.5" fill="{g}"/>'
            f'<polygon points="40,86 52,62 64,86" fill="{g2}" stroke="{g2}" stroke-width="3" stroke-linejoin="round"/>'
            f'<line x1="8" y1="80" x2="90" y2="44" stroke="{g}" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="80" cy="32" r="13" fill="{g}"/><ellipse cx="80" cy="32" rx="5.5" ry="13" fill="none" stroke="{d}" stroke-width="2"/>'
            f'<line x1="67" y1="32" x2="93" y2="32" stroke="{d}" stroke-width="2"/>'
            f'<rect x="12" y="50" width="6" height="16" rx="2" fill="{g2}"/><polygon points="7,64 23,64 15,75" fill="{g2}"/>')


def antikythera(g, g2, d):
    ticks = "".join(f'<line x1="{_f(42 + 15 * math.cos(math.radians(a)))}" y1="{_f(56 + 15 * math.sin(math.radians(a)))}" '
                    f'x2="{_f(42 + 18 * math.cos(math.radians(a)))}" y2="{_f(56 + 18 * math.sin(math.radians(a)))}" stroke="{g}" stroke-width="1.8"/>'
                    for a in range(0, 360, 30))
    return (_gear(76, 24, 16, 10, g2, 4) + f'<circle cx="76" cy="24" r="5" fill="{d}"/>'
            + _gear(42, 56, 38, 18, g, 5) + f'<circle cx="42" cy="56" r="21" fill="{d}"/>' + ticks
            + f'<line x1="42" y1="56" x2="54" y2="44" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="42" y1="56" x2="33" y2="62" stroke="{g}" stroke-width="3.5" stroke-linecap="round"/><circle cx="42" cy="56" r="3.5" fill="{g2}"/>')


def wax_tablet(g, g2, d):
    return (f'<rect x="8" y="16" width="40" height="66" rx="5" fill="{g}"/><rect x="52" y="16" width="40" height="66" rx="5" fill="{g}"/>'
            f'<rect x="14" y="23" width="28" height="52" rx="2" fill="{g2}"/><rect x="58" y="23" width="28" height="52" rx="2" fill="{g2}"/>'
            + "".join(f'<path d="M62 {y} q4 -3 8 0 t8 0 t5 -1" fill="none" stroke="{d}" stroke-width="2" stroke-linecap="round"/>' for y in (32, 41, 50))
            + "".join(f'<circle cx="50" cy="{y}" r="2.4" fill="{d}"/>' for y in (30, 49, 68)) +
            f'<line x1="60" y1="94" x2="93" y2="58" stroke="{g}" stroke-width="4.5" stroke-linecap="round"/>'
            f'<polygon points="58,96 61,88 66,92" fill="{g}"/>')


def bronze_mirror(g, g2, d):
    return (f'<circle cx="50" cy="36" r="29" fill="{g}"/><circle cx="50" cy="36" r="23" fill="{g2}"/>'
            f'<path d="{_arc(50, 36, 17, 200, 250)}" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M38 64 Q50 70 62 64 L57 72 H43 Z" fill="{g}"/><circle cx="38" cy="66" r="4" fill="{g}"/><circle cx="62" cy="66" r="4" fill="{g}"/>'
            f'<rect x="45" y="71" width="10" height="17" rx="3" fill="{g}"/><rect x="43" y="78" width="14" height="4" rx="2" fill="{g2}"/>'
            f'<rect x="34" y="88" width="32" height="7" rx="3" fill="{g2}"/>')


def pomegranate(g, g2, d):
    seeds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="3" ry="3.8" fill="{g2}"/>' for x, y in ((60, 58), (68, 56), (64, 65), (72, 64), (58, 70), (68, 73), (76, 70)))
    return (f'<path d="M38 28 L39 13 L45 21 L50 10 L55 21 L61 13 L62 28 Z" fill="{g}" stroke="{g}" stroke-width="2" stroke-linejoin="round"/>'
            f'<circle cx="50" cy="58" r="33" fill="{g}"/>'
            f'<path d="M52 58 L84 50 A33 33 0 0 1 70 86 Z" fill="{d}"/>{seeds}'
            f'<path d="{_arc(50, 58, 25, 150, 215)}" fill="none" stroke="{d}" stroke-width="2.6" stroke-linecap="round" opacity=".6"/>')


def _figure(cx, top, col, d, s=1.0):
    def P(x, y):
        return f"{_f(cx + x * s)} {_f(top + y * s)}"
    return (f'<circle cx="{_f(cx)}" cy="{_f(top + 9 * s)}" r="{_f(9 * s)}" fill="{col}"/>'
            f'<path d="M{P(-9, 21)} Q{P(0, 17)} {P(9, 21)} L{P(16, 64)} L{P(-16, 64)} Z" fill="{col}" stroke="{col}" stroke-width="{_f(3 * s)}" stroke-linejoin="round"/>'
            f'<path d="M{P(-9, 34)} Q{P(0, 38)} {P(9, 34)} M{P(-3, 42)} L{P(-5, 60)} M{P(4, 42)} L{P(6, 60)}" fill="none" stroke="{d}" stroke-width="{_f(1.8 * s)}" stroke-linecap="round" opacity=".55"/>')


def chorus(g, g2, d):
    return (_figure(24, 26, g2, d, 0.86) + _figure(76, 26, g2, d, 0.86) + _figure(50, 14, g, d, 1.0)
            + f'<rect x="8" y="86" width="84" height="8" rx="3" fill="{g2}"/>')


def salpinx(g, g2, d):
    return (f'<g transform="rotate(-28 50 50)">'
            f'<path d="M30 54 H56 V76 L43 70 L30 76 Z" fill="{g2}"/>'
            + "".join(f'<rect x="{x}" y="60" width="4" height="4" fill="{d}"/>' for x in (34, 41, 48)) +
            f'<rect x="8" y="46" width="62" height="8" rx="3" fill="{g}"/>'
            f'<path d="M66 50 L92 31 Q98 50 92 69 Z" fill="{g}" stroke="{g}" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="3" y="43" width="8" height="14" rx="2.5" fill="{g2}"/>'
            f'<rect x="24" y="44" width="4" height="12" rx="1.5" fill="{g2}"/><rect x="46" y="44" width="4" height="12" rx="1.5" fill="{g2}"/></g>'
            + _sparks(80, 6, g2, 0.8))


def cycladic_chapel(g, g2, d):
    return (f'<path d="M30 42 A20 20 0 0 1 70 42 Z" fill="{g2}"/><rect x="48" y="14" width="4" height="10" rx="1.5" fill="{g}"/>'
            f'<rect x="44.5" y="17" width="11" height="3.5" rx="1.5" fill="{g}"/>'
            f'<rect x="18" y="42" width="64" height="48" rx="2" fill="{g}"/>'
            f'<path d="M43 90 V70 Q43 63 50 63 Q57 63 57 70 V90 Z" fill="{d}"/>'
            f'<rect x="26" y="52" width="10" height="10" rx="1.5" fill="{d}"/><rect x="64" y="52" width="10" height="10" rx="1.5" fill="{d}"/>'
            f'<path d="M82 90 H94 V84 H88 V78 H82" fill="{g2}"/><rect x="6" y="90" width="88" height="6" rx="3" fill="{g2}"/>')


def beacon(g, g2, d):
    return (f'<path d="M50 4 C62 18 70 26 64 38 H36 C30 26 38 18 50 4 Z" fill="{g2}"/>'
            f'<path d="M50 18 C56 25 59 30 56 37 H44 C41 30 44 25 50 18 Z" fill="{g}"/>'
            f'<rect x="29" y="38" width="42" height="8" rx="2" fill="{g2}"/>'
            f'<path d="M34 94 L38 46 H62 L66 94 Z" fill="{g}"/>'
            f'<path d="M37 60 H63 M36 74 H64 M50 46 V60 M44 60 V74 M56 60 V74 M50 74 V94" stroke="{d}" stroke-width="2" opacity=".6"/>'
            f'<path d="M20 22 Q14 30 20 38 M80 22 Q86 30 80 38 M12 16 Q4 30 12 44 M88 16 Q96 30 88 44" fill="none" stroke="{g2}" stroke-width="3.5" stroke-linecap="round"/>')


def greek_bow(g, g2, d):
    return (f'<line x1="32" y1="12" x2="32" y2="88" stroke="{g2}" stroke-width="2.5"/>'
            f'<path d="M32 12 Q78 50 32 88" fill="none" stroke="{g}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="32" cy="12" r="4.5" fill="{g}"/><circle cx="32" cy="88" r="4.5" fill="{g}"/>'
            f'<line x1="14" y1="50" x2="86" y2="50" stroke="{g}" stroke-width="4.5" stroke-linecap="round"/>'
            f'<polygon points="84,41 98,50 84,59" fill="{g2}" stroke="{g2}" stroke-width="2" stroke-linejoin="round"/>'
            f'<polygon points="6,42 18,48 18,52 6,58 12,50" fill="{g2}"/>')


def dialogue(g, g2, d):
    def head(col, m):
        def X(x):
            return _f(x if m > 0 else 100 - x)
        return (f'<path d="M{X(8)} 90 V66 Q{X(4)} 58 {X(6)} 50 Q{X(8)} 28 {X(24)} 24 Q{X(38)} 22 {X(41)} 36 L{X(45)} 44 L{X(41)} 46 '
                f'Q{X(43)} 52 {X(39)} 54 L{X(37)} 62 Q{X(31)} 66 {X(25)} 64 V90 Z" fill="{col}"/>'
                f'<circle cx="{X(32)}" cy="38" r="2" fill="{d}"/>')
    return (head(g, 1) + head(g2, -1)
            + f'<circle cx="43" cy="18" r="3" fill="{g}"/><circle cx="50" cy="14" r="3" fill="{g2}"/><circle cx="57" cy="18" r="3" fill="{g}"/>')


def ouroboros(g, g2, d):
    scales = "".join(f'<circle cx="{_f(50 + 32 * math.cos(math.radians(a)))}" cy="{_f(50 + 32 * math.sin(math.radians(a)))}" r="1.8" fill="{d}"/>'
                     for a in range(-40, 230, 22))
    return (f'<path d="{_arc(50, 50, 32, 230, 300)}" fill="none" stroke="{g2}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="{_arc(50, 50, 32, -55, 232)}" fill="none" stroke="{g}" stroke-width="12" stroke-linecap="round"/>{scales}'
            f'<ellipse cx="72" cy="24" rx="10" ry="8" fill="{g}" transform="rotate(40 72 24)"/>'
            f'<circle cx="74" cy="21" r="2" fill="{d}"/>'
            f'<path d="M66 31 L62 35" stroke="{d}" stroke-width="2" stroke-linecap="round"/>')


def column_chart(g, g2, d):
    def col(x, h):
        top = 86 - h
        return (f'<rect x="{x - 3}" y="{top}" width="24" height="6" rx="1.5" fill="{g2}"/><rect x="{x}" y="{top + 6}" width="18" height="{h - 6}" fill="{g}"/>'
                f'<line x1="{x + 6}" y1="{top + 10}" x2="{x + 6}" y2="82" stroke="{d}" stroke-width="2" stroke-linecap="round"/>'
                f'<line x1="{x + 12}" y1="{top + 10}" x2="{x + 12}" y2="82" stroke="{d}" stroke-width="2" stroke-linecap="round"/>')
    return (col(14, 30) + col(41, 46) + col(68, 62)
            + f'<rect x="6" y="86" width="88" height="8" rx="2.5" fill="{g2}"/>'
            f'<path d="M10 40 L36 24 L52 30 L74 10" fill="none" stroke="{g2}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polygon points="66,8 80,4 76,18" fill="{g2}" stroke="{g2}" stroke-width="2" stroke-linejoin="round"/>')


def _cloud(cx, cy, col, s=1.0):
    return (f'<circle cx="{_f(cx - 8 * s)}" cy="{_f(cy)}" r="{_f(6 * s)}" fill="{col}"/><circle cx="{_f(cx + 1 * s)}" cy="{_f(cy - 4 * s)}" r="{_f(8 * s)}" fill="{col}"/>'
            f'<circle cx="{_f(cx + 10 * s)}" cy="{_f(cy)}" r="{_f(6 * s)}" fill="{col}"/><rect x="{_f(cx - 14 * s)}" y="{_f(cy)}" width="{_f(30 * s)}" height="{_f(6 * s)}" rx="{_f(3 * s)}" fill="{col}"/>')


def olympus(g, g2, d):
    return (f'<path d="M3 92 L35 36 L47 48 L60 22 L97 92 Z" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M51 39 L60 22 L69 39 L64 35 L60 41 L56 35 Z" fill="{g2}"/>'
            f'<path d="M30 45 L35 36 L40 41 Z" fill="{g2}"/>'
            + _cloud(24, 66, g2) + _cloud(76, 74, g2, 0.85) +
            f'<polygon points="82,4 74,18 80,18 75,30 88,14 82,14 87,4" fill="{g2}" stroke="{g2}" stroke-width="1.5" stroke-linejoin="round"/>')


def olive_tree(g, g2, d):
    olives = "".join(f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="3.4" fill="{d}"/>' for x, y in ((30, 36), (44, 24), (60, 30), (72, 42), (52, 44), (38, 48)))
    return (f'<path d="M44 92 C46 78 40 70 44 60 C46 53 51 51 49 45 L56 45 C58 54 54 58 56 66 C58 76 56 84 58 92 Z" fill="{g2}"/>'
            f'<path d="M46 64 C40 58 34 58 30 54 M56 60 C62 56 68 56 72 52" fill="none" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle cx="32" cy="40" r="17" fill="{g}"/><circle cx="52" cy="28" r="19" fill="{g}"/><circle cx="70" cy="40" r="16" fill="{g}"/>'
            f'<circle cx="50" cy="46" r="14" fill="{g}"/>{olives}<rect x="20" y="91" width="60" height="5" rx="2.5" fill="{g2}"/>')


def herm(g, g2, d):
    return (f'<path d="M62 54 H84 L93 61 L84 68 H62 Z" fill="{g2}" stroke="{g2}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M66 61 H82" stroke="{d}" stroke-width="2.4" stroke-linecap="round" opacity=".6"/>'
            f'<rect x="37" y="40" width="26" height="48" rx="1.5" fill="{g}"/><rect x="31" y="42" width="38" height="7" rx="3" fill="{g2}"/>'
            f'<circle cx="50" cy="25" r="13" fill="{g}"/>'
            f'<path d="M40 30 Q50 46 60 30 Q58 40 50 42 Q42 40 40 30 Z" fill="{g2}"/>'
            f'<path d="M38 20 Q50 10 62 20" fill="none" stroke="{d}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<rect x="29" y="88" width="42" height="7" rx="2.5" fill="{g2}"/>')


def constellation(g, g2, d):
    pts = [(14, 72, 7), (33, 46, 6), (56, 56, 8), (71, 26, 9), (87, 42, 6), (63, 85, 6)]
    lines = "M14 72 L33 46 L56 56 L71 26 L87 42 M56 56 L63 85"
    return (f'<path d="{lines}" fill="none" stroke="{g2}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            + "".join(f'<polygon points="{_star(x, y, r, r * 0.38)}" fill="{g}" stroke="{g}" stroke-width="1.5" stroke-linejoin="round"/>' for x, y, r in pts)
            + f'<circle cx="24" cy="18" r="2.4" fill="{g2}"/><circle cx="44" cy="12" r="1.8" fill="{g2}"/><circle cx="88" cy="74" r="2" fill="{g2}"/>')


def dexiosis(g, g2, d):
    """a grave stele's relief of two clasped right hands (agreement, partnership)"""
    return (f'<path d="M18 92 V22 Q18 14 26 12 L50 5 L74 12 Q82 14 82 22 V92 Z" fill="{g}"/>'
            f'<circle cx="50" cy="15" r="3" fill="{d}"/>'
            f'<rect x="25" y="27" width="50" height="52" rx="4" fill="{d}"/>'
            f'<rect x="21" y="55" width="30" height="13" rx="6.5" fill="{g2}" transform="rotate(-16 36 61)"/>'
            f'<rect x="49" y="55" width="30" height="13" rx="6.5" fill="{g2}" transform="rotate(16 64 61)"/>'
            f'<rect x="24" y="61" width="7" height="13" rx="2" fill="{g}" transform="rotate(-16 27 67)"/>'
            f'<rect x="69" y="61" width="7" height="13" rx="2" fill="{g}" transform="rotate(16 73 67)"/>'
            f'<ellipse cx="50" cy="54" rx="12" ry="9" fill="{g2}"/>'
            f'<path d="M43 49 Q47 56 43 61 M49 47 Q53 55 49 62 M55 48 Q59 55 55 61" fill="none" stroke="{d}" stroke-width="1.8" stroke-linecap="round" opacity=".75"/>'
            f'<ellipse cx="52" cy="45" rx="5" ry="3.2" fill="{g2}" transform="rotate(-20 52 45)"/>'
            f'<rect x="12" y="88" width="76" height="7" rx="2.5" fill="{g2}"/>')


def anvil(g, g2, d):
    return (f'<g transform="rotate(-35 66 22)"><rect x="62" y="20" width="6" height="34" rx="2.5" fill="{g2}"/>'
            f'<rect x="52" y="10" width="28" height="13" rx="2.5" fill="{g}"/></g>'
            f'<path d="M12 42 H72 Q85 42 92 34 Q90 52 74 54 H64 V62 Q64 68 70 70 H76 V80 H24 V70 H30 Q36 68 36 62 V54 H24 Q12 54 12 42 Z" fill="{g}"/>'
            f'<rect x="18" y="80" width="64" height="11" rx="2.5" fill="{g2}"/>' + _sparks(22, 18, g2, 0.8))


def astrolabe(g, g2, d):
    ticks = "".join(f'<line x1="{_f(50 + 34 * math.cos(math.radians(a)))}" y1="{_f(54 + 34 * math.sin(math.radians(a)))}" '
                    f'x2="{_f(50 + 38 * math.cos(math.radians(a)))}" y2="{_f(54 + 38 * math.sin(math.radians(a)))}" stroke="{d}" stroke-width="1.8"/>'
                    for a in range(0, 360, 15))
    return (f'<circle cx="50" cy="8" r="5" fill="none" stroke="{g}" stroke-width="3.5"/><rect x="45" y="11" width="10" height="7" rx="2" fill="{g}"/>'
            f'<circle cx="50" cy="54" r="40" fill="{g}"/>{ticks}<circle cx="50" cy="54" r="30" fill="{d}"/><circle cx="50" cy="54" r="24" fill="{g}"/>'
            f'<circle cx="50" cy="54" r="16" fill="{d}"/>'
            f'<path d="M50 30 L58 54 L50 78 L42 54 Z" fill="none" stroke="{g}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<line x1="22" y1="72" x2="78" y2="36" stroke="{g2}" stroke-width="6" stroke-linecap="round"/><circle cx="50" cy="54" r="4" fill="{g2}"/>')


def kylix(g, g2, d):
    return (f'<path d="M12 40 Q1 40 5 50 Q9 56 18 50" fill="none" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M88 40 Q99 40 95 50 Q91 56 82 50" fill="none" stroke="{g}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M8 36 H92 Q88 62 50 64 Q12 62 8 36 Z" fill="{g}"/>'
            f'<path d="M16 43 H84" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            + "".join(f'<rect x="{x}" y="49" width="4" height="4" fill="{d}"/>' for x in range(24, 76, 8)) +
            f'<rect x="45" y="63" width="10" height="16" fill="{g}"/><path d="M28 86 Q28 78 50 78 Q72 78 72 86 Z" fill="{g2}"/>'
            f'<rect x="26" y="86" width="48" height="6" rx="3" fill="{g2}"/>')


def herakles_knot(g, g2, d):
    return (f'<path d="M50 50 C30 26 8 32 8 50 C8 68 30 74 50 50" fill="none" stroke="{g}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M50 50 C70 26 92 32 92 50 C92 68 70 74 50 50" fill="none" stroke="{g2}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M50 50 C44 43 38 37 32 34" fill="none" stroke="{g}" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="50" cy="50" r="8" fill="{g}"/><circle cx="50" cy="50" r="3.5" fill="{d}"/>'
            f'<path d="M30 70 L22 92 M70 70 L78 92" stroke="{g2}" stroke-width="5" stroke-linecap="round"/>')


def krepis(g, g2, d):
    return (f'<rect x="6" y="78" width="88" height="13" rx="2.5" fill="{g}"/><rect x="18" y="63" width="64" height="13" rx="2.5" fill="{g}"/>'
            f'<rect x="30" y="48" width="40" height="13" rx="2.5" fill="{g}"/>'
            f'<path d="M14 84 H86 M26 69 H74 M38 54 H62" stroke="{d}" stroke-width="2" stroke-linecap="round" opacity=".5"/>'
            f'<rect x="38" y="22" width="7" height="26" fill="{g2}"/><rect x="55" y="22" width="7" height="26" fill="{g2}"/>'
            f'<rect x="34" y="16" width="32" height="6" rx="2" fill="{g2}"/>'
            f'<path d="M10 66 L30 40" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<polygon points="24,38 34,34 32,45" fill="{g2}" stroke="{g2}" stroke-width="2" stroke-linejoin="round"/>')


def phoenix(g, g2, d):
    return (f'<path d="M47 46 C30 44 14 30 9 10 C21 21 31 25 39 25 C32 19 30 13 31 6 C41 19 46 32 48 46 Z" fill="{g2}"/>'
            f'<path d="M53 46 C70 44 86 30 91 10 C79 21 69 25 61 25 C68 19 70 13 69 6 C59 19 54 32 52 46 Z" fill="{g2}"/>'
            f'<path d="M50 70 C44 80 39 86 32 95 C45 91 48 85 50 80 C52 85 55 91 68 95 C61 86 56 80 50 70 Z" fill="{g2}"/>'
            f'<path d="M50 30 C57 40 57 60 50 74 C43 60 43 40 50 30 Z" fill="{g}"/>'
            f'<circle cx="50" cy="24" r="8" fill="{g}"/><polygon points="56,23 63,26 56,28" fill="{g2}"/>'
            f'<path d="M47 17 Q44 9 50 6 Q49 11 52 16" fill="{g}"/><circle cx="52" cy="23" r="1.8" fill="{d}"/>')


def stoa(g, g2, d):
    cols = "".join(f'<rect x="{x}" y="38" width="6" height="40" rx="1" fill="{g}"/>' for x in range(11, 90, 13))
    aw = "".join(f'<path d="M{x} 46 q3.25 6 6.5 0" fill="{g2}"/>' for x in range(17, 82, 13))
    return (f'<polygon points="5,30 50,13 95,30" fill="{g}" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="7" y="30" width="86" height="8" rx="1.5" fill="{g2}"/>{cols}'
            + "".join(f'<rect x="{x}" y="38" width="7" height="8" fill="{g2}"/>' for x in range(17, 82, 13)) + aw
            + "".join(f'<circle cx="{x + 3.5}" cy="72" r="4" fill="{g2}"/>' for x in (17, 43, 69)) +
            f'<rect x="5" y="78" width="90" height="6" rx="1.5" fill="{g2}"/><rect x="2" y="85" width="96" height="8" rx="2.5" fill="{g}"/>')


def drachma(g, g2, d):
    return (f'<ellipse cx="64" cy="76" rx="28" ry="9" fill="{g2}"/><rect x="36" y="64" width="56" height="12" fill="{g2}"/>'
            f'<ellipse cx="64" cy="64" rx="28" ry="9" fill="{g}"/>'
            f'<circle cx="38" cy="40" r="30" fill="{g}"/><circle cx="38" cy="40" r="24" fill="none" stroke="{d}" stroke-width="2" stroke-dasharray="2 3.5"/>'
            f'<path d="M26 52 C24 34 32 24 42 24 C50 24 54 30 52 36 L48 37 L50 42 C46 44 44 48 46 52 Z" fill="{g2}"/>'
            f'<path d="M30 26 C34 14 46 12 54 20" fill="none" stroke="{g2}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle cx="45" cy="31" r="1.8" fill="{d}"/>')


# ---------------------------------------------------------------- the set
GREEK = {f.__name__.replace("_", "-"): f for f in (
    ionic_column, parthenon, amphora, laurel, corinthian_helmet, aspis, trireme, lyre, scroll, torch, labyrinth, sundial,
    discus, tripod, winged_sandal, asclepius_rod, caduceus, ostrakon, meander_tile, abacus, theatre_masks, clepsydra,
    philosopher_bust, phalanx, oil_lamp, dolphin, mosaic, lever, antikythera, wax_tablet, bronze_mirror, pomegranate,
    chorus, salpinx, cycladic_chapel, beacon, greek_bow, dialogue, ouroboros, column_chart, olympus, olive_tree, herm,
    constellation, dexiosis, anvil, astrolabe, kylix, herakles_knot, krepis, phoenix, stoa, drachma)}

MEANING = {
    "ionic-column": "foundations, structure, courses", "parthenon": "the organisation, institutions",
    "amphora": "prize, reward, a valued product", "laurel": "achievement, recognition, women in leadership",
    "corinthian-helmet": "strategy, command", "aspis": "protection, crisis leadership, resilience",
    "trireme": "a team rowing together, high performance", "lyre": "harmony, creativity",
    "scroll": "knowledge, reading, content", "torch": "passing on responsibility, delegation, inspiration",
    "labyrinth": "complex problems, navigating a crisis", "sundial": "time, schedule",
    "discus": "sport, performance", "tripod": "insight, know thyself, mindfulness",
    "winged-sandal": "speed, travel, support, cross-cultural", "asclepius-rod": "healthcare",
    "caduceus": "commerce, sales, business", "ostrakon": "a vote, a decision, a note or list",
    "meander-tile": "order, integrity, a process", "abacus": "computing, IT, numbers",
    "theatre-masks": "emotions, emotional intelligence, creative industries", "clepsydra": "duration, a calendar, a short session",
    "philosopher-bust": "mindset, thinking", "phalanx": "a team formation, organisation, team building",
    "oil-lamp": "ideas, innovation", "dolphin": "agility, adaptive leadership", "mosaic": "inclusion, diversity",
    "lever": "influence, leverage", "antikythera": "technology, digital transformation, gears",
    "wax-tablet": "learning, education, notes", "bronze-mirror": "identity, self-awareness",
    "pomegranate": "care, nonprofit, growth", "chorus": "people, a group, HR", "salpinx": "communication, announcements",
    "cycladic-chapel": "a place in Greece, local", "beacon": "remote, online, signals",
    "greek-bow": "goals, aims, targets", "dialogue": "conversation, coaching, discussion",
    "ouroboros": "a cycle, change, continuity", "column-chart": "results, growth, data",
    "olympus": "the summit, mastery", "olive-tree": "sustainability, growth over time",
    "herm": "a waypoint, direction, next steps", "constellation": "a network, many people forming one picture",
    "dexiosis": "agreement, partnership, resolving conflict", "anvil": "operations, making things",
    "astrolabe": "orientation, new managers finding their way", "kylix": "a shared break, hospitality",
    "herakles-knot": "a bond, links, connection", "krepis": "steps up, transitions",
    "phoenix": "transformation, renewal", "stoa": "retail, the marketplace", "drachma": "finance, money"}
assert set(MEANING) == set(GREEK), set(MEANING) ^ set(GREEK)

# ---------------------------------------------------------------- the earlier subjects → their Greek counterparts
# The Greece leadership mother page's Tweaks 7 table (its build-page.py GREEKMAP, 2026-12-14), shared here so other pages of a
# Greek site draw the same Greek icon for the same subject (Greece corporate mother page, Tweaks 1, 2026-12-14). One Greek icon
# per subject (a card set gains no repeat). Arrows, chevrons, search and ticks stay line icons (controls, not pictures).
SUBJECT = {"people": "chorus", "layers": "ionic-column", "target": "greek-bow", "monitor": "beacon", "chart": "column-chart",
           "chat": "dialogue", "cycle": "ouroboros", "puzzle": "labyrinth", "summit": "olympus", "calendar": "clepsydra",
           "mindset": "philosopher-bust", "clock": "sundial", "plant": "olive-tree", "handshake": "dexiosis", "map-pin": "cycladic-chapel",
           "network": "constellation", "signpost": "herm", "book": "scroll", "gears": "antikythera", "bulb": "oil-lamp",
           "clipboard": "wax-tablet", "compass": "astrolabe", "factory": "anvil", "heart": "pomegranate", "megaphone": "salpinx",
           "chain": "herakles-knot", "coffee": "kylix", "crown": "laurel", "headset": "winged-sandal", "medal": "discus",
           "bank": "parthenon", "briefcase": "caduceus", "lectern": "tripod", "org-chart": "phalanx"}
assert len(set(SUBJECT.values())) == len(SUBJECT) and set(SUBJECT.values()) <= set(GREEK)
