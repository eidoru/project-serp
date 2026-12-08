# Montenegro · Contact Us page · audit log

One row per action (`shared/PIPELINE.md` → The audit log). The Contact page (`/contact/`, Forminator form **6619**
"Montenegro: Contact Us Enquiry") was built outside this project (no Stage 0–2 files here; a "BACKUP 7 Dec 2026:
Contact" draft, page 6638, sits on the site). `countries/Montenegro/DOMAIN.md` does not exist yet.

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-12-08 | 3 | Tweaks 1: form 6619's Admin Email body `{all_fields}` + "Sent from" → the site's house HTML email (as Customized form 5939: teal eyebrow, navy title, red top rule, one row per field, Page and Page Link); edited in place (Email Notifications → Code), fields, subject, recipient, sender unchanged; re-export checked (1 notification, no `{all_fields}`); page not touched | live (form) |
| 2 | 2026-12-08 | 3 | Tweaks 1 follow-up: page 62 backed up → `live-page.html` (rawSha c7e5ecf1e534ce63); Contact Number text field → Phone field (international, ME, +382, "67 123 456"): 6619 exported, `text-2` → `phone-1` (email row too), imported as form **6640**, re-export matches; page 62: shortcode 6619 → 6640 + 4 `.iti` CSS rules (as the Customized page) → rawSha 7ed146cd49b2ee93; checked at 1440 and 375 | live |
| 3 | 2026-12-08 | 3 | Tweaks 1 follow-up 2 (user: "Hide it"): Forminator's signed-in-only "Edit form" link hidden on page 62 (`.meu .ct-form .forminator-edit-module{display:none!important}`) → rawSha 606f547882f65abb; checked signed in: hidden, form and button show | live |
| 4 | 2026-12-08 | 3 | Tweaks 1 follow-up 3: the plain "SENDING" while a form sends (Forminator's indicator, `<p>Sending</p>` in the response box) → styled loading panel + button spinner, page CSS only → rawSha 62b76e2ae135182b; checked live (state simulated, no enquiry sent) | live |
