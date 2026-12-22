# Enquiry forms (every page that has one)

**Forminator only, never WPForms.** The user tests the form, outside the runs: the agent sends no test enquiry, ticks no
CAPTCHA, and no stage, log or report mentions the test. The page checks only confirm that form and CAPTCHA show.

## Our forms win
One form per product per domain, **made from the engine's master** (`shared/forms/`), never copied from a country's site. A
mock-up's fields, labels or layout never change it; the mock-up only gives the look of the card around it.

| Master | Fields, in order | Button |
|---|---|---|
| `lunch-talk.json` | Name · Email · Phone · Team Size (1-9 · 10-25 · 26-50 · Others) · *Team size (please specify)*, only for "Others" · Message · Consent · reCAPTCHA | Send Enquiry |
| `customized.json` | Name · Phone · Email · Company · Number of participants · Training needs · Consent · reCAPTCHA | Send My Enquiry |
| `course.json` | Name · Email · Phone · Number of participants · Training needs · Consent · reCAPTCHA (no Company) | Send My Enquiry |
| `mother.json` | Name · Email · Contact Number · Message · Consent · reCAPTCHA | Submit enquiry |

- Which master a product uses, the form's name and the email's subject: `product.json` → `enquiry`. No `enquiry` = no form.
- `shared/rules/reference/form-reference-*.png` show the first three. Settings and placeholders are in the masters: phone
  with flag and dial code (default country = the domain's), consent linked to the domain's privacy page, honeypot on, AJAX.
- **To change a form for future countries, edit the master.** Forms already live do not change by themselves.
- **Changing a live form's fields:** never in place. Make it again from the master, import it, swap the page's
  `[forminator_form id]` with `kti.edit`. **The old form is left alone:** don't delete it or offer to.

## Making it (Stage 0 · N6)
1. **Make:** `DOMAIN.md` needs *Form "From"* (the site's WP Mail SMTP sender: `it@ssgc.group` or `clyde@ssgc.group`; anything
   else: ask), *Phone default* and *Privacy · Terms*. Then
   `python3 -I shared/tools/make-form.py <product> "<Country>" --brand "#……" [--accent "#……"]`: the colours are for the
   notification email, from `P/DESIGN.md` or the mock-up. It stops when a value is missing and checks its own output.
2. **Import:** `python3 -I shared/tools/bridge.py send <file> --key form --site https://<host>`, open the printed URL, then
   `await kti.formImport('kti:form')`. In a hidden browser pane set a viewport first (1440 × 900) or the popup does not open.
3. **Check:** `await kti.formExport(<new ID>)` → `await kti.toDisk('form-back', window._formJson)` → `make-form.py` with the
   same options and `--compare shared/tools/.bridge/form-back.json`. It must say OK.
4. **Record** the ID in the product's part of `DOMAIN.md`.
5. **The user adds the reCAPTCHA keys** (Forminator → Settings → CAPTCHA, v2 Checkbox). The agent never enters keys. Saving
   a form goes live at once: change a live form only with the user's OK.

**The notification email** goes to `contact@knowlesti.sg` with the master's own body: the domain's name, one row per field, the
page link. Never Forminator's bare `{all_fields}` list. If only the email body is wrong, edit it in place (Email
Notifications → *Code* tab), then export and check: no new form, no shortcode swap.

## Around the form (page HTML and CSS)
- Scope all form CSS under the page wrapper. `shared/rules/reference/lunch-talk-form.css` is a worked example: Forminator's
  padding and background reset, bold 13px labels, 6px radius, a full-width submit button in the brand colour, the phone
  flag picker, select2 matched to the inputs.
- **Beside the form card:** a solid panel in the brand's deep colour, no big photo, its content centred on the form's height, its copy
  from the mock-up; the form side on a plain tint. In the card: small label "Enquiry Form" · heading · "We reply within one
  working day." · the form. A product's guide may set its own.
- Under the button: "We use your details only to respond to this enquiry. See our privacy policy." (no link while the site has
  no privacy page).
- **No character counter:** hide `.forminator-description>span[data-limit]`; the limit itself stays.
- **Name and Email side by side** from a form card of 420px. Forminator stacks them under about 600px, so override it:
  `@container <form> (min-width:420px){… .forminator-row:has(>.forminator-field-name){display:flex!important;gap:16px;margin-left:0!important;margin-right:0!important} … >.forminator-col{flex:1 1 0!important;min-width:0;width:auto!important;max-width:none!important;padding:0!important;margin-bottom:0!important}}`
- **Measure the form card on a fresh load at each width** (`kti.layoutAt`): Forminator picks its column layout when it loads,
  so a resized tab shows the wrong height. Then level it with its side column (U28).
- **The dial code on the number's baseline:** add `shared/tools/dial-code.html` with the page's prefix. It draws the code as an
  input so both round alike at every zoom. Where the page's form CSS differs, also set the copy's left and right padding
  to 0 with `!important`, and copy font, line box, padding and height from the number field at each fit.
