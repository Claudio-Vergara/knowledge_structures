# Spinoza — Ethica Ordine Geometrico Demonstrata

Interactive graph visualization of the complete logical structure of Spinoza's *Ethics* (1677).

## Setup

```bash
npm install
npm run dev % starts the visualization server
```

Open http://localhost:5173

## Project structure

```
ethics.json            — single source of truth: every element and its dependencies
ethics_corpus.json     — the complete English text, structured for re-assembly (generated)
src/
  App.jsx              — root component, mounts SpinozaEthics
  SpinozaEthics.jsx    — visualization (derives the graph from ethics.json + rendering)
  book.js              — builds the HTML (or Markdown) book from a subset of the corpus
  causalLayout.js      — pyramid layout, shared by the causal view and the HTML book
  main.jsx             — React entry point
scripts/
  build_corpus.mjs     — parses the Gutenberg text into ethics_corpus.json
  make_book.mjs        — writes one element's book from the command line
index.html             — full-viewport shell
```

## Full text and books

`ethics.json` holds only each element's statement and first proof. The book export needs
the rest of the text: every proof, the corollaries' proofs, the scholia (Elwes's "Notes"),
the definitions' explanations, the Part prefaces, the Part II digression on bodies and the
Part III postulates. [`scripts/build_corpus.mjs`](scripts/build_corpus.mjs) parses the
Elwes translation (`../spinoza-ethics-dependencies/Spinoza_Ethics.txt`) into
`ethics_corpus.json`: each paragraph becomes part of an ordered block (statement, proof,
corollary, scholium, explanation…) tagged with the element id it belongs to, using the same
ids as `ethics.json`. The script checks every id and statement against `ethics.json` and
fails on any mismatch. Rerun it after changing the parser:

```bash
node scripts/build_corpus.mjs
node scripts/make_book.mjs V.P42              # → spinoza-ethics-V.42.html
node scripts/make_book.mjs V.P42 v42.md       # the same text as Markdown
```

[`src/book.js`](src/book.js) assembles the corpus and a set of ids into a book. The book
contains:
- front matter explaining the selection, and a contents list
- each contributing Part with its preface and its selected elements, in Spinoza's order and
  with their original numbering, so citations in the proofs still resolve
- a *From* line linking each result to what it relies on
- the footnotes that are used

Scholia are included with their proposition. The digression and the Part III postulates are
included when the selected text cites them.

The book is rendered as one standalone HTML page (no network needed). The left third shows
the causal sub-graph, laid out by [`src/causalLayout.js`](src/causalLayout.js) as in the
app's causal view. It has its own pan, zoom and pinch. Click a node for its gist; right-click
it (or press and hold) for **Find in text**, which scrolls the right two thirds to that
element. The text pane scrolls independently and never moves the graph.

In the app, right-click a node and choose **Open book**, or use **↗ Open book** in the ancestry
box. The book opens in a new tab (Ctrl+S saves it as a file).

## Source of truth

[`ethics.json`](ethics.json) holds all 420 elements of the *Ethics* — definitions,
axioms, propositions, corollaries, and the definitions of the emotions. Each element
carries:

```json
{
  "id": "I.P6.C1",
  "part": "I",
  "kind": "corollary",
  "number": 22,
  "statement": "Hence it follows that a substance cannot be produced …",
  "proof": null,
  "parent": ["I.D3", "I.D5", "I.A1", "I.A4", "I.P6"]
}
```

`parent` lists the elements each one is demonstrated from — these are the **edges** of
the graph (919 in total). `SpinozaEthics.jsx` reads `ethics.json` at load time and
builds the nodes, edges, contents tree, and layouts from it. To change the graph —
fix a dependency, edit a statement, add a proposition — **edit `ethics.json`**; nothing
about the structure is hand-authored in the component.

## Interaction

Input is handled entirely through Pointer Events, so mouse, touch and pen all take the same
code path. Behaviour branches per-event on `pointerType` rather than on device sniffing,
which keeps hybrid machines (touchscreen laptops) correct.

| Action | Mouse | Touch |
|--------|-------|-------|
| Highlight direct neighbors | Hover node | — (tap selects instead) |
| Lock selection | Click node | Tap node |
| Trace full ancestry | Double-click node | Press and hold, or double-tap |
| Clear | Double-click again / double-click canvas | Repeat, or double-tap the canvas |
| Zoom (4% – 400%) | Scroll (anchored at the cursor) | Pinch (anchored between the fingers) |
| Pan | Drag | One-finger drag, or two fingers together |
| Reposition a node | Drag the node | Drag the node |
| Show only one Part | Part filter buttons | Part filter buttons (scroll the row) |
| Reset node positions | ↺ | ↺, in the ⚙ sheet |
| Causal (pyramid) view of an ancestry | Right-click node → Causal view | Ancestry box → Open causal view |
| Open the ancestry as an HTML book (graph + text) in a new tab | Right-click node → Open book | Ancestry box → Open book |
| Leave the causal view | ← Full graph, or Esc | ← Full graph |

Node labels are hidden below 30% zoom — at 7–8px in graph coordinates they are illegible
there anyway, and dropping them takes ~420 text elements out of every panned frame.

## Mobile

Below a 768px viewport the desktop panels are replaced by phone chrome, since the two 288px
columns alone exceed an iPhone's width:

- The header keeps one line and drops the subtitle; the Part filter row scrolls sideways.
- **Contents** starts closed behind ☰ and opens as a near-full-screen sheet. Picking an
  entry closes it and centres that node.
- The **info panel** becomes a bottom sheet that peeks on selection and expands via ⌃.
- The control bar keeps only zoom and fit; layout, theme, language, dimming, the legends and
  the stats move into a ⚙ settings sheet.
- The opening shot frames V.P42 at 38% rather than 65%, inside the band the chrome leaves
  free, and `env(safe-area-inset-*)` keeps the bar clear of Safari's toolbar and the home
  indicator.

The canvas sets `touch-action: none` and cancels Safari's own `gesturestart`/`gesturechange`
so a pinch zooms the graph rather than the page; the panels above it stay scrollable.

## Layout

`ethics.json` carries no coordinates, so positions are computed in the browser from the
node/edge sets. Three layouts are available (switch in the bottom bar, or the mobile ⚙
sheet; drag any node to adjust):

- **Force-directed** — a deterministic Fruchterman–Reingold simulation with a gentle
  per-Part anchoring, so the five Parts settle into distinct, color-coherent regions.
- **Sequential** — a per-Part banded DAG layout: each Part is a horizontal band (Part I at
  the bottom), its definitions/axioms on the base row and propositions rising by dependency
  depth. Barycenter ordering + isotonic coordinate assignment straighten the causal chains.
- **Physical** — a mass–spring–gravity equilibrium fusing the two. Every node is 1 kg; a
  uniform 1 N/kg field pulls them *upward*. The axioms & definitions are pinned at each
  section's floor (the anchors the field needs); each edge is an elastic band (rest 1 m,
  k = 1 N/m). Propositions float up until each band's tension balances the gravity hanging
  from it — causal chains hang upward and every parent→child band stays in tension.

## Parts

| Color | Part |
|-------|------|
| Gold  | Part I — Concerning God |
| Blue  | Part II — On the Nature and Origin of the Mind |
| Purple | Part III — On the Origin and Nature of the Emotions |
| Red   | Part IV — Of Human Bondage |
| Green | Part V — Of Human Freedom |

## Deploy

Ships as a static nginx container. Everything — `ethics.json`, `ethics_es.json`, React —
is compiled into one ~720 KB JS file at build time, so the running container makes no
network calls and holds no state.

It publishes no host port. A Caddy reverse proxy owns :80 and routes `/spinoza/*` here,
which is why [`vite.config.js`](vite.config.js) sets `base: '/spinoza/'` — every built
asset URL is absolute under that prefix. **That proxy lives in a separate repo**
(`cvergara-lyra/sandbox`, in its `edge/` directory) because it fronts more than this app.

**Host setup — provisioning, firewall, Docker install, TLS — is documented there:
`sandbox/edge/README.md`.** This container attaches to the shared `web` network created
during that setup.

```bash
docker network create web                   # once per host, if not already done
cd sandbox/edge && docker compose up -d     # if not already running
cd <this repo>  && docker compose up -d --build
```

Then:

```bash
curl -sI http://<ip>/spinoza                       # 308 → /spinoza/
curl -s  http://<ip>/spinoza/ | grep script        # src="/spinoza/assets/index-*.js"
```

Open `http://<ip>/spinoza/` and confirm the graph renders and all three layouts switch,
with no 404s in the browser's network panel — that verifies the `base` prefix survives the
proxy end to end.

Because the datasets are bundled rather than fetched, **editing `ethics.json` requires a
rebuild** (`docker compose up -d --build`); there is no way to swap content in a running
container.
