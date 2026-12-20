# Checking a statute against the Constitution in the geometric order: the LGSE pilot

*10 December 2026*

## Summary

We took one Chilean statute, the **Ley General de Servicios Eléctricos** (DFL 4/20.018 of 2006, as amended to 31 July
2026), and checked it against the Constitution with the method we had already used to formalize the Constitution.
The statute was set out as a deductive system. Each of its provisions was tied to the constitutional elements that
authorize or limit it. Each was then given a verdict, and the verdicts were reviewed independently.

- **No provision contradicts the Constitution on its face.** Of the statute's 284 elements, 93 are compatible, 68
  are in **tension** (incompatible under one reasonable reading) and 20 raise a **formal** question (quorum,
  reserva legal, delegation). The other 103 raise no constitutional question.
- **The risk is concentrated.** Most of the 88 non-compatible verdicts fall on five institutions:
  - the burdens on property (servitudes, open access, efficient-firm valuation);
  - the Coordinador, a body outside the State that gives binding orders to private companies;
  - the Expert Panel, whose decisions admit no recourse;
  - charges that may be taxes in disguise;
  - matters reserved to law that are left to regulations and exempt resolutions.
- **The verdicts held up under review.** Two reviewers who had drafted nothing examined all 177 draft verdicts:
  - 88% of the non-compatible labels survived unchanged, and 99% of the compatible ones.
  - The reviewers corrected one misreading of the statute and refuted three factual claims.
  - They added four verdicts the drafters had missed.
- **Side findings:**
  - About ten drafting defects in the statute, such as dangling cross-references, an article that cites itself,
    two ministries named for one power, and typos.
  - Six provisions missing from our formalization of the Constitution.
- **Cost:** 1.88 million tokens, about 20 tokens per word of statute, and about 50 minutes of wall-clock time with the
  work in parallel.
- **What it means for the whole corpus:** the machine side is feasible. The bottleneck is the human judgment the
  verdicts call for, about one question per 1,000 words of statute.

## 1. The question

The Constitution has already been set out as a deductive system: 201 elements, each grounded in a verbatim quote and
linked to the principles it rests on (`../constitucion-ethica.json`). The question was **how much it would take to
check every law in force against it with the same method**. Rather than guess, we ran a pilot on one statute and
measured it.

The LGSE was chosen because it is long (93.6k words, more than the Constitution's 78k), heavily amended (the latest
amendment is Law 21.833 of 2026), and heavy in constitutional questions: property, economic freedom, prices fixed by
authority, sanctions, and a body that settles disputes outside the courts.

## 2. Method

### 2.1 The Constitution is a fixed base

The constitutional system is imported unchanged and treated as the axioms. Every constitutional element the statute
touches is brought in with its whole ancestry, as a separate Part (`CPR`, ids such as `CPR:II.P25`). The pilot never
edits it: a provision that is missing from the base is reported as a gap, never patched locally.

### 2.2 The statute as a deductive system

The statute's 12 Títulos were grouped into five Parts of similar size:

| Part | Títulos | Words |
|---|---|---|
| I: Foundations, concessions and permits | I, I bis, II, plus the Art. 225 definitions | 13.9k |
| II: Coordination, operation and supply | II bis, IV, VI bis | 20.3k |
| III: Transmission | III | 19.0k |
| IV: Tariffs | V | 29.8k |
| V: Expert Panel, penalties, miscellaneous, transitory | VI, VII, VIII, IX | 10.1k |

The element types follow the Constitution system:
- **Definitions:** terms the statute defines or uses as terms of art.
- **Axioms:** the basic rules of each regime, which the statute lays down without derivation.
- **Propositions and corollaries:** the provisions that apply those rules.

Every element must pass four checks:
- it carries a verbatim quote from the statute, checked mechanically against the text;
- its demonstration cites exactly its parents, no more and no fewer;
- every parent appears earlier in the file, which keeps the graph acyclic;
- where a provision is authorized or limited by the Constitution, it rests on the constitutional element that does
  so, and the demonstration says why.

### 2.3 The compatibility verdicts

The check sits apart from the formalization, as one verdict per element where the Constitution is at stake:

| Verdict | Meaning |
|---|---|
| `compatible` | The constitutional parents authorize the provision, and nothing cuts against it. |
| `tension` | A reasonable reading makes it incompatible. The note states both readings. |
| `conflict` | It contradicts a constitutional element on its face. |
| `formal` | A question of form: a matter reserved to law left to a decree or resolution, a quorum the provision may have needed, or a delegation exceeded. |

One rule matters most. **Proportionality questions, and questions about whether a limit reaches the essential
content of a right (Art. 19 No. 26), are `tension` at most.** The method can show that a provision touches a
guarantee and lay out the competing readings. It can't decide how much is too much; that is a court's judgment.
Drafters were also forbidden to invent Constitutional Court rulings.

### 2.4 How the work was organized

1. **Extraction.** The official text was exported from LeyChile and extracted with PyMuPDF. LeyChile's API refused
   automated download, so the export was done by hand. The BCN margin notes ("Ley 20936", "D.O. …") are interleaved
   with the text, so quotes had to avoid them.
2. **Drafting.** Five agents drafted the five Parts in parallel. Each could cite only the Constitution and its own
   Part, so each draft could be validated on its own. All worked from one brief (`_parts/BRIEF.md`).
3. **Cross-Part links.** 32 links (38 edges) were then added centrally, always pointing to an earlier Part. For
   example, Part II's coordinated companies rest on Part I's definition of the Coordinador. The Expert Panel is in the
   last Part, so its summary element cites the provisions in Parts II–IV that send disputes to it.
4. **Independent review.** Two agents that had drafted nothing examined every verdict, one for Parts I–II and one for
   Parts III–V (`_parts/REVIEW_BRIEF.md`). They tested each verdict against the text of both the statute and the
   Constitution, and looked for problems in unjudged elements. They checked the drafters' factual claims about the
   statute. They also had to give one position on each question that recurs across Parts. Their decisions (keep,
   relabel, drop, add) are applied on top of the drafts, and the draft label is kept so that survival can be measured.
5. **Corrections.** A fifth agent carried the reviewers' text corrections into the source scripts: wrong notes, a
   misread statement, and facts mis-stated in scholia.
6. **Validation and build.** The shared builder validates the combined system (364 elements, 770 dependencies) and
   renders the interactive page `lgse-ethica-graph.html`.

## 3. Findings

### 3.1 Verdicts

| Part | Elements | Compatible | Tension | Formal | No question |
|---|---|---|---|---|---|
| I: Foundations, concessions | 69 | 26 | 14 | 1 | 28 |
| II: Coordination, supply | 58 | 13 | 23 | 7 | 15 |
| III: Transmission | 53 | 19 | 10 | 3 | 21 |
| IV: Tariffs | 58 | 19 | 9 | 4 | 26 |
| V: Panel, penalties, transitory | 46 | 16 | 12 | 5 | 13 |
| **Total** | **284** | **93** | **68** | **20** | **103** |

Part II stands out: three out of four of its judged elements are non-compatible. It is the part that gives a body
outside the State binding powers over private property and activity.

The constitutional elements most often at stake in the non-compatible verdicts:

| Constitutional element | Times at stake |
|---|---|
| II.P25: only the law regulates the acquisition, use and disposal of property, and limits on it come from its social function (Art. 19 No. 24) | 37 |
| II.P29: laws that regulate rights may not affect their essential content (Art. 19 No. 26) | 21 |
| IV.A1: jurisdiction belongs exclusively to the courts established by law (Art. 76) | 14 |
| II.P21: taxes and public burdens are equally distributed (Art. 19 No. 20) | 12 |
| II.P22: freedom to carry on any economic activity (Art. 19 No. 21) | 12 |
| II.P23: the State may not discriminate arbitrarily in economic matters (Art. 19 No. 22) | 10 |
| III.D4: the domain of law (Art. 63) | 10 |

### 3.2 Where the tensions are

**Property and its burdens** (Arts. 14, 52–57, 69–70, 79, 87–88, 94–98, 102–103, 182–183)
- **Electric servitudes.** Art. 14 lets concessionaires impose servitudes on third parties' land. One reading makes
  them limitations from the social function of property. The other makes them partial expropriations without the
  constitutional procedure.
- **Specific burdens:**
  - owners may contest only the price, not the route or the need (Art. 27 ter);
  - large hydro plants may impose servitudes on homes (Art. 54);
  - the servitude holder may clear obstructions itself, at the owner's cost (Art. 57);
  - the transit indemnity is capped (Arts. 69–70);
  - a declared route corridor burdens land, uncompensated, for up to seven years (Art. 94).
- **Open access to private lines** (Arts. 79, 87, 88; 72°-5). Private dedicated lines can be opened to third parties
  or moved into regulated segments.
- **Efficient-firm valuation** (Arts. 103, 182–183). Transmission and distribution assets are paid at the value of a
  model firm, not at actual cost. This is the essential-content question.

**The Coordinador** (Arts. 72°-1 to 72°-21, 212°-1 to 212°-14)
- It is a public-law corporation outside the State Administration. It issues binding instructions to private owners,
  sets payments among them, and is financed by a charge on every user.
- Both reviewers concluded that **a law may create it**: Art. 65 inc. 4 No. 2 contemplates autonomous services. The
  tension lies in its accountability: it sits outside Art. 38 State liability and outside the Comptroller.

**The Expert Panel** (Arts. 208–212)
- Its dictamen binds the parties, and "no procederá ninguna clase de recursos, jurisdiccionales o administrativos".
  The Minister can declare a dictamen inapplicable, and the Panel is not under the Supreme Court's superintendence.
- The reviewers' common position: the dictamen is **jurisdiction in substance**. The Panel is established by law, so
  Art. 76 is not breached on its face. The tension is the exclusion of every recourse, which cannot bar the recurso de
  protección (Art. 20) or the Supreme Court's superintendence (Art. 82).
- Eight non-compatible verdicts across Parts II–V depend on this question.

**Charges that may be tributes**
- The **public-service charge** (Art. 212°-13) funds the Coordinador, the Panel and the route studies.
- The **tariff-stabilization (FET) levy** (Art. 212°-14) is the strongest case: if a court classified it as a tribute,
  it would need presidential initiative and equal distribution.
- The 0.4 UTM charge for missing the renewables quota (Art. 150 bis) is a compliance price, a sanction or an
  earmarked tribute, depending on the reading.

**Matters reserved to law, filled by lower norms.** Examples:
- binding technical norms issued by exempt resolution of the CNE (Art. 72°-19);
- requirements for entering the activity left to "los demás requisitos que establezca el reglamento" (Art. 72°-17);
- open access to private industrial networks, imposed in one sentence with its limits left to regulation
  (Art. 180-2);
- a statutory threshold that a Superintendency norm may replace (13° transitorio).

The reviewers' line: a regulation may apply or individualize what the law fixes, but not decide the substance of a
burden or right.

**Sanctions and penalties** (Arts. 213–216, 223)
- The penalty rises with the harm caused, which is presumed liability unless at least negligence is required.
- A distributor's agent who over-suspends supply faces only a fine, while a private person faces prison.
- There is a residual fine for "toda infracción" with no conduct described.
- Some sanctioned conduct is defined in regulations and technical norms ("leyes en blanco").

**Cross-subsidies** (Arts. 157, 191)
- The discount for generation-intensive communes and the cap on residential tariffs are paid by other regulated
  customers, chosen by location or consumption. Free customers pay nothing.

### 3.3 Questions the text can't settle

The 20 formal verdicts are the part of the check closest to pure logic: they turn on whether a procedure was
followed. Most turn on a **quorum** that the statute's text can't show:
- the 8%/40% caps on owning transmission, which are limits on acquiring property and need a qualified-quorum law
  (Art. 19 No. 23);
- the ceiling prices kept in reserved acts, where secrecy needs a qualified-quorum law (Art. 8);
- the tax exemption for net billing, which needs presidential initiative (Art. 65).

Each needs the *historia de la ley* of the amending law: Laws 19.940, 20.936, 20.571, 21.721 and 21.804. This is the
cheapest next step, and it is mechanical.

### 3.4 Positions the reviewers fixed across Parts

The same question must get the same answer wherever it comes up. The review settled five such questions and moved
verdicts to match:

| Question | Position | Effect |
|---|---|---|
| Coordinador | A law may create it; its binding powers are `tension` for lack of accountability. | II.P38 to compatible; II.P6 added as tension. |
| Expert Panel | Jurisdiction in substance, established by law; `tension` because all recourse is excluded. | Every Panel verdict is tension. |
| Charges | Public-service charge and FET levy are `tension`; the FET levy is the stronger tax case. | — |
| Reserved acts | Lawful on an Art. 8 ground, set by law and temporary; only the quorum is open, so `formal`. | All four stay formal. |
| Reliquidation | A reliquidation the law announced before the supply affects no acquired right. The Constitution guarantees non-retroactivity only in penal matters. | IV.P21.C1 and V.P33 to compatible; V.P29 keeps only the 2002 freeze of servitude values. |

### 3.5 Defects found in the statute

Checking every article against every other turned up drafting defects. Each was confirmed by a reviewer against the
text:
- **Art. 46** refers to "la causal del N° 3 del artículo 39", but Art. 39 now has only Nos. 1 and 2.
- **Art. 47** gives the authorization to the Ministry of Energy in inciso 1, but inciso 4 still says "Ministerio de
  Economía, Fomento y Reconstrucción". The text also has "El el Ministerio" twice.
- **Arts. 152 and 185** say the discount rate is in Art. 182; it moved to Art. 182 bis in 2019.
- **Art. 186** cites "Arts. 182, 183 y 186", referring to itself; it means 185.
- **Art. 181** has a stray quote mark, and **Art. 180-2** reads "deberáI".
- **Art. 157** measures a distributor's excess against the national and medium systems together, but only
  national-system distributors absorb it.
- **Art. 29° transitorio** cites DFL 1/1982's own numbering and is spent.
- **Art. 133**, an article on supply tenders, received Law 21.806's customer-service rule.
- **Art. 99 bis** refers to "el inciso tercero del artículo 115°". The reference looks shifted by one inciso, but this
  remains unconfirmed.

A full check of the corpus would produce a list like this for every law, at no extra cost. It may be the most
immediately useful output.

### 3.6 Gaps in the constitutional base

The reviewers confirmed six constitutional provisions that the Constitution system doesn't model and that the statute
needs:

| Article | Content | Needed for |
|---|---|---|
| Art. 64 incs. 5–6 | The President fixes texts refundidos without altering their sense | The validity of the DFL itself |
| Art. 19 No. 23 inc. 2 | A qualified-quorum law may limit the acquisition of goods | The transmission ownership caps |
| Art. 19 No. 24 incs. 3–5 | Expropriation procedure: judicial claim, payment, provisional possession | Every servitude verdict |
| Art. 35 inc. 2 | Decrees signed "por orden del Presidente" | Tariff and concession decrees |
| Art. 19 No. 16 inc. 4 | The law sets which professions need a degree | Installer licensing |
| Art. 77 | An organic constitutional law organizes the courts | The Panel, if it is a court |

The first gap shows why the base matters. The drafter of Part I judged the DFL's validity doubtful, because Art. 64
bars delegating matters of constitutional guarantees. The reviewer reversed this: Art. 64 inc. 5 gives the President
the power to fix texts refundidos directly, with no delegation. The drafter erred because that clause was missing from
the base. A check is only as good as its axioms, and **every statute checked will expose gaps in the base**. Adding
the gaps once serves every later check.

## 4. How reliable is the method?

**Survival under review:**
- Non-compatible draft verdicts: 94 of 94 examined, 83 kept their label (88%).
- Compatible draft verdicts: 83 of 83 examined, 82 kept their label (99%).
- Verdicts added on unjudged elements: 4.

The labels are stable. The reasoning around them was less so: the reviewers listed 24 corrections to notes,
statements and the sets of constitutional ids at stake. The errors they caught were of four kinds:
- **A misreading of the statute.** IV.P22 said the regulation sets how far back short-term tariff reliquidations
  reach. Art. 171 inc. 3 fixes the span in the law itself.
- **Factual slips in scholia.** The penal Título VII was described as new in 2026, but the Law 21.833 margin note
  belongs to a neighbouring article. The DFL was said to need a delegating law, which was refuted.
- **Inconsistency between Parts.** Retroactive reliquidation was compatible in Part III and tension in Part IV, on
  the same mechanism.
- **Gaps in the base,** which led a drafter to the wrong verdict (§3.6).

**No `conflict` verdicts.** This is a property of the method, not proof that the statute is sound. A statute in force
for 40 years and amended many times rarely contains a facial contradiction. What it contains are readings: the same
words are compatible on one reading and not on another. The method finds these and lays the readings out. It doesn't
choose between them. Any check of the full corpus will mostly produce `tension` and `formal`, not answers.

**What the method can't do:**
- **Weigh proportionality** or decide whether a limit reaches a right's essential content.
- **Read case law.** Constitutional Court rulings on LGSE provisions, if any, are not in the base. A provision the
  court has already upheld will still show as `tension`.
- **Read legislative history,** so it can't settle quorum or initiative questions.
- **Overcome contradictions in the base itself.** Where a verdict rests on a constitutional element already in tension
  within the Constitution, the verdict inherits that tension. For example, the Art. 76 vs Art. 53 tension bears on the
  Panel.

## 5. Cost, and what it implies for the corpus

### 5.1 Measured

| Step | Agent runs | Tokens | Minutes (per run, summed) |
|---|---|---|---|
| Drafting (5 Parts in parallel) | 5 | 1,168,862 | 55.7 |
| Independent review | 2 | 502,632 | 19.3 |
| Corrections | 1 | 204,925 | 18.9 |
| **Total** | **8** | **1,876,419** | **93.9** |

- In wall-clock time, from launching the drafters to the final build, this took about 50 minutes.
- The lead session's tokens and time were not metered, and they are not included in the table.
- The human time spent exporting the text was not measured.

### 5.2 Per word of statute

| Measure | Value |
|---|---|
| Words per element | 330 |
| Tokens per word | about 20 |
| Non-compatible verdicts per 1,000 words | 0.94 |
| Defects in the statute per 10,000 words | about 1 |

### 5.3 Extrapolation (estimate, not measured)

The size of Chilean law in force has not been measured here. Our earlier working estimate is **10–50 million words** of
statutory text in force. At the pilot's rates, a full check would take:
- **Machine:** about 0.2–1 billion tokens.
- **Human:** about 9,000–47,000 tension and formal questions for a lawyer to weigh.

The second figure is the real cost of checking the whole corpus.

Two adjustments, both untested:
- **The LGSE is probably above average.** It regulates heavily and burdens property. Most laws in force are short, and
  many are spent (pensions by grace, naming laws, one-off appropriations), so they would raise far fewer questions.
- **A triage pass would cut the cost.** First tag each article with the constitutional elements it touches. Then
  formalize deeply only the laws with hits. That should cut the machine cost by an order of magnitude, and it would
  leave the human cost unchanged.

## 6. Recommendations

1. **Add the six gaps to the constitutional base.** Each later check depends on it, and it is a one-time cost.
2. **Pull the *historia de la ley*** of Laws 19.940, 20.936, 20.571, 21.721 and 21.804. This settles the 20 formal
   verdicts.
3. **Run a second pilot on a quieter statute.** That tests whether the rate of about one question per 1,000 words
   holds. A labour or civil-procedure statute would be a good contrast.
4. **Add Constitutional Court case law as a second source of axioms.** Without it, a provision the court has already
   upheld still shows as `tension`.
5. **Send the defect list (§3.5)** to whoever maintains the consolidated text. It is a useful by-product in its own
   right.

## Reproducing

```bash
cd chile-constitution/lgse
python _parts/make_lgse_I.py      # … through make_lgse_V.py, after editing a Part
python assemble.py                # import the constitutional base, merge, apply the review, validate, build the page
python metrics.py                 # the measurements in §4–5
```

| File | Contents |
|---|---|
| `lgse-ethica-graph.html` | The interactive page. Red rings mark non-compatible verdicts, linked to the constitutional elements at stake. |
| `_parts/verdicts_*.json` | The drafters' verdicts. |
| `_parts/review_A.json`, `review_B.json` | The reviews, including the fact checks and the base gaps. |
| `_parts/log.json` | The effort log. |
| `CLAUDE.md` | The design and the file layout. |
