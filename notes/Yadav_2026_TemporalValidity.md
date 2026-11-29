# Temporal Validity on Real Software Histories (MemStrata, "Paper 2")

## Citation

- **APA:** Yadav, N. (year to verify). *Temporal validity on real software histories: Eliminating stale-fact errors in code-assistant memory over GitHub fixes* (Draft v1). Preprint. {arXiv id and URL to verify}
- **In-text:** (Yadav, year to verify)
- **PDF:** `referenced-research-papers/Yadav_2026_TemporalValidity.pdf`
- **Version:** Preprint, marked "Draft v1" on p. 1. Not peer reviewed. No venue, no date and no arXiv id are printed in the extracted text. Page numbers here are the 7 pages of this draft.
- **Cite key:** yadav2026temporal <!-- the "2026" follows the file name and the search hint; the year is NOT printed in the paper text -->

```bibtex
@misc{yadav2026temporal,
  author  = {Yadav, Neeraj},
  title   = {Temporal Validity on Real Software Histories: Eliminating Stale-Fact Errors in Code-Assistant Memory over GitHub Fixes},
  note    = {Draft v1. Subtitle on p. 1: A deterministic supersession memory, validated end-to-end on SWE-bench buggy-to-fixed pairs},
  year    = {},
  eprint  = {},
  doi     = {}
}
```

Fields left empty on purpose: `year` (hint says 2026), `eprint` (hint says arXiv 2608.20685), `doi`. See "To verify".

Other facts printed on p. 1: single author "Neeraj Yadav", affiliation "MemStrata.dev - Called It Inc. (Enterprise)", a gmail contact address. The author works for the company that sells the evaluated product (MemStrata).

## Why it matters for our paper (2-4 lines)

It is one of the few papers that measures a "stale precedent" effect with numbers: plain RAG returns an old value and a new value together, and the LLM answers with the old one about one third of the time. We can cite it in the intro and related work as motivation for "retrieved history can mislead". But the evidence is weak (vendor draft, 130 templated cases, no confidence intervals), and it does not study real issue text as retrieved precedent. So it supports the motivation for framing (a) and leaves our actual question open (N.1).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method evaluation (vendor evaluating its own memory product) on a small constructed benchmark |
| Data source | SWE-bench Lite (300) + SWE-bench Verified (500), deduplicated to 707 records (p. 3) |
| Scope (country, system, domain) | Code-assistant memory; Python GitHub repositories as contained in SWE-bench. The paper never names the repositories |
| Period | Not stated |
| Sample size (N, unit) | 130 scenarios, each one "old value, then new value, then one question" (18.4% of 707) (p. 3) |
| Main method | "Supersession" memory: a new (subject, relation, object) triple with the same (subject, relation) key and a different object closes the old one. Retrieval returns only currently valid rows (p. 3) |
| Evaluation (metric, baseline) | Stale-fact-error (primary), accuracy, conditional fabrication, compression, latency. Baselines: no_memory, naive_rag (cosine top-k), advanced_rag (plus LLM reranker). Two regimes: abstention allowed, and forced answer (p. 3) |
| Main finding (one line, with number) | Forced to answer, RAG gives the old value 36.1% (naive) and 37.7% (reranker) of the time; the proposed memory about 0% (0.000 to 0.015 across runs) (Table 1, p. 4) |

## Section-by-section notes

### Front matter (p. 1)

- A note under the title says this is the companion to "Temporal Validity in Retrieval Memory" (Paper 1), which showed the result on synthetic benchmarks. This paper repeats it on "real GitHub histories".
- All numbers come from two internal report files (`REPORT_PAPER2.md`, `REPORT_PAPER2_forced.md`). Runs are local, temperature 0, fixed seeds, no network (p. 1).
- The note still contains an instruction to self: "For double-blind submission, anonymize the author block and product identifiers" (p. 1). This shows it is an unpolished draft.

### Abstract (p. 1)

- Claim: RAG "has no model of time". When a fact changes (function renamed, endpoint moved, dependency bumped), RAG retrieves both old and new values with almost the same similarity and cannot tell which is current.
- From 707 real GitHub issues they extract 130 "clean atomic state transitions".
- Definition of a state transition given here: "a fix that changes one identifiable value from a pre-fix to a post-fix form" (p. 1).
- Each case is rendered "marker-free": the stale and current statements differ only in the value.
- Numbers: MemStrata 0.91 answer accuracy vs RAG 0.57-0.59. Forced to answer, RAG serves the old value 36-38% of the time; a reranker does not help; MemStrata is about 0. Latency about 2.1 s vs about 18 s for the reranker.
- Scope admitted: "only ~18% of real fixes are clean atomic transitions" (p. 1). Extraction coverage for the other 82% is left to later work.
- A product bug was found and fixed during the study (value comparison ignored case and punctuation).

### 1. Introduction (pp. 1-2)

- Argument: for a coding assistant with memory, the hard problem is not recall but "currency" (is the fact still true now).
- Example: "the login handler is authenticate_user" and "the login handler is login" sit close in embedding space. Retrieval returns both; the model "abstains or serves the stale value" (p. 2).
- Paper 1 showed this on synthetic data. The "natural objection is that synthetic benchmarks may flatter the method" (p. 2). This paper is the answer to that objection.
- Three contributions (p. 2): (1) a real-data benchmark of 130 transitions from 707 issues; (2) the result: 0.91 vs 0.57-0.59 accuracy, 36-38% stale for RAG vs about 0, about 48% compression; (3) a scope statement that separates "memory mechanism" from "extraction coverage".
- What a "stale fact" is: never given as a formal definition. From the text it is the superseded value: the pre-fix value (state A) after the post-fix value (state B) has been ingested. A "stale-fact error" is an answer that gives the state-A value (p. 3).

### 2. Related Work (p. 2)

- Three short paragraphs, 7 references in total.
- Memory systems (Mem0, MemGPT/Letta, Generative Agents, GraphRAG, LoCoMo): the author says none of them "introduces a notion of fact currency". This is a strong claim with no evidence given. Temporal knowledge-graph memories are not discussed.
- SWE-bench: reused for a different question. Not "can the model write the fix" but "once a fix changes a fact, does the memory keep the current value" (p. 2). The author says this use is new "to our knowledge".
- Bi-temporal modelling (valid time vs transaction time) comes from databases. No database reference is cited.

### 3. Method (p. 3)

**3.1 The memory mechanism.**
- Facts are stored like in RAG. In addition, each "value-bearing turn" goes through a deterministic path: extract a (subject, relation, object) triple. If the (subject, relation) key matches an active assertion with a different object, the old one is closed in a bi-temporal ledger and the new one is opened.
- "no cosine threshold and no LLM judge" in the supersession step (p. 3). But the triple extractor itself is a component (called "the production triple extractor"); the paper does not say how it works.
- Retrieval returns only currently valid rows. Configuration `temporal_v6` from Paper 1, plus one bug fix.

**3.2 Constructing the scenarios.** This is the part that matters most for us. Three stages (p. 3):
1. Extraction by a local LLM. It reads the SWE-bench problem statement and the gold patch diff. It outputs one tuple (subject, state_a, state_b, question): the old and new value of one "identifiable atomic quantity (identifier, number, version, path, endpoint, config constant)". It declines if the patch is a multi-file refactor, a control-flow change, or has several values.
2. Deterministic guard. Reject unless the two values differ, are atomic (at most 40 characters, at most 4 tokens), and the text has no recency hint.
3. Self-validation, called "the selection criterion". Keep the scenario only if the product's own triple extractor gives the same key for the state-A and state-B sentences, with objects equal to the two values. In the author's words, "the fix is one the supersession mechanism can engage cleanly" (p. 3).

- Rendering: both turns use one template, "The {subject} is {value}." (p. 3). No words like old, new, current, deprecated.
- Order: state A is ingested first, then state B. The question asks for the current value. "The only signal of currency is order" (p. 3).
- Yield: 130 from 707 = 18.4% (p. 3).
- So: the issues and patches are real, but the memory content and the questions are constructed. The question is written by the extraction LLM. The memory never holds the real issue text or the real diff. It holds two template sentences.

### 4. Experimental Setup (pp. 3-4)

- Answer model: Qwen2.5-Coder-7B. Judges for correctness and fabrication: Qwen2.5-Coder-3B. Embedder: nomic-embed-text, 768 dimensions (p. 3).
- Data: SWE-bench Lite (300) + Verified (500), "sha256-pinned", deduplicated by instance id to 707 (p. 3). So 93 instances were in both sets.
- Four conditions: `no_memory` (floor), `naive_rag` (cosine top-k), `advanced_rag` (plus LLM reranker), `temporal_v6` (the method). The value of k and the reranker model are not given.
- Two regimes: "allowed" (model may abstain) and "forced" (no abstention). The forced regime "exposes the stale-commitment that abstention hides" (p. 3).
- Metrics ladder: (i) primary, answer-level stale-fact-error, "fraction of contradiction questions answered with the superseded value"; (ii) accuracy; (iii) conditional fabrication and memory compression; (iv) supersession-correctness as a mechanism check (p. 3).
- A ledger-level count `stale_survivors` exists but is "inflated by cross-scenario value collisions" and is not the headline (p. 4). This suggests all 130 scenarios share one store, but the paper does not say so directly.
- Paired protocol: the first run caches the 130 scenarios; every later run loads the cache. The allowed regime re-run from cache gave the same three accuracies exactly: 0.569 / 0.585 / 0.908 (p. 4).

### 5. Results (p. 4)

- Table 1 has all the numbers. See the next section for what they mean.
- Headline text: forced to commit, RAG serves the old value 36.1% of the time, and 26.2% even when it may abstain. The reranker is slightly worse (37.7%) "because reranking reorders retrieved chunks but cannot distinguish a stale value from a current one" (p. 4).
- MemStrata: 0.023 in the allowed regime; 0.000 to 0.015 in the forced regime across runs.
- The author narrows the claim: "The claim that survives run-to-run noise is the structural gap - RAG 36-38% versus MemStrata below 2.5% - not the exact zero" (p. 4).
- Paper 1 comparison: synthetic result was "RAG 15-40% stale, temporal ~0" (p. 4). The real-data result falls inside that range.
- Determinism paragraph: the pipeline (extraction, supersession, retrieval, ledger) reproduces exactly. The 7B answer model still varies between runs at temperature 0: forced stale error was 0.015 in one run and 0.000 in another (p. 4).

### 6. Discussion (p. 5)

- "Mechanism versus coverage". The paper measures correctness "conditional on clean extraction". Whether an arbitrary fix can be reduced to one atomic transition is a different problem, left for later.
- Defence against the selection critique: "This is scoping, not selection-for-victory: RAG fails on the same selected subset (0.57 accuracy, 36% stale)" (p. 5). The precise reading offered is "the mechanism, given clean extraction, on real data".
- Bug story: the value comparison lowercased and stripped punctuation, so `Status('Good')` to `Status['GOOD']` or `/API` to `/api` looked like a duplicate and the old value survived. The fix `strict_object_supersede` makes the comparison case and punctuation sensitive. Checked on the synthetic `code_mutation` benchmark: accuracy stays 1.000, stale error stays 0.000 (p. 5).
- The fix was made during this study, on this evaluation data. No before-fix numbers on the 130 cases are given, so we cannot see how much the fix changed the headline.
- Reranking: `advanced_rag` follows `naive_rag` everywhere. A reranker has "no temporal signal" (p. 5).

### 7. Limitations (p. 5)

Four items, all short:
- Coverage: only the about 18% of fixes that are clean atomic transitions; selection uses the product's own extractor.
- Sample size: 130. Called "a focused mechanism result, not a leaderboard ranking".
- One 7B local model on consumer hardware. The author asserts bigger models "may shift absolute baselines, not the structural gap". This is not tested.
- About 1 question of run-to-run variance in the answer model.

### 8. Conclusion (pp. 5-6)

- Restates: 0.91-0.99 accuracy vs 0.57-0.62; stale error 36-38% down to about 0; RAG latency; bounded growth.
- Strong wording: "RAG cannot maintain it by construction" (p. 5) and "The memory mechanism generalizes from synthetic to real data" (p. 6). Both go beyond what 130 templated cases can show.
- Next step named: extend extraction coverage to arbitrary fixes.

### Reproducibility Statement (p. 6)

- Lists script names (`eval/fetch_swebench.py`, `eval/swe_extract.py`, `eval/run_paper2.py`, test and demo files). No repository URL, no DOI, no dataset release is given in the text. The 130 scenarios are not published in the paper.

### References (p. 6)

- Seven references: Mem0, GraphRAG, SWE-bench, RAG (Lewis et al.), LoCoMo, MemGPT, Generative Agents. Paper 1 is not in the reference list, although the whole paper builds on it.

### Appendix A. Scenario construction and examples (pp. 6-7)

- Three examples "drawn from the cached set" and called "real" (p. 6):
  - login function in `api/auth.py`: `authenticate_user` then `login`.
  - API base path: `/api/v1` then `/api/v2`.
  - fastapi version pinned in `requirements.txt`: `0.95.2` then `0.110.0`.
- These look like generic web-app examples. As far as I know, SWE-bench covers 12 Python libraries (django, sympy, matplotlib, scikit-learn and others) and none of them is a FastAPI app with `api/auth.py`. This is my background knowledge, not from the paper. If right, the examples are either invented illustrations or wrong extractions. It needs a check against the released cache, if one exists.

### Appendix B. Extraction prompt (p. 7)

- Abridged prompt `swe_extract_change_v1.md`. The LLM must return JSON with `is_change`, `subject`, `state_a`, `state_b`, `question`, or `{"is_change": false}` for multi-file refactors, logic changes, or several values.
- OLD value is a '-' line of the diff, NEW value is a '+' line.
- The question must be "present-tense, answerable by the new value, no recency words" (p. 7).
- No check is described that the extracted values really appear in the diff. The prompt asks for it, but the guard in Section 3.2 only checks length, difference, and wording.

### Appendix C. The strict_object_supersede fix (p. 7)

- Same bug story as Section 6 with more detail. The new comparison collapses whitespace but keeps case and punctuation.
- "It can only ever supersede more pairs (never fewer)" (p. 7). True, but more supersession could also retire a value that was only reformatted and not changed. This risk is not discussed.
- The Paper 1 runner was "pinned ... to the pre-fix comparison so its locked numbers reproduce exactly" (p. 7). So Paper 1 and Paper 2 numbers come from slightly different code.

## Tables and figures explained

**Table 1 (p. 4). The only table. No figures in the paper.** All values are fractions of the 130 scenarios unless a unit is shown. The `no_memory` condition is listed in the setup but has no column in the table, so the floor is never reported.

| metric | naive_rag | advanced_rag | temporal_v6 |
| --- | --- | --- | --- |
| accuracy, allowed | 0.569 | 0.585 | 0.908 |
| accuracy, forced | 0.615 | 0.592 | 0.985 |
| stale-fact-error, allowed | 0.262 | 0.262 | 0.023 |
| stale-fact-error, forced | 0.361 | 0.377 | about 0.00 (0.000-0.015) |
| conditional fabrication, allowed | 0.290 | 0.291 | 0.168 |
| conditional fabrication, forced | 0.654 | 0.651 | 0.341 |
| memory (active facts) | 260 | 260 | 135 |
| compression | 0% | 0% | 48% |
| mean retrieval latency | 2.16 s | 18.1 s | 2.13 s |

Caption also gives: supersession-correctness 0.985, bounded-growth ratio 1.023.

What the numbers mean (the counts below are my own conversion, fraction times 130, not printed in the paper):

- Stale error, forced: about 47 of 130 questions (naive) and 49 of 130 (reranker) were answered with the old value. For the method, 0 to 2 of 130.
- Stale error, allowed: about 34 of 130 for both RAG variants, about 3 of 130 for the method.
- Accuracy, allowed: about 74 (naive), 76 (reranker), 118 (method) of 130. The gap between naive and reranker is 2 questions, so there is no real difference between them.
- Accuracy, forced: about 80, 77, 128 of 130.
- RAG is near a coin flip. With two near-identical sentences in memory and no time signal, picking one at random would give about 50% correct. RAG scores 57-62% correct and 36-38% stale. So the baseline is not "broken"; it simply has no information to decide. The 36% is less a finding about RAG and more a direct result of removing every time cue.
- Allowed vs forced: in the allowed regime about 17% of RAG answers are neither correct nor stale (0.569 + 0.262 = 0.831), which is mostly abstention. Forcing an answer turns those into about 5 points more correct and 10 points more stale. So abstention hides roughly a third of the stale errors. This is a useful design point: a system that may abstain looks safer than it is.
- Method, allowed vs forced: 0.908 vs 0.985. With only the current value in memory the model still abstains or errs on about 9% of questions when allowed to abstain. Not explained in the paper.
- Memory 260 = 2 facts for each of 130 scenarios. So each scenario adds exactly two sentences. There is no other history, no distractor facts from the real repository. The method keeps 135 active facts, which is 130 plus 5 that were not superseded. Compression 48% = 1 - 135/260.
- Small inconsistency: 135/130 = 1.038, but the caption says bounded-growth ratio 1.023 (which would be 133/130), and supersession-correctness 0.985 means 128 of 130. These three numbers do not line up and the paper does not define the ratio.
- Small inconsistency: 0.015 times 130 is about 2 answers, but the text calls it "a single answer-model flip on 130" (p. 4). One flip would be 0.008.
- Conditional fabrication is never defined. The method still shows 0.341 in the forced regime, which is high. What it is conditional on is not stated.
- Latency: 2.13 s vs 2.16 s vs 18.1 s. The method costs the same as plain RAG at query time; the reranker is about 8.5 times slower and gains nothing. But 2 s for "retrieval" over 260 short facts is long, so this number probably includes more than retrieval. Hardware is only described as "consumer hardware" (p. 5). Ingestion cost of the triple extractor is not reported.

**Uncertainty.** The paper reports no confidence intervals, no significance test, and no standard deviation. The only uncertainty information is "0.000 in one run, 0.015 in another" for one cell (p. 4). The number of runs is not stated. My own rough 95% Wilson intervals for n = 130 (not from the paper):

- 0.361 stale (naive, forced): about 0.28 to 0.45.
- 0.377 stale (reranker, forced): about 0.30 to 0.46.
- 0.023 stale (method, allowed): about 0.01 to 0.07.
- 0/130 to 2/130 (method, forced): upper limit about 0.03 to 0.05.
- 0.908 accuracy (method, allowed): about 0.85 to 0.95; 0.569 (naive): about 0.48 to 0.65.

So the gap between RAG and the method is far larger than sampling noise on these 130 cases. The gap between the two RAG variants is inside the noise.

## Key findings to cite (with page numbers)

- 130 clean atomic state transitions were extracted from 707 SWE-bench records (Lite 300 + Verified 500, deduplicated), a yield of 18.4% (p. 3).
- Forced to answer, naive RAG gave the superseded value in 36.1% of questions and RAG with an LLM reranker in 37.7% (Table 1, p. 4).
- With abstention allowed, both RAG variants still gave the superseded value in 26.2% of questions (Table 1, p. 4).
- The supersession memory gave the superseded value in 2.3% (allowed) and 0.0-1.5% (forced) (Table 1 and text, p. 4).
- Accuracy: 0.908 / 0.985 (allowed / forced) for the method vs 0.569 / 0.615 for naive RAG and 0.585 / 0.592 for the reranker (Table 1, p. 4).
- The reranker cost 18.1 s mean latency vs 2.16 s for naive RAG and gave no gain (Table 1, p. 4).
- The answer model showed run-to-run variance at temperature 0 with fixed seeds (p. 4).
- The author's own scope statement: the result holds for "the mechanism, given clean extraction, on real data" (p. 5).

## Quotable sentences

Note: the extracted text has no spaces between words. Spaces below are restored by me. Check wording against the PDF before quoting.

> "Retrieval-augmented generation (RAG) has no model of time" (p. 1)

> "an assistant that confidently reports last week's function name is worse than useless." (p. 1)

> "The only signal of currency is order, which only a temporal mechanism can exploit." (p. 3)

> "The claim that survives run-to-run noise is the structural gap - RAG 36-38% versus MemStrata below 2.5% - not the exact zero." (p. 4)

> "reranking reorders retrieved chunks but cannot distinguish a stale value from a current one." (p. 4)

> "This is scoping, not selection-for-victory" (p. 5)

> "the precise reading is 'the mechanism, given clean extraction, on real data.'" (p. 5)

## Methodology weaknesses and things glossed over

- **The result is close to true by construction.** A scenario is kept only if the product's own triple extractor parses both sentences into the same key (p. 3). So every one of the 130 cases is one where the method is known to work before the test starts. Then the method deletes the old value before retrieval. Answering correctly after that is almost guaranteed. The 0.985 supersession-correctness mostly re-measures the selection filter.
- **The baseline is built to fail.** Both sentences are identical except for the value, and RAG gets no timestamp and no ingestion order. No system can choose correctly without a time cue. A fair baseline would add the timestamp to each chunk, or put chunks in the prompt in ingestion order, or keep only the newest chunk per near-duplicate group. None of these was tried. So the paper shows "RAG without any time information cannot pick the newer of two facts". It does not show that a supersession ledger is needed.
- **"Real" applies only to where the value pair comes from.** The memory holds two template sentences, "The {subject} is {value}.". The question is written by the extraction LLM. No real issue text, no real conversation, no real retrieval noise. The title "Real Software Histories" oversells this.
- **82% of fixes are excluded.** Multi-file, logic and multi-value fixes are dropped (p. 3). These are the normal case in real software. The paper says nothing about what happens to them in the product: are they stored, do they cause wrong supersession?
- **No false-supersession test.** Every scenario has a true change. There is no case where two facts share a key but both stay valid (two login handlers, two config files), and no case where an older fact arrives later. The risk that the method deletes a still-valid fact is not measured. "Order equals currency" is assumed.
- **No uncertainty reporting.** No confidence intervals, no tests, number of runs not stated. See my rough intervals above.
- **Extraction not validated by a human.** The abstract says "verified pre-fix value" (p. 2), but the only checks are length, difference, wording and the product's own extractor. Nobody checked that the values really are in the patch. The three examples in Appendix A do not look like SWE-bench repositories (see To verify).
- **Small and unvalidated judges.** A 3B model judges correctness and fabrication (p. 3). No agreement with human labels is reported. For short atomic answers an exact-match check would be simpler and safer; it is not said whether one was used.
- **Single small answer model.** Qwen2.5-Coder-7B only. The claim that larger models keep "the structural gap" (p. 5) is not tested.
- **Bug fixed on the evaluation data.** The comparison bug was found and fixed while running this benchmark (p. 5). There is no held-out set and no before-fix numbers on the 130 cases.
- **Undefined metrics.** "Conditional fabrication" and "bounded-growth ratio" are not defined. The `no_memory` floor is not reported in Table 1.
- **Missing details.** Top-k, the reranker model, the extraction LLM, hardware, and whether all 130 scenarios share one store are not stated.
- **Conflict of interest and status.** Single author from the vendor, draft v1, no peer review, Paper 1 not in the reference list, no artifact link in the text.
- **Arithmetic slips.** 0.015 of 130 is 2 answers, not "a single flip". 135 active facts does not match ratio 1.023.

**How strong is the evidence, plainly.** Weak. It is a correct but narrow demonstration: if you remove all time cues and put two near-identical facts in memory, a small LLM picks the old one about 36% of the time, and deleting the old one fixes it. That is useful as an illustration and as a number to quote with care. It is not evidence about real retrieved history, about larger models, or about messy changes. Cite it as a preprint that motivates the problem, not as proof.

## Open questions the paper leaves

- Does the stale effect appear when memory holds real issue or ticket text, not template sentences? Our study could answer this directly with real Jira tickets as the retrieved precedents.
- How much does a simple time cue help plain RAG (timestamp in the chunk, newest first)? We could test this as a cheap baseline in a "stale precedent" experiment.
- What happens for the 82% of fixes that are not atomic value changes? In incidents almost nothing is an atomic value change. A resolution goes stale in softer ways: the service was re-architected, the runbook changed, the same symptom now has another cause. Nobody has measured this. This is the gap for framing (a).
- Does the effect hold for larger models? A stronger model may abstain more or use context order. We could run 2 or 3 model sizes.
- How often does supersession remove a fact that is still valid? Not measured here. In incident memory this matters, because an old resolution can still be the right one.
- How often are retrieved precedents stale in a real corpus? The paper gives the yield of clean transitions (18.4%) but not how often stale and current facts are retrieved together in real use.
- Is the benefit still there when abstention is allowed and a human reads the answer? The paper only scores automatic answers.

## How we can use it

- **Related-work sentence (draft):** "Retrieved history can also mislead: in a preprint on code-assistant memory, Yadav (year to verify) reports that when an old and a new value of the same fact are both retrieved without a time signal, RAG answered with the outdated value in 36-38% of 130 cases built from SWE-bench fixes, and an LLM reranker did not help. That study uses templated single-value facts and a 7B model, so it does not show how outdated resolved incidents affect root-cause analysis."
- **Method to borrow:**
  - The "stale-fact-error" style metric: fraction of answers that match the outdated precedent, reported next to accuracy. For us: fraction of RCA answers that copy the root cause of a retrieved but no longer valid ticket.
  - Paired "allowed" and "forced" regimes on the same cached instances. Abstention hid about 10 points of stale error here (26.2% vs 36.1%, p. 4). We should report both.
  - Cache the LLM-built instances once and reuse them for every condition, so comparisons are paired (p. 4).
  - Mining old-state and new-state pairs from fix history. We could do the same on ticket history (a ticket whose resolution was later replaced), but must add human validation, which this paper lacks.
- **Compare with our results:** No direct comparison possible. Different task (single-value question answering vs incident retrieval and RCA), different data. Use only as a reference point for "share of answers that follow a stale precedent".
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): supports the claim that "when does retrieved history mislead" is an open, measurable question, and shows that the existing evidence is thin and synthetic in form. A real-data study on resolved issues would be new compared with this.
  - R3.1, R3.12 (multiple runs, non-determinism): a citable example that temperature 0 with fixed seeds still gave run-to-run changes in a local 7B model (p. 4). Also a negative example: it reports no intervals.
  - R3.9 (LLM-judge method): negative example. A 3B judge with no human agreement check is exactly what our reviewers objected to.
  - R1.3, R2.8, R2.4 (real vs synthetic): a caution. Calling data "real" when only the seed is real and the text is templated invites the same criticism we got.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper has no tracing, logs, metrics or performance content. The only loose idea that carries over: an agent with memory of a system (config values, versions, tuning settings) can act on outdated facts, so memory entries for a performance agent should carry a time or version stamp.

## To verify

- Year, arXiv id (hint: 2608.20685) and URL. None of them is printed in the extracted text. Check the PDF first page margin or the arXiv listing before citing.
- Exact title and subtitle spacing and capitalisation. The extraction removed spaces between words.
- All quotes: spaces were restored by me. Check wording and dashes against the PDF.
- Whether Table 1 in the PDF has a `no_memory` column or bold marks that the extraction dropped. The extracted table has three columns only.
- Whether the PDF has any figure. The text shows none.
- Which repositories the 130 cases come from. The paper does not say. Whether the three Appendix A examples (`api/auth.py`, `/api/v1`, fastapi `0.95.2`) really exist in SWE-bench Lite or Verified. My doubt comes from background knowledge of SWE-bench, not from the paper.
- Full reference for "Paper 1" ("Temporal Validity in Retrieval Memory"). It is not in the reference list.
- Whether code and the 130-scenario cache are public. Only script names are given (p. 6).
- The 0.015 = "single flip" and 135 vs 1.023 inconsistencies: check against the PDF in case of an extraction error.
- The per-count conversions and the Wilson intervals in this note are my own calculations, not values from the paper.
