// Assemble a self-contained "book" from a subset of the Ethics, as HTML or Markdown.
//
// Input is the structured corpus (ethics_corpus.json, built by scripts/build_corpus.mjs)
// and the set of element ids to keep — in the app, the apex of a causal view plus its
// full ancestry. assembleBook() turns that into a small document model: front matter
// explaining the selection, a contents list, then each Part that contributes anything,
// with its preface and its selected definitions, axioms, propositions (with proofs,
// corollaries and scholia) in Spinoza's own order, and the footnotes used. Two renderers
// sit on top of the model:
//
//   buildBookHtml()  — one standalone .html page: the causal sub-graph on the left third
//                      (its own pan/zoom; click a node for its gist, right-click → "Find in
//                      text"), the book on the right two thirds, scrolling independently.
//   buildBook()      — the same text as Markdown.
//
// Pure functions, no DOM and no React, so scripts/make_book.mjs can run them from Node.

import { buildCausalLayout } from "./causalLayout.js";

const PART_ORDER = ["I", "II", "III", "IV", "V"];

const SECTION_TITLES = {
  definitions: "Definitions",
  axioms: "Axioms",
  postulates: "Postulates",
  propositions: "Propositions",
  digression: "Axioms, Lemmas and Postulates on the Nature of Bodies",
  emotions: "Definitions of the Emotions",
  general: "General Definition of the Emotions",
};

// Same per-Part colours as the app's light theme.
const PART_COLORS = { I: "#9a6a14", II: "#1f7a9c", III: "#8a2fa8", IV: "#b43636", V: "#2a8048" };

// "I.P8" → "I.8", "I.P6.C1" → "I.6.C1", "I.D2" stays — the graph's compact citation style.
const shortLabel = id => id.replace(/\.P(?=\d)/, ".");
const anchor = id => id.toLowerCase().replace(/\./g, "-");
const withStop = label => label + (label.endsWith(".") ? "" : ".");

function toRoman(n) {
  const t = [[100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]];
  let s = "";
  for (const [v, r] of t) while (n >= v) { s += r; n -= v; }
  return s;
}
// Long names for titles and the info box: "Part V, Proposition XLII".
export function longName(id) {
  const m = id.match(/^(I|II|III|IV|V)\.(P|DE|DEG|D|A)(\d*)(?:\.C(\d+))?$/);
  if (!m) return id;
  const [, part, kind, num, cor] = m;
  const what = { P: "Proposition", D: "Definition", A: "Axiom", DE: "Definition of the Emotions" }[kind];
  if (kind === "DEG") return `Part ${part}, General Definition of the Emotions`;
  return `Part ${part}, ${what} ${toRoman(+num)}${cor ? `, Corollary ${cor}` : ""}`;
}
const nodeType = id => /\.C\d+$/.test(id) ? "coroll" : /\.P\d+$/.test(id) ? "prop" : /\.A\d+$/.test(id) ? "axiom" : "def";

// First real sentence of a statement, without a trailing "(From …)" citation — the same
// gist the app's contents list shows.
function shortGloss(desc) {
  if (!desc) return "";
  const s = desc.replace(/\[\d+\]/g, "").replace(/\s+/g, " ").trim();
  let end = -1;
  for (let i = 0; i < s.length; i++) {
    if (s[i] !== ".") continue;
    const m = s.slice(i + 1).match(/^\s*(\S)/);
    const next = m ? m[1] : "";
    if (next === "" || next === "(" || /[A-Z0-9]/.test(next)) { end = i; break; }
  }
  let out = (end >= 0 ? s.slice(0, end + 1) : s).replace(/\s*\([^)]*\)\s*$/, "").trim();
  if (out.length > 220) out = out.slice(0, 217).replace(/\s+\S*$/, "") + "…";
  return out;
}

// Auxiliary sections are not graph nodes, so they are pulled in by what the selected text
// cites: lemmas and "II. Post." go with the Part II digression on bodies (as does II.13,
// whose scholium leads into it); "III. Post." means the Part III postulates.
function auxiliaryNeeded(selectedUnits, ids) {
  let digression = ids.has("II.P13");
  let post3 = false;
  for (const u of selectedUnits) {
    for (const b of u.blocks) {
      if (!ids.has(b.owner)) continue;
      const text = b.paras.join(" ");
      if (/\bLemm/.test(text)) digression = true;
      if (/\bII\.,?\s*Post|Postulates?\s+[ivx]+\.,?\s*Part II\b/.test(text) || (u.part === "II" && /\bPost/.test(text))) digression = true;
      // The Part III postulates are always cited explicitly as "III. Post. …".
      if (/\bIII\.,?\s*Post/.test(text)) post3 = true;
    }
  }
  // The Part III postulates themselves rest on the Part II postulates and lemmas.
  if (post3) digression = true;
  return { digression, post3 };
}

// The statement text of one element (proposition, corollary, definition, axiom).
function statementOf(corpus, id) {
  for (const u of corpus.units) for (const b of u.blocks) {
    if (b.owner === id && (b.type === "statement" || b.type === "corollary")) return b.paras[0];
  }
  return "";
}

// ── Document model ──────────────────────────────────────────────────────────
// Blocks:
//   {t:"title", text}            {t:"epigraph", src}          {t:"byline", text}
//   {t:"h", level, text, id?}    {t:"toc", items:[{id,text}]} {t:"from", ids}
//   {t:"p", src | text, lead?, id?, italic?}                    {t:"label", text}
//   {t:"notes", items:[{n, src}]}
// `src` is verbatim source text (escaped by the renderer, "[n]" = footnote); `text` is
// authored wording that may use *emphasis*.
export function assembleBook(corpus, apexId, ids, parents) {
  const selected = corpus.units.filter(u => ids.has(u.id));
  const aux = auxiliaryNeeded(selected, ids);
  const keepUnit = u =>
    ids.has(u.id) || (u.id === "II.DIGRESSION" && aux.digression) || (u.id === "III.POSTULATES" && aux.post3);
  const keepBlock = (u, b) => u.kind === "digression" || u.kind === "postulates" || ids.has(b.owner);

  const byPart = {};
  for (const u of corpus.units) if (keepUnit(u)) (byPart[u.part] ||= []).push(u);
  const partsShown = PART_ORDER.filter(p => byPart[p]);
  const countIn = p => [...ids].filter(id => id.startsWith(p + ".")).length;
  const fromIds = id => (parents[id] || []).filter(p => ids.has(p));

  const blocks = [];
  const add = b => blocks.push(b);

  // ── Front matter ─────────────────────────────────────────────────────────
  const apexName = longName(apexId);
  const title = `Spinoza's *Ethics*: the demonstration of ${apexName}`;
  add({ t: "title", text: title });
  const apexStatement = statementOf(corpus, apexId);
  if (apexStatement) add({ t: "epigraph", src: apexStatement });
  add({ t: "byline", text: "Benedict de Spinoza, *Ethica Ordine Geometrico Demonstrata* (1677), translated from "
    + "the Latin by R. H. M. Elwes (1883). Text from Project Gutenberg EBook #3800." });

  const n = ids.size;
  const extras = [
    aux.digression && "the axioms, lemmas and postulates on the nature of bodies that follow Part II, Proposition XIII",
    aux.post3 && "the postulates of Part III",
  ].filter(Boolean);
  const hasPreface = partsShown.some(p => corpus.parts[p].preface.length);
  const alsoIncluded = [
    hasPreface && "the prefaces of the Parts concerned",
    ...extras.map(e => `${e}, which the proofs cite`),
  ].filter(Boolean);
  add({ t: "h", level: 2, text: "About this volume", id: "about" });
  add({ t: "p", text: `This volume gathers the part of the *Ethics* on which ${apexName} rests: the proposition `
    + `itself and the ${n - 1} definitions, axioms, propositions and corollaries from which it is demonstrated, `
    + `directly or through one another — ${n} of the work's ${Object.keys(parents).length} elements. Every element `
    + "a proof here relies on is itself included, back to the first definitions and axioms. The text is the "
    + "translation's own, unabridged." });
  add({ t: "p", text: "Each proposition and corollary appears with its proofs and its scholia (which Elwes calls "
    + "“notes”), and each definition with its explanation."
    + (alsoIncluded.length ? ` Also included: ${alsoIncluded.join("; ")}.` : "")
    + " The appendices to Parts I and IV, which stand outside the geometrical order, are omitted." });
  add({ t: "p", text: "The elements keep their places and their numbers from the complete work, so a citation "
    + "such as “(Prop. vii.)” or “(II. xiii.)” still points to the element of that number. Under each "
    + "proposition and corollary, the *From* line links to the elements its proof relies on. Scholia "
    + "occasionally look ahead or aside to passages outside this selection; those passages are not reproduced." });

  add({ t: "h", level: 2, text: "Contents", id: "contents" });
  add({ t: "toc", items: partsShown.map(p => ({ id: `part-${p.toLowerCase()}`,
    text: `Part ${p} · ${corpus.parts[p].title} — ${countIn(p)} element${countIn(p) === 1 ? "" : "s"}` })) });

  // ── Parts ────────────────────────────────────────────────────────────────
  for (const p of partsShown) {
    const part = corpus.parts[p];
    add({ t: "h", level: 2, text: `Part ${p} · ${part.title}`, id: `part-${p.toLowerCase()}` });
    if (part.preface.length) {
      add({ t: "h", level: 3, text: "Preface" });
      part.preface.forEach(src => add({ t: "p", src }));
    }
    let section = null;
    for (const u of byPart[p]) {
      if (u.section !== section) {
        section = u.section;
        add({ t: "h", level: 3, text: SECTION_TITLES[section] || section });
        if (section === "digression") add({ t: "p", text: `*Spinoza's digression following Part ${p}, Proposition XIII.*` });
      }
      unitBlocks(u);
    }
  }

  function unitBlocks(u) {
    if (u.kind === "proposition") add({ t: "h", level: 4, text: u.blocks[0].label, id: anchor(u.id) });
    for (const b of u.blocks) {
      if (!keepBlock(u, b)) continue;
      const [first, ...rest] = b.paras;
      const own = ids.has(b.owner) ? anchor(b.owner) : undefined;
      switch (b.type) {
        case "statement": {
          if (u.kind === "proposition") add({ t: "p", src: first, italic: true });
          else {
            // Under a "Definitions"/"Axioms"/"Postulates" heading the numeral alone leads the
            // paragraph. The digression mixes axioms, lemmas and a definition, so it keeps
            // the full label; the general definition already has its own heading.
            const lead = u.kind === "digression" ? b.label
              : u.section === "general" ? ""
              : b.label.replace(/^(Definition|Axiom|Postulate) /, "");
            add({ t: "p", src: first, lead: lead ? withStop(lead) : undefined, id: own });
          }
          if (u.kind === "proposition" && fromIds(b.owner).length) add({ t: "from", ids: fromIds(b.owner) });
          break;
        }
        case "corollary":
          add({ t: "p", src: first, lead: withStop(b.label), id: own });
          if (own && fromIds(b.owner).length) add({ t: "from", ids: fromIds(b.owner) });
          break;
        case "heading-para":
          add({ t: "label", text: b.label });
          continue;
        default:
          add({ t: "p", src: first || "", lead: b.label ? withStop(b.label) : undefined });
      }
      rest.forEach(src => add({ t: "p", src }));
    }
  }

  // ── Footnotes actually referenced ───────────────────────────────────────
  const used = new Set();
  for (const b of blocks) if (b.src) for (const [, k] of b.src.matchAll(/\[(\d+)\]/g)) used.add(k);
  const notes = [...used].sort((a, b) => a - b).filter(k => corpus.footnotes[k]);
  if (notes.length) add({ t: "notes", items: notes.map(k => ({ n: k, src: corpus.footnotes[k] })) });

  return { apexId, title, blocks };
}

// ── Markdown ────────────────────────────────────────────────────────────────
export function renderMarkdown(model) {
  // Source text: escape emphasis characters; footnote markers become [^n].
  const src = t => t.replace(/([*_`])/g, "\\$1").replace(/\[(\d+)\]/g, "[^$1]");
  const out = [];
  const para = s => out.push(s, "");
  for (const b of model.blocks) {
    switch (b.t) {
      case "title": para(`# ${b.text}`); break;
      case "epigraph": para(`> ${src(b.src)}`); break;
      case "byline": para(`*${b.text.replace(/\*/g, "")}*`); break;
      case "h":
        if (b.id) out.push(`<a id="${b.id}"></a>`, "");
        para(`${"#".repeat(b.level)} ${b.text}`);
        break;
      case "toc":
        b.items.forEach(i => out.push(`- [${i.text.replace(/ — .*/, "")}](#${i.id})${i.text.match(/ — .*/)?.[0] || ""}`));
        out.push("");
        break;
      case "from": para(`*From* ${b.ids.map(id => `[${shortLabel(id)}](#${anchor(id)})`).join(" · ")}`); break;
      case "label": para(`**${b.text}**`); break;
      case "notes":
        para("---");
        b.items.forEach(i => out.push(`[^${i.n}]: ${src(i.src)}`));
        out.push("");
        break;
      case "p": {
        if (b.id) out.push(`<a id="${b.id}"></a>`);
        const body = b.text != null ? b.text : b.italic ? `*${src(b.src)}*` : src(b.src);
        para((b.lead ? `**${b.lead}** ` : "") + body);
        break;
      }
    }
  }
  return out.join("\n").replace(/\n{3,}/g, "\n\n");
}

export function buildBook(corpus, apexId, ids, parents) {
  return { filename: `spinoza-ethics-${shortLabel(apexId)}.md`,
           markdown: renderMarkdown(assembleBook(corpus, apexId, ids, parents)) };
}

// ── HTML ────────────────────────────────────────────────────────────────────
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
// Authored text: escape, then *emphasis* → <em>.
const authored = s => esc(s).replace(/\*([^*]+)\*/g, "<em>$1</em>");

function renderHtmlText(model) {
  const seen = {};
  const src = t => esc(t).replace(/\[(\d+)\]/g, (_, k) => {
    seen[k] = (seen[k] || 0) + 1;
    return `<sup class="fn"><a href="#fn-${k}" id="fnref-${k}-${seen[k]}">${k}</a></sup>`;
  });
  const idAttr = id => (id ? ` id="${id}"` : "");
  const out = [];
  for (const b of model.blocks) {
    switch (b.t) {
      case "title": out.push(`<h1>${authored(b.text)}</h1>`); break;
      case "epigraph": out.push(`<blockquote class="epigraph">${src(b.src)}</blockquote>`); break;
      case "byline": out.push(`<p class="byline">${authored(b.text)}</p>`); break;
      case "h": out.push(`<h${b.level}${idAttr(b.id)}>${authored(b.text)}</h${b.level}>`); break;
      case "toc":
        out.push(`<ul class="toc">${b.items.map(i => `<li><a href="#${i.id}">${esc(i.text)}</a></li>`).join("")}</ul>`);
        break;
      case "from":
        out.push(`<p class="from"><em>From</em> ${b.ids.map(id =>
          `<a href="#${anchor(id)}" data-node="${esc(id)}">${esc(shortLabel(id))}</a>`).join(" · ")}</p>`);
        break;
      case "label": out.push(`<p class="label"><strong>${esc(b.text)}</strong></p>`); break;
      case "notes":
        out.push(`<hr><ol class="notes">${b.items.map(i =>
          `<li id="fn-${i.n}" value="${i.n}">${src(i.src)} <a href="#fnref-${i.n}-1" class="back">↩</a></li>`).join("")}</ol>`);
        break;
      case "p": {
        const lead = b.lead ? `<strong>${esc(b.lead)}</strong> ` : "";
        const body = b.text != null ? authored(b.text) : src(b.src);
        const cls = b.italic ? ` class="statement"` : b.id ? ` class="element"` : "";
        out.push(`<p${idAttr(b.id)}${cls}>${lead}${body}</p>`);
        break;
      }
    }
  }
  return out.join("\n");
}

/**
 * One standalone HTML page: the apex's causal sub-graph (left third) beside the book
 * (right two thirds). Needs nothing from the network.
 */
export function buildBookHtml(corpus, apexId, ids, parents) {
  const model = assembleBook(corpus, apexId, ids, parents);
  const nodeById = {};
  ids.forEach(id => { nodeById[id] = { id, part: id.split(".")[0] }; });
  const edges = [];
  ids.forEach(b => (parents[b] || []).forEach(a => { if (ids.has(a) && a !== b) edges.push([a, b]); }));
  const { pos } = buildCausalLayout(apexId, edges, nodeById);

  const graph = {
    apex: apexId,
    nodes: [...ids].filter(id => pos[id]).map(id => ({
      id, a: anchor(id), label: shortLabel(id), name: longName(id), type: nodeType(id),
      part: id.split(".")[0], x: Math.round(pos[id].x), y: Math.round(pos[id].y),
      gloss: shortGloss(statementOf(corpus, id)),
    })),
    edges: edges.filter(([a, b]) => pos[a] && pos[b]),
    colors: PART_COLORS,
  };
  const plainTitle = model.title.replace(/\*/g, "");
  const json = JSON.stringify(graph).replace(/</g, "\\u003c");

  const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(plainTitle)}</title>
<style>${PAGE_CSS}</style>
</head>
<body>
<div class="layout">
  <aside class="graph-pane" aria-label="Dependency graph">
    <div class="graph-head">
      <div class="kicker">Causal graph</div>
      <div class="graph-title">${esc(shortLabel(apexId))} <span>· ${ids.size} elements</span></div>
    </div>
    <svg id="graph" role="img" aria-label="Causal graph of ${esc(shortLabel(apexId))}">
      <defs>
        <filter id="glow"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
        ${PART_ORDER.map(p => `<marker id="arr-${p}" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L7,3z" fill="${PART_COLORS[p]}" opacity="0.7"/></marker>`).join("")}
      </defs>
      <g id="world"><g id="edges"></g><g id="nodes"></g></g>
    </svg>
    <div class="zoom">
      <button type="button" id="zoom-out" title="Zoom out" aria-label="Zoom out">−</button>
      <button type="button" id="zoom-in" title="Zoom in" aria-label="Zoom in">+</button>
      <button type="button" id="zoom-fit" title="Fit to view" aria-label="Fit to view">⤢</button>
    </div>
    <div class="info" id="info" aria-live="polite">
      <div class="hint">Click a node for its gist · right-click (or press and hold) to find it in the text · scroll to zoom, drag to pan.</div>
    </div>
  </aside>
  <main class="text-pane" id="text">
    <div class="text-tools"><button type="button" id="print-text" title="Print the text only (the graph is left out)">⎙ Print text</button></div>
    <article class="book">
${renderHtmlText(model)}
    </article>
  </main>
</div>
<div class="menu" id="menu" role="menu" hidden>
  <div class="menu-head" id="menu-head"></div>
  <button type="button" role="menuitem" id="menu-find">Find in text</button>
</div>
<script type="application/json" id="graph-data">${json}</script>
<script>${PAGE_JS}</script>
</body>
</html>
`;
  return { filename: `spinoza-ethics-${shortLabel(apexId)}.html`, html };
}

const PAGE_CSS = `
:root{--bg:#f6f2ea;--panel:#fcfaf5;--text:#2a2114;--muted:#6f604a;--faint:#9a8a6e;--rule:#e0d8c4;
  --accent:#8a5e12;--node:#fdfbf6;--box:#f0e8d6;--flash:rgba(138,94,18,.16)}
*{box-sizing:border-box}
html,body{height:100%;margin:0}
body{background:var(--bg);color:var(--text);font-family:'Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif}
.layout{display:grid;grid-template-columns:1fr 2fr;height:100vh;height:100dvh}
.graph-pane{position:relative;border-right:1px solid var(--rule);overflow:hidden;background:var(--bg)}
.graph-pane svg{display:block;width:100%;height:100%;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none}
.graph-pane svg.panning{cursor:grabbing}
.graph-head{position:absolute;top:12px;left:14px;right:14px;pointer-events:none}
.kicker{color:var(--faint);font-size:9px;letter-spacing:3px;text-transform:uppercase}
.graph-title{font-style:italic;font-size:17px}
.graph-title span{font-style:normal;font-size:11px;color:var(--muted)}
.zoom{position:absolute;top:12px;right:12px;display:flex;gap:4px}
.zoom button{width:28px;height:28px;border:1px solid #c3b58e99;border-radius:3px;background:var(--panel);
  color:var(--accent);font-family:inherit;font-size:15px;line-height:1;cursor:pointer}
.info{position:absolute;left:10px;right:10px;bottom:10px;max-height:40%;overflow:auto;padding:10px 12px;
  background:rgba(252,250,245,.96);border:1px solid #c3b58e99;border-radius:4px;font-size:13px;line-height:1.5}
.info .hint{color:var(--faint);font-size:11px}
.info .kind{font-size:9px;letter-spacing:2px;text-transform:uppercase;margin-bottom:3px}
.info .lbl{font-style:italic;font-size:15px;margin-bottom:4px}
.info .find{margin-top:6px;font-family:inherit;font-size:11px;background:none;border:1px solid #c3b58e99;border-radius:3px;
  color:var(--accent);padding:3px 8px;cursor:pointer}
.node{cursor:pointer}
.node text{font-family:'Palatino Linotype',Palatino,serif;pointer-events:none}
.edge{fill:none}
#graph.has-sel .edge{opacity:.25}
#graph.has-sel .edge.hot{opacity:.95;stroke-width:2}
#graph.has-sel .node{opacity:.6}
#graph.has-sel .node.near,#graph.has-sel .node.sel{opacity:1}
.text-pane{overflow-y:auto;overscroll-behavior:contain;scroll-behavior:smooth}
.book{max-width:44em;margin:0 auto;padding:40px 48px 80px;font-size:17px;line-height:1.65}
.book h1{font-weight:normal;font-size:30px;line-height:1.25;margin:0 0 18px}
.book h2{font-weight:normal;font-size:23px;margin:48px 0 12px;padding-top:14px;border-top:1px solid var(--rule)}
.book h3{font-size:13px;letter-spacing:3px;text-transform:uppercase;color:var(--muted);font-weight:normal;margin:30px 0 10px}
.book h4{font-size:18px;font-weight:normal;font-style:italic;margin:28px 0 6px}
.book p{margin:0 0 12px}
.book .statement{font-style:italic}
.book .from{font-size:13px;color:var(--muted)}
.book .byline{color:var(--muted);font-size:14px}
.book .epigraph{margin:0 0 18px;padding:4px 0 4px 18px;border-left:3px solid var(--accent);font-style:italic;font-size:19px}
.book .toc{padding-left:20px}
.book a{color:var(--accent);text-decoration:none}
.book a:hover{text-decoration:underline}
.book .fn{font-size:11px}
.book .notes{font-size:14px;color:var(--muted)}
.book .back{margin-left:4px}
.book [id]{scroll-margin-top:24px}
.flash{animation:flash 2.4s ease-out}
@keyframes flash{0%,35%{background:var(--flash);box-shadow:0 0 0 8px var(--flash)}100%{background:transparent;box-shadow:0 0 0 8px transparent}}
.menu{position:fixed;z-index:10;min-width:180px;padding:4px 0;background:var(--panel);border:1px solid #c3b58e;
  border-radius:4px;box-shadow:0 6px 24px rgba(0,0,0,.18);font-size:13px}
.menu-head{padding:4px 12px 5px;color:var(--faint);font-size:10px;letter-spacing:2px;text-transform:uppercase}
.menu button{display:block;width:100%;text-align:left;padding:7px 12px;border:0;background:none;font:inherit;color:var(--text);cursor:pointer}
.menu button:hover,.menu button:focus{background:rgba(138,94,18,.12);outline:none}
@media (max-width:760px){
  .layout{grid-template-columns:1fr;grid-template-rows:42vh 1fr}
  .graph-pane{border-right:0;border-bottom:1px solid var(--rule)}
  .book{padding:24px 18px 60px;font-size:16px}
  .info{max-height:45%}
}
/* Print button: pinned to the top-right of the text pane, taking no space in the flow. */
.text-tools{position:sticky;top:0;height:0;z-index:2;text-align:right;pointer-events:none}
.text-tools button{pointer-events:auto;margin:10px 14px 0 0;padding:5px 10px;font-family:inherit;font-size:12px;
  color:var(--accent);background:var(--panel);border:1px solid #c3b58e99;border-radius:3px;cursor:pointer}
/* Printing (the button, or Ctrl+P) gives the text alone, as an ordinary flowing document:
   the graph, the menu and the button are dropped, the panes stop scrolling, and each Part
   starts on a new page. */
@media print{
  @page{margin:2cm 2.2cm}
  html,body{height:auto;background:#fff}
  .graph-pane,.menu,.text-tools{display:none!important}
  .layout{display:block;height:auto}
  .text-pane{overflow:visible;height:auto}
  .book{max-width:none;margin:0;padding:0;font-size:11.5pt;line-height:1.5;color:#000}
  .book h2{border-top:0;padding-top:0}
  .book h2[id^="part-"]{break-before:page}
  .book h1,.book h2,.book h3,.book h4{break-after:avoid}
  .book p{orphans:3;widows:3}
  .book a{color:inherit}
  .book .from,.book .byline,.book .notes{color:#444}
  .flash{animation:none}
}`;

// Runs in the exported page. Vanilla JS, no dependencies. Pan/zoom mirror the app: wheel
// zooms at the cursor, drag pans, two fingers pinch; a tap selects, right-click or a long
// press opens the "Find in text" menu.
const PAGE_JS = `
(function(){
"use strict";
var G = JSON.parse(document.getElementById("graph-data").textContent);
var NS = "http://www.w3.org/2000/svg";
var svg = document.getElementById("graph"), world = document.getElementById("world");
var gEdges = document.getElementById("edges"), gNodes = document.getElementById("nodes");
var info = document.getElementById("info"), menu = document.getElementById("menu");
var text = document.getElementById("text");
var byId = {}, edgeEls = [], nodeEls = {};
G.nodes.forEach(function(n){ byId[n.id] = n; });
var R = { prop:18, coroll:16, def:22, axiom:22 };
function el(tag, attrs){ var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); return e; }

// Edges: dependency → dependent, a gentle curve trimmed to the node outlines.
G.edges.forEach(function(ed){
  var a = byId[ed[0]], b = byId[ed[1]];
  var dx = b.x - a.x, dy = b.y - a.y, len = Math.sqrt(dx*dx + dy*dy) || 1;
  var x1 = a.x + dx/len*R[a.type], y1 = a.y + dy/len*R[a.type];
  var x2 = b.x - dx/len*(R[b.type]+6), y2 = b.y - dy/len*(R[b.type]+6);
  var cx = (x1+x2)/2 - dy/len*25, cy = (y1+y2)/2 + dx/len*25;
  var p = el("path", { d:"M"+x1+","+y1+" Q"+cx+","+cy+" "+x2+","+y2, "class":"edge",
    stroke:G.colors[a.part], "stroke-width":1, opacity:.55, "marker-end":"url(#arr-"+a.part+")" });
  p._a = a.id; p._b = b.id;
  gEdges.appendChild(p); edgeEls.push(p);
});

// Nodes: circle = proposition, diamond = corollary, box = definition / axiom.
G.nodes.forEach(function(n){
  var g = el("g", { "class":"node", transform:"translate("+n.x+","+n.y+")", "data-id":n.id });
  var c = G.colors[n.part], apex = n.id === G.apex;
  g.appendChild(el("circle", { r:26, fill:"transparent" })); // hit target
  if (apex) g.appendChild(el("circle", { r:30, fill:"none", stroke:c, "stroke-dasharray":"4,3", opacity:.6 }));
  var shape;
  if (n.type === "coroll") shape = el("polygon", { points:"0,-16 16,0 0,16 -16,0" });
  else if (n.type === "def" || n.type === "axiom") { var w = n.type === "def" ? 42 : 46;
    shape = el("rect", { x:-w/2, y:-13, width:w, height:26, rx:4 }); }
  else shape = el("circle", { r:18 });
  shape.setAttribute("fill", n.type === "def" || n.type === "axiom" ? "#f0e8d6" : "#fdfbf6");
  shape.setAttribute("stroke", c); shape.setAttribute("stroke-width", apex ? 2.5 : 1.2);
  g.appendChild(shape);
  var t = el("text", { "text-anchor":"middle", "dominant-baseline":"middle", fill:c,
    "font-size": n.type === "prop" ? 8 : 7, "font-weight": n.type === "def" || n.type === "axiom" ? "bold" : "normal" });
  t.textContent = n.label; g.appendChild(t);
  gNodes.appendChild(g); nodeEls[n.id] = g;
});

// ── View transform ────────────────────────────────────────────
var tf = { x:0, y:0, s:1 }, MIN = 0.03, MAX = 4;
function apply(){ world.setAttribute("transform", "translate("+tf.x+","+tf.y+") scale("+tf.s+")"); }
function size(){ var r = svg.getBoundingClientRect(); return { w:r.width, h:r.height, l:r.left, t:r.top }; }
function fit(){
  var xs = G.nodes.map(function(n){ return n.x; }), ys = G.nodes.map(function(n){ return n.y; });
  var minX = Math.min.apply(0, xs) - 60, maxX = Math.max.apply(0, xs) + 60;
  var minY = Math.min.apply(0, ys) - 60, maxY = Math.max.apply(0, ys) + 60;
  var v = size(), top = 64, bottom = 96;
  var s = Math.min(v.w / (maxX - minX), (v.h - top - bottom) / (maxY - minY));
  tf.s = Math.max(MIN, Math.min(2, s));
  tf.x = v.w/2 - (minX + maxX)/2 * tf.s;
  tf.y = top + (v.h - top - bottom)/2 - (minY + maxY)/2 * tf.s;
  apply();
}
function zoomAt(f, sx, sy){
  var s = Math.max(MIN, Math.min(MAX, tf.s * f)), k = s / tf.s;
  tf.x = sx - (sx - tf.x) * k; tf.y = sy - (sy - tf.y) * k; tf.s = s; apply();
}
svg.addEventListener("wheel", function(e){
  e.preventDefault(); hideMenu();
  var v = size(), f = e.ctrlKey ? Math.exp(-e.deltaY * 0.01) : (e.deltaY < 0 ? 1.1 : 1/1.1);
  zoomAt(f, e.clientX - v.l, e.clientY - v.t);
}, { passive:false });
document.getElementById("zoom-in").onclick = function(){ var v = size(); zoomAt(1.25, v.w/2, v.h/2); };
document.getElementById("zoom-out").onclick = function(){ var v = size(); zoomAt(0.8, v.w/2, v.h/2); };
document.getElementById("zoom-fit").onclick = fit;
window.addEventListener("resize", fit);

// ── Pointer: pan, pinch, tap, long press ──────────────────────
var pts = new Map(), drag = null, pinch = null, press = null;
function nodeOf(t){ var g = t.closest && t.closest(".node"); return g ? g.getAttribute("data-id") : null; }
svg.addEventListener("pointerdown", function(e){
  if (e.pointerType === "mouse" && e.button !== 0) return;
  hideMenu();
  svg.setPointerCapture(e.pointerId);
  pts.set(e.pointerId, { x:e.clientX, y:e.clientY });
  if (pts.size === 2) {
    var p = Array.from(pts.values());
    pinch = { d: Math.hypot(p[1].x-p[0].x, p[1].y-p[0].y) || 1 };
    drag = null; cancelPress(); return;
  }
  var id = nodeOf(e.target);
  drag = { x:e.clientX, y:e.clientY, sx:e.clientX, sy:e.clientY, moved:false, node:id, type:e.pointerType };
  if (id && e.pointerType !== "mouse") {
    press = { id:id, fired:false, timer: setTimeout(function(){ press.fired = true; showMenu(id, drag.sx, drag.sy); }, 500) };
  }
});
svg.addEventListener("pointermove", function(e){
  if (!pts.has(e.pointerId)) return;
  pts.set(e.pointerId, { x:e.clientX, y:e.clientY });
  if (pinch && pts.size >= 2) {
    var p = Array.from(pts.values()), d = Math.hypot(p[1].x-p[0].x, p[1].y-p[0].y) || 1, v = size();
    zoomAt(d / pinch.d, (p[0].x+p[1].x)/2 - v.l, (p[0].y+p[1].y)/2 - v.t); pinch.d = d; return;
  }
  if (!drag) return;
  var slop = drag.type === "mouse" ? 3 : 10;
  if (Math.abs(e.clientX-drag.sx) + Math.abs(e.clientY-drag.sy) > slop) { drag.moved = true; cancelPress(); svg.classList.add("panning"); }
  if (drag.moved) { tf.x += e.clientX - drag.x; tf.y += e.clientY - drag.y; apply(); }
  drag.x = e.clientX; drag.y = e.clientY;
});
function up(e){
  if (!pts.has(e.pointerId)) return;
  pts.delete(e.pointerId);
  svg.classList.remove("panning");
  if (pinch) { if (pts.size < 2) pinch = null; drag = null; return; }
  var d = drag; drag = null;
  var fired = press && press.fired; cancelPress();
  if (!d || d.moved || fired) return;
  select(d.node);
}
svg.addEventListener("pointerup", up);
svg.addEventListener("pointercancel", up);
function cancelPress(){ if (press) { clearTimeout(press.timer); press = null; } }

// ── Selection → brief description ─────────────────────────────
var selected = null;
function select(id){
  selected = id;
  svg.classList.toggle("has-sel", !!id);
  Object.keys(nodeEls).forEach(function(k){ nodeEls[k].classList.remove("sel", "near"); });
  edgeEls.forEach(function(p){
    var hot = !!id && (p._a === id || p._b === id);
    p.classList.toggle("hot", hot);
    if (hot) { nodeEls[p._a].classList.add("near"); nodeEls[p._b].classList.add("near"); }
  });
  if (!id) { info.innerHTML = '<div class="hint">Click a node for its gist · right-click (or press and hold) to find it in the text · scroll to zoom, drag to pan.</div>'; return; }
  nodeEls[id].classList.add("sel");
  var n = byId[id];
  info.innerHTML = '<div class="kind" style="color:' + G.colors[n.part] + '"></div><div class="lbl"></div><div class="gloss"></div>'
    + '<button type="button" class="find">Find in text →</button>';
  info.querySelector(".kind").textContent = n.name;
  info.querySelector(".lbl").textContent = n.label;
  info.querySelector(".gloss").textContent = n.gloss;
  info.querySelector(".find").onclick = function(){ findInText(id); };
}

// ── Context menu → Find in text ───────────────────────────────
var menuFor = null;
svg.addEventListener("contextmenu", function(e){
  e.preventDefault();
  var id = nodeOf(e.target);
  if (!id) { hideMenu(); return; }
  if (press) return; // touch long-press already handled it
  showMenu(id, e.clientX, e.clientY);
});
function showMenu(id, x, y){
  menuFor = id;
  document.getElementById("menu-head").textContent = byId[id].label;
  menu.hidden = false;
  var r = menu.getBoundingClientRect();
  menu.style.left = Math.min(x, window.innerWidth - r.width - 8) + "px";
  menu.style.top = Math.min(y, window.innerHeight - r.height - 8) + "px";
  document.getElementById("menu-find").focus({ preventScroll:true });
}
function hideMenu(){ menu.hidden = true; menuFor = null; }
document.getElementById("menu-find").onclick = function(){ var id = menuFor; hideMenu(); if (id) { select(id); findInText(id); } };
document.addEventListener("pointerdown", function(e){ if (!menu.hidden && !menu.contains(e.target)) hideMenu(); }, true);
document.addEventListener("keydown", function(e){ if (e.key === "Escape") hideMenu(); });
text.addEventListener("scroll", hideMenu, { passive:true });

// Scroll only the text pane; the graph keeps its own view.
function findInText(id){
  var target = document.getElementById(byId[id].a);
  if (!target) return;
  text.scrollTo({ top: target.getBoundingClientRect().top - text.getBoundingClientRect().top + text.scrollTop - 24, behavior:"smooth" });
  target.classList.remove("flash"); void target.offsetWidth; target.classList.add("flash");
}

document.getElementById("print-text").onclick = function(){ hideMenu(); window.print(); };

// Links inside the text (contents, From lines, footnotes) scroll the text pane only.
text.addEventListener("click", function(e){
  var a = e.target.closest && e.target.closest('a[href^="#"]');
  if (!a) return;
  var t = document.getElementById(a.getAttribute("href").slice(1));
  if (!t) return;
  e.preventDefault();
  text.scrollTo({ top: t.getBoundingClientRect().top - text.getBoundingClientRect().top + text.scrollTop - 24, behavior:"smooth" });
});

fit();
})();
`;

export { shortLabel };
