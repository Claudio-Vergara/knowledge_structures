# Brief for the independent reviewers (LGSE pilot)

Five drafters formalized the Ley General de Servicios Eléctricos (DFL 4/2006) and gave each provision a
constitutional-compatibility verdict. You didn't draft any of it. Your job is to test their work adversarially
against the two texts. The share of verdicts that survive your review is the main number this pilot reports, so be
strict and be fair: don't confirm to be agreeable, and don't overturn to look thorough.

## Read first

- `../CLAUDE.md` (the `lgse/` folder): the design and the four verdicts (compatible, tension, conflict, formal).
- `BRIEF.md`: the rules the drafters followed.
- `cpr_catalog.md`: the 201 constitutional elements. `../../constitucion.txt` is the constitutional text itself.
- `../lgse.txt`: the statute, current to 31-JUL-2026.
- Your Parts: `lgse_<N>.json`, `es_<N>.json` and `verdicts_<N>.json`. `links.json` holds the cross-Part links.

## What to check

1. **Every non-`compatible` verdict.** Is the constitutional problem real, read against the constitutional text
   itself and not only the catalog's paraphrase? Is the label right? Remember that proportionality and essential
   content are `tension` at most. Is `against` the right set of ids? Does the note describe the statute accurately?
2. **A sample of the `compatible` verdicts:** at least one in three, and every one touching property, sanctions,
   jurisdiction, taxes or publicity. Did the drafter miss a problem?
3. **Unjudged elements** (no verdict): is there a constitutional question the drafter didn't see?
4. **Consistency across Parts.** The same question has to get the same answer everywhere it comes up:
   - What is the Coordinador's legal nature?
   - Is the Expert Panel's dictamen jurisdiction (Art. 76)?
   - Are the public-service charge and the FET levy tributes?
   - When is a value reserved in a separate act (Art. 8) acceptable?
   - Can an exempt resolution or a regulation fill in a matter reserved to law?

   Give one reasoned position on each, and say which verdicts it moves.
5. **The drafters' factual claims** about the statute. Check each claim on your Parts against `lgse.txt`, such as a
   stale cross-reference, an annotation to a law, or an internal inconsistency. Mark each one confirmed or not.
6. **The base gaps the drafters reported.** Is the constitutional rule really missing from the catalog, or is it
   there under another id?

Don't invent facts. If something needs the historia de la ley or a Constitutional Court ruling to settle, say so.
Don't cite a case unless you're certain of it, and mark it "(general knowledge, unverified)".

## Output (the only file you write)

`review_<A|B>.json`:

```json
{
 "verdicts": {"<id>": {"action": "keep|relabel|drop|add", "from": "tension", "to": "compatible",
                       "against": ["CPR:…"], "reason": "…", "reason_es": "…"}},
 "cross_cutting": {"coordinador": "…", "panel": "…", "charges": "…", "reserved_acts": "…", "delegation": "…"},
 "facts": [{"claim": "…", "where": "Art. …", "status": "confirmed|refuted|unclear", "evidence": "short quote"}],
 "base_gaps": [{"article": "Art. …", "status": "real|covered_by <id>", "statement": "…"}],
 "other": ["errors in statements, quotes or demonstrations worth fixing"]
}
```

- Give an entry for **every** verdict you examined, including `keep`, so that coverage can be counted.
- Use `add` for an unjudged element that needs a verdict.
- Don't edit any other file.

Finish with a report of at most 300 words: the counts by action, the three most important corrections, and your
cross-cutting positions in one line each.
