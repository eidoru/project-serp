// KTI browser helpers: one file for every product (Lunch Talks, Customized, course pages).
// Merged 2026-11-21 from lt-, ct- and ctc-browser-helpers.js (shared/archive/RESTRUCTURE-PLAN.md D5). The old names (ltApply,
// ctSaveDraft, ctcCheck, …) still work: they are aliases at the end of this file.
//
// Install once per site origin (it lives in localStorage, so it survives reloads):
//   localStorage.setItem('ktiTools', `<this whole file>`)
// Then, in any tab of that site:  eval(localStorage.ktiTools); await kti.<function>(…)
//
// Where to run what:
//   editor tab (post.php?post=<ID>&action=edit) … kti.status, kti.save, kti.apply, kti.pasteFull, kti.backup, kti.seo
//   preview or live tab ………………………………… kti.layout, kti.slots, kti.go
//   any tab of the site ……………………………………… kti.check (fetches a page logged out), kti.media, kti.find, kti.siteCheck
//   Forminator → Forms (wp-admin) ………………… kti.formExport, kti.formImport
//
// Safety: nothing here clicks Update or Publish, changes Visibility or the slug, or deletes anything.
//   kti.save saves a DRAFT only while the page is still a draft, and otherwise a PREVIEW (Preview Changes POST).
//   Before saving it checks the post ID you expect, looks for another editor, and afterwards checks the live page
//   did not change. NOTE: a preview POST also writes Yoast and Avada page options to the live post
//   (shared/rules/wordpress-rules.md); kti.seo values go live with the next save: show them to the user first.
//   kti.formImport creates a new form on the site (Stage 0 · N6 only, with the user's go-ahead).

(() => {
const kti = window.kti = {};

// ---------------------------------------------------------------- basics
kti.sha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))]
  .slice(0, 8).map(b => b.toString(16).padStart(2, '0')).join('');
kti.wait = ms => new Promise(r => setTimeout(r, ms));
kti.gunzip = async b64 => await new Response(new Blob([Uint8Array.from(atob(b64), c => c.charCodeAt(0))])
  .stream().pipeThrough(new DecompressionStream('gzip'))).text();
kti.gzipB64 = async s => {
  const buf = new Uint8Array(await new Response(new Blob([s]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
  let bin = '';
  for (let i = 0; i < buf.length; i += 0x8000) bin += String.fromCharCode(...buf.subarray(i, i + 0x8000));
  return btoa(bin);
};
kti.id = () => +document.querySelector('#post_ID')?.value || null;
kti.rest = (path, opt = {}) => fetch('/wp-json/wp/v2/' + path, { ...opt, credentials: 'same-origin',
  headers: { ...(window.wpApiSettings ? { 'X-WP-Nonce': wpApiSettings.nonce } : {}), ...(opt.headers || {}) } })
  .then(r => r.json());
kti.decode = raw => {                                   // the single Avada Code Block of raw post content
  const m = (raw || '').match(/\[fusion_code[^\]]*\]([\s\S]*?)\[\/fusion_code\]/);
  return m ? decodeURIComponent(escape(atob(m[1].trim()))) : null;
};
kti.current = () => kti.decode(document.querySelector('#content')?.value);   // Code Block HTML now in the editor
kti.prefix = (root = document) => root.querySelector('.ctc-page') ? 'ctc' : root.querySelector('.ct-page') ? 'ct'
  : root.querySelector('.lt-page') ? 'lt' : null;

// ---------------------------------------------------------------- status, find, backup
kti.status = async (id = kti.id()) => {
  const p = await kti.rest(`pages/${id}?context=edit`);
  const raw = p.content?.raw || '';
  const html = kti.decode(raw);
  return { id, status: p.status, title: p.title?.raw, link: p.link, modified: p.modified, template: p.template,
    featured: p.featured_media, containers: (raw.match(/\[fusion_builder_container/g) || []).length,
    codeBlocks: (raw.match(/\[fusion_code/g) || []).length, rawBytes: raw.length, sha: html ? await kti.sha(html) : null };
};
kti.find = async q => (await kti.rest(`pages?search=${encodeURIComponent(q)}&per_page=20&status=publish,draft,private&_fields=id,title,link,status,template`))
  .map(p => ({ id: p.id, title: p.title?.rendered, link: p.link, status: p.status, template: p.template }));
// What to save as live-page.html (then: python3 -I shared/tools/unpack.py <P>/live-page.html <sha> <b64>, and commit).
// what = 'raw': the SAVED post content (shortcodes and all) · 'code': the Code Block HTML now in the editor.
kti.backup = async (what = 'raw', id = kti.id()) => {
  const s = what === 'code' ? kti.current() : (await kti.rest(`pages/${id}?context=edit`)).content?.raw;
  if (s == null) throw new Error(`nothing to back up (${what})`);
  return { what, id, bytes: new TextEncoder().encode(s).length, sha: await kti.sha(s), b64: await kti.gzipB64(s) };
};

// ---------------------------------------------------------------- safety checks before a save
// Another editor: a lock dialog (another user), or an autosave newer than our last save with other content
// (the same user in another tab or browser).
kti.others = async (id = kti.id()) => {
  const lock = !!document.querySelector('#post-lock-dialog:not(.hidden), .post-locked-message:not(.hidden)');
  let newerAutosave = false;
  try {
    const last = JSON.parse(localStorage.getItem('ktiLastSave') || '{}')[id];
    const autos = await kti.rest(`pages/${id}/autosaves?context=edit`);
    const a = Array.isArray(autos) && autos[0];
    if (a && last && new Date(a.modified_gmt + 'Z') > new Date(last.at)) {
      const sha = kti.decode(a.content?.raw) ? await kti.sha(kti.decode(a.content.raw)) : null;
      newerAutosave = sha !== last.sha;
    }
  } catch (e) { /* no autosaves endpoint access: lock check only */ }
  return { lock, newerAutosave, ok: !lock && !newerAutosave };
};
const remember = async (id, html) => {
  const all = JSON.parse(localStorage.getItem('ktiLastSave') || '{}');
  all[id] = { at: new Date().toISOString(), sha: await kti.sha(html) };
  localStorage.setItem('ktiLastSave', JSON.stringify(all));
};

// ---------------------------------------------------------------- paste + save
kti.paste = async html => {                             // into the single Avada Code Block, through the builder UI
  [...document.querySelectorAll('#fusion_builder_container a')].find(a => /Element Options/i.test(a.title || '')).click();
  await kti.wait(2000);
  [...document.querySelectorAll('.CodeMirror')].find(c => c.offsetParent).CodeMirror.setValue(html);
  await kti.wait(400);
  [...document.querySelectorAll('.fusion-builder-modal-bottom-container a, .fusion-builder-modal-bottom-container button')]
    .find(b => b.offsetParent && /save/i.test(b.textContent)).click();
  await kti.wait(1200);
  return kti.current() === html;
};
// Preview Changes as a fetch POST (agent browsers block the pop-up). Saves an autosave; the live page is unchanged.
kti.preview = async (tries = 4) => {
  const form = document.querySelector('form#post');
  for (let i = 1; i <= tries; i++) {
    document.querySelector('#wp-preview').value = 'dopreview';
    const fd = new FormData(form);
    document.querySelector('#wp-preview').value = '';
    const r = await fetch(new URL(form.getAttribute('action'), location.href).href, { method: 'POST', body: fd, credentials: 'same-origin' });
    if (r.ok && r.url.includes('preview=true')) return { ok: true, tries: i, url: r.url };
    await kti.wait(2500);
  }
  return { ok: false };                                // the autosave may still have saved: check pages/<ID>/autosaves
};
// Save Draft without the button. REFUSES unless the page is still a draft (a save on a published page goes live).
kti.saveDraft = async (tries = 3) => {
  const before = await kti.status();
  if (!['draft', 'auto-draft'].includes(before.status))
    throw new Error(`page ${before.id} is "${before.status}", not a draft: use a preview instead`);
  const form = document.querySelector('form#post');
  const want = kti.current() ? await kti.sha(kti.current()) : null;
  for (let i = 1; i <= tries; i++) {
    const fd = new FormData(form);
    fd.delete('publish'); fd.set('save', 'Save Draft'); fd.set('post_status', 'draft');
    const r = await fetch(new URL(form.getAttribute('action'), location.href).href, { method: 'POST', body: fd, credentials: 'same-origin' });
    const after = await kti.status();
    if (r.ok && after.status === 'draft' && (!want || after.sha === want)) return { ok: true, tries: i, ...after };
    await kti.wait(2500);
  }
  return { ok: false, ...(await kti.status()) };
};
// The one save command: kti.save(html, {expectId}) → Save Draft (draft page) or Preview Changes (published page).
// expectId: the post ID from DOMAIN.md. It refuses on a different page, or when another editor is open.
kti.save = async (html, { expectId = null, force = false } = {}) => {
  const id = kti.id();
  if (expectId && id !== +expectId) throw new Error(`this editor is page ${id}, DOMAIN.md says ${expectId}: stop`);
  const before = await kti.status(id);
  const others = await kti.others(id);
  if (!others.ok && !force) throw new Error(`another editor may be open (${JSON.stringify(others)}): ask the user to close it`);
  const sha = await kti.sha(html);
  const pasted = await kti.paste(html);
  if (!pasted) throw new Error('the paste did not land in the Code Block');
  let mode, saved;
  if (['draft', 'auto-draft'].includes(before.status)) { mode = 'draft'; saved = await kti.saveDraft(); }
  else { mode = 'preview'; saved = await kti.preview(); }
  const after = await kti.status(id);
  const liveUnchanged = mode === 'draft' || (after.sha === before.sha && after.modified === before.modified);
  if (saved.ok) await remember(id, html);
  return { id, mode, sha, pasted, saved: !!saved.ok, liveUnchanged, status: after.status,
           website: mode === 'draft' ? 'draft saved' : 'preview only', previewUrl: saved.url || null };
};
kti.apply = async (d, opts = {}) => {                  // a shared/tools/mkdiff.py diff (object or pack.py gz-b64)
  if (typeof d === 'string') d = JSON.parse(await kti.gunzip(d));
  let s = kti.current();
  for (const [a, b, t] of d.ops) s = s.slice(0, a) + t + s.slice(b);
  const sha = await kti.sha(s);
  if (sha !== d.sha) throw new Error('sha mismatch ' + sha + ' (the editor holds a different base version)');
  return kti.save(s, opts);
};
kti.pasteFull = async (b64, expectSha, opts = {}) => {  // the first paste of a page: pack.py output of page-copy.html
  const s = await kti.gunzip(b64);
  const sha = await kti.sha(s);
  if (expectSha && sha !== expectSha) throw new Error('sha mismatch ' + sha);
  return kti.save(s, opts);
};
// Straight after the user's Update: did the post itself change? (Yoast meta can be live while the content is not.)
kti.afterUpdate = async (expectSha, id = kti.id()) => {
  const s = await kti.status(id);
  return { ...s, contentMatches: s.sha === expectSha };
};

// ---------------------------------------------------------------- SEO + featured image (editor tab; nothing is saved here)
kti.seo = async ({ title, description, keyphrase, breadcrumbs, imageId }) => {
  const y = wp.data.dispatch('yoast-seo/editor');
  if (title || description) y.updateData({ ...(title ? { title } : {}), ...(description ? { description } : {}) });
  if (keyphrase) y.setFocusKeyword(keyphrase);
  if (breadcrumbs) y.setBreadcrumbsTitle(breadcrumbs);
  if (imageId) {
    const m = await kti.rest(`media/${imageId}?_fields=id,source_url,media_details,alt_text`);
    const img = { id: m.id, url: m.source_url, width: m.media_details?.width, height: m.media_details?.height, alt: m.alt_text };
    y.setFacebookPreviewImage(img); y.setTwitterPreviewImage(img);
    document.querySelector('#_thumbnail_id').value = imageId;           // never the "Set featured image" button
  }
  // Avada "Show First Featured Image" = No, whenever a featured image is set
  document.querySelectorAll('[name="_fusion[show_first_featured_image]"]').forEach(el => {
    if (el.type === 'radio') el.checked = el.value === 'no'; else el.value = 'no';
  });
  await kti.wait(500);
  const v = s => document.querySelector(s)?.value ?? null;
  return { title: v('#yoast_wpseo_title'), metadesc: v('#yoast_wpseo_metadesc'), focuskw: v('#yoast_wpseo_focuskw'),
    thumbnail: v('#_thumbnail_id'), showFirstFeatured: [...document.querySelectorAll('[name="_fusion[show_first_featured_image]"]')]
      .filter(e => e.type !== 'radio' || e.checked).map(e => e.value)[0] ?? null,
    note: 'saved with the next preview/draft save (Yoast + Avada meta go live with a preview POST): show the user first' };
};

// ---------------------------------------------------------------- Media Library (read-only)
kti.media = async name => (await kti.rest(`media?search=${encodeURIComponent(name)}&per_page=20&_fields=id,source_url,alt_text,media_details`))
  .map(m => ({ id: m.id, file: m.source_url.split('/wp-content/uploads/')[1], width: m.media_details?.width,
    height: m.media_details?.height, kb: Math.round((m.media_details?.filesize || 0) / 1024), alt: m.alt_text }));

// ---------------------------------------------------------------- layout check (preview or live tab, one width per call)
// The agent sets the width (Claude: resize_window), reloads, then calls kti.layout() at 320 / 375 / 768 / 1440 / 1920.
kti.go = sel => { document.querySelector(sel)?.scrollIntoView({ behavior: 'instant', block: 'start' }); return scrollY; };
kti.layout = () => {
  const vw = document.documentElement.clientWidth, x = kti.prefix(), page = x && document.querySelector(`.${x}-page`);
  if (!page) return { error: 'no .lt-page / .ct-page / .ctc-page on this page' };
  const name = e => e.id ? '#' + e.id : (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/)[0] : e.tagName.toLowerCase());
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const all = [...page.querySelectorAll('*')].filter(vis);
  const wide = all.filter(e => e.getBoundingClientRect().right > vw + 1 && getComputedStyle(e).position !== 'fixed')
    .filter(e => !e.parentElement || e.parentElement.getBoundingClientRect().right <= vw + 1).slice(0, 10).map(name);
  const uneven = [];
  for (const c of all) {
    const cs = getComputedStyle(c);
    if (!/grid|flex/.test(cs.display)) continue;
    const kids = [...c.children].filter(vis);
    if (kids.length < 2) continue;
    // only rows of cards: children with the same first class and a background, border or shadow of their own
    const cls = k => (typeof k.className === 'string' && k.className.trim().split(/\s+/)[0]) || k.tagName;
    const cardy = k => { const ks = getComputedStyle(k); return ks.backgroundColor !== 'rgba(0, 0, 0, 0)'
      || parseFloat(ks.borderTopWidth) > 0 || ks.boxShadow !== 'none'; };
    if (new Set(kids.map(cls)).size !== 1 || !kids.every(cardy)) continue;
    const rows = {};
    for (const k of kids) { const r = k.getBoundingClientRect(); (rows[Math.round(r.top / 3)] ||= []).push(r.height); }
    for (const hs of Object.values(rows)) if (hs.length > 1 && Math.max(...hs) - Math.min(...hs) > 4) { uneven.push(name(c)); break; }
  }
  const sections = [...page.querySelectorAll(':scope > section, :scope > div > section')].filter(vis);
  const pads = [...new Set(sections.map(s => { const cs = getComputedStyle(s); return `${cs.paddingTop} ${cs.paddingBottom}`; }))];
  const imgs = [...page.querySelectorAll('img')];
  return { width: vw, sideScroll: document.documentElement.scrollWidth > vw, tooWide: wide,
    h1: document.querySelectorAll('h1').length, faqOpen: page.querySelectorAll('details[open]').length,
    unevenRows: [...new Set(uneven)].slice(0, 12), sectionPadding: pads,
    brokenImages: imgs.filter(i => i.complete && i.naturalWidth === 0 && !i.src.startsWith('data:')).length,
    photosShown: [...page.querySelectorAll('[data-img]')].filter(vis).length,
    tinyText: all.filter(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())
      && parseFloat(getComputedStyle(e).fontSize) < 12).length,
    slideshow: !!document.querySelector('.post-slideshow, .fusion-flexslider') };
};
kti.slots = () => [...document.querySelectorAll('[data-img]')].map(e => {   // photo slot sizes for Stage 5
  const r = e.getBoundingClientRect();
  return { slot: e.dataset.img, w: Math.round(r.width), h: Math.round(r.height), ratio: r.height ? +(r.width / r.height).toFixed(3) : null };
}).filter(s => s.w && s.h);

// ---------------------------------------------------------------- live check (Stage 7; any product)
// url: the live URL with a cache-buster (?v=<n>), or the preview URL (then loggedOut=false: previews need the session).
kti.courseSections = ['hero', 'glance', 'why', 'challenges', 'outcomes', 'apply', 'framework', 'curriculum', 'scenarios',
  'choose', 'audience', 'prereq', 'assess', 'local', 'custom', 'formats', 'learn', 'agenda', 'resources', 'pricing',
  'evidence', 'reviews', 'faq', 'courses', 'locations', 'cta', 'process', 'enquire', 'footer'].map(s => 'ctc-' + s);
kti.check = async (url, loggedOut = true) => {
  const r = await fetch(url, { credentials: loggedOut ? 'omit' : 'same-origin', cache: 'no-store' });
  const d = new DOMParser().parseFromString(await r.text(), 'text/html');
  const x = kti.prefix(d), P = `.${x}-page`, page = d.querySelector(P);
  if (!page) return { http: r.status, error: 'no page wrapper found' };
  const q = s => d.querySelectorAll(s).length;
  // our own markers only (Forminator uses data-placeholder on its fields too)
  const mine = s => [...page.querySelectorAll(s)].filter(e => !e.closest('.forminator-ui, form')).length;
  const attr = (s, a) => [...d.querySelectorAll(s)].map(e => e.getAttribute(a));
  // Cloudflare email protection rewrites mailto: links (works for visitors via JS): skip those links, decode the addresses
  const links = [...new Set([...d.querySelectorAll(`${P} a[href]`)].map(a => a.getAttribute('href'))
    .filter(h => (h.startsWith(location.origin) || h.startsWith('/')) && !h.includes('/cdn-cgi/'))
    .map(h => new URL(h, location.origin).pathname))];
  const cf = hex => { const k = parseInt(hex.slice(0, 2), 16); let s = '';
    for (let i = 2; i < hex.length; i += 2) s += String.fromCharCode(parseInt(hex.slice(i, i + 2), 16) ^ k); return s; };
  const cfEmails = [...d.querySelectorAll(`${P} [data-cfemail]`)].map(e => cf(e.dataset.cfemail))
    .concat([...d.querySelectorAll(`${P} a[href*="/cdn-cgi/l/email-protection#"]`)].map(a => cf(a.getAttribute('href').split('#')[1])));
  const imgs = [...new Set([...d.querySelectorAll(`${P} img[src*="/wp-content/"], ${P} source[srcset*="/wp-content/"]`)]
    .map(i => new URL((i.getAttribute('src') || i.getAttribute('srcset')).split(' ')[0], location.origin).pathname))];
  const bad = (await Promise.all([...links, ...imgs].map(u => fetch(u, { credentials: 'omit' })
    .then(y => [u, y.status, y.redirected ? new URL(y.url).pathname : '']).catch(() => [u, 'ERR', '']))))
    .filter(([, st, red]) => st !== 200 || red);
  const ids = attr('[id]', 'id'), text = page.textContent || '';
  const out = {
    product: { lt: 'lunch-talks', ct: 'customized-corporate', ctc: 'corporate-training' }[x], http: r.status,
    h1: q('h1'), h1text: d.querySelector('h1')?.textContent.trim(),
    faq: q(`details.${x}-faq`), faqOpen: q(`details.${x}-faq[open]`), standins: mine('[data-standin]'), placeholders: mine('[data-placeholder]'),
    form: d.querySelector('form.forminator-custom-form')?.dataset.formId || null, recaptcha: q('.forminator-g-recaptcha'),
    wpforms: q('.wpforms-form'), slideshow: q('.post-slideshow, .fusion-flexslider'),
    dupIds: [...new Set(ids.filter((v, i) => ids.indexOf(v) !== i))],
    badWords: [...new Set((text.match(/\b(lorem|ipsum|undefined|TBD|NaN)\b/gi) || []))],
    emails: [...new Set((page.innerHTML.match(/[\w.+-]+@[\w-]+\.[\w.-]+/g) || []).concat(cfEmails))],
    title: d.title, metaDesc: d.querySelector('meta[name=description]')?.content.length || 0,
    ogImage: d.querySelector('meta[property="og:image"]')?.content || null, robots: d.querySelector('meta[name=robots]')?.content || null,
    links: links.length, images: imgs.length, bad
  };
  if (x === 'ctc') {
    const modules = attr('.ctc-module', 'data-module'), sessions = attr('[data-session]', 'data-session');
    Object.assign(out, { missingSections: kti.courseSections.filter(s => !d.getElementById(s)), modules: modules.length,
      modulesNotInAgenda: modules.filter(m => !sessions.includes(m)), sessions: sessions.length, breaks: q('[data-break]'),
      prices: q('.ctc-price'), reviews: q('.ctc-review'), pins: q('.ctc-pin') });
  }
  return out;
};

// ---------------------------------------------------------------- site check (Stage 0 · N4; read-only; a wp-admin tab)
// paths: the URLs to test, e.g. ['/', '/contact-us/', '/privacy-policy/', '/lunch-talks-in-<country>/']
kti.siteCheck = async (paths = ['/', '/contact-us/', '/about-us/', '/privacy-policy/']) => {
  const safe = async f => { try { return await f(); } catch (e) { return { error: String(e).slice(0, 120) }; } };
  const home = await safe(async () => {
    const t = await (await fetch('/', { credentials: 'omit', cache: 'no-store' })).text();
    const d = new DOMParser().parseFromString(t, 'text/html');
    return { sideHeader: /side-header-(left|right)/.exec(d.body.className)?.[0] || 'top header',
      fonts: [...new Set([...d.querySelectorAll('link[href*="fonts.googleapis"]')].flatMap(l =>
        [...new URL(l.href).searchParams.getAll('family')].map(f => f.split(':')[0])))],
      generator: d.querySelector('meta[name=generator]')?.content || null };
  });
  const plugins = await safe(async () => (await kti.rest('plugins?_fields=name,version,status'))
    .filter(p => /forminator|wp mail smtp|yoast|wpforms|wps hide login|elementor|avada/i.test(p.name))
    .map(p => `${p.name} ${p.version} (${p.status})`));
  const theme = await safe(async () => (await kti.rest('themes?status=active&_fields=name,version'))
    .map(t => `${t.name?.rendered || t.name} ${t.version}`));
  const smtp = await safe(async () => {
    const d = new DOMParser().parseFromString(await (await fetch('/wp-admin/admin.php?page=wp-mail-smtp')).text(), 'text/html');
    return { from: d.querySelector('[name="wp-mail-smtp[mail][from_email]"]')?.value || null,
      fromName: d.querySelector('[name="wp-mail-smtp[mail][from_name]"]')?.value || null };
  });
  const templates = [...document.querySelectorAll('#page_template option')].map(o => o.textContent.trim());
  const urls = await Promise.all(paths.map(p => fetch(p, { credentials: 'omit', cache: 'no-store' })
    .then(r => [p, r.status]).catch(() => [p, 'ERR'])));
  return { checked: new Date().toISOString().slice(0, 10), home, theme, plugins, smtp,
    templates: templates.length ? templates : '(open a page editor to list the page templates)', urls,
    serverErrors: urls.filter(([, s]) => s !== 200).length };
};

// ---------------------------------------------------------------- Forminator export / import (Stage 0 · N6)
// Names recorded on Pakistan 2026-11-20 (shared/rules/forminator-form.md). Check the result on first use of this helper.
kti.formExport = async id => {
  const fd = new FormData();
  fd.set('action', 'forminator_load_export_form_popup'); fd.set('_ajax_nonce', forminatorData.formExportNonce); fd.set('id', id);
  const r = await (await fetch(ajaxurl, { method: 'POST', body: fd, credentials: 'same-origin' })).json();
  const html = typeof r.data === 'string' ? r.data : JSON.stringify(r.data);
  const m = html.match(/\.val\(\s*JSON\.stringify\(([\s\S]*?)\)\s*\)/) || html.match(/<textarea[^>]*>([\s\S]*?)<\/textarea>/);
  if (!m) throw new Error('export JSON not found in the reply: export it by hand (Forminator → Forms → Export)');
  window._formJson = m[1].trim();                       // kept between calls
  return { id, bytes: window._formJson.length, note: 'in window._formJson; localise it, then check it with shared/tools/check-form.py' };
};
kti.formImport = async json => {                       // creates a NEW form on this site: only with the user's go-ahead
  const btn = document.querySelector('[data-nonce][data-modal*="import"], .forminator-import-forms [data-nonce], button[data-nonce]');
  const fd = new FormData();
  fd.set('action', 'forminator_save_import_form_popup'); fd.set('_ajax_nonce', btn?.dataset.nonce || '');
  fd.set('importable', typeof json === 'string' ? json : JSON.stringify(json));
  const r = await (await fetch(ajaxurl, { method: 'POST', body: fd, credentials: 'same-origin' })).json();
  return { ok: !!r.success, data: r.data, note: 'record the new form ID in DOMAIN.md; re-export it and check it' };
};

// ---------------------------------------------------------------- old names (lt-, ct-, ctc-browser-helpers.js)
Object.assign(window, {
  ltSha: kti.sha, ltWait: kti.wait, ltGunzip: kti.gunzip, ltCurrent: kti.current, ltPaste: kti.paste, ltPreview: kti.preview,
  ltApply: d => kti.apply(d), ltPasteFull: (b, s) => kti.pasteFull(b, s),
  ctPostId: kti.id, ctRest: kti.rest, ctDecode: kti.decode, ctStatus: kti.status, ctSaveDraft: kti.saveDraft,
  ctApplyDraft: d => kti.apply(d), ctCheck: kti.check,
  ctcPostId: kti.id, ctcRest: kti.rest, ctcDecode: kti.decode, ctcStatus: kti.status, ctcFind: kti.find,
  ctcBackup: kti.backup, ctcSections: kti.courseSections, ctcCheck: kti.check,
});
})();
