#!/usr/bin/env python3
"""Scaffold and check a new country for any KTI page product (see ../NEW-COUNTRY.md).

  python3 -I new-country.py new   <product|both|all> "<Country>" [--subdomain S] [--iso2 xx --iso3 XXX]
                                   [--page SLUG] [--templates DIR] [--dry-run]
  python3 -I new-country.py check <product|both|all> "<Country>"
  products: lunch-talks · customized · courses   (both = lunch-talks + customized, all = every product)
  add --json to either for one JSON object on stdout (for agents)

Each product has a shortcut that fills in <product>: `python3 -I tools/new-country.py new|check "<Country>"`.

Agent contract:
  * never prompts, never touches a website, never overwrites a file (`new` skips what exists)
  * exit 0 = done (check: Step 0 complete) · 1 = open items (check) · 2 = usage or setup error
  * every open item carries its pipeline step (N2–N8 in _shared/NEW-COUNTRY.md); `next` is the first one to do
  * the country is matched case-insensitively to an existing folder, so "pakistan" reuses countries/Pakistan/
"""
import argparse, datetime, json, re, shutil, sys
from pathlib import Path

import os
ROOT = Path(os.environ.get("KTI_ROOT") or Path(__file__).resolve().parents[2])   # .../Projects (KTI_ROOT: tests)
MAP_TOOL = ROOT / "Lunch Talks" / "tools" / "make-map-data.py"

PRODUCTS = {
    "lunch-talks": {
        "dir": "Lunch Talks",
        "page": "fear-of-networking",                 # default talk slug (the staging post's topic)
        "page_arg": True,                             # --page picks the talk folder
        "fixed": {"site url", "wp-admin", "staging page title", "contact email"},
        "later": set(),                               # every row is a Step 0 row
        "form_field": {"lunch talk forminator form id", "lunch talk form"},
    },
    "customized": {
        "dir": "Customized Corporate Training",
        "page": "customized-corporate-training",
        "fixed": {"site url", "wp-admin", "new page url", "page title", "page slug", "status", "contact email"},
        "later": {"page post id", "page edit url", "preview url", "live url"},   # Step 2 and after
        "form_field": {"customized form id"},
    },
    "courses": {                                      # Corporate Training Courses (one page per course, many per domain)
        "dir": "Corporate Training Courses",
        "page": None,                                 # no default: --page <course-slug>, e.g. 21st-century-skills
        "page_arg": True,
        "page_dirs": ("templates", "backups"),        # images are per country (one library per domain), not per course
        "country_dirs": ("images",),
        "fixed": {"site url", "wp-admin", "contact email", "course staging page title", "course staging page url"},
        "later": {"country image library"},           # filled when the domain's images are uploaded (Step 5)
        "form_field": {"course form id"},
    },
}

# Site facts that are the same whichever product asks. Normalised field names (see norm()).
SHARED = [
    ["site url"], ["wp-admin"], ["login"],
    ["theme / page builder", "theme · editor"],
    ["full-width template name"], ["page options to set"], ["header position"],
    ["theme fonts loaded", "site fonts"], ["forms plugin"], ['form "from"'],
    ["phone default", "form phone default"],
    ["lunch talks hub url"], ["corporate training courses url"],
    ["privacy policy url", "privacy / terms", "contact / about / privacy / terms urls"],
    ["customised training page url", "live url"],   # a Customized page that already exists
    ["footer: linkedin / facebook urls", "social links"],
    ["footer: quick links + course category urls", "footer course links"],
    ["locations list", "cities"],
    ["category pages / hub tabs", "course categories"],
    ["server stable?", "server"],
    ["reviews page", "reviews"],
    ["site logo"],
    ["stand-in images"],
    ["contact details", "contact details for"],
]
COPIED = " *(copied from {src}, {date}: recheck)*"


def norm(field):
    f = re.sub(r"\(.*?\)", "", field).replace("*", "").strip().lower()
    return re.sub(r"\s+", " ", f)


def shared_key(field):
    n = norm(field)
    for group in SHARED:
        if n in group:
            return group[0]
    return None


def parse_rows(text):
    """Two-column `| Field | Value |` rows of the first table (before the decisions section)."""
    head = text.split("## First-page decisions")[0]
    rows = {}
    for line in head.splitlines():
        parts = line.split("|")
        if len(parts) == 4 and parts[0].strip() == "" and parts[3].strip() == "":
            f, v = parts[1].strip(), parts[2].strip()
            if f and f.lower() != "field" and not set(f) <= set("-: "):
                rows[f] = v
    return rows


def strip_note(v):
    return re.sub(r"\s*\*\(copied from .*?\)\*", "", v).strip()


def cfolder(country):
    return country.strip().replace(" ", "-")


def fill(text, country, sub, iso2):
    text = text.replace("<country-slug>", cfolder(country).lower())   # the country name in page slugs (UAE → uae)
    text = text.replace("<Country>", country).replace("<Domain>", country).replace("<country>", sub)
    if iso2:
        text = text.replace("<cc>", iso2)
    return text


def natural(p):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


class Job:
    def __init__(self, dry):
        self.dry, self.log = dry, []

    def mkdir(self, p):
        if not p.exists():
            self.log.append(f"+ dir  {p.relative_to(ROOT)}/")
            if not self.dry:
                p.mkdir(parents=True)

    def write(self, p, text):
        if p.exists():
            self.log.append(f"= keep {p.relative_to(ROOT)} (exists)")
            return False
        self.log.append(f"+ file {p.relative_to(ROOT)}")
        if not self.dry:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
        return True

    def copy(self, src, dst):
        if dst.exists():
            self.log.append(f"= keep {dst.relative_to(ROOT)} (exists)")
            return
        self.log.append(f"+ copy {src.relative_to(ROOT) if ROOT in src.parents else src} → {dst.relative_to(ROOT)}")
        if not self.dry:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)


# Which product's DOMAIN.md to copy a site fact from first (the first filled value wins). Customized was the
# first product checked on a live site (Pakistan, 2026-11-19), so its facts are preferred.
SOURCE_ORDER = ["customized", "lunch-talks", "courses"]


def siblings(key, country):
    for k in sorted(PRODUCTS, key=lambda k: SOURCE_ORDER.index(k) if k in SOURCE_ORDER else 99):
        p = PRODUCTS[k]
        if k != key:
            d = ROOT / p["dir"] / "countries" / cfolder(country)
            if d.is_dir():
                yield k, d


def make_domain(key, prod, a, today):
    tpl = (ROOT / prod["dir"] / "DOMAIN-TEMPLATE.md").read_text()
    text = fill(tpl, a.country, a.subdomain, a.iso2)
    template_rows = parse_rows(text)
    copied = []
    for sk, sdir in siblings(key, a.country):
        sfile = sdir / "DOMAIN.md"
        if not sfile.exists():
            continue
        srows = {shared_key(f): strip_note(v) for f, v in parse_rows(sfile.read_text()).items() if shared_key(f)}
        sib_tpl = parse_rows(fill((ROOT / PRODUCTS[sk]["dir"] / "DOMAIN-TEMPLATE.md").read_text(),
                                  a.country, a.subdomain, a.iso2))
        sib_unfilled = {shared_key(f): v for f, v in sib_tpl.items() if shared_key(f)}
        src = f"{PRODUCTS[sk]['dir']}/countries/{cfolder(a.country)}/DOMAIN.md"
        for f, v in template_rows.items():
            k = shared_key(f)
            val = srows.get(k)
            if not k or not val or val == sib_unfilled.get(k) or norm(f) in prod["fixed"]:
                continue
            if f in copied:
                continue                              # an earlier product already gave this fact
            new = f"| {f} | {val}{COPIED.format(src=src, date=today)} |"
            pat = re.compile(r"^\|\s*" + re.escape(f) + r"\s*\|.*\|\s*$", re.M)
            text, n = pat.subn(lambda m: new, text, count=1)
            if n:
                template_rows[f] = val
                copied.append(f)
    text = text.rstrip() + (f"\n\n_Scaffolded {today} by `_shared/tools/new-country.py`"
                            + (f"; {len(copied)} site facts copied from the other product (recheck in Step 0)." if copied else ".")
                            + "_\n")
    return text, copied


DESIGN_STUB = """# {country} design system ({sub}.knowlesti.com) · {product}

> **Stub from `new-country.py`, {date}.** Write it from this domain's own templates on the first page (Step 1).
> The format follows Qatar (Lunch Talks) and Pakistan (Customized). Never copy another domain's look.

## Site setup that shapes the layout
- Header position · page column width · container-query breakpoints · fonts:

## Look
| Element | {country} choice |
|---|---|
| Palette | |
| Icon rotation | |
| Headings | |
| Motifs | |
| Section padding | |
| (one row per section, in page order) | |

## Tried and rejected (don't re-propose)
-
"""


def fail(msg, as_json):
    if as_json:
        print(json.dumps({"ok": False, "error": msg}))
    else:
        print(f"error: {msg}", file=sys.stderr)
    sys.exit(2)


def step_for(field, prod):
    n = norm(field)
    if n in prod["form_field"]:
        return "N6"
    if n == "login" or n.startswith("access"):
        return "N3"
    if any(w in n for w in ("staging", "page url", "page title", "page slug", "customised training page")):
        return "N5"
    return "N4"


def emit(result, as_json):
    """Print the result (text or JSON) and exit with the agent-contract code."""
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    else:
        if result.get("dry_run"):
            print("DRY RUN, nothing written")
        for p in result["products"]:
            print(f"## {p['product']}: {p['folder']}  [{p['status']}]")
            for x in p.get("actions", []):
                print(f"  {x}")
            if p.get("copied"):
                print(f"  copied site facts (recheck in N4): {', '.join(p['copied'])}")
            for x in p.get("issues", []):
                print(f"  ✗ [{x['step']}] {x['msg']}")
            for x in p.get("warnings", []):
                print(f"  ! {x}")
            for x in p.get("info", []):
                print(f"  · {x}")
            print()
        print(f"NEXT: {result['next']}")
    sys.exit(result["exit"])


def cmd_new(a):
    today = datetime.date.today().isoformat()
    tdir = None
    if a.templates:
        tdir = Path(a.templates).expanduser()
        if not tdir.is_dir():
            fail(f"--templates folder not found: {tdir}", a.json)
    out = {"cmd": "new", "country": a.country, "dry_run": a.dry_run, "products": []}
    for key in keys(a.product, a.json):
        prod = PRODUCTS[key]
        job = Job(a.dry_run)
        cdir = ROOT / prod["dir"] / "countries" / cfolder(a.country)
        slug = a.page if (a.page and prod.get("page_arg")) else prod["page"]
        page = cdir / slug if slug else None
        existed = (cdir / "DOMAIN.md").exists()
        job.mkdir(cdir)
        dom = cdir / "DOMAIN.md"
        copied, warnings = [], []
        if not existed:
            text, copied = make_domain(key, prod, a, today)
            job.write(dom, text)
        else:
            job.log.append(f"= keep {dom.relative_to(ROOT)} (exists)")
        job.write(cdir / "DESIGN.md", DESIGN_STUB.format(country=a.country, sub=a.subdomain, product=prod["dir"], date=today))
        # sessions started in the country folder may read/edit the product's rules, tools and _shared (CLAUDE.md)
        job.write(cdir / ".claude" / "settings.json",
                  json.dumps({"permissions": {"additionalDirectories": [str(ROOT)]}}, indent=2) + "\n")
        # map: reuse the other product's, else a config to fill in
        reused = False
        for _, sdir in siblings(key, a.country):
            for f in sorted(sdir.glob("*-map.json")) + sorted(sdir.glob("map-config.json")):
                job.copy(f, cdir / f.name)
                reused = True
        if not reused and not list(cdir.glob("*-map.json")) and not (cdir / "map-config.json").exists():
            cfg = {"iso3": a.iso3 or "<ISO3>", "iso2": a.iso2 or "<iso2>", "out": f"{cfolder(a.country).lower()}-map.json",
                   "groups": {}, "places": {}}
            job.write(cdir / "map-config.json", json.dumps(cfg, indent=2) + "\n")
            if not (a.iso2 and a.iso3):
                warnings.append("map-config.json has <ISO3>/<iso2> placeholders: pass --iso2/--iso3 or fill them in N7")
        for sub in prod.get("country_dirs", ()):
            job.mkdir(cdir / sub)
        if page is None:
            warnings.append(f"no page folder made: pass --page <slug> ({key} has no default page)")
        else:
            for sub in prod.get("page_dirs", ("templates", "images", "backups")):
                job.mkdir(page / sub)
        if page is None:
            pass
        elif tdir:
            src = sorted([p for p in tdir.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")], key=natural)
            if not src:
                warnings.append(f"no images in {tdir}")
            for i, p in enumerate(src, 1):
                job.copy(p, page / "templates" / f"template-{i}{p.suffix.lower()}")
        elif not ((page / "templates").is_dir() and list((page / "templates").glob("template-*"))):
            warnings.append(f"no templates yet: ask the user to put them in {(page / 'templates').relative_to(ROOT)}/ "
                            "(needed for Step 1, not Step 0)")
        if key == "customized" and "Live URL" in copied:
            warnings.append("the other product links an existing Customized page: Step 0 (N5) says stop and ask the user")
        out["products"].append({"product": key, "folder": str(cdir.relative_to(ROOT)),
                                "status": "existed" if existed else ("would create" if a.dry_run else "created"),
                                "actions": job.log, "copied": copied, "warnings": warnings})
    out["ok"], out["exit"] = True, 0
    first = "N2 (recheck the copied facts)" if any(p["copied"] for p in out["products"]) else "N3 (access)"
    out["next"] = (f"{first} in _shared/NEW-COUNTRY.md, then "
                   f"`check {a.product if a.product != 'both' else '<product>'} \"{a.country}\"`")
    emit(out, a.json)


def filled_shared(rows, tpl):
    """Shared site facts that are really filled in (not blank, not the template's own text)."""
    t = {norm(f): v for f, v in tpl.items()}
    out = {}
    for f, v in rows.items():
        k, val = shared_key(f), strip_note(v)
        if k and val and val != t.get(norm(f)) and not val.upper().startswith("TBD") and "<" not in val:
            out[k] = val
    return out


def check_one(key, a):
    prod = PRODUCTS[key]
    cdir = ROOT / prod["dir"] / "countries" / cfolder(a.country)
    res = {"product": key, "folder": str(cdir.relative_to(ROOT)), "issues": [], "info": []}
    issue = lambda step, msg: res["issues"].append({"step": step, "msg": msg})
    dom = cdir / "DOMAIN.md"
    if not dom.exists():
        issue("N1", f"no DOMAIN.md: run `new` for {key} first")
        res["status"] = "not scaffolded"
        return res
    text = dom.read_text()
    rows = parse_rows(text)
    tpl = parse_rows(fill((ROOT / prod["dir"] / "DOMAIN-TEMPLATE.md").read_text(), a.country, a.subdomain, None))
    tpl_n = {norm(f): v for f, v in tpl.items()}
    for f, v in rows.items():
        n, val = norm(f), strip_note(v)
        if n in prod["later"]:
            continue
        t = tpl_n.get(n)
        unfilled = (not val or val.startswith("←") or val.upper().startswith("TBD") or re.search(r"<[A-Za-z][^>]*>", val)
                    or (t is not None and n not in prod["fixed"] and val == t))
        if unfilled:
            issue(step_for(f, prod), f"row not filled: {f}")
        elif "*(copied from" in v:
            issue("N2", f"copied, not rechecked yet: {f} (recheck on the site, then delete the *(copied…)* note)")
    ident = lambda f: "FORM" if norm(f) in prod["form_field"] else (shared_key(f) or norm(f))
    have = {ident(f) for f in rows}
    missing = [f for f in tpl if norm(f) not in prod["later"] and ident(f) not in have]
    if missing:
        res["info"].append("rows in DOMAIN-TEMPLATE.md but not in this DOMAIN.md (older format? add them, or say why not): "
                           + "; ".join(missing))
    if re.search(r"^\|\s*1–\d+\s*\|\s*\|", text, re.M):
        issue("N8", "first-page decisions not answered (ask them in one message)")
    form = next((v for f, v in rows.items() if norm(f) in prod["form_field"]), "")
    if not re.search(r"\d{3,}", strip_note(form)):
        issue("N6", "no Forminator form ID recorded")
    if not list(cdir.glob("*-map.json")):
        issue("N7", "no map data: fill map-config.json and run make-map-data.py"
              if (cdir / "map-config.json").exists() else "no map-config.json or map data")
    design = cdir / "DESIGN.md"
    if not design.exists() or "Stub from `new-country.py`" in design.read_text():
        res["info"].append("DESIGN.md is still a stub (fine until Step 1)")
    for d in sorted(x for x in cdir.iterdir() if x.is_dir() and (x / "templates").is_dir()):
        n = len(list((d / "templates").glob("template-*")))
        res["info"].append(f"{d.name}/templates: {n} template(s)" + ("" if n else ": ask the user for them before Step 1"))
    mine = filled_shared(rows, tpl)
    for sk, sdir in siblings(key, a.country):
        if (sdir / "DOMAIN.md").exists():
            stpl = parse_rows(fill((ROOT / PRODUCTS[sk]["dir"] / "DOMAIN-TEMPLATE.md").read_text(),
                                   a.country, a.subdomain, None))
            theirs = filled_shared(parse_rows((sdir / "DOMAIN.md").read_text()), stpl)
            for k, v in mine.items():
                if k in theirs and v != theirs[k]:
                    res["info"].append(f"differs from {sk}: {k} (make both DOMAIN.md files agree if it's the same fact)")
    res["issues"].sort(key=lambda x: x["step"])
    res["status"] = "complete" if not res["issues"] else f"{len(res['issues'])} open"
    return res


def cmd_check(a):
    out = {"cmd": "check", "country": a.country,
           "products": [check_one(k, a) for k in keys(a.product, a.json)]}
    issues = [i for p in out["products"] for i in p["issues"]]
    out["ok"] = not issues
    out["exit"] = 0 if out["ok"] else 1
    if out["ok"]:
        out["next"] = "Step 0 complete: go on to Step 1 (intake) of the product's job file"
    else:
        first = issues[0]
        out["next"] = f"{first['step']} in _shared/NEW-COUNTRY.md: {first['msg']}"
    emit(out, a.json)


def keys(product, as_json=False):
    if product == "both":
        return ["lunch-talks", "customized"]
    if product == "all":
        return list(PRODUCTS)
    if product not in PRODUCTS:
        fail(f"unknown product {product!r}; one of: {', '.join(PRODUCTS)}, both", as_json)
    if not (ROOT / PRODUCTS[product]["dir"] / "DOMAIN-TEMPLATE.md").exists():
        fail(f"{PRODUCTS[product]['dir']}/DOMAIN-TEMPLATE.md not found under {ROOT}", as_json)
    return [product]


def resolve_country(name):
    """Reuse an existing folder's spelling ("pakistan" → "Pakistan") so agents never create a duplicate."""
    want = cfolder(name).lower()
    for p in PRODUCTS.values():
        d = ROOT / p["dir"] / "countries"
        if d.is_dir():
            for c in d.iterdir():
                if c.is_dir() and c.name.lower() == want:
                    return c.name.replace("-", " ")
    return name.strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for name in ("new", "check"):
        p = sp.add_parser(name)
        p.add_argument("product")
        p.add_argument("country")
        p.add_argument("--subdomain", help="site subdomain if not the lowercase country (e.g. ae for UAE)")
        p.add_argument("--json", action="store_true", help="print one JSON object (for agents)")
        if name == "new":
            p.add_argument("--iso2"); p.add_argument("--iso3")
            p.add_argument("--page", help="page folder slug: Lunch Talks talk (default fear-of-networking) "
                                          "or Corporate Training Courses course (required, e.g. 21st-century-skills)")
            p.add_argument("--templates", help="folder of template images to copy in, in name order")
            p.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    a.country = resolve_country(a.country)
    a.subdomain = (a.subdomain or cfolder(a.country)).lower()
    if a.cmd == "new":
        a.iso2 = a.iso2.lower() if a.iso2 else None
        a.iso3 = a.iso3.upper() if a.iso3 else None
        cmd_new(a)
    else:
        cmd_check(a)


if __name__ == "__main__":
    main()
