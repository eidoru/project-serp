# Customized Training Enquiry Form (Forminator)

**Reference (user, 2026-11-19): the form on https://nigeria.knowlesti.com/customized-corporate-training-in-nigeria/**
(Nigeria Forminator form **8531** "Customized Training Enquiry (Nigeria)"). This replaces the template's own form
fields (first/last name, work email, optional goals), which were used for a few hours on Pakistan and dropped.
The method (export → localise → import, styling, testing) is in `shared/rules/forminator-form.md`.

**Kept over the checklist (user, 2026-11-19):** the checklist (§4) asks for the SG enquiry form layout with a
"Training topic or course title" field. The user decided to **keep the Nigeria form** on every Customized page.
The privacy-policy link sits in the note under the form ("We use your details only… See our privacy policy.").

## Fastest way to build it (confirmed on Pakistan, 2026-11-19 → form 84407)
1. Nigeria wp-admin → Forminator → Forms → **Export** on 8531 (read-only; the built-in browser is signed in there).
2. Localise the JSON: `Nigeria`/`nigeria` → country (watch the lowercase `form_name` slug), `phone_international_country`
   → the domain's code, phone placeholder, `form-email` → the domain's WP Mail SMTP sender, brand colour `#0f6b4f` → the
   domain's primary. Check no `nigeria`/`"ng"` is left.
3. Target domain → Forminator → Forms → **Import** (leave "Change all recipients…" unticked). Note the new form ID.
   A later domain can export Pakistan **84407** instead (already localised once).

## Fields (exactly as on Nigeria, in this order)
| Row | Label | Forminator field | Required | Settings |
|---|---|---|---|---|
| 1 | Name | Name (`name-1`) | ✓ | Placeholder "Your full name" |
| 1 | Phone | Phone (`phone-1`) | ✓ | International, flag + dial code, **default = the domain's country** (Pakistan `pk` +92, placeholder "300 1234567") |
| 2 | Email | Email (`email-1`) | ✓ | Placeholder "name@company.com" |
| 2 | Company | Text (`text-1`) | ✓ | Placeholder "Your company name" |
| 3 | Number of participants | Number (`number-1`), full width | ✓ | Placeholder "e.g. 10" |
| 4 | Training needs | Textarea (`textarea-1`), full width | ✓ | "Tell us about the challenge, the skills you want to develop, or the outcomes you are looking for." (1000 chars) |
| 5 | Consent | Consent (`consent-1`) | ✓ | "I agree that Knowles Training Institute may contact me about this enquiry." |
| 6 | — | reCAPTCHA v2 Checkbox (`captcha-1`) | ✓ | Keys entered **by the user** only |
| — | — | Submit | | **"Send My Enquiry"** |

## Around the form (page HTML, as on Nigeria)
Inside the white form card: small label **ENQUIRY FORM** (short accent line before it) · H3 **"Tell us your training
requirements."** · "We reply within one working day." · the form · below it "We use your details only to respond to
this enquiry."

## Email notification (as on Nigeria, localised)
- Recipient `contact@knowlesti.sg` · Subject **`Customized Corporate Training Enquiry (<Country>)`**
- From name `Knowles Training Institute <Country>` · From address = the domain's WP Mail SMTP sender
  (Nigeria uses it@ssgc.group; Pakistan clyde@ssgc.group)
- Body: Nigeria's HTML email (brand label, title, rows: Page · Name · Phone · Email · Company · Number of participants ·
  Training needs · Page link), recoloured.

## Test values (Lunch Talks approved set + the Customized extras)
Name John Doe · Email adrian.gerbise@gmail.com · Phone +63 9602074809 · Company **Test Company** ·
Number of participants **5** · Training needs "Testing" · consent ticked. **The user sends the test enquiry themself** (2026-11-21).
