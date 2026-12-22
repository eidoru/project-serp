"""The products of this engine, found from their own folders: products/<name>/product.json.

<name> is one name everywhere: the command, the folder here, the folder in a country and the job.py key. To add a
product, add its folder with a product.json; no tool holds a list of products.

product.json:
  order      its place in lists                title      its H1 in DOMAIN.md (its rows come from domain-part.md)
  session    the prefix of its sessions' titles (.claude/sessions.md)
  group      the job that runs it with its siblings (products/groups.json), or null
  builders   where it can be saved: "avada", "elementor"
  live       DOMAIN.md row with the live page's ID        form   DOMAIN.md row with the form's ID
  enquiry    its form for make-form.py: the master in shared/forms/, the form's name, the email's subject and title
             (absent: the page has no form)
  later      DOMAIN.md rows that may stay open after Stage 0
  mockups    false: the product has no template images
  catalogue  the file with the hub's courses or talks
  read       {stage: [files of the product's folder read at that stage]}
  look_from  the product whose page in the same country gives the look (a product without mock-ups)
  vars       the colour names its starter needs in DESIGN.md → VARS, with placeholder values (absent: n, ink, a, b)
  needs      country-part rows only some products need; "map": the page draws the country map
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "products"


def load():
    found = {}
    for f in DIR.glob("*/product.json"):
        p = json.loads(f.read_text(encoding="utf-8"))
        k = f.parent.name
        found[k] = {**p, "dir": k, "nc": k, "cmd": f"/{k}", "guide": f"products/{k}/guide.md",
                    "checklist": f"products/{k}/checklist.md", "later": set(p.get("later", ()))}
    return dict(sorted(found.items(), key=lambda kv: kv[1]["order"]))


def groups(products):
    """{group: {keys, label, session, cmd, rules}}: what the sibling pages share is in the group's rules file."""
    g = json.loads((DIR / "groups.json").read_text(encoding="utf-8"))
    return {k: {**v, "keys": tuple(n for n, p in products.items() if p.get("group") == k), "cmd": f"/{k}"}
            for k, v in g.items()}


def domain_part(name):
    return (DIR / name / "domain-part.md").read_text(encoding="utf-8")


PRODUCTS = load()
GROUPS = groups(PRODUCTS)
TITLES = {p["title"]: k for k, p in PRODUCTS.items()}
