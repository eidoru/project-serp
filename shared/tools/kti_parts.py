"""Page parts the starters of the child pages share (Lunch Talk, Customized, course page), Stage 2: the techniques, not a look.

    import kti_parts as kp
    H.append(…kp.reviews(X, UP, REVIEWS)…);  CSS = ks.base_css(…) + kp.css(X) + CSS …

Each function returns markup for one section's body; css(x) holds the layout of all of them. The colours are only the page's
own: --tone (the c-<name> class of DESIGN.md → ROT), --n (headings), --ink (text). The page's CSS comes after kp.css(X) and
gives each part the mock-up's look; a part the mock-up draws differently is redrawn in the builder.
Widths: container queries (the wrapper is the container), so a side header or a narrow pane is handled.
"""
import html as _html

import kti_build as kb


def esc(s):
    return _html.escape(s, quote=False)


def split(x, left, right, wide="left"):
    """Text beside a photo or panel, one column below 860px. Used by the heroes and the enquiry section."""
    return f'<div class="{x}-split {x}-split--{wide}"><div>{left}</div><div>{right}</div></div>'


def facts(x, items, rot):
    """The strip of short facts under a hero. items: [text]."""
    return f'<ul class="{x}-facts">' + "".join(f'<li class="c-{rot[i % len(rot)]}">{esc(t)}</li>' for i, t in enumerate(items)) + "</ul>"


def steps(x, items, rot, across=5):
    """Numbered steps (a 10-step framework, a 5-step learning flow, a curriculum): the number sits on the card's top edge.
    items: [(title, line)]. An <ol>: the order is part of the content."""
    return f'<ol class="{x}-steps" style="--across:{across}">' + "".join(
        f'<li class="{x}-card {x}-hover {x}-step c-{rot[i % len(rot)]}"><span class="{x}-step__n" aria-hidden="true">{i + 1}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></li>'
        for i, (t, d) in enumerate(items)) + "</ol>"


def durations(x, items, rot, popular=None):
    """Session lengths side by side. items: [(minutes, name, line)]; popular: the minutes that get the "Most popular" label."""
    return f'<div class="{x}-durs">' + "".join(
        f'<div class="{x}-card {x}-hover {x}-dur c-{rot[i % len(rot)]}{f" {x}-dur--pop" if m == popular else ""}">'
        + (f'<span class="{x}-dur__pop">Most popular</span>' if m == popular else "")
        + f'<b>{m}</b><small>minutes</small><h3>{esc(n)}</h3><p>{esc(d)}</p></div>' for i, (m, n, d) in enumerate(items)) + "</div>"


def tiles(x, items, rot, last=None):
    """Topic tiles: the whole card is the link (a new tab). items: [(name, url, line)]; last: the "See all" tile, same shape."""
    def tile(i, name, url, line, cls=""):
        inner = f'<h3>{esc(name)}</h3><span class="{x}-tile__t">{esc(line)}</span><span class="{x}-tile__go" aria-hidden="true">→</span>'
        return kb.ext(url, inner, f"{x}-card {x}-hover {x}-tile c-{rot[i % len(rot)]}{cls}")
    return (f'<div class="{x}-tiles">' + "".join(tile(i, *t) for i, t in enumerate(items))
            + (tile(len(items), *last, cls=f" {x}-tile--all") if last else "") + "</div>")


def enquiry(x, panel, form_id, privacy_url, title="Tell us your training requirements."):
    """The enquiry section: a dark panel (panel: its markup) beside the form card. One shortcode, on a line of its own."""
    form = (f'<div class="{x}-card {x}-formcard"><h3>{esc(title)}</h3><p>We reply within one working day.</p>'
            f'\n[forminator_form id="{form_id}"]\n'
            f'<p class="{x}-formnote">We use your details only to respond to this enquiry. See our {kb.ext(privacy_url, "privacy policy")}.</p></div>')
    return f'<div class="{x}-enq"><div class="{x}-enq__panel">{panel}</div>{form}</div>'


def reviews(x, up, items, rot):
    """Client reviews: logo, quote, organisation; no course and no date (shared/rules/core/content.md → Testimonial card format).
    items: [(quote word for word, organisation, (logo path under uploads, width, height))]. Never a made-up one: with no
    items the section says so, and open_items() lists it."""
    if not items:
        return f'<p data-todo="reviews">(three real reviews, word for word)</p>'
    return f'<div class="{x}-revs">' + "".join(
        f'<figure class="{x}-card {x}-hover {x}-rev c-{rot[i % len(rot)]}"><figcaption><img src="{up}{f}" alt="{esc(org)} logo" width="{w}" height="{h}" '
        f'loading="lazy" decoding="async"><cite>{esc(org)}</cite></figcaption><blockquote>“{esc(q)}”</blockquote></figure>'
        for i, (q, org, (f, w, h)) in enumerate(items)) + "</div>"


def agenda(x, days, breaks, rot):
    """The day tables, sessions and breaks sorted into one timeline, so the breaks fall at the same times every day.
    days: [(title, [{"start", "end", "name", "module"?}])]; breaks: [{"name", "start", "end"}] (fixed-content.json → agenda)."""
    def row(r, brk):
        small = f'<small>Module {r["module"]}</small>' if r.get("module") else ""
        return (f'<div class="{x}-row{f" {x}-row--brk" if brk else ""}" data-{"break" if brk else "session"}="{_html.escape(r["name"])}">'
                f'<time>{r["start"]} – {r["end"]}</time><div>{small}<b>{esc(r["name"])}</b></div></div>')
    def day(i, title, sessions):
        rows = sorted([(s["start"], row(s, False)) for s in sessions] + [(b["start"], row(b, True)) for b in breaks])
        return (f'<div class="{x}-card {x}-day c-{rot[i % len(rot)]}"><h3>Day {i + 1}</h3><p>{esc(title)}</p>' + "".join(r for _, r in rows) + "</div>")
    return f'<div class="{x}-days">' + "".join(day(i, *d) for i, d in enumerate(days)) + "</div>"


def prices(x, items, currency, rot):
    """Price cards whose heads, prices and lines line up across the row (subgrid). items: [(format, price or None, unit,
    line)]. None: no price known yet; it is never invented, and open_items() lists it."""
    def amount(v):
        return f"{currency} {v}" if v else '<span data-todo="price">(price)</span>'
    return f'<div class="{x}-prices">' + "".join(
        f'<div class="{x}-card {x}-hover {x}-price c-{rot[i % len(rot)]}"><h3>{esc(n)}</h3><p class="{x}-price__v"><b>{amount(v)}</b><small>{esc(u)}</small></p><p>{esc(l)}</p></div>'
        for i, (n, v, u, l) in enumerate(items)) + "</div>"


def css(x):
    """The layout of every part above, in the page's own colours."""
    p = f".{x}-page .{x}-"
    return f"""
{p}split{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:36px;align-items:center}}
{p}split--right{{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)}}
{p}facts{{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:22px}}
{p}facts li{{display:flex;align-items:center;gap:10px;font-weight:600;color:var(--n)}}
{p}facts li::before{{content:"";width:10px;height:10px;border-radius:50%;background:var(--tone)}}
{p}steps{{display:grid;grid-template-columns:repeat(var(--across,5),minmax(0,1fr));grid-auto-rows:1fr;gap:42px 18px;margin-top:46px}}
{p}step{{position:relative;padding-top:34px;text-align:center}}
{p}step__n{{position:absolute;left:50%;top:-22px;transform:translateX(-50%);width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:var(--tone);color:#fff;font-weight:700}}
{p}step h3,{p}dur h3,{p}tile h3,{p}price h3{{font-size:19px;margin-bottom:6px}}
{p}durs{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;margin-top:30px}}
{p}dur{{position:relative;text-align:center;border-top:4px solid var(--tone)}}
{p}dur>b{{display:block;font-size:40px;line-height:1;color:var(--n)}}
{p}dur--pop{{outline:2px solid var(--tone)}}
{p}dur__pop{{position:absolute;left:50%;top:-16px;transform:translateX(-50%);white-space:nowrap;padding:3px 12px;border-radius:99px;background:var(--n);color:#fff;font-size:12px;font-weight:600}}
{p}tiles{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-top:24px}}
{p}tile{{display:flex;flex-direction:column;border-top:4px solid var(--tone);color:var(--ink)}}
{p}tile__go{{margin-top:auto;padding-top:14px;font-size:20px;color:var(--n)}}
{p}tile:focus-visible{{outline:3px solid var(--tone);outline-offset:3px}}
{p}tile--all{{background:var(--n);color:#fff}}
{p}tile--all h3,{p}tile--all .{x}-tile__go{{color:#fff}}
{p}enq{{display:grid;grid-template-columns:minmax(0,.86fr) minmax(0,1fr);gap:24px;align-items:stretch}}
{p}enq__panel{{border-radius:16px;padding:44px 38px;background:var(--n);color:#fff}}
{p}enq__panel h2,{p}enq__panel h3,{p}enq__panel a{{color:#fff}}
{p}formnote{{font-size:14px;margin-top:12px}}
{p}revs{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:24px}}
{p}rev{{border-top:4px solid var(--tone)}}
{p}rev figcaption{{display:flex;align-items:center;gap:14px;padding-bottom:14px;margin-bottom:14px;border-bottom:1px solid rgba(0,0,0,.1)}}
{p}rev img{{width:84px;height:56px;object-fit:contain}}
{p}rev cite{{font-style:normal;font-weight:700;color:var(--n)}}
{p}days{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:24px}}
{p}day{{border-top:4px solid var(--tone)}}
{p}row{{display:grid;grid-template-columns:116px minmax(0,1fr);gap:14px;padding:10px 0;border-top:1px solid rgba(0,0,0,.08)}}
{p}row small{{display:block}}
{p}row--brk{{opacity:.8}}
{p}row--brk b{{font-weight:500}}
{p}prices{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:auto auto 1fr;gap:0 16px;margin-top:24px}}
{p}price{{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:8px;text-align:center;border-top:4px solid var(--tone)}}
{p}price__v b{{display:block;font-size:28px;line-height:1.1;color:var(--n)}}
@container (max-width:1060px){{{p}steps,{p}durs,{p}tiles,{p}prices{{grid-template-columns:repeat(2,minmax(0,1fr))}}{p}prices{{row-gap:16px;grid-template-rows:none}}{p}price{{grid-row:auto;grid-template-rows:none}}}}
@container (max-width:860px){{{p}split,{p}enq,{p}days,{p}revs{{grid-template-columns:minmax(0,1fr)}}}}
@container (max-width:560px){{{p}steps,{p}durs,{p}tiles,{p}prices{{grid-template-columns:minmax(0,1fr)}}{p}steps{{grid-auto-rows:auto}}{p}enq__panel{{padding:28px 22px}}}}
"""
