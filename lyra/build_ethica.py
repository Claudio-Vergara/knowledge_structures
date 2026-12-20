#!/usr/bin/env python3
"""Validate a geometric-order system (JSON) and render it as a self-contained interactive page.

Usage:
    python build_ethica.py [system.json] [--check]

    system.json defaults to lyra-ethica.json next to this script. The page is written
    next to the JSON as <stem>-graph.html. Paths in the JSON's metadata are resolved
    relative to the JSON file. The template is shared: ethica_template.html next to
    this script.

Checks (any failure aborts the build):
  * ids are unique and well-formed (Part.Dn / Part.An / Part.Pn / Part.Pn.Cn, optionally
    prefixed by a source key: "E40:III.P5", whose part is then "E40")
  * definitions and axioms have no parents from their own source (in a multi-source
    system they may be grounded in another source); propositions and corollaries have
    parents, or `external_parents` (premises in the source work that are not imported)
  * every parent exists and comes *before* its child in the file — so the graph is a DAG
  * a corollary's parents include the proposition it is attached to
  * every id cited in a demonstration is a declared parent, and vice versa
  * every `source` quote appears verbatim in its source text
  * every `narrative` id exists in its source's Text2Story graph (if present)
  * optional per-language text (element.i18n[lang].proof) cites exactly the parents too
  * optional element.flag = {kind: weak|contradiction, note, note_<lang>, with: [ids]} is well-formed

Single-source systems give metadata.source_text / source_label / narrative_graph.
Multi-source systems give metadata.sources = {key: {text, label, narrative_graph}} and
tag each element with `src` (elements without `src` use the single-source default "_").
"""
import json
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).parent / "ethica_template.html"
HERE = Path(__file__).parent  # rebound in main() to the JSON's folder

ROMAN = r"(?:I|II|III|IV|V)"
ID_RE = re.compile(r"^(?:([A-Z][A-Z0-9]*):)?(I|II|III|IV|V)\.(D\d+|A\d+|P\d+(\.C\d+)?)$")
# A citation is an id not glued to a word, colon or middle dot. "II·P9" (middle dot) is
# how a demonstration names a premise that exists in the source work but is not imported.
CITE_RE = re.compile(r"(?<![\w:·])(?:[A-Z][A-Z0-9]*:)?" + ROMAN + r"\.[DAP]\d+(?:\.C\d+)?(?![\w·])")
KIND_PREFIX = {"definition": "D", "axiom": "A", "proposition": "P", "corollary": "C"}


def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()


def sources(data: dict) -> dict:
    """Source key -> {text, label, narrative_graph}. Key "_" is the single-source default."""
    md = data["metadata"]
    srcs = {k: dict(v) for k, v in md.get("sources", {}).items()}
    if "source_text" in md:
        srcs.setdefault("_", {"text": md["source_text"], "label": md.get("source_label"),
                              "narrative_graph": md.get("narrative_graph")})
    return srcs


def load_narrative(path) -> dict:
    ng = (HERE / path).resolve() if path else None
    if not ng or not ng.is_file():
        return {}
    return {n["id"]: n["label"] for n in json.loads(ng.read_text(encoding="utf-8"))["nodes"]}


def validate(data: dict) -> list[str]:
    errs = []
    parts = list(data["metadata"]["parts"])
    els = data["elements"]
    order = {e["id"]: i for i, e in enumerate(els)}
    src_of = {e["id"]: e.get("src", "_") for e in els}
    if len(order) != len(els):
        errs.append("duplicate ids")
    srcs = sources(data)
    texts = {k: norm((HERE / v["text"]).read_text(encoding="utf-8")) for k, v in srcs.items()}
    narr = {k: load_narrative(v.get("narrative_graph")) for k, v in srcs.items()}

    for e in els:
        i, k, src = e["id"], e["kind"], e.get("src", "_")
        if src not in srcs:
            errs.append(f"{i}: unknown source '{src}'")
            continue
        m = ID_RE.match(i)
        if not m:
            errs.append(f"{i}: malformed id")
            continue
        if e["part"] != (m.group(1) or m.group(2)) or e["part"] not in parts:
            errs.append(f"{i}: part mismatch ({e['part']})")
        if not i.split(".")[-1].startswith(KIND_PREFIX[k]):
            errs.append(f"{i}: kind '{k}' does not match id")
        ps = e.get("parent") or []
        for p in ps:
            if p not in order:
                errs.append(f"{i}: unknown parent {p}")
            elif order[p] >= order[i]:
                errs.append(f"{i}: parent {p} does not precede it")
        if k in ("definition", "axiom"):
            # A foundation may be grounded only in *another* source (e.g. a PRFAQ axiom
            # that the book demonstrates); within its own source it stays a first principle.
            if any(src_of.get(p) == src for p in ps):
                errs.append(f"{i}: {k} may rest only on elements from another source")
        elif not ps and not e.get("external_parents"):
            errs.append(f"{i}: {k} needs parents")
        if k == "corollary" and not ps and not e.get("external_parents"):
            errs.append(f"{i}: corollary must rest on {i.rsplit('.', 1)[0]}")
        elif k == "corollary" and src == "_" and i.rsplit(".", 1)[0] not in ps:
            errs.append(f"{i}: corollary must rest on {i.rsplit('.', 1)[0]}")
        if ps or e.get("proof"):
            cited = set(CITE_RE.findall(e.get("proof") or ""))
            if cited != set(ps):
                errs.append(f"{i}: demonstration cites {sorted(cited)} but parents are {sorted(ps)}")
        for lang, tr in (e.get("i18n") or {}).items():
            if tr.get("proof") or (ps and e.get("proof")):
                cited = set(CITE_RE.findall(tr.get("proof") or ""))
                if cited != set(ps):
                    errs.append(f"{i}: [{lang}] demonstration cites {sorted(cited)} but parents are {sorted(ps)}")
        if e.get("flag"):
            f = e["flag"]
            if f.get("kind") not in ("weak", "contradiction") or not f.get("note"):
                errs.append(f"{i}: flag needs kind weak|contradiction and a note")
            for w in f.get("with", []):
                if w not in order:
                    errs.append(f"{i}: flag refers to unknown element {w}")
        if norm(e["source"]) not in texts[src]:
            errs.append(f"{i}: source quote not found verbatim in {srcs[src]['text']}: {e['source'][:60]}…")
        for n in e.get("narrative", []):
            if narr[src] and n not in narr[src]:
                errs.append(f"{i}: unknown narrative event {n}")
    return errs


def narrative_labels(data: dict) -> dict:
    return {k: load_narrative(v.get("narrative_graph")) for k, v in sources(data).items()}


def main() -> int:
    global HERE
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    data_path = Path(args[0]).resolve() if args else Path(__file__).parent / "lyra-ethica.json"
    HERE = data_path.parent
    out = data_path.with_name(data_path.stem + "-graph.html")
    data = json.loads(data_path.read_text(encoding="utf-8"))
    errs = validate(data)
    els = data["elements"]
    n_edges = sum(len(e["parent"] or []) for e in els)
    counts = {k: sum(e["kind"] == k for e in els) for k in KIND_PREFIX}
    print(f"{len(els)} elements, {n_edges} dependencies: "
          + ", ".join(f"{v} {k.replace('y', 'ie')}s" for k, v in counts.items()))
    if errs:
        print(f"{len(errs)} problem(s):")
        for e in errs:
            print("  -", e)
        return 1
    print("validation OK")
    if "--check" in sys.argv:
        return 0
    dump = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8")
    html = html.replace("/*__ETHICA_DATA__*/", dump(data)).replace("/*__NARRATIVE_LABELS__*/", dump(narrative_labels(data)))
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
