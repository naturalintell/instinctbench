// The pages work without this file. It adds sorting, filters, the tools and the charts that answer to a choice.
{
const $ = (i) => document.getElementById(i), $$ = (q, e = document) => [...e.querySelectorAll(q)], esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => '&#' + c.charCodeAt(0) + ';');
const root = new URL('.', document.currentScript.src).href, pct = (x, d = 0) => (100 * x).toFixed(d) + '%', usd = (x) => '$' + (x < 0.1 ? x.toFixed(3) : x.toFixed(2)), none = (x) => x === '', get = (p) => fetch(root + p).then((r) => { if (!r.ok) throw Error(p); return r.json(); });
const nice = (s) => s.replace(/_/g, ' ').replace(/^./, (c) => c.toUpperCase());
const wilsonHigh = (w, n) => { const z = 1.96, p = w / n, d = 1 + z * z / n; return Math.min(1, (p + z * z / (2 * n) + z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / d); };
// links to the parts of the old one-page site
if (document.body.classList.contains('home')) { const old = { '#gap': 'decisions/', '#threshold': 'decisions/', '#items': 'decisions/', '#models': 'leaderboard/', '#calibration': 'leaderboard/#calibration', '#labels': '#answers', '#use': '#start' }[location.hash]; if (old) location.replace(old[0] === '#' ? old : root + old); }
$$('[data-copy]').forEach((b) => (b.onclick = async () => { await navigator.clipboard.writeText(b.previousElementSibling.textContent); b.textContent = 'Copied'; setTimeout(() => (b.textContent = 'Copy'), 1600); }));

// ---- four real decisions
if ($('another')) {
  const C = JSON.parse($('cases').textContent), box = $('case'); let at = 0; $('another').hidden = false;
  $('another').onclick = () => {
    const c = C[(at = (at + 1) % C.length)]; box.querySelector('.what').textContent = c.what; box.querySelector('h3').textContent = c.ask;
    box.querySelector('.facts').innerHTML = c.facts.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('');
    box.querySelector('.ask').innerHTML = c.options.map(([o, p], i) => `<li class="${i ? '' : 'top1'}"><span>${esc(o)}</span><i style="--v:${p}%"></i><span>${p}%</span></li>`).join('');
    const e = box.querySelector('.end p'), b = e.querySelector('b'); e.firstChild.textContent = e.firstChild.textContent.replace(/in \d+ ms/, `in ${c.ms} ms`); b.textContent = `${c.ok ? 'Right' : 'Wrong'}. ${c.end}`;
  };
}
// ---- the phone menu closes when an entry is chosen or the page is touched
const menu = $('.menu'); if (menu) addEventListener('click', (e) => { if (menu.open && !e.target.closest('.menu summary')) menu.open = false; });

// ---- leaderboard: sorting
$$('[data-sort]').forEach((b) => (b.onclick = () => {
  const k = b.dataset.sort, up = !['accuracy', 'cover'].includes(k), table = b.closest('table'), body = table.tBodies[0]; $$('th', table).forEach((t) => t.removeAttribute('aria-sort')); b.parentElement.setAttribute('aria-sort', up ? 'ascending' : 'descending');
  [...body.rows].sort((p, q) => none(p.dataset[k]) - none(q.dataset[k]) || (p.dataset[k] - q.dataset[k]) * (up ? 1 : -1)).forEach((r) => body.append(r));
}));
// ---- the list of decisions
if ($('list')) {
  const rows = $$('#list a'), seg = $$('.tools .seg button'), words = rows.map((r) => r.textContent.toLowerCase()); let v = '';
  const show = () => { const q = $('find').value.toLowerCase().split(/\s+/).filter(Boolean), a = $('area').value; let n = 0; const where = (d) => !a || (a.startsWith('s:') ? d.s === a.slice(2) : d.a === a); rows.forEach((r, i) => { r.hidden = !((!v || r.dataset.v === v) && where(r.dataset) && q.every((w) => words[i].includes(w))); n += !r.hidden; }); $('none').hidden = n > 0; };
  $('find').oninput = $('area').onchange = show; seg.forEach((b) => (b.onclick = () => { v = b.dataset.v; seg.forEach((x) => x.setAttribute('aria-pressed', x === b)); show(); }));
}
// ---- one kind of decision: threshold and items
if ($('item')) get(`data/kinds/${location.pathname.match(/decisions\/([^/]+)/)[1]}.json`).then((D) => {
  const M = Object.fromEntries(D.models.map((m) => [m[0], m])), right = (x, s) => x.answers[s]?.[0] === x.label;
  const best = (a, e, up) => { a = [...a].sort((p, q) => q[0] - p[0]); let w = 0, r = null; a.forEach((p, i) => { w += !p[1]; if (i + 1 < a.length && a[i + 1][0] === p[0]) return; const n = i + 1; if ((up ? wilsonHigh(w, n) : w / n) <= e) r = { t: p[0], share: n / a.length, err: w / n, hi: wilsonHigh(w, n) }; }); return r; };
  const thr = () => {
    const s = $('thr-model').value, e = +$('thr-error').value, a = D.wide[s] || D.items.filter((x) => x.answers[s]).map((x) => [x.answers[s][1], right(x, s)]), r = best(a, e), c = best(a, e, true), acc = a.reduce((t, y) => t + +y[1], 0) / a.length;
    $('thr-out').textContent = r ? `Act when the probability is ${r.t.toFixed(2)} or higher. That covers ${pct(r.share)} of decisions, with ${pct(r.err, 1)} wrong.` : `No threshold keeps wrong answers within ${pct(e)}. Send this decision to a reasoning model or a person.`;
    $('thr-note').textContent = `Right on ${pct(acc)} of ${a.length} items when it answers all of them${M[s][3] == null ? '' : `, at ${usd(M[s][3])} per 1,000`}. ${r ? `With this few items the true error could be as high as ${pct(r.hi, 1)}. ` : ''}${c ? `To be 95% certain of staying within ${pct(e)}, act at ${c.t.toFixed(2)} or higher, which covers ${pct(c.share)}.` : `There are too few items to be 95% certain of staying within ${pct(e)}.`} Check it on your own data.`;
  };
  if (D.models.length) { $('thr-model').onchange = $('thr-error').onchange = thr; thr(); }
  $('item-show')?.insertAdjacentHTML('beforeend', D.models.map((m) => `<option value="${m[0]}">Wrong: ${esc(m[1])}</option>`).join(''));
  let at = 0, view = D.items; const half = (x, k) => { const g = D.models.filter((m) => m[2] === k); return g.filter((m) => right(x, m[0])).length / g.length; };
  const draw = () => {
    const x = view[at]; $('prev').disabled = $('next').disabled = view.length < 2; if (!x) { $('item').innerHTML = '<p>No item matches.</p>'; return; }
    const ev = Object.entries(x.evidence).map(([k, v]) => `${nice(k)}: ${v === null ? 'none' : typeof v === 'object' ? JSON.stringify(v) : v}`).join('\n');
    $('item').innerHTML = `<div><h3>Item ${at + 1} of ${view.length}</h3><pre tabindex="0">${esc(x.state)}</pre><p class="q">${esc(x.question)}</p><ul class="opts">${Object.entries(x.options).map(([k, v]) => `<li class="${k === x.label ? 'yes' : ''}"><span>${esc(v)}</span><span>${k === x.label ? 'Right answer' : ''}</span></li>`).join('')}</ul></div><div>${D.models.length && !Object.keys(x.answers).length ? '<p class="note">Not every model has answered this item, so it is not scored.</p>' : D.models.length ? `<h3>What the models said</h3><table><tbody>${D.models.map((m) => `<tr class="${m[2]}"><td class="who">${esc(m[1])}</td><td class="${right(x, m[0]) ? '' : 'no'}">${right(x, m[0]) ? 'Right' : 'Wrong'}</td><td class="n">${pct(x.answers[m[0]][1])}</td></tr>`).join('')}</tbody></table>` : ''}${ev ? `<h3>The evidence</h3><pre class="ev">${esc(ev)}</pre>` : ''}${/^https:/.test(x.url) ? `<p><a href="${esc(x.url)}">Open the source</a></p>` : ''}</div>`;
  };
  if ($('item-show')) $('item-show').onchange = () => { const w = $('item-show').value; view = D.items.filter((x) => (w === 'all' ? true : !Object.keys(x.answers).length ? false : w === 'split' ? half(x, 'fast') < 0.5 && half(x, 'slow') > 0.5 : !right(x, w))); at = 0; draw(); };
  $('next').onclick = () => { at = (at + 1) % view.length; draw(); }; $('prev').onclick = () => { at = (at - 1 + view.length) % view.length; draw(); };
}).catch(() => { if ($('thr-out')) $('thr-out').textContent = 'The answers could not be loaded.'; });
// ---- calibration, and one step first, then reasoning
if ($('cal')) get('data/models.json').then((D) => {
  const M = Object.fromEntries(D.models.map((m) => [m.slug, m])), opt = (f) => D.models.filter(f).map((m) => `<option value="${m.slug}">${esc(m.name)}</option>`).join('');
  $('cal-model').innerHTML = opt(() => true); $('cas-fast').innerHTML = opt((m) => m.mode === 'fast' && m.nano.some(Boolean)); $('cas-slow').innerHTML = opt((m) => m.mode === 'slow'); $('cal-model').value = $('cas-fast').value;
  const cal = () => {
    const m = M[$('cal-model').value], x = (v) => 48 + v * 600, y = (v) => 400 - v * 380, n = m.calibration.reduce((a, z) => a + z.n, 0), said = m.calibration.reduce((a, z) => a + z.n * z.conf, 0) / n;
    $('cal-out').textContent = `Says ${pct(said)} on average, and is right ${pct(m.accuracy)}. Calibration error ${m.ece.toFixed(3)}.`; $('cal').setAttribute('viewBox', '0 -20 664 476');
    $('cal').innerHTML = [0, 0.25, 0.5, 0.75, 1].map((v) => `<line class="grid-line" x1="48" x2="648" y1="${y(v)}" y2="${y(v)}"/><text x="39" y="${y(v) + 5}" text-anchor="end">${pct(v)}</text><text x="${x(v)}" y="424" text-anchor="${v === 1 ? 'end' : 'middle'}">${pct(v)}</text>`).join('') + `<line class="axis" x1="48" y1="400" x2="648" y2="20"/><text x="648" y="450" text-anchor="end">Probability the model gave</text><text x="0" y="-4">Share right</text>` + m.calibration.map((b) => `<circle class="dot ${m.mode === 'fast' ? 'f' : 's'}" cx="${x(b.conf)}" cy="${y(b.acc)}" r="${5 + 13 * Math.sqrt(b.n / m.n)}"><title>${b.n.toLocaleString('en-US')} answers: said ${pct(b.conf)}, right ${pct(b.acc)}</title></circle>`).join('');
  };
  const cas = () => {
    const f = M[$('cas-fast').value], s = M[$('cas-slow').value], n = f.conf.length, o = f.conf.map((c, i) => i).sort((a, b) => f.conf[a] - f.conf[b] || a - b), pts = []; let ok = 0, cost = 0; for (let i = 0; i < n; i++) { ok += +f.ok[i]; cost += f.nano[i]; }
    pts.push([ok / n, cost / n / 1e6]); o.forEach((i) => { ok += +s.ok[i] - +f.ok[i]; cost += s.nano[i]; pts.push([ok / n, cost / n / 1e6]); });
    const q = +$('cas-share').value, k = Math.round((n * q) / 100), p = pts[k], alone = s.nano.reduce((a, b) => a + b, 0) / n / 1e6, lo = Math.floor(pts[0][0] * 20) / 20, x = (i) => 48 + (i / n) * 600, y = (v) => 340 - ((v - lo) / (1 - lo)) * 320, tk = []; for (let v = lo; v < 1.001; v += 0.05) tk.push(v);
    $('cas-label').textContent = `${q}% sent on to the reasoning model`; $('cas-out').textContent = `${pct(p[0], 1)} right, at ${usd(p[1])} per 1,000`;
    $('cas-note').textContent = `${s.name} alone: ${pct(pts[n][0], 1)} at ${usd(alone)}. ${f.name} alone: ${pct(pts[0][0], 1)} at ${usd(pts[0][1])}.` + (k && k < n ? ` This sends on every answer below ${f.conf[o[k]].toFixed(2)}.` : ''); $('cas').setAttribute('viewBox', '0 0 664 380');
    $('cas').innerHTML = tk.map((v) => `<line class="grid-line" x1="48" x2="648" y1="${y(v)}" y2="${y(v)}"/><text x="39" y="${y(v) + 5}" text-anchor="end">${pct(v)}</text>`).join('') + [0, 50, 100].map((v) => `<text x="${x((v * n) / 100)}" y="364" text-anchor="${v === 100 ? 'end' : 'middle'}">${v}% sent on</text>`).join('') + `<polyline class="path" points="${pts.filter((_, i) => i % 25 === 0 || i === n).map((z, i, a) => `${x(i === a.length - 1 ? n : i * 25).toFixed(1)},${y(z[0]).toFixed(1)}`).join(' ')}"/><line class="axis" x1="${x(k)}" x2="${x(k)}" y1="20" y2="340"/><circle class="dot f" cx="${x(k)}" cy="${y(p[0])}" r="8"/>`;
  };
  $('cal-model').onchange = cal; $('cas-fast').onchange = $('cas-slow').onchange = $('cas-share').oninput = cas; cal(); cas();
}).catch(() => { $('cal-out').textContent = 'The results could not be loaded.'; });
}
