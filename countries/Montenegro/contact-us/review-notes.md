# Montenegro · Contact Us page · review notes

## Tweaks 1 (2026-12-08)
User: *"Please fix the email response for the enquiry form. Make sure its design is similar to the ones we have in other
webpages. Don't change the form details, just the email response"* (the test email showed Forminator's numbered
`{all_fields}` list and "Sent from: …/contact/").

1. **Email response** — form **6619** (Montenegro: Contact Us Enquiry), notification *Admin Email*: the body is now the
   site's house email, copied from Montenegro's Customized form 5939: background #e6f3f1, white 600px card with a 4px
   #c5352d top rule, eyebrow "KNOWLES TRAINING INSTITUTE MONTENEGRO" (#0e8288), title "Contact Us Enquiry" (#1b3354,
   teal underline), then one row each: Page ({embed_title}) · Full Name · Email Address (mailto link) · Contact Number ·
   Company · Enquiry Type · Tell us briefly what you need help with · Consent ("I agree to be contacted about my
   enquiry.", the form's own line) · Page Link ({embed_url}). The labels are the form's own.
   - Unchanged: the 8 fields, subject `Contact Us enquiry (Montenegro): {select-1}`, recipient contact@knowlesti.sg,
     From "Knowles Training Institute Montenegro" <it@ssgc.group>, Reply-To {email-1}.
   - Edited in place (Forminator → form → Email Notifications → Admin Email → Code tab → Publish Changes), not by a new
     imported form: only the email changed, so the page keeps form 6619 and its entries. Re-export: 1 notification,
     body 3,016 characters (TinyMCE added `<tbody>` only), no `{all_fields}`; export sha d5e12700ef4b8332.
   - The page itself was not touched.

2. **Follow-up: the country prefix on Contact Number** (user: *"the Contact Number field does not have the country
   specific prefix as seen in other forms of this nature"*). A field change, so by the rule (`shared/rules/forms.md` →
   Changing a live form): 6619 exported → field `text-2` (text) replaced in place in the order by `phone-1` (Phone,
   International validation, default country `me`, placeholder "67 123 456" as the Customized form 5939, label and
   required message kept) → the email's Contact Number row now `{phone-1}` → imported as **6640** (same name), re-export
   identical but for Forminator's own bookkeeping. 6619 stays in Forminator untouched (its entries too).
   - Live page **62** backed up first (`live-page.html`, rawSha c7e5ecf1e534ce63), then one REST save:
     `[forminator_form id="6619"]` → `6640`, and after the error-message rule the Customized page's phone-picker CSS
     under `.meu .ct-form` (`.iti` block, flag button no background, dial code ink 15.5px, number padded 92px) → rawSha
     **7ed146cd49b2ee93**, read back identical.
   - Checked live: flag ME, +382, the field as wide and tall as Email (296×49 at 1440, 287×49 at 375), dial code centred
     on the number, reCAPTCHA shows, no sideways scroll at 375.
3. **Follow-up 2: "Edit form" under the form** (user: *"Why is there an 'Edit form' at the bottom?"* → *"Hide it"*).
   Forminator's link to the form editor, shown only to signed-in users who can edit forms (a signed-out fetch of
   `/contact/` has none). Hidden on page 62 with one rule after the phone-picker CSS:
   `.meu .ct-form .forminator-edit-module{display:none!important}` → rawSha **606f547882f65abb**; checked signed in.
   One-off for this page (say "rule" to hide it on every form).
4. **Follow-up 3: the "SENDING" text** (user: *"When submitting an enquiry, it inserts a plain text 'SENDING'. Please
   make sure this has a design."*). Form 6640 has Forminator's submission indicator on (`has_loader`, label "Sending";
   the Customized form 5939 has it off): during a send Forminator writes `<p>Sending</p>` into the response box above the
   fields (`.forminator-response-message.forminator-loading.forminator-show`) and disables the button
   (`.forminator-button-onload`); the page had no style for either. The form is unchanged; page CSS added after the
   edit-link rule: the box → a flex panel, background `--pale`, 1px `--line` border, 4px `--teal` left edge, an 18px
   teal ring spinner, the text Inter 600 15px navy, no capitals, followed by " your enquiry…" (CSS `::after`) → *Sending your
   enquiry…*; the button while sending → 85% opacity, `cursor: progress`, a 16px white ring spinner before its label;
   one `@keyframes meu-spin` (slower under reduced motion). rawSha **62b76e2ae135182b**. Checked on the live page by
   adding the two classes in the browser (no enquiry sent): panel, both spinners and the text render from the saved CSS.
