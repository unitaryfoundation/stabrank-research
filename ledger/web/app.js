'use strict';
// Single-page reader for the ledger. Data: data/index.json (every card, light) and
// data/cards/<id>.json (one card's text), both written by ledger/build_site.py.

const OPEN_KINDS = new Set(['conjecture', 'question']);
const BAD = new Set(['refuted', 'deprecated', 'tainted', 'cycle']);
const EFFS = ['refereed', 'proved', 'claimed', 'stated', 'open', 'tainted', 'refuted', 'deprecated'];
const EFF_HELP = {
  refereed: 'proved and confirmed by an independent referee, all the way down its chain',
  proved: 'a proof is attached, but the chain is not refereed all the way down',
  claimed: 'someone is working on it',
  stated: 'no proof attached, or it rests on a statement that has none',
  open: 'an open conjecture or question',
  tainted: 'rests on a refuted or withdrawn statement',
  refuted: 'shown false; kept so that nobody proves it again',
  deprecated: 'withdrawn and replaced by another card',
};
let DB;
const cardCache = new Map();

const card = id => DB.byId.get(id);
const known = id => DB.byId.has(id);
const isOpen = c => OPEN_KINDS.has(c.kind) && (c.status === 'stated' || c.status === 'claimed');
const needsReferee = c => c.kind !== 'definition' && c.status === 'proved' && c.eff === 'proved'
  && c.priority !== 'archived';
const needsProof = c => !OPEN_KINDS.has(c.kind) && c.kind !== 'definition' && c.status === 'stated'
  && c.priority !== 'archived';
const frag = html => { const t = document.createElement('template'); t.innerHTML = html; return t.content; };
const plural = (n, word) => `${n} ${word}${n === 1 ? '' : 's'}`;

const badge = eff => `<span class="badge st-${eff}" title="${esc(EFF_HELP[eff] || '')}">${eff}</span>`;
const chip = id => known(id)
  ? `<a class="chip st-${card(id).eff}" href="#/card/${id}" title="${esc(card(id).title)}">${id}</a>`
  : `<span class="chip st-stated">${esc(id)}</span>`;
const pri = c => c.priority !== 'normal' ? `<span class="pri">${c.priority}</span>` : '';
const item = id => `<li>${chip(id)} <span class="lt">${esc(card(id)?.title)}</span></li>`;
const list = ids => ids.length ? `<ul class="plain">${ids.map(item).join('')}</ul>` : '<p class="muted">none</p>';
const pointer = p => {
  if (/^https?:/.test(p)) return `<a href="${esc(p)}" rel="noopener">${esc(p)}</a>`;
  if (/^(literature|memory|user):/.test(p)) return esc(p);
  return `<a href="${DB.repo}/blob/${DB.branch}/${esc(p.split('#')[0])}"><code>${esc(p)}</code></a>`;
};

async function loadCard(id) {
  if (!cardCache.has(id)) cardCache.set(id, fetch(`data/cards/${id}.json`).then(r => r.json()));
  return cardCache.get(id);
}

async function boot() {
  DB = await (await fetch('data/index.json')).json();
  DB.byId = new Map(); DB.usedBy = new Map(); DB.asHyp = new Map(); DB.asConcl = new Map();
  const push = (m, k, v) => { if (!m.has(k)) m.set(k, []); m.get(k).push(v); };
  for (const c of DB.cards) {
    for (const k of ['uses', 'assumes', 'concludes', 'related', 'tags']) c[k] = c[k] || [];
    c.priority = c.priority || 'normal';
    DB.byId.set(c.id, c);
  }
  for (const c of DB.cards) {
    c.uses.forEach(d => push(DB.usedBy, d, c.id));
    c.assumes.forEach(d => push(DB.asHyp, d, c.id));
    c.concludes.forEach(d => push(DB.asConcl, d, c.id));
  }
  DB.row = new Map(DB.frontier.map(r => [r.id, r]));
  document.getElementById('foot').innerHTML =
    `Generated ${esc(DB.generated)} from ${DB.cards.length} cards by <code>ledger/build_site.py</code>. `
    + `Cards outrank every PDF and draft. <a href="${DB.repo}">Source</a>`;
  window.addEventListener('hashchange', route);
  route();
}

async function route() {
  const [path, qs] = (location.hash.slice(1) || '/').split('?');
  const parts = path.split('/').filter(Boolean);
  const main = document.getElementById('main');
  document.querySelectorAll('.top nav a').forEach(a =>
    a.classList.toggle('on', a.dataset.nav === (parts[0] === 'card' ? 'cards' : parts[0] || 'home')));
  main.innerHTML = '';
  window.scrollTo(0, 0);
  const pages = { card: () => pageCard(main, parts[1]), cards: () => pageCards(main, qs),
    referee: () => pageReferee(main), graveyard: () => pageGraveyard(main), about: () => pageAbout(main) };
  try {
    await (pages[parts[0]] || (() => pageHome(main)))();
  } catch (e) {
    main.innerHTML = `<p class="err">Could not show this page: ${esc(e.message)}</p>`;
    console.error(e);
  }
}

// ---------------------------------------------------------------- frontier

const LEGEND = `<div class="legend">
  <span><span class="badge st-open">open</span> conjecture or question</span>
  <span><span class="badge st-refereed">refereed</span></span>
  <span><span class="badge st-proved">proved</span> awaiting a referee</span>
  <span><span class="badge st-stated">stated</span> no proof yet</span>
  <span><span class="badge st-refuted">refuted</span></span>
  <span><svg width="34" height="10"><path class="edge red" d="M0,5L32,5"/></svg> implication</span>
  <span><svg width="34" height="10"><path class="edge" d="M0,5L32,5"/></svg> proof uses</span>
</div>`;

function graphNode(id, small, focus) {
  const c = card(id);
  const html = small
    ? `<b>${id}</b><span class="sub">implication, ${c.eff}</span>`
    : `<b>${id}</b>${pri(c)}<span class="t">${esc(c.title)}</span>`;
  return { id, w: 178, h: small ? 44 : 78, cls: `st-${c.eff}${focus ? ' focus' : ''}`,
    href: `#/card/${id}`, tip: c.title, html, pin: c.priority === 'goal' ? 'right' : undefined };
}

// Live open cards and the reduction cards between them.
function frontierGraph() {
  const live = new Set(DB.frontier.map(r => r.id));
  const nodes = new Map(), edges = [];
  for (const r of DB.cards) {
    if (!r.assumes.length || BAD.has(r.eff)) continue;
    if (!r.assumes.some(a => live.has(a)) || !r.concludes.some(c => live.has(c))) continue;
    nodes.set(r.id, graphNode(r.id, true));
    for (const a of r.assumes.filter(known)) {
      if (!nodes.has(a)) nodes.set(a, graphNode(a));
      edges.push({ from: a, to: r.id, kind: 'red' });
    }
    for (const c of r.concludes.filter(x => live.has(x))) {
      if (!nodes.has(c)) nodes.set(c, graphNode(c));
      edges.push({ from: r.id, to: c, kind: 'red' });
    }
  }
  return { nodes: [...nodes.values()], edges, lone: [...live].filter(id => !nodes.has(id)) };
}

function routesText(r) {
  if (r.final) return 'final goal';
  const g = r.chains.goal, m = r.chains.milestone;
  const all = [...(g ? g.chains : []), ...(m ? m.chains : [])];
  if (!all.length) return '<span class="muted">none known</span>';
  const good = all.filter(c => c.settled).length;
  return good ? `${plural(good, 'route')}, every implication proved`
    : `${plural(all.length, 'route')}, through an unproved implication`;
}

async function pageHome(main) {
  const rows = DB.frontier, goals = rows.filter(r => r.final);
  const n = k => DB.counts[k] || 0;
  const parked = DB.cards.filter(c => isOpen(c) && c.priority === 'parked').length;
  main.append(frag(`
    <section class="lead">
      <h1>The frontier</h1>
      <p>Every claim in this project is one card with an immutable statement. A card's status is
      computed from the chain of cards its proof uses, so nothing counts as settled while something
      beneath it is open. This page shows what is open now and how the open statements imply each other.</p>
    </section>
    <h2>Goals</h2>
    <div class="goals" id="goals"></div>
    <div class="tiles">
      <a class="tile" href="#/cards"><b>${DB.cards.length}</b><span>cards</span></a>
      <a class="tile" href="#/cards?eff=refereed"><b>${n('refereed')}</b><span>refereed</span></a>
      <a class="tile" href="#/referee"><b>${DB.cards.filter(needsReferee).length}</b><span>proved, awaiting a referee</span></a>
      <a class="tile" href="#/cards?eff=open"><b>${rows.length}</b><span>open on the frontier (${parked} more parked)</span></a>
      <a class="tile" href="#/graveyard"><b>${n('refuted') + n('deprecated')}</b><span>refuted or withdrawn</span></a>
    </div>
    <h2>How the open statements imply each other</h2>
    <p class="muted small">A dashed box is an open statement. A small box is an implication between open
    statements, itself a card with a status: its hypotheses point into it, and it points at what follows.
    Everything flows to the right, toward the goals. Click a box to read the card.</p>
    <div id="map"></div>${LEGEND}
    <div id="lone"></div>
    <h2>Open cards</h2>
    <div class="table-scroll"><table>
      <tr><th>Card</th><th>Routes to a goal</th><th class="num">Would settle</th><th class="num">Attempts</th></tr>
      ${rows.map(r => { const c = card(r.id); return `<tr>
        <td>${chip(r.id)}${pri(c)}<br><span class="lt">${esc(c.title)}</span></td>
        <td>${routesText(r)}</td><td class="num">${r.settles.length || ''}</td>
        <td class="num">${c.attempts || ''}</td></tr>`; }).join('')}
    </table></div>
    <h2>Ways to contribute</h2>
    <div class="ways">
      <div class="box"><h3>Prove or refute an open card</h3><p class="small">Pick one from the map. Its page
      lists what it rests on, what it would settle, and what was already tried.</p></div>
      <div class="box"><h3>Referee a proof</h3><p class="small">${DB.cards.filter(needsReferee).length} cards have a
      proof and no independent check. <a href="#/referee">See the queue.</a></p></div>
      <div class="box"><h3>Supply a missing proof</h3><p class="small">${DB.cards.filter(needsProof).length} lemmas
      and theorems are stated without a proof. <a href="#/referee">They are listed under the queue.</a></p></div>
    </div>
    <p class="small muted">The protocol is on the <a href="#/about">How it works</a> page.</p>`));

  const g = frontierGraph();
  drawGraph(main.querySelector('#map'), g.nodes, g.edges, { showEnd: true });
  if (g.lone.length) {
    main.querySelector('#lone').innerHTML = `<h3>Open, with no known implication to or from another open card</h3>
      ${list(g.lone)}`;
  }
  const box = main.querySelector('#goals');
  for (const r of goals) {
    const c = card(r.id), full = await loadCard(r.id);
    const st = full.sections.find(s => s.name === 'Statement');
    const el = document.createElement('div');
    el.className = 'box goal';
    el.innerHTML = `<div>${chip(r.id)} <b>${esc(c.title)}</b></div>
      <div class="md small">${renderMd(st ? st.text : '')}</div>
      <p class="small muted">${plural(r.implied_by.length, 'open card')} would settle it.</p>`;
    typeset(el, known);
    box.append(el);
  }
}

// ---------------------------------------------------------------- one card

// Cards within `depth` steps of id along uses and reduction edges, capped per card.
function neighbourhood(id, depth) {
  const PER = 10, MAX = 60;
  const sel = new Set([id]);
  let ring = [id], cut = false;
  const rank = x => (isOpen(card(x)) ? 0 : 1);
  for (let d = 0; d < depth; d++) {
    const next = [];
    for (const v of ring) {
      const c = card(v);
      const groups = [
        [...c.assumes, ...c.concludes, ...(DB.asHyp.get(v) || []), ...(DB.asConcl.get(v) || [])],
        c.uses,
        (DB.usedBy.get(v) || []).slice().sort((a, b) => rank(a) - rank(b) || (a < b ? 1 : -1)),
      ];
      groups.forEach((group, gi) => {
        let taken = 0;
        for (const u of group) {
          if (!known(u) || sel.has(u)) continue;
          if (sel.size >= MAX || (gi > 0 && taken >= PER)) { cut = true; continue; }
          sel.add(u); next.push(u); taken++;
        }
      });
    }
    ring = next;
  }
  const edges = [];
  for (const v of sel) {
    const c = card(v);
    c.uses.forEach(u => sel.has(u) && edges.push({ from: u, to: v, kind: 'uses' }));
    c.assumes.forEach(a => sel.has(a) && edges.push({ from: a, to: v, kind: 'red' }));
    c.concludes.forEach(x => sel.has(x) && edges.push({ from: v, to: x, kind: 'red' }));
  }
  return { nodes: [...sel].map(v => graphNode(v, false, v === id)), edges, cut };
}

function chainHtml(id, chain) {
  let s = chip(id);
  for (const [rid, concl] of chain.steps) {
    s += `<span class="arrow">→</span>${chip(rid)}<span class="arrow">→</span>${chip(concl)}`;
  }
  return `<div class="chain">${s} <span class="small muted">${chain.settled
    ? 'every implication proved' : 'an implication is unproved'}</span></div>`;
}

async function pageCard(main, id) {
  const c = card(id);
  if (!c) { main.innerHTML = `<p class="err">There is no card ${esc(id)}.</p>`; return; }
  const full = await loadCard(id);
  const row = DB.row.get(id);
  const usedBy = DB.usedBy.get(id) || [];
  const sec = name => full.sections.find(s => s.name === name);
  const theoremKind = !OPEN_KINDS.has(c.kind) && c.kind !== 'definition';

  let note = '';
  if (c.eff === 'tainted') {
    note = `Declared ${c.status}, but tainted: its chain passes through ${chip(c.weak)}, which is ${card(c.weak)?.eff}.`;
  } else if (theoremKind && c.weak && c.eff !== c.status) {
    note = `Declared ${c.status}. It counts as ${c.eff} because its chain rests on ${chip(c.weak)}, which is ${card(c.weak)?.eff}.`;
  } else if (c.status === 'deprecated' && c.superseded_by) {
    note = `Withdrawn. Replaced by ${chip(c.superseded_by)}.`;
  }

  let routes = '';
  if (c.assumes.length) {
    routes += `<h2>The implication</h2><div class="chain">If ${c.assumes.map(chip).join(' and ')}
      <span class="arrow">then</span> ${c.concludes.map(chip).join(' and ')}</div>`;
  }
  if (row) {
    const groups = [['goal', 'Routes to a goal'], ['milestone', 'Routes to a milestone']];
    for (const [key, title] of groups) {
      const g = row.chains[key];
      if (g) routes += `<h2>${title}</h2>${g.chains.map(ch => chainHtml(id, ch)).join('')}`;
    }
    if (row.settles.length) routes += `<h3>Proving it would settle</h3><p>${row.settles.map(([d]) => chip(d)).join(' ')}</p>`;
    if (row.implied_by.length) routes += `<h3>It would follow from</h3><p>${row.implied_by.map(chip).join(' ')}</p>`;
  }

  const meta = [
    ['Kind', esc(c.kind)], ['Declared status', esc(c.status)],
    ['Priority', c.priority !== 'normal' ? esc(c.priority) : ''], ['Date', esc(c.date)],
    ['Round', c.round ? `<code>${esc(c.round)}</code>` : ''],
    ['Tags', c.tags.map(t => `<a class="tag" href="#/cards?q=${encodeURIComponent(t)}">${esc(t)}</a>`).join(' ')],
    ['Proof', full.proofs.map(pointer).join('<br>')],
    ['Referee reports', full.referees.map(pointer).join('<br>')],
    ['Lean', full.lean.map(e => `${e.verdict}: ${e.names.map(x => `<code>${esc(x)}</code>`).join(', ')}${
      e.note ? ` (${esc(e.note)})` : ''}`).join('<br>')],
    ['Source', `<a href="${DB.repo}/blob/${DB.branch}/${esc(full.file)}"><code>${esc(full.file)}</code></a>`],
  ].filter(([, v]) => v).map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('');

  main.append(frag(`
    <p class="small muted"><a href="#/cards">All cards</a> / ${id}</p>
    <h1>${esc(c.title)}</h1>
    <div class="cardhead">${chip(id)} ${badge(c.eff)} <span class="tag">${esc(c.kind)}</span>${pri(c)}</div>
    ${note ? `<div class="note">${note}</div>` : ''}
    <div class="box statement md" id="statement">${renderMd(sec('Statement')?.text)}</div>
    ${routes}
    <h2>Neighbourhood</h2>
    <div class="filters"><select id="depth" aria-label="Depth">
      <option value="1">cards one step away</option><option value="2">up to two steps away</option>
    </select></div>
    <div id="hood"></div>${LEGEND}
    <div class="cols">
      <div id="text"></div>
      <aside>
        <dl class="meta">${meta}</dl>
        <h3>Uses (${c.uses.length})</h3>${list(c.uses)}
        <h3>Used by (${usedBy.length})</h3>
        ${usedBy.length > 12 ? `<details><summary>show all ${usedBy.length}</summary>${list(usedBy)}</details>` : list(usedBy)}
        ${c.related.length ? `<h3>Related</h3>${list(c.related)}` : ''}
      </aside>
    </div>`));

  const text = main.querySelector('#text');
  for (const s of full.sections) {
    if (s.name === 'Statement') continue;
    const el = document.createElement('section');
    el.innerHTML = `<h2>${esc(s.name)}</h2><div class="md">${renderMd(s.text)}</div>`;
    text.append(el);
  }
  typeset(main.querySelector('#statement'), known);
  typeset(text, known);

  const hood = main.querySelector('#hood'), depth = main.querySelector('#depth');
  const draw = () => {
    hood.innerHTML = '';
    const g = neighbourhood(id, +depth.value);
    drawGraph(hood, g.nodes, g.edges);
    if (g.cut) hood.append(frag('<p class="small muted">Not every neighbour is drawn. The lists on this page are complete.</p>'));
    const wrap = hood.querySelector('.graph-scroll'), focus = hood.querySelector('.gnode.focus');
    if (wrap && focus) wrap.scrollLeft = focus.offsetLeft + focus.offsetWidth / 2 - wrap.clientWidth / 2;
  };
  depth.addEventListener('change', draw);
  draw();
  window.scrollTo(0, 0);
}

// ---------------------------------------------------------------- lists

function cardTable(ids, extra) {
  const CAP = 300;
  const head = `<tr><th>Card</th><th>Status</th><th>Kind</th>${extra ? `<th>${extra.title}</th>` : ''}<th>Date</th></tr>`;
  const body = ids.slice(0, CAP).map(id => { const c = card(id); return `<tr>
    <td>${chip(id)}${pri(c)}<br><span class="lt">${esc(c.title)}</span></td>
    <td>${badge(c.eff)}</td><td>${esc(c.kind)}</td>${extra ? `<td>${extra.cell(c)}</td>` : ''}
    <td class="small muted nowrap">${esc(c.date)}</td></tr>`; }).join('');
  const more = ids.length > CAP ? `<p class="small muted">Showing the first ${CAP} of ${ids.length}.</p>` : '';
  return ids.length ? `<div class="table-scroll"><table>${head}${body}</table></div>${more}` : '<p class="muted">none</p>';
}

function pageCards(main, qs) {
  const p = new URLSearchParams(qs || '');
  const state = { q: p.get('q') || '', eff: p.get('eff') || '', kind: p.get('kind') || '', pri: p.get('pri') || '' };
  const options = (values, cur) => values.map(v => `<option${v === cur ? ' selected' : ''}>${v}</option>`).join('');
  main.append(frag(`
    <h1>All cards</h1>
    <div class="filters">
      <input id="q" type="search" placeholder="Search ids, titles, tags, rounds" value="${esc(state.q)}">
      <select id="eff" aria-label="Status"><option value="">any status</option>${options(EFFS, state.eff)}</select>
      <select id="kind" aria-label="Kind"><option value="">any kind</option>${options(
        ['definition', 'lemma', 'proposition', 'theorem', 'computation', 'conjecture', 'question'], state.kind)}</select>
      <select id="pri" aria-label="Priority"><option value="">any priority</option>${options(
        ['goal', 'milestone', 'high', 'normal', 'parked', 'archived'], state.pri)}</select>
    </div>
    <p class="small muted" id="count"></p><div id="rows"></div>`));
  const hay = new Map(DB.cards.map(c => [c.id, `${c.id} ${c.title} ${c.tags.join(' ')} ${c.round || ''}`.toLowerCase()]));
  const draw = () => {
    const terms = state.q.toLowerCase().split(/\s+/).filter(Boolean);
    const ids = DB.cards.filter(c => (!state.eff || c.eff === state.eff) && (!state.kind || c.kind === state.kind)
      && (!state.pri || c.priority === state.pri) && terms.every(t => hay.get(c.id).includes(t)))
      .sort((a, b) => (b.date || '').localeCompare(a.date || '') || b.id.localeCompare(a.id, 'en', { numeric: true }))
      .map(c => c.id);
    main.querySelector('#count').textContent = `${plural(ids.length, 'card')}, newest first.`;
    main.querySelector('#rows').innerHTML = cardTable(ids);
    const q = new URLSearchParams(Object.entries(state).filter(([, v]) => v)).toString();
    history.replaceState(null, '', `#/cards${q ? '?' + q : ''}`);
  };
  for (const key of Object.keys(state)) {
    main.querySelector('#' + key).addEventListener('input', e => { state[key] = e.target.value; draw(); });
  }
  draw();
}

function pageReferee(main) {
  const uses = id => (DB.usedBy.get(id) || []).length;
  const byUse = (a, b) => uses(b.id) - uses(a.id);
  const queue = DB.cards.filter(needsReferee).sort(byUse).map(c => c.id);
  const sorry = DB.cards.filter(needsProof).sort(byUse).map(c => c.id);
  const extra = { title: 'Used by', cell: c => uses(c.id) || '' };
  main.append(frag(`
    <h1>Referee queue</h1>
    <p class="lead">These cards have a proof attached and no independent check. A referee reads the statement
    and the proof and writes a report; a report that says Correct moves the card to refereed. The author of
    a proof cannot referee it. Cards that many others use come first.</p>
    <h2>Proved, awaiting a referee (${queue.length})</h2>${cardTable(queue, extra)}
    <h2>Stated without a proof (${sorry.length})</h2>
    <p class="muted small">Lemmas and theorems recorded with no proof attached.</p>${cardTable(sorry, extra)}`));
}

function pageGraveyard(main) {
  const ids = f => DB.cards.filter(f).map(c => c.id).reverse();
  const refuted = ids(c => c.status === 'refuted');
  const withdrawn = ids(c => c.status === 'deprecated');
  const barriers = ids(c => !BAD.has(c.eff) && c.tags.some(t => t.toLowerCase() === 'barrier'));
  const next = { title: 'Replaced by', cell: c => c.superseded_by ? chip(c.superseded_by) : '' };
  main.append(frag(`
    <h1>Graveyard</h1>
    <p class="lead">Nothing is deleted from the ledger. A statement shown false stays, with its counterexample,
    so that nobody proves it again. Read this before starting on a route.</p>
    <h2>Refuted (${refuted.length})</h2>${cardTable(refuted)}
    <h2>Withdrawn and replaced (${withdrawn.length})</h2>${cardTable(withdrawn, next)}
    <h2>Barriers (${barriers.length})</h2>
    <p class="muted small">Cards tagged <code>barrier</code>: results saying that a method cannot reach a target.</p>
    ${cardTable(barriers)}`));
}

function pageAbout(main) {
  main.append(frag(`
    <h1>How it works</h1>
    <div class="lead">
    <p>The ledger is a set of cards, one per mathematical statement, in <code>ledger/cards/</code>. A card has
    a statement, which is never edited once recorded, a description, pointers to its proof and referee
    reports, and the list of cards its proof uses.</p>
    <h2>Status</h2>
    <ul class="plain">${EFFS.map(e => `<li>${badge(e)} ${EFF_HELP[e]}</li>`).join('')}</ul>
    <p>The status shown on this site is the effective one: the weakest link of the chain of cards a proof
    uses. A proved theorem that rests on an open conjecture shows as stated, with the card it rests on named.</p>
    <h2>Implications between open statements</h2>
    <p>"Conjecture A implies conjecture B" is itself a card, with its own proof and status. The map on the
    front page is built from these cards.</p>
    <h2>Contributing</h2>
    <ul>
      <li>Search before stating: an existing card is cited, not restated.</li>
      <li>A new result is a new card file whose proof pointer names a file in the repository.</li>
      <li>A statement is fixed by withdrawing its card and writing a new one, never by editing it.</li>
      <li>Only a referee report by someone other than the prover moves a card to refereed.</li>
      <li>An attempt that did not settle a card is recorded on it in one line, so the next person does not repeat it.</li>
      <li>Run <code>uv run python ledger/build.py</code> and fix every error before opening a pull request.</li>
    </ul>
    <p>The full protocol is in <a href="${DB.repo}/blob/${DB.branch}/ledger/README.md"><code>ledger/README.md</code></a>.</p>
    </div>`));
}

boot().catch(e => {
  document.getElementById('main').innerHTML =
    `<p class="err">Could not load the ledger data (${esc(e.message)}). Run <code>uv run python ledger/build_site.py</code> and serve the folder over HTTP.</p>`;
});
