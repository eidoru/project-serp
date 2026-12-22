"""A made-up courses hub for shared/tools/self-test.py: `names` in eight categories → catalogue.py."""
import html, re


def make(eng, folder, name, site, names, run):
    slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    hub, f = folder / "hub.html", folder / "course-catalogue.md"
    hub.write_text("".join(f'<div id="elementor-tab-title-{i}">Sample {i} Training Courses in {name}</div><div id="elementor-tab-content-{i}"><ul>' + "".join(
        f'<li>One line about it. <a href="https://{site}.knowlesti.com/{slug(n)}-training-course/">{html.escape(n)} Training Course in {name}</a></li>'
        for n in names[i - 1::8]) + "</ul></div></section>" for i in range(1, 9)), encoding="utf-8")
    f.unlink(missing_ok=True)
    code, log = run(eng, "products/mp-corporate/catalogue.py", name, hub, "--write")
    return (log or "no catalogue written") if code or not f.exists() else None
