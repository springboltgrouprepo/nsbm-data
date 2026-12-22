{
// Where fit-check leads go. With no address set, the form opens an email to LEAD_EMAIL instead.
const ENDPOINT = '';
const LEAD_EMAIL = 'hello@nsbm.ai';
const PREVIEW = false;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const menu = $('#menu'), nav = $('nav');
menu.addEventListener('click', () => menu.setAttribute('aria-expanded', nav.classList.toggle('open')));
nav.addEventListener('click', () => { nav.classList.remove('open'); menu.setAttribute('aria-expanded', false); });
// Industries menu: opens on hover, or with the arrow button for keyboard and touch.
const has = $('.has'), chev = $('.chev');
const mega = on => { has.classList.toggle('on', on); chev.setAttribute('aria-expanded', on); };
chev.addEventListener('click', e => { e.stopPropagation(); mega(!has.classList.contains('on')); });
if (matchMedia('(hover:hover)').matches) { has.addEventListener('mouseenter', () => mega(true)); has.addEventListener('mouseleave', () => mega(false)); }
has.addEventListener('click', e => { if (e.target.closest('a')) mega(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') { mega(false); } });
document.addEventListener('click', e => { if (!has.contains(e.target)) mega(false); });
// The message example plays once each time it scrolls into view. Without motion it is simply all there.
const chat = $('.chat');
if (chat && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  new IntersectionObserver(([e]) => { if (e.isIntersecting) chat.classList.add('go'); else if (!e.intersectionRatio) chat.classList.remove('go'); }, { threshold: [0, .5] }).observe(chat);
}
// Industry links preselect the fit check.
document.addEventListener('click', e => {
  const a = e.target.closest('a[data-ind]'); if (!a) return;
  try { sessionStorage.setItem('ind', a.dataset.ind); } catch {}
  if ($('#f-ind')) $('#f-ind').value = a.dataset.ind;
});
const fit = $('#fit');
if (fit) {
  try { const i = sessionStorage.getItem('ind'); if (i) $('#f-ind').value = i; } catch {}
  const pick = n => fit.querySelector(`[name=${n}]:checked`)?.value;
  const verdict = () => {
    const ind = $('#f-ind').value, size = pick('size'), years = pick('years'), state = pick('state');
    if (ind === 'health') return ['Not a match', 'We do not work with healthcare companies or patient records. Thank you for checking first.'];
    if (size === '1 to 14') return ['Not a match right now', 'We work with companies that have, or had, 15 or more people. If you grow past that, come back.'];
    if (years === 'Under 1') return ['Too early', 'Buyers want at least a few years of history. Keep your accounts and your old projects, and check again later.'];
    const notes = [];
    if (size === '15 to 29') notes.push('Some buyers ask for 30 or more people, so we would look at the ones that take companies your size.');
    if (years === '1 to 2') notes.push('Three or more years of records is the usual starting point, so a shorter history may limit your options.');
    if (state !== 'Running') notes.push('Keep every account open for now. Not every buyer takes companies that are closing, and we will tell you early.');
    if (ind === 'other') notes.push('Your industry is not on our list yet, so tell us about it.');
    return [notes.length ? 'You may be a match' : 'You look like a match', (notes.join(' ') || 'Your size and history fit what buyers ask for.') + ' The next step is a short call. This is not an offer.', true];
  };
  fit.addEventListener('submit', e => {
    e.preventDefault();
    const miss = !$('#f-ind').value ? 'Choose an industry.' : !pick('size') ? 'Choose your company size.' : !pick('years') ? 'Choose how many years of records you have.' : !fit.querySelector('[name=tools]:checked') ? 'Pick at least one tool.' : !pick('state') ? 'Tell us where the company is today.' : '';
    $('#f-err').textContent = miss; if (miss) return;
    const [h, p, ok] = verdict(), r = $('#result');
    r.innerHTML = `<h2>${h}</h2><p>${p}</p>` + (ok ? `<form id="lead"><div><label for="l-name">Your name</label><input id="l-name" autocomplete="name" required></div><div><label for="l-co">Company</label><input id="l-co" autocomplete="organization" required></div><div><label for="l-mail">Work email</label><input id="l-mail" type="email" autocomplete="email" required></div><button class="btn">Ask for a call</button><p class="fine" id="l-msg" role="status"></p></form>` : '') + '<p style="margin:22px 0 0"><button class="btn alt" type="button" id="again">Change my answers</button></p>';
    fit.hidden = true; r.hidden = false; r.focus(); r.scrollIntoView({ block: 'center' });
    $('#again').onclick = () => { r.hidden = true; fit.hidden = false; };
    $('#lead')?.addEventListener('submit', async ev => {
      ev.preventDefault(); const m = $('#l-msg');
      if (PREVIEW) { m.textContent = 'This is a preview, so nothing was sent. On the live site this goes to NSBM.'; return; }
      if (!ENDPOINT) {
        const tools = [...fit.querySelectorAll('[name=tools]:checked')].map(x => x.value).join(', ');
        const body = `Name: ${$('#l-name').value}\nCompany: ${$('#l-co').value}\nEmail: ${$('#l-mail').value}\nIndustry: ${$('#f-ind').selectedOptions[0].text}\nPeople: ${pick('size')}\nYears of records: ${pick('years')}\nTools: ${tools}\nStatus: ${pick('state')}`;
        m.textContent = `Your email app should open with your answers filled in. Press Send there to reach us. If nothing opened, write to ${LEAD_EMAIL}.`;
        location.href = `mailto:${LEAD_EMAIL}?subject=${encodeURIComponent('Fit check: ' + $('#l-co').value)}&body=${encodeURIComponent(body)}`;
        return;
      }
      try {
        const res = await fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ name: $('#l-name').value, company: $('#l-co').value, email: $('#l-mail').value, industry: $('#f-ind').value, size: pick('size'), years: pick('years'), tools: [...fit.querySelectorAll('[name=tools]:checked')].map(x => x.value), state: pick('state') }) });
        if (!res.ok) throw 0; m.textContent = 'Thank you. We have your details and will be in touch.';
      } catch { m.textContent = 'That did not go through. Please write to hello@nsbm.ai.'; }
    });
  });
}
/*ROUTER*/
}
