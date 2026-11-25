# Deviations from the Lunch Talks rules

Read this first. Anything **not** listed here follows `shared/rules/` unchanged.
Recorded 2026-11-19 from the user's kickoff for Pakistan.

| Topic | Lunch Talks rule | **Customized Training rule** |
|---|---|---|
| Content source | Staging post's content; template text ignored | **Template text is the content** (transcribe + correct, `content-rules.md`) |
| Page | Existing published staging post (ID per domain) | **New page created by Claude** at `post-new.php?post_type=page`, user guides |
| Saving | Preview Changes; user clicks Update | Page stays **Draft**: Claude uses **Save Draft** + preview. **Never Publish / Schedule / Visibility.** Once published by the user → Lunch Talks rule (Preview Changes, user Updates) |
| Backup before build | Back up the staging post | Nothing to back up on the first build; back up the saved draft before later overwrites |
| Local copy | `page-copy.html` | `page-copy.html` |
| CSS prefix / wrapper | `.lt-page`, `lt-` | `.ct-page`, `ct-` (section ids `ct-hero`, `ct-faq`…) so both page types can share a site |
| Checklist | `lunch-talk-checklist.md` (13 sections, SOP) | `customized-checklist.md` (**the user's 12-section checklist, 2026-11-19; it supersedes the template copy**) |
| Section order | Checklist order; FAQ → CTA → form (U8) | **Template order** (the form sits near the top; FAQ → CTA → footer) |
| Hero H1 | "[Topic] Lunch Talk in [Country]" | **"Customized Corporate Training in [Country]"** |
| Hero buttons (U11) | Request this lunch talk · Browse Lunch Talk Topics | **Primary → `#ct-enquire` (the page's form)** · secondary → the domain's corporate training courses page (new tab) |
| Hero facts | 5 Lunch Talk facts | 5 training-format facts (checklist §2) |
| Session formats / durations | 30–120 min cards | **None** (customized programs have no fixed durations) |
| §8 band → Customized page (U18) | Lunch Talks link to the Customized page | Not applicable (this *is* that page) |
| Related talks | 6 related talks | **Training topics** (7 tiles + "See all") → real category pages, or the course hub's category tab (`#tab-…` opens it) |
| FAQ | 10 (D7) | **Still exactly 10** (D7 wins over a template's 8): add the missing ones from KTI's published info |
| Testimonials | — | **3 real reviews word for word** with course, company and company logo, no date (user, 2026-11-25) (`content-rules.md` → Honesty) |
| Footer | `footer.md` global Lunch Talk footer | **Same global footer** (`shared/rules/footer.md`, as on Nigeria + Qatar), built in-page, localised, in the domain's accent colour; theme footer hidden (user, 2026-11-19: not the template's footer) |
| Form | Lunch Talk form (Name, Email, Phone, Team Size, Message) | **The Nigeria Customized form** (`forminator-form.md`): Name, Phone, Email, Company, Number of participants, Training needs (user, 2026-11-19: not the template's form fields) |
| Email subject | New Lunch Talks Enquiry in <Country> | **Customized Corporate Training Enquiry (<Country>)** (as on Nigeria) |
| Image file names | `<topic>-lunch-talk-<country>-<section>.webp` | `customized-corporate-training-<country>-<section>.webp` |
| Editor | Avada Builder Code Block | Avada Code Block **or** block-editor Custom HTML block, whichever the domain uses (DOMAIN.md) |
