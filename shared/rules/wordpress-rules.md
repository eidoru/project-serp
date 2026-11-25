# WordPress Rules — Making the HTML Work on the Site

## Known setup (Qatar, confirmed in wp-admin 2026-11-18; check each new domain)
- Editor: **classic editor + Avada Builder 3.16** (back-end builder), not the block editor.
  Elementor 4.4 is installed, but the staging post doesn't use it, so don't switch builders.
- Current staging content: one Avada container → row → column holding `fusion_text` blocks
  (about 11 KB of shortcodes). Page template: **Site Width**.
- Forms: **Forminator 1.58** is active (company default, per the user's superior). WPForms Lite
  is also active but **not** used.
- Login: hidden by **WPS Hide Login**, so `/wp-admin/` returns 404 when logged out. The user
  signs in.
- The theme already supplies the site header, nav and footer.

## How the HTML must be shaped
- **One self-contained block**: a single `<style>` block followed by the markup. No `<html>`,
  `<head>` or `<body>` tags.
- **Scope every CSS rule** under a wrapper, `<div class="lt-page"> … </div>`, with
  `.lt-` prefixed class names, so nothing leaks into the Avada header or footer and Avada's CSS
  doesn't break ours.
- **No external JS/CSS frameworks** (no Tailwind CDN, no Bootstrap). Plain CSS. JS only if
  unavoidable, inline and small. WordPress may strip `<script>` for some roles.
- Google Fonts: only if the site doesn't already load a suitable serif/sans. Check before adding.
- **Never build the logo / menu top bar** shown in templates (user, 2026-11-18). Sections only.

## Pasting into the staging post
- The page is **built directly in the staging post** (no local preview step). A local
  `page-copy.html` mirrors exactly what is pasted, for tweaks (Stage 3); `live-page.html` is the saved content fetched before each paste.
- Planned method: in Avada Builder, replace the old content with **one container → one full
  column → one Avada Code Block element** holding our whole `<style>` + markup block.
  Avada can store Code Block content base64-encoded, so always paste through the builder UI, never
  into the raw shortcode text.
- Pasting a large block: open the Code Block's settings and set its editor value from
  `page-copy.html` (e.g. through its CodeMirror instance), rather than typing it.
- **Confirmed method (Qatar, 2026-11-18):**
  1. Getting the HTML into the browser: the agent's browser may not reach a local server or `file://`
     (Claude's pane can't). Gzip + base64 the file (~29 KB for 111 KB of HTML), send it in one page-JavaScript call, unpack it with
     `DecompressionStream('gzip')`, check its SHA-256 and keep it in `localStorage` on the site's origin. For tweaks, send
     only a diff (list of `[start,end,text]` ops) and re-check the hash. Never retype the whole file.
  2. Builder: delete the old elements ("Delete Element") → column "Add element" → **Code Block** → set the
     visible `.CodeMirror` with `CodeMirror.setValue(html)` → Save. Code Block Encoding is **On**, so Avada
     stores it base64; decode the `[fusion_code]` body from `#content` to confirm it matches.
  3. Container options: Interior Content Width **100% Width**, padding 0.
  4. **Preview Changes:** the browser may block the preview pop-up (Claude's pane does). Instead, POST the editor form with
     `wp-preview=dopreview` via `fetch` (use `form.getAttribute('action')`, since `form.action` is shadowed),
     which saves the autosave and returns the preview URL (`?preview_id=…&preview_nonce=…&preview=true`).
     Open that URL in a second tab and leave the editor tab open.
- The preview shows the **saved** page template and Avada page options. Changes to Template / title bar
  appear only after the user clicks Update, so a preview of a "Site Width" page still has side padding.
- **Qatar uses a left vertical side header (~360px).** The page column is ~1035px at a 1440px window, so
  size and break the layout with **container queries** (`.lt-page{container:lt / inline-size}`,
  `@container lt (max-width:…)`, `cqi` units), not viewport `@media`/`vw`.
- After each paste, click **Preview Changes** and review the preview URL. Never Update.
- **Pages span full width** (user, 2026-11-18): set the page template to *100% Width*
  (Qatar staging is currently *Site Width*) and make the Avada container 100% wide. This is a
  standing instruction and needs no extra ask.
- Before replacing content: back up the existing post content to the talk folder.
  (WordPress also keeps revisions: 6 on 2026-11-18.)

## Saving (user, 2026-11-18)
- **Claude never clicks Update or Publish** on the staging page. It is public.
- The page is already *Published*, so WordPress shows no "Save Draft" button, only
  **Preview Changes** and **Update**.
- "Check as a draft" therefore works like this:
  1. Claude makes the changes in the editor.
  2. Claude clicks **Preview Changes**. This saves an *autosave* and opens a preview tab, and
     the live page is **not** changed.
  3. Claude tells the user it's ready. The user reviews the preview and clicks **Update**
     themself.
- Don't leave the editor before the user has seen it. If the tab is closed, the work survives
  only as the autosave ("There is an autosave of this post…" → *View the autosave* to restore it).
- **Never** set the Status to *Draft* to get a draft. That unpublishes the live page.
- **One editor only (2026-11-18).** WordPress keeps one autosave per user, and Claude and the user share the
  same account. If the post is also open in an editor anywhere else, that editor's autosave (or an Update from
  it) overwrites Claude's preview with the old content. Before building, ask the user to close other editor
  tabs for the post. The user reviews in the agent's browser and clicks Update **from that browser's editor tab**. If the preview
  shows old content, re-run the preview POST from that editor tab (Stage 3).
- **A freshly opened editor can overwrite the preview (India, 2026-11-25).** On a page not yet Updated, the editor opens on the old saved content, Avada
  normalises it, and within about 3 minutes WordPress autosaves that old content over our preview. So before opening the editor, open the preview
  in a tab, and keep it open: the build can be rebuilt from it. In the editor, put our build back (one container + Code Block) **first**, then do
  the tweak work. If `kti.save` then says "another editor", check whether it was our own tab: the same time in "Draft saved at …" and the same content. Only
  then use `force: true`; otherwise ask the user.
- **Ignore existing autosave notices** ("There is an autosave of this post that is more recent…")
  (user, 2026-11-18). Don't restore them, don't ask about them, just work on the editor content.

## Preview Changes also writes some meta to the live post (found on Pakistan, 2026-11-20)
- The `wp-preview=dopreview` POST (`kti.preview`) saves an autosave revision, and **Yoast and Avada save their meta to the
  parent post on revision saves**. So the Yoast title/description/social image and the `_fusion[...]` page options set in the
  editor become **live after the next Preview Changes**, before anyone clicks Update. Post content, template and
  `_thumbnail_id` stay unchanged until Update.
- So: only preview Yoast/page-option values you're happy to have live, and after an Update always confirm the post itself
  changed (REST `modified` date, `fusion_code` in `content.raw`), not just the Yoast title.
- If an Update seems to do nothing, check the editor tab: on success WordPress reloads it with `&message=1` ("Page updated").

## Forms (user + SOP *Step 1: Forms*, 2026-11-18)
- Use **Forminator**, never WPForms (company default: it's free and its fields need no payment).
- **Fields, look and email notification: see `shared/rules/forminator-form.md` and the product's `rules/form-notes.md`** (built from the
  user's SOP sample form and email, 2026-11-18). Use exactly that field set (the SOP set,
  user's choice). Don't add the template's extra fields (organisation, participants, delivery
  format, session length).
- **Look:** like the sample form, recoloured to the domain's palette. Style it with CSS scoped under
  `.lt-page`, targeting Forminator's markup (`.forminator-ui`, `.forminator-field`,
  `.forminator-button`…), and set Forminator's *Appearance → Design style* to *None/Basic* if it
  fights our CSS.
- **Email:** Recipient `contact@knowlesti.sg` · Subject `New Lunch Talks Enquiry in <Country>` ·
  From `Knowles Training Institute <Country>` <`it@ssgc.group` or `clyde@ssgc.group`, per domain>.
  Other forms (for reference): Individual Course → `New Corporate Training Course Enquiry in
  <Country>`. Customised Training → `New Customized Corporate Training Enquiry in <Country>`.
- **reCAPTCHA keys:** come from the team's "Knowles Domains" sheet → *reCAPTCHA keys (updated)*.
  **The user pastes the Site/Secret keys into Forminator → Settings → CAPTCHA → v2 Checkbox.
  Claude never enters keys.**
- Build once, then reuse the same form design on other domains, localised (country + colours).
- Testing: use the user-approved test values in `forminator-form.md`. The user ticks the reCAPTCHA.
- The real Forminator form is built first (Stage 0) and embedded straight away. No mock-up.
- Confirm Forminator is installed and active on each new domain (Qatar: yes, v1.58.6).

## Yoast + featured image without saving live (confirmed 2026-11-18)
- Yoast fields: dispatch through Yoast's store, e.g. `wp.data.dispatch('yoast-seo/editor')`: `updateData({title, description})`,
  `setFocusKeyword()`, `setBreadcrumbsTitle()`, `setFacebookPreviewImage({id,url,width,height,alt})`, `setTwitterPreviewImage(...)`.
  The hidden `yoast_wpseo_*` inputs then sync, and everything is saved on Update.
- **Whenever a featured image is set, also set Avada page option "Show First Featured Image" = No**
  (`_fusion[show_first_featured_image]`). Otherwise Avada shows the featured image as a huge slideshow photo
  above the hero (it happened on Qatar, 2026-11-18, and needed a second Update to fix).
  **It can come back:** on Qatar it was "Yes" again on 2026-11-19 after Updates made from another editor tab
  (an editor opened before the fix re-submits the old value). After *any* Update, check the live page has no
  `.post-slideshow` above `.lt-page`, and before every Update check the field reads `no`.
- **Featured image: never use the "Set featured image" button.** It saves to the live post immediately via AJAX. Set the
  hidden `#_thumbnail_id` input instead; it's saved on Update, and the preview already uses it.
  **It lives only in that editor tab** (2026-11-21, Pakistan course 83811): the template and `_thumbnail_id` set in
  Stage 6 were lost because the user's Update came from a reloaded editor (template `default`, `featured_media` 0 live).
  Set both in the tab the user will click Update in, tell them not to reload it, and after the Update check REST
  `template` and `featured_media`. `wp.media.featuredImage.set(<id>)` sets the input and draws the box without saving.

## Email
- Always **contact@knowlesti.sg** (user, 2026-11-18). Template emails are wrong.

## Page settings (SOP)
- Page template **100% Width**, and the Avada **page title bar hidden**. After each save, check that
  neither switched back.
- **Yoast SEO** (in the same editor screen; saved when the user clicks Update):
  SEO title = the H1 (no site name, within 600px) · focus keyphrase · meta description of
  120–140 chars containing the keyphrase · Facebook + X image = hero photo · featured image =
  hero photo.
- Old page content: back it up first, and delete it only when asked.
- Site header and footer are shared by every page: report problems, never change them without an OK.

## Where the user's instructions override the SOP
- SOP says "publish every update right away". **The user said no**: Claude uses Preview Changes
  and the user clicks Update (2026-11-18).

## Reference build
- **Seychelles** has a finished Lunch Talk page to follow:
  https://seychelles.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-seychelles/
  (Forminator form 12274. Page wrapper class `.sclt`.) It is a reference for **form fields/behaviour**
  and for **how far to move away from a template** (`fidelity.md`). **Never copy its visual design** onto
  another domain.
