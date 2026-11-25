#!/usr/bin/env python3
"""SEO checker (every product). SEO is written in the section map at Stage 1 and set at the first save (user, 2026-11-26).

  python3 -I shared/tools/check-seo.py countries/<Country>/<product>/section-map.md --early [--json]
  python3 -I shared/tools/check-seo.py <built page.html> --title "<SEO title>" --keyphrase "…" --meta "…" [--featured <ID>]

--early reads the section map's `## SEO` block (lines `- H1: …`, `- SEO title: …`, `- Keyphrase: …`,
`- Meta description: …`; a course page may keep keyphrase and meta in the *Course facts* `seo` block instead).
Errors (exit 1): SEO title ≠ the H1 · a keyphrase word missing from the title, the H1 or the meta description (Yoast
checks words, not the exact phrase) · meta description not 120–140 characters · with a page: --featured ≠ the hero photo
(IMG-01's data-media) or the hero still a stand-in. A title wider than about 600 px is a warning: the full H1 stays
(user, New Zealand 2026-11-24). Written 2026-11-21; --early 2026-11-26 (shared/PIPELINE.md → Stage 1).
"""
import argparse, html as H, json, os, re, sys

# rough Google title widths in px (Arial 20px): enough to warn before Yoast does
NARROW, WIDE = set("ijlt.,:;'!|()[] f"), set("mwMW@%")
STOP = {"in", "the", "a", "an", "of", "to", "for", "and", "on", "at"}   # Yoast ignores these words


def width(s):
    w = 0.0
    for ch in s:
        w += 5.5 if ch in NARROW else 15 if ch in WIDE else 12.5 if ch.isupper() else 10
    return round(w)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("page"); ap.add_argument("--title"); ap.add_argument("--early", action="store_true")
    ap.add_argument("--keyphrase"); ap.add_argument("--meta"); ap.add_argument("--featured", type=int)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    page = open(a.page, encoding="utf-8").read()
    pdir = os.path.dirname(os.path.abspath(a.page))
    early_h1 = None
    if a.early:                                        # the section map's SEO block
        blk = re.search(r"^## SEO\b.*?(?=^## |\Z)", page, re.S | re.M)
        if not blk:
            sys.exit("section-map.md has no '## SEO' block (shared/PIPELINE.md → Stage 1)")
        get = lambda k: (re.search(rf"^- \**{k}\**:\s*(.+?)\s*$", blk.group(0), re.M | re.I) or [None, None])[1]
        unq = lambda v: v.strip().strip("`\"“”") if v else v
        early_h1, a.title = unq(get("H1")), a.title or unq(get("SEO title"))
        a.keyphrase, a.meta = a.keyphrase or unq(get("Keyphrase")), a.meta or unq(get("Meta description"))
    if not a.title and early_h1:
        a.title = early_h1
    if not a.title:
        sys.exit("give --title (or --early with a section map that has an SEO block)")
    if (a.keyphrase is None or a.meta is None) and os.path.exists(os.path.join(pdir, "section-map.md")):
        m = re.search(r"^## Course facts.*?^```json\n(.*?)^```", open(os.path.join(pdir, "section-map.md"),
                      encoding="utf-8").read(), re.S | re.M)
        if m:
            seo = json.loads(m.group(1)).get("seo", {})
            a.keyphrase = a.keyphrase or seo.get("keyphrase")
            a.meta = a.meta or seo.get("meta")
    if not a.keyphrase or not a.meta:
        sys.exit("give --keyphrase and --meta (or put them in the Course facts `seo` block)")
    errors, warnings, info = [], [], {}
    if a.early:
        h1 = early_h1 or ""
    else:
        h1m = re.search(r"<h1\b[^>]*>(.*?)</h1>", page, re.S)
        h1 = H.unescape(re.sub(r"<[^>]+>", "", h1m.group(1))).strip() if h1m else ""
    info["h1"] = h1
    if a.title.strip() != h1:
        errors.append(f"SEO title ≠ H1: {a.title!r} vs {h1!r}")
    info["title px (est.)"] = width(a.title)
    if width(a.title) > 600:
        warnings.append(f"title is about {width(a.title)} px wide (Yoast's limit 600): the full H1 stays (user, 2026-11-24)")
    kp = a.keyphrase.lower()
    words = [w for w in re.findall(r"[\w']+", kp) if w not in STOP]
    notes = []
    for where, text in (("title", a.title), ("H1", h1), ("meta description", a.meta)):
        have = set(re.findall(r"[\w']+", text.lower()))
        missing = [w for w in words if w not in have]
        if missing:
            errors.append(f"keyphrase words {missing} are not in the {where}")
        elif kp not in text.lower():
            notes.append(where)
    if notes:
        info["keyphrase as words only (not the exact phrase) in"] = ", ".join(notes)
    info["meta chars"] = len(a.meta)
    if not 120 <= len(a.meta) <= 140:
        errors.append(f"meta description is {len(a.meta)} characters (need 120–140)")
    fig = None if a.early else re.search(r'data-img="IMG-01".*?<img\b([^>]*)>', page, re.S)
    hero = re.search(r'data-media="(\d+)"', fig.group(1)).group(1) if fig and 'data-media="' in fig.group(1) else None
    if not a.early:
        info["hero media id"] = hero
    if fig and "data-standin" in fig.group(0):
        errors.append("the hero (IMG-01) is still a stand-in photo")
    if a.featured is not None and not a.early and str(a.featured) != hero:
        errors.append(f"featured image {a.featured} ≠ the hero photo {hero} (social image and featured image = hero)")
    res = {"ok": not errors, "exit": 1 if errors else 0, "errors": errors, "warnings": warnings, "info": info}
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        for e in errors:
            print("  ✗ " + e)
        for w in warnings:
            print("  ! " + w)
        print(("OK: " if not errors else f"{len(errors)} error(s): ") + ", ".join(f"{k} {v}" for k, v in info.items()))
    sys.exit(res["exit"])


if __name__ == "__main__":
    main()
