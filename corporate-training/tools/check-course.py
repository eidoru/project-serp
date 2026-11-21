#!/usr/bin/env python3
"""Check a course.json against the CTC checklist (rules/course-checklist.md) before any HTML is built.

Run from the Corporate Training Courses folder:
  python3 -I tools/check-course.py countries/<Country>/<course-slug>/course.json [--json]

Checks: every per-course field filled (no empty text, no [placeholders], no TBD, no instruction text left from
course-template.json) · the checklist's counts (4 why points with one national goal, ~5/6/5 challenge flow,
6 outcomes, 8 application areas, ~5 framework blocks, 10 modules, 4 scenarios with a city, 5 goals, 3 course FAQs,
3 reviews) · the agenda: both days 09:00-17:00 with the fixed breaks free, opening/closing sessions as the checklist
says, and the 10 modules as sessions in order with the same names · SEO: meta description 120-140 characters with
the keyphrase, H1 short enough for Yoast's title width.

Exit 0 = no errors (warnings may remain) · 1 = errors · 2 = usage or file error. Read-only; never touches a website.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "course-template.json"
FIXED = ROOT / "rules" / "fixed-content.json"
NO_UNCHANGED_CHECK = {"heading_style", "visual", "national_goal", "module", "start", "end", "name", "page_id", "topic"}


def load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError) as e:
        print(f"error: cannot read {p}: {e}", file=sys.stderr)
        sys.exit(2)


def walk(node, tpl, path, out):
    """Yield (path, value, template value) for every string leaf, skipping _keys."""
    if isinstance(node, dict):
        for k, v in node.items():
            if not k.startswith("_"):
                walk(v, tpl.get(k) if isinstance(tpl, dict) else None, f"{path}.{k}" if path else k, out)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            t = tpl[min(i, len(tpl) - 1)] if isinstance(tpl, list) and tpl else None
            walk(v, t, f"{path}[{i}]", out)
    elif isinstance(node, str):
        out.append((path, node, tpl if isinstance(tpl, str) else None))


def mins(t):
    m = re.fullmatch(r"(\d{1,2}):(\d{2})", (t or "").strip())
    return int(m[1]) * 60 + int(m[2]) if m else None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    if len(args) != 1:
        print(__doc__)
        sys.exit(2)
    c, tpl, fixed = load(args[0]), load(TEMPLATE), load(FIXED)
    errors, warnings = [], []
    err, warn = errors.append, warnings.append

    # 1. every text field filled, nothing left over from the template
    leaves = []
    walk(c, tpl, "", leaves)
    for path, v, t in leaves:
        key = re.sub(r"\[\d+\]", "", path).split(".")[-1]
        if path.startswith("sources"):
            continue
        if not v.strip():
            err(f"{path}: empty")
        elif re.search(r"\[(Course|Country|City|Name|course-slug|course)\]", v):
            err(f"{path}: placeholder left: {v!r}")
        elif re.search(r"\bTBD\b|lorem|undefined", v, re.I):
            err(f"{path}: TBD / Lorem / undefined: {v!r}")
        elif t is not None and v == t and key not in NO_UNCHANGED_CHECK:
            if v[:1].islower() or v[:1].isdigit() or "e.g." in v:
                err(f"{path}: still the template's instruction: {v!r}")
            else:
                warn(f"{path}: same as the template's example ({v!r}): keep it only if it fits this course")

    g = lambda *ks: _get(c, ks)
    course, country = g("course"), g("country")
    h1 = f"{course} Training Course in {country}"

    # 2. counts
    def count(path, n, lo=None, hi=None):
        items = g(*path.split(".")) or []
        lab = f"{path}: {len(items)} items"
        if lo is None:
            if len(items) != n:
                err(f"{lab}, checklist wants {n}")
        elif not lo <= len(items) <= hi:
            warn(f"{lab}, checklist wants about {n}")
        return items

    pts = count("why.points", 4)
    if sum(1 for p in pts if p.get("national_goal")) != 1:
        err("why.points: exactly one point must name the national goal or vision (national_goal: true)")
    count("challenges.challenges", 5, 4, 6)
    count("challenges.skills", 6, 5, 7)
    count("challenges.outcomes", 5, 4, 6)
    count("outcomes.items", 6)
    count("apply.areas", 8)
    count("framework.blocks", 5, 4, 6)
    if g("framework", "visual") not in ("pyramid", "steps", "circle", "layers"):
        warn(f"framework.visual {g('framework', 'visual')!r}: expected pyramid, steps, circle or layers")
    mods = count("curriculum.modules", 10)
    if len(set(mods)) != len(mods):
        err("curriculum.modules: duplicate module titles")
    cards = count("scenarios.cards", 4)
    if not any((x.get("city") or "").strip() for x in cards):
        err("scenarios.cards: at least one scenario must be set in a named city")
    count("audience.goals", 5)
    faqs = count("faq.course_answers", 3)
    want = ["main focus", "who it suits", "learning outcomes"]
    if [f.get("topic") for f in faqs] != want:
        err(f"faq.course_answers topics must be {want} (the other 7 are fixed)")
    if course and course.lower() not in (g("faq", "intro") or "").lower() + (g("faq", "heading") or "").lower():
        warn("faq: the heading or intro should name the course")
    count("reviews.items", 3)
    if g("glance", "heading_style") not in ("glance", "what-is"):
        err("glance.heading_style must be 'glance' or 'what-is'")
    if "two-day" not in (g("curriculum", "intro") or "").lower() and "two day" not in (g("curriculum", "intro") or "").lower():
        warn("curriculum.intro: the checklist wants it to mention that it is a two-day course")

    # 3. agenda
    ag = fixed.get("agenda", {})
    d0, d1 = mins(ag.get("day_start", "09:00")), mins(ag.get("day_end", "17:00"))
    breaks = [(mins(b["start"]), mins(b["end"]), b["name"]) for b in ag.get("breaks", [])]
    seen_modules = []
    for day in ("day1", "day2"):
        d = g("agenda", day) or {}
        ss = d.get("sessions") or []
        if not (d.get("title") or "").strip():
            err(f"agenda.{day}.title: empty")
        if not ss:
            err(f"agenda.{day}: no sessions")
            continue
        slots = []
        for i, s in enumerate(ss):
            a, b = mins(s.get("start")), mins(s.get("end"))
            if a is None or b is None or b <= a:
                err(f"agenda.{day}.sessions[{i}] {s.get('name')!r}: bad times {s.get('start')!r}–{s.get('end')!r} (HH:MM)")
                continue
            slots.append((a, b, s.get("name", "")))
            if "module" in s:
                seen_modules.append((s["module"], s.get("name", ""), f"agenda.{day}.sessions[{i}]"))
        full = sorted(slots + breaks)
        t = d0
        for a, b, name in full:
            if a > t:
                err(f"agenda.{day}: gap {fmt(t)}–{fmt(a)} before {name!r}")
            elif a < t:
                err(f"agenda.{day}: {name!r} at {fmt(a)} overlaps the slot before it (ends {fmt(t)}); breaks are fixed")
            t = max(t, b)
        if t != d1:
            err(f"agenda.{day}: the day ends {fmt(t)}, not {fmt(d1)}")
        names = [s.get("name", "").lower() for s in ss]
        first, last = names[0], names[-1]
        if day == "day1":
            if "welcome" not in first:
                err("agenda.day1: the first session is the welcome and course overview")
            if not ("wrap" in last or "reflect" in last):
                err("agenda.day1: the last session is the wrap-up and reflections")
        else:
            if "recap" not in first and "review" not in first:
                err("agenda.day2: the first session is a recap of Day 1")
            if not any("action plan" in n for n in names[:-1]):
                err("agenda.day2: action planning comes before the close")
            if "next step" not in last:
                err("agenda.day2: the last session is the next steps / close")
    nums = [m for m, _, _ in seen_modules]
    if nums != list(range(1, len(mods) + 1)):
        err(f"agenda: module sessions must be modules 1–{len(mods)} once each, in order (found {nums})")
    for m, name, where in seen_modules:
        if isinstance(m, int) and 1 <= m <= len(mods) and name != mods[m - 1]:
            err(f"{where}: session name {name!r} ≠ module {m} {mods[m - 1]!r} (names must match the curriculum)")

    # 4. SEO
    kp, meta = (g("seo", "keyphrase") or "").strip(), (g("seo", "meta") or "").strip()
    if not 120 <= len(meta) <= 140:
        err(f"seo.meta: {len(meta)} characters, wants 120–140")
    if kp and kp.lower() not in meta.lower():
        err("seo.meta: must contain the keyphrase")
    if len(h1) > 60:
        warn(f"H1 / SEO title is {len(h1)} characters: may exceed Yoast's 600px title width, check in Yoast")

    out = {"ok": not errors, "h1": h1, "errors": errors, "warnings": warnings}
    if as_json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
    else:
        print(f"H1: {h1}")
        for e in errors:
            print(f"  ✗ {e}")
        for w in warnings:
            print(f"  ! {w}")
        print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(0 if not errors else 1)


def _get(d, ks):
    for k in ks:
        if not isinstance(d, dict):
            return None
        d = d.get(k)
    return d


def fmt(m):
    return f"{m // 60:02d}:{m % 60:02d}"


if __name__ == "__main__":
    main()
