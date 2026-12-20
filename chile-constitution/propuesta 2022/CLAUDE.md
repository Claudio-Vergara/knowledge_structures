# propuesta 2022/: the 2022 constitutional proposal in the geometric order

This folder holds the proposal drafted by the Convención Constitucional (4 July 2022, 388 articles), rejected in the
plebiscite of 4 September 2022, set out as a Spinoza-style deductive system. The method, schema, builder and viewer are
the same as for the current Constitution (`..`) and the 2023 proposal (`../propuesta 2023`). Read `../CLAUDE.md` first.
The pipeline was copied from `../propuesta 2023` (`_parts/setup_from_2023.py`).

## Files

| File | Role |
|---|---|
| `propuestaconstitucionchile2022.pdf` | Original source. Don't edit it. |
| `propuesta.txt` | Text extracted with PyMuPDF. It repeats a running chapter header on every page. The quotes are checked against it. |
| `_parts/BRIEF.md` | The brief each Part's drafting agent followed. |
| `_parts/make_part1.py` … `make_part5.py` | **Source of truth.** Each writes `partN.json`; make_part3.py and make_part4.py also write their `es_N.json`. |
| `_parts/es_*.json` | The Spanish text. **If you edit an element's English, edit its Spanish too.** For Parts III and IV, edit the Spanish inside `make_part3.py` / `make_part4.py`: a hand edit to `es_3.json` or `es_4.json` is overwritten on the next build. |
| `_parts/final.json` | V.P35, the culminating proposition. It is the counterpart of V.P29 (current) and V.P31 (2023). |
| `_parts/links_and_final.py` | A one-off that wrote `LINKS` into `assemble.py` and created `final.json`. Don't rerun it. |
| `_parts/assemble.py` | Merges the Parts, the `LINKS`, the Spanish text and the flags, and writes `propuesta-ethica.json`. |
| `_parts/flags.json` | The red flags from the independent review. |
| `propuesta-ethica.json` / `propuesta-ethica-graph.html` | Generated. The page opens in Spanish. |

## Build

```bash
cd "chile-constitution/propuesta 2022"
python _parts/make_part2.py        # after editing a Part
python _parts/assemble.py
python ../../lyra/build_ethica.py propuesta-ethica.json
```

## The five Parts

1. **General Principles:** Ch. I (Arts. 1–16).
2. **Fundamental Rights and Guarantees:** Ch. II (Arts. 17–126), except nationality and citizenship (Arts. 114–118).
3. **Participation, Legislature and Executive:** Arts. 114–118, Ch. IV, VII and VIII (to Art. 295), and the
   states of exception (Arts. 300–306).
4. **Good Government, Justice and the Autonomous Organs:** Ch. V, IX and X. Probity is defined here (Art. 166),
   because Ch. I doesn't mention it.
5. **Nature, Territory, Force and Change:** Ch. III, Ch. VI, the Armed Forces and police (Arts. 295–299, 303 N° 4), and
   Ch. XI. It ends in V.P34 (the proposal governs its own change) and V.P35 (the institutional order guarantees itself).

The analysis report, which compares all three texts, is `informe-robustez-propuesta-2022.md`.
