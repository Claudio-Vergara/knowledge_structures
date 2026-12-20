# Brief: write the Spanish version of the geometric-order Chilean Constitution

The Constitution is a Spanish text. The English statements and demonstrations in the system were reworded from it.
Your job is to write the Spanish version **from the constitutional text, not as a translation of the English**.

- Input: `C:\code\knowledge_structures\chile-constitution\constitucion-ethica.json`, its `elements` array. Each
  element has `id`, `ref` (the article), `statement`, `proof` (may be null), optional `scholium`, and `source` (a short
  verbatim Spanish quote from the Constitution).
- The text: `C:\code\knowledge_structures\chile-constitution\constitucion.txt`. For each element, read the article
  in `ref`.

## What to write

A JSON object keyed by element id, covering only your slice:
```json
{"I.D1": {"statement": "...", "proof": null}, "I.P1": {"statement": "...", "proof": "...", "scholium": "..."}}
```
- Include `proof` (null if the English one is null). Include `scholium` only if the element has one.
- Write the file as UTF-8 with `ensure_ascii=False`. A small Python script is the easiest way to write it.

### `statement`

Say what the English statement says, with the same scope and no more or less, but **in the Constitution's own
words wherever possible**. Lift its phrasing and terms from the article, adapted to a single sentence or two.
Use Spinoza's register:
- Definitions: "Por X entiendo …".
- Corollaries: "De ahí que …" or "Por tanto, …".

### `proof`

The same demonstration, written in Spanish. It must make the same argument from the same premises. Corollaries say
"Se sigue de I.P4 …". Keep "Q.E.D." as it is.

### `scholium`

The same note, in Spanish.

## Hard rule: citations

Each Spanish `proof` must cite **exactly the same element ids** as the English proof, written identically (e.g.
`(I.P6)`, `II.P29`, `III.P18.C1`). Never add, drop or alter an id. Don't write any other text that looks like an id
(Roman numeral + "." + D/A/P + number).

After writing, check every element with this regex on both languages and compare the sets of ids:
`(?<![\w:·])(?:[A-Z][A-Z0-9]*:)?(?:I|II|III|IV|V)\.[DAP]\d+(?:\.C\d+)?(?![\w·])`

Also check that every id in your slice is present. Fix any mismatch before you finish.

## Style

- Formal Chilean constitutional Spanish.
- Use the Constitution's terms, never paraphrase them: órganos del Estado, bien común, grupos intermedios, probidad,
  recurso de protección, amparo, toma de razón, decreto con fuerza de ley, decreto de insistencia, acusación
  constitucional, estados de excepción constitucional, ley orgánica constitucional, ley de quórum calificado,
  pena aflictiva, and so on.
- Article references take the form "art. 19 N° 24". Keep law numbers, dates and figures unchanged.
