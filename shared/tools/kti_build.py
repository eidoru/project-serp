"""Shared build helper for every product's build-page.py (Stage 2).

A builder at countries/<Country>/<product>/build-page.py starts with:

    import os, sys
    HERE = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
    import kti_build as kb
    S = kb.site(HERE)            # site facts from countries/<Country>/DOMAIN.md
    D = kb.design(HERE)          # build values from this folder's DESIGN.md → "## Build values"

What lives here: reading DOMAIN.md and DESIGN.md, and the small helpers that are the same on every page (links,
icons, the map projection, the 1×1 placeholder image). Each page's CSS, markup and words stay in its own builder
(the look is different on every site). 
"""
import json, math, os, re

from kti_products import PRODUCTS

GIF = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"   # stand-in src before lazy load
PRODUCT_TITLES = {k: p["title"] for k, p in PRODUCTS.items()}


# ---------------------------------------------------------------- DOMAIN.md
def _parts(text):
    parts, cur, buf = {}, "head", []
    for line in text.splitlines(keepends=True):
        m = re.match(r"^# (.+?)\s*$", line)
        if m and (m.group(1) == "Country part" or m.group(1) in PRODUCT_TITLES.values()):
            parts[cur] = "".join(buf)
            cur, buf = m.group(1), []
        buf.append(line)
    parts[cur] = "".join(buf)
    return parts


def _rows(section):
    out = {}
    for line in section.splitlines():
        cells = line.split("|")
        if len(cells) == 4 and cells[0].strip() == "" and cells[3].strip() == "":
            f, v = cells[1].strip(), cells[2].strip()
            if f and not set(f) <= set("-: "):
                out.setdefault(f.lower(), v)
    return out


def is_elementor(row):
    """True when a Page builder row names Elementor first ("Avada …, no Elementor" is an Avada site)."""
    m = re.search(r"avada|elementor", row, re.I)
    return bool(m) and m.group(0).lower() == "elementor"


class Site:
    """Site facts of one country, read from countries/<Country>/DOMAIN.md."""

    def __init__(self, product_dir):
        self.product = os.path.basename(os.path.normpath(product_dir))
        self.product_dir_country = os.path.basename(os.path.dirname(os.path.normpath(os.path.abspath(product_dir)))).replace("-", " ")
        path = os.path.join(product_dir, "..", "DOMAIN.md")
        text = open(path, encoding="utf-8").read()
        self.parts = _parts(text)
        self.country_rows = _rows(self.parts.get("Country part", ""))
        self.product_rows = _rows(self.parts.get(PRODUCT_TITLES.get(self.product, ""), ""))
        self.url_site = self._first_url(self.country_rows["site url"]).rstrip("/")
        flat = re.sub(r"\s+", " ", self.parts.get("Country part", ""))
        self.tabs = {m.group(1).strip(): m.group(2) for m in re.finditer(r"([^·:()]+?)\s*`(#tab-[0-9a-f]+)`", flat)}

    @staticmethod
    def _first_url(value):
        m = re.search(r"https://[^\s)`|]+", value)
        if not m:
            raise KeyError(f"no URL in {value!r}")
        return m.group(0)

    def field(self, name, part="country"):
        """The raw value of a table row (`part` = 'country' or 'product'), matched by the start of its field name."""
        rows = self.country_rows if part == "country" else self.product_rows
        name = name.lower()
        for f, v in rows.items():
            if f.startswith(name):
                return v
        raise KeyError(f"DOMAIN.md has no row starting {name!r} in the {part} part")

    def url(self, name, part="country"):
        """The first URL of a row, e.g. site.url('lunch talks hub')."""
        return self._first_url(self.field(name, part))

    def number(self, name, part="product"):
        """The first number of a row, e.g. site.number('lunch talk form id') → 84427."""
        m = re.search(r"\d{3,}", self.field(name, part))
        if not m:
            raise KeyError(f"no number in the DOMAIN.md row {name!r}")
        return int(m.group(0))

    def text(self, name, part="country"):
        """A row's value, only if somebody filled it in: an empty cell or the template's "(…)" / "←" hint stops the build."""
        v = self.field(name, part).strip()
        if not v or v in "-—" or v.startswith(("(", "←")):
            raise KeyError(f"fill in the DOMAIN.md row {name!r} ({part} part): {v!r}")
        return v

    def cities(self):
        """The cities row as a list. The row may start with a note ("from the live page (40): Lagos, Kano, …"),
        hold brackets, and end with more sentences; the names are separated by commas (or " · ")."""
        v = re.sub(r"\s*\([^()]*\)", "", self.text("cities")).replace("**", "")
        head, colon, rest = v.partition(":")
        v = rest if colon and "," not in head and "·" not in head else v
        v = re.split(r"(?<!\bSt)(?<!\bMt)\.(?:\s|$)|;", v)[0]                 # "St. Anton" is not the end of a sentence
        return [c.strip() for c in re.split(r"\s·\s" if " · " in v else ",", v) if c.strip()]

    def contact(self):
        """The Contact page: the first URL of the 'Contact · About' row, else /contact/."""
        m = re.search(r"https://[^\s)`|·]+", self.field("contact · about"))
        return m.group(0) if m else self.url_site + "/contact/"

    def form(self, name="enquiry form id"):
        """The form ID of this product's row; None when the row says the page has no form ("**none** (…)": a date in
        the note is never taken for an ID); 0 when the row isn't filled in yet."""
        try:
            v = self.text(name, "product").replace("*", "").strip()
        except KeyError:
            return 0
        if re.match(r"none\b|not on the page", v, re.I):
            return None
        m = re.match(r"\d{3,}", v)
        if not m:
            raise KeyError(f"the DOMAIN.md row {name!r} starts with neither a form ID nor 'none': {v[:60]!r}")
        return int(m.group(0))

    def tab(self, name):
        """A course-hub tab hash by its name on the hub, e.g. site.tab('Customer Service') → '#tab-71c7…'."""
        if name not in self.tabs:
            raise KeyError(f"no hub tab {name!r} in DOMAIN.md (have: {', '.join(self.tabs)})")
        return self.tabs[name]


def site(product_dir):
    return Site(product_dir)


# ---------------------------------------------------------------- DESIGN.md
def design(product_dir):
    """The '## Build values' table of this folder's DESIGN.md: | Name | `JSON value` | → {name: value}."""
    text = open(os.path.join(product_dir, "DESIGN.md"), encoding="utf-8").read()
    m = re.search(r"^## Build values.*?$(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        raise KeyError("DESIGN.md has no '## Build values' section")
    out = {}
    for line in m.group(1).splitlines():
        cells = line.split("|")
        if len(cells) >= 4 and cells[0].strip() == "":
            name, val = cells[1].strip(), cells[2].strip()
            if name and name.lower() != "name" and not set(name) <= set("-: "):
                out[name.strip("`")] = json.loads(val.strip("`"))
    return out


def css_vars(values):
    """The palette line of the page wrapper: {"n": "#14243A", …} → "--n:#14243A;…" (DESIGN.md → Build values → VARS)."""
    return "".join(f"--{k}:{v};" for k, v in values.items())


def with_vars(css, values):
    """Put the DESIGN.md palette into the builder's CSS at its @@VARS@@ mark."""
    if css.count("@@VARS@@") != 1:
        raise ValueError("the builder CSS needs exactly one @@VARS@@ mark")
    return css.replace("@@VARS@@", css_vars(values))


# ---------------------------------------------------------------- small helpers (the same on every page)
def ext(href, text, cls=""):
    """A link that opens in a new tab."""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{href}" target="_blank" rel="noopener">{text}</a>'


def icons(line_paths, filled):
    """I(name): a filled icon if `filled` has it, else a 24×24 line icon from `line_paths`."""
    def I(name):
        if name in filled:
            return f'<svg viewBox="0 0 24 24" aria-hidden="true">{filled[name]}</svg>'
        return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
                f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{line_paths[name]}</svg>')
    return I


def projection(lon0, lat0, k, lat_c):
    """xy(lon, lat) for the page maps: an equirectangular projection scaled by k, x squeezed by cos(lat_c)."""
    cx = math.cos(math.radians(lat_c))
    def xy(lon, lat):
        return ((lon - lon0) * cx * k, (lat0 - lat) * k)
    return xy, cx


# ---------------------------------------------------------------- the country map (one per country, every product)
# User: "make sure that all products for one country use the exact same map". The map is drawn from
# countries/<Country>/map/map-config.json → "page" (and the data file it names in "out"):
#   "page": {
#     "projection": {"lon0": 68.0, "lat0": 37.1, "k": 22.0},      lat_c = the data's mid_lat unless given
#     "viewBox": [-6, -6, 618, 678],                              optional (default: the outline + 12 px)
#     "borders": true,                                            draw the ADM1 (region) borders inside
#     "simplify": {"outline": 0.9, "borders": 1.3, "min_ring": 12},   px tolerances; border rings of ≤ min_ring points skipped
#     "regions": [["North", ["New Delhi", "Gurugram"]], ["West", ["Mumbai"]]],   the cities shown, by region, in order
#     "show": {"New Delhi": "Delhi NCR"},                          display names (default: the data's name)
#     "labels": {"Mumbai": "lu"},                                  label side: r (default) · l · u · b · lu
#     "leaders": {"Noida": [78, -22]},                             a dense cluster: the label at dx, dy on a thin line
#     "pin_r": 7, "label_off": [13, -8],                          optional: pin head radius (default 8) · label dx, dy
#     "style": {"land": "#D3E5DD", "edge": "#7FAE9D", "pin": "#D9961A", …},   optional: one fixed look (below)
#     "float": {"dx": 6, "dy": 18, "blur": 9, "depth": 5},       optional: a floating map (shadow + raised edge, no card)
#     "reef": {"blur": 5}, "gradient": true, "districts": true,   optional: coast glow · lit land (style.land → land2) ·
#                                                                 one tint per region (style.dists, in the data's order)
#     "approved": "<date> (user: borders as drawn)"
#   }
# The SVG has classes only (kti-map, km-land, km-borders, km-r1…, km-pin, km-dot, km-ld, km-label): each page's CSS
# colours them with its own palette (kti_starter.map_css). Same borders, cities and labels on every product.
# "style" is a country's own decision, not a default: only for a country whose pages share a map look of their own.
# It lives in that country's map-config.json.
def _dp(pts, tol):
    if len(pts) < 3:
        return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1)
    best, bi = 0, 0
    for i in range(1, len(pts) - 1):
        x, y = pts[i]
        d = abs((x2 - x1) * (y1 - y) - (x1 - x) * (y2 - y1)) / L if L else math.hypot(x - x1, y - y1)
        if d > best:
            best, bi = d, i
    if best <= tol:
        return [pts[0], pts[-1]]
    return _dp(pts[:bi + 1], tol)[:-1] + _dp(pts[bi:], tol)


def _path(rings, xy, tol, min_ring=0):
    out = []
    for r in rings:
        if len(r) <= min_ring:                             # "min_ring": 12 skips the rings of 12 points or fewer
            continue
        pts = [xy(*p) for p in r]
        if len(pts) > 4:                                   # split at the farthest point so a closed ring simplifies well
            h = max(range(len(pts)), key=lambda i: math.hypot(pts[i][0] - pts[0][0], pts[i][1] - pts[0][1]))
            pts = _dp(pts[:h + 1], tol)[:-1] + _dp(pts[h:], tol)
        pts = [(round(x), round(y)) for x, y in pts]
        s, (px, py) = [f"M{pts[0][0]} {pts[0][1]}"], pts[0]
        for x, y in pts[1:]:
            if (x, y) == (px, py):
                continue
            s.append(f"l{x - px} {y - py}".replace(" -", "-"))
            px, py = x, y
        if len(s) > 2:
            out.append("".join(s) + "z")
    return "".join(out)


class CountryMap:
    def __init__(self, country_dir):
        mdir = os.path.join(country_dir, "map")
        cfg = json.load(open(os.path.join(mdir, "map-config.json"), encoding="utf-8"))
        self.page = cfg.get("page")
        if not self.page:
            raise KeyError(f"{mdir}/map-config.json has no 'page' block yet: add it once (shared/new-country.md → N7)")
        self.data = json.load(open(os.path.join(mdir, cfg["out"]), encoding="utf-8"))
        self.country = os.path.basename(os.path.normpath(country_dir)).replace("-", " ")
        pr = self.page["projection"]
        self.xy, _ = projection(pr["lon0"], pr["lat0"], pr["k"], pr["lat_c"] if "lat_c" in pr else self.data["mid_lat"])
        show = self.page.get("show", {})
        missing = [c for _, cs in self.page["regions"] for c in cs if c not in self.data["places"]]
        if missing:
            raise KeyError(f"map places not in {cfg['out']}: {', '.join(missing)} (add them to map-config.json → places, re-run make-map-data.py)")
        self.regions = [(name, [show.get(c, c) for c in cs]) for name, cs in self.page["regions"]]
        self.cities = [c for _, cs in self.regions for c in cs]

    def sentence(self):
        """'Delhi NCR, Mumbai and Kolkata' (the FAQ's locations answer names the same cities as the map)."""
        c = self.cities
        return c[0] if len(c) == 1 else ", ".join(c[:-1]) + " and " + c[-1]

    def svg(self, cls="", label=None):
        p, xy = self.page, self.xy
        simp = {"outline": 0.9, "borders": 1.3, "min_ring": 12, **p.get("simplify", {})}
        land = _path(self.data["country"], xy, simp["outline"])
        if "viewBox" in p:
            vb = p["viewBox"]
        else:
            pts = [xy(*q) for r in self.data["country"] for q in r]
            x0, y0 = min(q[0] for q in pts), min(q[1] for q in pts)
            vb = [round(x0) - 12, round(y0) - 12, round(max(q[0] for q in pts) - x0) + 24, round(max(q[1] for q in pts) - y0) + 24]
        parts, defs = [], []
        fl, reef, grad = p.get("float"), p.get("reef"), p.get("gradient")
        if fl:     # a floating map: no card behind it; a soft shadow below and a thin raised edge
            fl = {"dx": 6, "dy": 18, "blur": 9, "depth": 5, **(fl if isinstance(fl, dict) else {})}
            vb = [vb[0], vb[1], vb[2], vb[3] + fl["dy"] + 2 * fl["blur"]]
            defs.append(f'<filter id="km-blur" x="-15%" y="-15%" width="130%" height="130%"><feGaussianBlur stdDeviation="{fl["blur"]}"/></filter>')
            parts.append(f'<path class="km-shadow" d="{land}" transform="translate({fl["dx"]} {fl["dy"]})" filter="url(#km-blur)"/>')
        if reef:   # shallow water: a soft turquoise glow around the coast and the cayes (a barrier reef)
            reef = {"blur": 5, **(reef if isinstance(reef, dict) else {})}
            defs.append(f'<filter id="km-glow" x="-15%" y="-15%" width="130%" height="130%"><feGaussianBlur stdDeviation="{reef["blur"]}"/></filter>')
            parts.append(f'<path class="km-reef" d="{land}" filter="url(#km-glow)"/>')
        if fl:
            parts.append(f'<path class="km-depth" d="{land}" transform="translate(0 {fl["depth"]})"/>')
        if grad:   # land lit from the top left: the fill runs from style.land to style.land2 (CSS on the stops)
            defs.append('<linearGradient id="km-grad" x1="0" y1="0" x2="1" y2="1"><stop class="km-g1" offset="0"/><stop class="km-g2" offset="1"/></linearGradient>')
        if defs:
            parts.insert(0, "<defs>" + "".join(defs) + "</defs>")
        parts.append(f'<path class="km-land" d="{land}"/>')
        if p.get("districts"):     # each region its own tint (km-d1… in the data's order; CSS gives the colours)
            regs = self.data.get("municipalities", self.data.get("provinces", []))
            parts.append('<g class="km-dists">' + "".join(
                f'<path class="km-d{i}" d="{_path(m["rings"], xy, simp["outline"])}"/>' for i, m in enumerate(regs, 1)) + "</g>")
        if p.get("borders"):
            rings = [r for m in self.data.get("municipalities", self.data.get("provinces", [])) for r in m["rings"]]
            parts.append(f'<path class="km-borders" d="{_path(rings, xy, simp["borders"], simp["min_ring"])}"/>')
        labels, leaders, show = p.get("labels", {}), p.get("leaders", {}), p.get("show", {})
        ldx, ldy = p.get("label_off", [11, -7])
        r = p.get("pin_r")
        if r:      # a teardrop of head radius r (e.g. r 7)
            pin, eye, eye_r = (f"c{-.229 * r:.1f}{-.629 * r:.1f}{-r:g}{-1.171 * r:.1f}{-r:g}{-1.886 * r:.1f}a{r:g} {r:g} 0 0 1 {2 * r:g} 0"
                               f"c0 {.714 * r:.1f}{-.771 * r:.1f} {1.257 * r:.1f}{-r:g} {1.886 * r:.1f}z"), 1.886 * r, round(.371 * r, 1)
        else:
            pin, eye, eye_r = "c-1.6-5-8-8.5-8-14.5a8 8 0 0 1 16 0c0 6-6.4 9.5-8 14.5z", 14.5, 3
        for i, (_, cs) in enumerate(p["regions"], 1):
            g = []
            for c in cs:
                x, y = xy(*self.data["places"][c])
                t = show.get(c, c)
                if c in leaders:
                    dx, dy = leaders[c]
                    an = ' text-anchor="end"' if dx < 0 else ""
                    g.append(f'<path class="km-ld" d="M{x:.1f} {y:.1f}L{x + dx:.0f} {y + dy:.0f}"/>'
                             f'<circle class="km-dot" cx="{x:.1f}" cy="{y:.1f}" r="3.6"/>'
                             f'<text class="km-label" x="{x + dx + (-4 if dx < 0 else 4):.0f}" y="{y + dy + 5:.0f}"{an}>{t}</text>')
                    continue
                tx, ty, an = {"l": (x - ldx, y + ldy, ' text-anchor="end"'), "lu": (x - 9, y - 15, ' text-anchor="end"'),
                              "u": (x, y - 27, ' text-anchor="middle"'), "b": (x, y + 16, ' text-anchor="middle"')
                              }.get(labels.get(c), (x + ldx, y + ldy, ""))
                g.append(f'<path class="km-pin" d="M{x:.1f} {y:.1f}{pin}"/>'
                         f'<circle class="km-eye" cx="{x:.1f}" cy="{y - eye:.1f}" r="{eye_r:g}"/>'
                         f'<text class="km-label" x="{tx:.0f}" y="{ty:.0f}"{an}>{t}</text>')
            parts.append(f'<g class="km-r{i}">{"".join(g)}</g>')
        aria = label or f"Map of {self.country} showing {self.sentence()}"
        c = f"kti-map {cls}".strip()
        return (f'<svg class="{c}" viewBox="{" ".join(map(str, vb))}" role="img" aria-label="{aria}">'
                + "".join(parts) + "</svg>")


def country_map(country_dir):
    """The country's one map: CountryMap(…).svg(cls) for the markup, .regions / .cities / .sentence() for the words."""
    return CountryMap(country_dir)
