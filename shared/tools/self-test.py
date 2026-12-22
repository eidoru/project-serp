#!/usr/bin/env python3
"""Does the engine work on its own? Sets up two made-up countries in a temporary copy, builds every page and form, checks them.

  python3 -I shared/tools/self-test.py [--keep <new folder>]

Copies the engine without countries/ to a temporary folder (--keep: to that folder, which stays, to look at the pages in
shared/tools/.bridge/out/), so nothing in the project changes and no website is opened. There, only with the engine's own tools:
  * new-country.py: "Testland" (an Elementor site) and "New Testland" (Avada), every product; check must find nothing open;
  * a made-up map, and made-up hubs through each catalogue.py (products/<product>/sample.py);
  * every product's starter.py, copied as a job does, then check-page.py: no error; no real country's name; the footer of its site type;
  * make-form.py for every product with a form, then its own --compare; check-engine.py; job.py for every product and stage.
Exit 0 = all passed. The words and links it uses are samples: it does not judge how a page looks.
"""
import argparse, importlib.util, json, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LANDS = [("Testland", "testland", "Elementor 4.4", "elementor_header_footer"), ("New Testland", "newtestland", "Avada 7.12", "100-width.php")]
OUT = "shared/tools/.bridge/out"
CITIES = ["Northport", "Eastbridge", "Southhaven", "Westford"]
fails, SAMPLES = [], {}
COUNTRY = re.compile(r"(?<![A-Za-z])(" + "|".join(re.escape(l) for l in (ROOT / "shared/country-names.txt").read_text(encoding="utf-8").splitlines() if l and l[0] != "#")
                     + r")(?![A-Za-z])")


def run(cwd, *args):
    r = subprocess.run([sys.executable, "-I", "-B", *map(str, args)], cwd=cwd, capture_output=True, text=True, timeout=60)
    return r.returncode, (r.stdout + r.stderr).strip()


def note(ok, what, detail=""):
    if not ok:
        fails.append(what)
    return f"  {'ok  ' if ok else 'FAIL'} {what}" + (f"\n         {detail}" if detail and not ok else "")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def fill(text, name, sub, builder, template):
    """DOMAIN.md with every row a job needs. A row not named here keeps the template's own words."""
    site = f"https://{sub}.knowlesti.com"
    u = lambda s: f"{site}/{s}-in-{slug(name)}/"
    rows = {"Page builder": f"**{builder}**", "Full-width template name": f"`{template}`", "Theme fonts loaded": "Inter", "Phone default": "ee +372, placeholder \"512 3456\"",
            "Server stable?": "yes", "Access confirmed on": "2000-01-01", "Form \"From\"": f"Knowles Training Institute {name} · it@ssgc.group",
            "Corporate training courses hub": u("corporate-training-courses"), "Customized page": u("customized-corporate-training") + " (live)",
            "Lunch talks hub": u("lunch-talks"), "Contact · About": f"{site}/contact-us/ · {site}/about-us/", "Privacy · Terms": f"{site}/privacy-policy/ · {site}/terms/",
            "Reviews (real testimonials)": f"{site}/reviews/", "Site logo": f"{site}/wp-content/uploads/logo.webp",
            "Social": "https://www.linkedin.com/company/knowles-training-institute/ · https://www.facebook.com/KnowlesTrainingInstitute",
            "Demonym": name, "Cities": ", ".join(CITIES), "Contact details": "none published", "National goal or vision": "none", "Key sectors": "Sample sector",
            "Stand-in images": "101, 102, 103", "Currency": "USD", "Prices (Lunch Talk 1h · Half Day · Full Day · 2 Days)": "none shown",
            "Top 6 course categories": u("corporate-training-courses"), "Draft slug": "sample-draft", "Theme": "own", "Brand accent colour": "#0B6A6A",
            "Company facts": "guide.md", "Leadership courses": "course-catalogue.md", "Courses and categories": "course-catalogue.md", "Talks and areas": "talk-catalogue.md"}
    out = []
    for line in text.splitlines():
        m = re.match(r"\| (.+?) \| (.*) ?\|$", line)
        if m:
            k = m.group(1)
            if k in rows:
                line = f"| {k} | {rows[k]} |"
            elif k.lower().endswith("form id") and not m.group(2).startswith("none"):
                line = f"| {k} | 12345 |"
            elif re.search(r"post id$", k, re.I) and "draft" not in k.lower():
                line = f"| {k} | 123 |"
            elif re.search(r"(staging|live) .*url$|live page builder$", k, re.I) and "draft" not in k.lower():
                line = f"| {k} | {builder if 'builder' in k else u('sample-page')} |"
            elif re.search(r"(staging|page) edit url$", k, re.I):
                line = f"| {k} | {site}/wp-admin/post.php?post=123&action=edit |"
        out.append(line)
    return "\n".join(out) + "\n"


def draw_map(folder):
    """A square island of two regions with four cities."""
    cfg = json.loads((folder / "map/map-config.json").read_text(encoding="utf-8"))
    places = {c: [10 + 1.5 * (i % 2) + .5, 50 + 1.2 * (i // 2) + .4] for i, c in enumerate(CITIES)}
    box = lambda w, e: [[w, 50], [w, 52], [e, 52.3], [e, 50], [w, 50]]
    data = {"source": "self-test", "bbox": [10, 50, 13, 52.3], "mid_lat": 51, "country": [box(10, 13)], "places": places,
            "municipalities": [{"name": "West", "group": "West", "rings": [box(10, 11.5)]}, {"name": "East", "group": "East", "rings": [box(11.5, 13)]}]}
    (folder / "map" / cfg["out"]).write_text(json.dumps(data), encoding="utf-8")
    cfg |= {"places": places, "page": {"projection": {"lon0": 10, "lat0": 52.3, "k": 200}, "borders": True, "regions": [["West", CITIES[::2]], ["East", CITIES[1::2]]]}}
    (folder / "map/map-config.json").write_text(json.dumps(cfg), encoding="utf-8")


def sample(product, *args):
    """The product's own made-up hub or course list: products/<product>/sample.py → make(); None when it has none."""
    f = ROOT / "products" / product / "sample.py"
    if not f.exists():
        return None
    if product not in SAMPLES:
        spec = importlib.util.spec_from_file_location("sample_" + slug(product), f)
        SAMPLES[product] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(SAMPLES[product])
    return SAMPLES[product].make(*args, run)


def build(eng, name, sub, builder, product):
    folder = eng / "countries" / name.replace(" ", "-") / product
    shutil.copy(eng / "products" / product / "starter.py", folder / "build-page.py")
    out = eng / OUT / f"{slug(name)}-{product}.html"
    names = [f"Sample Course {i}" for i in range(1, 101)]
    for _ in range(150):                                   # a hub starter names real courses one by one: give it each one
        if (wrong := sample(product, eng, folder, name, sub, names)):
            return note(False, f"{name}: {product} sample", wrong[-500:])
        code, log = run(eng, folder / "build-page.py", out)
        lacks = re.search(r"has no course ['\"](.+?)['\"]:", log)
        if not lacks:
            break
        names.append(lacks.group(1))
    if code or not out.exists():
        return note(False, f"{name}: {product} builds", log[-500:])
    page = out.read_text(encoding="utf-8")
    code, log = run(eng, "shared/tools/check-page.py", out, "--dir", folder, *([] if "[forminator_form" in page else ["--no-form"]))
    wrong = [] if not code else [log[-500:]]
    if (real := sorted(set(COUNTRY.findall(page)))):       # the whole file, styles and script too
        wrong.append("names " + ", ".join(real))
    avada = "Avada" in builder
    if avada != ("© 20" in page) or avada == ("data-site-footer" in page) or (avada and "kti:el:" in page):
        wrong.append(f"not the footer or parts of an {builder} page")
    return note(not wrong, f"{name}: {product} builds and passes the page check", " · ".join(wrong))


def form(eng, name, product):
    a = ["shared/tools/make-form.py", product, name, "--brand", "#0B6A6A", "--out", eng / OUT / f"{slug(name)}-{product}-form.json"]
    code, log = run(eng, *a)
    if not code:
        code, log = run(eng, *a[:5], "--compare", a[-1])
    return note(not code, f"{name}: {product} form", log[-400:])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--keep")
    a = ap.parse_args()
    if a.keep and Path(a.keep).exists():
        sys.exit(f"{a.keep} exists: give a new folder")
    tmp = None if a.keep else tempfile.TemporaryDirectory(prefix="kti-self-test-")
    eng = Path(a.keep or tmp.name).resolve()
    listed = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard"], capture_output=True, text=True, check=True).stdout.splitlines()
    for f in sorted(set(listed)):
        if not f.startswith("countries/") and (ROOT / f).is_file():
            (eng / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / f, eng / f)
    (eng / OUT).mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(eng)], check=True)
    sys.path.insert(0, str(eng / "shared/tools"))
    sys.dont_write_bytecode = True
    from kti_products import PRODUCTS

    print("Set up")
    for name, sub, builder, template in LANDS:
        folder = eng / "countries" / name.replace(" ", "-")
        code, log = run(eng, "shared/tools/new-country.py", "new", name, "--subdomain", sub, "--iso2", "ee", "--iso3", "EST")
        for p in PRODUCTS:
            c, l = run(eng, "shared/tools/new-country.py", "add-product", p, name)
            code, log = code or c, log + l
        (folder / "DOMAIN.md").write_text(fill((folder / "DOMAIN.md").read_text(encoding="utf-8"), name, sub, builder, template), encoding="utf-8")
        draw_map(folder)
        for p in PRODUCTS:
            (folder / p / "section-map.md").write_text("# Section map\n", encoding="utf-8")
        _, still = run(eng, "shared/tools/new-country.py", "check", name)
        still = [l.strip() for l in still.splitlines() if "✗" in l]
        print(note(not code and not still, f"{name}: set up, nothing open", log[-300:] if code else "; ".join(still)))

    with ThreadPoolExecutor(4) as pool:
        print("Pages")
        for line in pool.map(lambda j: build(eng, *j), [(n, s, b, p) for n, s, b, _ in LANDS for p, d in PRODUCTS.items() if b.split()[0].lower() in d["builders"]]):
            print(line)
        print("Forms")
        for line in pool.map(lambda j: form(eng, *j), [(n, p) for n, *_ in LANDS for p, d in PRODUCTS.items() if d.get("enquiry")]):
            print(line)
        print("Tools")
        bad = []
        def job(j):
            code, log = run(eng, "shared/tools/job.py", *j)
            gone = [f for f in re.findall(r"^  ((?:shared|products|countries)/\S+\.\w+)", log, re.M) if not (eng / f).exists()]
            return f"{' '.join(j)}: {log[-200:] if code else 'lists missing files ' + ', '.join(gone)}" if code or gone else None
        jobs = [(p, n, "--stage", str(s)) for p in PRODUCTS for n, *_ in LANDS for s in range(5)]
        bad = [b for b in pool.map(job, jobs) if b]
        print(note(not bad, f"job.py: {len(jobs)} product stages, every listed file exists", "\n         ".join(bad[:8])))
    code, log = run(eng, "shared/tools/check-engine.py")
    print(note(not code, "check-engine.py", log[-500:]))
    print(f"\n{'FAILED: ' + str(len(fails)) if fails else 'All passed'}" + (f" · pages in {eng / OUT}" if a.keep else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
