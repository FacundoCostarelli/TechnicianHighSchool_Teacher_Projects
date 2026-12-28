(() => {
const q = new URLSearchParams(location.search), P = q.get('print'), $ = s => document.querySelector(s), all = s => [...document.querySelectorAll(s)], es = document.documentElement.lang === 'es';
if (P) { document.body.classList.add('pt'); const c = q.get('c'); all('.pg').forEach(x => x.classList.toggle('on', c ? x.id === P + c : x.id === 'h' || x.id[0] === P)); all('details').forEach(d => d.open = true); return; }
let k = 't', c = 0; const names = all('#dial a').map(a => a.title);
const go = () => {
  let h = location.hash.slice(1) || 'h'; const m = /^([tes])(\d+)$/.exec(h); if (!m) h = 'h'; else { k = m[1]; } c = m ? +m[2] : 0;
  all('.pg').forEach(x => x.classList.toggle('on', x.id === h)); all('.tabs a').forEach(a => { a.href = '#' + a.dataset.k + (c || 1); a.classList.toggle('on', !!c && a.dataset.k === k); });
  all('#dial a').forEach((a, i) => { a.href = '#' + k + (i + 1); a.classList.toggle('on', i + 1 === c); }); const d = $('#dial'), n = $('#needle'); n.style.opacity = c ? 1 : 0; if (c) n.style.transform = `translateX(${d.clientWidth * (c - .5) / 10 - 1}px)`;
  const p = $('#prev'), x = $('#next'); p.textContent = c > 1 ? '← ' + names[c - 2] : ''; p.href = '#' + k + (c - 1); x.textContent = c < 10 ? names[c] + ' →' : ''; x.href = '#' + k + (c + 1);
  dispatchEvent(new Event('resize')); if (to) { const e = document.getElementById(to); to = 0; e && e.scrollIntoView(); } else scrollTo(0, 0);
};
let to = 0; document.addEventListener('click', e => { const a = e.target.closest('a[data-to]'); if (a) to = a.dataset.to; }); addEventListener('hashchange', go); addEventListener('resize', () => { if (c) $('#needle').style.transform = `translateX(${$('#dial').clientWidth * (c - .5) / 10 - 1}px)`; }); addEventListener('DOMContentLoaded', go);
})();
