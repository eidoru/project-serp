# Saving on an Elementor site

`shared/pipeline.md` says when to save, check and push; this file says how it works on Elementor (Astra theme).

## The page
- Template `elementor_header_footer`; Astra meta `site-content-layout: page-builder`, `site-post-title: disabled`, full width, no
  sidebar. **One full-width container, no padding**, holding the page's widgets.
- **With a form: three widgets** · HTML (everything before the enquiry section) · **shortcode** (the enquiry section with
  `[forminator_form id]`: an HTML widget does not run shortcodes) · HTML (the rest). The `<style>` block sits in the first.
  The builder writes them as one text joined by `<!--kti:el:shortcode-->` and `<!--kti:el:html-->`; each part has its own
  `.x-page` wrapper, the first with `data-site-footer` where the site's own footer is the global one.
- **Without a form: one HTML widget**, no markers; check it with `check-page.py --no-form`.
- The joined text is also saved as `content` (what Yoast reads), so `kti.page`, `grep`, `edit` and `undo` work as on any page
  and the sha is that text's.

## The helpers
- `kti.elCreate({title, slug, html, layoutFrom: <live ID>, formId})` makes the draft · `kti.elPut(id, 'kti:<key>',
  {expectSha, formId})` a whole new build · `kti.edit` the tweaks.
- **Every save ends with `kti.elFlush(id)`** (edit and push do it themselves): Elementor keeps a rendered copy that a REST save
  does not clear. It re-saves the widgets through Elementor and puts back `content`, template and Astra meta. About 20 s:
  start a save as a promise into `window._x` and read it in the next call. `kti.page` lists anything lost as `layoutMissing`.
- **Yoast:** `kti.seoMeta(id, {title, description, keyphrase, breadcrumbs})` posts only the Yoast fields.
- **Backup** (Stage 1): `P/live-page.json` with `content`, `meta` (`_elementor_data`), template, slug and status, through the bridge.
- **Never open the live page in Elementor's editor** during a job.

## Traps
- **Widgets need `width:100%`:** Elementor measures a widget around an inline-size container wrongly, and a phone page then ends
  in thousands of blank pixels. The starters add `.elementor .e-con:has(.x-page)>.elementor-widget{width:100%}`. `kti.layoutAt`
  does not see the blank: after every build and push compare at 320, 375 and 430 each widget's height with its
  `.elementor-widget-container`'s.
- **A `figure` that needs a margin takes `!important`:** Elementor's own `figure{margin:0}` outranks the page's rule.
- Judge the saved page, not a trial in the DOM.

## After a push
- `kti.push` copies widgets, `content`, template, Astra meta and featured image, and **no** Yoast field:
  `kti.seoMeta(live, {description, keyphrase})` sets them. `expectLive` = the live page's `rawSha`.
- Check the phone height again (Traps).
