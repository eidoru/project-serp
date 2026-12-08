# Global Footer (every product)

Source: the user's reference image, 2026-11-18 → `shared/rules/reference/global-footer-qatar.png`.
This footer is used on **every Lunch Talk page, on every domain**, and on the Customized and course pages too
(their checklists and job guides). Only the **localised** items
change per domain (marked 🌐 below; the values go in `countries/<Country>/DOMAIN.md`).

## Layout
- White background. **4 columns** separated by thin light-grey vertical dividers. Generous padding.
- Column headings: dark navy, bold sans-serif, around 18px. Link and body text: grey, regular, around 15px,
  with comfortable line spacing.
- Accent colour (icons, social buttons, "→" links): the domain's brand colour (Qatar: maroon).
- Mobile: columns stack (1 column at phone width, 2×2 at tablet), and the dividers become horizontal.

## Column 1 — Brand
- Logo: Knowles globe mark + **KNOWLES** (navy, bold) + **TRAINING INSTITUTE 🌐QATAR**
  (small caps, letter-spaced, accent colour).
- Text: "Empowering organisations in 🌐Qatar with world-class corporate training solutions that
  build skills, drive performance and support business growth."
- **Follow Us** (heading) + 2 social buttons: **LinkedIn**, **Facebook**, as white glyphs on
  accent-colour rounded squares. 🌐 Each domain's social URLs.

## Column 2 — Quick Links
Home · Corporate Training Courses · Lunch Talks · Customized Training · About Us · Contact Us
(🌐 all link to pages on the current domain)

Customized Training is left out by `kti_starter.site_footer` while that page is unpublished; a builder can link it anyway
with `site_footer(..., customized=URL)` when the user asks (Belize course page, 2026-11-27: a 404 until published).

## Column 3 — Course Categories
Leadership Training · Communication Skills · Customer Service · Soft Skills · Problem Solving ·
Teamwork and Collaboration · Personal Development · Conflict Resolution
+ **View All Categories →** (bold, accent colour). 🌐 Category URLs are on the current domain.

## Column 4 — Contact Us (each line has an accent-colour icon on the left)
- ✉ `contact@knowlesti.sg` (same on every domain, `mailto:` link)
- 🌐 globe icon → **domain link**: `qatar.knowlesti.com` on Qatar, and each domain's own host elsewhere
- 📍 "Training delivered across 🌐Qatar, onsite or online"
- 🕒 "We reply in less than 1 working day"
- **Send an Enquiry →** (bold, accent colour)

## Bottom row — copyright bar (user, 2026-11-23: "don't forget to add the copyright at the bottom of the global footer")
- Under the 4 columns, full width, a thin light-grey line above it, centred grey text (~14px):
  **© 2026–2027 Knowles Training Institute 🌐<Country>. All rights reserved.**
- **The line spans the whole footer**, edge to edge, not just the content column (user, 2026-11-24, NZ Lunch Talk): put the
  bar outside the footer's inner wrap and give it the wrap's side padding for the text. Older pages: fix it at their next
  tweak round.
- Year: **`2026–2027` on every page, every product, every domain**, never a single year (user, 2026-11-24; first on Pakistan, 2026-11-20).
  `check-page.py` fails without it; keep it until the user changes the range here. Pages built before 2026-11-23 may lack it (Qatar Lunch Talk):
  add it at their next tweak round.

## Localisation checklist per domain
Country name (4 places: logo line, description, "delivered across", © line) · domain link text + URL ·
all Quick Link / Category / "View All" URLs · LinkedIn + Facebook URLs · "Send an Enquiry" target ·
accent colour.

## Behaviour
- Links to other pages open in a new tab (design rule D5). "Send an Enquiry" opens in the same tab if it
  jumps to the form on the same page.
- Icons are inline SVG. No images except the logo (use the site's existing logo file if one is in the
  Media Library. Otherwise it's a placeholder until the user provides one).

## Placement (user, 2026-11-18)
- **Its class names are reserved** (2026-11-26, Belize course page): `x-footer`, `x-fgrid`, `x-fcol`, `x-fcontact`, `x-flogo`,
  `x-follow`, `x-social`, `x-more`, `x-fbar` (`kti_starter.footer` / `footer_css`). A section that reuses one (e.g. a
  table column called `ctc-fcol`) takes the footer's padding and borders, and the footer takes the section's.
- **Build it inside each page's HTML** (every product), as the last block after the enquiry form section. The starter
  builders draw it from one shared function (`kti_starter.footer`), localised from `DOMAIN.md`.
  Don't touch the site-wide Avada footer.
- **Hide the theme footer on every Lunch Talk page** (user, 2026-11-18: "I only want the new footer to be seen").
  This is a standing instruction, so don't ask again. Do it two ways:
  1. Avada page options → Footer: **Display Widgets Areas = No**, **Display Copyright Area = No** (`kti.options()`, set
     once at Stage 2).
  2. One CSS line in the page block (in the starter's base CSS), so the page is right even if an option is lost:
     `body:has(.lt-page) .fusion-footer{display:none!important}`.
  The theme's copyright bar (legal links) goes with it. The in-page footer is the only footer on the page.

- **A site whose own footer is not the global one** (user, 2026-12-08, Mauritius lunch mother page: *"Apply the global
  KTI footer. If the live domain does not have it, import it from the other domain"*): Elementor sites whose theme footer
  already is the global KTI footer (Nigeria) use it (`data-site-footer`, no in-page footer). Where it is not (Mauritius:
  one © line), the page carries the global footer itself (`kti_starter.site_footer` in the page's last widget) and hides
  the theme's footer on that page only (Astra: `body:has(.<x>-page) #colophon{display:none!important}`). Never change the
  site-wide footer for one page: it changes every live page of the domain (ask the user first).
- Note: on Seychelles the footer is a site-wide footer widget (not in the page), titled "Popular
  Courses" with a copyright bar. **For our builds, follow this file** (in-page, "Course Categories").

## "Send an Enquiry →" target
- Goes to the domain's **Contact page** (`https://<domain>/contact/`), as on the Seychelles reference
  page (inferred from Seychelles, 2026-11-18). Like other page links, it opens in a new tab (D5).
