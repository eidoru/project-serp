# Contact Us Page
| Field | Value |
|---|---|
| Status | not started |
| Page title (= H1) | Contact Knowles Training Institute <Country> |
| Live page URL | ← from the site menu's "Contact Us" link, after any redirect (`/contact/` or `/contact-us/`; on some sites `/contact/` redirects to an unrelated page) |
| Live post ID | ← the existing Contact page, look it up (Stage 0); never edited until the user says "push to live" |
| Live page builder | (Elementor / Avada Code Block / other; and the form it shows now, plugin + ID: it keeps working until the push) |
| Draft slug | ← `<live slug>-draft`, e.g. contact-draft (checked free at Stage 0) |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Contact form ID | (its own form, `make-form.py contact-page`: `shared/rules/core/forms.md`) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/contact-page/guide.md` hold unless a job command says otherwise; note any
other answer here with its date. The phone, office and hours shown come from the country part → *Contact details*.
