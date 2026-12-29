{
const $ = (i) => document.getElementById(i), esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => '&#' + c.charCodeAt(0) + ';');
const pct = (x, d = 0) => (100 * x).toFixed(d) + '%', usd = (x) => '$' + (x < 0.1 ? x.toFixed(3) : x.toFixed(2)), nice = (s) => s.replace(/_/g, ' ').replace(/^./, (c) => c.toUpperCase()).replace(/\b(cot|lei|sec|cfr|xbrl|doj|fcm|bdc|sba|mp)\b/gi, (c) => c.toUpperCase()).replace(/\bfed\b/g, 'Fed');
const wilsonHigh = (w, n) => { const z = 1.96, p = w / n, d = 1 + z * z / n; return Math.min(1, (p + z * z / (2 * n) + z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / d); };
const tip = (el, text) => {   // the tooltip holds nothing that is not also in a list or table
  const show = (x, y) => { const t = $('tip'); t.innerHTML = text; t.hidden = false; t.style.left = Math.max(12, Math.min(x + 14, innerWidth - t.offsetWidth - 12)) + 'px'; t.style.top = Math.max(8, y - t.offsetHeight - 14) + 'px'; };
  el.onpointermove = (e) => show(e.clientX, e.clientY); el.onpointerleave = () => ($('tip').hidden = true);
};
fetch('data/main.json').then((r) => r.json()).then((D) => {
  const F = Object.fromEntries(D.families.map((f) => [f.id, f])), Ms = [...D.models].sort((a, b) => b.accuracy - a.accuracy), M = Object.fromEntries(Ms.map((m) => [m.slug, m])), st = D.stats;
  const V = ['reasoning pays', 'fast is enough', 'hard for both', 'no clear gap', 'reasoning hurts'].filter((v) => D.families.some((f) => f.verdict === v)), count = (v) => D.families.filter((f) => f.verdict === v).length;
  const nmax = Math.max(...D.families.map((f) => f.n)), total = st.items + st.real_errors;
  const K = [['compute', 'Arithmetic or a multi-step rule'], ['verify', 'Checking a statement against its source'], ['classify', 'Placing it in the publisher\u2019s category'], ['match', 'Telling near-identical names or terms apart'], ['read', 'Finding what the text says'], ['forecast', 'Predicting what happened later']].map(([k, t]) => { const g = D.families.filter((f) => f.demand === k), a = (z) => g.reduce((s, f) => s + f[z], 0) / g.length; return { k, t, n: g.length, fast: a('fast'), slow: a('slow') }; }), kind = (k) => K.find((z) => z.k === k);
  $('lead').textContent = `In ${count('reasoning pays')} of ${D.families.length} kinds of finance and regulatory decision, reasoning first makes a model clearly more accurate. Most of those take arithmetic, where it lifts accuracy from ${pct(kind('compute').fast)} to ${pct(kind('compute').slow)}. For sorting things into categories it adds little: ${pct(kind('classify').fast)} to ${pct(kind('classify').slow)}.`;
  $('kinds').innerHTML = K.map((z) => `<div class="kind"><span>${z.t} (${z.n})</span><div class="track"><i style="left:${200 * (z.fast - 0.5)}%;width:${200 * (z.slow - z.fast)}%"></i><span class="dot slow" style="left:${200 * (z.slow - 0.5)}%"></span><span class="dot fast" style="left:${200 * (z.fast - 0.5)}%"></span></div><span>${pct(z.fast)} to ${pct(z.slow)}</span></div>`).join('') + '<p style="margin-top:8px">The scale runs from 50% to 100% right.</p>';
  $('figures').innerHTML = [['Decisions', D.stats.items + D.stats.real_errors], ['Kinds', D.families.length], ['Areas of finance', D.stats.verticals], ['Models scored', Ms.length]].map(([k, v]) => `<div><dt>${k}</dt><dd>${v.toLocaleString('en-US')}</dd></div>`).join('');
  $('gapnote').textContent = `Two models, Claude Haiku 5.5 and GPT-6 Luna, answered the same items both ways, up to ${nmax} per family. A family high above the diagonal gains from reasoning. Choose a dot to read its items.`;
  // ---- scatter and list
  let show = V[0], picked = null;
  const cls = (f) => (f.verdict === 'reasoning pays' ? 'var(--slow)' : f.verdict === 'fast is enough' ? 'var(--fast)' : 'var(--quiet)');
  const more = () => { const e = $('fams'); e.classList.toggle('more', e.scrollTop + e.clientHeight < e.scrollHeight - 4); }; $('fams').onscroll = more;
  const scatter = () => {
    const el = $('scatter'), w = el.clientWidth, l = 44, b = 48, t = 36, r = 12, lo = 0.2, low = 0.4, h = b + t + ((w - l - r) * (1 - low)) / (1 - lo), x = (v) => l + ((v - lo) / (1 - lo)) * (w - l - r), y = (v) => h - b - ((v - low) / (1 - low)) * (h - b - t);   // the same scale both ways
    el.setAttribute('viewBox', `0 0 ${w} ${h}`); el.style.height = h + 'px'; $('fams').style.height = innerWidth > 860 ? h + 'px' : ''; more();
    const tk = [0.2, 0.4, 0.6, 0.8, 1];
    el.innerHTML = tk.map((v) => (v < low ? '' : `<line class="grid" x1="${l}" x2="${w - r}" y1="${y(v)}" y2="${y(v)}"/><text x="${l - 8}" y="${y(v) + 5}" text-anchor="end">${pct(v)}</text>`) + `<text x="${x(v)}" y="${h - b + 20}" text-anchor="${v === 1 ? 'end' : 'middle'}">${pct(v)}</text>`).join('') +
      `<line x1="${x(low)}" y1="${y(low)}" x2="${x(1)}" y2="${y(1)}" stroke="var(--ink)" stroke-dasharray="4 5"/><text x="${w - r}" y="${h - 6}" text-anchor="end">Right without reasoning</text><text x="0" y="14">Right with reasoning</text>` +
      [...D.families].sort((a, c) => (a.verdict === show) - (c.verdict === show)).map((f) => `<circle class="pt${f.id === picked ? ' on' : ''}" data-f="${f.id}" cx="${x(Math.max(lo, f.fast))}" cy="${y(Math.max(low, f.slow))}" r="${f.verdict === show ? 7.5 : 5.5}" fill="${cls(f)}" opacity="${f.verdict === show ? 1 : 0.45}"/>`).join('');
    el.querySelectorAll('.pt').forEach((c) => { const f = F[c.dataset.f]; tip(c, `<b>${esc(nice(f.id))}</b><br>${pct(f.fast)} without reasoning, ${pct(f.slow)} with`); c.onclick = () => open(f.id); });
  };
  const list = () => {
    $('verdicts').innerHTML = V.map((v) => `<button type="button" aria-pressed="${v === show}" data-v="${v}"><span class="dot ${v === 'reasoning pays' ? 'slow' : v === 'fast is enough' ? 'fast' : ''}"></span>${nice(v)} ${count(v)}</button>`).join('');
    $('verdicts').querySelectorAll('button').forEach((b) => (b.onclick = () => { show = b.dataset.v; list(); $('fams').scrollTop = 0; scatter(); }));
    $('fams').innerHTML = D.families.filter((f) => f.verdict === show).sort((a, b) => b.gap - a.gap).map((f) => `<li><button type="button" data-f="${f.id}"><span>${esc(nice(f.id))}</span><span>${pct(f.fast)} to ${pct(f.slow)}</span><small>${esc(f.decision)}</small></button></li>`).join('');
    $('fams').querySelectorAll('button').forEach((b) => (b.onclick = () => open(b.dataset.f)));
  };
  // ---- leaderboard
  const C = [['name', 'Model', 1], ['accuracy', 'Right', -1], ['cover_5', 'Code can act on, at 5% wrong', -1], ['ece', 'Calibration error', 1], ['p50_ms', 'Median response', 1], ['usd_per_1000', 'Per 1,000 decisions', 1]]; let by = 'accuracy';
  $('boardnote').innerHTML = `${st.eval_items.toLocaleString()} test items from ${D.families.length} families. The black line on each bar is the 95% interval. Jev 1.16 is shown at its introductory price, which doubles on 1 January 2027. <span class="key" style="margin-left:14px"><span class="dot fast"></span>Fast</span><span class="key"><span class="dot slow"></span>Reasons first</span>`;
  const board = () => {
    const k = C.find((c) => c[0] === by);
    $('bh').innerHTML = '<tr>' + C.map((c, i) => `<th class="${i > 1 ? 'n' : ''}" ${i === 1 ? 'colspan="2"' : ''}><button type="button" aria-pressed="${c[0] === by}" data-k="${c[0]}">${c[1]}</button></th>`).join('') + '<th></th></tr>';
    $('bb').innerHTML = [...Ms].sort((a, b) => (a[by] > b[by] ? 1 : -1) * k[2]).map((m) => `<tr><td><span class="key"><span class="dot ${m.mode}"></span>${esc(m.name)}</span></td><td class="n">${pct(m.accuracy, 1)}</td><td style="width:20%"><div class="bar"><i class="${m.mode}" style="width:${100 * m.accuracy}%"></i><b style="left:${100 * m.ci[0]}%;width:${100 * (m.ci[1] - m.ci[0])}%"></b></div></td><td class="n">${pct(m.cover_5)}</td><td class="n">${m.ece.toFixed(3)}</td><td class="n">${Math.round(m.p50_ms)} ms</td><td class="n">${usd(m.usd_per_1000)}</td><td class="n"><a href="cards/${m.slug}.html">Report card</a></td></tr>`).join('');
    $('bh').querySelectorAll('button').forEach((b) => (b.onclick = () => { by = b.dataset.k; board(); }));
  };
  // ---- threshold
  const famOpts = [...D.families].sort((a, b) => a.id.localeCompare(b.id)), mopt = (f) => Ms.filter(f).map((m) => `<option value="${m.slug}">${esc(m.name)}</option>`).join('');
  $('tf').innerHTML = famOpts.map((f) => `<option value="${f.id}">${esc(nice(f.id))}: ${esc(f.decision.replace(/^./, (c) => c.toLowerCase()))}</option>`).join(''); $('tm').innerHTML = mopt(() => true); $('cf').innerHTML = mopt((m) => m.mode === 'fast'); $('cs').innerHTML = mopt((m) => m.mode === 'slow'); $('tf').value = 'claim_vs_sec_complaint'; $('tm').value = $('cf').value = 'jev-1.16.0';
  const best = (a, e, up) => { a = [...a].sort((p, q) => q[0] - p[0]); let w = 0, r = null; a.forEach((p, i) => { w += !p[1]; if (i + 1 < a.length && a[i + 1][0] === p[0]) return; const n = i + 1; if ((up ? wilsonHigh(w, n) : w / n) <= e) r = { t: p[0], share: n / a.length, err: w / n, hi: wilsonHigh(w, n) }; }); return r; };
  const thr = () => {
    const f = F[$('tf').value], m = M[$('tm').value], e = +$('te').value, a = D.wide.model === m.name && D.wide.families[f.id] ? D.wide.families[f.id] : m.conf.map((c, i) => [c, +m.ok[i], D.of[i]]).filter((x) => x[2] === f.id), r = best(a, e), s = best(a, e, true), acc = a.reduce((x, y) => x + y[1], 0) / a.length;
    $('tout').innerHTML = `<p class="big">${r ? `Act when the probability is ${r.t.toFixed(2)} or higher. That covers ${pct(r.share)} of decisions, with ${pct(r.err, 1)} wrong.` : `No threshold keeps wrong answers within ${pct(e)}. Send this decision to a slower model or a person.`}</p><p>${f.question ? `The model is asked: ${esc(f.question)} ` : ''}It is right on ${pct(acc)} of ${a.length} items when it answers all of them. ${r ? `With this few items the true error could be as high as ${pct(r.hi, 1)}. ` : ''}${s ? `To be 95% certain of staying within ${pct(e)}, act at ${s.t.toFixed(2)} or higher, which covers ${pct(s.share)}.` : `There are too few items to be 95% certain of staying within ${pct(e)}.`} Cost: ${usd(m.usd_per_1000)} per 1,000 decisions.</p>`;
  };
  ['tf', 'tm', 'te'].forEach((i) => ($(i).onchange = thr));
  // ---- cascade
  const casc = () => {
    const f = M[$('cf').value], s = M[$('cs').value], n = f.conf.length, o = f.conf.map((c, i) => i).sort((a, b) => f.conf[a] - f.conf[b] || a - b), pts = []; let ok = 0, cost = 0; for (let i = 0; i < n; i++) { ok += +f.ok[i]; cost += f.nano[i]; }
    pts.push([ok / n, cost / n / 1e6]); o.forEach((i) => { ok += +s.ok[i] - +f.ok[i]; cost += s.nano[i]; pts.push([ok / n, cost / n / 1e6]); });
    const q = +$('cr').value, k = Math.round((n * q) / 100), p = pts[k], all = pts[n], alone = s.nano.reduce((a, b) => a + b, 0) / n / 1e6;
    $('crl').textContent = `${q}% sent on to the slow model`; $('cout').textContent = `${pct(p[0], 1)} right, at ${usd(p[1])} per 1,000.`;
    $('cnote').textContent = `${s.name} alone: ${pct(all[0], 1)} at ${usd(alone)}. ${f.name} alone: ${pct(pts[0][0], 1)} at ${usd(pts[0][1])}.` + (k && k < n ? ` This sends on every answer below ${f.conf[o[k]].toFixed(2)}.` : '');
    const el = $('casc'), w = el.clientWidth, h = 300, l = 46, b = 34, t = 14, lo = Math.floor(Math.min(...pts.map((z) => z[0])) * 20) / 20, x = (i) => l + (i / n) * (w - l - 14), y = (v) => h - b - ((v - lo) / (1 - lo)) * (h - b - t); el.setAttribute('viewBox', `0 0 ${w} ${h}`); el.style.height = h + 'px';
    const tk = []; for (let v = lo; v < 1.001; v += 0.05) tk.push(v);
    el.innerHTML = tk.map((v) => `<line class="grid" x1="${l}" x2="${w - 14}" y1="${y(v)}" y2="${y(v)}"/><text x="${l - 8}" y="${y(v) + 5}" text-anchor="end">${pct(v)}</text>`).join('') + [0, 50, 100].map((v) => `<text x="${x((v * n) / 100)}" y="${h - 10}" text-anchor="${v === 100 ? 'end' : 'middle'}">${v}%</text>`).join('') + `<polyline fill="none" stroke="var(--fast)" stroke-width="2" points="${pts.filter((_, i) => i % 20 === 0 || i === n).map((z, i, a) => `${x(Math.min(n, i === a.length - 1 ? n : i * 20)).toFixed(1)},${y(z[0]).toFixed(1)}`).join(' ')}"/><line x1="${x(k)}" x2="${x(k)}" y1="${t}" y2="${h - b}" stroke="var(--ink)" stroke-dasharray="3 4"/><circle cx="${x(k)}" cy="${y(p[0])}" r="6" fill="var(--fast)" stroke="var(--paper)" stroke-width="2"/><rect x="${l}" y="0" width="${w - l - 14}" height="${h - b}" fill="transparent"/>`;
    const hit = el.querySelector('rect'); hit.onpointermove = (e) => { const g = el.getBoundingClientRect(), i = Math.max(0, Math.min(n, Math.round(((e.clientX - g.left - l) / (w - l - 14)) * n))), z = pts[i], T = $('tip'); T.innerHTML = `<b>${pct(i / n)} sent on</b><br>${pct(z[0], 1)} right, ${usd(z[1])} per 1,000`; T.hidden = false; T.style.left = Math.max(12, Math.min(e.clientX + 14, innerWidth - T.offsetWidth - 12)) + 'px'; T.style.top = e.clientY - T.offsetHeight - 14 + 'px'; }; hit.onpointerleave = () => ($('tip').hidden = true);
  };
  $('cf').onchange = $('cs').onchange = $('cr').oninput = casc;
  // ---- calibration
  const ranked = [...Ms].sort((a, b) => a.ece - b.ece), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, slots = Math.max(...Ms.map((m) => m.calibration.length)), said = (m) => m.calibration.reduce((a, z) => a + z.n * z.conf, 0) / m.calibration.reduce((a, z) => a + z.n, 0);
  let shown = ranked[0].slug, playing = !calm, inView = false, held = false, timer = 0;
  $('ch').innerHTML = '<tr><th colspan="3">Ranked by calibration error, best first</th></tr>';
  $('cb').innerHTML = ranked.map((m, i) => `<tr data-m="${m.slug}"><td class="n">${i + 1}</td><td><button type="button"><span class="dot ${m.mode}"></span>${esc(m.name)}</button></td><td class="n">${m.ece.toFixed(3)}</td></tr>`).join('');
  $('cal').innerHTML = '<g></g>' + '<circle class="pt" r="0"/>'.repeat(slots);
  // the dots stay in place between models, so that they glide; "fresh" redraws the axes at a new size
  const cal = (fresh) => {
    const m = M[shown], el = $('cal'); $('cb').querySelectorAll('tr').forEach((r) => { const on = r.dataset.m === shown; r.classList.toggle('on', on); r.querySelector('button').setAttribute('aria-pressed', on); });
    $('pout').innerHTML = `<b>${esc(m.name)}</b><br>Says ${pct(said(m))} on average, right ${pct(m.accuracy)}. <a href="cards/${m.slug}.html">Report card</a>`;
    if (fresh) el.dataset.h = innerWidth > 860 ? document.querySelector('.ranks').offsetHeight - (el.getBoundingClientRect().top - el.parentElement.getBoundingClientRect().top) : Math.min(el.clientWidth, 420);
    const w = el.clientWidth, h = +el.dataset.h, l = 46, b = 48, t = 36, r = 16, x = (v) => l + v * (w - l - r), y = (v) => h - b - v * (h - b - t);
    if (fresh) {
      el.setAttribute('viewBox', `0 0 ${w} ${h}`); el.style.height = h + 'px';
      el.querySelector('g').innerHTML = [0, 0.25, 0.5, 0.75, 1].map((v) => `<line class="grid" x1="${l}" x2="${w - r}" y1="${y(v)}" y2="${y(v)}"/><text x="${l - 8}" y="${y(v) + 5}" text-anchor="end">${pct(v)}</text><text x="${x(v)}" y="${h - b + 20}" text-anchor="${v === 1 ? 'end' : 'middle'}">${pct(v)}</text>`).join('') + `<line x1="${x(0)}" y1="${y(0)}" x2="${x(1)}" y2="${y(1)}" stroke="var(--ink)" stroke-dasharray="4 5"/><text x="${w - r}" y="${h - 6}" text-anchor="end">Probability the model gave</text><text x="0" y="14">Share right</text>`;
    }
    const z = m.calibration, spare = slots - z.length; el.querySelectorAll('.pt').forEach((c, i) => {   // lined up from the most certain answers down
      const p = z[i - spare], at = p || z[0]; c.style.cx = x(at.conf) + 'px'; c.style.cy = y(at.acc) + 'px'; c.style.r = (p ? 4 + 12 * Math.sqrt(p.n / m.n) : 0) + 'px'; c.style.fill = `var(--${m.mode})`; if (p) tip(c, `<b>${p.n.toLocaleString()} answers</b><br>said ${pct(p.conf)}, right ${pct(p.acc)}`);
    });
  };
  const run = () => {
    clearInterval(timer); $('cplay').textContent = playing ? 'Pause' : 'Play'; $('pout').setAttribute('aria-live', playing ? 'off' : 'polite');
    if (playing && inView && !held) timer = setInterval(() => { if (document.hidden) return; shown = ranked[(ranked.findIndex((m) => m.slug === shown) + 1) % ranked.length].slug; $('tip').hidden = true; cal(); }, 2600);
  };
  $('cplay').onclick = () => { playing = !playing; held = false; run(); };
  $('cb').querySelectorAll('tr').forEach((r) => (r.onclick = () => { playing = false; shown = r.dataset.m; cal(); run(); if (innerWidth <= 860) $('pout').scrollIntoView({ behavior: calm ? 'auto' : 'smooth' }); }));
  [$('cal'), document.querySelector('.ranks')].forEach((e) => { e.onpointerenter = (v) => { if (v.pointerType === 'mouse') { held = true; run(); } }; e.onpointerleave = () => { if (held) { held = false; run(); } }; });
  new IntersectionObserver((e) => { inView = e[e.length - 1].isIntersecting; run(); }, { threshold: 0.5 }).observe($('cal'));
  // ---- items
  const cache = {}; let at = 0, view = [];
  $('ef').innerHTML = [...D.families].sort((a, b) => a.id.localeCompare(b.id)).map((f) => `<option value="${f.id}">${esc(nice(f.id))}</option>`).join('');
  $('ew').innerHTML = '<option value="all">All items</option><option value="split">Fast models wrong, slow models right</option>' + Ms.map((m) => `<option value="${m.slug}">Wrong: ${esc(m.name)}</option>`).join('');
  const load = async (keep) => {
    const f = $('ef').value; picked = f; if (!cache[f]) Object.assign(cache, await fetch(`data/items/${F[f].vertical}.json`).then((r) => r.json())); if ($('ef').value !== f) return;
    const w = $('ew').value, ok = (x, s) => x.answers[s][0] === x.label, half = (x, k) => { const g = Ms.filter((m) => m.mode === k); return g.filter((m) => ok(x, m.slug)).length / g.length; };
    view = (cache[f] || []).filter((x) => (w === 'all' ? true : w === 'split' ? half(x, 'fast') < 0.5 && half(x, 'slow') > 0.5 : !ok(x, w))); if (!keep) at = 0; item();
  };
  const item = () => {
    const x = view[at], f = F[$('ef').value]; $('prev').disabled = $('next').disabled = view.length < 2;
    if (!x) { $('item').innerHTML = '<p>No item in this family matches.</p>'; return; }
    const ev = Object.entries(x.evidence).map(([k, v]) => `${nice(k)}: ${typeof v === 'object' ? JSON.stringify(v) : v}`).join('\n');
    $('item').innerHTML = `<div><h3>Item ${at + 1} of ${view.length}</h3><pre class="item" tabindex="0">${esc(x.state)}</pre><p><b>${esc(x.question)}</b></p><ul class="opts">${Object.entries(x.options).map(([k, v]) => `<li class="${k === x.label ? 'right' : ''}"><span>${esc(v)}</span><span>${k === x.label ? 'Right answer' : ''}</span></li>`).join('')}</ul></div><div><h3>What the models said</h3><table class="ans"><tbody>${Ms.map((m) => { const a = x.answers[m.slug], r = a[0] === x.label; return `<tr><td><span class="key"><span class="dot ${m.mode}"></span>${esc(m.name)}</span></td><td class="${r ? '' : 'no'}">${r ? 'Right' : 'Wrong'}</td><td class="n">${pct(a[1])}</td></tr>`; }).join('')}</tbody></table><h3 style="margin-top:22px">How we know</h3><p>${esc(f.label_source)}</p>${ev ? `<pre class="item" style="max-height:200px">${esc(ev)}</pre>` : ''}${/^https:/.test(x.url) ? `<p><a href="${esc(x.url)}" rel="noopener">Open the public record</a></p>` : ''}${f.noncommercial ? '<p><b>Non-commercial use only.</b> Source: Public Plans Data, © 2026 Trustees of Boston College, Center for Retirement Research; MissionSquare Research Institute, National Association of State Retirement Administrators, and the Government Finance Officers Association.</p>' : ''}</div>`;
  };
  const open = (f) => { $('ef').value = f; $('ew').value = 'all'; load(); scatter(); $('items').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); };
  $('ef').onchange = () => { load(); scatter(); }; $('ew').onchange = () => load(); $('next').onclick = () => { at = (at + 1) % view.length; item(); }; $('prev').onclick = () => { at = (at - 1 + view.length) % view.length; item(); };
  // ---- labels
  const O = { publisher_field: 'A field the publisher filled in: an XBRL tag, a statutory code, a form field.', injected_error: 'Code changed one recorded value in a published text, or left it as it was.', arithmetic: 'Code worked it out from the content shown, under the rule in the question.', later_record: 'A later record settled it: a bank closing, a loan written off, a changed figure in a later filing.' }, om = Math.max(...Object.values(st.origins));
  $('orig').innerHTML = Object.entries(O).map(([k, t]) => `<tr><td>${t}</td><td class="n">${st.origins[k].toLocaleString()}</td><td style="width:28%"><div class="bar"><i class="fast" style="width:${(100 * st.origins[k]) / om}%"></i></div></td></tr>`).join('');
  $('real').textContent = `${total.toLocaleString()} items from ${st.source_documents.toLocaleString()} documents and entities, across ${st.verticals} areas of finance and regulation. ${st.real_errors.toLocaleString()} of them test published records that do not add up or misstate a rule, with correct records as controls. Those were checked by code, and in part by AI reviewers. No panel of experts has read them.`;
  $('sources').innerHTML = D.sources.map(([id, who, terms, url]) => `<li>${esc(who)} (${esc(id.replace(/-/g, ' '))}): <a href="${esc(url)}" rel="noopener">${esc(terms)}</a></li>`).join('');
  const draw = () => { scatter(); casc(); cal(true); }; list(); board(); thr(); draw(); $('ef').value = 'amendment_applied'; $('ew').value = 'split'; load().then(() => { if (!view.length) { $('ew').value = 'all'; load(); } picked = null; scatter(); if (location.hash.length > 1) $(location.hash.slice(1))?.scrollIntoView(); });
  let lastW = innerWidth; addEventListener('resize', () => { if (innerWidth !== lastW) { lastW = innerWidth; draw(); } });
}).catch((e) => { $('lead').textContent = 'The results could not be loaded.'; console.error(e); });
}
