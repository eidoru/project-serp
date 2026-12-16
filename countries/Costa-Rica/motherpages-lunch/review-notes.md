# Costa Rica · Lunch mother page · review notes

## Stage 2 · Build (2026-12-16) · draft 11262, sha 1b0b5f9e22c29b8e
Layout **A** (section map question 1): Czech Republic live 86 (sha b9fb3f3140bb2f77, `shared/tools/.bridge/work/cz-lunch-86.html`)
converted by `from-czech.py` (Greece's converter as the model): Costa Rica's 232 talk links matched by name
(`talk-catalogue.md`), the Customized page and the site link, stand-ins 8211 (hero) / 8202 (facts backdrop), form
**11249**, the approved words (section map), Plus Jakarta Sans 800 headings, the mock-ups' palette (`DESIGN.md` → Build
values; Czech slots `red` = royal blue, the tagline and "in Costa Rica" light orange `#FFA54D`, a navy search button and
form submit), SVG Style D library icons per area (helm, chat, clock, briefcase, bulb, heart, org-chart, handshake),
Greece's Tweaks 1 follow-ups (flat hero icon squares, the light library search card with no count, no decoration on the
side card's top or under the library H2) and the forms.md Name + Email row (Czech Tweaks 4, saved there after live 86).
No Costa Rican layer (question 2): the Czech tricolour edges are gone; the side card's navy foot keeps a 3px line in the
mock-up's growth-bar colours.

Checks: `check-page.py` OK (form 11249, site footer, `data-faq="0"`, 2 stand-ins) · `kti.elCreate` then one re-paste
`kti.elPut` (no tweaks yet), both flushed, lint OK · Yoast title, description (132), keyphrase, breadcrumb
(`kti.seoMeta`) · `kti.report` signed in: 1 H1, no FAQ, only contact@knowlesti.sg, og image = the hero · `layoutAt`
clean at 320 / 375 / 768 / 1440 / 1920 (no sideways scroll, spill, out-of-box, dead space; form level with its side
card; library filter sizes even; no broken images on a calm run: a run during the link burst counted the backdrop
broken, it answers 200) · talk links: see the audit row.

### Each section against its mock-up slice
| Section | Mock-up | Verdict |
|---|---|---|
| Hero | T1 s01 | **matches**: pill, H1 with "in Costa Rica" on the second line in light orange, the orange tagline, intro, search, two buttons, photo right the full hero height. **Differs on purpose:** "Request a Proposal" for "Download Topic List" (question 5); the meta line (layout A) |
| Area tiles | T1 s02 | **differs on purpose**: 8 glass tiles inside the navy hero (layout A, the user's 8 areas) for the mock-up's 17 tiles on white |
| Library | T1 s03 | **differs on purpose**: the family catalogue (4 / 2 / 1 columns of fixed cards, chips, numbered pages) for the mock-up's area cards with 5 talks; the coloured card edges kept as each card's area colour |
| Help cards | T2 s01 | **matches**: 3 cards with the mock-up's lines, the centred royal-blue "Explore Customised Training" button. Layout A's per-card links kept ("Get a recommendation", "Plan a session") |
| Facts | T2 s02 | **differs on purpose**: layout A's navy band (Arenal backdrop BG-02) with the facts list and the 8 area rows for the mock-up's 7-item strip; figures only the published ones (60–90 minutes, 35 locations, reply within 1 working day for "500+ organisations trained") |
| Get in Touch | T2 s03 | **matches** in structure: form left (our form 11249: Name · Email · Contact Number · Message · Consent · reCAPTCHA, navy submit), side card right with phone / email / website and next steps. **Differs on purpose:** the signed-off side card for the mock-up's badges, KTI mark and growth chart |
| Footer | — | the site's own global KTI footer (`data-site-footer`) |

### Still open (each with its default)
1. Stand-ins until Stage 4: hero 8211, facts backdrop 8202 (section map → Photo slots).
2. "Download Topic List": dropped; returns if a PDF is supplied (section map question 5).
3. The side card's navy foot: a 3px blue · teal · orange line, not the mock-up's growth-bar chart (default: the line).
