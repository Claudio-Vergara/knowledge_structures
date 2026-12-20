#!/usr/bin/env python3
"""Generate lyra-energy-2040.json: Lyra's system, grounded in selected ENERGY 2040 elements.

Usage:
    python build_combined.py          # write lyra-energy-2040.json, then validate + render it

The combined system is Lyra-centric:
  * all of lyra-ethica.json is kept, with its ids unchanged (Parts I–V);
  * only the ENERGY 2040 elements named in LINKS are imported, as one Part "E40",
    with ids prefixed "E40:" (e.g. "E40:III.P5");
  * each link adds the book element as a parent of the Lyra element and appends a
    sentence to its demonstration saying why. A Lyra axiom or definition may thereby
    rest on the book: what the PRFAQ takes as given, the book demonstrates.

An imported element keeps the parents that were also imported. Its other premises
are listed in `external_parents` and named in its demonstration as "II·P9" (middle dot):
present in the book, not shown here.

To change the combined graph, edit LINKS (and rerun). Don't hand-edit the JSON it writes.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
LYRA = HERE / "lyra-ethica.json"
BOOK = HERE.parent / "energy-2040" / "energy-2040-ethica.json"
OUT = HERE / "lyra-energy-2040.json"
P = "E40:"

# Lyra element -> (book elements it rests on, sentence appended to its demonstration).
# Every book id in the list must be cited in the sentence as E40:<id>.
LINKS = {
    "I.D2": (["II.D4"],
             "Energy 2040 places this equipment off the learning curve: transformers and grid connections are balance of system (E40:II.D4)."),
    "I.D3": (["II.P1", "V.D2"],
             "In the book's terms it is power electronics riding the learning curve of Moore's Law (E40:II.P1), made an autonomous intelligent energy device (E40:V.D2)."),
    "I.P2": (["V.P8", "V.P12"],
             "Energy 2040 asks for exactly this: modular plug-and-play building blocks (E40:V.P12), and no-regret investment that can pivot as needs change (E40:V.P8)."),
    "I.P3": (["II.D4", "II.P1"],
             "The book explains the direction of the saving: the device rides the power-electronics learning curve (E40:II.P1), while the stack it replaces is balance of system, off the curve (E40:II.D4)."),
    "I.P4": (["III.A5", "V.P9"],
             "It meets the book's requirement that grid devices not rely on communications at millisecond speed (E40:III.A5), and its first objective for augmentation: use existing assets fully (E40:V.P9)."),
    "II.D2": (["III.D5"],
              "As defined in Energy 2040 (E40:III.D5)."),
    "II.A1": (["III.P10", "III.P15"],
              "Energy 2040 demonstrates it: coincident EV charging alone could add about 1000 GW of peak (E40:III.P10), and the grid edge becomes the area of highest stress (E40:III.P15)."),
    "II.A2": (["II.P10", "III.D4"],
              "In the book this follows from the tipping point (E40:II.P10): inverter-based resources (E40:III.D4) now win on cost."),
    "II.A3": (["III.P4", "III.P9"],
              "The book demonstrates it: inverters erode inertia and fault current (E40:III.P4), and grid codes lag the technology by 8–10 years (E40:III.P9)."),
    "II.P1": (["III.P5", "III.P6"],
              "Energy 2040 reaches the same conclusion: inverters must form the grid (E40:III.P5), and the grid must move from passive to active (E40:III.P6)."),
    "II.P3": (["III.P5"],
              "This is the role the book assigns to inverters once they dominate (E40:III.P5)."),
    "II.P5": (["III.P13", "V.P9"],
              "Against interconnection queues of 2000 GW and four years or more (E40:III.P13), it does what the book puts first: maximize existing assets (E40:V.P9)."),
    "III.A1": (["III.P7", "V.D3"],
               "The book grounds this: central control of millions of inverters is impractical (E40:III.P7), so the grid must become an ecosystem whose elements act locally by common rules (E40:V.D3)."),
    "III.P1": (["V.P5"],
               "It answers what the book calls perhaps the biggest opportunity: edge resources that are single-purpose and decoupled from the system (E40:V.P5)."),
    "III.P2": (["V.P10"],
               "This is the book's prescription realized: dynamic grid devices acting autonomously, in coordination, under light supervision (E40:V.P10)."),
    "IV.A2": (["III.A7", "IV.P8"],
              "The book records the cost of the alternative: utility validation takes five to ten years (E40:III.A7), and pilot-led sales die by pilot (E40:IV.P8)."),
    "IV.P2": (["IV.P10"],
              "As the book predicts, disruption reaches the utilities through entrepreneurs, not incumbents (E40:IV.P10)."),
    "IV.P3": (["V.P4"],
              "The book foresees why: if transmission is not built, generation is forced to the grid edge (E40:V.P4)."),
    "IV.P4": (["V.P11"],
              "The book names the mechanism: revenue from grid services changes the economics of distributed resources (E40:V.P11)."),
    "IV.P5": (["II.P13"],
              "This is the book's thesis: economics and climate aligned, not traded off (E40:II.P13)."),
    "V.A1": (["IV.P8.C1"],
             "The book explains why: utility deployment at scale goes to mature vendors in commission-approved plans (E40:IV.P8.C1)."),
    "V.P2": (["II.P1", "II.P6.C1"],
             "The book's learning curves imply it: the hardware rides Moore's Law (E40:II.P1), and falling prices draw in new entrants (E40:II.P6.C1)."),
    "V.P3": (["V.P10", "IV.P10"],
             "It is the book's prescription (E40:V.P10), brought by an entrepreneur rather than an incumbent (E40:IV.P10)."),
    "V.P4": (["V.P1"],
             "And the book judges the grid transformation almost certain (E40:V.P1)."),
}

CITE = re.compile(r"(?<![\w:·])(?:I|II|III|IV|V)\.[DAP]\d+(?:\.C\d+)?(?![\w·])")


def main() -> int:
    lyra = json.loads(LYRA.read_text(encoding="utf-8"))
    book = json.loads(BOOK.read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in book["elements"]}
    selected = {b for ids, _ in LINKS.values() for b in ids}
    missing = selected - by_id.keys()
    if missing:
        sys.exit(f"unknown book ids in LINKS: {sorted(missing)}")
    for lid, (ids, sentence) in LINKS.items():
        cited = set(re.findall(r"E40:([IV]+\.[DAP]\d+(?:\.C\d+)?)", sentence))
        if cited != set(ids):
            sys.exit(f"{lid}: sentence cites {sorted(cited)} but links {sorted(ids)}")

    imported = []
    for e in book["elements"]:  # book order keeps every parent ahead of its child
        if e["id"] not in selected:
            continue
        ps = e["parent"] or []
        kept = [P + p for p in ps if p in selected]
        ext = [{"id": p, "statement": by_id[p]["statement"]} for p in ps if p not in selected]
        proof = e["proof"]
        if proof:
            proof = CITE.sub(lambda m: P + m.group(0) if m.group(0) in selected
                             else m.group(0).replace(".", "·", 1), proof)
        imported.append({**e, "id": P + e["id"], "part": "E40", "src": "e40",
                         "parent": kept or None, "proof": proof, "external_parents": ext})

    combined_lyra = []
    for e in lyra["elements"]:
        e = {**e, "src": "lyra"}
        if e["id"] in LINKS:
            ids, sentence = LINKS[e["id"]]
            e["parent"] = (e["parent"] or []) + [P + b for b in ids]
            e["proof"] = (e["proof"] + " " if e["proof"] else "") + sentence
        combined_lyra.append(e)

    md = lyra["metadata"]
    out = {
        "metadata": {
            "title": "Lyra × Energy 2040 — Ordine Geometrico",
            "subtitle": "Lyra's PRFAQ, grounded in Divan & Sharma's ENERGY 2040",
            "source": "Lyra IPO PRFAQ v4 + D. Divan & S. Sharma, ENERGY 2040 (Springer, 2024)",
            "method": ("Lyra-centric. All of Lyra's system is kept; only the ENERGY 2040 elements that bear directly "
                       "on a Lyra element are imported (Part E40, ids prefixed E40:). Each grey edge says the book grounds "
                       "that Lyra element. Several of Lyra's axioms, given in the PRFAQ, are propositions demonstrated in "
                       "the book. Premises of imported elements that were not imported are named like II·P9 and listed "
                       "as 'not shown'."),
            "sources": {
                "lyra": {"text": md["source_text"], "label": "In the PRFAQ", "title": "the PRFAQ",
                         "narrative_graph": md["narrative_graph"]},
                "e40": {"text": "../energy-2040/energy-2040.txt", "label": "In Energy 2040", "title": "Energy 2040",
                        "narrative_graph": "../narrative_modeling/energy-2040.json"},
            },
            "parts": {
                "E40": {"label": "Energy 2040", "subtitle": "Grounds from the book",
                        "color": {"light": "#6b6358", "dark": "#a89f92"}},
                **md["parts"],
            },
        },
        "elements": imported + combined_lyra,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name}: {len(imported)} book elements + {len(combined_lyra)} Lyra elements, "
          f"{sum(len(v[0]) for v in LINKS.values())} cross-links")
    return subprocess.call([sys.executable, str(HERE / "build_ethica.py"), str(OUT)])


if __name__ == "__main__":
    sys.exit(main())
