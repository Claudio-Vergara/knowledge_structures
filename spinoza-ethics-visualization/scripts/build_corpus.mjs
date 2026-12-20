// Parse the complete English Ethics (Elwes translation, Project Gutenberg #3800) into a
// structured corpus that a script can re-assemble in any order: ethics_corpus.json.
//
// ethics.json keeps only each element's statement and first proof, which is enough for
// the graph. A readable book needs everything else too: every proof (including "another
// proof"), the corollaries' own proofs, the scholia (Elwes calls them "Notes"), the
// explanations attached to definitions, the Part prefaces, the Part II digression on the
// nature of bodies (its axioms, lemmas and postulates), the Part III postulates, and the
// translator's footnotes. This script keeps all of it, as ordered blocks.
//
// Source shape: one paragraph per non-blank line. A paragraph either opens with a lead-in
// that says what it is ("PROP. VIII.", "Proof.—", "Coroll. II.—", "Note I.—",
// "Explanation—", "N.B.", a Roman numeral inside a definitions/axioms section…) or it
// continues the block above it (scholia often run to several paragraphs).
//
// Element ids are assigned exactly as parse_ethics.py did when it built ethics.json
// (corollaries numbered in order under their proposition, a non-numbered axiom paragraph
// taking the next number, and so on); the script cross-checks every id and statement
// against ethics.json and exits non-zero on any mismatch.
//
// Output:
//   parts.<P>   { title, preface: [para], appendix: [para] }
//   units       [ {id, part, kind, section, blocks} ] in document order. A unit is a
//               definition, axiom, emotion definition, proposition, or one of the two
//               auxiliary sections (II.DIGRESSION, III.POSTULATES). A proposition's blocks
//               include its corollaries; every block names its `owner` element id.
//   block       { owner, type, label, paras: [string] }
//               type ∈ statement | proof | corollary | scholium | explanation | remark | heading-para
//   footnotes   { "<n>": text } — referenced in paragraphs as "[n]".
//
// Run: node scripts/build_corpus.mjs

import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, "..");
const SRC = resolve(root, "..", "spinoza-ethics-dependencies", "Spinoza_Ethics.txt");
const OUT = resolve(root, "ethics_corpus.json");
const REF = resolve(root, "ethics.json");

const TITLES = {
  I: "Concerning God",
  II: "On the Nature and Origin of the Mind",
  III: "On the Origin and Nature of the Emotions",
  IV: "Of Human Bondage, or the Strength of the Emotions",
  V: "Of the Power of the Understanding, or of Human Freedom",
};

function romanToInt(r) {
  const v = { I: 1, V: 5, X: 10, L: 50, C: 100 };
  let total = 0, prev = 0;
  for (const ch of [...r].reverse()) {
    const n = v[ch];
    if (n < prev) total -= n; else { total += n; prev = n; }
  }
  return total;
}

const PART_RE    = /^PART\s+(IV|V|I{1,3})[.:](\s|$)/;
const ROMAN_RE   = /^([IVXLC]+)\.\s+(.*)$/;
const DEF_FULL_RE = /^DEFINITION\s+([IVXLC]+)\.\s+(.*)$/;
const PROP_RE    = /^PROP\.\s+([IVXLC]+)\.\s+(.*)$/;
const COROLL_RE  = /^(?:Corollary|Coroll\.)\s*(?:([IVXLC]+)\.?)?\s*[—.\-]+\s*(.*)$/;
const PROOF_RE   = /^((?:Another\s+)?proof)\s*[—.\-]+\s*(.*)$/i;
const NOTE_RE    = /^Note(?:\s+([IVXLC]+))?\.?\s*[—\-]+\s*(.*)$/;
const EXPL_RE    = /^Explanation\.?\s*[—\-]*\s*(.*)$/;
const NB_RE      = /^N\.\s?B\.?\s*[—\-]*\s*(.*)$/;
const FOOTNOTE_RE = /^\[(\d+)\]\s*(.*)$/;
// Inside the Part II digression: "AXIOM I. …", "LEMMA III. …", "Axiom II.—…", "Definition.—…"
const DIG_HEAD_RE = /^(AXIOM|LEMMA|Axiom|Definition)\s*([IVXLC]+)?\s*[.—\-]+\s*(.*)$/;

// Lines the old parser treated as non-elements inside definition/axiom sections.
const isSkippable = s => s.startsWith("(") || s.startsWith("[") || s.startsWith("N.B")
  || s.startsWith("Explanation") || s.startsWith("*");

const lines = readFileSync(SRC, "utf8").split(/\r?\n/).map(s => s.trim());
const start = lines.findIndex(s => /^PART I\. CONCERNING GOD/.test(s));
const end = lines.findIndex(s => /^End of the Ethics/.test(s));
if (start < 0 || end < 0) throw new Error("could not find the start/end of the text");

const parts = {};
const units = [];
const footnotes = {};

let part = null;
let section = null;   // afterPart | preface | def | ax | prop | demotion | general | post3 | appendix | digression
let unit = null;      // current unit (receives blocks)
let block = null;     // current block (receives continuation paragraphs)
let propId = null;    // current proposition id (owner of scholia)
let owner = null;     // current owner (proposition or corollary) of proofs/explanations
let corCount = 0, axCount = 0, generalDone = false, digPost = false;
let consumed = 0;     // paragraphs accounted for, for the coverage check

const newUnit = (id, kind, sec) => {
  unit = { id, part, kind, section: sec, blocks: [] };
  units.push(unit);
  return unit;
};
const push = (type, label, text, own = owner) => {
  block = { owner: own, type, label, paras: [text] };
  unit.blocks.push(block);
};
const cont = s => {
  if (!block) throw new Error(`continuation with no open block: ${s.slice(0, 60)}`);
  block.paras.push(s);
};

for (let i = start; i < end; i++) {
  const s = lines[i];
  if (!s) continue;
  consumed++;

  let m;
  if ((m = s.match(FOOTNOTE_RE))) { footnotes[m[1]] = m[2]; continue; }

  if ((m = s.match(PART_RE))) {
    part = m[1];
    parts[part] = { title: TITLES[part], preface: [], appendix: [] };
    section = "afterPart"; unit = null; block = null; propId = null; owner = null; axCount = 0;
    continue;
  }

  if ((m = s.match(PROP_RE))) {
    const num = romanToInt(m[1]);
    propId = `${part}.P${num}`; owner = propId; corCount = 0;
    section = "prop";
    newUnit(propId, "proposition", "propositions");
    push("statement", `Proposition ${m[1]}`, m[2]);
    continue;
  }

  const head = s.replace(/[.:]+$/, "").trim().toUpperCase();
  if (head === "DEFINITIONS") { section = "def"; block = null; continue; }
  if (head === "AXIOMS" || head === "AXIOM") { section = "ax"; axCount = 0; block = null; continue; }
  if (head === "PROPOSITIONS") { section = "prop"; block = null; continue; }
  if (head === "DEFINITIONS OF THE EMOTIONS") { section = "demotion"; block = null; continue; }
  if (head === "GENERAL DEFINITION OF THE EMOTIONS") { section = "general"; generalDone = false; block = null; continue; }
  if (head === "PREFACE") { section = "preface"; continue; }
  if (head === "APPENDIX") { section = "appendix"; continue; }
  if (head === "POSTULATES") {
    if (section === "digression") { owner = "II.DIGRESSION"; push("heading-para", "Postulates", ""); block.paras = []; digPost = true; continue; }
    section = "post3";
    newUnit(`${part}.POSTULATES`, "postulates", "postulates");
    owner = unit.id; block = null;
    continue;
  }

  switch (section) {
    case "afterPart":
    case "preface": {
      // The Part title can sit on its own line under "PART II." — that is not preface text.
      if (s.replace(/[.:]+$/, "").toUpperCase() === TITLES[part].toUpperCase()) continue;
      parts[part].preface.push(s);
      continue;
    }
    case "appendix":
      parts[part].appendix.push(s);
      continue;

    case "def": {
      m = s.match(DEF_FULL_RE) || s.match(ROMAN_RE);
      if (m && !isSkippable(s)) {
        const num = romanToInt(m[1]);
        owner = `${part}.D${num}`;
        newUnit(owner, "definition", "definitions");
        push("statement", `Definition ${m[1]}`, m[2]);
      } else attachAside(s);
      continue;
    }

    case "ax": {
      if (isSkippable(s)) { attachAside(s); continue; }
      m = s.match(ROMAN_RE);
      const num = m ? romanToInt(m[1]) : axCount + 1;
      axCount = Math.max(axCount, num);
      owner = `${part}.A${num}`;
      newUnit(owner, "axiom", "axioms");
      push("statement", m ? `Axiom ${m[1]}` : "Axiom", m ? m[2] : s);
      continue;
    }

    case "demotion": {
      m = s.match(ROMAN_RE);
      if (m && !isSkippable(s)) {
        owner = `${part}.DE${romanToInt(m[1])}`;
        newUnit(owner, "definition", "emotions");
        push("statement", `Definition ${m[1]}`, m[2]);
      } else attachAside(s);
      continue;
    }

    case "general": {
      if (!generalDone && !isSkippable(s)) {
        owner = `${part}.DEG`;
        newUnit(owner, "definition", "general");
        push("statement", "General Definition of the Emotions", s);
        generalDone = true;
      } else attachAside(s);
      continue;
    }

    case "post3": {
      m = s.match(ROMAN_RE);
      if (m) push("statement", `Postulate ${m[1]}`, m[2]);
      else attachAside(s);
      continue;
    }

    case "digression": {
      if ((m = s.match(DIG_HEAD_RE))) {
        const kind = m[1][0] + m[1].slice(1).toLowerCase();
        push("statement", m[2] ? `${kind} ${m[2]}` : kind, m[3]);
        continue;
      }
      if (digPost && (m = s.match(ROMAN_RE))) {
        push("statement", `Postulate ${m[1]}`, m[2]);
        continue;
      }
      if (!digressionLeadIn(s)) cont(s);
      continue;
    }

    case "prop": {
      // The Part II digression on bodies opens, after II.13's scholium, with "AXIOM I.".
      if (part === "II" && /^(AXIOM|LEMMA)\s+[IVXLC]+\./.test(s)) {
        section = "digression";
        newUnit("II.DIGRESSION", "digression", "digression");
        owner = "II.DIGRESSION";
        i--; consumed--; // re-read this line in digression mode
        continue;
      }
      if ((m = s.match(COROLL_RE))) {
        corCount++;
        owner = `${propId}.C${corCount}`;
        push("corollary", m[1] ? `Corollary ${m[1]}` : "Corollary", m[2]);
        continue;
      }
      if (propLeadIn(s)) continue;
      cont(s);
      continue;
    }

    default:
      throw new Error(`paragraph outside any section (line ${i + 1}): ${s.slice(0, 60)}`);
  }
}

// Proof / scholium / explanation / N.B. lead-ins inside the propositions. A scholium
// belongs to the proposition (Spinoza cites them as "Prop. x, note"), even when it
// follows a corollary; proofs and explanations belong to whatever came last.
function propLeadIn(s) {
  let m;
  if ((m = s.match(PROOF_RE))) {
    const label = /^another/i.test(m[1]) ? "Another proof" : "Proof";
    push("proof", label, m[2]);
    return true;
  }
  if ((m = s.match(NOTE_RE))) {
    owner = propId;
    push("scholium", m[1] ? `Scholium ${m[1]}` : "Scholium", m[2], propId);
    return true;
  }
  return attachAside(s, true);
}

function digressionLeadIn(s) {
  let m;
  if ((m = s.match(PROOF_RE))) { push("proof", "Proof", m[2]); return true; }
  if ((m = s.match(COROLL_RE))) { push("corollary", m[1] ? `Corollary ${m[1]}` : "Corollary", m[2]); return true; }
  if ((m = s.match(NOTE_RE))) { push("scholium", m[1] ? `Scholium ${m[1]}` : "Scholium", m[2]); return true; }
  return attachAside(s, true);
}

// Explanation, N.B. and parenthetical remarks attach to the current element. Returns
// false (when `soft`) for a plain paragraph, which the caller treats as a continuation.
function attachAside(s, soft = false) {
  let m;
  if ((m = s.match(EXPL_RE)) && /^Explanation/.test(s)) { push("explanation", "Explanation", m[1]); return true; }
  if ((m = s.match(NB_RE)) && /^N\.\s?B/.test(s)) { push("remark", "N.B.", m[1]); return true; }
  if (soft) return false;
  if (s.startsWith("(")) { push("remark", "", s); return true; }
  cont(s);
  return true;
}

// ── Cross-check against ethics.json ─────────────────────────────────────────
const strip = t => t.replace(/\[\d+\]/g, "").trim();
const ref = JSON.parse(readFileSync(REF, "utf8")).elements;
const stmt = {};
for (const u of units) for (const b of u.blocks) {
  if (b.type === "statement" && !(b.owner in stmt)) stmt[b.owner] = b.paras[0];
  if (b.type === "corollary") stmt[b.owner] = b.paras[0];
}
const problems = [];
for (const e of ref) {
  if (!(e.id in stmt)) { problems.push(`missing ${e.id}`); continue; }
  if (strip(stmt[e.id]) !== strip(e.statement)) problems.push(`statement differs for ${e.id}`);
}
const refIds = new Set(ref.map(e => e.id));
const extra = Object.keys(stmt).filter(id => !refIds.has(id) && !/DIGRESSION|POSTULATES/.test(id));
if (extra.length) problems.push(`ids not in ethics.json: ${extra.join(", ")}`);

const paraCount = units.reduce((n, u) => n + u.blocks.reduce((k, b) => k + b.paras.length, 0), 0)
  + Object.values(parts).reduce((n, p) => n + p.preface.length + p.appendix.length, 0)
  + Object.keys(footnotes).length;

const out = {
  source: "Benedict de Spinoza, The Ethics, tr. R. H. M. Elwes — Project Gutenberg EBook #3800",
  parts, units, footnotes,
};
writeFileSync(OUT, JSON.stringify(out, null, 1) + "\n");

console.log(`units: ${units.length}  elements matched: ${ref.length - problems.filter(p => p.startsWith("missing")).length}/${ref.length}`);
console.log(`paragraphs read: ${consumed}  stored (incl. headings): ${paraCount}`);
for (const [k, n] of Object.entries(units.flatMap(u => u.blocks).reduce((a, b) => (a[b.type] = (a[b.type] || 0) + 1, a), {})))
  console.log(`  ${k}: ${n}`);
if (problems.length) {
  console.error(`\n${problems.length} problem(s):\n  ` + problems.slice(0, 40).join("\n  "));
  process.exit(1);
}
console.log(`wrote ${OUT}`);
