// Nigeria lunch mother page, Tweaks 6 follow-up (2026-12-16): three options for the Get in Touch side card, shown in the
// browser pane's page tab only (DOM, nothing saved; the page has no draft: PIPELINE.md → A redesign item).
// User: "Redesign the side card in the enquiry section. I don't like that there's a lot of whitespace on it."
// At 1440 the card is stretched to the form's 888px while its content needs ~620px: two 124px gaps.
// A switch above the section (Now · A · B · C) swaps the card in place. Loaded by eval from localStorage['kti:ng-es-opts'].
(() => {
  const root = document.querySelector('.mlt-page #mlt-enquire') || document.getElementById('mlt-enquire');
  const es = root.querySelector('aside.mlt-es');
  const ORIG = es.outerHTML;
  const svgOf = sel => { const e = es.querySelector(sel); return e ? e.outerHTML : ''; };
  const S = { chat: svgOf('.mlt-es__chat svg'), clock: svgOf('.mlt-es__reply svg'), award: svgOf('.mlt-es__trust svg') };
  const [mail, globe] = [...es.querySelectorAll('.mlt-es__ic svg')].map(x => x.outerHTML);
  const NG = 'https://nigeria.knowlesti.com';
  const head = `<div class="mlt-es__top"><span class="mlt-es__chat">${S.chat}</span><h3>We’re Here to Help</h3>
<p>Tell us who’s attending and how much time you have. We’ll suggest topics that fit your team’s goals and schedule.</p>
<p class="mlt-es__reply">${S.clock}We reply within 1 working day</p></div>`;
  const tiles = `<ul class="mlt-es__tiles"><li><span class="mlt-es__ic">${mail}</span><span><small>Email us</small><a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></span></li><li><span class="mlt-es__ic">${globe}</span><span><small>Visit our website</small><a href="${NG}/" target="_blank" rel="noopener">nigeria.knowlesti.com</a></span></li></ul>`;
  const STEPS = [['Tell us your goals', 'Who’s attending, the date and what you want them to take away.'],
                 ['We suggest topics', 'A shortlist of talks that fit your team, within 1 working day.'],
                 ['Book your lunch session', 'Pick a date; we tailor the talk with examples from your workplace.']];
  const vsteps = `<div class="mlt-es__steps mlt-esV"><p class="mlt-es__h">What happens next</p><ol>${STEPS.map((s, i) => `<li><span>${i + 1}</span><b>${s[0]}</b><em>${s[1]}</em></li>`).join('')}</ol></div>`;
  const trust = `<p class="mlt-es__trust">${S.award}<span><b>231</b> lunch talks · <b>17</b> topic areas</span></p>`;
  const motto = `<p class="mlt-es__motto">Empowering Potential. Elevating Performance.</p>`;
  const TALKS = [['Active Listening', '/active-listening-lunch-talk-in-nigeria/'], ['Time Management', '/time-management-lunch-talk-in-nigeria/'],
                 ['Stress Management', '/stress-management-lunch-talk-in-nigeria/'], ['Emotional Intelligence', '/emotional-intelligence-lunchtime-talk-in-nigeria/'],
];
  const chips = `<div class="mlt-esT"><p class="mlt-es__h">Talks to start with</p><ul>${TALKS.map(t => `<li><a href="${NG}${t[1]}" target="_blank" rel="noopener">${t[0]}</a></li>`).join('')}</ul></div>`;
  const OPT = {
    now: ORIG,
    // A · the same light card, "What happens next" down the card with a line each; even gaps
    a: `<aside class="mlt-es mlt-esA" aria-label="Contact details">${head}<div class="mlt-es__body">${tiles}${vsteps}${trust}</div>${motto}</aside>`,
    // B · one midnight card: glass contact rows, the steps down the card, four real talks as chips, sunflower motto
    b: `<aside class="mlt-es mlt-esB" aria-label="Contact details">${head}<div class="mlt-es__body">${tiles}${vsteps}${chips}${trust}</div>${motto}</aside>`,
    // C · the card as tall as its content (even 20px gaps), sticking beside the form while it scrolls
    c: ORIG.replace('class="mlt-es"', 'class="mlt-es mlt-esC"'),
  };
  const CSS = `
.kti-optbar{position:sticky;top:8px;z-index:60;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px;width:max-content;max-width:calc(100% - 24px);margin:0 auto 16px;padding:8px 12px;border-radius:999px;background:#111833;box-shadow:0 12px 28px -12px rgba(17,24,51,.6);font:700 13px/1.2 Inter,system-ui,sans-serif;color:#fff}
.kti-optbar span{letter-spacing:.1em;text-transform:uppercase;color:#FFC043}
.kti-optbar button{min-height:36px;padding:6px 14px;border:1px solid rgba(255,255,255,.35);border-radius:999px;background:transparent;color:#fff;font:700 13px/1.2 Inter,system-ui,sans-serif;cursor:pointer}
.kti-optbar button[aria-pressed=true]{background:#C8461B;border-color:#C8461B}
/* shared: vertical steps with a line each */
.mlt-page .mlt-esV ol{display:grid;grid-template-columns:minmax(0,1fr)!important;gap:14px}
.mlt-page .mlt-esV ol::before{left:16px!important;right:auto!important;top:18px!important;bottom:18px;border-top:0!important;border-left:2px dashed #EBCDBE}
.mlt-page .mlt-esV li{display:grid!important;grid-template-columns:34px minmax(0,1fr);column-gap:14px;row-gap:2px;align-items:start!important;text-align:left!important}
.mlt-page .mlt-esV li span{grid-row:1 / 3}
.mlt-page .mlt-esV li b{font:700 15px/1.3 var(--hf);color:var(--navy);padding-top:6px}
.mlt-page .mlt-esV li em{font:400 14px/1.45 var(--bf);font-style:normal;color:var(--muted)}
/* A: light card; each step a cream card (fills the height), even gaps */
.mlt-page .mlt-esA .mlt-esV ol{gap:10px}
.mlt-page .mlt-esA .mlt-esV ol::before{display:none}
.mlt-page .mlt-esA .mlt-esV li{padding:14px 16px 14px 12px;border:1px solid var(--line);border-radius:12px;background:#FFF8F2}
.mlt-page .mlt-esA .mlt-esV li span{box-shadow:none}
.mlt-page .mlt-esA .mlt-es__body{justify-content:space-between;gap:22px;padding:22px 30px 0}
.mlt-page .mlt-esA .mlt-es__steps{margin:0;padding:0}
.mlt-page .mlt-esA p.mlt-es__trust{margin:0;padding:0 0 18px}
/* B: one midnight card */
.mlt-page aside.mlt-esB{background:radial-gradient(70% 40% at 100% 0,rgba(200,70,27,.28),transparent 70%),linear-gradient(160deg,var(--navy),var(--deep));border-color:transparent;color:#E6E8F2}
.mlt-page .mlt-esB .mlt-es__top{background:none;padding-bottom:6px}
.mlt-page .mlt-esB .mlt-es__body{justify-content:space-between;gap:20px;padding:20px 30px 0}
.mlt-page .mlt-esB .mlt-es__tiles li{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.16)}
.mlt-page .mlt-esB .mlt-es__tiles li:hover{background:rgba(255,255,255,.12);border-color:rgba(255,255,255,.3)}
.mlt-page .mlt-esB .mlt-es__ic{background:#C8461B;color:#fff}
.mlt-page .mlt-esB .mlt-es__tiles small{color:#C9CEE0}
.mlt-page .mlt-esB .mlt-es__tiles a{color:#fff}
.mlt-page .mlt-esB .mlt-es__tiles a:hover{color:#FFC043}
.mlt-page .mlt-esB .mlt-es__h{color:#FFC043!important}
.mlt-page .mlt-esB .mlt-es__steps{margin:0;padding:0}
.mlt-page .mlt-esB .mlt-esV ol::before{border-left-color:rgba(255,255,255,.28)}
.mlt-page .mlt-esB .mlt-esV li span{background:#FFC043;color:#111833;box-shadow:0 0 0 5px #1B2440}
.mlt-page .mlt-esB .mlt-esV li b{color:#fff}
.mlt-page .mlt-esB .mlt-esV li em{color:#C9CEE0}
.mlt-page .mlt-esT ul{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-esT li{margin:0}
.mlt-page .mlt-esT a{display:inline-flex;align-items:center;min-height:36px;padding:6px 14px;border:1px solid rgba(255,255,255,.26);border-radius:999px;background:rgba(255,255,255,.06);font:600 14px/1.2 var(--bf);color:#fff;text-decoration:none}
.mlt-page .mlt-esT a:hover{background:#C8461B;border-color:#C8461B}
.mlt-page .mlt-esB p.mlt-es__trust{margin:0;padding:0 0 18px;color:#C9CEE0}
.mlt-page .mlt-esB .mlt-es__trust b{color:#fff}
.mlt-page .mlt-esB .mlt-es__trust svg{color:#FFC043}
.mlt-page .mlt-esB .mlt-es__motto{background:rgba(0,0,0,.22);color:#FFC043}
/* C: as tall as its content, sticky beside the form */
.mlt-page aside.mlt-esC{align-self:start;position:sticky;top:24px}
.mlt-page .mlt-esC .mlt-es__body{padding:20px 30px 0}
.mlt-page .mlt-esC .mlt-es__steps{margin-top:0;padding-top:24px}
.mlt-page .mlt-esC p.mlt-es__trust{margin:0;padding:20px 0 18px}
@container (max-width:480px){.mlt-page .mlt-esA .mlt-es__body,.mlt-page .mlt-esB .mlt-es__body,.mlt-page .mlt-esC .mlt-es__body{padding:20px 20px 0}}
`;
  let st = document.getElementById('kti-es-css'); if (!st) { st = document.createElement('style'); st.id = 'kti-es-css'; document.body.appendChild(st); }
  st.textContent = CSS;
  let bar = document.querySelector('.kti-optbar');
  if (!bar) { bar = document.createElement('div'); bar.className = 'kti-optbar'; root.prepend(bar); }
  bar.innerHTML = '<span>Side card</span>' + [['now', 'Now'], ['a', 'A · Timeline'], ['b', 'B · Midnight'], ['c', 'C · Compact']].map(([k, l]) => `<button type="button" data-k="${k}">${l}</button>`).join('');
  window.ktiEs = k => {
    const cur = root.querySelector('aside.mlt-es'); const t = document.createElement('div'); t.innerHTML = OPT[k]; cur.replaceWith(t.firstElementChild);
    bar.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k ? 'true' : 'false'));
    return k;
  };
  bar.addEventListener('click', e => { const b = e.target.closest('button'); if (b) window.ktiEs(b.dataset.k); });
  window.ktiEs('a');
  return 'options ready';
})();
