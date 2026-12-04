"""The mother pages' shared look: one design for the leadership, corporate and lunch mother pages of a domain (2026-12-03).

User, 2026-12-03 (motherpages-corporate): "Just follow the look and feel of
https://nigeria.knowlesti.com/leadership-training-courses-in-nigeria/ as I was told to just replicate the design."
So the corporate mother page does not carry a copy of that design: it reads it, at build time, from the domain's own
leadership builder (countries/<Country>/motherpages-leadership/build-page.py), or from the leadership starter when the
domain has no leadership page yet. Every look tweak made on the leadership page (its CSS layer, icons, palette mapping)
reaches the corporate page at its next build, and the two pages of a domain cannot drift apart.

    import kti_mother as km
    M = km.Mother(country_folder, "mc")       # prefix of the page's wrapper and ids (.mc-page, #mc-…)
    M.css                                     # the reference stylesheet recoloured + the leadership layer, ml- → mc-
    M.I("users"), M.BIGI("found"), M.head(eye, h2, lead), M.gband(…), M.cv("amber") …   the leadership markup helpers
    M.source                                  # which builder the look came from

The lunch mother page (products/motherpages-lunch, user 2026-12-03) takes the same structure and parts but a WHOLLY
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
STARTER = ROOT / "products" / "motherpages-leadership" / "tools" / "starter-build.py"
REF = ROOT / "products" / "motherpages-leadership" / "reference" / "afghanistan-reference.html"
LITERALS = ("P", "BIG", "NG", "FIXED", "TV", "FONTS")
FUNCS = ("_hex", "_out", "_hls", "recolour_hex", "recolour_rgba")


def leadership_source(country_folder):
    """The domain's leadership builder, else the product starter (the look of Nigeria's signed-off page)."""
    own = Path(country_folder) / "motherpages-leadership" / "build-page.py"
    return own if own.exists() else STARTER


HEX = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])")
RGBA = re.compile(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([\d.]+)\s*\)")
# the page's own theme also takes plain rgb() (2026-12-04, Seychelles lunch Tweaks 1: the leadership layer's hero and CTA
# photo fades begin in rgb(4,66,47) / rgb(7,98,71), and retheme() matched only rgba(), so that green reached the lunch page)
RGB = re.compile(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+)\s*)?\)")


class Mother:
    def __init__(self, country_folder, prefix, recolour=None):
        self.prefix = prefix
        self.theme = recolour                       # the page's own palette (the lunch mother page), else None
        self.source = leadership_source(country_folder)
        text = self.source.read_text(encoding="utf-8")
        ns = {"colorsys": colorsys, "re": re}
        found = set()
        for node in ast.parse(text).body:
            if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
                    and node.targets[0].id in LITERALS:
                ns[node.targets[0].id] = ast.literal_eval(node.value)
                found.add(node.targets[0].id)
            elif isinstance(node, ast.FunctionDef) and node.name in FUNCS:
                exec(compile(ast.Module(body=[node], type_ignores=[]), str(self.source), "exec"), ns)
                found.add(node.name)
        missing = set(LITERALS + FUNCS) - found
        assert not missing, f"{self.source}: not found {sorted(missing)} (kti_mother reads these names)"
        self.ns = ns
        self.P, self.BIG, self.TV, self.FONTS = ns["P"], ns["BIG"], ns["TV"], ns["FONTS"]
        self.recolour_hex = ns["recolour_hex"]
        ref = REF.read_text(encoding="utf-8")
        refcss = ref[ref.index("<style>") + 7:ref.index("</style>")]
        refcss = HEX.sub(lambda m: ns["recolour_hex"](m.group(0)), refcss)
        refcss = RGBA.sub(ns["recolour_rgba"], refcss)
        self.css = self.retheme(refcss + self.swap(ns["NG"]))

    def retheme(self, text):
        """The page's own theme on a text (every #hex, rgb() and rgba()): the lunch mother page's palette over the
        leadership page's colours. No theme: the text as it is."""
        if not self.theme:
            return text
        f, hx, out = self.theme, self.ns["_hex"], self.ns["_out"]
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
    m = Mother(ROOT / "countries" / (sys.argv[1] if len(sys.argv) > 1 else "Nigeria"), "mc")
    print(f"look from {m.source.relative_to(ROOT)} · css {len(m.css)} chars · {len(m.P)} line icons · {len(m.BIG)} big icons")
