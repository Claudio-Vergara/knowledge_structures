# lgse/: pilot of a constitutional-compatibility check (LGSE vs the Constitution)

Pilot for the question "what would it take to check all Chilean laws against the Constitution in the geometric
order?". It takes one statute, the **Ley General de Servicios Eléctricos** (DFL 4/20.018 of 2006, Ministerio de
Economía, BCN idNorma 258171), and measures the real cost per law: elements per 1,000 words, constitutional links,
verdict rate, how many verdicts survive review, and the effort spent. The schema, builder and viewer are the shared ones
(`../../lyra/CLAUDE.md`). The Constitution system is `../` (`../CLAUDE.md`).

## Design

- **The Constitution is frozen.** `assemble.py` imports, from `../constitucion-ethica.json`, every constitutional
  element the statute touches plus its whole ancestry, as Part `CPR` with ids prefixed `CPR:`. Never edit
  constitutional elements here. Fix them in `../_parts/` and rebuild both.
- **The statute is Parts I–V** (src `lgse`). Its elements cite constitutional ones as `CPR:II.P29` in `parent`
  and in the demonstration. The statute's own definitions and axioms may rest on `CPR:` elements, because a statute's
  first principles are authorized by the Constitution.
- **The check is a separate layer** (`_parts/verdicts.json`): `id -> {verdict, note, note_es, against: [CPR ids]}`.
  - `compatible`: the provision follows from, or is authorized by, its CPR parents.
  - `tension`: compatible under one reasonable reading, incompatible under another.
  - `conflict`: on its face it contradicts a CPR element.
  - `formal`: a question of form rather than substance, such as quorum (Art. 66), reserva legal (Art. 63) or the
    delegation limits on a DFL (Art. 64).

  Every verdict except `compatible` becomes a red solid ring with a line to `against`. `_parts/flags.json` is only
  for weak reconstructions (dashed ring), as in the Constitution.
- **What the method can't decide:** proportionality, and whether a limit reaches the essential content (Art. 19
  No. 26). A verdict there is `tension` with the competing readings in the note, never `compatible` or `conflict` by
  fiat. Constitutional Court rulings on LGSE provisions, if any, go in the scholium and the note.

## Files

| File | Role |
|---|---|
| `source/DFL-4_05-FEB-2007.pdf` | The official text, as exported from LeyChile (version of 31-JUL-2026, last amended by Law 21.833). Don't edit it. |
| `lgse.txt` | UTF-8 text extracted with PyMuPDF (222 pages, 93.6k words). Margin notes ("Ley 20936", "D.O. …") and page headers are interleaved, so quotes must not span them. The `source` quotes are checked against it. |
| `_parts/parts.json` | The five Parts: `{I: {label, subtitle, label_es, subtitle_es}, …}`. |
| `_parts/BRIEF.md` | The brief given to the Part drafters (schema, verdict rules, report format). |
| `_parts/cpr_catalog.md` | Generated list of the 201 constitutional elements, used by the drafters to cite `CPR:` ids. |
| `_parts/make_lgse_N.py` | **Source of truth**, one per Part (`N` = I…V). Each writes the three files below. |
| `_parts/lgse_N.json` | The Part's elements. |
| `_parts/es_N.json` | Spanish text, `id -> {statement, proof, scholium}`, citing the same ids. |
| `_parts/verdicts_N.json` | The compatibility check (above). |
| `_parts/flags*.json` | Weak reconstructions. |
| `_parts/links.json` | Cross-Part links, `id -> [[ids], sentence_en, sentence_es]`, added centrally after drafting. |
| `_parts/log.json` | Effort log for the pilot: `[{step, who: agent\|human, minutes, tokens}]`. |
| `assemble.py` | Imports the CPR ancestry, merges the Parts, Spanish text and verdicts, writes `lgse-ethica.json`, runs the builder. |
| `metrics.py` | Prints the pilot's measurements. |
| `lgse-ethica.json`, `lgse-ethica-graph.html` | Generated. Don't hand-edit them. |

## Build

```bash
cd chile-constitution/lgse
python assemble.py            # assemble + validate + build the page
python assemble.py --check    # validate only
python assemble.py --only III # validate CPR + one Part (writes the git-ignored _check_III.json)
python metrics.py
```

## Parts

| Part | Títulos | lgse.txt lines | Words |
|---|---|---|---|
| I: Foundations, concessions and permits | I, I bis, II + Art. 225 (definitions) | 1–2181, 11691–11915 | 13.9k + Art. 225 |
| II: Coordination, operation and supply | II bis, IV, VI bis | 2182–3110, 5603–6750, 10852–11485 | 20.3k |
| III: Transmission | III | 3111–5602 | 19.0k |
| IV: Tariffs | V | 6751–10600 | 29.8k |
| V: Expert Panel, penal, miscellaneous, transitory | VI, VII, VIII (except Art. 225), IX | 10601–10851, 11486–11690, 11916–12858 | 10.1k |

## How it was built

1. The text was exported from LeyChile by hand, because the API returned 401, and extracted with PyMuPDF.
2. Five agents drafted the five Parts in parallel. Each could cite only CPR and its own Part (`_parts/BRIEF.md`).
3. 32 cross-Part links (38 edges) were added centrally in `_parts/links.json`. The Expert Panel is in Part V, so its
   summary element (V.P10) cites the provisions in Parts II–IV that send disputes to it, rather than the other way
   round.
4. Two independent reviewers, A (Parts I–II) and B (Parts III–V), examined every verdict
   (`_parts/REVIEW_BRIEF.md`, `_parts/review_A.json`, `review_B.json`). `assemble.py` applies their relabels and adds
   on top of the drafts and keeps `verdict_draft` on the element. One more agent carried the reviewers' text
   corrections into the make scripts.

## Results (from `metrics.py`)

- 284 statute elements (330 words of statute per element), 326 edges to 54 distinct constitutional elements, and 80
  constitutional elements imported with their ancestry.
- Draft verdicts: 83 compatible, 68 tension, 26 formal, 0 conflict. After review: 93 compatible, 68 tension, 20 formal,
  0 conflict.
- Label survival: 83 of 94 non-compatible draft verdicts kept their label (88%), and 82 of 83 compatible ones (99%).
  The reviewers added 4 verdicts on elements the drafters left unjudged.
- Reviewers' positions across Parts:
  - The **Coordinador** may lawfully exist; the problem is its accountability, so its binding powers are `tension`.
  - The **Expert Panel**'s dictamen is jurisdiction in substance, but the Panel is established by law. It is
    `tension` because Art. 211 excludes every recourse, which cannot bar protección or the Supreme Court's
    superintendence.
  - The **public-service charge and the FET levy** are `tension`, as possible tributes.
  - **Reserved ceiling prices** are `formal`: only the qualified quorum can't be checked from the text.
  - **Delegation:** a regulation may individualize what the law fixes, but not decide the substance of a burden or
    right.
  - **Reliquidation announced by law before the supply** is compatible: the Constitution guarantees non-retroactivity
    only in penal matters.
- **Gaps in the constitutional base** that the reviewers confirmed are real: Art. 64 incs. 5–6 (texto refundido),
  Art. 19 No. 23 inc. 2 (qualified-quorum limits on acquiring goods), Art. 19 No. 24 incs. 3–5 (expropriation
  procedure), Art. 35 inc. 2 ("por orden del Presidente"), Art. 19 No. 16 inc. 4 (professions requiring a degree),
  and Art. 77 (organic law of the courts). Nothing has been added to `../_parts/` yet.
- **Defects in the statute** that the reviewers confirmed:
  - Art. 46 refers to a No. 3 of Art. 39 that no longer exists.
  - Art. 47 names two different ministries.
  - "El el Ministerio" appears twice.
  - Arts. 152 and 185 point to Art. 182 for the discount rate, which moved to Art. 182 bis.
  - Art. 186 cites itself.
  - Art. 181 has a stray quote mark.
  - Art. 180-2 reads "deberáI".
  - Art. 157 measures the excess over both the national and medium systems, but charges it only to national-system
    distributors.
  - Art. 29° transitorio cites DFL 1/1982's own numbering.
  - Art. 99 bis's reference to Art. 115 inc. 3 looks shifted by one inciso; this one is unclear.
- Effort (`_parts/log.json`, metered per agent): 1.88M tokens over 9 agent runs (drafting 1.17M, review 0.50M, corrections 0.20M). Wall-clock time from launching the drafters to the final build was about 50 minutes. The lead session's time and tokens were not measured.

## Status

- Complete as a pilot. Open items:
  - The quorum questions (`formal`) need the historia de la ley of Laws 19.940, 20.936, 21.721 and 21.804.
  - The six base gaps could be added to the Constitution system.
