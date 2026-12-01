// Forminator form converter (2026-12-01, the user's reference images: shared/rules/reference/form-reference-*.png).
// Used to bring every live form in line (shared/rules/forms.md → Changing a live form). Browser side, on Forminator →
// Forms of the site, with the kti helpers loaded. Install once per site (it lives in localStorage['kti:formfix']):
//   python3 -I shared/tools/bridge.py send shared/tools/form-fix.js --key formfix --site https://<host>
//   open the printed /send URL, then: eval(localStorage.ktiTools); await kti.receive()
// Then on Forminator → Forms:  eval(localStorage.ktiTools); eval(localStorage['kti:formfix'])
//   await formFixImport(<oldId>, {privacy: 'https://<host>/privacy-policy/'[, course: true]})   (the list reloads)
//   formList()[0]  → the new ID · await formVerify(<oldId>, <newId>, {same options})  → vsWanted must be []
//   then on any tab of the site: await swapForms([[<pageId>, <oldId>, <newId>, '<sha now>']])  (refuses a changed
//   sha or a second mention of the old ID: then kti.edit by hand, e.g. the CSS comment "Forminator (form <id>)").
// formFix: consent line "…, in line with the privacy policy." (linked), email placeholder name@company.com, the email
// Consent row; with course: Taiwan 82783's layout (Name+Email · Phone+Participants · Training needs · no Company).
// It throws when the form has other fields than expected, so it never guesses.
window.formFix = (json, { privacy, course = false }) => {
  const f = JSON.parse(json), F = f.data.fields;
  const AGREE = 'I agree that Knowles Training Institute may contact me about this enquiry';
  const c = F.find(x => x.type === 'consent'); if (!c) throw new Error('no consent field');
  c.consent_description = AGREE + ', in line with the ' + (privacy ? '<a href="' + privacy + '" target="_blank" rel="noopener">privacy policy</a>' : 'privacy policy') + '.';
  F.find(x => x.type === 'email').placeholder = 'name@company.com';
  for (const n of f.data.notifications) n['email-editor'] = n['email-editor'].split(AGREE + '.').join(AGREE + ', in line with the privacy policy.');
  if (course) {
    const by = id => { const x = F.find(y => y.element_id === id); if (!x) throw new Error('missing ' + id); return x; };
    const keep = ['name-1', 'email-1', 'phone-1', 'number-1', 'textarea-1', 'consent-1', 'captcha-1'].map(by);
    const rest = F.filter(x => !keep.includes(x));
    if (rest.length !== 1 || rest[0].element_id !== 'text-1' || rest[0].field_label !== 'Company') throw new Error('unexpected fields: ' + rest.map(x => x.element_id));
    const [name, email, phone, num, ta] = keep, w1 = name.wrapper_id, w2 = email.wrapper_id;
    for (const [x, w] of [[name, w1], [email, w1], [phone, w2], [num, w2]]) { x.wrapper_id = w; x.form_id = w; x.cols = '6'; }
    ta.placeholder = 'Tell us about the challenge, the skills you want to develop, or the outcomes you are looking for.';
    f.data.fields = keep;
    for (const n of f.data.notifications) n['email-editor'] = n['email-editor'].replace(/<tr><td[^>]*><strong[^>]*>Company<\/strong><br\s*\/?>\{text-1\}<\/td><\/tr>/, '');
    if (JSON.stringify(f).includes('text-1')) throw new Error('text-1 still referenced');
  }
  return JSON.stringify(f);
};
window.flatDiff = (a, b) => { const fl = (o, p = '', out = {}) => { if (o && typeof o === 'object') for (const k of Object.keys(o)) fl(o[k], p + '/' + k, out); else out[p] = o; return out; };
  const fa = fl(a), fb = fl(b); return [...new Set([...Object.keys(fa), ...Object.keys(fb)])].filter(k => String(fa[k]) !== String(fb[k])).map(k => [k, String(fa[k]).slice(0, 200), String(fb[k]).slice(0, 200)]); };
window.formList = () => [...document.querySelectorAll('.sui-accordion-item')].map(e => { const a = e.querySelector('a[href*="id="]'); const m = a && a.href.match(/[?&]id=(\d+)/); return [m ? +m[1] : null, e.querySelector('.sui-accordion-item-title')?.textContent.replace(/Select this module/,'').replace(/\s+/g,' ').trim().slice(0, 60)]; }).filter(x => x[0]);
window.formVerify = async (oldId, newId, opts) => { await kti.formExport(oldId); const want = JSON.parse(formFix(window._formJson, opts)); await kti.formExport(newId); const got = JSON.parse(window._formJson);
  return { vsWanted: flatDiff(want, got).filter(x => !/client_id|previous_status/.test(x[0]) && !(x[0].endsWith('email-editor') && x[1].replace(/&nbsp;/g, ' ') === x[2].replace(/&nbsp;/g, ' '))) }; };
window.formFixImport = async (oldId, opts) => {
  await kti.formExport(oldId); const out = formFix(window._formJson, opts);
  let ta = document.querySelector('textarea[name="importable"]');
  if (!ta || !ta.offsetParent) { [...document.querySelectorAll('.sui-wrap button, .sui-wrap a')].find(b => /^\s*import\s*$/i.test(b.textContent) && b.offsetParent).click();
    for (let i = 0; i < 40 && !(ta = document.querySelector('textarea[name="importable"]'))?.offsetParent; i++) await kti.wait(250); }
  if (!ta?.offsetParent) throw new Error('import popup did not open');
  ta.value = out; ta.dispatchEvent(new Event('input', { bubbles: true }));
  const tick = document.querySelector('#change-recipients'); if (tick) tick.checked = false;
  const go = [...ta.closest('.sui-modal, .sui-box, form, body').querySelectorAll('button')].find(b => /^\s*import\s*$/i.test(b.textContent) && b.offsetParent);
  setTimeout(() => go.click(), 100); return 'importing ' + oldId + ' (' + out.length + ' bytes); the list reloads';
};
window.swapForms = async list => { const out = []; for (const [pid, old, nu, log] of list) { try { const g = await kti.grep(pid, String(old), { ctx: 30 });
  if (g.sha !== log) { out.push([pid, 'sha ' + g.sha + ' ≠ logged ' + log + ': not saved', g.count, g.hits.map(h => h.text)]); continue; }
  if (g.count !== 1) { out.push([pid, 'old id found ' + g.count + '×: not saved', g.hits.map(h => h.text)]); continue; }
  const r = await kti.edit(pid, [['[forminator_form id="' + old + '"]', '[forminator_form id="' + nu + '"]']], { expectSha: log, formId: nu }); out.push([pid, r.website, r.before, r.sha, r.warnings]); } catch (e) { out.push([pid, 'ERR ' + e.message]); } } return out; };
