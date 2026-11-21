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
(the look is different on every site). Written 2026-11-21 (shared/archive/RESTRUCTURE-PLAN.md D3).
"""
import json, math, os, re

GIF = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"   # stand-in src before lazy load
PRODUCT_TITLES = {"lunch-talks": "Lunch Talks", "customized-corporate": "Customized Corporate Training",
                  "corporate-training": "Corporate Training Courses"}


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


class Site:
    """Site facts of one country, read from countries/<Country>/DOMAIN.md."""

    def __init__(self, product_dir):
        self.product = os.path.basename(os.path.normpath(product_dir))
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
