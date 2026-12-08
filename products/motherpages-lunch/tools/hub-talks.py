#!/usr/bin/env python3
"""Lunch mother page: the talk catalogue from the domain's live lunch talks hub (Stage 0 / 1).

  python3 -I products/motherpages-lunch/tools/hub-talks.py <Country> <hub.html> [--areas mockup] [--write]

--areas mockup (2026-12-08): the 17 areas of the lunch mock-ups (AREAS_MOCKUP) instead of the ~10 of the first pages.

<hub.html> is the hub page as served (saved with curl, or the backup's rendered HTML). The hub lists every lunch talk of
the domain in one A–Z list (Nigeria, post 60: one Elementor text-editor widget, "Lunch Talk Topics in Nigeria", each
talk an <li> with a link and the hub's price: a struck list price and a "USD …" price). It has no categories, so this
tool **suggests** an area for every talk from words in its name (AREAS below, first match wins); the agent checks every
suggestion at Stage 1 and moves what is wrong, in the catalogue, never in the builder.
Prints a summary; --write writes countries/<Country>/motherpages-lunch/talk-catalogue.md (never over an existing one).
Written 2026-12-03 (user: motherpages-lunch, Nigeria).
"""
import html, importlib.util, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
_spec = importlib.util.spec_from_file_location(
    "hub_catalogue", ROOT / "products" / "motherpages-corporate" / "tools" / "hub-catalogue.py")
_hc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hc)
clean, tidy = _hc.clean, _hc.tidy                     # the corporate hub's name tidying (small words, acronyms, 21st)

# Suggested areas: (key, name, words), matched IN THIS ORDER (specific areas first: "Time Management" is productivity,
# not leadership). A talk takes the first area with a word (or word start) in its name. "Other" collects the rest: give
# each a real area at Stage 1. Written from Nigeria's 231 talks (2026-12-03); a hub with other talks may need more words.
AREAS = [
    ("thinking", "Thinking & Problem-Solving",
     "thinking problem brainstorm reasoning mind_mapping questioning decision inquiry creativ innovat intrapreneur "
     "introspection swot"),
    ("productivity", "Productivity & Time",
     "time procrastinat priorit organizational organisational productiv goal getting_things_done task schedul routine "
     "to_do urgency habit attention memory streamlin persistence event_planning"),
    ("wellbeing", "Well-being & Resilience",
     "burnout stress health wellness well-being wellbeing mental mindful happiness anger negative_emotions sleep "
     "resilien work-life_balance anxiety patience optimis self-care"),
    ("customers", "Customers, Sales & Marketing",
     "customer client sales sell salespeople market brand call_center contact_center trade_show social_media "
     "prospect lead_generation reputation"),
    ("inclusion", "Diversity, Respect & Safety",
     "divers inclusi generation multigenerational millennial cultur harass violence bully safety cyber unconscious_bias "
     "politically_correct civility tolerance sensitivity women"),
    ("leadership", "Leadership & People Management",
     "lead manager managers management boss supervis coach mentor delegat performance_review succession hiring "
     "recruit onboarding termination talent human_resource recognition motivat change uncertainty employee_review"),
    ("communication", "Communication & Presentation",
     "communicat listen speak present storytell conversation feedback writing email etiquette networking networks "
     "body_language persuas negotiat influenc assertive meeting agenda proposal report media rapport webinar "
     "telephone criticism social_cues"),
    ("teamwork", "Teamwork & Workplace Relationships",
     "team collaborat conflict trust relationship interpersonal difficult_people diplomacy tact office_politic "
     "telework friendly empathy social_intelligence"),
    ("growth", "Mindset & Personal Growth",
     "mindset confiden self optimis attitude emotional curio learn growth adapt flexib independen initiative "
     "charisma likeab accountab responsib discipline failure value trainable first_impression dressing "
     "soft_skills behavio"),
    ("career", "Career & Workplace Skills",
     "financ money budget account bookkeep admin record archiv procurement supply_chain contract project risk "
     "acumen cloud digital 21st_century ethic job_search assistant train facilitation knowledge lean six_sigma "
     "entrepreneur lunch_and_learn"),
]
OTHER = ("other", "Other (place by hand)")

# The 17 areas of the lunch mock-ups (user, 2026-12-08: "template images that is purely for the Lunch Talks Mother
# Pages"; Portugal and Mauritius show the same areas, each with a short chip name). `--areas mockup` uses these.
# Matched in this order (specific first). (key, name, words, chip)
AREAS_MOCKUP = [
    ("ai", "AI & Digital", "artificial_intelligence ai chatgpt generative machine_learning automation", "AI & Digital"),
    ("finance", "Finance", "financ money budget accounting bookkeep cost profit", "Finance"),
    ("compliance", "Compliance", "ethic harass safety cyber compliance politically_correct civility violence privacy "
     "integrity", "Compliance"),
    ("technology", "Technology", "digital cloud computer technolog telework telecommut virtual_team social_media "
     "webinar", "Technology"),
    ("customer", "Customer Service", "customer client call_center contact_center telephone", "Customer Service"),
    ("sales", "Sales & Commercial Skills", "sales sell salespeople market brand trade_show prospect lead_generation "
     "negotiat reputation", "Sales"),
    ("project", "Project Management & Business Skills", "project risk procurement supply_chain contract admin record "
     "archiv lean six_sigma entrepreneur acumen event_planning office_procedure assistant meeting agenda proposal "
     "business_succession", "Project Mgmt"),
    ("feedback", "Feedback & Difficult Conversations", "feedback criticism conflict difficult 360 crucial_conversation "
     "complain", "Feedback"),
    ("creativity", "Creativity", "creativ innovat brainstorm mind_mapping intrapreneur appreciative idea",
     "Creativity"),
    ("networking", "Networking & Relationships", "networking networks rapport relationship interpersonal friendly "
     "trust office_politic social_intelligence social_cues etiquette first_impression likeab charisma dressing "
     "diplomacy tact", "Networking"),
    ("wellbeing", "Well-being & Resilience", "burnout stress health wellness mental mindful happiness anger "
     "negative_emotions sleep resilien balance anxiety patience optimis self-care", "Well-being"),
    ("productivity", "Productivity & Time Management", "time procrastinat priorit organizational organisational "
     "productiv goal getting_things_done task schedul routine to_do urgency habit attention memory streamlin "
     "persistence", "Productivity"),
    ("hr", "HR & Workplace", "divers inclusi generation multigenerational millennial cultur unconscious_bias tolerance "
     "sensitivity women human_resource hiring recruit onboarding termination talent employee recognition engagement "
     "team collaborat workplace", "HR & Workplace"),
    ("leadership", "Leadership & Management", "lead manager managers management boss supervis coach mentor delegat "
     "performance succession change uncertainty motivat", "Leadership"),
    ("communication", "Communication & Presenting", "communicat listen speak present storytell conversation writing "
     "email body_language persuas influenc assertive media", "Communication"),
    ("learning", "Learning & Thinking Skills", "thinking problem reasoning decision inquiry learn trainable knowledge "
     "critical questioning swot 21st_century soft_skills train facilitation", "Learning"),
    ("mindset", "Mindset & Self-Awareness", "mindset confiden self attitude emotional curio growth adapt flexib "
     "independen initiative accountab responsib discipline failure value behavio introspection", "Mindset"),
]


def area_of(name):
    low = name.lower()
    for key, label, words in AREAS:
        for w in words.split():                     # "_" joins a phrase ("to_do" = "to do")
            if re.search(r"(?<![a-z0-9])" + re.escape(w.replace("_", " ")), low):
                return key
    return OTHER[0]


def parse(text, country):
    i = text.find(f"Lunch Talk Topics in {country}")
    if i < 0:
        sys.exit(f"no 'Lunch Talk Topics in {country}' heading in the hub: read its markup and adapt parse()")
    body = text[i:]
    end = body.find("</ul>")
    body = body[:end if end > 0 else None]
    talkw = r"(lunch\s*(&|and)?\s*learn(\s+talks?)?|lunch\s*time\s+talks?|lunch\s+talks?|corporate\s+talks?|corporate|talk)"
    suffix = re.compile(rf"\s*{talkw}?(\s+in\s+{re.escape(country)})?\s*$", re.I)
    inner = re.compile(rf"\s+{talkw}(?=\s*\((part|updated)\b)", re.I)          # "Building Rapport Corporate Talk (Part II)"
    talks, seen = [], set()
    for li in re.findall(r"<li\b[^>]*>(.*?)</li>", body, re.S):
        a = re.search(r'<a\b[^>]*href="([^"#]+)"[^>]*>(.*?)</a>', li, re.S)
        if not a:
            continue
        url = re.sub(r"^https?://[^/]+", "", a.group(1).strip())
        if url in seen:
            continue
        seen.add(url)
        raw = re.sub(r"\s*(\$\s*[\d,.]+|USD\s*[\d,.]*)", "", clean(a.group(2))).strip()     # price text inside the link
        name = inner.sub("", suffix.sub("", raw)).strip(" “”\"'")
        if re.search(r"\b(a|an|the|of|to|for)$", name, re.I):      # "Developing a Lunch and Learn": the words are the topic
            name = re.sub(rf"\s+in\s+{re.escape(country)}\s*$", "", raw, flags=re.I)
        else:
            name = suffix.sub("", name)
        base = re.sub(r"\s{2,}", " ", name).strip()
        name = tidy(base)
        rest = re.sub(r"\$\s*(\d+)\s+(?=\d)", r"$\1", clean(re.sub(r"<del\b", " <del", li)))   # "$1 299.97" (split by markup)
        was = re.search(r"\$\s*([\d,]+(?:\.\d+)?)", rest)
        now = re.search(r"USD\s*([\d,]+(?:\.\d+)?)", rest) or re.search(r"\$[\d,.]+\s+([\d,]+\.\d+)", rest)
        price = (f"USD {now.group(1)}" if now else "") + (f" (was {was.group(1)})" if was else "")
        talks.append({"name": name, "raw": raw, "url": url, "price": price, "area": area_of(name),
                      "changed": name != base})
    return talks


def main():
    global AREAS
    if "--areas" in sys.argv:                       # --areas mockup: the 17 areas of the lunch mock-ups (2026-12-08)
        i = sys.argv.index("--areas")
        if sys.argv[i + 1] != "mockup":
            sys.exit("--areas: only 'mockup'")
        AREAS = [(k, n, w) for k, n, w, _ in AREAS_MOCKUP]
        del sys.argv[i:i + 2]
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    country, src = args
    talks = parse(Path(src).read_text(encoding="utf-8"), country)
    labels = dict((k, l) for k, l, _ in AREAS)
    labels[OTHER[0]] = OTHER[1]
    n = Counter(t["area"] for t in talks)
    for k in list(labels):
        print(f"{n.get(k, 0):4}  {labels[k]}")
    prices = Counter(t["price"] for t in talks)
    print(f"{len(talks)} talks · prices: " + " · ".join(f"{p or '(none)'} ×{c}" for p, c in prices.most_common()))
    if "--write" not in sys.argv:
        for t in talks:
            print(f"  {t['area']:13} {t['name']}")
        return
    out = ROOT / "countries" / country.replace(" ", "-") / "motherpages-lunch" / "talk-catalogue.md"
    if out.exists():
        sys.exit(f"{out.relative_to(ROOT)} exists: edit it by hand (it is the build's only source)")
    lines = [f"# {country} · lunch talk catalogue", "",
             f"Every talk of the live lunch talks hub (read by `products/motherpages-lunch/tools/hub-talks.py`). Names "
             f"without \"Lunch Talk in {country}\" / \"Corporate Talk in {country}\"; `Hub name` = the hub's own link "
             "text where tidying changed more than that (small words, acronyms). The hub has **no categories**: the areas are this page's own, **suggested by the "
             "tool from words in the names and checked by hand at Stage 1** (move a row to change its area; rename or "
             "merge areas here). **The build reads this file**: change it here, never in the builder. `Price` is the "
             "hub's (not shown on the page unless the user says so).", "",
             f"**{len(talks)} talks in {len([k for k in labels if n.get(k)])} areas** (suggested, not yet checked).", ""]
    for i, k in enumerate([k for k in labels if n.get(k)], 1):
        rows = sorted((t for t in talks if t["area"] == k), key=lambda t: t["name"].lower())
        lines += [f"## {i} · {labels[k]} ({len(rows)})", f"Key {k}. (one line about the area: written at Stage 1)", "",
                  "| Talk | URL | Price | Hub name |", "|---|---|---|---|"]
        lines += [f"| {t['name']} | `{t['url']}` | {t['price']} | {t['raw'] if t['changed'] else ''} |"
                  for t in rows]
        lines.append("")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
