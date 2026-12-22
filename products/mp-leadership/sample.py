"""A made-up course list for shared/tools/self-test.py: `names` in eight areas, in the format of course-catalogue.md."""
import re


def make(eng, folder, name, site, names, run):
    slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    (folder / "course-catalogue.md").write_text("# Courses\n\n" + "\n".join(
        f"## {i} · Sample area {i} ({len(names[i - 1::8])})\nOne line about the area.\n\n| Course | Level | URL | Line |\n|---|---|---|---|\n" + "".join(
            f"| {n} | All levels | `/{slug(n)}-training-course/` | One line about it. |\n" for n in names[i - 1::8]) for i in range(1, 9)), encoding="utf-8")
