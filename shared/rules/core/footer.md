# The global footer (every page)

`kti_starter.footer` draws it from `DOMAIN.md`; `shared/rules/reference/footer.png` shows it. Only the localised items
(🌐) change per domain.

## Layout
White background, **4 columns** with thin light-grey dividers. Headings dark navy, bold, ~18px; text and links grey, ~15px;
icons, social buttons and "→" links in the domain's accent colour. 2×2 on tablets, one column on phones.

| Column | Holds |
|---|---|
| 1 · Brand | globe mark + **KNOWLES** + **TRAINING INSTITUTE 🌐[COUNTRY]** · "Empowering organisations in 🌐[Country] with world-class corporate training solutions that build skills, drive performance and support business growth." · **Follow Us:** 🌐 LinkedIn, Facebook |
| 2 · Quick Links | Home · Corporate Training Courses · Lunch Talks · Customized Training · About Us · Contact Us (🌐 this domain's pages; Customized Training is left out while that page is unpublished, unless the user asks: `customized=URL`) |
| 3 · Course Categories | Leadership Training · Communication Skills · Customer Service · Soft Skills · Problem Solving · Teamwork and Collaboration · Personal Development · Conflict Resolution · **View All Categories →** (🌐) |
| 4 · Contact Us | ✉ `contact@knowlesti.sg` · 🌐 the domain's own host · 📍 "Training delivered across 🌐[Country], onsite or online" · 🕒 "We reply in less than 1 working day" · **Send an Enquiry →** |

"Send an Enquiry" opens the domain's **Contact page** in a new tab (D5). Icons are inline SVG; the logo is the site's own file.

## Bottom row: the copyright bar
**© 2026–2027 Knowles Training Institute 🌐[Country]. All rights reserved.** Centred grey text, ~14px. Its line spans the
whole footer, edge to edge: the bar sits outside the inner wrap. The year range is the same on every page (`check-page.py`
fails without it): change it there and here.

## Placement
- **In the page**, as its last block after the enquiry section, and the theme's own footer hidden **on that page only**.
- **A site whose own footer already is the global KTI footer** uses that one: `data-site-footer` on the wrapper, no footer in
  the page. Is it something else (a single © line)? Then the page carries ours (`kti_starter.site_footer` in its last
  widget) and hides the theme's.
- **Never change a site-wide footer** for one page: ask the user first.
- Reserved class names: `x-footer`, `x-fgrid`, `x-fcol`, `x-fcontact`, `x-flogo`, `x-follow`, `x-social`, `x-more`, `x-fbar`.
