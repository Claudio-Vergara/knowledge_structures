# Brief: one Part of the 2023 constitutional proposal in the geometric order

We are recasting the **2022 proposal for a new Chilean Constitution** (Convención Constitucional; rejected in the
4 September 2022 plebiscite) as a Spinoza-style deductive system. This is the same method we already applied to
the current Constitution. Study that work first; it is your model for voice, granularity and rigour:

- `C:\code\knowledge_structures\chile-constitution\_parts\make_part1.py` is the generator script pattern, with its
  `E()` helper. Copy the helper as is.
- `C:\code\knowledge_structures\chile-constitution\_parts\part2.json` is a finished Part.
- `C:\code\knowledge_structures\chile-constitution\_parts\es_1.json` shows the Spanish version.
- `C:\code\knowledge_structures\lyra\CLAUDE.md` explains the schema and validation rules (sections "Element schema"
  and "Validation rules").

The proposal text is `C:\code\knowledge_structures\chile-constitution\propuesta 2022\propuesta.txt`, extracted
from the PDF. Read your chapters with `sed -n`. The file has page headers ("Propuesta Constitución Política de la
República de Chile") and page numbers mixed in.

## What to produce (in `C:\code\knowledge_structures\chile-constitution\propuesta 2022\_parts\`)

1. `make_partN.py`, which writes `partN.json`: the elements of your Part, in English.
2. `es_N.json`: the Spanish version of the same elements, as
   `{id: {"statement": …, "proof": … or null, "scholium": … (only if the English has one)}}`. Write it from the
   proposal's own wording, not as a translation of your English. Use the Spinoza register:
   - definitions: "Por X entiendo …";
   - corollaries: "De ahí que …";
   - corollary proofs: "Se sigue de …";
   - keep "Q.E.D." as is.

Write JSON as UTF-8 with `ensure_ascii=False`.

## Rules (the validator `lyra/build_ethica.py` enforces them)

- **Ids:** `N.Dn`, `N.An`, `N.Pn`, `N.Pn.Cn`, with `part` = your Roman numeral N. Definitions and axioms come
  first, then propositions and corollaries in dependency order.
- **Parents:** they may be Part I ids (from `part1.json`, once it exists) or ids of your own Part that appear
  EARLIER in your list. Never cite other Parts; cross-Part links are added centrally later.
- **Proofs:** the English `proof` must cite exactly the parent ids, in parentheses, and end with "Q.E.D." The
  Spanish proof must cite exactly the same ids. A corollary rests on its proposition.
- **Sources:** `source` is a short verbatim Spanish quote from `propuesta.txt`, one clause to one sentence. Only
  whitespace and line breaks are normalised, so avoid spans that cross a page header or page number. `ref` looks
  like "Art. 16 N° 2".
- **Scholia:** add them sparingly, for genuine interpretive points. A comparison with the current Constitution is
  welcome where the proposal clearly changes something (the current system is in
  `..\..\constitucion-ethica.json`). Also note inconsistencies in the text. Don't state outside facts you cannot
  verify from the text.
- **Validation:** for Part I run
  `cd "C:/code/knowledge_structures/chile-constitution/propuesta 2022" && python _parts/make_part1.py && python _parts/assemble.py && python ../../lyra/build_ethica.py propuesta-ethica.json --check`.
  For any other Part run `python _parts/make_partN.py && python _parts/check_one.py partN`. Iterate until you see
  "validation OK".
- **Spanish citations:** check them with the regex
  `(?<![\w:·])(?:[A-Z][A-Z0-9]*:)?(?:I|II|III|IV|V)\.[DAP]\d+(?:\.C\d+)?(?![\w·])`. The id set in each Spanish
  proof must equal the one in the English proof.
- **Scope:** don't touch files other than your own.

## Final report (short)

- the element count by kind;
- the 2–3 culminating propositions, with their ids;
- what changes most against the current Constitution, in 3 bullets;
- any internal inconsistency you noticed;
- suggested cross-Part links, written as "II.Px should also rest on <concept/article in another Part>".

## Comparisons

Two finished systems can be compared against yours, the current Constitution (`C:\code\knowledge_structures\chile-constitution\constitucion-ethica.json`) and the 2023 proposal (`C:\code\knowledge_structures\chile-constitution\propuesta 2023\propuesta-ethica.json`). Scholia may compare against either where the 2022 text clearly differs.

The 2022 PDF repeats a running chapter header on every page (e.g. "CAPÍTULO II – DERECHOS FUNDAMENTALES Y GARANTÍAS") and page numbers. Keep quotes clear of them.
