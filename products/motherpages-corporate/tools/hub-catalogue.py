#!/usr/bin/env python3
"""Corporate mother page: the course catalogue from the domain's live corporate training courses hub (Stage 0 / 1).

  python3 -I products/motherpages-corporate/tools/hub-catalogue.py <Country> <hub.html> [--write]

<hub.html> is the hub page as served (saved with curl, or the backup's rendered HTML). The hub lists every course of
the domain in category tabs (Nigeria: Elementor toggle/tabs widget, 14 tabs, ids elementor-tab-title-<n>; Qatar, 2026-12-16:
Avada fusion_tabs with an accordion per tab, ids tab-<hash>: parse_avada). Prints a
summary; --write writes countries/<Country>/motherpages-corporate/course-catalogue.md (never over an existing one).
Each course: its name (the link text without "Training Course in <Country>"), its URL and the first sentence of the
hub's own description. Categories keep the hub's order and its tab number (the old #elementor-tab-title-<n> links of
the site footer and other pages still open that category on the new page). Written 2026-12-03 (user: motherpages-corporate).
"""
import html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def clean(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s).strip()


def first_sentence(s, limit=170):
    s = re.sub(r"\s*Click here for a complete course overview.*$", "", s).strip()
    m = re.match(r"(.+?[.!?])(\s|$)", s)
    out = (m.group(1) if m else s).strip()
    return out if len(out) <= limit else out[:limit - 1].rsplit(" ", 1)[0] + "…"


SMALL = {"a", "an", "and", "as", "at", "by", "for", "from", "in", "into", "of", "on", "or", "the", "to", "with", "vs"}
UPPER = {"abc", "abcd", "b2b", "b2c", "crm", "hr", "it", "kpi", "kpis", "ms", "pr", "roi", "seo", "smart", "swot", "pestle",
         "ai", "csr", "esg", "okr", "okrs", "ux", "ui", "nlp", "sop", "sops", "pmp", "tqm", "myob", "eq"}


def tidy(name):
    """The hub's names are Title Cased by hand ("Coaching, Counselling And Mentoring"): small words lower case (not the
    first), known acronyms upper case, "21’St" → "21st". Kept otherwise as the hub writes them."""
    name = re.sub(r"\b([A-Z]) ([a-z]{2,})", r"\1\2", name)        # "H andling" (split by the hub's markup)
    name = re.sub(r"(\d+)[’']?\s*(st|nd|rd|th)\b", lambda m: m.group(1) + m.group(2).lower(), name, flags=re.I)
    out = []
    for i, w in enumerate(name.split(" ")):
        core = re.sub(r"[^\w&]", "", w).lower()
        if core in UPPER:
            w = re.sub(re.escape(core), core.upper(), w, flags=re.I)
        elif i and core in SMALL and not out[-1].endswith((":", "–", "-")):
            w = w.lower()
        out.append(w)
    name = " ".join(out)
    name = re.sub(r"([’'])S\b", r"\1s", name)                             # "Team’S" → "Team’s"
    return re.sub(r"\b(OKR|KPI|SOP)S\b", r"\1s", name)                       # "OKRS" → "OKRs"


def parse_avada(text, country, tail):
    """Avada hubs (Qatar, 2026-12-16): `fusion-tabs` (vertical), one `tab-pane id="tab-<hash>"` per category, inside it
    an accordion with one `fusion-panel` per course: the heading is the course name ("… Training Course in Doha, Qatar"),
    the body is the description ending in "Click here … <a href=course>". The tab id is a hash, not a number: old links
    are `#tab-<hash>` / `#fusion-tab-<hash>`."""
    titles = {k: v for k, v in re.findall(r'id="fusion-tab-([0-9a-f]+)"[^>]*>(.*?)</a>', text, re.S)}
    cats = []
    for tab, body in re.findall(r'<div class="tab-pane[^"]*"[^>]*id="tab-([0-9a-f]+)"[^>]*>(.*?)(?=<div class="tab-pane|</div></div></div><div class="fusion-(?:text|title|builder-row|separator)|\Z)', text, re.S):
        name = re.sub(r"\s*(Skills?\s+)?(Training\s+)?Courses\s*$", "", clean(titles.get(tab, "")), flags=re.I)
        courses, seen = [], set()
        for head, pbody in re.findall(r'class="fusion-toggle-heading">(.*?)</span>.*?class="panel-body[^"]*">(.*?)</div>', body, re.S):
            a = re.search(r'<a\b[^>]*href="([^"#]+)"[^>]*>', pbody)
            if not a or "training-course" not in a.group(1):
                continue
            url = re.sub(r"^https?://[^/]+", "", a.group(1).strip())
            if url in seen:
                continue
            seen.add(url)
            cname = tidy(tail.sub("", clean(head).rstrip(". ")))
            courses.append({"name": cname, "url": url, "line": first_sentence(clean(pbody[:pbody.find("<a")]))})
        cats.append({"tab": tab, "name": name, "courses": courses})
    return cats


def parse_headings(text, country, tail):
    """A hub with no tabs (Costa Rica, 2026-12-16: Elementor text widgets): one `<h4>… Training Courses in <Country></h4>`
    per category, then per course `<p><strong>Name …</strong></p><ul><li>description … <a href=course>…</a></li></ul>`
    between `<hr />` lines. No old tab links exist, so `Tab` is the heading's order (1…n)."""
    end = text.find('id="colophon"')
    text = text[:end] if end > 0 else text
    heads = list(re.finditer(r"<h4[^>]*>(.*?)</h4>", text, re.S))
    cats = []
    for n, h in enumerate(heads, 1):
        stop = heads[n].start() if n < len(heads) else len(text)
        body = text[h.end():stop]
        name = re.sub(rf"\s*(Skills?\s+)?(Corporate\s+)?Training\s+Courses\s+in\s+{re.escape(country)}\s*$", "", clean(h.group(1)), flags=re.I)
        courses, seen = [], set()
        for chunk in re.split(r"<hr\b[^>]*>", body):
            a = re.search(r'<a\b[^>]*href="([^"#]+)"[^>]*>(.*?)</a>', chunk, re.S)
            if not a or "course" not in a.group(1):
                continue
            url = re.sub(r"^https?://[^/]+", "", a.group(1).strip())
            if url in seen:
                continue
            seen.add(url)
            st = re.search(r"<p[^>]*>\s*<strong>(.*?)</strong>\s*</p>", chunk, re.S)
            cname = tidy(tail.sub("", clean(st.group(1) if st else a.group(2)).rstrip(". ")))
            li = re.search(r"<li\b[^>]*>(.*?)</li>", chunk, re.S)
            line = clean(li.group(1)[:li.group(1).find("<a")]) if li else ""
            courses.append({"name": cname, "url": url, "line": first_sentence(line)})
        cats.append({"tab": str(n), "name": name, "courses": courses})
    return cats


def parse(text, country):
    tail = re.compile(rf"\s*(Training\s*C\s*ourse|Course)(\s+in\s+(?:[A-Z][\w ]*,\s*)?{re.escape(country)})?\.?\s*$", re.I)
    if 'class="fusion-tabs' in text and 'elementor-tab-title-' not in text:
        return parse_avada(text, country, tail)
    if 'elementor-tab-title-' not in text and re.search(r"<h4[^>]*>[^<]*Training Courses in", text):
        return parse_headings(text, country, tail)
    titles = dict(re.findall(r'id="elementor-tab-title-(\d+)"[^>]*>(.*?)</div>', text, re.S))
    cats = []
    for tab, body in re.findall(r'id="elementor-tab-content-(\d+)"[^>]*>(.*?)(?=<div[^>]*id="elementor-tab-(?:title|content)-|</section>|\Z)', text, re.S):
        name = re.sub(rf"\s*(Skills?\s+)?Training\s+Courses\s+in\s+{re.escape(country)}\s*$", "", clean(titles.get(tab, "")), flags=re.I)
        courses, seen = [], set()
        for li in re.findall(r"<li\b[^>]*>(.*?)</li>", body, re.S):
            a = re.search(r'<a\b[^>]*href="([^"#]+)"[^>]*>(.*?)</a>', li, re.S)
            if not a or "training-course" not in a.group(1):
                continue
            url = re.sub(r"^https?://[^/]+", "", a.group(1).strip())
            if url in seen:
                continue
            seen.add(url)
            cname = tidy(tail.sub("", clean(a.group(2)).rstrip(". ")))
            courses.append({"name": cname, "url": url, "line": first_sentence(clean(li[:a.start()]))})
        cats.append({"tab": tab, "name": name, "courses": courses})
    return cats


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    country, src = args
    cats = parse(Path(src).read_text(encoding="utf-8"), country)
    urls = [c["url"] for k in cats for c in k["courses"]]
    uniq = len(set(urls))
    for k in cats:
        print(f'{k["tab"]:>6} {len(k["courses"]):3}  {k["name"]}')
    print(f"{len(cats)} categories · {len(urls)} listings · {uniq} unique courses")
    if "--write" not in sys.argv:
        return
    out = ROOT / "countries" / country.replace(" ", "-") / "motherpages-corporate" / "course-catalogue.md"
    if out.exists():
        sys.exit(f"{out.relative_to(ROOT)} exists: edit it by hand (it is the build's only source)")
    lines = [f"# {country} · corporate course catalogue", "",
             f"Every course of the live corporate training courses hub, in its own categories and order (read by "
             f"`products/motherpages-corporate/tools/hub-catalogue.py`). Names without \"Training Course in {country}\"; "
             "the line is the first sentence of the hub's own description. **The build reads this file**: change it here, "
             "never in the builder. `Tab` = the hub's old tab number (`#elementor-tab-title-<tab>` links still open the "
             "category). A course listed in two categories appears in both; the page counts it once.", "",
             f"**{uniq} courses in {len(cats)} categories** ({len(urls)} listings).", ""]
    for i, k in enumerate(cats, 1):
        lines += [f"## {i} · {k['name']} ({len(k['courses'])})", f"Tab {k['tab']}. (one line about the category: written at Stage 1)", "",
                  "| Course | URL | Line |", "|---|---|---|"]
        lines += [f"| {c['name']} | `{c['url']}` | {c['line'].replace('|', '/')} |" for c in k["courses"]]
        lines.append("")
    out.write_text("\n".join(lines), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
