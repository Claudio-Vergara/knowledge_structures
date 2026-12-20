# propuesta 2023/: the 2023 constitutional proposal in the geometric order

This folder holds the proposal for a new Constitution drafted by the Consejo Constitucional (7 November 2023),
rejected in the plebiscite of 17 December 2023, set out as a Spinoza-style deductive system. It uses the same method,
schema, builder and viewer as the current Constitution in `..` (read `../CLAUDE.md` first). The one structural
difference: each Part's script was written together with its Spanish text.

## Files

| File | Role |
|---|---|
| `Propuesta-Nueva-Constitucion-2023.pdf` | Original source. Don't edit it. |
| `propuesta.txt` | Text extracted with PyMuPDF (UTF-8, page headers included). The quotes are checked against it. |
| `_parts/BRIEF.md` | The brief each Part's drafting agent followed: schema, rules and the Spanish register. |
| `_parts/make_part1.py` … `make_part5.py` | **Source of truth**, one per Part. Each writes `partN.json`. |
| `_parts/es_1.json` … `es_5.json`, `es_final.json` | The Spanish text, as `id -> {statement, proof, scholium}`. **If you edit an element's English, edit its Spanish too.** |
| `_parts/final.json` | V.P31, the culminating proposition. It is the counterpart of V.P29 in the current system. |
| `_parts/links_and_final.py` | A one-off that wrote `LINKS` into `assemble.py` and created `final.json`. Don't rerun it, because `assemble.py` now already holds the `LINKS`. |
| `_parts/assemble.py` | Merges the Parts, applies the cross-Part `LINKS` (each carries an English and a Spanish sentence), the Spanish text and `flags.json`, and writes `propuesta-ethica.json`. |
| `_parts/flags.json` | The red flags from the independent review. |
| `_parts/check_one.py` | Validates Part I plus one other Part. |
| `propuesta-ethica.json` / `propuesta-ethica-graph.html` | Generated. The page opens in Spanish. |

## Build

```bash
cd "chile-constitution/propuesta 2023"
python _parts/make_part3.py        # after editing a Part
python _parts/assemble.py
python ../../lyra/build_ethica.py propuesta-ethica.json
```

## The five Parts

1. **Of the Foundations of the Constitutional Order:** Ch. I (Arts. 1–15).
2. **Of Rights, Freedoms and Duties:** Ch. II (Arts. 16–37). Nationality, citizenship and the states of
   exception, which this proposal places in Ch. II, are modelled in Part III instead.
3. **Of Representation, Congress and Government:** Ch. III–V, plus Arts. 17–22 and 30–36.
4. **Of the Courts and the Autonomous Organs:** Ch. IX–XV.
5. **Of Force, Territory, Environment and Change:** Ch. VI–VIII, XVI and XVII. It ends in V.P30 (the proposal governs its
   own change) and V.P31 (the institutional order guarantees itself).

The analysis report, which compares this proposal with the current Constitution, is `informe-robustez-propuesta.md`.
