#!/usr/bin/env python3
"""What the project's Claude Code sessions cost in tokens: the figures behind README.md → Token costs.

  python3 -I shared/tools/token-costs.py [--since YYYY-MM-DD] [--sessions] [--dir <Claude project log folder>]

Reads this PC's Claude Code session logs (~/.claude/projects/<this folder's path, non-letters as hyphens>/*.jsonl,
subagent logs included), counts each API call once, and prices the tokens at the Claude API rates below. Groups the
sessions by their title's part after the dot (1 Intake · 2 Build · Tweaks · 3 Photos · Audit; anything else: Other).
On a Claude plan the app bills no tokens: they count against the plan's limits, so the dollars are relative weight.
Read-only. Written 2026-12-08.
"""
import argparse, glob, json, os, re, statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# $ per million tokens (Claude API, November 2026). Claude Code caches for 1 hour: a cache write is 2x input.
PRICES = {
    "claude-opus-5-5":   {"inp": 4.0, "out": 20.0, "cr": 0.20, "cw": 8.0},
    "claude-sonnet-5-5": {"inp": 2.0, "out": 10.0, "cr": 0.10, "cw": 4.0},
    "claude-haiku-5-5":  {"inp": 0.1, "out": 0.5,  "cr": 0.01, "cw": 0.2},
    "claude-fable-5-2":  {"inp": 8.0, "out": 40.0, "cr": 0.20, "cw": 16.0},
}
DEFAULT = "claude-opus-5-5"
STAGES = [("1 Intake", "Intake"), ("Build", "Build"), ("Tweaks", "Tweaks"), ("Photos", "Photos"), ("Audit", "Audit")]


def log_dir():
    return Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))


def stage(title):
    for key, name in STAGES:
        if key in (title or ""):
            return name
    return "Other"


def read_session(path):
    sid = path.stem
    title, calls, start = None, {}, ""
    for fn in [path] + sorted(path.parent.glob(f"{sid}/subagents/*.jsonl")):
        for line in open(fn, encoding="utf-8"):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get("type") == "custom-title" and fn == path:
                title = d.get("customTitle")
            if d.get("type") != "assistant":
                continue
            m = d.get("message") or {}
            u, model = m.get("usage"), m.get("model")
            if not u or model == "<synthetic>":
                continue
            calls[(str(fn), m.get("id"))] = (u, model)   # one API call is logged once per content block
            ts = d.get("timestamp") or ""
            if ts and (not start or ts < start):
                start = ts
    s = {"title": title or "(untitled)", "start": start[:10], "calls": len(calls), "cost": 0.0,
         "inp": 0, "out": 0, "cr": 0, "cw": 0}
    for u, model in calls.values():
        t = {"inp": u.get("input_tokens", 0), "out": u.get("output_tokens", 0),
             "cr": u.get("cache_read_input_tokens", 0), "cw": u.get("cache_creation_input_tokens", 0)}
        p = PRICES.get(model, PRICES[DEFAULT])
        for k, v in t.items():
            s[k] += v
            s["cost"] += v * p[k] / 1e6
    s["tok"] = s["inp"] + s["out"] + s["cr"] + s["cw"]
    return s


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--since", default="", help="only sessions started on or after this date")
    ap.add_argument("--sessions", action="store_true", help="also list every session")
    ap.add_argument("--dir", type=Path, default=None, help="the Claude project log folder (default: worked out)")
    a = ap.parse_args()
    d = a.dir or log_dir()
    rows = [read_session(Path(f)) for f in sorted(glob.glob(str(d / "*.jsonl")))]
    rows = [r for r in rows if r["calls"] and r["start"] >= a.since]
    if not rows:
        print(f"No sessions found in {d}")
        return
    rows.sort(key=lambda r: r["start"])
    tok, cost = sum(r["tok"] for r in rows), sum(r["cost"] for r in rows)
    print(f"{len(rows)} sessions, {rows[0]['start']} to {rows[-1]['start']}: {tok / 1e9:.2f} B tokens, "
          f"${cost:,.0f} at API rates")
    share = {k: sum(r[k] for r in rows) for k in ("cr", "cw", "out", "inp")}
    p = PRICES[DEFAULT]
    print("Tokens: " + ", ".join(f"{n} {100 * share[k] / tok:.1f}%" for k, n in
                                 (("cr", "cache reads"), ("cw", "cache writes"), ("out", "output"), ("inp", "input"))))
    print("Cost (Opus rates): " + ", ".join(f"{n} {100 * share[k] * p[k] / 1e6 / cost:.0f}%" for k, n in
                                            (("cr", "cache reads"), ("cw", "cache writes"), ("out", "output"))))
    print("\nStage    sessions  median    range              median calls")
    groups = {}
    for r in rows:
        groups.setdefault(stage(r["title"]), []).append(r)
    for name in [n for _, n in STAGES] + ["Other"]:
        g = groups.get(name)
        if not g:
            continue
        c = sorted(r["cost"] for r in g)
        print(f"{name:8s} {len(g):8d}  ${statistics.median(c):6.2f}   ${c[0]:6.2f}–${c[-1]:6.2f}    "
              f"{statistics.median(r['calls'] for r in g):g}")
    print("\nTool calls per session   $/call   tokens/call")
    for lo, hi in ((0, 40), (40, 80), (80, 150), (150, 10**6)):
        g = [r for r in rows if lo <= r["calls"] < hi]
        if g:
            n = sum(r["calls"] for r in g)
            label = f"{lo}–{hi - 1}" if hi < 10**6 else f"{lo}+"
            print(f"{label:24s} ${sum(r['cost'] for r in g) / n:.3f}   {sum(r['tok'] for r in g) / n / 1e3:.0f}k")
    if a.sessions:
        print()
        for r in rows:
            print(f"{r['start']}  {r['calls']:4d} calls  ${r['cost']:7.2f}  {r['title']}")


if __name__ == "__main__":
    main()
