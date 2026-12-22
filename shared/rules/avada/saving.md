# Saving on an Avada site

`shared/pipeline.md` says when to save, check and push; this file says how it works on Avada.

## The page
- **One full-width container → one column → one Avada Code Block** holding the whole page, stored **base64-encoded**. Never edit
  the raw shortcode by hand: `kti.create`, `kti.put`, `kti.edit` decode, change and encode it, and read the sha back.
- One wrapper, no marker comments, the global footer in the page (`core/footer.md`), the theme's footer hidden.
- **Backup** (Stage 1): `await kti.backup(ID)` prints a sha → `await kti.toDisk('live-page', window._kti[ID].raw)` →
  `python3 -I shared/tools/bridge.py take live-page P/live-page.html --sha <sha>` → commit.
- **Draft** (Stage 2): `kti.create({title, slug, html: 'kti:page', like: <live ID>, formId})`, then
  `kti.settings(ID, {template: '100-width.php'})` (the name in `DOMAIN.md`), then the editor once.

## Page options and Yoast: the editor, once
REST cannot set these. Open `post.php?post=<ID>&action=edit` in a fresh tab **after** the last REST save (the form posts its own
copy of the content), then in one call: `kti.options()` + `kti.seo({title, description, keyphrase, breadcrumbs})` +
`kti.editorSave({expectId})`. Close the tab afterwards.
- `kti.options()`: title bar, footer widgets, copyright area and **Show First Featured Image** all off; template 100% Width. The
  last one matters most: on, it shows the featured image as a slideshow above the hero. A `NOT FOUND` option: set it by hand
  and note its field name in `DOMAIN.md`.
- `kti.editorSave` refuses an old copy or a second editor, and reports whether template and featured image stayed.
- **Yoast's dot:** the first analysis reads the base64 block (minutes on a big page). For a score, wait,
  `YoastSEO.app.refresh()`, check `#yoast_wpseo_linkdex` > 0, then save. A grey or red dot is expected and not public: Yoast
  reads only ~30 words of shortcodes. Never add hidden text for it.

## After a push
- A fresh editor tab of the **live** page → `kti.options()` + `kti.seo({…})` + `kti.editorSave({expectId: live})`.
- That save changes the live `rawSha` (Avada adds default attributes) while the page sha stays: take `rawSha` **after** it as the
  next `expectLive`.
- A later push that brings the first featured image needs this editor save again, or og:image stays empty.
