#!/usr/bin/env python3
"""Is the engine still an engine? Run before every engine commit (.githooks/pre-commit runs it).

  python3 -I shared/tools/check-engine.py [--json]

The engine is every file of this repository outside countries/. Errors (exit 1):
  layer     a file points up a layer or sideways: a product to another product, shared files to a product, core rules to a
            group's or a builder's rules, a group's or a builder's rules to another one's (AGENTS.md → Layers)
  country   a country is named, or a file links into a country's folder
  dated     a dated note in a text, a code comment or a docstring: files hold the current rule, Git holds the history
  link      a path that does not exist, or `file.md` → Heading without such a heading
  size      a file over its limit
  image     an image outside shared/rules/reference/
  job       job.py names a file or heading that is missing, for any product and stage
"""
import argparse, ast, importlib.util, io, json, re, subprocess, sys, tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "shared" / "tools"))
from kti_products import GROUPS, PRODUCTS                                                            # noqa: E402

KB = 1024
LIMITS = [(r"shared/pipeline\.md", 15 * KB), (r"shared/new-country\.md", 10 * KB), (r"shared/rules/.+\.md", 10 * KB),
          (r"products/[^/]+/(guide|checklist[^/]*)\.md", 10 * KB)]
ENTRY = 6 * KB                                     # AGENTS.md + CLAUDE.md together: every session loads both
IMAGES = (".png", ".jpg", ".jpeg", ".webp", ".gif")
TEXT = (".md", ".py", ".js", ".json", ".html", ".css", ".ps1", ".txt", ".svg")
# real pages kept as design samples, and data that is about countries by nature
SAMPLES = re.compile(r"shared/mother/base\.html|products/[^/]+/reference/.*|shared/country-names\.txt|shared/icons/.*"
                     r"|shared/tools/kti_greek\.py")
DATED_OK = re.compile(r"README\.md")               # its cost figures say when they were measured
DATE = re.compile(r"\b20\d\d-\d\d-\d\d")
NAMES = [l for l in (ROOT / "shared/country-names.txt").read_text(encoding="utf-8").splitlines() if l and l[0] != "#"]
COUNTRY = re.compile(r"(?<![A-Za-z])(" + "|".join(map(re.escape, NAMES)) + r")(?![A-Za-z])")
PATH = re.compile(r"(?<![\w/.-])((?:shared|products|countries|\.claude)/[\w./<>*-]*[\w>*/])")
HEADING = re.compile(r"((?:shared/|products/|core/)?[\w./-]+\.md)`?\)? → \*{0,2}([^*|`\n;,.():]+)")
CORE = "shared/rules/core/"
LOOK = "shared/tools/kti_mother.py"                 # reads a country's look page (product.json → look_from)


def files():
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard"], capture_output=True, text=True,
                         check=True).stdout.splitlines()
    return [f for f in out if not f.startswith("countries/") and (ROOT / f).is_file()]


def notes(f, text):
    """[(line, text)] where a dated note counts: all of a text file, only comments and docstrings of code."""
    if f.endswith((".md", ".json", ".txt")):
        return list(enumerate(text.splitlines(), 1))
    if f.endswith(".py"):
        out = [(t.start[0], t.string) for t in tokenize.generate_tokens(io.StringIO(text).readline) if t.type == tokenize.COMMENT]
        for n in ast.walk(ast.parse(text)):
            if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and ast.get_docstring(n):
                out.append((n.body[0].lineno, ast.get_docstring(n)))
        return out
    if f.endswith(".js"):
        return [(i, l[l.index("//"):]) for i, l in enumerate(text.splitlines(), 1) if "//" in l]
    return []


def rules_folder(f):
    m = re.match(r"shared/rules/([a-z-]+)/", f)
    return m.group(1) if m and m.group(1) != "reference" else None


def layer(f, to):
    """Why `f` may not point to `to`, or None."""
    mine, other = re.match(r"products/([^/]+)/", f), re.match(r"products/([a-z-]+)(?:/|$)", to)
    if other and other.group(1) in PRODUCTS:
        if mine and mine.group(1) != other.group(1):
            return "a product points to another product"
        if f.startswith("shared/"):
            return "a shared file points to a product"
    a, b = rules_folder(f), rules_folder(to)
    if a and b and a != b and b != "core":
        return f"{a} rules point to {b} rules"
    return None


def target(f, name):
    """The engine file a `name.md` in `f` means: a full path, core/…, or a file beside it; None for a country's files."""
    if name.startswith("core/"):
        name = "shared/rules/" + name
    for p in (ROOT / name, (ROOT / f).parent / name):
        if p.is_file():
            return p


def headings(path):
    """Its headings, and the bold lead-ins that serve as one."""
    text = path.read_text(encoding="utf-8")
    return [re.sub(r"[*`]", "", h).strip(" :.").lower()
            for h in re.findall(r"^#{1,4} (.+)$", text, re.M) + re.findall(r"\*\*(.+?)\*\*", text)]


def check_jobs(add):
    spec = importlib.util.spec_from_file_location("job", ROOT / "shared/tools/job.py")
    job = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(job)
    for key in PRODUCTS:
        for stage in range(5):
            for group in (False, True):
                a = argparse.Namespace(country=["Testland-Check"], stage=stage, tweaks=False, audit=group, json=False, group=group)
                try:
                    reads = job.one(key, a, show=False)["read"]
                except SystemExit:
                    add("shared/tools/job.py", 0, "job", f"{key} stage {stage}: a heading is missing (message above)")
                    continue
                for r in reads:
                    p = r.split(" lines ")[0].split(" (")[0]
                    if p.startswith(("shared/", "products/")) and not (ROOT / p).exists():
                        add("shared/tools/job.py", 0, "job", f"{key} stage {stage} lists {p}, which does not exist")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    bad = []
    add = lambda f, line, kind, msg: bad.append({"file": f, "line": line, "kind": kind, "msg": msg})
    for f in files():
        p = ROOT / f
        if p.suffix.lower() in IMAGES:
            if not f.startswith("shared/rules/reference/"):
                add(f, 0, "image", "images belong to the countries; the engine keeps only shared/rules/reference/")
            continue
        for pat, limit in LIMITS:
            if re.fullmatch(pat, f) and p.stat().st_size > limit:
                add(f, 0, "size", f"{p.stat().st_size:,} bytes, limit {limit:,}: shorten it, don't raise the limit")
        if p.suffix not in TEXT or SAMPLES.fullmatch(f):
            continue
        text = p.read_text(encoding="utf-8")
        for i, l in enumerate(text.splitlines(), 1):
            for m in COUNTRY.finditer(l):
                add(f, i, "country", f"names {m.group(1)}")
            for m in PATH.finditer(l):
                to = m.group(1).rstrip(".")
                if (why := layer(f, to)):
                    add(f, i, "layer", f"{why}: {to}")
                if re.match(r"countries/[A-Z][\w-]+", to) and not to.startswith(("countries/Some-Country", "countries/Testland")):
                    add(f, i, "country", f"links into {to}")
                if f.endswith(".md") and not re.search(r"[<>*]", to) and to.startswith(("shared/", "products/")) \
                        and not to.startswith(("shared/tools/.bridge", "shared/secrets", "shared/icons/gallery.html")) and not (ROOT / to).exists():
                    add(f, i, "link", f"{to} does not exist")
            for m in re.finditer(r"[\"']products[\"'] */ *[\"']([a-z-]+)[\"']", l):       # a path put together in code
                if (why := layer(f, f"products/{m.group(1)}")):
                    add(f, i, "layer", f"{why}: products/{m.group(1)}")
            for m in HEADING.finditer(l):
                to, want = target(f, m.group(1)), re.sub(r"\s+", " ", m.group(2)).strip().lower()
                if to and not any(h and (h.startswith(want) or want.startswith(h)) for h in headings(to)):
                    add(f, i, "link", f"{to.relative_to(ROOT)} has no heading “{m.group(2).strip()}”")
            if f.startswith("shared/") and f != LOOK:
                for k in PRODUCTS:
                    if re.search(rf"(?<![\w-]){k}(?![\w-])", l):
                        add(f, i, "layer", f"names the product {k}")
        if not DATED_OK.fullmatch(f):
            for i, l in notes(f, text):
                if DATE.search(l) and "kti.version" not in l:
                    add(f, i, "dated", l.strip()[:90])
    size = sum((ROOT / f).stat().st_size for f in ("AGENTS.md", "CLAUDE.md"))
    if size > ENTRY:
        add("AGENTS.md", 0, "size", f"AGENTS.md + CLAUDE.md {size:,} bytes, limit {ENTRY:,}")
    check_jobs(add)
    if a.json:
        print(json.dumps(bad, ensure_ascii=False, indent=1))
    else:
        for b in bad:
            print(f"{b['file']}{':' + str(b['line']) if b['line'] else ''}  [{b['kind']}] {b['msg']}")
        print(f"\n{len(bad)} problem{'s' if len(bad) != 1 else ''}" if bad else "engine clean")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
