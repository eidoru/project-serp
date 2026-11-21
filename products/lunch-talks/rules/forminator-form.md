# Lunch Talk Enquiry Form (Forminator) — reusable on every domain

Sources (2026-11-18):
- **Live reference to follow (user's choice):** the Seychelles form, Forminator form ID 12274, on
  https://seychelles.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-seychelles/
  Its form-specific CSS is saved as `rules/reference/seychelles-form.css`.
- `rules/reference/lunch-talk-form-sample.png`: the SOP sample of how the form looks
- `rules/reference/lunch-talk-email-sample.png`: how the notification email looks
- SOP *Step 1: Forms*

Build it once per domain in Forminator, **localised**: country name, phone default country, and
colour palette (sample green / Seychelles coral → the domain's brand colour, e.g. Qatar maroon).

SOP kickoff line (for build sessions): *"The Forminator plugin has been installed and activated.
Make use of that plugin to recreate this form locally in this domain. Make sure that the form is
localised to the domain's country, this includes the color palette of the form, etc."*

## Fastest way to build it (confirmed on Qatar, 2026-11-18)
Forminator → Forms → **Export** on the Seychelles form 12274 (the agent's browser must be signed in to Seychelles
too) gives the JSON. Localise it (formName/form_name, `phone_international_country`, email colours, subject,
from-name, from-email) and paste it into the target domain's Forminator → Forms → **Import** (leave "Change all
recipients…" unticked). Then re-export the new form to verify. Qatar result: form 90291.

## Fields (exactly as on Seychelles, in this order)
| Row | Label | Forminator field | Required | Settings |
|---|---|---|---|---|
| 1 | Name | Name (`name-1`) | ✓ | Placeholder "Your full name" |
| 1 | Email | Email (`email-1`) | ✓ | Placeholder "name@company.com" |
| 2 | Phone | Phone (`phone-1`) | ✓ | Validation **International**, national mode off, flag + dial-code picker, **default country = the domain's** (Seychelles `sc` +248 → Qatar `qa` +974) |
| 2 | Team Size | Select (`select-1`) | ✓ | Placeholder "Select team size". Options **1-9 · 10-25 · 26-50 · Others** |
| 3 | Team size (please specify) | Text (`text-1`) | ✓ when shown | Placeholder "e.g. 80 participants". **Visibility: show only if Team Size is "Others"** |
| 4 | Message | Textarea (`textarea-1`), full width | ✓ | Placeholder "Tell us about your goals, topics of interest, or any specific requests..." · min height 140px |
| 5 | Consent | GDPR/Consent (`consent-1`) | ✓ | "I agree that Knowles Training Institute may contact me about this enquiry." |
| 6 | — | reCAPTCHA (`captcha-1`) | ✓ | **v2 Checkbox**. Keys entered **by the user** (Forminator → Settings → CAPTCHA) |
| — | — | Submit button | | Text **"Send Enquiry"** |

Form settings: design style **Default**, colours **Theme**, submission by **AJAX**, **honeypot
on** (Seychelles has it), no "edit form" link shown to visitors.
The page title and page URL in the email come from Forminator's built-in submission data
(the form already posts `page_id` and `current_url`), so **no extra hidden fields** are needed.

## Around the form (HTML in our page, not inside Forminator)
Seychelles wraps the shortcode in the page's own markup (`.sclt .ct-form`):
- Above: small label **"Enquiry Form"** + heading **"Tell us about your lunch talk."** (the sample image
  version: round chat-icon badge + "Tell Us About Your Lunch Talk" + a one-line intro).
- Below the button: "We use your details only to respond to this enquiry. See our
  [privacy policy]." (links to the domain's privacy page)
- Beside it: the **"We're here to help"** panel (delivery format · scheduling · customisation) and
  "Get in touch directly" (email + website), per the Lunch Talk checklist §13.

## Styling
- Copy only the **structure** from Seychelles (fields, rows, behaviour). The **look** comes from the
  domain's own templates and palette, never from Seychelles' colours.
- Scope all form CSS under our page wrapper, e.g. `.lt-page .lt-form .forminator-ui …`, following
  `reference/seychelles-form.css`: reset Forminator's own padding/background, bold 13px labels,
  coloured required asterisks, 42px inputs/selects with 6px radius, full-width 46px submit button in the
  brand colour (darker on hover), phone flag picker (`.iti`) with left padding for the dial code,
  select2 dropdown matched to the inputs, and small error text in the accent colour.
- Swap the Seychelles colour vars (`--navy`, `--coral`, `--coral2`, `--ink`, `--mut`) for the domain's
  palette.

## Email notification (Forminator → Email Notifications → Admin email)
- **Recipient:** `contact@knowlesti.sg`
- **Subject:** `New Lunch Talks Enquiry in <Country>`
- **From name:** `Knowles Training Institute <Country>` (Qatar: `Knowles Training Institute Qatar`)
- **From address:** `it@ssgc.group` **or** `clyde@ssgc.group`, as the SOP says (user, 2026-11-18).
  At build time, use whichever of the two the domain's **WP Mail SMTP** is set to send from (WP Mail
  SMTP can force the From address anyway). If it's neither, ask.
- **Body (HTML), like the email sample:** beige outer background · white card with a **thick top
  border in the brand colour** · small letter-spaced **KNOWLES TRAINING INSTITUTE <COUNTRY>**
  (accent colour) · title **Lunch Talks Enquiry** · thin accent divider · then rows with a bold label
  over the value and light dividers between them:
  1. **Lunch Talk Page:** {page title} (inline, at the top)
  2. Name · Email (mailto link) · Phone · Team Size · Team size (please specify) (only when filled) ·
     Message · Consent (the consent sentence)
  3. **Page Link:** {page URL} (link)

## Testing (the user approved these values, 2026-11-18)
| Field | Value |
|---|---|
| Name | John Doe |
| Email | adrian.gerbise@gmail.com |
| Phone | +63 9602074809 |
| Team Size | 1-9 (test "Others" + "5" too, to check the conditional field) |
| Message | Testing |
| Consent | ticked |

*Company: Test Company* and *Number of participants: 5* belong to the other forms (Customised
Training / Individual Course). Lunch Talks has no Company field.
**The user ticks the reCAPTCHA**, since Claude never completes CAPTCHAs. Then the user checks that the email
arrived at contact@knowlesti.sg and matches the sample.
