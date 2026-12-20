# Bento — Project Plan

*A geometric-method answering engine anchored in Spinoza's* Ethics

Brief: [`docs/bento.md`](../docs/bento.md)

---

## Overview

Bento takes an open-ended practical-philosophical question, negotiates it down to a
single well-formed proposition, and then either **demonstrates** or **refutes** that
proposition using the smallest sufficient set of elements from the *Ethics* — writing the
result as a `Propositio` / `Demonstratio` in Spinoza's own style. Every accepted result is
persisted and becomes citable in later sessions, so the corpus grows.

The CLI is Python. The division of labour is deliberate: **Claude does the philosophy,
code does the bookkeeping.** Every citation Claude emits is checked against the graph
before the user ever sees it; anything unverifiable is rejected and re-asked, never
displayed.

---

## Findings from the existing project

These are load-bearing for the design, so they are stated before the phases.

| Fact | Consequence for Bento |
|---|---|
| `spinoza-ethics-visualization/ethics.json` holds **420 elements**, each with `id`, `part`, `kind`, `number`, `statement`, `proof`, `parent` | This is Bento's corpus. It is already declared "single source of truth" by that project's README — Bento reads it, does not fork it. |
| `parent` gives **919 edges**; verified: no dangling references, **no cycles** — a clean DAG | The minimality and circularity checks in Stage 4 are pure graph operations on data that already exists. No graph-building work needed. |
| `spinoza-ethics/dependencies.json` holds **443 nodes / 994 edges** — a superset including postulates, lemmas, prefaces, appendices, and the emotion-definitions as a distinct kind | Corpus gap of ~23 primitives (see Phase 0.2). Same ID scheme (`I.P14.C2`), so a merge is mechanical. |
| Whole corpus, statements **and** proofs, is **≈50k tokens** (statements alone ≈17k) | **No retrieval layer, no embeddings, no vector store.** The entire *Ethics* fits in one cached prompt prefix on a 1M-context model. This removes the single largest source of complexity — and the single largest source of wrong answers, since a retrieval miss silently produces a worse proof. |
| `ANTHROPIC_API_KEY` is set; `narrative_modeling/sanitise.py` already uses the `anthropic` Python SDK | Follow that precedent. `pip install anthropic` is needed — it is not present in the active Python 3.14. |

**Decision — corpus:** `ethics.json` as primary, enriched from `dependencies.json` in a
build step. Rationale: a Bento proof and the on-screen graph should cite the same node
set, and `ethics.json` is the only file carrying proof prose *and* parents together.

---

## Architecture

```
bento/
  corpus/
    build_corpus.py        # ethics.json (+dependencies.json) -> corpus.json, once and on change
    corpus.json            # generated: 420+ elements, id-keyed, with content hash
  bento/
    cli.py                 # entry point, the 6-stage session loop
    corpus.py              # load, index, render-for-prompt, graph ops (ancestors, topo order)
    stages.py              # S1..S6, one function each
    llm.py                 # Anthropic client, cached prefix, structured-output calls
    schemas.py             # pydantic models = the data contracts
    validate.py            # citation + acyclicity + minimality checks (no LLM)
    render.py              # Spinozan text output for the terminal / markdown
    store.py               # read/write propositions.json
  propositions.json        # the growing body of Bento results
  transcripts/             # one .json per session, for audit and replay
  tests/
    fixtures/              # recorded API responses -> offline tests, zero API cost
  README.md
```

### The six stages

| Stage | Brief step | Who does it | Output |
|---|---|---|---|
| S1 Intake | 1 | code | raw question string |
| S2 Clarify | 2 | LLM (structured) → user picks | `Clarification[]` with chosen options |
| S3 Formulate | 3 | LLM (structured) → user approves | `CandidateProposition` |
| S4 Adjudicate | 4 | LLM (structured) + **code validation** | `Adjudication` — verdict + premise set + proof skeleton |
| S5 Demonstrate | 5 | LLM (prose, streamed) | `Demonstration` text |
| S6 Persist | 6 | code | appended record in `propositions.json` |

Each stage is a pure function `(state, client) -> state`. The session state is
serialisable, so a session can be resumed, replayed from a transcript, or driven
non-interactively in tests.

---

## Phase 0 — Foundation

### 0.1 Scaffold

Create the package layout above; `pyproject.toml` with `anthropic`, `pydantic`, and
`rich` (terminal formatting only). Pin `anthropic>=1.0`. Add `bento/README.md` and a
`CLAUDE.md` pointing at this plan, per the convention in `ethics-credibility`.

### 0.2 Corpus build

`build_corpus.py` reads `../spinoza-ethics-visualization/ethics.json`, and merges in from
`../spinoza-ethics/dependencies.json` any node id absent from the first (postulates,
lemmas, prefaces, appendices — these are cited by Spinoza and must be citable by Bento).
Emits `corpus.json`:

```json
{
  "meta": { "source": "...", "element_count": 443, "edge_count": 994,
            "corpus_hash": "sha256:...", "built": "2026-09-30" },
  "elements": [ { "id": "I.P14.C2", "part": "I", "kind": "corollary",
                  "statement": "...", "proof": "...", "parent": ["I.P14"] } ]
}
```

`corpus_hash` is stamped into every stored proposition, so a result can always be traced
to the corpus version it was proved against.

**Verification:** the build asserts DAG-ness, zero dangling parents, and id uniqueness —
it fails loudly rather than producing a subtly broken corpus.

### 0.3 Graph utilities (`corpus.py`)

Pure functions, no API: `ancestors(id)`, `is_primitive(id)`, `topo_rank(id)`,
`render_element(id, mode)`. `topo_rank` is computed once at load from the DAG and is what
makes the circularity check in Phase 3 a single integer comparison.

**Deliverable:** `corpus.json` + `corpus.py` + unit tests. No API calls in this phase.

---

## Phase 1 — LLM layer and the cached prefix

### 1.1 Client and model

`claude-opus-5`, adaptive thinking (`thinking={"type": "adaptive"}`), `max_tokens=16000`
non-streaming / `64000` streamed. Credentials resolve from the environment — never
hardcoded.

### 1.2 The cached prefix — the central cost decision

Every call in a session shares one frozen system prefix:

1. Bento's standing instructions (role, the geometric method, citation rules)
2. **The whole corpus**, rendered deterministically: every element as
   `[id] (kind) statement` plus, for demonstrated elements, the proof prose
3. The accepted Bento propositions from `propositions.json`, under a `B.` id prefix

with `cache_control: {"type": "ephemeral", "ttl": "1h"}` on the last block.

The prefix must be **byte-stable within a session** — no timestamps, no unsorted
`json.dumps`, no varying tool set. Everything volatile (the question, the choices, the
candidate proposition) goes in `messages`, after the breakpoint.

Expected: ~50–55k tokens written to cache on the first call of a session, then roughly a
90% discount on every subsequent call. A full 6-stage session is roughly 5–7 calls.
`usage.cache_read_input_tokens == 0` on a second call is treated as a bug, not a cost
detail — Phase 1 ships an assertion for it.

**Two corpus renderings** are built, selected per stage:

- `statements` (~17k tokens) — S2, S3, where only the claims matter
- `full` (~50k tokens) — S4, S5, where the proof prose is the evidence

They are separate cache entries; a session that reaches S4 pays both. If cost matters more
than fidelity, `full` alone can serve every stage at one cache entry — a config flag, not a
rewrite.

### 1.3 Structured outputs

Every non-prose stage uses `client.messages.parse(..., output_format=Model)` with a
pydantic model from `schemas.py`. Prose (S5) is an ordinary streamed call.

**Deliverable:** `llm.py`, `schemas.py`, and one smoke test that round-trips a trivial
structured call and asserts a cache hit on the second.

---

## Phase 2 — Stages 1–3: question to proposition

### 2.1 Clarification (S2)

One call. The model returns 1–4 clarification questions, each with 2–4 **mutually
exclusive, concretely worded alternatives** plus a recommended default:

```python
class Option(BaseModel):
    label: str          # "A legal duty to price at regulated cost"
    implication: str    # what choosing this commits the proposition to

class Clarification(BaseModel):
    question: str       # "What is meant by 'to regulate'?"
    term: str           # the term being fixed: "to regulate"
    options: list[Option]
    recommended: int    # index of the default
```

The brief asks for alternatives rather than open prompts, so the CLI renders numbered
choices; free text is accepted as an escape hatch and fed back as an option.

The instruction that earns its place here: each option must be stated so that it could be
**substituted into the proposition verbatim** — vague options produce vague propositions
and unprovable results three stages later.

### 2.2 Formulation and approval (S3)

One call, taking the question plus the resolved terms. Returns:

```python
class CandidateProposition(BaseModel):
    statement: str                # the proposition, in Spinoza's declarative register
    glossary: dict[str, str]      # each introduced term -> its definition
    bridge_terms: list[str]       # modern terms mapped onto Ethics vocabulary
    bridge_notes: dict[str, str]  # "natural monopoly" -> the mapping + the ids it leans on
```

`bridge_terms` is the honest part of the design. "Natural monopoly" is not in the
*Ethics*; the proposition can only be adjudicated once it has been re-expressed in terms
the *Ethics* does contain (modes, conatus, the multitude, right as power). Making that
mapping an explicit, user-visible, user-editable field is what keeps Bento from quietly
answering a different question than the one asked.

The CLI presents the proposition, the glossary and the bridge, and takes
**approve / edit / restart**. Edit loops back to a re-formulation call with the user's
note. This is the approval gate the brief specifies — nothing reaches Stage 4 unapproved.

**Deliverable:** stages S1–S3 working end-to-end against the live API, transcripted.

---

## Phase 3 — Stage 4: adjudication *(the core of the system)*

### 3.1 What the model returns

```python
class ProofStep(BaseModel):
    n: int
    claim: str            # what this step establishes
    cites: list[str]      # element ids used by THIS step

class Adjudication(BaseModel):
    verdict: Literal["proved", "refuted", "underdetermined"]
    premises: list[str]           # element ids, the claimed-minimal set
    steps: list[ProofStep]        # the skeleton, in order
    alternative: str | None       # required when verdict != "proved"
    rationale: str
```

The corpus is in the cached prefix, so the model sees every element and is asked for the
*smallest* sufficient set — with the explicit instruction that an unnecessary citation is
an error of the same kind as a missing one.

### 3.2 What code checks — and this is not optional

`validate.py`, no API calls:

| Check | Rule | On failure |
|---|---|---|
| **Existence** | every id in `premises` and every `cites` entry exists in `corpus.json` | reject, re-ask with the offending ids named |
| **Coverage** | `premises` equals the union of all `steps[].cites` | prune unused premises; re-ask if a step cites outside `premises` |
| **Acyclicity** | no step cites an element whose `topo_rank` exceeds the rank of what the step establishes, where that element is itself in the corpus | reject — catches a proof leaning on a later proposition to prove an earlier one |
| **Groundedness** | each cited element is primitive, or its `parent` closure reaches primitives | annotate with closure depth; report, do not reject |
| **Provenance** | citations to `B.`-prefixed Bento propositions are flagged separately and their premise sets expanded transitively | shown to the user as a distinct dependency tier |

Re-ask is bounded to **2 attempts**; a third failure surfaces the raw output with the
validation report rather than a fabricated proof. A hallucinated citation that reaches the
user is the worst failure this system can have — it looks exactly like a real one.

### 3.3 Minimality reduction

Validation prunes premises no step cites. Genuine logical minimality — "is premise *p*
removable?" — is a separate, opt-in `--minimise` pass: for each premise, one call asking
whether the skeleton survives its removal, accepting the reduction only on an affirmative
with a rewritten skeleton that re-passes 3.2. Costs *k* extra calls for *k* premises, so
it is off by default and reported when used.

### 3.4 Refutation and alternatives

On `refuted` or `underdetermined`, the brief requires offering an alternative form that
*will* prove — including the flat negation. The model returns it in `alternative`; the
CLI presents it, and on acceptance Stage 4 runs **once** more against it. One re-run, not
a loop: a system that keeps reformulating until something proves is a system that always
proves something.

### 3.5 Adversarial pass (`--challenge`)

An optional second call, with a fresh `messages` array over the same cached prefix, that
argues *against* the adjudication: which step is weakest, which citation is being read
more strongly than Spinoza states it. Its output is attached to the record as
`challenge`, not merged into the proof. LLMs are charitable to their own reasoning; this
is the cheapest available correction, and it reuses the cache.

**Deliverable:** `stages.py::adjudicate` + `validate.py` + unit tests driven entirely from
fixtures — the validator is pure and must be testable without spending a cent.

---

## Phase 4 — Stage 5: the demonstration

One streamed call. Input: the approved proposition, the validated premise set, the
skeleton, and the full text of every cited element (already in the prefix).

Output format, fixed by the renderer rather than by the model's whim:

```
PROP. XIV. <the proposition>

Proof.— <prose, each move citing (Pt. I., Prop. xi.) in Spinoza's own citation style>
 Q.E.D.

Note.— <where the bridge terms were used, and what they were mapped to>
```

Two constraints worth stating in the prompt, because both fail silently otherwise:

- **Cite only from the validated premise set.** A proof that introduces a new citation in
  prose has escaped validation; the renderer scans the prose for id-shaped citations and
  flags any not in the set.
- **Elwes's register**, not modern paraphrase — the corpus is the Elwes translation, and
  the output should be indistinguishable in voice from the text it cites.

The `Note.` is where intellectual honesty lives: it states plainly which modern terms were
carried across and on what basis, so the reader can reject the bridge without having to
reverse-engineer it.

**Deliverable:** `render.py` + S5, producing terminal output and a markdown export.

---

## Phase 5 — Stage 6: persistence and accumulation

### 5.1 `propositions.json`

```json
{
  "meta": { "version": 1, "corpus_hash": "sha256:...", "count": 3 },
  "propositions": [{
    "id": "B.1",
    "created": "2026-09-30T11:04:22Z",
    "model": "claude-opus-5",
    "corpus_hash": "sha256:...",
    "question": "Should the state regulate natural monopolies?",
    "clarifications": [ { "term": "to regulate", "chosen": "...", "options": ["..."] } ],
    "statement": "...",
    "glossary": { "natural monopoly": "..." },
    "bridge_terms": ["natural monopoly", "the state"],
    "verdict": "proved",
    "premises": ["I.P29", "IV.P37", "IV.P37.N2"],
    "steps": [ { "n": 1, "claim": "...", "cites": ["I.P29"] } ],
    "demonstration": "PROP. ... Q.E.D.",
    "challenge": null,
    "status": "accepted",
    "depends_on_bento": []
  }]
}
```

### 5.2 Citing Bento's own results

Brief step 6 requires later sessions to draw on stored propositions. Three rules keep that
from degrading into a hall of mirrors:

1. **Only `status: "accepted"`** propositions enter the prefix. The user accepts or
   discards at the end of each session; discarded results stay in the file, marked, and
   are never cited.
2. **`B.` prefix, always visibly distinct.** Bento results are never presented as
   Spinoza's. The renderer marks them differently in the terminal and in exported markdown.
3. **`depends_on_bento` is transitive and displayed.** A proof resting on `B.2` which
   rests on `B.1` shows a derivation depth of 2. Depth is capped (default 3, configurable)
   — beyond that, the chain is too far from the text to be worth the name.

### 5.3 Corpus drift

If `corpus_hash` has changed since a proposition was stored, it is loaded but marked
`stale` and excluded from the prefix until re-verified by `bento reverify B.n`, which
re-runs Stage 4's validation (not the LLM) against the new corpus.

**Deliverable:** `store.py`, `bento list|show|export|reverify`.

---

## Phase 6 — CLI, tests, documentation

### 6.1 Commands

```
bento ask ["question"]            # the interactive 6-stage session; prompts if omitted
bento ask --challenge             # adversarial pass in S4
bento ask --minimise              # true minimality reduction in S4 (costs k extra calls)
bento list                        # stored propositions, verdict, depth, staleness
bento show B.3                    # full record
bento export [--format md]        # a Bento "supplement" to the Ethics, in order
bento reverify [B.3|--all]        # re-validate citations against the current corpus
bento replay transcripts/x.json   # re-run a session offline from a transcript
```

### 6.2 Testing

- **Pure-function tests** (no API): corpus build, graph ops, every check in `validate.py`,
  the store. These are the tests that matter most and they cost nothing to run.
- **Fixture tests**: recorded API responses in `tests/fixtures/`, replayed through the
  stage functions. Locks the stage contracts without an API key.
- **Live smoke test**, opt-in via env var: one end-to-end session on a known question,
  asserting only structural properties (valid citations, verdict present, cache hit on
  call 2) — never asserting the philosophical content, which is not deterministic.
- **Golden questions**, run by hand: a handful where the Spinozan answer is not in doubt
  ("Is everything that happens necessary?" should ground in I.P29 / I.P33). These
  calibrate whether Bento is reasoning or flattering.

### 6.3 Documentation

`bento/README.md` — what it is, setup, the six stages, the citation guarantee, and a
worked example. The claim that every citation is machine-checked is the thing a reader
most needs, and most needs to be able to verify.

---

## Sequencing

```
Phase 0 (corpus + graph, no API)
    └── Phase 1 (LLM layer, cached prefix)
            ├── Phase 2 (S1–S3: question -> proposition)
            │       └── Phase 3 (S4: adjudication + validation)   <- the hard part
            │               ├── Phase 4 (S5: demonstration)
            │               └── Phase 5 (S6: persistence)
            └── Phase 6 (CLI, tests, docs)  — runs alongside from Phase 2 onward
```

Phase 3 is where the project succeeds or fails. Phases 0–2 are scaffolding for it and
Phases 4–5 are presentation of it.

---

## Effort estimate

| Phase | Effort |
|---|---|
| 0 Corpus + graph utilities | 1 session |
| 1 LLM layer + cached prefix | 1 session |
| 2 Stages 1–3 | 1–2 sessions |
| 3 Stage 4 + validation | 2–3 sessions |
| 4 Stage 5 + renderer | 1 session |
| 5 Persistence + accumulation | 1 session |
| 6 CLI polish, tests, docs | 1–2 sessions |

**Running cost:** ~50–55k cached input tokens per session plus 5–7 calls. At Claude Opus 5
rates that is roughly $0.30–0.60 for a full session with cache hits, more on the first call
of a cold session. `--minimise` adds one call per premise.

---

## Risks

| Risk | Mitigation |
|---|---|
| **Hallucinated citations** — the failure that most resembles success | Phase 3.2 validates every id against the corpus before display; bounded re-ask; hard stop rather than a fabricated proof |
| **The model proves whatever it is handed** (charity bias) | `refuted` and `underdetermined` are first-class verdicts; one re-run only on alternatives; `--challenge` adversarial pass; golden questions with known answers |
| **Bridge terms smuggle in the conclusion** — "natural monopoly" defined so the answer follows | Bridge mapping is an explicit, user-visible, user-editable field, approved before adjudication and restated in the `Note.` |
| **Recursive self-citation** of Bento's own results | `B.` prefix, accepted-only, transitive depth displayed and capped |
| **Silent cache invalidation** turns a $0.40 session into a $3 one | Byte-stable prefix by construction; assert `cache_read_input_tokens > 0` on call 2 |
| **Corpus drift** invalidates stored proofs | `corpus_hash` on every record; stale records excluded until `reverify` |
| **Output reads as modern paraphrase, not Spinoza** | Elwes register instruction, citation style enforced, prose scanned for out-of-set citations |
| Corpus gap (postulates, lemmas, appendices absent from `ethics.json`) | Phase 0.2 merge from `dependencies.json`; build asserts the union is a DAG |

---

## Open questions

1. **Scope of the corpus.** Merge in the ~23 primitives from `dependencies.json`
   (postulates, lemmas, prefaces, appendices), or stay strictly on the 420 elements the
   visualization shows? The plan assumes the merge.
2. **`--challenge` by default?** It roughly doubles the S4 cost and materially improves
   honesty. The plan leaves it opt-in.
3. **Second language.** `ethics_es.json` exists in the visualization project. Out of scope
   here; straightforward to add later as a rendering choice, since ids are shared.
