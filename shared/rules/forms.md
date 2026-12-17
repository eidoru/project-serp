# Enquiry forms (Forminator) — every product

Merged 2026-11-26 from `forminator-form.md` and the three products' `form-notes.md`. **Forminator only, never WPForms**
(company default: free, no paid fields).

## Our forms win (user, 2026-11-26)
Every page uses the forms we already use: **one form per product per domain, imported from our reference export**. A
mock-up's form fields, labels or layout never change it; where they differ, our form wins, unless the user asks for a
change. The mock-up only gives the look of the card around the form (colours, panel), always within this file.

| Product | Reference export (newest first) | Fields, in order | Button | Email subject |
|---|---|---|---|---|
| Lunch Talks | India **82478** (or Pakistan 84465; Qatar 90291 has the old consent line until it is fixed) | Name · Email (one row) · Phone · Team Size (1-9 · 10-25 · 26-50 · Others) (one row) · *Team size (please specify)*, shown only for "Others" · Message · Consent · reCAPTCHA | Send Enquiry | `New Lunch Talks Enquiry in <Country>` |
| Customized | Pakistan **84464** (Nigeria 8531 originally) | Name · Phone (one row) · Email · Company (one row) · Number of participants · Training needs (1000 chars) · Consent · reCAPTCHA | Send My Enquiry | `Customized Corporate Training Enquiry (<Country>)` |
| Contact page (2026-12-08) | a **copy of the domain's Customized form** (Pakistan **84464** when the domain has none), own name `Contact Us (<Country>)`; the About page has no form | as Customized | Send My Enquiry | `Contact Enquiry (<Country>)` |
| Courses | the **course form**: Taiwan **82783** (or India 82479; the user's reference, 2026-12-01, a Costa Rica course page: "this is what the form fields should look like for the course page") | Name · Email (one row) · Phone, flag + dial-code picker · Number of participants (one row) · Training needs · Consent · reCAPTCHA. **No Company field** | Send My Enquiry | `Corporate Training Course Enquiry (<Country>): {embed_title}` (the page title; the email's *Page* row shows it anyway) |

**The user's reference images** (2026-12-01, "Yes, fix all 15" for every domain): `shared/rules/reference/form-reference-course.png`,
`form-reference-customized.png`, `form-reference-lunch-talk.png`. Every live form matches them (Qatar's Lunch Talk form
90291 waits for a sign-in on that site).

Placeholders (Lunch Talks): "Your full name" · "name@company.com" · "Select team size" · "e.g. 80 participants" · "Tell
us about your goals, topics of interest, or any specific requests...". Customized and courses: "Your full name" · the
domain's phone example · "name@company.com" (on every domain, never a country ending such as .in or .co.nz) · "Your
company name" (Customized only) · "e.g. 10" · "Tell us about the challenge, the skills you want to develop, or the
outcomes you are looking for." Consent (all three products, user 2026-12-01): "I agree that Knowles Training Institute
may contact me about this enquiry, in line with the privacy policy." with "privacy policy" linked to the domain's
`/privacy-policy/` page (`target="_blank" rel="noopener"`); the email's Consent row says the same in plain text. Phone:
International validation, flag + dial-code picker, default country = the domain's. Form settings: design style Default,
colours Theme, AJAX submission, honeypot on, no "edit form" link for visitors.

**Changing a live form** (2026-12-01): never edit it in place. Export it, convert the JSON, import it as a new form,
check the re-export against the converted JSON, then swap the page's `[forminator_form id]` (and any CSS comment naming
the old ID) with `kti.edit`. The old form stays as it is (next paragraph). The converter for the consent line, the
email placeholder and the course layout is `shared/tools/form-fix.js` (how to use it: its header).

**Replaced forms are left alone** (user, Taiwan 2026-12-01: "I want the unused forms to be left alone"): when a page moves to another form, the old one stays in Forminator as it is. Don't delete it or offer to.

## Building it once per domain (Stage 0 · N6): export → localise → import
1. **Export** the reference form on its site (Forminator → Forms; read-only; the browser is signed in there too):
   `eval(localStorage.ktiTools); await kti.formExport(<ID>)` → `await kti.toDisk('form', window._formJson)` →
   `python3 -I shared/tools/bridge.py take form shared/tools/.bridge/form.json --sha …` (no retyping).
   Reference site not signed in? A checked localised copy of the same reference works as the source (Taiwan, 2026-12-01:
   Belize 84934, now 85063, then `check-form.py --old Belize --old-iso2 bz`).
2. **Localise** the JSON on disk: the country name (also the lowercase `form_name` slug) · `phone_international_country`
   = the domain's iso2 and the phone placeholder · the subject (table above) · From name `Knowles Training Institute
   <Country>` · From address = the domain's **WP Mail SMTP sender** (`it@ssgc.group` or `clyde@ssgc.group`; anything else:
   ask) · recipient `contact@knowlesti.sg` · the brand colour (`P/DESIGN.md`) · a course copy: form name
   `Course Enquiry (<Country>)`.
3. **Check** it: `python3 -I shared/tools/check-form.py form.json --country "<Country>" --iso2 xx --sender <sender>
   --old "<source country>" --old-iso2 yy` (nothing of the old country may be left).
4. **Import** on the target site (Forminator → Forms): send the file with the bridge (`--key form`), then
   `await kti.formImport('kti:form')` (it uses Forminator's own Import popup and leaves "Change all recipients…" unticked;
   its button's `data-nonce` only opens the popup, a direct AJAX save is refused: New Zealand, 2026-11-24). In a **hidden browser pane** the popup does not open from script (`kti.formImport`: "the Import popup did not open"): set a viewport first (`resize_window` 1440 × 900), then it opens (Austria, 2026-12-17). Re-export the
   new form and check it again. Record the form ID in the product's part of `DOMAIN.md`.
5. **The user adds the reCAPTCHA keys** (Forminator → Settings → CAPTCHA, v2 Checkbox; from the team's "Knowles Domains"
   sheet). The agent never enters keys. Saving a form goes live at once: change a live form only with the user's OK.

References (SOP *Step 1: Forms*, 2026-11-18): `shared/rules/reference/lunch-talk-form-sample.png` (how the form looks),
`lunch-talk-email-sample.png` (the notification email), `seychelles-form.css` (the live Seychelles form 12274's CSS).

## Around the form (page HTML and CSS, not inside Forminator)
- Copy only the form's **structure** from the reference; the **look** comes from this site's mock-ups and palette. Scope
  all form CSS under the page wrapper (`.lt-page .lt-form .forminator-ui …`), as `shared/rules/reference/seychelles-form.css`:
  reset Forminator's padding and background, bold 13px labels, coloured required asterisks, 42px inputs and selects with
  a 6px radius, a full-width 46px submit button in the brand colour (darker on hover), the phone flag picker (`.iti`)
  with left padding for the dial code, select2 matched to the inputs, small error text in the accent colour.
- **Phone dial code on the number's baseline** (user, 2026-12-03: a rule for new tasks; pages already built are not
  re-checked). Where the Phone field shows a separate dial code ("+234") beside the number, CSS alone cannot keep the two
  level: the number is an input's text and the code is plain text, which round to pixels differently, so at some zoom
  levels the code sits 1px high. Draw the code as an input too: a small page script puts a read-only, `aria-hidden`,
  `tabindex=-1`, unnamed `<input class="…-dial">` holding the dial code over Forminator's `.iti__selected-dial-code`
  (same font, line height and full field height as the number field, 1px transparent top/bottom border,
  `pointer-events:none`, below the dropdown's z-index), follows country changes (MutationObserver on the code), refits on
  load / resize / fonts ready, and only then makes Forminator's code transparent. Only the drawing changes: no field,
  label or order of any form. Working example: `countries/Nigeria/motherpages-leadership/build-page.py` (`ml-dial`,
  `mlDialInit`); measured level in 28/28 cases at 7 scales (Nigeria leadership Tweaks 7).
  Two more things (Seychelles corporate mother page, Tweaks 1, 2026-12-04, where the page's own form CSS differs): the
  script sets the copy's `padding-left` / `padding-right` to 0 inline with `!important` (the phone plugin pads every
  text input in the field by the flag's width: the copy's "+248" was pushed out of its box and vanished), and copies the
  number field's font, line box, padding and height from the field itself at each fit, so it matches at every width
  whatever the page's form CSS. Example: `countries/Seychelles/motherpages-corporate/build-page.py` (`mcDialInit`).
- **Forminator picks its own column layout, so measure the form card on a fresh load at the width** (Czech Republic lunch
  mother page, Tweaks 1, 2026-12-14). Forminator sets `forminator-size--small` from the form's width **when it loads**:
  wider forms show Name and Email side by side, narrower ones stack them (about 150px taller). A tab that was resized
  after loading keeps the old layout, so a height measured there can be 70px or more off (Czech: on the resized tab the
  form looked taller than its side card; on a fresh load at 1440 it was 70px shorter). Use `kti.layoutAt` (fresh frames)
  or reload at each width before evening out the form against its side card (`design-rules.md` U28); scope spacing
  changes to the width where the fields stack (`@container mltf (…)` on the page's form container).
- **Name and Email in one row, two columns** (user, 2026-12-14, Czech Republic lunch mother page, Tweaks 4: *"the Name
  and Email fields should be in one row, in two columns"*). Forminator's `forminator-size--small` stacks them in a form
  card under about 600px wide (Czech: 574px at 1440). Override it on the page whenever the form container is ≥420px:
  `@container <form container> (min-width:420px){… .forminator-row:has(>.forminator-field-name){display:flex!important;gap:16px;margin-left:0!important;margin-right:0!important} … >.forminator-col{flex:1 1 0!important;min-width:0;width:auto!important;max-width:none!important;padding:0!important;margin-bottom:0!important}}`;
  phones keep them stacked. Then check the form card is still level with its side card (U28).
- Under the button: "We use your details only to respond to this enquiry. See our privacy policy." (link to the privacy
  page; leave the link out while the site has none).
- **Lunch Talks** (§13): label "Enquiry Form" + "Tell us about your lunch talk." · the "We're here to help" panel
  (delivery format, scheduling, customisation; the first thing dropped when the side outgrows the form, `design-rules.md`
  U28) and "Get in touch directly" (email + website) beside it · the Message box
  at least 140px tall, not stretched to fill the card · the reCAPTCHA above the full-width Send button, never beside it
  (user, India, 2026-11-25).
- **Customized** (§4): inside the white card: small label ENQUIRY FORM (short accent line before it) · H3 "Tell us your
  training requirements." · "We reply within one working day." · the form. Beside it the Nigeria-style solid panel,
  vertically centred on the form, with the template's copy.
- **Courses** (§28): the heading + intro (fixed) and a contact panel with the domain's Contact Us details (office,
  `contact@knowlesti.sg`, phone, hours with time zone) beside the card; the card as Customized. **No character counter**
  (user, 2026-11-20): the page CSS hides Forminator's "0 / 1000" (`.forminator-description>span[data-limit]`); the limit
  itself stays (changing the form would go live).
- The email: recipient `contact@knowlesti.sg`, the subject above, the brand-coloured HTML body of the reference form
  (label, title, one row per field, the page title and page link). Forminator posts `page_id` and `current_url` itself, so
  no hidden fields are needed.
  **Never Forminator's bare `{all_fields}`** (user, Montenegro Contact page, 2026-12-08: the numbered list "currently
  looks like" this, "make sure its design is similar to the ones we have in other webpages"): a form found with it gets
  the domain's own house body (copy the colours from that domain's Customized form) with one row per field, the form's own
  labels. **Only the email body changes → edit it in place** (form → Email Notifications → the notification → *Code* tab →
  paste → Publish Changes; the fields, subject, recipient and sender stay), then re-export and check: no new form, no
  shortcode swap ("Changing a live form" above is for field changes).

## Testing
**The user tests the enquiry form, outside the runs** (user, 2026-11-26). The agent sends no test enquiry, never ticks a
CAPTCHA, and no stage, audit row or report waits for, asks about or mentions the test. The page checks only confirm that
the form and its CAPTCHA show.
