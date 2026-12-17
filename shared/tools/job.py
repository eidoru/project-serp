#!/usr/bin/env python3
"""Where is a page job, and what to read for it: the first call of every job session (every product, every agent).

  python3 -I shared/tools/job.py <product> <Country> [--tweaks | --audit | --stage N] [--json]
  products: lunch-talks (lt) · customized (ct, customized-corporate) · courses (ctc, corporate-training)
            · leadership (ml, motherpages-leadership): the leadership mother page (2026-12-02)
            · corporate (mc, motherpages-corporate): the corporate training courses hub, the corporate mother page
              (2026-12-03; no mock-ups: the domain's leadership mother page is its design)
            · lunch-mother (mlt, motherpages-lunch): the lunch talks hub, the lunch mother page (2026-12-03; no
              mock-ups: the leadership page's structure in a wholly different theme of its own)
            · about (au, about-us): the domain's About Us page (2026-12-08; no form)
            · contact (cu, contact-us): the domain's Contact Us page (2026-12-08)
            · all (all-childpages): the three child pages of one country at once (the /serp-all job, 2026-11-30;
              /all-pages until 2026-12-08, /all-childpages until 2026-12-17)
            · all-mothers (all-motherpages): the three mother pages of one country at once (the /mp-all job,
              2026-12-04; /all-motherpages until 2026-12-17)

It works the stage out from the files (shared/PIPELINE.md → The stages), prints the site facts, the last audit rows, the
next step, and the exact files and line ranges to read, all in one go, so a session needs no searching. Read-only.
Written 2026-11-26 (pipeline audit). Exit 0 always, unless the arguments are wrong (2).
"""
import argparse, importlib.util, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "shared" / "tools"
PIPE = "shared/PIPELINE.md"

PRODUCTS = {
    "lunch-talks": {"dir": "lunch-talks", "title": "Lunch Talks", "guide": "products/lunch-talks/LUNCH-TALK.md",
                    "checklist": "products/lunch-talks/rules/lunch-talk-checklist.md", "cmd": "/serp-lt",
                    "live": "staging post id", "form": "lunch talk form id", "nc": "lunch-talks"},
    "customized": {"dir": "customized-corporate", "title": "Customized Corporate Training",
                   "guide": "products/customized-corporate/CUSTOMIZED-PAGE.md",
                   "checklist": "products/customized-corporate/rules/customized-checklist.md", "cmd": "/serp-cc",
                   "live": "page post id", "form": "customized form id", "nc": "customized"},
    "courses": {"dir": "corporate-training", "title": "Corporate Training Courses",
                "guide": "products/corporate-training/COURSE-PAGE.md",
                "checklist": "products/corporate-training/rules/course-checklist.md", "cmd": "/serp-ct",
                "live": "course staging post id", "form": "course form id", "nc": "courses"},
    "leadership": {"dir": "motherpages-leadership", "title": "Leadership Mother Page",
                   "guide": "products/motherpages-leadership/LEADERSHIP-PAGE.md",
                   "checklist": "products/motherpages-leadership/rules/leadership-checklist.md", "cmd": "/mp-leadership",
                   "live": "live post id", "form": "enquiry form id", "nc": "leadership"},
    "corporate": {"dir": "motherpages-corporate", "title": "Corporate Mother Page",
                  "guide": "products/motherpages-corporate/CORPORATE-PAGE.md",
                  "checklist": "products/motherpages-corporate/rules/corporate-checklist.md", "cmd": "/mp-corporate",
                  "live": "live post id", "form": "enquiry form id", "nc": "corporate", "mockups": False},
    "lunch-mother": {"dir": "motherpages-lunch", "title": "Lunch Mother Page",
                     "guide": "products/motherpages-lunch/LUNCH-MOTHER-PAGE.md",
                     "checklist": "products/motherpages-lunch/rules/lunch-mother-checklist.md", "cmd": "/mp-lunch",
                     "live": "live post id", "form": "enquiry form id", "nc": "lunch-mother", "mockups": True,   # own mock-ups since 2026-12-08 (user)
                     "catalogue": "talk-catalogue.md"},
}
# the domain's About Us and Contact Us pages (user, 2026-12-08): mock-ups, a draft page, pushed on the user's word
PRODUCTS["about"] = {"dir": "about-us", "title": "About Us Page", "guide": "products/about-us/ABOUT-PAGE.md",
                     "checklist": "products/about-us/rules/about-checklist.md", "cmd": "/about-page",
                     "live": "live post id", "form": "enquiry form id", "nc": "about"}
PRODUCTS["contact"] = {"dir": "contact-us", "title": "Contact Us Page", "guide": "products/contact-us/CONTACT-PAGE.md",
                       "checklist": "products/contact-us/rules/contact-checklist.md", "cmd": "/contact-page",
                       "live": "live post id", "form": "contact form id", "nc": "contact"}
MOTHERS = ("leadership", "corporate", "lunch-mother")          # the mother pages: draft + push, Elementor saving
ALL_PAGES = ("lunch-talks", "customized", "courses")          # /serp-all: the three child pages of a country
# the merged jobs: products, title, command, the PIPELINE.md section that says how (all-mothers: user, 2026-12-04)
GROUPS = {"all": (ALL_PAGES, "all three child pages", "/serp-all", "All three child pages at once"),
          "all-mothers": (MOTHERS, "all three mother pages", "/mp-all", "All three mother pages at once")}
ALIASES = {"lt": "lunch-talks", "lunch-talk": "lunch-talks", "serp-lt": "lunch-talks", "ct": "customized", "customized-corporate": "customized",
           "ctc": "courses", "corporate-training": "courses", "course": "courses", "course-page": "courses", "serp-ct": "courses",
           "customized-page": "customized", "serp-cc": "customized", "all-pages": "all", "every": "all", "all-childpages": "all",
           "all-child-pages": "all", "children": "all", "childpages": "all", "serp-all": "all",
           "all-motherpages": "all-mothers", "mp-all": "all-mothers", "all-mother-pages": "all-mothers", "mothers": "all-mothers",
           "all-mother": "all-mothers", "am": "all-mothers",
           "ml": "leadership", "motherpages-leadership": "leadership", "mp-leadership": "leadership", "leadership-page": "leadership",
           "mother": "leadership", "motherpage": "leadership", "motherpages": "leadership",
           "mc": "corporate", "motherpages-corporate": "corporate", "mp-corporate": "corporate", "corporate-mother": "corporate",
           "corporate-hub": "corporate", "hub": "corporate",
           "mlt": "lunch-mother", "motherpages-lunch": "lunch-mother", "mp-lunch": "lunch-mother", "lunch-hub": "lunch-mother",
           "lunch-mother-page": "lunch-mother", "lunchmother": "lunch-mother",
           "au": "about", "about-us": "about", "about-page": "about",
           "cu": "contact", "contact-us": "contact", "contact-page": "contact"}
STAGES = {0: "set up country", 1: "read mock-ups", 2: "build and save", 3: "review and tweaks", 4: "photos (last)"}


def load_nc():
    spec = importlib.util.spec_from_file_location("new_country", TOOLS / "new-country.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ranges(path, wanted):
    """'path lines a-b, c-d' for the headings that start with any of `wanted` (a heading runs to the next one of its
    level or higher). Missing headings are skipped."""
    p = ROOT / path
    if not p.exists():
        return None
    lines = p.read_text(encoding="utf-8").splitlines()
    heads = [(i, len(m.group(1)), m.group(2).strip()) for i, l in enumerate(lines) if (m := re.match(r"^(#{1,4}) (.+)", l))]
    out = []
    for k, (i, lvl, text) in enumerate(heads):
        if any(text.lower().startswith(w.lower()) for w in wanted):
            end = next((j for j, l2, _ in heads[k + 1:] if l2 <= lvl), len(lines))
            out.append((i + 1, end))
    out.sort()
    merged = []
    for a, b in out:                                   # merge touching ranges
        if merged and a <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
        else:
            merged.append((a, b))
    return f"{path} lines " + ", ".join(f"{a}-{b}" for a, b in merged) if merged else None


def part_ranges(domain_path, titles):
    """Line ranges of DOMAIN.md's country part and one product part (H1 sections)."""
    p = ROOT / domain_path
    if not p.exists():
        return None
    lines = p.read_text(encoding="utf-8").splitlines()
    h1 = [(i, l[2:].strip()) for i, l in enumerate(lines) if l.startswith("# ")]
    out = []
    for k, (i, t) in enumerate(h1):
        if t in titles:
            end = h1[k + 1][0] if k + 1 < len(h1) else len(lines)
            out.append(f"{i + 1}-{end}")
    return f"{domain_path} lines " + ", ".join(out) if out else domain_path


def last_round(path):
    """The last '## ' block of review-notes.md (the newest round), as a line range."""
    p = ROOT / path
    if not p.exists():
        return None
    lines = p.read_text(encoding="utf-8").splitlines()
    heads = [i for i, l in enumerate(lines) if l.startswith("## ")]
    if not heads:
        return f"{path} lines 1-{min(len(lines), 60)}"
    # the highest "## Round N" wins (some files put the newest round first, 2026-11-27); else the last block
    num = {i: int(m.group(1)) for i in heads if (m := re.match(r"## Round (\d+)", lines[i]))}
    h = max(num, key=num.get) if num else heads[-1]
    end = next((j for j in num if j > h), len(lines))   # up to the next round, so later notes blocks come too
    return f"{path} lines {h + 1}-{end} (the last round)"


def audit_rows(path, n=3):
    """The last n rows of audit-log.md, the newest saved sha in it (the page HTML's sha256[:16]) and the row count."""
    p = ROOT / path
    if not p.exists():
        return [], None, 0
    rows = [l for l in p.read_text(encoding="utf-8").splitlines() if re.match(r"^\|\s*\d+\s*\|", l)]
    sha = None
    for l in reversed(rows):
        after = l.rsplit("→", 1)[1] if "→" in l else ""    # "Saved <old> → **<new>**": the new sha (2026-11-27)
        m = (re.findall(r"\b([0-9a-f]{16})\b", after) or re.findall(r"sha\W{0,4}([0-9a-f]{16})", l)
             or re.findall(r"\b([0-9a-f]{16})\b", l))
        if m:
            sha = m[0]                                 # the page sha comes first; a "raw …" sha (shortcodes) follows
            break
    return [r if len(r) <= 260 else r[:257] + "…" for r in rows[-n:]], sha, len(rows)


def closest_builder(product_dir_name, country_folder):
    found = [p for p in (ROOT / "countries").glob(f"*/{product_dir_name}/build-page.py") if p.parent.parent != country_folder]
    found.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return str(found[0].relative_to(ROOT)) if found else None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("product"); ap.add_argument("country", nargs="+")
    ap.add_argument("--tweaks", action="store_true"); ap.add_argument("--audit", action="store_true")
    ap.add_argument("--stage", type=int, choices=range(5)); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    key = ALIASES.get(a.product.lower(), a.product.lower())
    if key in GROUPS:
        return all_products(a, key)
    if key not in PRODUCTS:
        print(f"unknown product {a.product!r}: lunch-talks, customized, courses, leadership, corporate, lunch-mother, "
              "about, contact, all or all-mothers"); sys.exit(2)
    one(key, a)


def all_products(a, group="all"):
    """`all`: the three child pages of one country in one go (the /serp-all job, 2026-11-30); `all-mothers`: the three
    mother pages (the /mp-all job, 2026-12-04). One merged read list (the shared PIPELINE.md part once), then
    per product its stage, facts, last audit row and its own files."""
    keys, label, cmd, section = GROUPS[group]
    a.all_pages = section
    out = [one(k, a, show=False) for k in keys]
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1)); return
    print(f"{out[0]['country']} · {label}" + (" · tweak session" if a.tweaks else "")
          + (" · audit (read-only)" if a.audit else ""))
    reads, seen = [], set()
    for r in out:
        if r["stage"] < 3 and not a.audit:              # still being built: its own job, not this round
            continue
        for x in r["read"]:
            if x not in seen:
                seen.add(x); reads.append(x)
    for r in out:
        f = r["facts"]
        print(f"- {r['product']}: Stage {r['stage']} · {r['state']} · "
              + " · ".join(f"{k} {v}" for k, v in f.items() if v and k != "site"))
        if r["issues"]:
            print("    open setup items: " + "; ".join(r["issues"][:4]))
        if r["audit"]:
            print("    last audit row: " + r["audit"][-1])
    site = next((r["facts"].get("site") for r in out if r["facts"].get("site")), None)
    if site:
        print(f"Site: {site} (one site, one browser tab for all three pages)")
    print("Read now, in ONE batch of parallel reads:\n  " + "\n  ".join(reads))
    notes = []
    for r in out:
        for w in r["warnings"]:
            if w not in notes:
                notes.append(w)
    print("Notes:\n  " + "\n  ".join(notes))
    if group == "all-mothers":
        print("Mother pages: the corporate and lunch pages take the leadership builder's parts at build time "
              "(shared/tools/kti_mother.py; lunch recoloured to its own theme): a shared part changes in the leadership "
              "builder once, each page still gets its own kti.edit (ml- / mc- / mlt-).")
    print("A product that is not at Stage 3 (or done) is left out of the round: say so, and give its own job command.")
    print(f"End of the session: commit; per page the website state and the sha; the next command ({cmd} {out[0]['country']} …).")


def one(key, a, show=True):
    P = PRODUCTS[key]
    nc = load_nc()
    cname = " ".join(a.country)
    folder = nc.resolve(cname)
    country = folder.name.replace("-", " ")
    C = folder.relative_to(ROOT)
    Pd = C / P["dir"]
    res = {"country": country, "product": P["title"], "folder": str(Pd), "stage": None, "state": "", "facts": {},
           "next": "", "read": [], "audit": [], "warnings": [], "issues": []}
    dom = folder / "DOMAIN.md"
    reads = []
    # One session at a time on a new country (user, 2026-12-08: a leadership and a corporate mother page started together
    # on one new country; India 2026-11-25: three sessions at once overwrote one map config and hit Nominatim's limit)
    solo = (f'NEW COUNTRY: say in your first line: "New country: start no other {country} session until I say Stage 0 '
            f'is done." When `new-country.py check "{country}"` shows no country-part issue, say: "{country} is set up: '
            f'other {country} sessions can start now." (shared/NEW-COUNTRY.md → One session first)')
    if not dom.exists():
        res.update(stage=0, state="new country",
                   next=f'python3 -I shared/tools/new-country.py new "{country}" (then add-product {P["nc"]})')
        res["warnings"].append(solo)
    else:
        parts = nc.split_parts(dom.read_text(encoding="utf-8"))
        rows = {nc.norm(f): v for _, f, v in nc.rows(parts.get(P["nc"], ""))}
        crow = {nc.norm(f): v for _, f, v in nc.rows(parts.get("country", ""))}
        site = re.search(r"https://[^\s)`|]+", crow.get("site url", "")) if crow else None
        # the bolded ID first, else the first number of 2+ digits that is not part of a date (2026-12-03: the Nigeria
        # lunch hub is post **60**, and "\d{3,}" took the year of "published 2024-04-12")
        pid = lambda v: (re.search(r"\*\*(\d+)\*\*", v or "") or re.search(r"(?<![\d-])(\d{2,})(?![\d-])", v or "")
                         or [None, None])[1]
        drow = rows.get("draft post id", "")
        draft = None if re.search(r"\btrash|\bdeleted\b|\bnone\b|^\s*n/?a\b", drow.lower()) else pid(drow)
        live = pid(rows.get(P["live"], ""))
        res["facts"] = {"site": site.group(0).rstrip("/") if site else None,
                        # the page the work goes on (user, 2026-12-02: every product's new country works on a DRAFT
                        # page, pushed to the live page on the user's word): the draft while one exists, else the live page
                        "page id": (draft or live) if rows else None,
                        "draft id": draft if rows and draft and draft != live else None,
                        "live id": live if rows and draft and draft != live else None,
                        "form id": None if not rows or re.match(r"\W*none\b", rows.get(P["form"], ""), re.I)   # "none": the page has no form (2026-12-04)
                                   else (re.search(r"\d{3,}", rows.get(P["form"], "")) or [None])[0],
                        "template": (re.search(r"`?([\w-]+\.php)`?", crow.get("full-width template name", "")) or [None, None])[1],
                        "status": rows.get("status", "")[:160] if rows else ""}
        if P["nc"] not in parts:
            res.update(stage=0, state="product not set up here",
                       next=f'python3 -I shared/tools/new-country.py add-product {P["nc"]} "{country}"')
        else:
            chk = nc.check_result(folder)
            mine = [i for i in chk["issues"] if i["part"] in ("country", P["nc"])]
            res["issues"] = [f"[{i['step']}] {i['part']}: {i['msg']}" for i in mine]
            status = rows.get("status", "").lower()
            sm = ROOT / Pd / "section-map.md"
            rn = ROOT / Pd / "review-notes.md"
            approved = sm.exists() and re.search(r"^Approved:", sm.read_text(encoding="utf-8"), re.M)
            signed = rn.exists() and re.search(r"^Signed off:", rn.read_text(encoding="utf-8"), re.M)
            built = rn.exists() or re.search(r"\b(built|live|draft|preview)\b", status)
            # older pages: "Live, checked <date>" or plain "Live …" (not "… preview only") also mean done
            done = (re.match(r"\W*done\b", status) or "live, checked" in status   # "**done …" too
                    or (re.match(r"\W*live\b", status) and "preview" not in status))
            f = res["facts"]
            push = (f' · on "push to live" only: kti.push({f['draft id']}, {f['live id']}, {{expectSha, expectLive}})'
                    f" (shared/PIPELINE.md → Draft page and push)") if f.get("draft id") and f.get("live id") else ""
            if any(i["part"] == "country" for i in mine) and not getattr(a, "audit", False):
                res["warnings"].append(
                    f"{country}'s country part of Stage 0 is still open: another session may be setting it up right now. "
                    f"Unless the user's command says this session carries the setup on, ask in one line whether another "
                    f"{country} session is still running; if it is, stop and tell the user to come back when it says "
                    f"Stage 0 is done (shared/NEW-COUNTRY.md → One session first). Then: " + solo)
            if key == "corporate" and not getattr(a, "audit", False):
                lead = {nc.norm(f): v for _, f, v in nc.rows(parts.get("leadership", ""))}
                if lead and not re.search(r"\b(built|live|draft|done|signed)\b", lead.get("status", "").lower()):
                    res["warnings"].append(
                        f"{country}'s leadership mother page is still at intake: this page copies its enquiry form and "
                        "its look. Unless the user says go on, tell them in one line to finish the leadership session "
                        "first (at least its Stage 0 and build), and stop.")
            if mine:
                res.update(stage=0, state="setup open", next=f"finish Stage 0: {res['issues'][0]}")
            elif done:
                res.update(stage=3, state="done (tweaks only)", next="a tweak list, one per session")
            elif signed:
                res.update(stage=4, state="layout signed off",
                           next="images uploaded? → final photos; else measure the slots and write image-prompts.md" + push)
            elif built:
                res.update(stage=3, state="built, in review", next="a tweak list (one per session) or the sign-off" + push)
            elif P.get("mockups", True) and not any((ROOT / Pd / "templates").glob("template-*.png")):
                res.update(stage=1, state="waiting for mock-ups",
                           next=f"ask the user to put the mock-ups in {Pd}/templates/ (or pass --templates to add-product)")
            elif not approved:
                res.update(stage=1, state=("read mock-ups" if P.get("mockups", True) else "intake (no mock-ups)")
                           if not sm.exists() else "section map written, not approved",
                           next=("write section-map.md" if P.get("mockups", True) else
                                 f"back up the live page, check {P.get('catalogue', 'course-catalogue.md')} against it, write section-map.md")
                           if not sm.exists() else
                           "the command approves it? record `Approved: <date> (user: …)` and go to Stage 2; else stop for it")
            else:
                res.update(stage=2, state="section map approved", next="build, check, save, page options + SEO, report")
    if a.stage is not None and a.stage != res["stage"]:
        res["warnings"].append(f"--stage {a.stage} given; the files say Stage {res['stage']}: follow the user, say so")
        res["stage"] = a.stage
        res["next"] = {0: "Stage 0 (shared/NEW-COUNTRY.md)", 1: "write or finish section-map.md (with its SEO block)",
                       2: "build, check, save, page options + SEO, report", 3: "one numbered tweak list = one round",
                       4: "measure the slots and write image-prompts.md, or put the uploaded images in"}[a.stage]
    if a.tweaks:
        res.update(stage=3, state=(res["state"] + " · tweak session").strip(" ·"),
                   next="name and file this session (CLAUDE.md); one numbered list = one round")
    if a.audit:
        res.update(state="audit (read-only)", next="nothing is saved: kti.page + kti.report + the files, then an Audit check section")
    st = res["stage"]
    G = P["guide"]
    # what to read: one parallel batch
    pipe_secs = ["The stages", "Sessions and questions", "Every session starts the same"]
    if st >= 1 or a.audit:
        pipe_secs += ["Saving to the website"]
    if st in (0, 2, 4):
        pipe_secs += ["The bridge"]
    pipe_secs += {0: ["Stage 0"], 1: ["Stage 1", "Token rules"], 2: ["Stage 2", "The audit log", "Token rules"],
                  3: ["Stage 3", "The audit log", "Token rules"], 4: ["Stage 4", "The audit log", "Token rules"]}[st]
    if a.audit:
        pipe_secs += ["Audit"]
    if getattr(a, "all_pages", False):
        pipe_secs += [a.all_pages]
        if a.all_pages == GROUPS["all-mothers"][3]:
            pipe_secs += ["Draft page and push"]          # a mother tweak list may end with "push to live"
    reads.append(ranges(PIPE, pipe_secs))
    guide_secs = ["About"] + (["Defaults", "What differs", "Where the words live"] if st <= 2 else []) + [f"Stage {st}"]
    if st in (0, 1):
        guide_secs.append("Stage notes")
    r = ranges(G, guide_secs)
    reads.append(r if st not in (0, 1) else G)
    domp = str(C / "DOMAIN.md")
    elementor = dom.exists() and "elementor" in {nc.norm(f): v for _, f, v in nc.rows(nc.split_parts(
        dom.read_text(encoding="utf-8")).get("country", ""))}.get("page builder", "").lower()
    # saving and the push are the leadership mother page's (Elementor; About / Contact on an Elementor site, 2026-12-08)
    if (key in ("corporate", "lunch-mother") or (key in ("about", "contact") and elementor)) and st >= 2:
        reads.append(ranges(PRODUCTS["leadership"]["guide"], ["Saving on an Elementor", "Push to live"] if st >= 3
                            else ["Saving on an Elementor"]))
    if st == 0:
        reads += ["shared/NEW-COUNTRY.md", "shared/rules/forms.md", ranges("shared/rules/wordpress-rules.md", ["The sites"])]
        if (folder / "DOMAIN.md").exists():
            reads.append(domp)
    elif st == 1:
        reads += [P["checklist"], "shared/rules/content-rules.md", "shared/rules/fidelity.md",
                  ranges("shared/rules/layout-rules.md", ["Fidelity", "Structure", "Image slots", "Icons"]),
                  part_ranges(domp, ["Country part", P["title"]])]
        if key == "courses":
            reads.append("products/corporate-training/fixed-content.json")
        cat = P.get("catalogue", "course-catalogue.md")
        if key in MOTHERS and (ROOT / Pd / cat).exists():
            reads.append(str(Pd / cat))
        tpl = any((ROOT / Pd / "templates").glob("template-*.png"))
        if key == "lunch-mother" and not tpl:       # pages before 2026-12-08: the leadership page's structure, own theme
            lp = C / "motherpages-leadership"
            reads.append(str(lp / "section-map.md") if (ROOT / lp / "section-map.md").exists()
                         else "products/motherpages-leadership/rules/leadership-checklist.md")
            if (ROOT / Pd / "DESIGN.md").exists():
                reads.append(str(Pd / "DESIGN.md"))
            res["warnings"].append("the Afghanistan lunch reference (products/motherpages-lunch/reference/, 186 KB) is "
                                   "for the parts and the theme method: grep the block you need, never read it whole")
        elif key == "corporate":                    # no mock-ups: the domain's leadership page is the design
            lp = C / "motherpages-leadership"
            refs = sorted((ROOT / lp).glob("reference-*.html")) if (ROOT / lp).is_dir() else []
            if (ROOT / lp / "DESIGN.md").exists():
                reads.append(str(lp / "DESIGN.md"))
            elif refs:                              # 2026-12-04 (Seychelles): a leadership page built outside the project
                reads.append(f"{lp / refs[0].name} (the live leadership page as served: ITS look is the design, not the "
                             "starter's; grep the parts you need, never read it whole)")
            else:
                reads.append("products/motherpages-leadership/tools/starter-build.py (no leadership page on this domain yet: its look, Nigeria's)")
        else:
            idx = Pd / "templates" / "sections" / "index.md"
            reads.append(str(idx) if (ROOT / idx).exists() else f"(run first: python3 -I shared/tools/slice-mockups.py {Pd})")
            if key == "lunch-mother":               # user, 2026-12-08: mock-ups of its own, no leadership structure
                res["warnings"].append("lunch mock-ups of its own (user, 2026-12-08): they give the structure AND the look; "
                                       "no kti_mother, no leadership section map; the talks still come from the catalogue")
        if (ROOT / Pd / "section-map.md").exists():
            reads.append(str(Pd / "section-map.md"))
    elif st == 2:
        builder = Pd / "build-page.py"
        reads += [str(Pd / "section-map.md"), str(Pd / "DESIGN.md"), "shared/rules/design-rules.md",
                  ranges("shared/rules/layout-rules.md", ["Structure", "Image slots", "Icons", "Interactive", "Responsive"]),
                  ranges("shared/rules/footer.md", ["Placement", "Bottom row"]),
                  ranges("shared/rules/forms.md", ["Our forms win", "Around the form"]),
                  ranges("shared/rules/wordpress-rules.md", ["How the HTML", "The page on the site"]),
                  part_ranges(domp, ["Country part", P["title"]])]
        tpl = any((ROOT / Pd / "templates").glob("template-*.png"))
        if (ROOT / builder).exists():
            res["warnings"].append(f"{builder} exists: read only the parts you change (grep its section markers), never all of it")
        elif key == "lunch-mother" and tpl and not (ROOT / "products" / P["dir"] / "tools" / "starter-mockups.py").exists():
            reads.append("shared/tools/kti_starter.py")
            res["warnings"].append(f"first lunch page from its own mock-ups (user, 2026-12-08): write {builder} from the "
                                   "slices on shared/tools/kti_starter.py (no kti_mother); take only the Elementor saving "
                                   "and the directory script from products/motherpages-lunch/tools/starter-build.py (grep "
                                   "them), never its look; after the sign-off it becomes tools/starter-mockups.py")
        elif key == "lunch-mother" and tpl:
            reads.append(f"products/{P['dir']}/tools/starter-mockups.py")
        elif (ROOT / "products" / P["dir"] / "tools" / "starter-build.py").exists():
            reads.append(f"products/{P['dir']}/tools/starter-build.py")
            ref = closest_builder(P["dir"], folder)
            if ref:
                res["warnings"].append(f"closest finished builder (techniques only, read the parts you need): {ref}")
        else:                                       # the first domain of a product: no starter yet
            reads.append("products/motherpages-corporate/tools/starter-build.py")
            res["warnings"].append(f"no {P['dir']} starter yet (this is its first domain): write {builder} on the "
                                   "corporate starter's skeleton (kti_mother, the catalogue, the Elementor parts) as the "
                                   "job guide's Stage 2 says; after the sign-off it becomes the product's starter")
        if key == "about":                          # 2026-12-08
            res["warnings"].append("no form on this page: check the build with check-page.py --no-form; its buttons go "
                                   "to the Contact page (DOMAIN.md → URLs → Contact · About)")
        if key == "corporate":
            lp = C / "motherpages-leadership"
            refs = sorted((ROOT / lp).glob("reference-*.html")) if (ROOT / lp).is_dir() else []
            if refs and not (ROOT / lp / "build-page.py").exists():     # user, 2026-12-04 (Seychelles redo)
                res["warnings"].append(f"this domain's leadership page was built outside the project: the look is that "
                                       f"page itself, read at build time from {lp / refs[0].name} (its stylesheets, "
                                       "sprite and markup; DESIGN.md → Where the look comes from), never the starter's "
                                       "look recoloured (kti_mother)")
            else:
                res["warnings"].append("the look comes from the domain's leadership builder (else its starter) through "
                                       "shared/tools/kti_mother.py: never copy its CSS by hand")
        if key == "lunch-mother" and not tpl:
            res["warnings"].append("the structure comes from the leadership builder through shared/tools/kti_mother.py "
                                   "with recolour=<the lunch theme> (DESIGN.md → Build values); the lunch card layouts "
                                   "are this builder's own layer: never copy the leadership CSS by hand")
    elif st == 3:
        reads += [str(Pd / "DESIGN.md"), last_round(str(Pd / "review-notes.md"))]
        res["warnings"].append("design-rules.md / the checklist only if a tweak touches a rule")
    elif st == 4:
        prompts = ROOT / Pd / "image-prompts.md"
        smp = ROOT / Pd / "section-map.md"
        if smp.exists():                                  # only the photo-slot block (above the first section)
            sl = smp.read_text(encoding="utf-8").splitlines()
            first = next((i for i, l in enumerate(sl) if re.match(r"^## (1\b|.*Hero)", l)), len(sl))
            reads.append(f"{Pd}/section-map.md lines 1-{first}")
        reads.append(ranges(domp, ["Country content"]) or domp)
        if not prompts.exists():                          # writing the prompts: the rules and the photo notes
            reads.append("shared/rules/image-prompt-rules.md")
            if key != "lunch-talks":
                reads.append(ranges(P["checklist"] if key in ("courses", "about", "contact") + MOTHERS else "products/customized-corporate/rules/customized-checklist.md",
                                    ["Images", "Photos"]))
            if key == "courses":
                reads.append(ranges("products/customized-corporate/rules/customized-checklist.md", ["Photos"]))
        else:
            res["warnings"].append("image-prompts.md exists: images uploaded → check-photos.py --map + kti.finalPhotos (no need to read the prompts)")
    res["read"] = [x for x in reads if x]
    res["audit"], sha, n = audit_rows(str(Pd / "audit-log.md"))
    if sha:
        res["facts"]["last saved sha"] = sha
    # warnings
    for stray in ("generated_images", "outputs"):
        if (ROOT / stray).exists():
            res["warnings"].append(f"a stray image folder {stray}/ is in the project: move its files into the right "
                                   f"images/ folder or the trash (AGENTS.md rule 11)")
    if (ROOT / Pd / "page-copy.html").exists():
        res["warnings"].append("page-copy.html is history (before 2026-11-26): the website is the copy now; never paste it back")
    res["warnings"].append("first browser step: eval(localStorage.ktiTools); kti.version  (≠ "
                           + (re.search(r"kti\.version = '([^']+)'", (TOOLS / "kti-browser.js").read_text(encoding="utf-8")) or [0, "?"])[1]
                           + " → install it with the bridge)")
    if not show:
        return res
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1)); return res
    f = res["facts"]
    print(f"{country} · {P['title']} — Stage {st} ({STAGES[st]}) · {res['state']}")
    if f:
        print("Facts: " + " · ".join(f"{k} {v}" for k, v in f.items() if v))
    print("Next: " + res["next"])
    if res["issues"]:
        print("Open setup items:\n  " + "\n  ".join(res["issues"][:12]))
    print("Read now, in ONE batch of parallel reads:\n  " + "\n  ".join(res["read"]))
    if res["audit"]:
        print("Last audit rows:\n  " + "\n  ".join(res["audit"]))
    print("Notes:\n  " + "\n  ".join(res["warnings"]))
    print(f"End of the session: commit; tell the user the website state, the sha, and the next command ({P['cmd']} {country} …).")
    return res


if __name__ == "__main__":
    main()
