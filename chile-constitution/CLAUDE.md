# chile-constitution/: the Chilean Constitution in the geometric order

This folder sets out the *Constitución Política de la República de Chile* (texto refundido, DS 100 of 2005,
updated to 7 October 2025) as a Spinoza-style deductive system. It uses the same method, schema and viewer as
`../lyra/` and `../energy-2040/`. Read `../lyra/CLAUDE.md` for the element schema, the validation rules and the
viewer. This file covers only what is specific to the Constitution.

## Files

| File | Role |
|---|---|
| `constitucion_actual.pdf` | Original source. Don't edit it. |
| `constitucion.txt` | Text extracted from the PDF with PyMuPDF (UTF-8). It includes footnotes and page numbers. The `source` quotes are checked against this file. |
| `_parts/make_part1.py` … `make_part5.py` | **The source of truth**, one script per Part. Each writes `_parts/partN.json`. |
| `_parts/final.json` | The culminating proposition V.P29. |
| `_parts/es_1.json`, `es_3.json`, `es_4.json`, `es_5.json` | The Spanish version, as `id -> {statement, proof, scholium}`. It was written from the constitutional text per `_parts/SPANISH_BRIEF.md`, not translated from the English. Each Spanish demonstration must cite exactly the same ids as the English one, and the builder checks this. **If you edit an element's English text, edit its Spanish entry too.** |
| `_parts/flags.json` | The red flags, as `id -> {kind: weak\|contradiction, note, note_es, with: [ids]}`. They come from an independent review against the text. |
| `_parts/assemble.py` | Concatenates the Parts, applies the cross-Part `LINKS`, adds the metadata, and writes `constitucion-ethica.json`. |
| `_parts/check_one.py` | Validates Part I together with one other Part on its own: `python _parts/check_one.py part3`. |
| `constitucion-ethica.json` | Generated system: 201 elements, 359 dependencies. Don't hand-edit it. |
| `constitucion-ethica-graph.html` | **Output** (generated). Open it in a browser. |
| `lgse/` | Pilot: the Ley General de Servicios Eléctricos checked against this system, which it imports frozen as Part `CPR`. See `lgse/CLAUDE.md`. |

## Build

```bash
cd chile-constitution
python _parts/make_part2.py               # after editing a Part (repeat for each edited Part)
python _parts/assemble.py                 # merge Parts + cross-Part links
python ../lyra/build_ethica.py constitucion-ethica.json          # validate + build
python ../lyra/build_ethica.py constitucion-ethica.json --check  # validate only
```

## The five Parts

The 15 chapters are grouped into the five Parts the shared builder allows (ids are limited to `I`–`V`):

1. **Of the Foundations of the Institutional Order:** Ch. I–II (Arts. 1–18). Dignity, the common good,
   subsidiarity, sovereignty and its limit in human rights, constitutional supremacy (I.P6), legality and nullity
   (I.P7), probity and publicity, nationality and citizenship, suffrage.
2. **Of Rights and Duties:** Ch. III (Arts. 19–23). The Art. 19 guarantees, the economic public order, property,
   mines and waters, the essential-content clause (II.P29), the actions of protection and amparo (II.P30, II.P31).
3. **Of Government and Congress:** Ch. IV–V (Arts. 24–75). The President, the Ministers, states of exception,
   both chambers, constitutional accusation, the domain of law and its quorums, the legislative process. It
   culminates in the President as co-legislator (III.P32) and accountability without a vote of confidence (III.P33).
4. **Of the Courts and the Autonomous Organs:** Ch. VI–X and XIII. The courts, the Public Prosecutor's Office, the
   Constitutional Court (inapplicability, unconstitutionality, IV.P15 finality), electoral justice, the Comptroller,
   and the Central Bank.
5. **Of Force, Territory and Reform:** Ch. XI, XII, XIV and XV. The armed bodies and their subordination, COSENA,
   regional and communal government, constitutional reform, and the 2020–2023 replacement processes. It ends in
   V.P28 (the Constitution governs its own change) and **V.P29** (the institutional order guarantees itself), whose
   ancestry includes 58 of the other 200 elements.

## How it was built

1. The text was extracted from the PDF.
2. Part I (Ch. I–II) was written first, because every other Part rests on it.
3. Four parallel agents drafted Parts II–V. Each could cite only Part I and its own Part, so the drafts could be
   checked one at a time.
4. The cross-Part dependencies (a later Part resting on an earlier one) were then added centrally in
   `LINKS` in `assemble.py`. Each entry adds parents and one sentence to the demonstration that cites them.
   Parts are in order, so a link may only point to an earlier Part.

The page is bilingual and opens in Spanish (`metadata.default_language`). The EN/ES buttons switch statements,
demonstrations, scholia, flag notes and the interface, and the choice is remembered. The `source` quotes are always
the verbatim Spanish of the Constitution.

## Red flags

There are 14 flags, shown in red in the viewer with a ⚠ in the lists. The "Flagged only" button filters to them.
- **Contradiction** (solid ring; a red dashed line joins the elements in tension). These are tensions in the
  constitutional text itself:
  - Art. 14: ten years vs five years (I.P14).
  - Rights affected only in states of exception (Art. 39), vs the "afectaciones" under Art. 32 No. 21
    (III.P10 / III.P15).
  - Art. 101 police command vs Art. 32 No. 21 (III.P15 / V.P2).
  - Publicity, where only a qualified-quorum law may impose secrecy (Art. 8), vs secret COSENA minutes by majority
    (Art. 107) (I.P8 / V.P5).
  - Congress barred from judicial functions (Art. 76) vs the Senate judging accusations and competence disputes
    (Art. 53) (IV.P1 / III.P20).
- **Weak** (dashed ring). The reconstruction overreaches: the demonstration doesn't follow, a parent is missing, or the
  statement says more than the article. Examples: I.P13.C1, II.P22.C1, II.P30, III.P4, III.P33, V.P23.

Flags that only pointed at factual slips in the scholia have been resolved by correcting the scholium, not by
flagging it. The corrections were the organic-law quorum (Law 21.535, 2023), the "Ministerio encargado de la
Seguridad Pública" wording (2005), hydrocarbons, AFP, and the coverage of protección.

The review also noted a tension between Art. 60 and Art. 61: loss of seat for advocating unconstitutional change, vs
parliamentary inviolability for opinions. No element models Art. 61 yet, so it isn't flagged.
The Constitution decrees rather than argues, so the dependencies are a reconstruction: they make explicit the
principle each provision presupposes or serves.

## Notes on the source text

- **Footnote numbers are glued to words** ("derechos.2", "partes183"), and page numbers interrupt articles. Choose
  quotes that do not span them, or the quote check fails.
- **Art. 14:** the first paragraph, as amended by Law 21.773 (2025), requires ten years of residence for foreigners
  to vote, but the second paragraph still says five (scholium on I.P14).
- **Art. 159** (the 2023 process) has no clause keeping the current Constitution in force on rejection, which Art. 142
  has (scholium on V.P27). Arts. 130–161 stay in the text although both processes are over.
- Some scholia (plebiscite percentages, the 2005 transfer of inapplicability to the Constitutional Court, earlier
  COSENA practice) come from general knowledge, not from the PDF footnotes.
- The weak/contradiction flags are listed under **Red flags** above.
