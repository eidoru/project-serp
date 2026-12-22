"""The mother pages' shared look: one design for the leadership, corporate and lunch mother pages of a domain.

The corporate mother page replicates the leadership page's design. So it carries no copy of that
design: it reads it at build time. The two pages of a domain cannot drift apart. Where the look comes from:
  1. the domain's leadership builder (countries/<Country>/mp-leadership/build-page.py). Two kinds:
     - it says `LOOK = "shared"` (every builder made from the starter): shared/mother/look.py, plus the
       names the builder sets itself: more icons in P / BIG (added), its own CSS in `LAYER` (added after NG), or a whole
       NG, FIXED, TV or FONTS (replaces the shared one);
     - it doesn't (older builders, and pages drawn from their own mock-ups): the builder holds every name itself;
  2. else the domain's own countries/<Country>/mp-leadership/look.py (a frozen copy);
  3. else shared/mother/look.py.
Colours: the shared look is drawn in a base palette (BASE). `colours` = the page's DESIGN.md → VARS puts the domain's own
in their place (palette()); a look with its own names has its own colours already, so `colours` does nothing there.

    import kti_mother as km
    M = km.Mother(country_folder, "mc", colours=V)   # prefix of the page's wrapper and ids (.mc-page, #mc-…)
    M.css                                     # the reference stylesheet recoloured + the leadership layer, ml- → mc-
    M.I("users"), M.BIGI("found"), M.head(eye, h2, lead), M.gband(…), M.cv("amber") …   the leadership markup helpers
    M.colour("#c98a26"), M.paint(text)        # a base.html colour, or a text in base colours, → the page's own
    M.source                                  # which file the look came from

The lunch mother page takes the same structure and parts but a WHOLLY
DIFFERENT THEME ("a different color palette, different card layouts, but the overall structure of the page is
similar"): its builder passes its own colour function, applied after the leadership recolouring to the whole stylesheet,

    M = km.Mother(country_folder, "mlt", recolour=theme)   # theme("#034836") → the lunch page's colour for it
    M.retheme(text)                                        # the same function on any other CSS / markup (its own layer)

so the leadership page's palette never shows on the lunch page, and its card layouts live in the lunch builder's own
layer. Without `recolour` the page keeps the leadership page's colours (the corporate mother page).

Nothing of the leadership builder runs: its literal values (icons, CSS layer, colour table) and its colour functions
are read with `ast`, so reading it never writes its page. Only names listed in LITERALS / FUNCS are taken.
"""
import ast, colorsys, os, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "shared" / "mother" / "look.py"
REF = ROOT / "shared" / "mother" / "base.html"
LITERALS = ("P", "BIG", "NG", "FIXED", "TV", "FONTS")
EXTRA = ("LOOK", "LAYER")                            # only builders on the shared look have these
FUNCS = ("_hex", "_out", "_hls", "recolour_hex", "recolour_rgba")


# the shared look's palette, by role: every one of these names has to be in the page's DESIGN.md → VARS
BASE = {"deep": "#034836", "green": "#065C40", "green2": "#0B5640", "navy": "#0F2235", "ink": "#33424F", "mut": "#5F6D78",
        "bg": "#F9FBFA", "tint": "#EEF5F1", "blue": "#DCEBF0", "line": "#D3E0D9", "amber": "#E3A21A", "indigo": "#3D3FB8",
        "coral": "#E5534B", "teal": "#1C9D84"}
ROLES = {"deep": "darkest panels", "green": "main colour", "green2": "main colour, second shade", "navy": "headings",
         "ink": "body text", "mut": "muted text", "bg": "page background", "tint": "pale section", "blue": "second pale tint",
         "line": "borders", "amber": "accent, buttons", "indigo": "accent 2", "coral": "accent 3", "teal": "accent 4"}


def leadership_source(country_folder):
    """The domain's leadership builder, else its own look.py, else the shared look."""
    folder = Path(country_folder) / "mp-leadership"
    return next((p for p in (folder / "build-page.py", folder / "look.py") if p.exists()), SHARED)


def _read(path):
    """The names of LITERALS, EXTRA and FUNCS that a file sets at its top level, without running it: (values, function nodes)."""
    values, funcs = {}, {}
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in LITERALS + EXTRA:
            values[node.targets[0].id] = ast.literal_eval(node.value)
        elif isinstance(node, ast.FunctionDef) and node.name in FUNCS:
            funcs[node.name] = node
    return values, funcs


def _to_hls(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    hue, light, sat = colorsys.rgb_to_hls(*(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))
    return hue * 360, light, sat


def palette(table):
    """A colour function from {old colour: new colour}. A colour in the table gets its new one; any other colour follows the
    nearest entry (by hue, then lightness): its new hue and strength, its own lightness kept, so contrast stays about as
    drawn. Greys, and colours whose nearest entry doesn't change, stay."""
    table = {k.lower(): v.lower() for k, v in table.items()}
    pairs = [(_to_hls(k), _to_hls(v), k == v) for k, v in table.items()]
    pairs = [p for p in pairs if p[0][2] >= .05]

    def f(h):
        low = "#" + "".join(c * 2 for c in h[1:]).lower() if len(h) == 4 else h.lower()
        if low in table:
            return h if table[low] == low else table[low]
        hue, light, sat = _to_hls(low)
        if sat < .05 or not pairs:
            return h
        gap = lambda p: min(abs(p[0][0] - hue), 360 - abs(p[0][0] - hue)) / 60 + abs(p[0][1] - light)
        old, new, same = min(pairs, key=gap)
        if same:
            return h
        rgb = colorsys.hls_to_rgb(new[0] / 360, light, min(1, sat * new[2] / old[2]))
        return "#" + "".join(f"{round(v * 255):02x}" for v in rgb)
    return f


def role_palette(colours):
    """palette() from a page's DESIGN.md → VARS, by role (BASE)."""
    missing = [k for k in BASE if k not in colours]
    if missing:
        raise KeyError("DESIGN.md → Build values → VARS lacks: " + ", ".join(f"{k} ({ROLES[k]})" for k in missing))
    return palette({BASE[k]: colours[k] for k in BASE})


def strip_comments(css):
    """A new page's stylesheet without the notes of the shared look's own history."""
    return re.sub(r"\n{2,}", "\n", re.sub(r"/\*.*?\*/", "", css, flags=re.S))


HEX = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])")
RGBA = re.compile(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([\d.]+)\s*\)")
# the page's own theme also takes plain rgb() (the leadership layer's hero and CTA
# photo fades begin in rgb(4,66,47) / rgb(7,98,71), and retheme() matched only rgba(), so that green reached the lunch page)
RGB = re.compile(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+)\s*)?\)")


class Mother:
    def __init__(self, country_folder, prefix, recolour=None, colours=None, source=None):
        self.prefix = prefix
        self.theme = recolour                       # the page's own palette (the lunch mother page), else None
        self.source = Path(source) if source else leadership_source(country_folder)   # source: a leadership builder names itself
        values, funcs = _read(self.source)
        shared = values.pop("LOOK", None) == "shared" or self.source == SHARED
        layer = values.pop("LAYER", "")
        if shared and self.source != SHARED:
            base, base_funcs = _read(SHARED)
            for k in ("P", "BIG"):
                values[k] = {**base[k], **values.get(k, {})}
            values, funcs = {**base, **values}, {**base_funcs, **funcs}
        missing = set(LITERALS + FUNCS) - set(values) - set(funcs)
        assert not missing, f"{self.source}: not found {sorted(missing)} (kti_mother reads these names, or LOOK = \"shared\")"
        ns = {"colorsys": colorsys, "re": re, **values}
        for node in funcs.values():
            exec(compile(ast.Module(body=[node], type_ignores=[]), str(self.source), "exec"), ns)
        # the shared look takes the page's own colours; a page theme (recolour) maps the base palette itself
        self._role = role_palette(colours) if shared and colours and not recolour else None
        self.ns = ns
        self.P, self.TV, self.FONTS = ns["P"], ns["TV"], ns["FONTS"]
        self.BIG = {k: self.paint(v) for k, v in ns["BIG"].items()}
        self.recolour_hex = ns["recolour_hex"]
        ref = REF.read_text(encoding="utf-8")
        refcss = ref[ref.index("<style>") + 7:ref.index("</style>")]
        refcss = HEX.sub(lambda m: ns["recolour_hex"](m.group(0)), refcss)
        refcss = RGBA.sub(ns["recolour_rgba"], refcss)
        self.css = self.retheme(self.paint(refcss + self.swap(ns["NG"])) + self.swap(layer))   # LAYER is in the page's own colours

    def paint(self, text):
        """A text in the base palette (every #hex, rgb() and rgba()) → the page's own colours; as it is, if the look has them."""
        return self._map(text, self._role) if self._role else text

    def colour(self, h):
        """A base.html colour → the page's own (recoloured to the look, then to the page's palette)."""
        return self.paint(self.recolour_hex(h))

    def retheme(self, text):
        """The page's own theme on a text (every #hex, rgb() and rgba()): the lunch mother page's palette over the
        leadership page's colours. No theme: the text as it is."""
        return self._map(text, self.theme) if self.theme else text

    def _map(self, text, f):
        hx, out = self.ns["_hex"], self.ns["_out"]
        text = HEX.sub(lambda m: f(m.group(0)), text)
        def rgb(m):
            r, g, b = hx(f(out((int(m.group(1)), int(m.group(2)), int(m.group(3))))))
            return f"rgba({r},{g},{b},{m.group(4)})" if m.group(4) is not None else f"rgb({r},{g},{b})"
        return RGB.sub(rgb, text)

    # ------------------------------------------------------------ the leadership page's names → this page's prefix
    def swap(self, text):
        """ml- class and id names → <prefix>- (also the form's container name mlf and the scripts' mlInit flags)."""
        p = self.prefix
        text = re.sub(r"\bml-", p + "-", text)
        return re.sub(r"\bml(f|Init|DialInit)\b", lambda m: p + m.group(1), text)

    # ------------------------------------------------------------ markup helpers (as the leadership builder's)
    def I(self, name, size=22):
        return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
                f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{self.P[name]}</svg>')

    def BIGI(self, k, size=64):
        return f'<svg width="{size}" height="{size}" viewBox="0 0 256 256" fill="#fff" aria-hidden="true">{self.BIG[k]}</svg>'

    def cv(self, t):
        return f' style="--c:var(--{self.TV[t]})"'

    def gic(self, icon, t, size=24):
        return f'<span class="klw-gic"{self.cv(t)}>{self.I(icon, size)}</span>'

    @staticmethod
    def two(a, b):
        return f'{a} <span class="klw-grad">{b}</span>'

    @staticmethod
    def head(eye, h2, lead=None):
        return (f'<div class="klw-head"><p class="klw-eyebrow">{eye}</p><h2>{h2}</h2>'
                + (f'<p class="klw-lead">{lead}</p>' if lead else "") + "</div>")

    def tag(self, text, t):
        return f'<span class="klw-tag"{self.cv(t)}>{text}</span>'

    def gband(self, icon, title, line, text, href, ext):
        label = f'{text} {self.I("arrow", 18)}'
        a = f'<a class="klw-gband__btn" href="{href}">{label}</a>' if href.startswith("#") else ext(href, label, "klw-gband__btn")
        return (f'<div class="klw-gband"><div class="klw-gband__in"><span class="klw-gband__ic">{self.I(icon, 28)}</span>'
                f'<span class="klw-gband__t"><b>{title}</b>{line}</span>{a}</div></div>')


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        sys.exit("usage: python3 -I shared/tools/kti_mother.py <Country folder>")
    m = Mother(ROOT / "countries" / sys.argv[1], "mc")
    print(f"look from {m.source.relative_to(ROOT)} · css {len(m.css)} chars · {len(m.P)} line icons · {len(m.BIG)} big icons")
