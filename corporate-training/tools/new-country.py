#!/usr/bin/env python3
"""Corporate Training Courses: set up a new country (Step 0). Shortcut for ../_shared/tools/new-country.py, product courses.

Run from the Corporate Training Courses folder:
  python3 -I tools/new-country.py new "<Country>" --page <course-slug> [--subdomain ae] [--iso2 ae --iso3 ARE]
                                      [--templates <folder>] [--dry-run] [--json]
  python3 -I tools/new-country.py check "<Country>" [--json]

new    creates countries/<Country>/ (DOMAIN.md, DESIGN.md stub, map files, images/, <course-slug>/templates|backups),
       and copies site facts + map from ../Customized Corporate Training/ and ../Lunch Talks/ when they have this
       country. Never overwrites. Run it again with another --page to add a course folder.
check  read-only. Lists every open Step 0 item tagged with its pipeline step (N2–N8, ../_shared/NEW-COUNTRY.md).

For agents: never prompts, never touches the website. --json prints one JSON object
({ok, exit, next, products:[{status, issues:[{step,msg}], warnings, info, …}]}).
Exit 0 = done / Step 0 complete · 1 = open items · 2 = usage or setup error. Do `next` first.
"""
import runpy, sys
from pathlib import Path

PRODUCT = "courses"
SHARED = Path(__file__).resolve().parents[2] / "_shared" / "tools" / "new-country.py"

args = sys.argv[1:]
if not args or args[0] in ("-h", "--help", "help"):
    print(__doc__)
    sys.exit(0 if args else 2)
if args[0] not in ("new", "check"):
    print(f"error: unknown command {args[0]!r} (use new or check)\n{__doc__}", file=sys.stderr)
    sys.exit(2)
if not SHARED.exists():
    print(f"error: shared pipeline not found at {SHARED}", file=sys.stderr)
    sys.exit(2)
sys.argv = [str(SHARED), args[0], PRODUCT, *args[1:]]
runpy.run_path(str(SHARED), run_name="__main__")
