'use strict';
// Layered left-to-right drawing of a small DAG (tens of nodes), no dependencies.
// Arrows run from a card to what rests on it, so goals end up on the right.
//   nodes: [{id, w, h, pin?: 'right', cls, href, html, tip}]
//   edges: [{from, to, kind}]      kind 'red' (reduction) or 'uses'

const range = (a, b, step = 1) => {
  const out = [];
  for (let i = a; step > 0 ? i < b : i > b; i += step) out.push(i);
  return out;
};

function layoutDAG(nodes, edges, opt = {}) {
  const gapX = opt.gapX ?? 46, gapY = opt.gapY ?? 14, pad = 10;
  const byId = new Map(nodes.map(n => [n.id, n]));
  const seen = new Set();
  edges = edges
    .filter(e => byId.has(e.from) && byId.has(e.to) && e.from !== e.to)
    .sort((a, b) => (a.kind === 'red' ? 0 : 1) - (b.kind === 'red' ? 0 : 1))
    .filter(e => { const k = e.from + '>' + e.to; return seen.has(k) ? false : seen.add(k); });

  // drop back edges, record a postorder
  const out = new Map(nodes.map(n => [n.id, []]));
  edges.forEach(e => out.get(e.from).push(e));
  const state = new Map(), dag = [], post = [];
  const dfs = v => {
    state.set(v, 1);
    for (const e of out.get(v)) {
      if (state.get(e.to) === 1) continue;
      dag.push(e);
      if (!state.get(e.to)) dfs(e.to);
    }
    state.set(v, 2);
    post.push(v);
  };
  nodes.forEach(n => { if (!state.get(n.id)) dfs(n.id); });
  const topo = post.slice().reverse();

  // layers: longest path from the sources, pinned sinks to the last layer, then pull
  // every card as close to what rests on it as possible
  const inn = new Map(nodes.map(n => [n.id, []])), succ = new Map(nodes.map(n => [n.id, []]));
  dag.forEach(e => { inn.get(e.to).push(e.from); succ.get(e.from).push(e.to); });
  const layer = new Map();
  for (const v of topo) layer.set(v, Math.max(-1, ...inn.get(v).map(u => layer.get(u))) + 1);
  const last = Math.max(0, ...layer.values());
  for (const v of post) {
    const s = succ.get(v);
    if (s.length) layer.set(v, Math.min(...s.map(u => layer.get(u))) - 1);
    else if (byId.get(v).pin === 'right') layer.set(v, last);
  }
  const first = Math.min(...layer.values());
  layer.forEach((l, v) => layer.set(v, l - first));
  const nL = Math.max(...layer.values()) + 1;

  // dummy nodes on edges that skip layers
  const items = new Map(nodes.map(n => [n.id, { id: n.id, layer: layer.get(n.id), h: n.h }]));
  const routes = [], up = new Map(), down = new Map();
  let nd = 0;
  for (const e of dag) {
    const chain = [e.from];
    for (let l = layer.get(e.from) + 1; l < layer.get(e.to); l++) {
      const id = '\u0000' + nd++;
      items.set(id, { id, layer: l, h: 4, dummy: true });
      chain.push(id);
    }
    chain.push(e.to);
    routes.push({ edge: e, chain });
  }
  items.forEach((_, id) => { up.set(id, []); down.set(id, []); });
  for (const r of routes) {
    for (let i = 0; i + 1 < r.chain.length; i++) {
      down.get(r.chain[i]).push(r.chain[i + 1]);
      up.get(r.chain[i + 1]).push(r.chain[i]);
    }
  }

  // order inside layers: barycentre sweeps
  const layers = Array.from({ length: nL }, () => []);
  topo.forEach(v => layers[layer.get(v)].push(v));
  items.forEach(it => { if (it.dummy) layers[it.layer].push(it.id); });
  const pos = new Map();
  layers.forEach(l => l.forEach((id, i) => pos.set(id, i)));
  const mean = (ids, f, fallback) => ids.length ? ids.reduce((s, x) => s + f(x), 0) / ids.length : fallback;
  for (let it = 0; it < 12; it++) {
    const fwd = it % 2 === 0, nb = fwd ? up : down;
    for (const li of (fwd ? range(1, nL) : range(nL - 2, -1, -1))) {
      layers[li] = layers[li]
        .map(id => [mean(nb.get(id), x => pos.get(x), pos.get(id)), pos.get(id), id])
        .sort((a, b) => a[0] - b[0] || a[1] - b[1])
        .map(k => k[2]);
      layers[li].forEach((id, i) => pos.set(id, i));
    }
  }

  // coordinates: stack each layer, then relax toward the neighbours keeping the order
  const colW = Math.max(...nodes.map(n => n.w));
  const X = l => pad + l * (colW + gapX);
  const y = new Map();
  const H = id => items.get(id).h;
  layers.forEach(l => {                    // each layer stacked tightly, centred on 0
    const total = l.reduce((s, id) => s + H(id) + gapY, -gapY);
    let top = -total / 2;
    l.forEach(id => { y.set(id, top + H(id) / 2); top += H(id) + gapY; });
  });
  const sep = (a, b) => H(a) / 2 + gapY + H(b) / 2;
  for (let it = 0; it < 40; it++) {
    for (const li of (it % 2 ? range(nL - 1, -1, -1) : range(0, nL))) {
      const l = layers[li];
      // pull every card toward the mean of everything it is joined to, then restore the
      // order and spacing from above and from below and take the middle of the two
      const want = l.map(id => mean([...up.get(id), ...down.get(id)], v => y.get(v), y.get(id)));
      const f = [], b = [];
      l.forEach((id, i) => f.push(i ? Math.max(want[i], f[i - 1] + sep(l[i - 1], id)) : want[i]));
      for (let i = l.length - 1; i >= 0; i--) {
        b[i] = i < l.length - 1 ? Math.min(want[i], b[i + 1] - sep(l[i], l[i + 1])) : want[i];
      }
      l.forEach((id, i) => y.set(id, (f[i] + b[i]) / 2));
    }
  }
  let minTop = Infinity, maxBot = -Infinity;
  items.forEach((it, id) => {
    minTop = Math.min(minTop, y.get(id) - it.h / 2);
    maxBot = Math.max(maxBot, y.get(id) + it.h / 2);
  });
  const dy = pad - minTop;

  const placed = nodes.map(n => ({ ...n, x: X(layer.get(n.id)), y: y.get(n.id) - n.h / 2 + dy }));
  const paths = routes.map(r => {
    const pts = [];
    r.chain.forEach((id, i) => {
      const it = items.get(id), cy = y.get(id) + dy, x0 = X(it.layer);
      if (it.dummy) pts.push([x0, cy], [x0 + colW, cy]);
      else if (i === 0) pts.push([x0 + byId.get(id).w, cy]);
      else pts.push([x0 - 2, cy]);
    });
    let d = `M${pts[0][0]},${pts[0][1]}`;
    for (let i = 1; i < pts.length; i++) {
      const [x1, y1] = pts[i - 1], [x2, y2] = pts[i];
      if (y1 === y2) d += `L${x2},${y2}`;
      else { const m = (x1 + x2) / 2; d += `C${m},${y1} ${m},${y2} ${x2},${y2}`; }
    }
    return { kind: r.edge.kind, d };
  });
  return { nodes: placed, edges: paths, width: X(nL - 1) + colW + pad, height: maxBot + dy + pad };
}

function drawGraph(host, nodes, edges, opt) {
  if (!nodes.length) return;
  const g = layoutDAG(nodes, edges, opt);
  const marker = kind => `<marker id="arr-${kind}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6"
    markerHeight="6" orient="auto"><path class="arrowhead ${kind}" d="M0,0L10,5L0,10z"/></marker>`;
  const wrap = document.createElement('div');
  wrap.className = 'graph-scroll';
  wrap.innerHTML = `<div class="graph" style="width:${g.width}px;height:${g.height}px">
    <svg width="${g.width}" height="${g.height}" aria-hidden="true">
      <defs>${marker('uses')}${marker('red')}</defs>
      ${g.edges.map(e => `<path class="edge ${e.kind}" d="${e.d}" marker-end="url(#arr-${e.kind})"/>`).join('')}
    </svg>
    ${g.nodes.map(n => `<a class="gnode ${n.cls}" href="${n.href}" title="${esc(n.tip)}"
      style="left:${n.x}px;top:${n.y}px;width:${n.w}px;height:${n.h}px">${n.html}</a>`).join('')}
  </div>`;
  host.append(wrap);
  if (opt && opt.showEnd) wrap.scrollLeft = wrap.scrollWidth;   // the goals are on the right
}
