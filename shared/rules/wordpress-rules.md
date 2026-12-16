# WordPress rules — making the page work on the site (every product)

Rewritten 2026-11-26 for direct saving (`shared/PIPELINE.md` → Saving to the website); first written 2026-11-18 on
Qatar. Each site's own facts (versions, template names, header, fonts) are in its `countries/<Country>/DOMAIN.md`.

## The sites
- **Avada** theme + the **classic editor with Avada Builder** on every old domain (`shared/domains.md`). Elementor
  domains have no pipeline yet: stop at Stage 0 and tell the user (user, 2026-11-21). Exception: the leadership mother
  page (user, 2026-12-02), saved as `products/motherpages-leadership/LEADERSHIP-PAGE.md` → *Saving on an Elementor site*,
  and the corporate and lunch mother pages (user, 2026-12-03), saved the same way.
- The login may be hidden (WPS Hide Login: `/wp-admin/` is a 404 while signed out). The user signs in.
- The theme supplies the site header, nav and footer; they are shared by every page: report problems, never change them
  without the user's OK. **Never build the logo / menu top bar** shown in mock-ups (user, 2026-11-18).
- **Cloudflare caches uploads for 186 days** (`max-age=16070400`, Belize 2026-11-30): a photo deleted and re-uploaded
  under the **same file name** keeps the same URL, and Cloudflare (and visitors' browsers) go on serving the old file.
  So a replacement photo gets a **new URL**: a new file name (since 2026-12-14 a fresh image code,
  `shared/rules/image-prompt-rules.md` → File names) or, for a file already uploaded, a version on the page's `src`
  (`….webp?v=<yyyymmdd>`). Check with `curl -sD-` on the plain URL: `cf-cache-status` and `last-modified`.

## How the HTML must be shaped
- **One self-contained block:** a single `<style>` block, then the markup. No `<html>`, `<head>` or `<body>`.
- **Scope every CSS rule** under the product's wrapper (`.lt-page`, `.ct-page`, `.ctc-page`) with prefixed class names,
  so nothing leaks into the theme and the theme's CSS doesn't break ours. Known theme fixes are in the starter's base CSS
  (`shared/tools/kti_starter.py`): lists, blockquotes, H2, sidebar, row width, column padding.
- **No external frameworks** (no Tailwind CDN, no Bootstrap). Plain CSS; JS only if needed, inline and small.
- Google Fonts only when the site doesn't load a suitable font already.
- WordPress strips `url(data:…)` from inline `style=""` attributes (custom properties like `--i:3` survive): images go in
  the page's `<style>` block or in `<img>` / `<source>`, never in a `style` attribute (2026-11-20).
- **Side header** (Qatar, India: a left side header ~360px): the page column is narrower than the window, so the layout
  breaks with **container queries** (`.lt-page{container-type:inline-size}`, `@container`, `cqi` units), never viewport
  `@media` / `vw`. Container queries are used on every domain.
  A container query never styles the container itself: `@container (max-width:767px){.ctc-page{--pad:40px}}` does
  nothing, so set such variables on its children (`.ctc-page .ctc-section{--pad:40px}`) (Taiwan course, 2026-12-01).
- **Elementor widget width** (2026-12-16, Columbia lunch mother page Tweaks 4): on an Elementor page, give every widget
  of the page's container the full width: `.elementor .e-con:has(.<x>-page)>.elementor-widget{width:100%}` (in the
  page's `<style>`; the lunch starter has it). Below 768px Elementor 4.4.3's `frontend.min.css` sets
  `.e-con.e-flex{--flex-wrap:var(--flex-wrap-mobile)}`, so the container becomes a wrapping flex column; a widget with
  no set width around an inline-size container (`.<x>-page{container-type:inline-size}`) is then measured at the wrong
  width, and Chrome makes the widget far taller than its content. Columbia at 375px: the page widget 9,443px around
  5,539px of content, the form widget 2,957px around 1,597px (blank page after "How it works" and after the form);
  with the rule the page fell from 14,102 to 8,837px. **`kti.layoutAt`'s `deadSpace` does not see it** (the blank is
  inside the widget, outside `.<x>-page`), so after every Elementor build or push check at 320 / 375 / 430 that each
  widget's height equals its `.elementor-widget-container`'s (e.g. in a same-origin iframe of that width:
  `[...d.querySelectorAll('.e-con:has(.<x>-page)>.elementor-widget')].map(w => [w.offsetHeight,
  w.querySelector(':scope>.elementor-widget-container').offsetHeight])`, each pair equal).

## The page on the site
- **One full-width container → one column → one Avada Code Block** holding the whole block. The Code Block is stored
  **base64-encoded** (Code Block Encoding On, every site so far; `DOMAIN.md`), so never edit the raw shortcode text by
  hand: `kti.put` / `kti.edit` decode, change and encode it, and read the saved sha back.
- The first paste replaces the old content (backed up first, `live-page.html`; old content is deleted only this way, by
  the job's first paste, or when the user asks).
- **Page settings** on every page (SOP; user, 2026-11-18, standing instruction): template **100% Width**
  (`100-width.php`; REST `kti.settings`), Avada page title bar **hidden**, footer widgets and copyright area **No**, and
  **Show First Featured Image = No** (Avada page options, set once in the editor: `kti.options()`). The page CSS also
  hides the theme footer, the title bar and the first-featured-image slideshow (`body:has(.x-page) …`), so a page looks
  right even if an option is lost. After every editor save, the report checks none came back: an editor tab opened before
  a fix re-submits the old value (Qatar, 2026-11-19).
- **Pages span the full width** (U2, U3): the base CSS neutralises the theme's content padding, row max-width and
  column spacing for the page.

## Saving
- Every change is saved straight to the site (user, 2026-11-26). This also follows the SOP's "publish every update right
  away", which the user had turned off on 2026-11-18 and turned back on now.
- **Never set a published page's Status to Draft** (it unpublishes it), never Schedule, never change Visibility or a
  published page's slug.
- **One editor at a time:** an open editor tab can save its old copy over newer work (the user and the agent share one
  account). The agent opens the editor only for page options and Yoast, after the last REST save, and closes it after.
  An editor form posts its own template and featured image too, not only the content: a reloaded editor once undid both
  (Pakistan course 83811, 2026-11-21). `kti.editorSave` refuses an old content copy and reports whether the template and
  featured image stayed.
- **Ignore existing autosave notices** ("There is an autosave of this post that is more recent…", user, 2026-11-18):
  don't restore them and don't ask about them.
- WordPress keeps a revision of every save (Qatar had 6 on 2026-11-18): any earlier version can be restored.
- The sites answer HTTP 500 now and then: the helpers retry reads and read a save back before trusting it. Repeated 500s
  are a server problem: report it before building.

## Yoast and the featured image
- **Yoast fields** (SEO title, meta description, focus keyphrase, breadcrumb title): Yoast's own store in the editor
  (`wp.data.dispatch('yoast-seo/editor')`), set by `kti.seo` and saved with `kti.editorSave`. Values come from the
  section map's SEO block (Stage 1), set at the first save (Stage 2), without a separate yes (user, 2026-11-26).
- SEO title = the H1 (no site name), focus keyphrase, meta description of 120–140 characters containing it, breadcrumb =
  the H1. The Facebook and X images come from the featured image (Yoast uses it when no social image is set): set the
  **featured image = the hero** at Stage 4 (`kti.finalPhotos` / `kti.settings`). Only if the page has an old Yoast social
  image of its own (the report shows `ogIsHero: false`): clear it or set it to the hero in the editor.
- **The grey (or red) Yoast dots on Code Block pages are expected** (Nigeria lunch hub 2026-12-03, Qatar lunch hub
  2026-12-15, when the user asked why): Yoast scores only the text it finds in the editor, and our Avada pages keep the
  whole page in one Code Block, stored base64-encoded, so it reads ~30 words of shortcodes. Its analysis gives no SEO
  result (stored score 0 = grey "not available") and a red readability score (30). Not public: Google reads the rendered
  page, and the title, description, keyphrase, og:image and schema are what count. Never add hidden text to colour the dot.
- **Edits left unsaved for the user are lost on a reload** (knowlesti.sg, 2026-12-03): WordPress's "restore the backup
  in your browser" brings back only the title and content, never the slug or the Yoast fields, so an Update after a
  reload saves the text but keeps the old slug and SEO. After the user's Update, read the saved page by REST and set
  whatever is missing again.
- **Whenever a featured image is set, Show First Featured Image must be No** (set at Stage 2), or Avada shows the
  featured image as a huge slideshow above the hero (Qatar, 2026-11-18).

## Reference build
- **Seychelles** has a finished Lunch Talk page:
  https://seychelles.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-seychelles/ (form 12274,
  wrapper `.sclt`). A reference for **form fields and behaviour** and for **how far to move away from a mock-up**
  (`fidelity.md`). **Never copy its visual design** onto another domain.
