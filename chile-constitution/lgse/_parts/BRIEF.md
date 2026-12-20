# Brief for the Part drafters (LGSE pilot)

You are drafting one Part of the **Ley General de Servicios Eléctricos** (DFL 4/20.018 of 2006, version of
31-JUL-2026) as a Spinoza-style deductive system, **and** checking each provision against the Constitution of Chile,
which is already formalized and frozen. Four other drafters are working on the other Parts at the same time.

## Read first

1. `../../../lyra/CLAUDE.md`: the element schema and validation rules. Read "Element schema" and "Validation rules".
2. `../CLAUDE.md` (the folder `chile-constitution/lgse/`): the pilot's design and the four verdicts.
3. `cpr_catalog.md` (this folder): every constitutional element, with its id, article and statement in EN/ES. Elements
   tagged `[FLAG …]` are themselves in tension within the Constitution. Keep that in mind if you rely on one.
4. One example of the house style: `../../_parts/make_part2.py` (the first ~120 lines are enough).
5. Your line ranges of `../lgse.txt` (given in your task). Read all of them.

## What you write (only these files; never touch other Parts' files)

- `make_lgse_<N>.py`: **the source of truth**, a Python script that writes the three JSON files below. `<N>` is
  your Part's Roman numeral.
- `lgse_<N>.json`: a list of elements in geometric order (foundations before the propositions that use them).
- `es_<N>.json`: `id -> {statement, proof, scholium}` in Spanish. Write it from the statute's own Spanish, not as a
  word-for-word translation of the English. Each Spanish `proof` must cite exactly the same ids as the English one.
- `verdicts_<N>.json`: `id -> {verdict, note, note_es, against: ["CPR:…"]}` for **every** element that has a `CPR:`
  parent, plus any element where the Constitution is at stake even if it doesn't rest on it.
- Optionally `flags_<N>.json`: `id -> {kind: "weak", note, note_es, with: []}` for your own reconstructions that you
  know overreach.

Validate with `python assemble.py --only <N>` run from `chile-constitution/lgse/`. It must print `validation OK`.
Then delete the `_check_<N>.json` it writes.

## Elements

- Ids: `<N>.Dk` definitions (terms the statute defines or uses as terms of art), `<N>.Ak` axioms (what the statute
  lays down without derivation: the basic rules of its regime), `<N>.Pk` propositions (provisions that follow from
  or apply those rules), `<N>.Pk.Cm` corollaries. Numbering restarts per kind within your Part.
- Fields: `id, part, kind, number, ref, statement, proof, parent, source, narrative: [], scholium?`. `ref` is the
  article, e.g. `"Art. 7°"` or `"Art. 72°-3"`. The English `statement` and `proof` are the base language.
- **Cite only `CPR:` ids and your own Part.** If you need an element of another Part (for instance a definition from
  Art. 225, which Part I owns), say so in your final report as a wished link. Don't invent it.
- **Source quotes:** each `source` is a verbatim substring of `../lgse.txt` (only whitespace and curly quotes are
  normalized). The PDF interleaves margin notes ("Ley 20936", "Art. 1 N° 3", "D.O. 20.07.2016", "LEY 19940") and
  page headers ("DFL 4, ECONOMÍA, (2006)", "Biblioteca del Congreso Nacional…", "página 12 de 222") into the text,
  often glued onto a line. Choose quotes of 6–25 words that don't span one. The check tells you when you got it wrong.
- **Density:** 30–45 elements for your Part, more if the Part is constitutionally dense, fewer for tariff
  mechanics. Prioritize provisions where the Constitution is at stake:
  - property, servitudes and expropriation (Art. 19 No. 24);
  - freedom of economic activity and State business activity (No. 21);
  - non-discrimination by the State in economic matters (No. 22);
  - equality before the law and burdens (Nos. 2 and 20);
  - due process, criminal legality and non-retroactivity (No. 3);
  - the essential-content clause (No. 26);
  - the domain of law and delegation (Arts. 63 and 64), the President's regulatory power (Art. 32 No. 6);
  - jurisdiction exclusive to the courts (Art. 76), versus the Expert Panel and the SEC's sanctions;
  - State liability (Art. 38), publicity (Art. 8), and environmental rights (No. 8).

  Summarize purely technical machinery in a few elements. Don't skip it silently.
- The demonstration names, in prose, why each parent supports the element, and ends with `Q.E.D.`. Every cited id
  must be a parent, and every parent must be cited.

## Verdicts: the point of the pilot

- `compatible`: the constitutional parents authorize the provision and nothing in the catalog cuts against it. The
  note says which authority, in one sentence.
- `tension`: a reasonable reading makes it incompatible. The note states both readings. Proportionality questions,
  and questions about whether a limit reaches the essential content, are always `tension` at most, never a flat
  `conflict`.
- `conflict`: it contradicts a constitutional element on its face. Use this rarely, and quote the clash.
- `formal`: a question of form, such as a matter reserved to law being regulated by decree or by an authority
  resolution, a quorum the provision may have needed (LOC or quorum calificado), or a DFL exceeding its delegation.
  The text alone usually can't settle quorum questions: say what the historia de la ley would have to show.
- `against` lists the `CPR:` ids at stake. For `compatible`, list the authorizing ones.
- **Don't invent facts outside the two texts.** Never invent Constitutional Court case numbers or rulings. If you use
  general knowledge, such as a TC ruling you're confident of, put it in the scholium marked "(general knowledge, not
  verified against a source)".
- **Gaps in the base:** if the constitutional principle you need isn't in the catalog (for example Art. 19 No. 22 or
  Art. 64 may not be modelled), don't cite something nearby instead. List it in your report as a base gap, with the
  article and a one-line statement.

## Your final report (≤ 400 words, plain text)

1. The counts: elements by kind, verdicts by type, and weak flags.
2. Every non-compatible verdict: one line each, with the id, article and the gist.
3. Base gaps: the constitutional articles you needed that aren't in the catalog.
4. Wished cross-Part links: `<your id> needs <what> (probably Part X, Art. Y)`.
5. What was hard, and anything in the statute's text that looked internally inconsistent.
