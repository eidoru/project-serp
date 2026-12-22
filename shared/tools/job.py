#!/usr/bin/env python3
"""Where is a page job, and what to read for it: the first call of every job session.

  python3 -I shared/tools/job.py <product> <Country> [--tweaks | --audit | --stage N] [--json]
  <product> = a folder of products/, or a group of products/groups.json (its sibling pages of one country at once)

It works the stage out from the files (shared/pipeline.md → The stages), prints the site facts, the last audit rows, the
next step, and the exact files and line ranges to read, all in one go, so a session needs no searching. Read-only.
What a product needs beyond the common rules is in its product.json (kti_products.py), never here.
Exit 0, unless the arguments are wrong (2) or a heading this file names is missing from an engine file (3).
"""
import argparse, importlib.util, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "shared" / "tools"
PIPE = "shared/pipeline.md"

sys.path.insert(0, str(TOOLS))
from kti_products import GROUPS, PRODUCTS

CORE = "shared/rules/core/"
STAGES = {0: "set up country", 1: "read mock-ups", 2: "build and save", 3: "review and tweaks", 4: "photos (last)"}


def load_nc():
    spec = importlib.util.spec_from_file_location("new_country", TOOLS / "new-country.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ranges(path, wanted):
    """'path lines a-b, c-d' for the headings that start with any of `wanted` (a heading runs to the next one of its
    level or higher). A heading missing from an engine file is an error; a country's files may lack one."""
    p = ROOT / path
    if not p.exists():
        return None
    lines = p.read_text(encoding="utf-8").splitlines()
    heads = [(i, len(m.group(1)), m.group(2).strip()) for i, l in enumerate(lines) if (m := re.match(r"^(#{1,4}) (.+)", l))]
    if not str(path).startswith("countries/"):
        lost = [w for w in wanted if not any(text.lower().startswith(w.lower()) for _, _, text in heads)]
        if lost:
            print(f"{path} has no heading {', '.join(map(repr, lost))}: fix the file or shared/tools/job.py", file=sys.stderr)
            sys.exit(3)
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
    # the highest "## Round N" wins; else the last block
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
        after = l.rsplit("→", 1)[1] if "→" in l else ""    # "Saved <old> → **<new>**": the new sha
        m = (re.findall(r"\b([0-9a-f]{16})\b", after) or re.findall(r"sha\W{0,4}([0-9a-f]{16})", l)
             or re.findall(r"\b([0-9a-f]{16})\b", l))
        if m:
            sha = m[0]                                 # the page sha comes first; a "raw …" sha (shortcodes) follows
            break
    return [r if len(r) <= 260 else r[:257] + "…" for r in rows[-n:]], sha, len(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("product"); ap.add_argument("country", nargs="+")
    ap.add_argument("--tweaks", action="store_true"); ap.add_argument("--audit", action="store_true")
    ap.add_argument("--stage", type=int, choices=range(5)); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    key = a.product.lower()
    if key in GROUPS:
        return all_products(a, key)
    if key not in PRODUCTS:
        print(f"unknown product {a.product!r}: " + ", ".join([*PRODUCTS, *GROUPS])); sys.exit(2)
    one(key, a)


def session_name(prefix, part, logs):
    """The session's title: 'Tweaks <n>' counts on from the audit logs."""
    if part == "Tweaks":
        n = [int(x) for p in logs if p.exists() for x in re.findall(r"\bTweaks (\d+)", p.read_text(encoding="utf-8"))]
        part = f"Tweaks {max(n, default=0) + 1} (or the sidebar's highest + 1, if that is higher)"
    return f"{prefix} · {part}"


def all_products(a, group):
    """The sibling pages of one country in one go: one merged read list, then per page its stage, facts and last row."""
    g = GROUPS[group]
    a.group = True
    out = [one(k, a, show=False) for k in g["keys"]]
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1)); return
    print(f"{out[0]['country']} · {g['label']}" + (" · tweak session" if a.tweaks else "")
          + (" · audit (read-only)" if a.audit else ""))
    print("Session: " + session_name(g["session"], "Audit" if a.audit else "Tweaks" if a.tweaks else "Status",
                                     [ROOT / r["folder"] / "audit-log.md" for r in out]))
    reads = []
    for r in out:
        if r["stage"] < 3 and not a.audit:              # still being built: its own job, not this round
            continue
        reads += [x for x in r["read"] if x not in reads]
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
        print(f"Site: {site} (one site, one browser tab for all pages)")
    print("Read now, in ONE batch of parallel reads:\n  " + "\n  ".join(reads))
    notes = []
    for r in out:
        notes += [w for w in r["warnings"] if w not in notes]
    print("Notes:\n  " + "\n  ".join(notes))
    print("A page that is not at Stage 3 (or done) is left out of the round: say so, and give its own job command.")
    print(f"End of the session: commit; per page the website state and the sha; the next command ({g['cmd']} {out[0]['country']} …).")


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
    reads, form_row = [], ""
    # one session at a time on a new country: two overwrite each other's files
    solo = (f'NEW COUNTRY: say in your first line: "New country: start no other {country} session until I say Stage 0 '
            f'is done." When `new-country.py check "{country}"` shows no country-part issue, say: "{country} is set up: '
            f'other {country} sessions can start now." (shared/new-country.md → One session first)')
    if not dom.exists():
        res.update(stage=0, state="new country",
                   next=f'python3 -I shared/tools/new-country.py new "{country}" (then add-product {P["nc"]})')
        res["warnings"].append(solo)
    else:
        parts = nc.split_parts(dom.read_text(encoding="utf-8"))
        rows = {nc.norm(f): v for _, f, v in nc.rows(parts.get(P["nc"], ""))}
        crow = {nc.norm(f): v for _, f, v in nc.rows(parts.get("country", ""))}
        form_row = rows.get(P["form"], "")
        site = re.search(r"https://[^\s)`|]+", crow.get("site url", "")) if crow else None
        # the bolded ID first, else the first number of 2+ digits that is not part of a date
        pid = lambda v: (re.search(r"\*\*(\d+)\*\*", v or "") or re.search(r"(?<![\d-])(\d{2,})(?![\d-])", v or "")
                         or [None, None])[1]
        drow = rows.get("draft post id", "")
        draft = None if re.search(r"\btrash|\bdeleted\b|\bnone\b|^\s*n/?a\b", drow.lower()) else pid(drow)
        live = pid(rows.get(P["live"], ""))
        res["facts"] = {"site": site.group(0).rstrip("/") if site else None,
                        # the page the work goes on: the draft while one exists, else the live page
                        "page id": (draft or live) if rows else None,
                        "draft id": draft if rows and draft and draft != live else None,
                        "live id": live if rows and draft and draft != live else None,
                        "form id": None if not rows or re.match(r"\W*none\b", form_row, re.I)   # "none": the page has no form
                                   else (re.search(r"\d{3,}", form_row) or [None])[0],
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
                    f" (shared/pipeline.md → Draft page and push)") if f.get("draft id") and f.get("live id") else ""
            if any(i["part"] == "country" for i in mine) and not a.audit:
                res["warnings"].append(
                    f"{country}'s country part of Stage 0 is still open: another session may be setting it up right now. "
                    f"Unless the user's command says this session carries the setup on, ask in one line whether another "
                    f"{country} session is still running; if it is, stop and tell the user to come back when it says "
                    f"Stage 0 is done (shared/new-country.md → One session first). Then: " + solo)
            look = P.get("look_from")
            if look and not P.get("mockups", True) and not a.audit:
                lead = {nc.norm(f): v for _, f, v in nc.rows(parts.get(look, ""))}
                if lead and not re.search(r"\b(built|live|draft|done|signed)\b", lead.get("status", "").lower()):
                    res["warnings"].append(
                        f"{country}'s {PRODUCTS[look]['title']} is still at intake: this page copies its look. Unless the "
                        "user says go on, tell them in one line to finish that session first (at least its Stage 0 and "
                        "build), and stop.")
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
        res["next"] = {0: "Stage 0 (shared/new-country.md)", 1: "write or finish section-map.md (with its SEO block)",
                       2: "build, check, save, page options + SEO, report", 3: "one numbered tweak list = one round",
                       4: "measure the slots and write image-prompts.md, or put the uploaded images in"}[a.stage]
    if a.tweaks:
        res.update(stage=3, state=(res["state"] + " · tweak session").strip(" ·"),
                   next="one numbered list = one round")
    if a.audit:
        res.update(state="audit (read-only)", next="nothing is saved: kti.page + kti.report + the files, then an Audit check section")
    st = res["stage"]
    # what to read, one parallel batch: the procedure, this product, its group, how this site saves, then core
    secs = ["The stages", "Sessions and questions", "Every session starts the same", "Commits"]
    if st >= 1 or a.audit:
        secs += ["Saving to the website"]
    if st in (0, 2, 4):
        secs += ["The bridge"]
    if st == 2 or (st > 2 and (res["facts"].get("draft id") or getattr(a, "group", False))):
        secs += ["Draft page and push"]
    if st >= 1:
        secs += ["Token rules"]
    if st >= 2:
        secs += ["The audit log"]
    secs += [f"Stage {st}"] + (["Audit"] if a.audit else []) + (["All pages of a group"] if getattr(a, "group", False) else [])
    reads += [ranges(PIPE, secs), P["guide"]]
    group = GROUPS.get(P.get("group"))
    if group and st >= 1:
        reads.append(group["rules"])
    domp = str(C / "DOMAIN.md")
    parts = nc.split_parts(dom.read_text(encoding="utf-8")) if dom.exists() else {}
    named = {nc.norm(f): v for _, f, v in nc.rows(parts.get("country", ""))}.get("page builder", "")
    m = re.search(r"avada|elementor", named, re.I)
    site_builder = None if not m or named.lstrip().startswith("(") else m.group(0).lower()
    if site_builder and site_builder not in P["builders"]:
        res["warnings"].append(f"this is an {site_builder.capitalize()} site and this product is saved on "
                               f"{' / '.join(b.capitalize() for b in P['builders'])} only: stop at Stage 0 and tell the user")
    elif site_builder and st >= 1:
        reads.append(f"shared/rules/{site_builder}/saving.md")
    elif st >= 1:
        res["warnings"].append("DOMAIN.md → Page builder does not say Avada or Elementor: settle it first (shared/new-country.md → N4)")
    has_form = bool(P.get("enquiry")) and not re.match(r"\W*none\b", form_row, re.I)
    checklist = P["checklist"]
    look = P.get("look_from")
    lp = C / look if look else None
    refs = sorted((ROOT / lp).glob("reference-*.html")) if look and (ROOT / lp).is_dir() else []
    if st == 0:
        reads += ["shared/new-country.md", ranges(CORE + "wordpress.md", ["The sites"])]
        reads += [CORE + "forms.md"] if P.get("enquiry") else []
        reads += [domp] if dom.exists() else []
    elif st == 1:
        reads += [checklist, CORE + "content.md", CORE + "fidelity.md",
                  ranges(CORE + "layout.md", ["Structure", "Image slots", "Icons"]),
                  ranges(CORE + "wordpress.md", ["Yoast"]),
                  part_ranges(domp, ["Country part", P["title"]])]
        reads += [str(Pd / f) for f in (P.get("catalogue"),) if f and (ROOT / Pd / f).exists()]
        if look:
            if (ROOT / lp / "DESIGN.md").exists():
                reads += [str(lp / f) for f in ("DESIGN.md", "section-map.md") if (ROOT / lp / f).exists()]
            elif refs:
                reads.append(f"{lp / refs[0].name} (that page as served: ITS look is the design; grep the parts you need, "
                             "never read it whole)")
            else:
                reads.append("shared/mother/look.py (no such page on this domain yet: the shared look)")
        if P.get("mockups", True):
            idx = Pd / "templates" / "sections" / "index.md"
            reads.append(str(idx) if (ROOT / idx).exists() else f"(run first: python3 -I shared/tools/slice-mockups.py {Pd})")
        reads += [str(Pd / f) for f in ("section-map.md", "DESIGN.md") if (ROOT / Pd / f).exists()]
    elif st == 2:
        builder = Pd / "build-page.py"
        reads += [str(Pd / "section-map.md"), str(Pd / "DESIGN.md"), CORE + "design.md", CORE + "craft.md", CORE + "layout.md",
                  CORE + "footer.md", ranges(CORE + "forms.md", ["Our forms win", "Around the form"]) if has_form else None,
                  CORE + "wordpress.md", part_ranges(domp, ["Country part", P["title"]])]
        if (ROOT / builder).exists():
            res["warnings"].append(f"{builder} exists: read only the parts you change (grep its section markers), never all of it")
        else:
            reads.append(f"products/{key}/starter.py")
        if not has_form:
            res["warnings"].append("no form on this page: check the build with check-page.py --no-form; its buttons open the "
                                   "Contact page (DOMAIN.md → URLs)")
        if refs and not (ROOT / lp / "build-page.py").exists():
            res["warnings"].append(f"the look is {lp / refs[0].name} (that page as served), read at build time: its "
                                   "stylesheets, icons and markup, never the starter's look recoloured")
        elif look:
            res["warnings"].append("the structure comes from the domain's own page (else the shared look) through "
                                   "shared/tools/kti_mother.py: never copy its CSS by hand")
    elif st == 3:
        reads += [str(Pd / "DESIGN.md"), last_round(str(Pd / "review-notes.md"))]
        res["warnings"].append(f"a tweak that touches a rule: {CORE}design.md and {checklist}")
    elif st == 4:
        smp = ROOT / Pd / "section-map.md"
        if smp.exists():                                  # only the photo-slot block (above the first section)
            sl = smp.read_text(encoding="utf-8").splitlines()
            first = next((i for i, l in enumerate(sl) if re.match(r"^## (1\b|.*Hero)", l)), len(sl))
            reads.append(f"{Pd}/section-map.md lines 1-{first}")
        reads.append(ranges(domp, ["Country content"]) or domp)
        if not (ROOT / Pd / "image-prompts.md").exists():
            reads += [CORE + "image-prompts.md", ranges(checklist, ["Photos"])]
        else:
            res["warnings"].append("image-prompts.md exists: images uploaded → check-photos.py --map + kti.finalPhotos (no need to read the prompts)")
    reads += [f"products/{key}/{f}" for f in P.get("read", {}).get(str(st), [])]
    res["read"] = [x for x in reads if x]
    res["audit"], sha, n = audit_rows(str(Pd / "audit-log.md"))
    if sha:
        res["facts"]["last saved sha"] = sha
    # warnings
    for stray in ("generated_images", "outputs"):
        if (ROOT / stray).exists():
            res["warnings"].append(f"a stray image folder {stray}/ is in the project: move its files into the right "
                                   f"images/ folder or the trash (AGENTS.md → Rules for every job)")
    if (ROOT / Pd / "page-copy.html").exists():
        res["warnings"].append("page-copy.html is history: the website is the copy now; never paste it back")
    res["warnings"].append("first browser step: eval(localStorage.ktiTools); kti.version  (≠ "
                           + (re.search(r"kti\.version = '([^']+)'", (TOOLS / "kti-browser.js").read_text(encoding="utf-8")) or [0, "?"])[1]
                           + " → install it with the bridge)")
    if not show:
        return res
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1)); return res
    f = res["facts"]
    print(f"{country} · {P['title']} — Stage {st} ({STAGES[st]}) · {res['state']}")
    print("Session: " + session_name(P["session"], "Audit" if a.audit else ("1 Intake", "1 Intake", "2 Build", "Tweaks", "3 Photos")[st],
                                     [ROOT / Pd / "audit-log.md"]))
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
