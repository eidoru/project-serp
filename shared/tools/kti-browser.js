// KTI browser helpers: one file for every product (Lunch Talks, Customized, course pages, leadership, corporate and lunch mother pages).
// kti.help() lists them. Avada sites: one Code Block per page. Elementor sites: kti.el* below.
//
// Install once per site origin (it lives in localStorage, so it survives reloads) with the bridge, never by retyping:
//   python3 -I shared/tools/bridge.py send shared/tools/kti-browser.js --key ktiTools --site https://<host>
//   open the printed /send URL, then in that tab run the install line in shared/pipeline.md → The bridge.
// Then, in any signed-in tab of that site (wp-admin or the front end):  eval(localStorage.ktiTools); kti.help()
// Every job prints kti.version first; when it differs from this file's, install again.
//
// Saving ("any changes from now on to the web page is a direct update. And you will perform the
// updates for me."): changes go straight to WordPress by REST. A published page is Updated (live at once), a draft is
// saved as a draft. WordPress keeps a revision of every save (kti.page shows how many), and live-page.html on disk holds
// the page as it was before the job's first change. Before every save: the sha you pass must be the one saved now
// (nobody else changed the page) and kti.lint must pass. After it: the saved sha is read back. A draft is published only
// when the user says so in chat (kti.settings … {publish: true}); a new country's draft page is pushed onto the live page
// only then too (kti.push, shared/pipeline.md → Draft page and push). Nothing here deletes anything, changes Visibility,
// changes a published page's slug, or saves another page than the ID given.

(() => {
const kti = window.kti = {};
kti.version = '2026-12-22c';

// ---------------------------------------------------------------- basics
kti.sha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))]
  .slice(0, 8).map(b => b.toString(16).padStart(2, '0')).join('');
kti.wait = ms => new Promise(r => setTimeout(r, ms));
// Throttled requests (ideas 58 + 71): never fire a whole page's links at once. The old Promise.all sweep
// (~240 requests) took one site to ~49 PHP processes and got this machine rate-limited on another: a burst of
// Cloudflare 520/522/524 means the origin is overloaded, not CDN noise. task(item) → [item, status, …]; at most `limit`
// run at a time, `pause` ms between batches; then every 5xx or 'ERR' is retried once, one at a time, `retryAfter` ms
// after the sweep (and again after any retry that still fails), `gap` ms between retries otherwise.
kti.transient = s => s === 'ERR' || (typeof s === 'number' && s >= 500);
kti.throttle = async (items, task, { limit = 4, pause = 150, retryAfter = 1500, gap = 400, retry = r => kti.transient(r[1]) } = {}) => {
  const out = [];
  for (let i = 0; i < items.length; i += limit) {
    if (i) await kti.wait(pause);
    out.push(...await Promise.all(items.slice(i, i + limit).map(task)));
  }
  let wait = retryAfter;
  for (let i = 0; i < out.length; i++) if (retry(out[i])) {
    await kti.wait(wait); out[i] = await task(items[i]); wait = retry(out[i]) ? retryAfter : gap;
  }
  return out;
};
// Link/image probe, logged out: HEAD (no body), GET once the site answers HEAD with 405/501. → [[path, status, redirectedTo], …]
kti.probe = async (paths, opts) => {
  let get = false;
  const one = async p => {
    try {
      let y = get ? null : await fetch(p, { method: 'HEAD', credentials: 'omit' });
      if (!y || y.status === 405 || y.status === 501) { get = true; y = await fetch(p, { credentials: 'omit' }); y.body?.cancel?.().catch(() => {}); }
      return [p, y.status, y.redirected ? new URL(y.url).pathname : ''];
    } catch { return [p, 'ERR', '']; }
  };
  return kti.throttle(paths, one, opts);
};
const bytesToB64 = buf => { let bin = ''; for (let i = 0; i < buf.length; i += 0x8000) bin += String.fromCharCode(...buf.subarray(i, i + 0x8000)); return btoa(bin); };
const b64ToBytes = b64 => Uint8Array.from(atob(b64.replace(/\s+/g, '')), c => c.charCodeAt(0));
kti.b64enc = s => bytesToB64(new TextEncoder().encode(s));
kti.b64dec = b64 => new TextDecoder().decode(b64ToBytes(b64));
kti.gunzip = async b64 => await new Response(new Blob([b64ToBytes(b64)]).stream().pipeThrough(new DecompressionStream('gzip'))).text();
kti.gzipB64 = async s => bytesToB64(new Uint8Array(await new Response(new Blob([s]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer()));
const size = s => new TextEncoder().encode(s).length;

let NONCE = window.wpApiSettings?.nonce || null;
kti.nonce = async () => {
  if (NONCE) return NONCE;
  const t = (await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce', { credentials: 'same-origin', cache: 'no-store' })).text()).trim();
  if (!/^[0-9a-f]{10}$/.test(t)) throw new Error('not signed in on this site: the user signs in (wp-admin), then run it again');
  return NONCE = t;
};
// kti.rest('pages/123?context=edit') · kti.rest('pages/123', {method: 'POST', json: {…}}) · {raw: true} → the Response
kti.rest = async (path, { method = 'GET', json, raw = false, tries = 3 } = {}) => {
  for (let i = 1; ; i++) {
    const r = await fetch('/wp-json/wp/v2/' + path, { method, credentials: 'same-origin', cache: 'no-store',
      headers: { 'X-WP-Nonce': await kti.nonce(), ...(json ? { 'Content-Type': 'application/json' } : {}) },
      body: json ? JSON.stringify(json) : undefined });
    if (r.status >= 500 && method === 'GET' && i < tries) { await kti.wait(2500); continue; }   // the sites give 500s now and then
    if (raw) return r;
    const body = await r.json().catch(() => null);
    if (!r.ok) throw new Error(`REST ${method} ${path.split('?')[0]}: HTTP ${r.status} ${body?.code || ''} ${body?.message || ''}`.trim());
    return body;
  }
};
const TYPE = {};
kti.base = async id => {                               // 'pages' or 'posts' (a Lunch Talk staging post may be either)
  if (TYPE[id]) return TYPE[id];
  for (const t of ['pages', 'posts']) {
    const r = await kti.rest(`${t}/${id}?_fields=id`, { raw: true });
    if (r.ok) return TYPE[id] = t;
  }
  throw new Error(`no page or post ${id} on this site`);
};

// ---------------------------------------------------------------- the bridge (shared/tools/bridge.py)
// disk → browser: open the bridge's /send/<key> URL; it lands on <site>/robots.txt#kti=<key>.<sha>.<b64>; then this.
kti.receive = async () => {
  const m = location.hash.match(/^#kti=([A-Za-z0-9_-]{1,40})\.([0-9a-f]{16})\.(.+)$/);
  if (!m) throw new Error('no #kti=… payload in this tab: open the bridge /send/<key> URL in it first');
  const [, key, sha, b64] = m, text = await kti.gunzip(b64), got = await kti.sha(text);
  if (got !== sha) throw new Error(`sha ${got} ≠ ${sha}: open the /send URL again`);
  const where = key === 'ktiTools' ? 'ktiTools' : 'kti:' + key;
  localStorage.setItem(where, text);
  history.replaceState(null, '', location.pathname + location.search);
  return { key, sha, bytes: size(text), stored: `localStorage['${where}']` };
};
kti.load = key => { const s = localStorage.getItem('kti:' + key); if (s == null) throw new Error(`nothing received as ${key}`); return s; };
// browser → disk: this tab jumps to the bridge, which keeps the text; then bridge.py take <key> <dest> --sha <sha>.
kti.toDisk = async (key, text, port = 8765) => {
  if (!/^[A-Za-z0-9_-]{1,40}$/.test(key)) throw new Error('key: letters, digits, - and _ only');
  const sha = await kti.sha(text), b64 = await kti.gzipB64(text);
  setTimeout(() => { location.href = `http://127.0.0.1:${port}/recv#${key}.${sha}.${b64}`; }, 50);
  return { key, sha, bytes: size(text), next: `python3 -I shared/tools/bridge.py take ${key} <dest> --sha ${sha}` };
};

// ---------------------------------------------------------------- the Avada Code Block
const CODE = /\[fusion_code([^\]]*)\]([\s\S]*?)\[\/fusion_code\]/g;
kti.blocks = raw => [...(raw || '').matchAll(CODE)];
const isB64 = s => s.length > 0 && s.length % 4 === 0 && /^[A-Za-z0-9+/]+=*$/.test(s);
kti.decode = raw => {                                   // the page HTML inside the single Code Block (null if not exactly one)
  const b = kti.blocks(raw);
  if (b.length !== 1) return null;
  const body = b[0][2].trim();
  return isB64(body) ? kti.b64dec(body) : body;
};
const replaceBlock = (raw, html) => {
  const b = kti.blocks(raw)[0], enc = isB64(b[2].trim()) || !b[2].trim();
  const block = `[fusion_code${b[1]}]${enc ? kti.b64enc(html) : html}[/fusion_code]`;
  return raw.slice(0, b.index) + block + raw.slice(b.index + b[0].length);
};
// A first paste: one full-width container → one column → one Code Block (Code Block encoding On = base64, DOMAIN.md).
kti.wrap = (html, encoded = true) => '[fusion_builder_container type="flex" hundred_percent="yes" hundred_percent_height="no" '
  + 'padding_top="0px" padding_right="0px" padding_bottom="0px" padding_left="0px" margin_top="0px" margin_bottom="0px" '
  + 'flex_column_spacing="0px"][fusion_builder_row][fusion_builder_column type="1_1" layout="1_1" spacing="0px" '
  + 'padding_top="0px" padding_right="0px" padding_bottom="0px" padding_left="0px" margin_top="0px" margin_bottom="0px" '
  + `first="true" last="true"][fusion_code]${encoded ? kti.b64enc(html) : html}[/fusion_code][/fusion_builder_column]`
  + '[/fusion_builder_row][/fusion_builder_container]';

// ---------------------------------------------------------------- the Elementor page
// shared/rules/elementor/saving.md: _elementor_data = ONE full-width container holding the page as
// widgets, in order: HTML widget · shortcode widget (the enquiry, with [forminator_form]) · HTML widget.
// On disk and in kti.html/grep/edit the page is ONE text: the widgets' HTML joined by marker comments
//   <part 1>\n<!--kti:el:shortcode-->\n<part 2>\n<!--kti:el:html-->\n<part 3>
// A page with NO form (user: the enquiry section removed, the buttons go to
// /contact/) is ONE HTML widget: the text has no markers. (the builder writes it so). The same joined text is saved as the post `content` (what Yoast and search read), so
// `content` always equals the widgets. Elementor's own editor is never opened on these pages.
const EL_MARK = /\n?<!--kti:el:(shortcode|html)-->\n?/;
kti.elSplit = text => {                                 // joined text → [{type, text}]
  const bits = text.split(EL_MARK), parts = [{ type: 'html', text: bits[0] }];
  for (let i = 1; i < bits.length; i += 2) parts.push({ type: bits[i], text: bits[i + 1] });
  return parts;
};
kti.elJoin = parts => parts.map((p, i) => (i ? `\n<!--kti:el:${p.type}-->\n` : '') + p.text).join('');
const elId = () => [...crypto.getRandomValues(new Uint8Array(4))].map(b => b.toString(16).padStart(2, '0')).join('').slice(0, 7);
const elWidgets = data => {                             // the page's widgets, or null if it is not one container of html/shortcode widgets
  let j; try { j = typeof data === 'string' ? JSON.parse(data) : data; } catch { return null; }
  if (!Array.isArray(j) || j.length !== 1 || j[0].elType !== 'container') return null;
  const w = j[0].elements || [];
  if (!w.length || w.some(e => e.elType !== 'widget' || !['html', 'shortcode'].includes(e.widgetType))) return null;
  return { tree: j, widgets: w };
};
kti.elDecode = data => {                                // _elementor_data → the joined page text (null if not our shape)
  const e = elWidgets(data);
  return e && kti.elJoin(e.widgets.map(w => ({ type: w.widgetType, text: w.settings?.[w.widgetType === 'html' ? 'html' : 'shortcode'] ?? '' })));
};
// The page's _elementor_data for this joined text. old: the saved data → widget ids and other settings are kept.
kti.elEncode = (text, old = null) => {
  const parts = kti.elSplit(text), prev = old && elWidgets(old);
  const shape = parts.map(p => p.type).join();
  if (shape !== 'html,shortcode,html' && shape !== 'html')
    throw new Error(`the page must be 3 parts html · shortcode · html, or one html part when it has no form (got ${parts.map(p => p.type).join(' · ')})`);
  if (shape === 'html' && /\[forminator_form\b/.test(text)) throw new Error('a [forminator_form] needs the shortcode widget: html · shortcode · html');
  if (shape !== 'html' && /\[forminator_form\b/.test(parts[0].text + parts[2].text)) throw new Error('a [forminator_form] outside the shortcode widget (Elementor HTML widgets do not run shortcodes)');
  const box = prev?.tree[0] || { id: elId(), elType: 'container', isInner: false, elements: [], settings: { content_width: 'full', flex_direction: 'column',
    flex_gap: { column: '0', row: '0', isLinked: true, unit: 'px', size: 0 }, padding: { top: '0', right: '0', bottom: '0', left: '0', unit: 'px', isLinked: true } } };
  const elements = parts.map((p, i) => {
    const w = prev?.widgets[i]?.widgetType === p.type ? prev.widgets[i] : { id: elId(), elType: 'widget', isInner: false, widgetType: p.type, settings: {}, elements: [] };
    const { _element_cache, ...ws } = w.settings || {};   // (a test setting, dropped: the stale copy is cleared by kti.elFlush)
    return { ...w, settings: { ...ws, [p.type === 'html' ? 'html' : 'shortcode']: p.text } };
  });
  const { _element_cache, ...boxSettings } = box.settings || {};
  const json = JSON.stringify([{ ...box, settings: boxSettings, elements }]);
  if (kti.elDecode(json) !== text) throw new Error('Elementor encode/decode check failed: nothing saved');
  return json;
};
kti.elMeta = async (id, fields = 'meta,template,content,status') => {
  const p = await kti.rest(`${await kti.base(id)}/${id}?context=edit&_fields=id,${fields}`);
  return p;
};
// The meta a new Elementor page copies from a page of the site (Astra layout and title options; never its content)
kti.elLayout = async fromId => {
  const { meta = {}, template } = await kti.elMeta(fromId, 'meta,template');
  const keep = Object.fromEntries(Object.entries(meta).filter(([k, v]) => v != null && v !== '' && !/^_elementor|^_joinchat$|^footnotes$/.test(k)));
  return { template, meta: keep };
};
// Create the DRAFT Elementor page (never publishes). html: the joined text or 'kti:<key>'. layoutFrom: a page whose Astra
// meta to copy (the live page). Refuses a taken slug, a lint error, or a page that does not read back the same.
kti.elCreate = async ({ title, slug, html, formId = null, layoutFrom, template = 'elementor_header_footer' }) => {
  if (!title || !slug || !html || !layoutFrom) throw new Error('kti.elCreate({title, slug, html, layoutFrom}) needs all four');
  const src = html.startsWith('kti:') ? kti.load(html.slice(4)) : html;
  await slugFree(slug, await kti.base(layoutFrom));
  const lint = kti.lint(src, { formId, strict: true });
  if (lint.errors.length) throw new Error('lint: ' + lint.errors.join(' · '));
  const data = kti.elEncode(src), lay = await kti.elLayout(layoutFrom);
  const meta = { ...lay.meta, _elementor_edit_mode: 'builder', _elementor_template_type: 'wp-page', _elementor_data: data };
  const type = await kti.base(layoutFrom);
  const p = await kti.rest(type, { method: 'POST', json: { title, slug, status: 'draft', template, content: src, meta } });
  const flush = await kti.elFlush(p.id);                 // Elementor's own save once: version meta, CSS, no stale copy later
  return { ...(await saved(p.id, src, null, lint.warnings, { flushed: flush.flushed })), slug: p.slug, slugOk: p.slug === slug, template: p.template,
    astraFrom: layoutFrom, edit: `${location.origin}/wp-admin/post.php?post=${p.id}&action=edit`,
    preview: `${location.origin}/?page_id=${p.id}&preview=true` };
};
kti.elPut = (id, src, opts = {}) => kti.saveHtml(id, src.startsWith('kti:') ? kti.load(src.slice(4)) : src, opts);
// Elementor keeps a rendered copy of each page (Element Caching, Elementor → Settings → Performance; often 24 h) that
// only Elementor's own save clears: after a REST save the page kept showing the old HTML.
// elFlush re-sends the SAME widgets through Elementor's save (admin-ajax elementor_ajax → save_builder, the call its
// editor makes; no editor is opened), which clears that copy and the page CSS, then puts `content` back (Elementor
// rewrites it as plain text) and the template and theme meta it resets (it cleared template elementor_header_footer and
// Astra's site-post-title "disabled", so the theme printed a second H1). The status is kept.
// kti.saveHtml / elCreate call it after every Elementor save.
// The template and theme meta it puts back are the ones it reads at its start, with a FLOOR (idea 47): a save
// that failed half-way (Cloudflare 524 → 520, twice) had already let Elementor blank them, so "what it read"
// was blank too. A blank template or a blank house meta key is therefore taken from EL_HOUSE (the layout every one of our
// Elementor pages has: DOMAIN.md → Page options to set), or from opts.layout = {template, meta} when a page differs.
const EL_HOUSE = { template: 'elementor_header_footer', meta: { 'site-post-title': 'disabled', 'site-content-layout': 'page-builder',
  'ast-site-content-layout': 'full-width-container', 'site-sidebar-layout': 'no-sidebar', 'ast-featured-img': 'disabled' } };
const blank = v => v == null || v === '' || v === 'default';
const elWant = (p, layout = EL_HOUSE) => {                // the template + theme meta page p must keep
  const meta = {};
  for (const [k, v] of Object.entries(p.meta || {})) if (!/^_elementor|^_joinchat$|^footnotes$/.test(k) && v != null) meta[k] = v;
  for (const [k, v] of Object.entries(layout.meta || {})) if (k in (p.meta || {}) && blank(meta[k])) meta[k] = v;
  return { template: blank(p.template) ? layout.template : p.template, meta };
};
kti.elLayoutCheck = p => {                               // what an Elementor page of ours is missing (kti.page shows it)
  const miss = [];
  if (p.template !== EL_HOUSE.template) miss.push(`template ${p.template || '(default)'}`);
  for (const [k, v] of Object.entries(EL_HOUSE.meta)) if (k in (p.meta || {}) && p.meta[k] !== v) miss.push(`${k} ${p.meta[k] || '(blank)'}`);
  return miss;
};
kti.elFlush = async (id, { layout } = {}) => {
  const p = await kti.rest(`${await kti.base(id)}/${id}?context=edit&_fields=status,content,meta,template`);
  const html = kti.elDecode(p.meta?._elementor_data);
  if (html == null) throw new Error(`page ${id} is not an Elementor page of ours`);
  const want = elWant(p, layout || EL_HOUSE);
  // Elementor's ajax nonce: on the Pages list up to Elementor 3.x; Elementor 4.x prints it only on its own admin pages
  // (Elementor 4.4.3), so fall back to Elementor's settings page.
  let nonce = null;
  for (const u of ['/wp-admin/edit.php?post_type=page', '/wp-admin/admin.php?page=elementor']) {
    const adm = await (await fetch(u, { credentials: 'same-origin', cache: 'no-store' })).text();
    const cfg = adm.match(/elementorCommonConfig\s*=\s*(\{[\s\S]*?\});/);
    try { nonce = cfg && JSON.parse(cfg[1]).ajax?.nonce; } catch (e) { nonce = null; }
    if (nonce) break;
  }
  if (!nonce) throw new Error('no Elementor nonce on wp-admin (signed in?)');
  const fd = new FormData();
  fd.set('action', 'elementor_ajax'); fd.set('_nonce', nonce); fd.set('editor_post_id', String(id)); fd.set('initial_document_id', String(id));
  fd.set('actions', JSON.stringify({ save_builder: { action: 'save_builder', data: { status: p.status, elements: JSON.parse(p.meta._elementor_data) } } }));
  const j = await (await fetch('/wp-admin/admin-ajax.php', { method: 'POST', body: fd, credentials: 'same-origin' })).json().catch(() => null);
  const ok = !!(j?.success && j.data?.responses?.save_builder?.success);
  const a = await kti.rest(`${await kti.base(id)}/${id}?context=edit&_fields=status,content,meta,template`);
  if (kti.elDecode(a.meta?._elementor_data) !== html) throw new Error(`Elementor's save changed the widgets of ${id}: check it (WordPress → Revisions)`);
  if (a.status !== p.status) throw new Error(`Elementor's save changed the status of ${id}: ${p.status} → ${a.status}`);
  const fix = {}, metaFix = {};
  if (a.content?.raw !== html) fix.content = html;
  if (a.template !== want.template) fix.template = want.template;
  for (const [k, v] of Object.entries(want.meta)) if (JSON.stringify(a.meta?.[k]) !== JSON.stringify(v)) metaFix[k] = v;
  if (Object.keys(metaFix).length) fix.meta = metaFix;
  for (let i = 1; Object.keys(fix).length; i++) {       // the put-back is the step a 520 must not skip: retry it
    try { await kti.rest(`${await kti.base(id)}/${id}`, { method: 'POST', json: fix }); break; }
    catch (e) { if (!/HTTP 5\d\d/.test(e.message) || i === 3) throw e; await kti.wait(4000); }
  }
  const b = await kti.rest(`${await kti.base(id)}/${id}?context=edit&_fields=template,meta`);
  const lost = Object.keys(metaFix).filter(k => JSON.stringify(b.meta?.[k]) !== JSON.stringify(metaFix[k]));
  if (b.template !== want.template || lost.length) throw new Error(`after Elementor's save, ${id} lost template/meta: ${b.template} · ${lost.join(', ')}: run kti.elFlush(${id}) again`);
  const floor = [...(blank(p.template) ? ['template'] : []), ...Object.keys(EL_HOUSE.meta).filter(k => k in (p.meta || {}) && blank(p.meta[k]))];
  return { id, flushed: ok, status: a.status, restored: Object.keys(fix).filter(k => k !== 'meta').concat(Object.keys(metaFix)),
    ...(floor.length ? { fromHouse: floor } : {}) };
};

// ---------------------------------------------------------------- read
// A page's HTML: the single Avada Code Block, or the Elementor widgets joined (above). kind: 'avada' | 'elementor' | null
const decodePage = p => {
  const raw = p.content?.raw || '';
  const el = p.meta?._elementor_edit_mode === 'builder' && p.meta?._elementor_data ? kti.elDecode(p.meta._elementor_data) : null;
  if (el != null) return { kind: 'elementor', html: el, raw, data: p.meta._elementor_data, contentInStep: raw === el };
  const html = kti.decode(raw);
  return { kind: html == null ? null : 'avada', html, raw };
};
kti.page = async id => {
  const base = await kti.base(id);
  const p = await kti.rest(`${base}/${id}?context=edit&_fields=id,status,title,link,slug,modified,template,featured_media,content,meta`);
  const dp = decodePage(p), raw = dp.raw, html = dp.html;
  const rv = await kti.rest(`${base}/${id}/revisions?per_page=1&_fields=id`, { raw: true });
  return { id: p.id, status: p.status, website: p.status === 'publish' ? 'live' : p.status, title: p.title?.raw,
    link: p.link, slug: p.slug, modified: p.modified, template: p.template, featured: p.featured_media,
    builder: dp.kind, codeBlocks: kti.blocks(raw).length, rawBytes: size(raw), rawSha: await kti.sha(raw),
    ...(dp.kind === 'elementor' ? { contentInStep: dp.contentInStep, widgets: elWidgets(dp.data).widgets.map(w => w.widgetType).join(' · '),
      layoutMissing: kti.elLayoutCheck(p) } : {}),   // [] = template + Astra meta as every Elementor page of ours (idea 47)
    sha: html == null ? null : await kti.sha(html), bytes: html == null ? null : size(html),
    revisions: +rv.headers.get('X-WP-Total') || 0, kti: kti.version };
};
kti.html = async id => {                               // the decoded page HTML (kept in window._kti[id]; returns only its size)
  const base = await kti.base(id);
  const dp = decodePage(await kti.rest(`${base}/${id}?context=edit&_fields=content,meta`)), raw = dp.raw, html = dp.html;
  if (html == null) throw new Error(`page ${id} has ${kti.blocks(raw).length} Code Blocks (need 1) and no Elementor page of ours`);
  (window._kti ||= {})[id] = { raw, html, kind: dp.kind, data: dp.data };
  return { id, sha: await kti.sha(html), bytes: size(html) };
};
// Snippets around every match, to write kti.edit's find strings from: kti.grep(id, 'lt-hero__img', {ctx: 160})
kti.grep = async (id, pattern, { ctx = 120, max = 12, flags = 'g' } = {}) => {
  const { sha } = await kti.html(id), s = window._kti[id].html;
  const re = pattern instanceof RegExp ? new RegExp(pattern.source, pattern.flags.includes('g') ? pattern.flags : pattern.flags + 'g')
    : new RegExp(pattern.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), flags);
  const hits = [...s.matchAll(re)];
  return { id, sha, count: hits.length, hits: hits.slice(0, max).map(m => ({ at: m.index,
    text: s.slice(Math.max(0, m.index - ctx), m.index + m[0].length + ctx) })) };
};
kti.backup = async id => {                             // the SAVED content (shortcodes and all), for live-page.html
  const base = await kti.base(id);
  const raw = (await kti.rest(`${base}/${id}?context=edit&_fields=content`)).content?.raw;
  if (raw == null) throw new Error('nothing to back up');
  (window._kti ||= {})[id] = { ...(window._kti?.[id] || {}), raw };
  return { id, bytes: size(raw), sha: await kti.sha(raw),
    next: `await kti.toDisk('live-page', window._kti[${id}].raw)  → then bridge.py take live-page <P>/live-page.html --sha …` };
};
kti.find = async q => (await Promise.all(['pages', 'posts'].map(t => kti.rest(`${t}?search=${encodeURIComponent(q)}&per_page=20&status=publish,draft,private&_fields=id,title,link,status,template`)
  .then(list => list.map(p => ({ id: p.id, type: t, title: p.title?.rendered, link: p.link, status: p.status, template: p.template }))).catch(() => [])))).flat();
kti.media = async name => (await kti.rest(`media?search=${encodeURIComponent(name.replace(/\.[a-z]+$/i, ''))}&per_page=20&_fields=id,source_url,alt_text,media_details`))
  .map(m => ({ id: m.id, file: m.source_url.split('/wp-content/uploads/')[1], url: m.source_url, width: m.media_details?.width,
    height: m.media_details?.height, kb: Math.round((m.media_details?.filesize || 0) / 1024), alt: m.alt_text,
    sizes: m.media_details?.sizes || {} }));

// ---------------------------------------------------------------- lint (the same checks as shared/tools/check-page.py)
// faq: how many FAQs the page must have (default 10, design rule D7); a page whose wrapper carries data-faq="0" (the lunch
// mother page from its own mock-ups, which have none) needs that many, so every save path checks it unchanged
kti.lint = (html, { formId = null, final = false, strict = false, faq = null } = {}) => {
  const errors = [], warnings = [];
  const x = (html.match(/class="([a-z]+)-page\b/) || [])[1];
  if (!x) errors.push('no <prefix>-page wrapper');
  const body = html.replace(/<style\b[\s\S]*?<\/style>|<script\b[\s\S]*?<\/script>/g, ' ');
  const text = body.replace(/<[^>]+>/g, ' ');
  const h1 = (body.match(/<h1\b/g) || []).length;
  if (h1 !== 1) errors.push(`${h1} H1 (need exactly 1)`);
  const det = body.match(/<details\b[^>]*>/g) || [];
  const wantFaq = faq ?? +((html.match(/class="[a-z]+-page\b[^>]*\sdata-faq="(\d+)"/) || [])[1] ?? 10);
  if (det.length !== wantFaq) errors.push(`${det.length} FAQs (need ${wantFaq})`);
  if (det.some(d => /\sopen(\s|>|=)/.test(d))) errors.push('an FAQ is open on load');
  const forms = [...body.matchAll(/\[forminator_form id="(\d+)"\]/g)].map(m => m[1]);
  if (formId && (forms.length !== 1 || forms[0] !== String(formId))) errors.push(`form ids [${forms}] ≠ ${formId}`);
  if (/\[wpforms\b/i.test(body)) errors.push('a WPForms shortcode (Forminator only)');
  const emails = [...new Set(body.match(/[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z.]{2,}/g) || [])]
    .filter(e => e.toLowerCase() !== 'contact@knowlesti.sg');
  if (emails.length) errors.push('emails other than contact@knowlesti.sg: ' + emails.join(', '));
  if (/style="[^"]*url\(\s*["']?data:/.test(html)) errors.push('url(data:…) inside style="" (WordPress strips it)');
  const ids = [...body.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]), dup = [...new Set(ids.filter((v, i) => ids.indexOf(v) !== i))];
  if (dup.length) errors.push('duplicate ids: ' + dup.slice(0, 8).join(', '));
  for (const w of ['Lorem', 'undefined', 'NaN', 'TBD']) if (new RegExp(`\\b${w}\\b`).test(text)) errors.push(`"${w}" in the text`);
  const plain = text.replace(/&ndash;|&#8211;/g, '–').replace(/&copy;|&#169;/g, '©');
  const years = [...plain.matchAll(/©\s*(\d{4}(?:\s*[–-]\s*\d{4})?)/g)].map(m => m[1].replace(/\s/g, '').replace('-', '–'));
  const siteFooter = /class="[a-z]+-page\b[^>]*\sdata-site-footer\b/.test(html);   // the site's own footer is the global KTI footer (Elementor sites)
  if ((!years.length && !siteFooter) || years.some(y => y !== '2026–2027')) errors.push(`footer © ${years.join(', ') || 'missing'}: must be © 2026–2027`);
  const sb = (html.match(/data-standin=/g) || []).length, ph = (html.match(/data-placeholder=/g) || []).length;
  if (sb || ph) (final ? errors : warnings).push(`${sb} stand-in photo(s), ${ph} placeholder review(s)`);
  if (x) {                                              // design rule U21: 2 or 3 sections without a handwritten line between two with one
    const at = body.split(/<section\b/).slice(1).map((s, i) => new RegExp(`class="[^"]*\\b${x}-hand\\b`).test(s) ? i : -1).filter(i => i >= 0);
    // an error for a new build and the final check; a warning on tweaks (pages built before the rule)
    // a page whose wrapper carries data-lint-allow="U21" differs on purpose (the user's call, logged in review-notes.md)
    const allowed = /\sdata-lint-allow="[^"]*\bU21\b/.test(html);
    if (at.some((a, i) => i && ![3, 4].includes(a - at[i - 1]))) ((final || strict) && !allowed ? errors : warnings).push(`handwritten lines in sections ${at.join(', ')} (U21: gaps of 3 or 4${allowed ? '; allowed on this page' : ''})`);
  }
  return { ok: !errors.length, errors, warnings };
};

// ---------------------------------------------------------------- save (REST; a published page goes live at once)
const saved = async (id, html, before, warnings, extra = {}) => {   // reads the page back
  const after = await kti.page(id), sha = await kti.sha(html);
  if (after.sha !== sha) throw new Error(`saved, but page ${id} now reads ${after.sha} ≠ ${sha}: check it (kti.page)`);
  if (after.builder === 'elementor' && !after.contentInStep) extra = { ...extra, warning: 'content ≠ widgets: save again' };
  return { id, website: after.status === 'publish' ? 'live (updated)' : `${after.status} saved`, sha, before,
    bytes: size(html), modified: after.modified, revisions: after.revisions, warnings, ...extra };
};
kti.saveHtml = async (id, html, { expectSha, force = false, formId = null, final = false, strict = false, faq = null } = {}) => {   // faq: while an FAQ option round has 2 sets
  const base = await kti.base(id);
  const p = await kti.rest(`${base}/${id}?context=edit&_fields=id,status,content,meta`);
  const dp = decodePage(p), raw = dp.raw, n = kti.blocks(raw).length;
  if (dp.kind !== 'elementor' && n !== 1) throw new Error(`page ${id} has ${n} Code Blocks (need 1): the first paste is kti.put(id, html, {wrap: true, expectRaw})`);
  const old = dp.html, before = await kti.sha(old);
  if (!force && !expectSha) throw new Error('pass {expectSha: <the sha you last read or saved>}');
  if (!force && before !== expectSha) throw new Error(`page ${id} is ${before}, not ${expectSha}: it changed since you read it. Read it again first`);
  const lint = kti.lint(html, { formId, final, strict, faq });
  if (lint.errors.length && !force) throw new Error('lint: ' + lint.errors.join(' · '));
  const el = dp.kind === 'elementor';
  const json = el ? { content: html, meta: { _elementor_data: kti.elEncode(html, dp.data) } } : { content: replaceBlock(raw, html) };
  if (!el && kti.decode(json.content) !== html) throw new Error('encode/decode check failed: nothing saved');
  if (old === html && (!el || (dp.contentInStep && json.meta._elementor_data === dp.data))) return { id, unchanged: true, sha: before };
  localStorage.setItem('kti:undo:' + id, old);          // kti.undo(id) puts this back
  try { await kti.rest(`${base}/${id}`, { method: 'POST', json }); }
  catch (e) { if (!/HTTP 5\d\d/.test(e.message)) throw e; await kti.wait(3000); }   // a 500 may still have saved: read back
  const flush = el ? await kti.elFlush(id) : null;       // Elementor: clear its rendered copy (elFlush)
  return saved(id, html, before, lint.warnings, flush ? { flushed: flush.flushed } : {});
};
// Change only what the ops name: [[find, replace], [find, replace, 'all'], [regexSource, replace, 're']].
// Each plain find must match exactly once (or 'all'). Write finds from kti.grep snippets, never from memory.
kti.edit = async (id, ops, opts = {}) => {
  const { sha } = await kti.html(id);
  let s = window._kti[id].html;
  const counts = [];
  for (const op of ops) {
    const [find, rep, mode] = op;
    if (mode === 're') {
      const re = new RegExp(find, 'g'), n = (s.match(re) || []).length;
      if (!n) throw new Error(`regex matches nothing: ${find.slice(0, 80)}`);
      s = s.replace(re, rep); counts.push(n);
    } else {
      const n = s.split(find).length - 1;
      if (!n) throw new Error(`not found: ${find.slice(0, 100)}`);
      if (n > 1 && mode !== 'all') throw new Error(`found ${n}× (need exactly 1; add context or 'all'): ${find.slice(0, 100)}`);
      s = s.split(find).join(rep); counts.push(n);
    }
  }
  return { ...(await kti.saveHtml(id, s, opts)), counts, read: sha };
};
// The whole page HTML (a string, or 'kti:<key>' from the bridge). wrap: true = the first paste: the old saved content is
// replaced by one container + one Code Block; pass expectRaw = the sha of the saved content you backed up (kti.backup).
kti.put = async (id, src, { wrap = false, encoded = true, expectRaw, ...opts } = {}) => {
  const html = src.startsWith('kti:') ? kti.load(src.slice(4)) : src;
  if (!wrap) return kti.saveHtml(id, html, opts);
  const base = await kti.base(id);
  const raw = (await kti.rest(`${base}/${id}?context=edit&_fields=content`)).content?.raw || '';
  const rawSha = await kti.sha(raw);
  if (!opts.force && rawSha !== expectRaw) throw new Error(`saved content is ${rawSha}, not the backed-up ${expectRaw}: back it up again first`);
  const lint = kti.lint(html, { ...opts, strict: true });
  if (lint.errors.length && !opts.force) throw new Error('lint: ' + lint.errors.join(' · '));
  localStorage.setItem('kti:undo-raw:' + id, raw);
  try { await kti.rest(`${base}/${id}`, { method: 'POST', json: { content: kti.wrap(html, encoded) } }); }
  catch (e) { if (!/HTTP 5\d\d/.test(e.message)) throw e; await kti.wait(3000); }
  return saved(id, html, rawSha, lint.warnings, { firstPaste: true });
};
kti.undo = async (id, opts = {}) => {                  // put back the HTML saved before the last kti.saveHtml / edit / swap
  const old = localStorage.getItem('kti:undo:' + id);
  if (old == null) throw new Error('nothing to undo here (or use WordPress → Revisions)');
  const { sha } = await kti.html(id);
  return kti.saveHtml(id, old, { ...opts, expectSha: sha, force: opts.force });
};
const slugFree = async (slug, type = 'pages') => {
  const taken = await kti.rest(`${type}?slug=${encodeURIComponent(slug)}&status=publish,draft,private,pending,future&_fields=id,status`);
  if (taken.length) throw new Error(`slug ${slug} is taken by ${type.slice(0, -1)} ${taken[0].id} (${taken[0].status}): stop and ask the user`);
};
// The DRAFT page of a job, Avada sites (every product's new country works on a new draft page, pushed
// to the live page when the user is satisfied: shared/pipeline.md → Draft page and push). One Code Block, made by REST.
// like: the live page's ID → the draft is the same type (a Lunch Talk staging post may be a post) and takes its template
// unless one is given. Refuses a taken slug. Never publishes.
kti.create = async ({ title, slug, html, template, like = null, encoded = true, formId = null }) => {
  if (!title || !slug || !html) throw new Error('kti.create({title, slug, html, like}) needs title, slug and html');
  const src = html.startsWith('kti:') ? kti.load(html.slice(4)) : html;
  const type = like ? await kti.base(like) : 'pages';
  await slugFree(slug, type);
  const lint = kti.lint(src, { formId, strict: true });
  if (lint.errors.length) throw new Error('lint: ' + lint.errors.join(' · '));
  const tpl = template || (like && (await kti.rest(`${type}/${like}?context=edit&_fields=template`)).template) || '100-width.php';
  const p = await kti.rest(type, { method: 'POST', json: { title, slug, status: 'draft', template: tpl, content: kti.wrap(src, encoded) } });
  return { ...(await saved(p.id, src, null, lint.warnings)), slug: p.slug, slugOk: p.slug === slug, type, template: p.template,
    edit: `${location.origin}/wp-admin/post.php?post=${p.id}&action=edit`,
    preview: `${location.origin}/?${type === 'posts' ? 'p' : 'page_id'}=${p.id}&preview=true` };
};
// PUSH the draft onto the live page (idea 48; only when the user says so in chat). Every product, Avada or Elementor:
// the live page gets the draft's saved content (Avada: the Code Block container; Elementor: _elementor_data + content +
// edit mode), its template and theme meta (Elementor/Astra), and its featured image if it has one. Kept on the live page:
// title, slug, status, parent, author, Yoast (unless the user asked). Refuses when:
//   expectSha ≠ the draft's page sha (the last audit row) · expectLive ≠ the live page's rawSha now (the sha of its saved
//   content: the backup's `live-page` sha before the first push, the last push's `rawSha` after) · the live page is not
//   published (pass {anyStatus: true} only for a test page) · the draft fails kti.lint.
// Avada: the page options (title bar, footer, slideshow) are not in REST: the result's `next` says to run kti.options()
// + kti.editorSave({expectId: live}) in a fresh editor tab of the live page (once, after the first push).
kti.push = async (draftId, liveId, { expectSha, expectLive, formId = null, featured = true, anyStatus = false } = {}) => {
  if (!expectSha || !expectLive) throw new Error('kti.push(draft, live, {expectSha: <draft sha, last audit row>, expectLive: <live rawSha now>})');
  if (+draftId === +liveId) throw new Error('draft and live are the same page');
  const dBase = await kti.base(draftId), lBase = await kti.base(liveId);
  const F = 'id,status,slug,parent,title,link,content,meta,template,featured_media';
  const d = await kti.rest(`${dBase}/${draftId}?context=edit&_fields=${F}`), l = await kti.rest(`${lBase}/${liveId}?context=edit&_fields=${F}`);
  const dp = decodePage(d);
  if (dp.html == null) throw new Error(`draft ${draftId} is not a page of ours (one Code Block or our Elementor widgets)`);
  const dSha = await kti.sha(dp.html), lRaw = await kti.sha(l.content?.raw || '');
  if (dSha !== expectSha) throw new Error(`draft ${draftId} is ${dSha}, not ${expectSha}: read it again`);
  if (lRaw !== expectLive) throw new Error(`live ${liveId} content is ${lRaw}, not ${expectLive}: someone changed the live page: stop and tell the user`);
  if (l.status !== 'publish' && !anyStatus) throw new Error(`live ${liveId} is ${l.status}, not published: check the IDs in DOMAIN.md`);
  const lint = kti.lint(dp.html, { formId });
  if (lint.errors.length) throw new Error('lint (draft): ' + lint.errors.join(' · '));
  const el = dp.kind === 'elementor', json = { content: d.content.raw, template: d.template };
  let layout = null;
  if (el) {
    const theme = elWant(d).meta;                         // the draft's Astra meta, with the house floor
    json.meta = { ...theme, _elementor_data: d.meta._elementor_data, _elementor_edit_mode: 'builder', _elementor_template_type: 'wp-page' };
    for (const k of Object.keys(json.meta)) if (!(k in (l.meta || {}))) delete json.meta[k];   // only keys this site registers
    // the live page keeps its own Yoast: where REST exposes the Yoast keys they came along with the
    // theme meta and the push set the draft's breadcrumb title on live 120 (put back by hand); SEO is kti.seoMeta's job
    for (const k of Object.keys(json.meta)) if (/^_yoast_wpseo_/.test(k)) delete json.meta[k];
    // nor through elFlush's put-back: it fills every BLANK key of the live page from layout.meta, so the draft's Yoast
    // title and breadcrumb landed on live 60's empty ones (put back by kti.seoMeta)
    layout = { template: blank(d.template) ? EL_HOUSE.template : d.template,
      meta: Object.fromEntries(Object.entries(theme).filter(([k]) => !/^_yoast_wpseo_/.test(k))) };
    json.template = layout.template;
  }
  if (featured && d.featured_media) json.featured_media = d.featured_media;
  localStorage.setItem('kti:undo-push:' + liveId, JSON.stringify({ at: new Date().toISOString(), content: l.content?.raw, template: l.template,
    featured_media: l.featured_media, meta: el ? Object.fromEntries(Object.keys(json.meta).map(k => [k, l.meta?.[k]])) : null }));
  try { await kti.rest(`${lBase}/${liveId}`, { method: 'POST', json }); }
  catch (e) { if (!/HTTP 5\d\d/.test(e.message)) throw e; await kti.wait(4000); }   // a 520 may still have saved: read back
  const flush = el ? await kti.elFlush(liveId, { layout }) : null;
  const a = await kti.rest(`${lBase}/${liveId}?context=edit&_fields=${F}`), ap = decodePage(a);
  const got = ap.html == null ? null : await kti.sha(ap.html);
  if (got !== dSha) throw new Error(`pushed, but live ${liveId} reads ${got} ≠ ${dSha}: check it (kti.page; the old content is in localStorage kti:undo-push:${liveId} and the revisions)`);
  const kept = ['status', 'slug', 'parent'].filter(k => a[k] !== l[k]);
  if (a.title?.raw !== l.title?.raw) kept.push('title');
  if (kept.length) throw new Error(`the push changed the live page's ${kept.join(', ')}: put it back (WordPress → the page)`);
  return { live: liveId, draft: draftId, website: 'live (pushed)', sha: dSha, rawSha: await kti.sha(a.content?.raw || ''), before: lRaw,
    builder: dp.kind, template: a.template, featured: a.featured_media, warnings: lint.warnings,
    ...(flush ? { flushed: flush.flushed, layoutMissing: kti.elLayoutCheck(a) } : {}),
    next: el ? `kti.report('${new URL(a.link || l.link || location.origin).pathname}') logged out`
      : `fresh editor tab: post.php?post=${liveId}&action=edit → kti.options() + kti.editorSave({expectId: ${liveId}}) (first push), then kti.report logged out` };
};
// Template, featured image, and publishing a draft (publish: true only when the user said so in chat).
kti.settings = async (id, { template, featured, publish = false } = {}) => {
  const json = {};
  if (template) json.template = template;
  if (featured != null) json.featured_media = +featured;
  if (publish) json.status = 'publish';
  if (!Object.keys(json).length) throw new Error('nothing to set');
  await kti.rest(`${await kti.base(id)}/${id}`, { method: 'POST', json });
  const p = await kti.page(id);
  return { id, status: p.status, template: p.template, featured: p.featured, sha: p.sha, link: p.link };
};
kti.alt = async items => Promise.all(items.map(async ({ id, alt }) => {   // Media Library alt text: [{id, alt}, …]
  const m = await kti.rest(`media/${id}`, { method: 'POST', json: { alt_text: alt } });
  return { id, ok: m.alt_text === alt };
}));

// ---------------------------------------------------------------- final photos (Stage 4): one call
// images: [{slot: 'IMG-01', file: '<name>.webp', alt: '…'}, …] (check-photos.py --map), or 'kti:<key>' from the bridge.
// Finds each upload by file name, puts it into its data-img slot (<img> src, size, alt; data-standin → data-media),
// sets the Media Library alt text, the featured image = IMG-01, and saves. Backdrops drawn in CSS are listed as todo.
kti.finalPhotos = async (id, images, { expectSha, formId = null, featuredSlot = 'IMG-01' } = {}) => {
  const list = typeof images === 'string' ? JSON.parse(kti.load(images.replace(/^kti:/, ''))) : images;
  const { sha } = await kti.html(id);
  if (expectSha && sha !== expectSha) throw new Error(`page ${id} is ${sha}, not ${expectSha}: read it again first`);
  let s = window._kti[id].html;
  const done = [], todo = [], media = {};
  for (const it of list) {
    const hits = (await kti.media(it.file)).filter(m => m.file.split('/').pop() === it.file);
    if (hits.length !== 1) { todo.push({ slot: it.slot, why: `${hits.length} uploads named ${it.file}` }); continue; }
    const m = media[it.slot] = hits[0];
    const at = s.indexOf(`data-img="${it.slot}"`);
    const i0 = at < 0 ? -1 : s.indexOf('<img', at), next = at < 0 ? -1 : s.indexOf('data-img="', at + 10);
    if (at < 0 || i0 < 0 || (next > 0 && next < i0)) { todo.push({ slot: it.slot, why: 'no <img> in this slot (CSS image?): kti.edit', url: m.url }); continue; }
    const i1 = s.indexOf('>', i0);
    let tag = s.slice(i0, i1 + 1);
    const set = (t, a, v) => new RegExp(`\\s${a}="[^"]*"`).test(t) ? t.replace(new RegExp(`\\s${a}="[^"]*"`), ` ${a}="${v}"`)
      : t.replace(/^<img/, `<img ${a}="${v}"`);
    tag = set(tag, 'src', m.url);
    if (m.width) tag = set(set(tag, 'width', m.width), 'height', m.height);
    if (/\ssrcset="/.test(tag) && m.width) {          // a stand-in's srcset would keep showing the stand-in
      const ws = new Map([[m.width, m.url]]);          // the upload's own sizes of the same shape (no square thumbnails)
      for (const z of Object.values(m.sizes || {})) if (z.width && z.height && z.width < m.width
        && Math.abs(z.width / z.height - m.width / m.height) < 0.02) ws.set(z.width, z.source_url);
      tag = set(tag, 'srcset', [...ws].sort((a, b) => a[0] - b[0]).map(([w, u]) => `${u} ${w}w`).join(', '));
    }
    tag = set(tag, 'alt', String(it.alt || '').replace(/&/g, '&amp;').replace(/"/g, '&quot;'));
    tag = set(tag.replace(/\sdata-standin="[^"]*"/, ''), 'data-media', m.id);
    s = s.slice(0, i0) + tag + s.slice(i1 + 1);
    done.push(it.slot);
  }
  const left = (s.match(/data-standin=/g) || []).length;
  const res = done.length ? await kti.saveHtml(id, s, { expectSha: sha, formId, final: !left }) : { id, sha, unchanged: true };
  const alts = await kti.alt(list.filter(it => media[it.slot] && it.alt).map(it => ({ id: media[it.slot].id, alt: it.alt })));
  const feat = media[featuredSlot] ? await kti.settings(id, { featured: media[featuredSlot].id }) : null;
  return { ...res, swapped: done, todo, altText: alts, featured: feat?.featured ?? null, standinsLeft: left };
};

// ---------------------------------------------------------------- editor tab: Avada page options + Yoast, then one save
// Only in a FRESHLY opened editor (post.php?post=<ID>&action=edit), after the last REST save: the editor form posts its
// own copy of the content, so kti.editorSave refuses when that copy is not the saved page.
kti.options = () => {                                   // template 100% Width, title bar, footer, first featured image: off
  const out = {};
  const set = (name, v) => {
    const els = [...document.querySelectorAll(`[name="${name}"]`)];
    els.forEach(el => { if (el.type === 'radio' || el.type === 'checkbox') el.checked = el.value === v; else el.value = v;
      el.dispatchEvent(new Event('change', { bubbles: true })); });
    out[name] = els.length ? v : 'NOT FOUND (set it by hand, note its name in DOMAIN.md)';
  };
  const tpl = document.querySelector('#page_template');
  if (tpl) { const o = [...tpl.options].find(o => /100%/.test(o.textContent) || o.value === '100-width.php');
    if (o) { tpl.value = o.value; out.template = o.value; } else out.template = 'NOT FOUND'; }
  set('_fusion[_page_title_bar]', 'no');
  set('_fusion[display_footer]', 'no');
  set('_fusion[display_copyright]', 'no');
  set('_fusion[show_first_featured_image]', 'no');
  out.otherFusionFields = [...new Set([...document.querySelectorAll('[name^="_fusion["]')].map(e => e.name)
    .filter(n => /title_bar|footer|copyright|featured/.test(n)))];
  return out;
};
kti.seo = ({ title, description, keyphrase, breadcrumbs }) => {   // Yoast fields (nothing saved until kti.editorSave)
  const y = wp.data.dispatch('yoast-seo/editor');
  if (title || description) y.updateData({ ...(title ? { title } : {}), ...(description ? { description } : {}) });
  if (keyphrase) y.setFocusKeyword(keyphrase);
  if (breadcrumbs) y.setBreadcrumbsTitle(breadcrumbs);
  const v = s => document.querySelector(s)?.value ?? null;
  return kti.wait(500).then(() => ({ title: v('#yoast_wpseo_title'), metadesc: v('#yoast_wpseo_metadesc'),
    focuskw: v('#yoast_wpseo_focuskw'), breadcrumbs: v('#yoast_wpseo_bctitle') }));
};
kti.editorSave = async ({ expectId } = {}) => {         // posts the editor form: Update (published) or Save Draft (draft)
  const id = +document.querySelector('#post_ID')?.value;
  if (!id || (expectId && id !== +expectId)) throw new Error(`this editor is page ${id}, expected ${expectId}: stop`);
  if (document.querySelector('#post-lock-dialog:not(.hidden), .post-locked-message:not(.hidden)'))
    throw new Error('another editor holds this page: ask the user to close it');
  const before = await kti.page(id);
  const mine = kti.decode(document.querySelector('#content')?.value);
  if (mine == null || await kti.sha(mine) !== before.sha)
    throw new Error(`this editor holds an old copy of the content (${mine == null ? 'none' : await kti.sha(mine)} ≠ saved ${before.sha}): reload the editor, set the options again`);
  const form = document.querySelector('form#post'), fd = new FormData(form);
  fd.delete('wp-preview');
  if (before.status === 'publish') { fd.set('save', 'Update'); fd.delete('publish'); }
  else { fd.delete('publish'); fd.set('save', 'Save Draft'); fd.set('post_status', before.status === 'auto-draft' ? 'draft' : before.status); }
  const r = await fetch(new URL(form.getAttribute('action'), location.href).href, { method: 'POST', body: fd, credentials: 'same-origin' });
  const after = await kti.page(id);
  const featuredKept = after.featured === before.featured;   // the form posts _thumbnail_id too
  return { id, ok: r.ok && after.sha === before.sha && after.status === before.status && featuredKept, http: r.status, featuredKept,
    templateBefore: before.template,
    website: after.status === 'publish' ? 'live (updated)' : `${after.status} saved`, sha: after.sha, status: after.status,
    template: after.template, modified: after.modified, note: 'reload this tab before using it again' };
};

// Yoast on a BLOCK-editor site (Elementor pages), without opening the editor: the block editor saves
// its meta boxes by posting the meta-box forms to post.php?…&meta-box-loader=1 (no post content in that post). This does
// the same post with the Yoast fields set, then checks that the page's HTML, template, status and theme meta are unchanged
// (else it puts them back, as kti.elFlush). Fields: title, description, keyphrase, breadcrumbs (any subset).
kti.seoMeta = async (id, { title, description, keyphrase, breadcrumbs }) => {
  const base = await kti.base(id), before = await kti.rest(`${base}/${id}?context=edit&_fields=status,template,meta,content`);
  const dp = decodePage(before);
  const html = await (await fetch(`/wp-admin/post.php?post=${id}&action=edit`, { credentials: 'same-origin', cache: 'no-store' })).text();
  const url = (html.match(/_wpMetaBoxUrl\s*=\s*"([^"]+)"/) || [])[1];
  if (!url) throw new Error('no meta-box loader URL on the edit page (classic editor? use kti.seo + kti.editorSave)');
  const d = new DOMParser().parseFromString(html, 'text/html');
  const forms = [...d.querySelectorAll('form.metabox-base-form, form.metabox-location-normal, form.metabox-location-side, form.metabox-location-advanced')];
  const fd = new FormData();
  for (const f of forms) for (const el of f.querySelectorAll('input[name], select[name], textarea[name]')) {
    if ((el.type === 'checkbox' || el.type === 'radio') && !el.hasAttribute('checked')) continue;
    if (el.tagName === 'SELECT') { const o = el.querySelector('option[selected]') || el.querySelector('option'); if (o) fd.append(el.name, o.value); continue; }
    fd.append(el.name, el.tagName === 'TEXTAREA' ? el.textContent : (el.getAttribute('value') ?? ''));
  }
  const want = { yoast_wpseo_title: title, yoast_wpseo_metadesc: description, yoast_wpseo_focuskw: keyphrase, yoast_wpseo_bctitle: breadcrumbs };
  const missing = Object.entries(want).filter(([k, v]) => v != null && !fd.has(k)).map(([k]) => k);
  if (missing.length) throw new Error('Yoast fields not on the edit page: ' + missing.join(', '));
  for (const [k, v] of Object.entries(want)) if (v != null) fd.set(k, v);
  for (const k of ['content', 'post_content', 'post_title', 'post_status', 'page_template']) fd.delete(k);   // never these
  const r = await fetch(new URL(url.replace(/&amp;/g, '&'), location.origin), { method: 'POST', body: fd, credentials: 'same-origin' });
  const after = await kti.rest(`${base}/${id}?context=edit&_fields=status,template,meta,content`);
  const fix = {}, metaFix = {};
  if (dp.kind === 'elementor' && after.content?.raw !== before.content?.raw) fix.content = before.content.raw;
  if (after.template !== before.template) fix.template = before.template;
  // the Yoast keys this call sets are not "changed by accident": where REST exposes them (a
  // draft made by elCreate copies the live page's), putting them back undid the SEO just saved
  const setNow = new Set(Object.entries(want).filter(([, v]) => v != null).map(([k]) => '_' + k));
  for (const [k, v] of Object.entries(before.meta || {})) if (!/^_elementor_(css|element_cache)$|^footnotes$/.test(k) && !setNow.has(k) && v != null && JSON.stringify(after.meta?.[k]) !== JSON.stringify(v)) metaFix[k] = v;
  if (Object.keys(metaFix).length) fix.meta = metaFix;
  if (Object.keys(fix).length) await kti.rest(`${base}/${id}`, { method: 'POST', json: fix });
  const yo = after.meta || {}, notSet = [...setNow].filter(k => k in yo && yo[k] !== want[k.slice(1)]);
  if (notSet.length) throw new Error(`Yoast did not take ${notSet.join(', ')} on ${id}: check the edit page`);
  if (after.status !== before.status) throw new Error(`the status of ${id} changed: ${before.status} → ${after.status}: check it`);
  const pg = await kti.page(id);
  // what Yoast now prints (a draft: through the preview, signed in)
  const view = new DOMParser().parseFromString(await (await fetch(`/?page_id=${id}&preview=true&v=${Date.now()}`, { credentials: 'same-origin', cache: 'no-store' })).text(), 'text/html');
  return { id, http: r.status, sha: pg.sha, restored: Object.keys(fix).filter(k => k !== 'meta').concat(Object.keys(metaFix)),
    printed: { title: view.title, description: view.querySelector('meta[name=description]')?.content || null } };
};

// ---------------------------------------------------------------- layout check at many widths in ONE call
// Loads the page (logged out, cache-busted) into same-origin iframes of each width and measures inside them.
const measure = (win, doc) => {
  const vw = doc.documentElement.clientWidth, x = kti.prefix(doc), page = x && doc.querySelector(`.${x}-page`);
  if (!page) return { width: vw, error: 'no .lt-page / .ct-page / .ctc-page / .ml-page / .mc-page / .mlt-page / .cu-page / .au-page here' };
  const pages = [...doc.querySelectorAll(`.${x}-page`)], qa = s => pages.flatMap(p => [...p.querySelectorAll(s)]);   // Elementor: one wrapper per widget
  const name = e => e.id ? '#' + e.id : (typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\s+/)[0] : e.tagName.toLowerCase());
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && win.getComputedStyle(e).visibility !== 'hidden'; };
  const all = qa('*').filter(vis);
  const clipped = e => { for (let p = e.parentElement; p && p !== page; p = p.parentElement) {   // inside an overflow:hidden box that fits
    const cs = win.getComputedStyle(p); if (/hidden|clip|auto|scroll/.test(cs.overflowX + cs.overflow) && p.getBoundingClientRect().right <= vw + 1) return true; } return false; };   // inside a box that clips or scrolls (a carousel)
  const wide = all.filter(e => e.getBoundingClientRect().right > vw + 1 && win.getComputedStyle(e).position !== 'fixed' && !clipped(e))
    .filter(e => !e.parentElement || e.parentElement.getBoundingClientRect().right <= vw + 1).slice(0, 10).map(name);
  const uneven = [], sets = [];                         // sets: rows of same-class cards, for the checks below
  const cls = k => (typeof k.className === 'string' && k.className.trim().split(/\s+/)[0]) || k.tagName;
  const cardy = k => { const ks = win.getComputedStyle(k); return ks.backgroundColor !== 'rgba(0, 0, 0, 0)' || parseFloat(ks.borderTopWidth) > 0 || ks.boxShadow !== 'none'; };
  for (const c of all) {
    if (!/grid|flex/.test(win.getComputedStyle(c).display)) continue;
    const kids = [...c.children].filter(vis);
    if (kids.length < 2) continue;
    if (new Set(kids.map(cls)).size !== 1 || !kids.every(cardy)) continue;
    const rows = {};
    for (const k of kids) { const r = k.getBoundingClientRect(); (rows[Math.round(r.top / 3)] ||= []).push(k); }
    for (const ks of Object.values(rows)) if (ks.length > 1) sets.push({ box: c, cards: ks });
    for (const ks of Object.values(rows)) { const hs = ks.map(k => k.getBoundingClientRect().height);
      if (hs.length > 1 && Math.max(...hs) - Math.min(...hs) > 4) { uneven.push(name(c)); break; } }
  }
  // ---- what the user caught by eye while the report said "clean" (idea 49)
  const R = e => e.getBoundingClientRect(), pos = e => win.getComputedStyle(e).position;
  const leafy = e => e.matches('img,svg,video,input,select,textarea,button,iframe')
    || [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
  const shut = e => { const d = e.closest('details:not([open])'); return !!d && !e.closest('summary'); };   // a closed FAQ's answer
  const leaves = all.filter(e => leafy(e) && !shut(e) && !e.closest('svg *, .forminator-custom-form *, .forminator-ui *, [aria-hidden="true"]'));
  const clipsIn = (e, stop) => { for (let p = e.parentElement; p && p !== stop?.parentElement; p = p.parentElement) {   // the box itself counts (a crop on purpose)
    const cs = win.getComputedStyle(p); if (/hidden|clip|auto|scroll/.test(cs.overflow + cs.overflowX + cs.overflowY)) return true; } return false; };
  const absIn = (e, stop) => { for (let p = e; p && p !== stop; p = p.parentElement) if (/absolute|fixed/.test(pos(p))) return true; return false; };
  // 1 · content running out of its section (and into the next one): a section's text or picture below its own bottom
  const spill = [];
  for (const s of qa(':scope > section, :scope > div > section, section').filter(vis)) {
    const b = R(s).bottom, over = leaves.filter(e => s.contains(e) && R(e).bottom > b + 2 && !clipsIn(e, s) && !absIn(e, s));
    if (over.length) spill.push(`${name(s)} ← ${name(over[0])} +${Math.round(Math.max(...over.map(e => R(e).bottom)) - b)}px`);
  }
  // 2 · text or an icon outside the bordered or filled box it sits in (a card, a legend, a chip)
  const outOfBox = [];
  for (const e of leaves) {
    let box = e.parentElement; while (box && !pages.includes(box) && box.tagName !== 'SECTION' && !cardy(box)) box = box.parentElement;
    if (!box || pages.includes(box) || box.tagName === 'SECTION' || absIn(e, box)) continue;
    const a = R(e), b = R(box), out = a.left < b.left - 2 || a.right > b.right + 2 || a.top < b.top - 2 || a.bottom > b.bottom + 2;
    // a picture cropped by its box is on purpose (logo tiles); text cut off by its box is not
    if (out && (!clipsIn(e, box) || !e.matches('img,svg,video,iframe'))) outOfBox.push(`${name(box)} ← ${name(e)}${clipsIn(e, box) ? ' (cut off)' : ''}`);
  }
  // 3 · empty space at the foot of a card or panel (the content ends well above its bottom edge)
  const footGap = box => { const inner = leaves.filter(e => box.contains(e) && !absIn(e, box));
    if (!inner.length) return 0; const cs = win.getComputedStyle(box);
    return R(box).bottom - parseFloat(cs.paddingBottom) - parseFloat(cs.borderBottomWidth) - Math.max(...inner.map(e => R(e).bottom)); };
  const deadSpace = [];
  for (const { box, cards } of sets) {
    const g = cards.map(k => ({ k, gap: footGap(k), h: R(k).height })).filter(x => x.gap > Math.max(40, x.h * .18));
    if (g.length) deadSpace.push(`${name(box)} ${name(g[0].k)} ${Math.round(Math.max(...g.map(x => x.gap)))}px`);
  }
  // 4 · an enquiry form's side column not as tall as the form card (U28)
  const formSide = [];
  const form = qa('.forminator-custom-form').find(vis) || qa('form').find(f => vis(f) && f.querySelectorAll('input, textarea, select').length >= 3);   // the enquiry form, not a search box
  if (form) {
    let col = form; while (col.parentElement && !pages.includes(col.parentElement)) {
      const p = col.parentElement, sibs = [...p.children].filter(k => k !== col && vis(k) && Math.abs(R(k).top - R(col).top) < 6 && R(k).height > 80);
      if (sibs.length && /grid|flex/.test(win.getComputedStyle(p).display)) {
        for (const s of sibs) if (Math.abs(R(s).height - R(col).height) > 4) formSide.push(`${name(s)} ${Math.round(R(s).height)}px ≠ form ${Math.round(R(col).height)}px`);
        // and inside the side column: empty space under its last card
        // a grid stretches the shorter column, so the gap shows as empty space inside it: the form card or the side column
        for (const s of [col, ...sibs]) { const g = footGap(s); if (g > 40) formSide.push(`${name(s)} ends ${Math.round(g)}px above its foot`); }
        break;
      }
      col = p;
    }
  }
  // 5 · the descriptions of a row of cards starting at different heights (U14: a heading wraps in one card)
  const textStarts = [];
  for (const { box, cards } of sets) {
    const tops = cards.map(k => { const p = [...k.querySelectorAll('p, dd, li')].find(vis); return p ? R(p).top - R(k).top : null; });
    if (tops.every(t => t != null) && Math.max(...tops) - Math.min(...tops) > 4) textStarts.push(`${name(box)} ${Math.round(Math.max(...tops) - Math.min(...tops))}px`);
  }
  const sections = qa(':scope > section, :scope > div > section').filter(vis);
  const pads = [...new Set(sections.map(s => { const cs = win.getComputedStyle(s); return `${cs.paddingTop} ${cs.paddingBottom}`; }))];
  const imgs = qa('img'), tb = doc.querySelector('.fusion-page-title-bar');
  const heads = qa('h1,h2,h3').filter(vis);
  const photos = qa('[data-img]').filter(vis), people = photos.filter(p => !/^BG-/.test(p.dataset.img));   // BG-xx backdrops sit behind text on purpose (U24)
  const overPhoto = heads.filter(h => { const a = h.getBoundingClientRect();
    return people.some(p => !p.contains(h) && !h.contains(p) && win.getComputedStyle(p).position === 'absolute' && (() => { const b = p.getBoundingClientRect();
      return a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom; })()); }).map(name).slice(0, 6);
  return { width: vw, sideScroll: doc.documentElement.scrollWidth > vw, tooWide: wide, h1: doc.querySelectorAll('h1').length,
    faqOpen: qa('details[open]').length, unevenRows: [...new Set(uneven)].slice(0, 12), sectionPadding: pads,
    spill: spill.slice(0, 8), outOfBox: [...new Set(outOfBox)].slice(0, 10), deadSpace: [...new Set(deadSpace)].slice(0, 10),
    formSide, textStarts: [...new Set(textStarts)].slice(0, 10),
    brokenImages: imgs.filter(i => i.complete && i.naturalWidth === 0 && !i.src.startsWith('data:')).map(i => i.src.split('/').pop()).slice(0, 6),
    photosShown: people.length, backdropsShown: photos.length - people.length, headingOverPhoto: overPhoto,
    tinyText: all.filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && parseFloat(win.getComputedStyle(e).fontSize) < 12).length,
    slideshow: !!doc.querySelector('.post-slideshow, .fusion-flexslider'), titleBar: !!tb && vis(tb),
    slots: [...doc.querySelectorAll('[data-img]')].map(e => { const r = e.getBoundingClientRect();
      return r.width && r.height ? [e.dataset.img, Math.round(r.width), Math.round(r.height)] : null; }).filter(Boolean) };
};
kti.prefix = (root = document) => root.querySelector('.ctc-page') ? 'ctc' : root.querySelector('.ct-page') ? 'ct'
  : root.querySelector('.lt-page') ? 'lt' : root.querySelector('.ml-page') ? 'ml' : root.querySelector('.mc-page') ? 'mc'
  : root.querySelector('.mlt-page') ? 'mlt' : root.querySelector('.cu-page') ? 'cu'      // the lunch mother page · Contact
  : root.querySelector('.au-page') ? 'au' : null;        // About
kti.layout = () => measure(window, document);          // this tab, at its own width
kti.go = sel => { document.querySelector(sel)?.scrollIntoView({ behavior: 'instant', block: 'start' }); return scrollY; };   // before a screenshot (smooth scrolling would show the wrong place)
// 6 · one item size and one start position in every state of a filtered list (idea 49: a course list changed
// row heights per area). Opt-in, as only some pages filter: filters: [{buttons: '<area buttons>', items: '<list items>'}].
const filterSizes = async (win, doc, filters) => {
  const out = [];
  for (const { buttons, items } of filters) {
    const bs = [...doc.querySelectorAll(buttons)].filter(b => b.getBoundingClientRect().width > 0);
    if (!bs.length) { out.push(`${buttons}: no buttons`); continue; }
    const states = [];
    for (const b of bs) {
      b.click(); await kti.wait(180);
      const vis = [...doc.querySelectorAll(items)].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; });
      if (!vis.length) { states.push({ b: b.textContent.trim().slice(0, 24), n: 0 }); continue; }
      const r0 = vis[0].getBoundingClientRect(), hs = vis.map(e => Math.round(e.getBoundingClientRect().height));
      states.push({ b: b.textContent.trim().slice(0, 24), n: vis.length, min: Math.min(...hs), max: Math.max(...hs), left: Math.round(r0.left), top: Math.round(r0.top - doc.querySelector(items).parentElement.getBoundingClientRect().top) });
    }
    bs[0].click(); await kti.wait(120);
    const st = states.filter(s => s.n), hs = st.flatMap(s => [s.min, s.max]);
    const moved = new Set(st.map(s => s.left)).size > 1 || new Set(st.map(s => s.top)).size > 1;
    if (hs.length && (Math.max(...hs) - Math.min(...hs) > 2 || moved))
      out.push(`${items}: heights ${Math.min(...hs)}–${Math.max(...hs)}px${moved ? ', first item moves' : ''} (${st.filter(s => s.max - s.min > 2 || s.min !== st[0].min).map(s => s.b).slice(0, 4).join(', ') || 'between states'})`);
  }
  return out;
};
kti.filters = filters => filterSizes(window, document, filters);   // the same check in this tab, at its own width
kti.layoutAt = async (url, widths = [320, 375, 768, 1440, 1920], { height = 1000, wait = 6000, loggedOut = true, filters = [] } = {}) => {
  const u = new URL(url, location.origin);
  if (u.origin !== location.origin) throw new Error('run it in a tab of the same site');
  u.searchParams.set('kti', Date.now());
  // the page's HTML is fetched here and given to each frame as srcdoc, signed in or not: with the pane hidden, frames
  // loaded by src never fired (idea 47)
  const html = await (await fetch(u, { credentials: loggedOut ? 'omit' : 'same-origin', cache: 'no-store' })).text();
  const one = w => new Promise(res => {
    const f = document.createElement('iframe');
    f.style.cssText = `position:fixed;left:-${w + 50}px;top:0;width:${w}px;height:${height}px;border:0;visibility:hidden`;
    let done = false;
    const finish = async () => {
      if (done) return; done = true;
      try {
        const d = f.contentDocument;
        d.querySelectorAll('img').forEach(i => { i.loading = 'eager'; i.decoding = 'sync'; });
        await Promise.race([Promise.all([...d.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))), kti.wait(wait)]);
        await kti.wait(300);
        const m = measure(f.contentWindow, d);
        if (filters.length && !m.error) m.filterSizes = await filterSizes(f.contentWindow, d, filters);
        res(m);
      } catch (e) { res({ width: w, error: String(e).slice(0, 160) }); }
      f.remove();
    };
    f.onload = () => setTimeout(finish, 1200);
    setTimeout(finish, wait + 8000);
    // no scrollbar in the frame, so the page gets the full width (phones have overlay scrollbars)
    const noBar = '<style>html{scrollbar-width:none}html::-webkit-scrollbar{display:none}</style>';
    f.srcdoc = html.replace(/<head([^>]*)>/i, `<head$1><base href="${u.href}">${noBar}`);
    document.body.appendChild(f);
  });
  const out = [];
  for (const w of widths) out.push(await one(w));     // one at a time: steadier numbers than all at once
  const bad = out.filter(r => r.error || r.sideScroll || r.tooWide?.length || r.unevenRows?.length || r.brokenImages?.length
    || r.h1 !== 1 || r.faqOpen || r.headingOverPhoto?.length || r.slideshow
    || r.spill?.length || r.outOfBox?.length || r.deadSpace?.length || r.formSide?.length || r.textStarts?.length || r.filterSizes?.length);
  return { url: u.pathname, ok: !bad.length, problemsAt: bad.map(r => r.width), results: out };
};
// Photo slot sizes and ratios at many widths (Stage 4 prompts): {slot: {at: {width: [w, h, ratio]}, min, max}}
kti.slotsAt = async (url, widths = [820, 880, 920, 1024, 1280, 1440, 1920, 2560], opts = {}) => {
  const r = await kti.layoutAt(url, widths, opts), out = {};
  for (const res of r.results) for (const [slot, w, h] of res.slots || []) {
    const o = out[slot] ||= { at: {}, min: 99, max: 0 }, ratio = +(w / h).toFixed(3);
    o.at[res.width] = [w, h, ratio]; o.min = Math.min(o.min, ratio); o.max = Math.max(o.max, ratio);
  }
  return out;
};

// ---------------------------------------------------------------- live check (any product), one report
kti.courseSections = ['hero', 'glance', 'why', 'challenges', 'outcomes', 'apply', 'framework', 'curriculum', 'scenarios',
  'choose', 'audience', 'prereq', 'assess', 'local', 'custom', 'formats', 'learn', 'agenda', 'resources', 'pricing',
  'evidence', 'reviews', 'faq', 'courses', 'locations', 'cta', 'process', 'enquire', 'footer'].map(s => 'ctc-' + s);
kti.check = async (url, { loggedOut = true } = {}) => {
  const u = new URL(url, location.origin); u.searchParams.set('v', Date.now());
  const r = await fetch(u, { credentials: loggedOut ? 'omit' : 'same-origin', cache: 'no-store' });
  const d = new DOMParser().parseFromString(await r.text(), 'text/html');
  const x = kti.prefix(d), P = `.${x}-page`, page = d.querySelector(P);
  if (!page) return { http: r.status, error: 'no page wrapper found' };
  const q = s => d.querySelectorAll(s).length;
  const pages = [...d.querySelectorAll(P)];
  const mine = s => [...d.querySelectorAll(`${P} ${s}`)].filter(e => !e.closest('.forminator-ui, form')).length;   // Forminator uses data-placeholder too
  const attr = (s, a) => [...d.querySelectorAll(s)].map(e => e.getAttribute(a));
  const links = [...new Set([...d.querySelectorAll(`${P} a[href]`)].map(a => a.getAttribute('href'))
    .filter(h => (h.startsWith(location.origin) || h.startsWith('/')) && !h.includes('/cdn-cgi/'))
    .map(h => new URL(h, location.origin).pathname))];
  const cf = hex => { const k = parseInt(hex.slice(0, 2), 16); let s = '';
    for (let i = 2; i < hex.length; i += 2) s += String.fromCharCode(parseInt(hex.slice(i, i + 2), 16) ^ k); return s; };
  const cfEmails = [...d.querySelectorAll(`${P} [data-cfemail]`)].map(e => cf(e.dataset.cfemail))
    .concat([...d.querySelectorAll(`${P} a[href*="/cdn-cgi/l/email-protection#"]`)].map(a => cf(a.getAttribute('href').split('#')[1])));
  const imgs = [...new Set([...d.querySelectorAll(`${P} img[src*="/wp-content/"], ${P} source[srcset*="/wp-content/"]`)]
    .map(i => new URL((i.getAttribute('src') || i.getAttribute('srcset')).split(' ')[0], location.origin).pathname))];
  const bad = (await kti.probe([...links, ...imgs])).filter(([, st, red]) => st !== 200 || red);   // throttled (ideas 58)
  const ids = attr('[id]', 'id'), text = pages.map(p => p.textContent).join(' ');
  const og = d.querySelector('meta[property="og:image"]')?.content || null;
  const hero = d.querySelector(`${P} [data-img="IMG-01"] img`)?.getAttribute('src') || null;
  const out = {
    wrapper: `${x}-page`, http: r.status,
    wrappers: pages.length, elementor: !!d.querySelector('.elementor-widget-html, .elementor-widget-shortcode'),
    h1: q('h1'), h1text: d.querySelector('h1')?.textContent.trim(), title: d.title,
    faq: q(`details.${x}-faq`), faqOpen: q(`details.${x}-faq[open]`), standins: mine('[data-standin]'), placeholders: mine('[data-placeholder]'),
    form: d.querySelector('form.forminator-custom-form')?.dataset.formId || null, recaptcha: q('.forminator-g-recaptcha'),
    wpforms: q('.wpforms-form'), slideshow: q('.post-slideshow, .fusion-flexslider'),
    dupIds: [...new Set(ids.filter((v, i) => ids.indexOf(v) !== i))],
    badWords: [...new Set((text.match(/\b(lorem|ipsum|undefined|TBD|NaN)\b/gi) || []))],
    emails: (() => { const c = pages.map(p => p.cloneNode(true)); c.forEach(n => n.querySelectorAll('form, .forminator-ui').forEach(e => e.remove()));   // not the form's own placeholders
      return [...new Set((c.map(n => n.innerHTML).join(' ').match(/[\w.+-]+@[\w-]+\.[\w.-]+/g) || []).concat(cfEmails))]; })(),
    autop: pages.some(p => /^\s*<p>\s*<\/p>|<br\s*\/?>\s*<(section|div|style)/i.test(p.innerHTML)),   // Elementor/WordPress added <p>/<br>?
    metaDesc: d.querySelector('meta[name=description]')?.content.length || 0,
    ogImage: og ? og.split('/').pop() : null, ogIsHero: !!(og && hero && og.split('/').pop().replace(/-\d+x\d+(?=\.)/, '') === hero.split('/').pop()),
    robots: d.querySelector('meta[name=robots]')?.content || null, links: links.length, images: imgs.length, bad
  };
  if (x === 'ctc') {
    const modules = attr('.ctc-module', 'data-module'), sessions = attr('[data-session]', 'data-session');
    Object.assign(out, { missingSections: kti.courseSections.filter(s => !d.getElementById(s)), modules: modules.length,
      modulesNotInAgenda: modules.filter(m => !sessions.includes(m)), sessions: sessions.length, breaks: q('[data-break]'),
      prices: q('.ctc-price'), reviews: q('.ctc-review'), pins: q('.ctc-pin, .kti-map .km-pin') });
  }
  return kti.lastCheck = out;   // a javascript_exec call that times out during the sweep: read kti.lastCheck afterwards
};
// opts.filters → layoutAt's filtered-list check (e.g. the leadership page: {buttons: '.kaf-areas button', items: '.kaf-list li'})
kti.report = async (url, widths, opts = {}) => ({ check: await kti.check(url, opts), layout: await kti.layoutAt(url, widths, opts) });

// ---------------------------------------------------------------- site check (Stage 0 · N4; read-only)
// paths: the URLs to test. Each gets its HTTP status AND its content length: a 200 can still be an empty page.
kti.siteCheck = async (paths = ['/', '/contact-us/', '/about-us/', '/privacy-policy/']) => {
  const safe = async f => { try { return await f(); } catch (e) { return { error: String(e).slice(0, 120) }; } };
  const home = await safe(async () => {
    const d = new DOMParser().parseFromString(await (await fetch('/', { credentials: 'omit', cache: 'no-store' })).text(), 'text/html');
    return { sideHeader: /side-header-(left|right)/.exec(d.body.className)?.[0] || 'top header',
      fonts: [...new Set([...d.querySelectorAll('link[href*="fonts.googleapis"]')].flatMap(l =>
        [...new URL(l.href).searchParams.getAll('family')].map(f => f.split(':')[0])))],
      generator: d.querySelector('meta[name=generator]')?.content || null };
  });
  const plugins = await safe(async () => (await kti.rest('plugins?_fields=name,version,status'))
    .filter(p => /forminator|wp mail smtp|yoast|wpforms|wps hide login|elementor|avada/i.test(p.name)).map(p => `${p.name} ${p.version} (${p.status})`));
  const theme = await safe(async () => (await kti.rest('themes?status=active&_fields=name,version')).map(t => `${t.name?.rendered || t.name} ${t.version}`));
  const smtp = await safe(async () => {
    const d = new DOMParser().parseFromString(await (await fetch('/wp-admin/admin.php?page=wp-mail-smtp')).text(), 'text/html');
    return { from: d.querySelector('[name="wp-mail-smtp[mail][from_email]"]')?.value || null,
      fromName: d.querySelector('[name="wp-mail-smtp[mail][from_name]"]')?.value || null };
  });
  const urls = await kti.throttle(paths, p => fetch(p, { credentials: 'omit', cache: 'no-store' }).then(async r => {   // throttled (ideas 71)
    const d = new DOMParser().parseFromString(await r.text(), 'text/html');
    const c = d.querySelector('.post-content, main, #content');
    const chars = (c?.textContent || '').replace(/\s+/g, ' ').trim().length;
    return [p, r.status, chars, r.status === 200 && chars < 300 ? 'EMPTY?' : ''];
  }).catch(() => [p, 'ERR', 0, '']));
  return { checked: new Date().toISOString().slice(0, 10), home, theme, plugins, smtp, urls,
    serverErrors: urls.filter(([, s]) => s !== 200).length, emptyPages: urls.filter(u => u[3]).map(u => u[0]) };
};

// ---------------------------------------------------------------- Forminator (Stage 0 · N6; Forminator → Forms, wp-admin)
kti.formExport = async id => {                         // read-only; the JSON goes to disk with kti.toDisk('form', window._formJson)
  const fd = new FormData();
  fd.set('action', 'forminator_load_export_form_popup'); fd.set('_ajax_nonce', forminatorData.formExportNonce); fd.set('id', id);
  const r = await (await fetch(ajaxurl, { method: 'POST', body: fd, credentials: 'same-origin' })).json();
  const html = typeof r.data === 'string' ? r.data : JSON.stringify(r.data);
  const m = html.match(/\.val\(\s*JSON\.stringify\(([\s\S]*?)\)\s*\)/) || html.match(/<textarea[^>]*>([\s\S]*?)<\/textarea>/);
  if (!m) throw new Error('export JSON not found in the reply: export it by hand (Forminator → Forms → Export)');
  window._formJson = m[1].trim();
  return { id, bytes: window._formJson.length, sha: await kti.sha(window._formJson), next: "await kti.toDisk('form', window._formJson)" };
};
// Creates a NEW form on this site (Stage 0 only). Through Forminator's own Import popup (its button's data-nonce only
// opens the popup; a direct AJAX save is refused). json: a string or 'kti:<key>'.
kti.formImport = async json => {
  const src = json.startsWith('kti:') ? kti.load(json.slice(4)) : json;
  // Only Forminator's own button (inside .sui-wrap): the admin menu's Tools → Import link is also "Import" and may come
  // first (it opened wp-admin/import.php).
  const open = [...document.querySelectorAll('.sui-wrap button, .sui-wrap a')].find(b => /^\s*import\s*$/i.test(b.textContent) && b.offsetParent);
  if (!open) throw new Error('no Import button here: open Forminator → Forms');
  open.click(); await kti.wait(1500);
  const ta = document.querySelector('textarea[name="importable"]');
  if (!ta) throw new Error('the Import popup did not open: import by hand');
  ta.value = src; ta.dispatchEvent(new Event('input', { bubbles: true }));
  const tick = document.querySelector('#change-recipients'); if (tick) tick.checked = false;
  const go = [...ta.closest('.sui-modal, .sui-box, form, body').querySelectorAll('button')].find(b => /import/i.test(b.textContent) && b !== open && b.offsetParent);
  if (!go) throw new Error("the popup's Import button was not found: press it by hand");
  go.click(); await kti.wait(4000);
  return { clicked: true, note: 'read the new form ID from the Forms list, record it in DOMAIN.md, re-export it and check it' };
};

kti.help = () => ({ version: kti.version,
  read: 'page(id) · html(id) · grep(id, pattern, {ctx}) · backup(id) · find(q) · media(name)',
  elementor: 'elCreate({title, slug, html, layoutFrom, formId}) · elPut(id, html|"kti:key", {expectSha, formId}) · elFlush(id, {layout}) · elLayoutCheck(p) · elSplit / elJoin / elDecode / elEncode (edit, grep, html, page, undo work on Elementor pages too)',
  save: 'edit(id, [[find, replace], …], {expectSha, formId}) · put(id, html|"kti:key", {expectSha} | {wrap: true, expectRaw}) · create({title, slug, html, like}) (the draft page) · push(draft, live, {expectSha, expectLive, formId}) (only on the user’s word) · settings(id, {template, featured, publish}) · alt([{id, alt}]) · finalPhotos(id, list, {expectSha}) · undo(id)',
  editor: 'options() · seo({title, description, keyphrase, breadcrumbs}) · editorSave({expectId}) · seoMeta(id, {title, description, keyphrase, breadcrumbs}) (block editor, no editor opened)',
  check: 'lint(html) · layout() · filters([{buttons, items}]) · go(selector) · layoutAt(url, widths, {filters}) · slotsAt(url, widths) · check(url) · report(url, widths) · siteCheck(paths) · probe(paths) / throttle(items, task) (4 at a time, one retry)',
  bridge: 'receive() · load(key) · toDisk(key, text)', forms: 'formExport(id) · formImport(json|"kti:key")' });
})();
