// Write the book for one element's ancestry — the same document the app's right-click
// menu downloads. HTML (graph + text side by side) by default; Markdown when the output
// path ends in .md.
//
//   node scripts/make_book.mjs V.P42              → ./spinoza-ethics-V.42.html
//   node scripts/make_book.mjs IV.P73 out.html
//   node scripts/make_book.mjs IV.P73 out.md

import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";
import { buildBook, buildBookHtml } from "../src/book.js";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const [apexId, outPath] = process.argv.slice(2);
if (!apexId) { console.error("usage: node scripts/make_book.mjs <element id, e.g. V.P42> [out.html|out.md]"); process.exit(2); }

const elements = JSON.parse(readFileSync(resolve(root, "ethics.json"), "utf8")).elements;
const corpus = JSON.parse(readFileSync(resolve(root, "ethics_corpus.json"), "utf8"));
const parents = Object.fromEntries(elements.map(e => [e.id, e.parent || []]));
if (!parents[apexId]) { console.error(`unknown element id: ${apexId}`); process.exit(2); }

// Full ancestry, as the graph's trace computes it.
const ids = new Set([apexId]);
const queue = [apexId];
while (queue.length) for (const p of parents[queue.shift()] || []) if (!ids.has(p)) { ids.add(p); queue.push(p); }

let target, content;
if (outPath && outPath.endsWith(".md")) {
  const { markdown } = buildBook(corpus, apexId, ids, parents);
  target = outPath; content = markdown;
} else {
  const { filename, html } = buildBookHtml(corpus, apexId, ids, parents);
  target = outPath || filename; content = html;
}
writeFileSync(target, content);
console.log(`${target}: ${ids.size} elements, ${content.length.toLocaleString()} characters`);
