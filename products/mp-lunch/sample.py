"""A made-up lunch talks hub for shared/tools/self-test.py: every talk with a card line → catalogue.py, its "Other" rows placed."""
import html, json, re


def make(eng, folder, name, site, names, run):
    talks = sorted(json.loads((eng / "products/mp-lunch/talk-blurbs.json").read_text(encoding="utf-8")))
    slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    hub, f = folder / "hub.html", folder / "talk-catalogue.md"
    hub.write_text(f"<h2>Lunch Talk Topics in {name}</h2><ul>" + "".join(
        f'<li><a href="https://{site}.knowlesti.com/{slug(n)}-lunch-talk/">{html.escape(n)} Lunch Talk in {name}</a></li>' for n in talks) + "</ul>", encoding="utf-8")
    f.unlink(missing_ok=True)
    code, log = run(eng, "products/mp-lunch/catalogue.py", name, hub, "--areas", "mockup", "--write")
    if code or not f.exists():
        return log or "no catalogue written"
    t = f.read_text(encoding="utf-8")
    m = re.search(r"^## \d+ · [^\n]+\n+Key other\b.*?(?=^## |\Z)", t, re.S | re.M)
    if m:                                                  # as at Stage 1: into a real area
        moved = re.findall(r"^\| .*`.*$", m.group(0), re.M)
        t = t.replace(m.group(0), "").rstrip() + "\n" + "\n".join(moved) + "\n"
        last = list(re.finditer(r"^(## \d+ · .+? \()(\d+)\)", t, re.M))[-1]
        f.write_text(t[:last.start()] + f"{last.group(1)}{int(last.group(2)) + len(moved)})" + t[last.end():], encoding="utf-8")
