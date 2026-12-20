#!/usr/bin/env python3
"""Assemble the LGSE pilot: the statute's system, grounded in the frozen constitutional system.

Usage:
    python assemble.py          # write lgse-ethica.json, then validate + render it

Layout of the combined system:
  * Part "CPR" (ids prefixed "CPR:"): the constitutional elements the statute cites, plus their
    whole ancestry, imported unchanged from ../constitucion-ethica.json. The Constitution is the
    fixed base: never edit it from here.
  * Parts I–V: the LGSE elements from _parts/lgse_*.json (src "lgse"). They cite constitutional
    elements as CPR:<id>, both in `parent` and in the demonstration. A statute definition or axiom
    may rest on CPR elements (it is a first principle of the statute, not of the order).
  * _parts/es_*.json: Spanish text, id -> {statement, proof, scholium}. Same citations as English.
  * _parts/links.json: cross-Part links, id -> [[ids], sentence_en, sentence_es]. The Parts are drafted in
    parallel, each citing only CPR and itself; a link adds a later Part's dependence on an earlier one.
  * _parts/verdicts_*.json: the compatibility check, id -> {verdict, note, note_es, against: [CPR ids]}.
      verdict = compatible | tension | conflict | formal (a quorum / reserva legal / form question).
    tension, conflict and formal become a red "contradiction" flag pointing at `against`.
  * _parts/flags*.json: reconstruction weaknesses only (kind "weak"), as in the Constitution.

    python assemble.py --only N   # validate CPR + Part N alone (lgse_N.json, es_N.json, verdicts_N.json),
                                  # writing _check_N.json; safe to run in parallel per Part.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
PARTS = HERE / "_parts"
CPR_JSON = HERE.parent / "constitucion-ethica.json"
OUT = HERE / "lgse-ethica.json"
BUILDER = HERE.parent.parent / "lyra" / "build_ethica.py"
P = "CPR:"

ROMAN = r"(?:I|II|III|IV|V)"
BARE = re.compile(r"(?<![\w:·])" + ROMAN + r"\.[DAP]\d+(?:\.C\d+)?(?![\w·])")
CPR_CITE = re.compile(r"CPR:(" + ROMAN + r"\.[DAP]\d+(?:\.C\d+)?)(?![\w·])")

# Parts of the statute. Fill in once the text's Títulos are grouped (see CLAUDE.md).
LGSE_PARTS = json.loads((PARTS / "parts.json").read_text(encoding="utf-8")) if (PARTS / "parts.json").is_file() else {}


def load_many(pattern):
    out = {}
    for p in sorted(PARTS.glob(pattern)):
        out.update(json.loads(p.read_text(encoding="utf-8")))
    return out


def insert(proof, sentence):
    return proof.replace(" Q.E.D.", f" {sentence} Q.E.D.") if " Q.E.D." in proof else f"{proof} {sentence}"


def main() -> int:
    args = sys.argv[1:]
    only = args[args.index("--only") + 1] if "--only" in args else None
    cpr = json.loads(CPR_JSON.read_text(encoding="utf-8"))
    cpr_by = {e["id"]: e for e in cpr["elements"]}

    sfx = only or "*"
    lgse = []
    for p in sorted(PARTS.glob(f"lgse_{sfx}.json")):
        lgse += json.loads(p.read_text(encoding="utf-8"))
    es = load_many(f"es_{sfx}.json")
    verdicts = load_many(f"verdicts_{sfx}.json")
    flags = load_many("flags*.json")
    links = {} if only else (json.loads((PARTS / "links.json").read_text(encoding="utf-8"))
                             if (PARTS / "links.json").is_file() else {})
    for e in lgse:
        if e["id"] in links:
            ids, s_en, s_es = links[e["id"]]
            e["parent"] = (e["parent"] or []) + [i for i in ids if i not in (e["parent"] or [])]
            e["proof"] = insert(e["proof"] or "", s_en)
            if e["id"] in es:
                es[e["id"]]["proof"] = insert(es[e["id"]].get("proof") or "", s_es)

    # Independent review (review_*.json): relabel / drop / add override the drafters' verdicts.
    # The draft verdict is kept on the element as `verdict_draft`, the action as `review`.
    review = {} if only else {k: v for p in sorted(PARTS.glob("review_*.json"))
                              for k, v in json.loads(p.read_text(encoding="utf-8")).get("verdicts", {}).items()}
    actions = {}
    for i, r in review.items():
        a = r.get("action", "keep")
        actions[i] = a
        old = verdicts.get(i)
        if a == "drop":
            verdicts.pop(i, None)
        elif a == "keep" and old and r.get("against") and sorted(r["against"]) != sorted(old.get("against", [])):
            old["against"] = r["against"]  # label kept, the constitutional ids at stake corrected
        elif a in ("relabel", "add") and r.get("to"):
            verdicts[i] = {"verdict": r["to"], "against": r.get("against") or (old or {}).get("against", []),
                           "note": r.get("reason", ""), "note_es": r.get("reason_es", r.get("reason", "")),
                           "draft": (old or {}).get("verdict")}

    # Constitutional ids the statute touches, then their full ancestry.
    touched = set()
    for e in lgse:
        touched |= {p[len(P):] for p in (e.get("parent") or []) if p.startswith(P)}
    touched |= {a[len(P):] for v in verdicts.values() for a in v.get("against", [])}
    unknown = touched - cpr_by.keys()
    if unknown:
        sys.exit(f"unknown constitutional ids: {sorted(unknown)}")
    selected, stack = set(), list(touched)
    while stack:
        i = stack.pop()
        if i not in selected:
            selected.add(i)
            stack += cpr_by[i]["parent"] or []

    def pre(text):
        return BARE.sub(lambda m: P + m.group(0), text) if text else text

    imported = []
    for e in cpr["elements"]:  # constitutional order keeps parents ahead of children
        if e["id"] not in selected:
            continue
        e = json.loads(json.dumps(e))
        e.update(id=P + e["id"], part="CPR", src="cpr",
                 parent=[P + p for p in e["parent"]] if e["parent"] else None, proof=pre(e["proof"]))
        for tr in (e.get("i18n") or {}).values():
            tr["proof"] = pre(tr.get("proof"))
        if e.get("flag"):
            e["flag"]["with"] = [P + w for w in e["flag"].get("with", []) if w in selected]
        e["touched"] = e["id"][len(P):] in touched
        imported.append(e)

    out_lgse = []
    for e in lgse:
        e = {**e, "src": "lgse"}
        if e["id"] in es:
            e["i18n"] = {"es": {k: v for k, v in es[e["id"]].items() if k in ("statement", "proof", "scholium")}}
        if e["id"] in actions:
            e["review"] = actions[e["id"]]
        v = verdicts.get(e["id"])
        if v:
            e["verdict"] = v["verdict"]
            if "draft" in v:
                e["verdict_draft"] = v["draft"]
            if v["verdict"] != "compatible":
                e["flag"] = {"kind": "contradiction", "note": f"[{v['verdict']}] {v['note']}",
                             "note_es": f"[{v['verdict']}] {v.get('note_es', '')}", "with": v.get("against", [])}
        if e["id"] in flags:  # a reconstruction weakness, only if no verdict flag
            e.setdefault("flag", flags[e["id"]])
        out_lgse.append(e)

    md = cpr["metadata"]
    method = ("Pilot of a constitutional-compatibility check. The Constitution is the fixed base (Part CPR, ids "
              "prefixed CPR:, imported unchanged with the full ancestry of every element the statute touches). "
              "Each LGSE element is grounded in a verbatim quote from the statute and rests, where it applies, on "
              "the constitutional elements that authorize or limit it. Red marks a verdict other than 'compatible' "
              "(solid ring, dashed line to the constitutional elements at stake) or a weak reconstruction (dashed ring).")
    method_es = ("Piloto de un control de compatibilidad constitucional. La Constitución es la base fija (Parte CPR, "
                 "ids con prefijo CPR:, importada sin cambios con toda la ascendencia de cada elemento que la ley toca). "
                 "Cada elemento de la LGSE se funda en una cita literal de la ley y descansa, cuando corresponde, en los "
                 "elementos constitucionales que la autorizan o la limitan. El rojo marca un veredicto distinto de "
                 "'compatible' (anillo sólido, línea punteada hacia los elementos constitucionales en juego) o una "
                 "reconstrucción débil (anillo punteado).")
    parts_en = {k: {"label": v["label"], "subtitle": v["subtitle"]} for k, v in LGSE_PARTS.items()}
    parts_es = {k: {"label": v.get("label_es", v["label"]), "subtitle": v.get("subtitle_es", v["subtitle"])}
                for k, v in LGSE_PARTS.items()}
    out = {
        "metadata": {
            "title": "Lex Electrica Chilensis — Ordine Geometrico",
            "subtitle": "The Ley General de Servicios Eléctricos (DFL 4/2006), checked against the Constitution",
            "source": "DFL 4/20.018 (2006), Ley General de Servicios Eléctricos; " + md["source"],
            "languages": ["en", "es"],
            "default_language": "es",
            "method": method,
            "sources": {
                "cpr": {"text": "../constitucion.txt", "label": "In the Constitution", "title": "the Constitution"},
                "lgse": {"text": "lgse.txt", "label": "In the LGSE", "title": "the LGSE"},
            },
            "parts": {
                "CPR": {"label": "Constitution", "subtitle": "The fixed base",
                        "color": {"light": "#6b6358", "dark": "#a89f92"}},
                **parts_en,
            },
            "i18n": {"es": {
                "title": "Lex Electrica Chilensis — Ordine Geometrico",
                "subtitle": "La Ley General de Servicios Eléctricos (DFL 4/2006), contrastada con la Constitución",
                "source_label": "En la LGSE",
                "method": method_es,
                "parts": {"CPR": {"label": "Constitución", "subtitle": "La base fija"}, **parts_es},
            }},
        },
        "elements": imported + out_lgse,
    }
    out_path = HERE / f"_check_{only}.json" if only else OUT
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {out_path.name}:{len(imported)} constitutional elements ({len(touched)} touched directly) "
          f"+ {len(out_lgse)} LGSE elements")
    flags_ = ["--check"] if only or "--check" in args else []
    return subprocess.call([sys.executable, str(BUILDER), str(out_path)] + flags_)


if __name__ == "__main__":
    sys.exit(main())
