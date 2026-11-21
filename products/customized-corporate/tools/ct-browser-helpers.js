// Customized page browser helpers: run in the WordPress EDITOR tab (post.php?post=<ID>&action=edit) of a DRAFT page.
// Needs the Lunch Talks helpers first (ltSha, ltGunzip, ltCurrent, ltPaste): ../Lunch Talks/tools/lt-browser-helpers.js
// Install once per site origin (it survives reloads, because it lives in localStorage):
//   localStorage.setItem('ctTools', `<this whole file>`)
// Then:  eval(localStorage.ltTools); eval(localStorage.ctTools); await ctApplyDraft(<diff object or gz-b64>)
//
// Safety: nothing here clicks Publish or Update. ctSaveDraft REFUSES unless the page is still a draft, because a
// "save" POST on a published page would change the live page. Published pages use ltApply (Preview Changes) instead.
// Written 2026-11-19 from the Pakistan job, which saved its drafts with the same form POST by hand (audit-log row 5).
// First use as a helper: check its result against REST (it does so itself) and note it in the audit log.

window.ctPostId = () => +document.querySelector('#post_ID').value;
window.ctRest = (path, opt = {}) => fetch('/wp-json/wp/v2/' + path,
  { ...opt, headers: { 'X-WP-Nonce': wpApiSettings.nonce, ...(opt.headers || {}) }, credentials: 'same-origin' }).then(r => r.json());

// Decode the single Avada Code Block from raw post content.
window.ctDecode = raw => {
  const m = (raw || '').match(/\[fusion_code[^\]]*\]([\s\S]*?)\[\/fusion_code\]/);
  return m ? decodeURIComponent(escape(atob(m[1].trim()))) : null;
};

// Status + saved-content sha of a page (defaults to the page in this editor).
window.ctStatus = async (id = ctPostId()) => {
  const p = await ctRest(`pages/${id}?context=edit`);
  const html = ctDecode(p.content?.raw);
  return { id, status: p.status, modified: p.modified, featured: p.featured_media, template: p.template,
           codeBlocks: ((p.content?.raw || '').match(/\[fusion_code/g) || []).length, sha: html ? await ltSha(html) : null };
};

// Save Draft without the button (agent browsers block pop-ups; heartbeat can drop the normal submit).
window.ctSaveDraft = async (tries = 3) => {
  const before = await ctStatus();
  if (!['draft', 'auto-draft'].includes(before.status))
    throw new Error(`page ${before.id} is "${before.status}", not a draft: use ltApply/ltPreview (Preview Changes) instead`);
  const form = document.querySelector('form#post');
  const want = ltCurrent() ? await ltSha(ltCurrent()) : null;
  for (let i = 1; i <= tries; i++) {
    const fd = new FormData(form);
    fd.delete('publish'); fd.set('save', 'Save Draft'); fd.set('post_status', 'draft');
    const r = await fetch(new URL(form.getAttribute('action'), location.href).href, { method: 'POST', body: fd, credentials: 'same-origin' });
    const after = await ctStatus();
    if (r.ok && after.status === 'draft' && (!want || after.sha === want)) return { ok: true, tries: i, ...after };
    await ltWait(2500);
  }
  return { ok: false, ...(await ctStatus()) };
};

// Apply a mkdiff.py diff to the Code Block, paste it, Save Draft, verify the saved sha.
window.ctApplyDraft = async d => {
  if (typeof d === 'string') d = JSON.parse(await ltGunzip(d));
  let s = ltCurrent();
  for (const [a, b, t] of d.ops) s = s.slice(0, a) + t + s.slice(b);
  const sha = await ltSha(s);
  if (sha !== d.sha) throw new Error('sha mismatch ' + sha + ' (the editor holds a different base version)');
  const pasted = await ltPaste(s);
  const saved = await ctSaveDraft();
  return { sha, pasted, saved: saved.ok, savedSha: saved.sha, status: saved.status };
};

// Final sweep (WORKFLOW Step 7, or an audit): fetch a page LOGGED OUT and count what the rules require.
// url: the live URL, or the preview URL (then pass loggedOut=false, since previews need the session).
window.ctCheck = async (url, loggedOut = true) => {
  const r = await fetch(url, { credentials: loggedOut ? 'omit' : 'same-origin', cache: 'no-store' });
  const d = new DOMParser().parseFromString(await r.text(), 'text/html');
  const q = s => d.querySelectorAll(s).length;
  // Cloudflare email protection rewrites mailto: links to /cdn-cgi/l/email-protection (works for visitors via JS): skip + decode
  const links = [...new Set([...d.querySelectorAll('.ct-page a[href]')].map(a => a.getAttribute('href'))
    .filter(h => (h.startsWith(location.origin) || h.startsWith('/')) && !h.includes('/cdn-cgi/'))
    .map(h => new URL(h, location.origin).pathname))];
  const cf = hex => { const k = parseInt(hex.slice(0, 2), 16); let s = '';
    for (let i = 2; i < hex.length; i += 2) s += String.fromCharCode(parseInt(hex.slice(i, i + 2), 16) ^ k); return s; };
  const cfEmails = [...d.querySelectorAll('.ct-page [data-cfemail]')].map(e => cf(e.dataset.cfemail))
    .concat([...d.querySelectorAll('.ct-page a[href*="/cdn-cgi/l/email-protection#"]')].map(a => cf(a.getAttribute('href').split('#')[1])));
  const imgs = [...new Set([...d.querySelectorAll('.ct-page img[src*="/wp-content/"], .ct-page source[srcset*="/wp-content/"]')]
    .map(i => new URL((i.getAttribute('src') || i.getAttribute('srcset')).split(' ')[0], location.origin).pathname))];
  const bad = (await Promise.all([...links, ...imgs].map(u => fetch(u, { credentials: 'omit' })
    .then(x => [u, x.status, x.redirected ? new URL(x.url).pathname : '']).catch(() => [u, 'ERR', '']))))
    .filter(([, st, red]) => st !== 200 || red);
  // every address on the page (plain text, mailto, Cloudflare-encoded); form placeholders like name@company.com are expected
  const emails = [...new Set((d.querySelector('.ct-page')?.innerHTML.match(/[\w.+-]+@[\w-]+\.[\w.-]+/g) || []).concat(cfEmails))];
  return {
    http: r.status, h1: q('h1'), h1text: d.querySelector('h1')?.textContent.trim(), ctPage: q('.ct-page'),
    faq: q('details.ct-faq'), faqOpen: q('details.ct-faq[open]'), standins: q('[data-standin]'), placeholders: q('[data-placeholder]'),
    form: d.querySelector('form.forminator-custom-form')?.dataset.formId || null, recaptcha: q('.forminator-g-recaptcha'),
    wpforms: q('.wpforms-form'), slideshow: q('.post-slideshow, .fusion-flexslider'), emails,
    title: d.title, metaDesc: d.querySelector('meta[name=description]')?.content.length || 0,
    ogImage: d.querySelector('meta[property="og:image"]')?.content || null, robots: d.querySelector('meta[name=robots]')?.content || null,
    links: links.length, images: imgs.length, bad
  };
};
