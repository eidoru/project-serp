// Lunch Talk browser helpers: run in the WordPress EDITOR tab (post.php?post=<ID>&action=edit).
// Install once per site origin (it survives reloads, because it lives in localStorage):
//   localStorage.setItem('ltTools', `<this whole file>`)
// Then every later call is just:
//   eval(localStorage.ltTools); await ltApply(<diff object or gz-b64 string>)
// Everything is saved only as an autosave/preview. Nothing here clicks Update.

window.ltSha = async s => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))]
  .slice(0, 8).map(b => b.toString(16).padStart(2, '0')).join('');
window.ltWait = ms => new Promise(r => setTimeout(r, ms));
window.ltGunzip = async b64 => await new Response(new Blob([Uint8Array.from(atob(b64), c => c.charCodeAt(0))])
  .stream().pipeThrough(new DecompressionStream('gzip'))).text();

// Current Code Block HTML, read from the editor (the source of truth, not localStorage).
window.ltCurrent = () => {
  const m = document.querySelector('#content').value.match(/\[fusion_code[^\]]*\]([\s\S]*?)\[\/fusion_code\]/);
  return m ? decodeURIComponent(escape(atob(m[1].trim()))) : null;
};

// Put HTML into the (single) Avada Code Block through the builder UI, then verify.
window.ltPaste = async html => {
  [...document.querySelectorAll('#fusion_builder_container a')].find(a => /Element Options/i.test(a.title || '')).click();
  await ltWait(2000);
  [...document.querySelectorAll('.CodeMirror')].find(c => c.offsetParent).CodeMirror.setValue(html);
  await ltWait(400);
  [...document.querySelectorAll('.fusion-builder-modal-bottom-container a, .fusion-builder-modal-bottom-container button')]
    .find(b => b.offsetParent && /save/i.test(b.textContent)).click();
  await ltWait(1200);
  return ltCurrent() === html;
};

// Save the autosave + preview (agent browsers often block the Preview pop-up, e.g. Claude's pane). Retries on server errors.
window.ltPreview = async (tries = 4) => {
  const form = document.querySelector('form#post');
  for (let i = 1; i <= tries; i++) {
    document.querySelector('#wp-preview').value = 'dopreview';
    const fd = new FormData(form);
    document.querySelector('#wp-preview').value = '';
    const r = await fetch(new URL(form.getAttribute('action'), location.href).href, { method: 'POST', body: fd, credentials: 'same-origin' });
    if (r.ok && r.url.includes('preview=true')) return { ok: true, tries: i, url: r.url };
    await ltWait(2500);
  }
  return { ok: false };  // the autosave may still have saved: check /wp-json/wp/v2/pages/<ID>/autosaves
};

// Apply a mkdiff.py diff (object, or gzip+base64 string from tools/pack.py), paste, preview.
window.ltApply = async d => {
  if (typeof d === 'string') d = JSON.parse(await ltGunzip(d));
  let s = ltCurrent();
  for (const [a, b, t] of d.ops) s = s.slice(0, a) + t + s.slice(b);
  const sha = await ltSha(s);
  if (sha !== d.sha) throw new Error('sha mismatch ' + sha + ' (the editor holds a different base version)');
  const pasted = await ltPaste(s);
  const preview = await ltPreview();
  return { sha, pasted, preview: preview.ok, tries: preview.tries };
};

// Full upload (first paste of a page): ltPasteFull(<gz-b64 of staging-copy.html>, '<sha>')
window.ltPasteFull = async (b64, expectSha) => {
  const s = await ltGunzip(b64);
  const sha = await ltSha(s);
  if (expectSha && sha !== expectSha) throw new Error('sha mismatch ' + sha);
  return { sha, pasted: await ltPaste(s), preview: (await ltPreview()).ok };
};
