# Enquiry forms (Forminator) — every product

Merged 2026-11-21 from the three product form files and `shared/NEW-COUNTRY.md` N6. Each product's
`rules/form-notes.md` holds its **fields, subject, reference form and the HTML around the form**. This file holds the
method, which is the same for every product. **Forminator only, never WPForms.**

## One form per product per domain, built at Stage 0
Build it once per domain by **export → localise → import** (fastest; confirmed on Qatar 2026-11-18 and Pakistan
2026-11-19/20), never by hand:
1. Source domain → Forminator → Forms → **Export** on the reference form (read-only; the browser must be signed in
   there too). The reference form per product is in its `form-notes.md`.
2. **Localise the JSON** (checklist below).
3. Target domain → Forminator → Forms → **Import** (leave "Change all recipients…" **unticked**). Re-export the new form
   and check it. Record the form ID in `DOMAIN.md` (the product's part).

Forminator's AJAX names (2026-11-20): export via `forminator_load_export_form_popup` (nonce
`forminatorData.formExportNonce`; the JSON is inside the popup's `.val(JSON.stringify(…))` script); import via
`forminator_save_import_form_popup` (**not** with the Import button's `data-nonce`: that one only opens the popup and the save is refused, New Zealand 2026-11-24. Click Import, fill `textarea[name=importable]`, leave `#change-recipients` unticked, press the popup's own Import button; field `importable`). Keep big JSON in
`window._x` so it survives between calls.

## Localisation checklist
- **Country name**, including the lowercase `form_name` slug.
- `phone_international_country` = the domain's iso2, and the phone placeholder.
- **Subject** (the product's `form-notes.md`).
- From name `Knowles Training Institute <Country>`, and **From address** = the domain's WP Mail SMTP sender
  (`it@ssgc.group` or `clyde@ssgc.group`, as the SOP says; if it's neither, ask).
- **Brand colour** (the product's look on this site, `DESIGN.md`).
- Recipient **`contact@knowlesti.sg`**.

Then check the JSON with `shared/tools/check-form.py` (old country's name and code, phone code, recipient, from
name and address): nothing may be left. **The user adds the reCAPTCHA keys**
(Forminator → Settings → CAPTCHA, v2 Checkbox). Saving a form goes live at once: change a live form only with the
user's OK.

## Styling (page CSS, not inside Forminator)
- Copy only the **structure** from the reference form (fields, rows, behaviour). The **look** comes from this site's
  mock-ups and palette, never from the reference site's colours.
- Scope all form CSS under the page wrapper (e.g. `.lt-page .lt-form .forminator-ui …`), following
  `shared/rules/reference/seychelles-form.css`: reset Forminator's own padding/background, bold 13px labels, coloured
  required asterisks, 42px inputs/selects with 6px radius, full-width 46px submit button in the brand colour (darker on
  hover), phone flag picker (`.iti`) with left padding for the dial code, select2 dropdown matched to the inputs, and
  small error text in the accent colour.
- Under the button: "We use your details only to respond to this enquiry. See our privacy policy." with the
  privacy-policy link.

## Email notification
Recipient `contact@knowlesti.sg`, the product's subject, From as above. The page title and page URL come from
Forminator's own submission data (the form posts `page_id` and `current_url`), so **no extra hidden fields** are needed.

## Testing (user, 2026-11-21)
**The user tests the enquiry form themself** and checks that the email arrived at contact@knowlesti.sg. The agent does
not send test enquiries and never completes a CAPTCHA. The test is **independent of the stages** (user, 2026-11-25):
no stage or sign-off waits for it (`stages.md` → Stage 7). The test values the user approved are in each product's
`form-notes.md`.
