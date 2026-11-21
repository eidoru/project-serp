// Course page browser helpers: run in the WordPress EDITOR tab (post.php?post=<ID>&action=edit) of a course page.
// Needs the Lunch Talks helpers first (ltSha, ltWait, ltCurrent, ltPaste, ltPreview, ltApply, ltPasteFull):
// products/lunch-talks/tools/lt-browser-helpers.js. Install both once per site origin (they live in localStorage):
//   localStorage.setItem('ltTools', `<lt-browser-helpers.js>`); localStorage.setItem('ctcTools', `<this whole file>`)
// Then:  eval(localStorage.ltTools); eval(localStorage.ctcTools); await ctcStatus()
//
// Safety: nothing here saves, clicks Update or Publish. Saving is Preview Changes only, through the Lunch Talks
// helpers (ltApply / ltPasteFull / ltPreview); the user clicks Update (user, 2026-11-20).
// Written 2026-11-20 at scaffolding, before the first course page: test each helper on first use and note it in the
// course's audit-log.md.

window.ctcPostId = () => +document.querySelector('#post_ID').value;
window.ctcRest = (path, opt = {}) => fetch('/wp-json/wp/v2/' + path,
  { ...opt, headers: { 'X-WP-Nonce': wpApiSettings.nonce, ...(opt.headers || {}) }, credentials: 'same-origin' }).then(r => r.json());

// Decode the single Avada Code Block from raw post content.
window.ctcDecode = raw => {
  const m = (raw || '').match(/\[fusion_code[^\]]*\]([\s\S]*?)\[\/fusion_code\]/);
  return m ? decodeURIComponent(escape(atob(m[1].trim()))) : null;
};

// Status of a course page (default: the page in this editor): is it live, which template, is it one Code Block yet?
window.ctcStatus = async (id = ctcPostId()) => {
  const p = await ctcRest(`pages/${id}?context=edit`);
  const raw = p.content?.raw || '';
  const html = ctcDecode(raw);
  return { id, status: p.status, title: p.title?.raw, link: p.link, modified: p.modified, template: p.template,
           featured: p.featured_media, containers: (raw.match(/\[fusion_builder_container/g) || []).length,
           codeBlocks: (raw.match(/\[fusion_code/g) || []).length, rawBytes: raw.length,
           sha: html ? await ltSha(html) : null };
};

// Find course pages by title (Stage 1): ctcFind('21st Century Skills')
window.ctcFind = async q => (await ctcRest(`pages?search=${encodeURIComponent(q)}&per_page=20&status=publish,draft,private&_fields=id,title,link,status,template`))
  .map(p => ({ id: p.id, title: p.title?.rendered, link: p.link, status: p.status, template: p.template }));

// Backup for tools/unpack.py. what = 'raw': the SAVED post content (shortcodes and all; use it before the first paste)
// or 'code': the Code Block HTML now in the editor (before each later overwrite, like the other projects' backups).
// Returns {what, id, bytes, sha, b64}; then: python3 -I products/corporate-training/tools/unpack.py <P>/live-page.html <sha> <b64>
window.ctcBackup = async (what = 'raw', id = ctcPostId()) => {
  const s = what === 'code' ? ltCurrent() : (await ctcRest(`pages/${id}?context=edit`)).content?.raw;
  if (s == null) throw new Error(`nothing to back up (${what})`);
  const buf = new Uint8Array(await new Response(new Blob([s]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
  let bin = '';
  for (let i = 0; i < buf.length; i += 0x8000) bin += String.fromCharCode(...buf.subarray(i, i + 0x8000));
  return { what, id, bytes: new TextEncoder().encode(s).length, sha: await ltSha(s), b64: btoa(bin) };
};

// The 28 checklist sections (rules/course-checklist.md) + footer, as build-page.py must emit them.
window.ctcSections = ['hero', 'glance', 'why', 'challenges', 'outcomes', 'apply', 'framework', 'curriculum', 'scenarios',
  'choose', 'audience', 'prereq', 'assess', 'local', 'custom', 'formats', 'learn', 'agenda', 'resources', 'pricing',
  'evidence', 'reviews', 'faq', 'courses', 'locations', 'cta', 'process', 'enquire', 'footer'].map(s => 'ctc-' + s);

// Final sweep (Stage 7, or an audit): fetch a page LOGGED OUT and count what the checklist requires.
// url: the live URL with a cache-buster (?v=<n>), or the preview URL (then loggedOut=false: previews need the session).
window.ctcCheck = async (url, loggedOut = true) => {
  const r = await fetch(url, { credentials: loggedOut ? 'omit' : 'same-origin', cache: 'no-store' });
  const d = new DOMParser().parseFromString(await r.text(), 'text/html');
  const page = d.querySelector('.ctc-page');
  const q = s => d.querySelectorAll(s).length;
  const attr = (s, a) => [...d.querySelectorAll(s)].map(e => e.getAttribute(a));
  // Cloudflare email protection rewrites mailto: links (works for visitors via JS): skip those links, decode the addresses
  const links = [...new Set([...d.querySelectorAll('.ctc-page a[href]')].map(a => a.getAttribute('href'))
    .filter(h => (h.startsWith(location.origin) || h.startsWith('/')) && !h.includes('/cdn-cgi/'))
    .map(h => new URL(h, location.origin).pathname))];
  const cf = hex => { const k = parseInt(hex.slice(0, 2), 16); let s = '';
    for (let i = 2; i < hex.length; i += 2) s += String.fromCharCode(parseInt(hex.slice(i, i + 2), 16) ^ k); return s; };
  const cfEmails = [...d.querySelectorAll('.ctc-page [data-cfemail]')].map(e => cf(e.dataset.cfemail))
    .concat([...d.querySelectorAll('.ctc-page a[href*="/cdn-cgi/l/email-protection#"]')].map(a => cf(a.getAttribute('href').split('#')[1])));
  const imgs = [...new Set([...d.querySelectorAll('.ctc-page img[src*="/wp-content/"], .ctc-page source[srcset*="/wp-content/"]')]
    .map(i => new URL((i.getAttribute('src') || i.getAttribute('srcset')).split(' ')[0], location.origin).pathname))];
  const bad = (await Promise.all([...links, ...imgs].map(u => fetch(u, { credentials: 'omit' })
    .then(x => [u, x.status, x.redirected ? new URL(x.url).pathname : '']).catch(() => [u, 'ERR', '']))))
    .filter(([, st, red]) => st !== 200 || red);
  const emails = [...new Set((page?.innerHTML.match(/[\w.+-]+@[\w-]+\.[\w.-]+/g) || []).concat(cfEmails))];
  const ids = attr('[id]', 'id');
  const modules = attr('.ctc-module', 'data-module');
  const sessions = attr('[data-session]', 'data-session');
  const text = page?.textContent || '';
  return {
    http: r.status, h1: q('h1'), h1text: d.querySelector('h1')?.textContent.trim(), ctcPage: q('.ctc-page'),
    missingSections: ctcSections.filter(s => !d.getElementById(s)),
    modules: modules.length, modulesNotInAgenda: modules.filter(m => !sessions.includes(m)),
    sessions: sessions.length, breaks: q('[data-break]'), prices: q('.ctc-price'), reviews: q('.ctc-review'), pins: q('.ctc-pin'),
    faq: q('details.ctc-faq'), faqOpen: q('details.ctc-faq[open]'), standins: q('[data-standin]'), placeholders: q('[data-placeholder]'),
    form: d.querySelector('form.forminator-custom-form')?.dataset.formId || null, recaptcha: q('.forminator-g-recaptcha'),
    wpforms: q('.wpforms-form'), slideshow: q('.post-slideshow, .fusion-flexslider'),
    dupIds: [...new Set(ids.filter((x, i) => ids.indexOf(x) !== i))],
    badWords: [...new Set((text.match(/\b(lorem|ipsum|undefined|TBD|null)\b/gi) || []))], emails,
    title: d.title, metaDesc: d.querySelector('meta[name=description]')?.content.length || 0,
    ogImage: d.querySelector('meta[property="og:image"]')?.content || null, robots: d.querySelector('meta[name=robots]')?.content || null,
    links: links.length, images: imgs.length, bad
  };
};
