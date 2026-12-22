"""Course and talk names as a live hub writes them → tidy names (the catalogue tools)."""
import html, re


def clean(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s).strip()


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
