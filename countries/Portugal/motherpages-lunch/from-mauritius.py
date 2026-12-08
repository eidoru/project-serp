#!/usr/bin/env python3
"""Mauritius lunch mother page draft (31356, signed off) -> Portugal's draft, in Portugal's colours.
Tweaks 2 (user, 2026-12-08): "Just copy the entire look and style of Mauritius Lunch Talks Mother Page Draft.
Just adapt it to your own colors."
Inputs (bridge, kti.toDisk): shared/tools/.bridge/work/mu-lunch.html = Mauritius draft 31356 as saved
(sha 4a8edb29348a7256) and pt-lunch-old.html = Portugal draft 9255 before (sha b89ce037b8e24ab4, for its footer).
Output: .bridge/work/pt-lunch.html, put on 9255 by kti.elPut (sha f9c3f4813287689b). A record of the first paste of
this look, not a builder to re-run over later tweaks (PIPELINE.md -> Saving)."""
import re, sys, collections
R = '/home/eidoru/Projects/project-serp/'
sys.path.insert(0, R + 'shared/tools')
import kti_cardart as ca

W = R + 'shared/tools/.bridge/work/'
src = open(W + 'mu-lunch.html').read()
old = open(W + 'pt-lunch-old.html').read()
out = src

# ---- 1 · the footer: Portugal's own (the same generator, Portugal's logo, links and course tabs)
fs = lambda s: (s.index('<footer id="mlt-footer"'), s.index('</footer>') + len('</footer>'))
a, b = fs(out); c, d = fs(old)
out = out[:a] + old[c:d] + out[b:]

# ---- 2 · talk links by talk name (the same 232 talks; Portugal's slugs differ in places)
def cat(cn):
    dd = {}
    for line in open(R + f'countries/{cn}/motherpages-lunch/talk-catalogue.md'):
        mm = re.match(r'\| (.+?) \| `(/[^`]+)` \|', line)
        if mm: dd[mm.group(1)] = mm.group(2).rstrip('/') + '/'
    return dd
mu, pt = cat('Mauritius'), cat('Portugal')
assert set(mu) == set(pt) and len(mu) == 232
MU, PT = 'https://mauritius.knowlesti.com', 'https://portugal.knowlesti.com'
n_talk = 0
for name, p in mu.items():
    k = out.count(f'"{MU}{p}"')
    n_talk += k
    out = out.replace(f'"{MU}{p}"', f'"{PT}{pt[name]}"')

# ---- 3 · other site links (Portugal's: DOMAIN.md and the old draft)
def first(pat):
    return re.search(pat, old).group(0)
LINKS = {
    f'{MU}/corporate-training-courses-in-mauritius/': first(r'https://portugal\.knowlesti\.com/corporate-training-courses-in-portugal/'),
    f'{MU}/customized-corporate-training-in-mauritius/': first(r'https://portugal\.knowlesti\.com/customized-corporate-training-in-portugal/'),
    f'{MU}/lunch-talks-in-mauritius/': first(r'https://portugal\.knowlesti\.com/lunch-talks-in-portugal/'),
    f'{MU}/contact/': f'{PT}/contact-us/',
    f'{MU}/about/': f'{PT}/about-us/',
}
for k, v in LINKS.items(): out = out.replace(k, v)

# ---- 4 · photos: IMG-01 hero 22378 -> 6639 (Lisbon office, castle view); BG-02 facts 22287 -> 6641 (Lisbon panorama)
IMG = {'2026/11/mauritius_corporate_collaboration_right_aligned': '2026/11/lisbon_office_meeting_with_castle_view',
       '2026/11/golden_hour_waterfront_marina_in_port_louis': '2026/11/lisbon_panorama_with_castle_and_tagus_river'}
for k, v in IMG.items(): out = out.replace(f'{MU}/wp-content/uploads/{k}', f'{PT}/wp-content/uploads/{v}')
out = out.replace('data-standin="22378"', 'data-standin="6639"').replace('data-standin="22287"', 'data-standin="6641"')

# ---- 5 · the form and the words (Portugal's published figures: section-map.md §5)
WORDS = [('[forminator_form id="31355"]', '[forminator_form id="9336"]'),
         ('30 to 120&nbsp;minutes', '60 to 90&nbsp;minutes'), ('30 to 120 minutes', '60 to 90 minutes'),
         ('Onsite, virtual or blended', 'Onsite, online or blended'),
         (f'>mauritius.knowlesti.com<', '>portugal.knowlesti.com<'),
         (f'{MU}/', f'{PT}/'),
         ('Mauritius', 'Portugal')]
for k, v in WORDS:
    assert k in out, k
    out = out.replace(k, v)
assert not re.search(r'(?i)mauriti|port louis|le morne|31355|2215|22378|22287', out), re.findall(r'(?i).{30}(?:mauriti|port louis).{30}', out)[:5]

# ---- 6 · colours: Mauritius -> Portugal (DESIGN.md VARS / GROUPS), tints recomputed
C = {
    # page variables
    '#07082C': '#0A1E3C', '#022754': '#053769', '#0A3A73': '#0F4B73', '#1554C9': '#1736A8', '#E0560A': '#E0601E',
    '#F85F07': '#F5914B', '#FCB441': '#E8A21A', '#FFF4DE': '#FFF5CD', '#4DE3DF': '#B9E1F5', '#00BFC6': '#14A3A0',
    '#EEFBFD': '#EBF5FF', '#F9FBFD': '#F6FAFC', '#F3F7FB': '#F1F6FB', '#E3F5FA': '#E0F1F7', '#D9DBE4': '#D7E3EC',
    '#1A1C2E': '#1C2434', '#4F5363': '#4B5466',
    # the 8 areas (the same groups, in the same order: Portugal's build-page.py GROUPS)
    '#1D5FD0': '#E8A21A', '#924FFB': '#14A3A0', '#2FA84F': '#E8571E', '#FE820F': '#1D4ED8', '#2B83F5': '#7C4DDB',
    '#FD337D': '#D63A7A', '#10B39A': '#0F4B73', '#F2A900': '#22A15A',
    # text-safe tones (profile grid, help cards: white text / icons on them, >= 4.5:1)
    '#0379A8': '#1736A8', '#6D28D9': '#6A3BCB', '#C2570A': '#B94A12', '#2F7D12': '#1C7A45', '#C8174A': '#B32D63',
    '#7533F0': '#0F7F7C', '#23913F': '#1C7A45', '#5B21B6': '#4F2BA0', '#C2410C': '#B94A12',
    # panels, rules, chips
    '#D3EEF3': '#D3E4F6', '#F6FCFE': '#F4F9FE', '#F1E4CA': '#EFDFC4', '#FFF8EC': '#FDF1DC', '#FFFCF6': '#FFFBF4',
    '#B9DDE8': '#C6DCEF', '#151A45': '#102A4C', '#0E3550': '#0F3F66',
}
KEEP = {'#FFFFFF', '#FFF', '#000', '#111', '#333', '#888', '#3D4A4F', '#E3E8F0', '#DDE3EC', '#C3CCDA', '#DCE6F5',
        '#B8C2D3', '#9FB3CF', '#DCE4F0', '#D92D20', '#E3E3E3', '#5A6271'}
# icon tints: mix(base, white, t) of a mapped base -> the same mix of its Portugal colour
used = {x.upper() for x in re.findall(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b', out)}
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
for u in sorted(used - set(C) - KEEP):
    best = None
    for base in list(C):
        for t in [x / 100 for x in range(5, 96)]:
            mx = ca.mix(base, '#FFFFFF', t).upper()
            dist = sum(abs(p - q) for p, q in zip(rgb(mx), rgb(u)))
            if best is None or dist < best[0]: best = (dist, base, t)
    dist, base, t = best
    assert dist <= 6, (u, best)
    C[u] = ca.mix(C[base], '#FFFFFF', t).upper()
    print(f'tint {u} = mix({base},{t:.2f}) -> {C[u]}')
left = used - set(C) - KEEP
assert not left, left
pat = re.compile('|'.join(sorted((re.escape(k) for k in C), key=len, reverse=True)) + r'(?![0-9a-fA-F])', re.I)
out = pat.sub(lambda mt: C[mt.group(0).upper()], out)
RGBA = {'7,8,44': '10,30,60', '2,39,84': '5,55,105', '77,227,223': '185,225,245', '0,191,198': '20,163,160',
        '21,84,201': '23,54,168'}
for k, v in RGBA.items(): out = out.replace(f'rgba({k},', f'rgba({v},')

open(W + 'pt-lunch.html', 'w').write(out)
print('talk links', n_talk, 'bytes', len(out))
print('colours now', collections.Counter(x.upper() for x in re.findall(r'#[0-9a-fA-F]{6}\b', out)).most_common(12))
