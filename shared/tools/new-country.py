#!/usr/bin/env python3
"""Set up and check a country for any KTI page product (Stage 0, see shared/NEW-COUNTRY.md).

  python3 -I shared/tools/new-country.py new "<Country>" [--subdomain S] [--iso2 xx --iso3 XXX] [--dry-run] [--json]
  python3 -I shared/tools/new-country.py add-product <lunch-talks|customized|courses|leadership|corporate|lunch-mother|about|contact> "<Country>" [--templates DIR] [--dry-run] [--json]
  python3 -I shared/tools/new-country.py check "<Country>" [--json]

new          country part: countries/<Country>/DOMAIN.md (from shared/DOMAIN-TEMPLATE.md) + map/map-config.json
add-product  product part: countries/<Country>/<product>/ (templates/, images/, DESIGN.md stub) + its part of DOMAIN.md
check        read-only: lists every open item of the country part and of each product part found in DOMAIN.md

Agent contract:
  * never prompts, never touches a website, never overwrites a file (it skips what exists)
  * exit 0 = done (check: Stage 0 complete) · 1 = open items · 2 = usage or setup error
  * --json: {ok, exit, next, country, folder, issues:[{part, step, msg}], warnings:[…], info:[…]}
  * every open item carries its step (N3–N7 in shared/NEW-COUNTRY.md); `next` is the first one to do
  * the country is matched case-insensitively to an existing folder, so "pakistan" reuses countries/Pakistan/
Rewritten 2026-11-21 for the country-first layout (one DOMAIN.md per country, one map, one folder per product).
2026-11-26: no first-page decisions to answer (each job guide has defaults); check_result() is used by job.py; the map's
shared `page` block (one drawn map for every product) is reported.
"""
import argparse, json, os, re, shutil, sys
from pathlib import Path

ROOT = Path(os.environ.get("KTI_ROOT") or Path(__file__).resolve().parents[2])   # the project root (KTI_ROOT: tests)
TEMPLATE = ROOT / "shared" / "DOMAIN-TEMPLATE.md"

PRODUCTS = {
    "lunch-talks": {
        "dir": "lunch-talks", "title": "Lunch Talks",
        "later": {"status", "final images", "draft post id", "draft preview url", "pushed to live"},
        "form": {"lunch talk form id"},
    },
    "customized": {
        "dir": "customized-corporate", "title": "Customized Corporate Training",
        "later": {"status", "page post id", "page edit url", "preview url", "live url", "final images",
                  "featured image · yoast", "draft post id", "draft preview url", "pushed to live"},
        "form": {"customized form id"},
    },
    "courses": {
        "dir": "corporate-training", "title": "Corporate Training Courses",
        "later": {"status", "image library", "draft post id", "draft preview url", "pushed to live"},
        "form": {"course form id"},
    },
    # Leadership mother page (products/motherpages-leadership, user 2026-12-02): the work is done on a new DRAFT page,
    # then pushed to the existing live page on the user's word.
    "leadership": {
        "dir": "motherpages-leadership", "title": "Leadership Mother Page",
        "later": {"status", "draft post id", "draft edit url", "draft preview url", "pushed to live", "final images",
                  "featured image · yoast"},
        "form": {"enquiry form id"},
    },
    # Corporate mother page (products/motherpages-corporate, user 2026-12-03): the domain's corporate training courses hub
    # rebuilt in the leadership mother page's look; draft page first, pushed to the live hub on the user's word.
    "corporate": {
        "dir": "motherpages-corporate", "title": "Corporate Mother Page",
        "later": {"status", "draft post id", "draft edit url", "draft preview url", "pushed to live", "final images",
                  "featured image · yoast"},
        "form": {"enquiry form id"},
        "mockups": False,          # no template images: the domain's leadership mother page is the design (user)
    },
    # Lunch mother page (products/motherpages-lunch, user 2026-12-03): the domain's lunch talks hub rebuilt on the
    # leadership mother page's structure in a wholly different theme; draft page first, pushed to the live hub on the
    # user's word.
    "lunch-mother": {
        "dir": "motherpages-lunch", "title": "Lunch Mother Page",
        "later": {"status", "draft post id", "draft edit url", "draft preview url", "pushed to live", "final images",
                  "featured image · yoast"},
        "form": {"enquiry form id"},
        "mockups": True,           # user, 2026-12-08: template images of its own (before: the leadership structure, no mock-ups)
    },
}
# About Us and Contact Us pages (products/about-us, products/contact-us; user 2026-12-08): the domain's existing pages
# rebuilt from mock-ups on a draft page, pushed onto the live page on the user's word. About has no form.
PRODUCTS["about"] = {
    "dir": "about-us", "title": "About Us Page",
    "later": {"status", "draft post id", "draft edit url", "draft preview url", "pushed to live", "final images",
              "featured image · yoast"},
    "form": {"enquiry form id"},
}
PRODUCTS["contact"] = {
    "dir": "contact-us", "title": "Contact Us Page",
    "later": {"status", "draft post id", "draft edit url", "draft preview url", "pushed to live", "final images",
              "featured image · yoast"},
    "form": {"contact form id"},
}
TITLES = {p["title"]: k for k, p in PRODUCTS.items()}
# Country-part rows that only some products need (checked when one of those products is on the country).
NEEDED_BY = {"contact details": {"courses", "contact"}, "national goal or vision": {"courses"}, "key sectors": {"courses"}}
# Products whose pages draw the country map (N7). A country with only other products (the leadership mother page has no
# map, 2026-12-02) reports a missing map as info, not as an open item.
MAP_NEEDED_BY = {"lunch-talks", "customized", "courses", "corporate", "lunch-mother", "contact"}
# Country-part rows that may stay open (info only).
OPTIONAL = {"wordpress", "other plugins", "photo style", "new page url (create)", "new page url",
            "page option field names", "map borders approved", "revisions"}


def norm(field):
    f = re.sub(r"\(.*?\)", "", field).replace("*", "").replace("`", "").strip().lower()
    return re.sub(r"\s+", " ", f)


def is_open(value):
    v = value.strip()
    if not v or v in ("-", "—"):
        return True
    if v.startswith("←"):
        return True
    if v.startswith("(") and v.endswith(")"):
        return True                                       # template guidance, e.g. "(look up on the site)"
    return bool(re.search(r"<(country|Country|ID|date|agent|cc|dial code|country-slug)>", v))


def cfolder(country):
    return country.strip().replace(" ", "-")


def resolve(country):
    base = ROOT / "countries"
    want = cfolder(country).lower()
    if base.exists():
        for d in base.iterdir():
            if d.is_dir() and d.name.lower() == want:
                return d
    return base / cfolder(country)


def fill(text, country, sub, iso2):
    text = text.replace("<country-slug>", cfolder(country).lower())
    text = text.replace("<Country>", country).replace("<country>", sub)
    return text.replace("<cc>", iso2) if iso2 else text


def split_parts(text):
    """{'head': …, 'country': …, '<product key>': …} from the H1 sections of a DOMAIN.md (or the template)."""
    parts, cur, buf = {}, "head", []
    for line in text.splitlines(keepends=True):
        m = re.match(r"^# (.+?)\s*$", line)
        if m and (m.group(1) == "Country part" or m.group(1) in TITLES):
            parts[cur] = "".join(buf)
            cur, buf = ("country" if m.group(1) == "Country part" else TITLES[m.group(1)]), []
        buf.append(line)
    parts[cur] = "".join(buf)
    return parts


def rows(section):
    """(section heading, field, value) for every two-column table row."""
    out, heading = [], ""
    for line in section.splitlines():
        if line.startswith("## ") or line.startswith("### "):
            heading = line.lstrip("#").strip()
        cells = line.split("|")
        if len(cells) == 4 and cells[0].strip() == "" and cells[3].strip() == "":
            f, v = cells[1].strip(), cells[2].strip()
            if f and not set(f) <= set("-: ") and f.lower() not in ("field", "page"):
                out.append((heading, f, v))
    return out


class Out:
    def __init__(self, dry):
        self.dry, self.info = dry, []

    def mkdir(self, p):
        if not p.exists():
            self.info.append(f"mkdir {p.relative_to(ROOT)}")
            if not self.dry:
                p.mkdir(parents=True)

    def write(self, p, text):
        if p.exists():
            self.info.append(f"skip  {p.relative_to(ROOT)} (exists)")
            return False
        self.info.append(f"write {p.relative_to(ROOT)}")
        if not self.dry:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        return True


def emit(result, as_json):
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    else:
        if result.get("error"):
            print("error:", result["error"])
        for line in result.get("info", []):
            print("  " + line)
        for w in result.get("warnings", []):
            print("  ! " + w)
        for i in result.get("issues", []):
            print(f"  ✗ [{i['step']}] {i['part']}: {i['msg']}")
        if "issues" in result:
            print("Stage 0 complete." if result["exit"] == 0 else f"{len(result['issues'])} open item(s). Next: {result['next']}")
    sys.exit(result["exit"])


def fail(msg, as_json):
    emit({"ok": False, "exit": 2, "error": msg}, as_json)


def template(as_json):
    if not TEMPLATE.exists():
        fail(f"{TEMPLATE.relative_to(ROOT)} not found", as_json)
    return TEMPLATE.read_text(encoding="utf-8")


def cmd_new(a):
    folder = resolve(a.country)
    country = folder.name.replace("-", " ") if folder.exists() else a.country.strip()
    sub = (a.subdomain or cfolder(country)).lower()
    o = Out(a.dry_run)
    parts = split_parts(fill(template(a.json), country, sub, a.iso2))
    o.mkdir(folder)
    o.write(folder / "DOMAIN.md", parts["head"] + parts["country"].rstrip() + "\n")
    o.mkdir(folder / "map")
    cfg = {"iso3": a.iso3 or "", "iso2": a.iso2 or "", "out": f"{cfolder(country).lower()}-map.json",
           "tolerance_deg": 0.0012, "min_area": 2e-05, "groups": {}, "places": {}}
    o.write(folder / "map" / "map-config.json", json.dumps(cfg, indent=2) + "\n")
    warn = [] if (a.iso2 and a.iso3) else ["no --iso2/--iso3 given: set them in map/map-config.json before N7"]
    emit({"ok": True, "exit": 0, "country": country, "folder": str(folder.relative_to(ROOT)), "info": o.info,
          "warnings": warn, "next": f"add-product <product> \"{country}\", then N3 access"}, a.json)


def natural(p):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


def cmd_add(a):
    if a.product not in PRODUCTS:
        fail(f"unknown product {a.product!r}; one of: {', '.join(PRODUCTS)}", a.json)
    prod = PRODUCTS[a.product]
    folder = resolve(a.country)
    if not (folder / "DOMAIN.md").exists():
        fail(f"{folder.relative_to(ROOT)}/DOMAIN.md not found: run `new \"{a.country}\"` first", a.json)
    country = folder.name.replace("-", " ")
    o, warn = Out(a.dry_run), []
    dom = (folder / "DOMAIN.md").read_text(encoding="utf-8")
    if a.product in split_parts(dom):
        o.info.append(f"skip  DOMAIN.md part '{prod['title']}' (exists)")
    else:
        # the subdomain from the country part's Site URL (Costa Rica, 2026-12-16: the folder name gave costa-rica, the site
        # is costarica.knowlesti.com)
        m = re.search(r"\| Site URL \| https?://([a-z0-9-]+)\.knowlesti\.com", dom)
        part = split_parts(fill(template(a.json), country, m.group(1) if m else cfolder(country).lower(), None))[a.product]
        o.info.append(f"add   DOMAIN.md part '{prod['title']}'")
        if not a.dry_run:
            (folder / "DOMAIN.md").write_text(dom.rstrip() + "\n\n---\n\n" + part.rstrip() + "\n", encoding="utf-8")
    p = folder / prod["dir"]
    for sub in ("templates", "images"):
        o.mkdir(p / sub)
    m = re.search(r"\| Site URL \| https?://([a-z0-9-]+)\.knowlesti\.com", dom)
    o.write(p / "DESIGN.md", f"# {country} design system ({m.group(1) if m else cfolder(country).lower()}.knowlesti.com) · {prod['title']}\n\n"
            "*Stub: written at Stage 1 from this site's own mock-ups (fonts, motifs, one row per section). The current look "
            "only.*\n\n## Build values (read by `build-page.py`)\nFill from `python3 -I shared/tools/pick-colours.py "
            "templates/*.png --md`, then rebuild.\n\n| Name | Value (JSON) | What it is |\n|---|---|---|\n"
            "| `VARS` | `{\"n\": \"#1F2933\", \"ink\": \"#3E4C59\", \"a\": \"#52606D\", \"b\": \"#7B8794\"}` | the page wrapper's colour variables (placeholder greys) |\n"
            "| `ROT` | `[\"a\", \"b\"]` | icon / card colour rotation |\n")
    if a.templates:
        src = Path(a.templates)
        pngs = sorted([f for f in src.iterdir() if f.suffix.lower() == ".png"], key=natural) if src.is_dir() else []
        if not pngs:
            warn.append(f"no PNG mock-ups in {a.templates}")
        for i, f in enumerate(pngs, 1):
            dst = p / "templates" / f"template-{i}.png"
            if dst.exists():
                o.info.append(f"skip  {dst.relative_to(ROOT)} (exists)")
            else:
                o.info.append(f"copy  {f.name} → {dst.relative_to(ROOT)}")
                if not a.dry_run:
                    shutil.copy2(f, dst)
    elif not any((p / "templates").glob("template-*.png")) if (p / "templates").exists() else True:
        if prod.get("mockups", True):
            warn.append(f"no mock-ups yet: put them in {(p / 'templates').relative_to(ROOT)}/ (or pass --templates)")
    if a.product == "customized" and re.search(r"customized-corporate-training-in-", dom):
        warn.append("DOMAIN.md already names a Customized page URL: check none exists before building (N5)")
    emit({"ok": True, "exit": 0, "country": country, "folder": str(p.relative_to(ROOT)), "info": o.info,
          "warnings": warn, "next": "N3 access, then `check`"}, a.json)


def check_result(folder):
    """The check of one country folder as a dict (no printing, no exit): used by cmd_check and shared/tools/job.py."""
    country = folder.name.replace("-", " ")
    parts = split_parts((folder / "DOMAIN.md").read_text(encoding="utf-8"))
    present = [k for k in PRODUCTS if k in parts]
    issues, warn, info = [], [], [f"products: {', '.join(present) or 'none yet'}"]
    # A product whose part has a "Map" row starting with "none" shows no map (the user's decision, e.g. Seychelles'
    # mother pages, 2026-12-04: "map: none, as the leadership page"), so it does not need the country's map.
    no_map = {k for k in present if any(norm(f) == "map" and re.match(r"\W*none\b", v, re.I) for _, f, v in rows(parts[k]))}
    map_needed = (MAP_NEEDED_BY & set(present)) - no_map
    info += [f"{k}: no map on this page (its Map row says none)" for k in sorted(no_map)]
    if "country" not in parts:
        issues.append({"part": "country", "step": "N1", "msg": "DOMAIN.md has no '# Country part' section"})
    for heading, f, v in rows(parts.get("country", "")):
        n = norm(f)
        if not is_open(v):
            continue
        if n in OPTIONAL:
            info.append(f"country: '{f}' not filled yet (optional)")
            continue
        if n in NEEDED_BY and not (NEEDED_BY[n] & set(present)):
            info.append(f"country: '{f}' not filled yet (needed before {', '.join(sorted(NEEDED_BY[n]))})")
            continue
        step = "N3" if n.startswith("access confirmed") else "N7" if n == "map" else "N4"
        if step == "N7" and not map_needed:
            info.append(f"country: '{f}' not filled yet (needed before {', '.join(sorted(MAP_NEEDED_BY))})")
            continue
        issues.append({"part": "country", "step": step, "msg": f"'{f}' ({heading}) is not filled in"})
    # N7 map: the data, and the one drawn map every product uses
    cfg = folder / "map" / "map-config.json"
    issues_before_map = len(issues)
    maps = [m for m in (folder / "map").glob("*-map.json")] if (folder / "map").exists() else []
    # A reused map (user, Taiwan 2026-12-01: "reuse the existing Taiwan map on the web page"): map-config.json →
    # "reuse": {"svg": [files in map/], "css": file, "from": source} replaces the drawn map and its data.
    try:
        reuse = json.loads(cfg.read_text(encoding="utf-8")).get("reuse") if cfg.exists() else None
    except ValueError:
        reuse = None
    if not cfg.exists():
        issues.append({"part": "country", "step": "N7", "msg": "map/map-config.json is missing"})
    if reuse:
        missing = [f for f in (reuse.get("svg") or []) + [reuse.get("css")] if f and not (folder / "map" / f).exists()]
        if missing or not reuse.get("svg"):
            issues.append({"part": "country", "step": "N7", "msg": f"reused map files missing: {missing or 'svg'}"})
        else:
            info.append(f"map: reused from {reuse.get('from', '?')} ({', '.join(reuse['svg'])})")
    elif not maps:
        issues.append({"part": "country", "step": "N7", "msg": "no map/<country>-map.json yet: run shared/tools/make-map-data.py"})
    else:
        try:
            data = json.loads(maps[0].read_text(encoding="utf-8"))
            places = data.get("places") or {}
            info.append(f"map: {maps[0].name}, {len(places)} places")
            if not places or not data.get("country"):
                issues.append({"part": "country", "step": "N7", "msg": f"{maps[0].name} has no places or no outline"})
        except ValueError:
            issues.append({"part": "country", "step": "N7", "msg": f"{maps[0].name} is not valid JSON"})
    if cfg.exists():
        try:
            page = json.loads(cfg.read_text(encoding="utf-8")).get("page")
        except ValueError:
            page = None
            issues.append({"part": "country", "step": "N7", "msg": "map/map-config.json is not valid JSON"})
        if not page and not reuse:
            warn.append("map: no shared `page` block in map-config.json yet (the drawn map every product uses): "
                        "add it before the next page that shows the map (shared/NEW-COUNTRY.md → N7)")
    if not map_needed:                                       # no product here draws the map: info only
        info += [f"map (not needed yet): {i['msg']}" for i in issues[issues_before_map:]]
        del issues[issues_before_map:]
        warn = [w for w in warn if not w.startswith("map: no shared `page` block")]
    for key in present:
        prod, text = PRODUCTS[key], parts[key]
        for heading, f, v in rows(text):
            n = norm(f)
            if not is_open(v) or n in prod["later"]:
                continue
            if heading.lower().startswith("first-page"):
                continue                                      # old decision tables: defaults now (2026-11-26)
            step = "N6" if n in prod["form"] else "N5"
            issues.append({"part": key, "step": step, "msg": f"'{f}' is not filled in"})
        p = folder / prod["dir"]
        if not p.exists():
            issues.append({"part": key, "step": "N1", "msg": f"folder {p.relative_to(ROOT)}/ is missing: run add-product"})
            continue
        if prod.get("mockups", True) and not any(p.glob("templates/template-*.png")):
            warn.append(f"{key}: no mock-ups in {(p / 'templates').relative_to(ROOT)}/ (needed for Stage 1)")
        status = next((v for _, f, v in rows(text) if norm(f) == "status"), "")
        if re.search(r"\b(live|built|draft|signed off|done)\b", status, re.I) and not (p / "audit-log.md").exists():
            warn.append(f"{key}: DOMAIN.md says '{status[:40]}…' but there is no audit-log.md")
    order = ["N1", "N3", "N4", "N5", "N6", "N7"]
    issues.sort(key=lambda i: order.index(i["step"]) if i["step"] in order else 99)
    code = 1 if issues else 0
    nxt = f"{issues[0]['step']}: {issues[0]['msg']}" if issues else "Stage 0 is complete"
    return {"ok": True, "exit": code, "country": country, "folder": str(folder.relative_to(ROOT)), "next": nxt,
            "issues": issues, "warnings": warn, "info": info}


def cmd_check(a):
    folder = resolve(a.country)
    if not (folder / "DOMAIN.md").exists():
        fail(f"{folder.relative_to(ROOT)}/DOMAIN.md not found: run `new \"{a.country}\"` first", a.json)
    emit(check_result(folder), a.json)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    n = sp.add_parser("new"); n.add_argument("country")
    n.add_argument("--subdomain"); n.add_argument("--iso2"); n.add_argument("--iso3")
    ad = sp.add_parser("add-product"); ad.add_argument("product"); ad.add_argument("country")
    ad.add_argument("--templates")
    c = sp.add_parser("check"); c.add_argument("country")
    for s in (n, ad, c):
        s.add_argument("--json", action="store_true")
    for s in (n, ad):
        s.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    {"new": cmd_new, "add-product": cmd_add, "check": cmd_check}[a.cmd](a)


if __name__ == "__main__":
    main()
