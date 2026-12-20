// Causal (pyramid) layout, shared by the app's causal view and the HTML book's graph.
// Pure function of (apex, edges, node lookup) — no DOM, no React — so Node scripts can
// use it too.

const PART_ORDER = ["I", "II", "III", "IV", "V"];

// Causal (pyramid) layout of one node's ancestry. The chosen node is the apex; every
// element it is demonstrated from, directly or indirectly, sits below it. Layers are
// assigned bottom-up — a node's layer is one above its highest dependency, so the axioms
// and definitions form the base and every edge points strictly upward. The apex is the
// end of the longest demonstrative chain, so it is the unique top node. Each layer is
// centred on the vertical axis and spread across a triangular envelope whose half-width
// grows linearly from the apex, so the whole tree reads as a symmetric pyramid. Within a
// layer, barycenter sweeps order the nodes to keep connected nodes close and cut crossings.
const CAUSAL_MIN_GAP = 90;   // min horizontal distance between neighbours in a layer
const CAUSAL_MAX_GAP = 210;  // sparse layers spread, but not further than this
const CAUSAL_LAYER_H = 120;  // vertical distance between layers
export function buildCausalLayout(rootId, edges, nodeById) {
  const par = {};
  edges.forEach(([a, b]) => {
    if (a === b || !nodeById[a] || !nodeById[b]) return;
    (par[b] ||= new Set()).add(a);
  });

  // Iterative DFS from the apex through its dependencies. An edge into a node still on
  // the stack closes a cycle and is dropped, so the layering is a strict DAG. Post-order
  // gives each node its layer once all its dependencies have theirs.
  const state = {}, level = {}, deps = {}, dependents = {};
  const stack = [[rootId, [...(par[rootId] || [])], 0]];
  state[rootId] = 1;
  while (stack.length) {
    const frame = stack[stack.length - 1];
    const [u, ps, i] = frame;
    if (i < ps.length) {
      frame[2]++;
      const p = ps[i];
      if (state[p] === 1) continue; // back-edge
      (deps[u] ||= []).push(p);
      (dependents[p] ||= []).push(u);
      if (!state[p]) { state[p] = 1; stack.push([p, [...(par[p] || [])], 0]); }
    } else {
      let m = -1;
      (deps[u] || []).forEach(p => { if (level[p] > m) m = level[p]; });
      level[u] = m + 1;
      state[u] = 2;
      stack.pop();
    }
  }

  // Row 0 is the apex; the base (foundations) is the last row.
  const depth = level[rootId];
  const rows = Array.from({ length: depth + 1 }, () => []);
  Object.keys(level).forEach(id => rows[depth - level[id]].push(id));
  const partIdx = id => PART_ORDER.indexOf(nodeById[id].part);
  rows.forEach(r => r.sort((a, b) => partIdx(a) - partIdx(b) || a.localeCompare(b, undefined, { numeric: true })));

  // Triangular envelope: half-width = slope · row, with the slope just wide enough for
  // the most crowded row (relative to its distance from the apex) to keep CAUSAL_MIN_GAP.
  let slope = CAUSAL_MIN_GAP / 2;
  rows.forEach((r, k) => {
    if (k > 0) slope = Math.max(slope, ((r.length - 1) * CAUSAL_MIN_GAP / 2) / k);
  });
  const X = {};
  const place = () => rows.forEach((r, k) => {
    const n = r.length;
    const gap = n > 1 ? Math.min(CAUSAL_MAX_GAP, (2 * slope * k) / (n - 1)) : 0;
    r.forEach((id, i) => { X[id] = (i - (n - 1) / 2) * gap; });
  });
  place();

  // Barycenter sweeps: downward by mean x of dependents (rows above), upward by mean x of
  // dependencies (rows below). Array.sort is stable, so ties keep the previous order.
  const bary = (id, side) => {
    const ns = side[id];
    return ns && ns.length ? ns.reduce((s, n) => s + X[n], 0) / ns.length : X[id];
  };
  for (let iter = 0; iter < 24; iter++) {
    for (let k = 1; k <= depth; k++) { rows[k].sort((a, b) => bary(a, dependents) - bary(b, dependents)); place(); }
    for (let k = depth - 1; k >= 1; k--) { rows[k].sort((a, b) => bary(a, deps) - bary(b, deps)); place(); }
  }

  const pos = {};
  rows.forEach((r, k) => r.forEach(id => { pos[id] = { x: X[id], y: k * CAUSAL_LAYER_H }; }));
  return { pos, size: Object.keys(pos).length, layers: depth + 1 };
}
