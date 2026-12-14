# Greece · Corporate mother page · review notes

## Tweaks 1 · Greek icons, icons on the catalogue cards, compare heads, the Greek key, a new hero photo (2026-12-14, session *MP Corporate Training · Tweaks 1*)
User: *"Use Greek-inspired SVG icons we made · Find a way to include our Greek SVG icons to the mc-catalogue cards ·
klw-ccards in mc-compare must have their headers wrap to 2 lines only. · Each section must have their top decorative design
except for hero · Use a different hero image because Lunch Talk Topics already use it"*. Saved on **draft 9656** (whole
builds, `kti.elPut` + flush): 358f4dcb → cea8fe15 → dafd24c9 → **64cb5fa4a02b045b**. Live hub 47 untouched.
`kti.layoutAt` (preview, signed in) **clean** at 320 / 375 / 768 / 1440 / 1920; `kti.check`: one H1, 10 FAQs closed, no
form, 2 stand-ins, og image = the new hero (the burst's 522s on course links rechecked: 200).

1. **Greek icons:** every content icon is from the Greek set (`kti_greek.py`, set 5): the leadership page's subject table,
   now shared as `kti_greek.SUBJECT`, + five of this page's own (tools → lever, rocket → phoenix, scales → ostrakon,
   coins → drachma, cap → lyre); the compare rows' and other small glyphs as one-colour Greek icons (`gr-mini`).
2. **Catalogue cards:** each card shows its category's Greek icon on the category's tinted tile between the number and
   the name; 14 category icons, all different (krepis, dialogue, dexiosis, winged sandal, wax tablet, laurel, torch,
   salpinx, meander tile, bronze mirror, labyrinth, caduceus, Corinthian helmet, trireme), also on the category buttons.
   The tiles are drawn once in a hidden sprite and used 280 times (inline: ~+400 KB; this way the page is 763 KB). The
   script switches a card's tile with its category label (Project Management Skills: Leadership tile under Leadership,
   Organisational tile under Organisational Skills). The card label shows the category's short name (the tile took its
   room: "Facilitation, Teaching & Lea…" was cut). Phones (≤420px): a 22px tile beside the label and the name at full
   width; below 340px the name at 15.5px. Measured over all 280 cards: no name cut at 375–1920; at 320 the same 2 as before
   the round (Dealing with Sexual Harassment in the Workplace, Intercultural Communication Fundamentals: "…", full name in
   the link title).
3. **Compare heads:** the stylesheet's 180px measure broke "Delivering Service Excellence" into three lines; now 196px and
   clamped at two (Business Writing and Time Management one line, the other two two; the four heads one height).
4. **The Greek key on every section but the hero:** the leadership reference re-read from live 5705 (after its Tweaks 7;
   sha ffd6fd0b34603f4d), which carries that rule. It also brought the leadership §2 rule (text = cards' height), which
   left 48px empty in this page's capability cards at 1440+: undone here (`OWN`).
5. **Hero photo:** 7059 was 7052 re-uploaded, and the lunch hub shows 7052 → **7054** `corporate-skills-at-work-greece.webp`
   (1600 × 900, a Greek office team at work; on none of the site's public pages).

- **Learned / written down:** the stand-in must not be a picture another page shows, checked by picture not ID →
  `shared/rules/layout-rules.md` (Image slots); the shared subject → Greek table → `kti_greek.SUBJECT` and
  `shared/rules/svg-style-guide.md` (set 5); this page's look → `DESIGN.md`. One-off otherwise.

**Follow-up (same session):** *"Any redirections should open to a new tab."* The five Contact buttons (Help me choose a course, Get a recommendation ×2, Discuss your use cases, Help me choose a format) opened in the same tab, as on the leadership page; now every one of the 319 links to other pages opens in a new tab, and the 4 same-page jumps stay. Saved 64cb5fa4 → **322a35ec474e5467**. The rule (D5) now names the Contact page. The live leadership page 5705 still has 2 Contact links in the same tab.

**Still open** (defaults in use): none from this round. The 2 course names cut at 320px (as before) stay unless you want
a third line on phones.
