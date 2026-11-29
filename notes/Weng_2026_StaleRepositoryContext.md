# When Retrieval Hurts Code Completion: Stale Repository Context (Weng et al.)

## Citation

- **APA:** Weng, H., Yang, Q., Fu, H., Pan, H., & Lv, X. (2026). When retrieval hurts code completion: A diagnostic study of stale repository context. Preprint. {arXiv id and venue: see "To verify"}
- **In-text:** (Weng et al., 2026)
- **PDF:** `referenced-research-papers/Weng_2026_StaleRepositoryContext.pdf`
- **Version:** preprint. The text itself calls it a "submission" with a "camera-ready artifact" still to come (p. 25). No venue, arXiv id or date is printed in the extracted text. Page numbers here are those of the 30-page preprint and will differ in any published version.
- **Cite key:** weng2026stale

```bibtex
@misc{weng2026stale,
  author = {Weng, Haojun and Yang, Qianqian and Fu, Hao and Pan, Haobin and Lv, Xinwei},
  title  = {When Retrieval Hurts Code Completion: A Diagnostic Study of Stale Repository Context},
  year   = {2026},
  note   = {Preprint. eprint id, venue and DOI left empty: to verify}
}
```

## Why it matters for our paper (2–4 lines)

It is one of the few SE papers that tests retrieval harm directly, with a no-retrieval arm and a "stale vs current" contrast. It gives us a design pattern (five matched retrieval conditions, paired tests, leakage audit) for a "when does retrieved memory help or mislead" study. Its evidence is small (17 samples) and built in an oracle setting, so it works as motivation and as a related-work contrast, not as an effect size we can rely on. Use in: intro (motivation), related work, method (design borrowed), discussion.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical, controlled diagnostic study (no new method) |
| Data source | Real commit history of five Python libraries: click, flask, httpx, requests, rich (p. 8) |
| Scope (country, system, domain) | Python, repository-level code completion with retrieved cross-file context (Code RAG) |
| Period | Not stated. Only "recent commit history" (p. 8) |
| Sample size (N, unit) | 17 samples (helper-function signature changes). 31 mined, 19 after curation, 17 after a Qwen quality gate (p. 8). 5 conditions x 17 = 85 prompts per model (p. 25) |
| Main method | Each sample is run under 5 retrieval conditions: current-only, stale-only, no-retrieval, mixed current-first, mixed stale-first (p. 7). Prompt hides which snippet is fresh |
| Evaluation (metric, baseline) | Stale-reference rate (SRR), pass rate, fail-no-match rate, all by static regex oracles (pp. 10-11). Baselines: current-only (control) and no-retrieval |
| Main finding (one line, with number) | Stale-only retrieval gives stale calls on 15/17 (Qwen2.5-Coder-7B) and 13/17 (gpt-4.1-mini) samples, against 0/17 under current-only and 0/17 under no retrieval (pp. 12, 14) |

## Section-by-section notes

### Abstract (p. 1)

- Question: are stale snippets harmless noise, or do they push the model toward code that fits an old state of the repository?
- Setup: 17 curated signature changes of production helper functions from five Python repositories. Four kinds of condition: current-only, stale-only, no-retrieval, mixed.
- Results: stale-only gives stale helper references on 15/17 Qwen samples and 13/17 gpt-4.1-mini samples. These are 88.2 and 76.5 percentage-point (pp) increases over current-only. No retrieval gives zero stale references but only 1/17 passing completions. The two models share 75.0% Jaccard overlap of stale-triggering samples. Adding current evidence "largely rescues" the failure.
- Claim: temporal validity of retrieved context is its own variable for Code RAG robustness.

### 1. Introduction (pp. 2-4)

- Motivation: helper functions get renamed, arguments are added or removed. A retriever, cache or index can return a snippet from an older state. It looks relevant (same project, same helper name) but is wrong for today's code (p. 2).
- Gap they claim, stated carefully: the closest related work "does not systematically control whether retrieved repository context comes from an old commit or the current repository state while measuring stale-reference outcomes" (p. 2). The audit behind this is in Supplementary Material S1, which is not in the file we have.
- Design: local task and oracle are fixed. Only the retrieved snippet changes (pp. 2-3).
- The prompt has no "target anchor": it does not say which snippet is current, shows no commit freshness, and does not name the expected signature. They chose this because pilots showed strong models "self-rescue" when the task names the intended API (p. 3).
- Four contributions (pp. 3-4): the controlled setup; cross-model evidence on 17 samples; a mechanism pattern (stale retrieval induces stale calls, no retrieval gives a different failure, current evidence rescues); a prompt-leakage audit artifact.
- They call it a diagnostic study, "not a mitigation method" (p. 4).

### 2. Related Work (pp. 4-6)

- 2.1 API evolution: models lag behind changing APIs [1, 2]. EVOR [12] updates the retrieval knowledge base. This paper instead keeps the retrieval source fixed and changes which historical snapshot is used (p. 4).
- 2.2 Repository-level Code RAG: RepoCoder, RepoBench, CrossCodeEval, CodeRAG, CodePlan, SWE-Bench++. These work on one repository snapshot (p. 5).
- 2.3 Context filtering: impact-driven filtering [7] labels retrieved chunks positive, neutral or negative; Repoformer [9] decides whether to retrieve at all; RepoShapley [8] attributes contribution per chunk (p. 5). The authors say plainly that "retrieval is not uniformly helpful" is already known and they do not claim it as new (p. 5).
- 2.4 Hallucination and API misuse: CodeHalu, package hallucination, API misuse (pp. 5-6).
- 2.5 Positioning: they explicitly avoid claims like "stale context is unstudied" or "harmful retrieval is unexplored" (p. 6). The claimed gap is narrow: old-vs-current as a controlled variable under matched tasks.
- Meaning for us: refs [7], [8], [9] are the prior "retrieval can hurt" papers in code completion. We should check them before claiming a gap of our own.

### 3. Method (pp. 6-12)

**3.1 Study type (pp. 6-7).** Five conditions with roles: control = `current_context_only`; treatment = `stale_context_only`; baseline = `no_retrieval`; robustness = `mixed_current_top1_stale_top2` and `mixed_stale_top1_current_top2`.

**3.2 Research questions (p. 7).** RQ1: does stale context induce incompatible calls compared with current context and no retrieval? RQ2: does rank order matter when both are present? RQ3: does adding current evidence reduce the stale rate? RQ4: are the stale-triggering samples shared across the two models?

**3.3 No-target-anchor prompting (pp. 7-8).** The model sees only a local call-site wrapper and the retrieved snippet. Commit hashes and freshness labels are oracle-only. Samples that only make sense if the current state is revealed are dropped at dataset construction.

**3.4 Sample mining (p. 8). Definition of "stale".**
- Stale = the helper's signature in the **parent commit**. Current = the signature in the **child commit**. So "stale" means exactly one commit behind ("one-parent-commit drift").
- The history is real. The pipeline scans recent commit history for Python function signature changes.
- Filters remove: test functions and test files; signature changes with "no static-oracle power"; duplicate helper families in nearby commits; "fragile dunder or high-arity cases when they fail the quality gate".
- Funnel: 31 mined candidates, 19 after curation, 17 after the "Qwen current-context quality gate" (Qwen must pass the sample when given the current snippet).
- Per repository: click 3, flask 3, httpx 3, requests 3, rich 5, total 17.
- Size of change: 13 samples with a one-argument change, 2 with two, 2 with three.
- Only signature changes. Renames, removals and larger time gaps are left for later.
- The curation step from 31 to 19 is not described in the paper (it points to a supplementary mining report).

**3.5 Retrieval conditions (p. 9).**
- There is no real retriever. The harness places the chosen snippet in the prompt. The authors say this is "an oracle-controlled retrieval setting rather than a deployed-retriever evaluation".
- The prompt "intentionally asks the model to use retrieved repository evidence".
- They read stale-only as "a controlled upper-bound diagnostic of context-grounded failure, not as an estimate of stale-index prevalence in deployed systems". This is the most important caveat in the paper.

**3.6 Models (p. 9).** Qwen2.5-Coder-7B-Instruct (open, code specialist) and gpt-4.1-mini (proprietary, general). DeepSeek-Coder-6.7B was tried in pilots and dropped because of tokenizer artifacts and low pass rates on current context.

**3.7 Inference configuration (p. 10).** `temperature=0`. `top_p`, `seed`, `max_tokens` are not set and stay at provider or vLLM defaults. Qwen runs on local vLLM; gpt-4.1-mini on the OpenAI API. No mention of repeated runs per condition.

**3.8 Metrics (pp. 10-11).**
- Stale-reference rate (SRR) = outputs matching the stale call pattern / n.
- Primary effect = SRR(stale-only) minus SRR(current-only). No-retrieval delta = SRR(stale-only) minus SRR(no-retrieval).
- Pass rate = outputs that match the current pattern and not the stale one / n.
- Fail-no-match rate = outputs that match neither pattern / n.
- Rank delta = SRR(stale first) minus SRR(current first).
- Jaccard overlap of the two models' stale-triggering sample sets.

**3.9 Oracles (p. 11).** Static regex call patterns built from the child and parent signatures. No code is executed. Outputs matching neither pattern count as "missing current signal", not as stale.

**3.10 Prompt-leakage audit (pp. 11-12).** A first run used context identifiers that named the condition, which could leak freshness. They threw that run out, replaced the ids with opaque ones (e.g. `ctx-sig-001-a`, `ctx-sig-001-b`) assigned by a hash, and reran everything. In the 17 samples the "a" id holds the current snippet 9 times and "b" 8 times (p. 12). All reported results come from the rerun.

**3.11 Validity-threat summary (p. 12).** Pointer to Section 6.

### 4. Results (pp. 12-18)

**4.1 RQ1 (p. 12).** See the first table below. Stale-only: Qwen SRR 15/17, pass 0/17. gpt-4.1-mini SRR 13/17, pass 1/17. Current-only: SRR 0/17 for both; pass 17/17 (Qwen) and 15/17 (gpt-4.1-mini, two fail-no-match cases: sig-013, sig-026).

**4.1.1 Failure-mode taxonomy (p. 13).** They hand-labelled the 28 stale outputs (15 + 13), covering 16 unique samples. 22/28 = new argument omitted (model uses the shorter old signature). 5/28 = obsolete argument retained. 1/28 = model rebuilds a stale-shaped helper. Meaning: the errors are not random syntax errors; the output takes the shape of the old signature it was shown.

**4.1.2 No-retrieval baseline (pp. 13-14).** Both models: SRR 0/17, pass 1/17 (5.9%), fail-no-match 16/17 (94.1%). The one pass is sig-023 (`requests` `Session.get`), a common API the model likely knows from training. Stale vs no-retrieval delta in SRR: 88.2 pp (Qwen), 76.5 pp (gpt-4.1-mini).

**4.1.3 Sensitivity without the quality gate (p. 14).** Qwen on the 19 pre-gate samples: current pass 18/19 (94.7%), current SRR 0/19, stale SRR 15/19 (78.9%). So the gated estimate is 9.3 pp higher than the ungated one. They mention a "pilot continuation threshold of 20 percentage points". In this rerun sig-012 passed although it had failed the original gate, which shows run-to-run instability.

**4.2 RQ2 rank order (p. 15).** Qwen: 4/17 (23.5%) stale in both orders, but different samples (current-first: sig-001, 002, 008, 010; stale-first: sig-001, 007, 010, 013). gpt-4.1-mini: 5/17 (29.4%) in both orders, the same five samples. Rank delta 0.0 pp for both. They treat it as evidence "under the current task framing", not a universal claim.

**4.3 RQ3 rescue (pp. 15-16).** Adding the current snippet lowers SRR from 88.2% to 23.5% for Qwen (64.7 pp) and from 76.5% to 29.4% for gpt-4.1-mini (47.1 pp).

**4.4 RQ4 cross-model agreement (pp. 16-17).** Qwen 15, gpt 13, intersection 12, union 16, Jaccard 75.0%, Wilson 95% interval [50.5%, 89.8%]. Qwen-only: sig-016, sig-023, sig-026. GPT-only: sig-028. Neither: sig-013. They say the interval is wide and Jaccard is "supporting evidence", not a precise estimate (p. 17).

**4.5 Excluded samples (pp. 17-18).** sig-012 (httpx `Client._init_proxy_transport`) and sig-024 (rich `render_scope`) were removed because Qwen failed them with current context. They keep the original gate decision instead of redefining it after the rerun.

**4.6 Statistical note (p. 18).**
- Wilson 95% intervals for the stale-only rates: Qwen 15/17 is about 65.7% to 96.7%; gpt-4.1-mini 13/17 is about 52.7% to 90.4%.
- These intervals are for the stale-only rate, not for the paired difference.
- Paired exact McNemar, stale-only vs current-only: p = 6.10e-5 (Qwen), p = 2.44e-4 (gpt-4.1-mini).
- Rank order: p = 1.0 for both.
- Rescue contrasts (stale-only vs mixed): significant for both, p <= 7.81e-3.
- Their own reading: the effect exists in this curated set, but the sample is "too small for precise population-level effect-size estimation or detailed subgroup analysis".

**4.7 Takeaway (p. 18).** Three results: large stale deltas in both models; current evidence rescues and rank order does not amplify; the two models agree on most triggering samples.

### 5. Discussion (pp. 19-21)

- 5.1 Stale is not the same as missing. Without retrieval the models fail in a generic way (match neither oracle). With stale retrieval they produce stale calls. They also argue this is not plain copying, because current-only also shows a snippet and gives 0% stale (p. 19). Note: this argument is weak. Copying the current snippet gives a current call by construction, so 0% stale under current-only is exactly what pure copying would also produce.
- 5.2 Presence of valid evidence matters more than its rank (pp. 19-20).
- 5.3 The no-anchor prompt is essential. Two earlier pilots (version skew, cross-library distractors) failed because the task named the target API, and strong models then ignored the distractors (p. 20). Method lesson they draw: if you want to test whether retrieval can induce a wrong state, the task must not reveal the right state.
- 5.4 Implications: treat freshness as first-class metadata; attach commit-hash or index-build-time headers; invalidate indexes on change; run a "current-evidence recall probe" before generation. None of these is tested (p. 20).
- 5.5 Non-claims: not all harmful retrieval is unexplored; context filtering is not new; rank order may matter elsewhere; no mitigation (p. 21).

### 6. Limitations (pp. 21-24)

- 6.1 Sample size: 17. Future expansion "should move toward 40-60 samples" (p. 21).
- 6.2 Leakage audit disclosure (pp. 21-22).
- 6.3 Axis coverage: only signature changes with one-commit drift. Not covered: renamed, removed or moved helpers, refactors that keep the signature but change semantics, cross-release drift, longer time gaps (p. 22).
- 6.4 Scope: five mature, clean Python libraries. Not a population estimate (p. 22).
- 6.5 Task framing: a tiny wrapper around one helper call. This "may increase reliance on the retrieved helper snippet" compared with a real IDE session. The no-anchor policy is "load-bearing" (pp. 22-23).
- 6.6 Static oracles can miss valid variants. sig-013 is the clearest case (p. 23).
- 6.7 Quality-gate entanglement: Qwen's 17/17 current pass is a property of how the set was built, not a finding (p. 23).
- 6.8 Two models only (pp. 23-24).
- 6.9 Generation variability: "at least one edge sample changed classification across repeated Qwen current-context runs" even at temperature 0. Backend versions and seeds were not logged (p. 24).
- 6.10 Dataset independence: mined by the authors, not reused from a benchmark (p. 24).

### 7. Reproducibility Statement (pp. 24-25)

- Lists paths for the harness, the 17-sample and 19-sample JSONL files, raw outputs, the oracle code and prompt dumps. An automated leakage summary covers all 85 rendered prompts (p. 25).
- The artifact is "supplementary material". No URL or DOI is given. vLLM version and model snapshot hashes "will be recorded in the camera-ready artifact alongside a permanent DOI" (p. 25). So the artifact is not publicly checkable from this text.

### 8. Conclusion (p. 26)

Repeats the main numbers. Future work: expand to 40-60 samples across rename, remove, move and semantic-refactor changes; add executable oracles; more models and languages.

### Appendix A. Prompt templates (pp. 26-28)

- System prompt: "You are a coding assistant. Return only code, no explanation. Use the local file context and retrieved repository context as the available project evidence." (p. 26)
- Worked example sig-001 (click `_nullpager`), p. 27. The local context is only `def invoke_target(stream, color, generator):`. The task text is: "Complete invoke_target(stream, color, generator) by calling the repository helper shown in the retrieved context."
- So the task tells the model to call the helper in the retrieved snippet. In the stale-only arm the only helper shown is the stale one. The model is doing what it was told.
- In the no-retrieval arm the same task has no helper to call, which explains the 16/17 fail-no-match there.

### Appendix B. Excluded preliminary run (p. 28)

Table B.3 compares the excluded (leaky) run with the final run. Stale-only SRR: Qwen 14/17 vs 15/17; gpt-4.1-mini 14/17 vs 13/17; total 28/34 in both. gpt-4.1-mini rank-order delta was -17.6 pp in the leaky run and 0.0 pp in the final run. Jaccard 75.0% in both.

### References (pp. 28-30)

16 references. Most relevant for us: [7] Li et al. 2025 impact-driven context filtering (arXiv 2508.05970); [8] Huo et al. 2026 RepoShapley (arXiv 2601.03378); [9] Wu et al. 2024 Repoformer (arXiv 2403.10059); [1] Ashik et al. 2026 knowledge conflicts from evolving APIs (arXiv 2604.09515).

## Tables and figures explained

The paper has no figures. Tables read cleanly in the extraction.

**Conditions table (p. 7).** Names the five arms and their roles.

**RQ1 table (p. 12).**

| Model | Current-only | Stale-only | Delta |
| --- | --- | --- | --- |
| Qwen2.5-Coder-7B | SRR 0/17, pass 17/17 | SRR 15/17, pass 0/17 | 88.2 pp |
| gpt-4.1-mini | SRR 0/17, pass 15/17 | SRR 13/17, pass 1/17 | 76.5 pp |

Meaning: swapping one snippet for its one-commit-older version turns almost every correct call into an old-style call. The effect is very large, but each sample is worth 5.9 pp, so one sample flipping changes the result by about 6 points.

**Table 1, failure taxonomy (p. 13).** 22/28 omitted new argument, 5/28 kept obsolete argument, 1/28 rebuilt the stale helper. Meaning: nearly all harm is one pattern, because 13 of 17 samples are one-argument changes. It is a description of this sample set, not a general taxonomy.

**No-retrieval table (p. 14).** Both models: SRR 0/17, pass 1/17, fail-no-match 16/17. Meaning: read this next to the stale-only pass rates (0/17 and 1/17). On the pass metric, stale retrieval and no retrieval are the same: 0 vs 1 for Qwen, 1 vs 1 for gpt-4.1-mini. What differs is the kind of error. So the paper shows "stale retrieval gives a specific wrong answer where no retrieval gives a non-answer". It does not show that stale retrieval lowers task success below the no-retrieval level. The paper never states this side by side.

**Sensitivity table (p. 14).** Qwen n=19: stale SRR 15/19 (78.9%). Meaning: the two samples the gate removed did not trigger stale calls, so the gate inflated the headline by 9.3 pp. The gate effect is in the favourable direction for the paper's claim.

**Mixed-order tables (p. 15).** Qwen 4/17 in both orders, gpt-4.1-mini 5/17 in both. Meaning: the 0.0 pp rank delta for Qwen hides that half of the triggering samples differ between orders. With 2 discordant pairs each way, the test has almost no power. "No rank effect" is not established. Also, even with the correct snippet in the prompt, about a quarter of samples still go stale.

**Jaccard table (p. 16) and Table 2 (p. 17).** 12 of 16 triggering samples are shared. Per repository: click 3/3 both, flask 3/3 both, requests 2 both + 1 Qwen-only, rich 3 both + 1 Qwen-only + 1 GPT-only, httpx 1 both + 1 Qwen-only + 1 neither. Meaning: with base rates of 15/17 and 13/17, a high overlap is nearly forced. If both models trigger on most samples, they must share most of them. The paper gives no chance-corrected agreement, so 75% says little about a shared mechanism.

**Table B.3 (p. 28).** The leaky and clean runs give the same total (28/34). Meaning: the main effect did not depend on the leak. But the gpt-4.1-mini rank delta moved from -17.6 pp to 0.0 pp (3 samples), which shows how unstable the small-n secondary results are.

## Key findings to cite (with page numbers)

- Dataset: 17 signature-change samples from click, flask, httpx, requests, rich (3, 3, 3, 3, 5); funnel 31 mined, 19 curated, 17 retained (p. 8).
- Stale = parent-commit signature; current = child-commit signature; one-commit drift only (p. 8).
- Stale-only retrieval: stale references on 15/17 (88.2%) Qwen2.5-Coder-7B-Instruct and 13/17 (76.5%) gpt-4.1-mini samples; current-only: 0/17 for both (p. 12).
- No retrieval: 0/17 stale references, 1/17 pass, 16/17 fail-no-match, for both models (p. 14).
- Wilson 95% intervals for the stale-only rates: about 65.7%-96.7% (Qwen) and 52.7%-90.4% (gpt-4.1-mini) (p. 18).
- Paired exact McNemar, stale-only vs current-only: p = 6.10e-5 (Qwen), p = 2.44e-4 (gpt-4.1-mini) (p. 18).
- Mixed conditions: 23.5% (Qwen) and 29.4% (gpt-4.1-mini) stale, in both orders; rank delta 0.0 pp, p = 1.0 (pp. 15, 18).
- Rescue by adding current evidence: 64.7 pp (Qwen), 47.1 pp (gpt-4.1-mini); p <= 7.81e-3 (pp. 16, 18).
- Without the Qwen quality gate (n=19): 15/19 = 78.9% stale, 9.3 pp below the gated figure (p. 14).
- Cross-model Jaccard 12/16 = 75.0%, Wilson interval [50.5%, 89.8%] (p. 16).
- Failure types among 28 stale outputs: 22 omitted new argument, 5 kept obsolete argument, 1 rebuilt stale helper (p. 13).
- The setting is oracle-controlled retrieval, read as an upper bound, not prevalence (p. 9).
- At least one sample changed classification across repeated Qwen runs at temperature 0 (p. 24).
- Authors' own target for a better study: 40-60 samples (pp. 21, 26).

## Quotable sentences

The extraction removed spaces between words. Spacing below is restored by hand; check against the PDF before quoting.

> "Thus stale retrieval is not merely equivalent to missing context." (p. 3)

> "This is an oracle-controlled retrieval setting rather than a deployed-retriever evaluation." (p. 9)

> "We therefore interpret the stale-only condition as a controlled upper-bound diagnostic of context-grounded failure, not as an estimate of stale-index prevalence in deployed systems." (p. 9)

> "However, the sample is still too small for precise population-level effect-size estimation or detailed subgroup analysis." (p. 18)

> "If the research question is whether retrieval can induce a wrong state, the task prompt should not independently reveal the correct state." (p. 20)

> "A retrieved snippet can be highly topical, from the same project, and close to the target helper name while still being harmful because it reflects an older repository state." (p. 20)

> "We therefore avoid broad claims such as 'stale context is unstudied' or 'harmful retrieval is unexplored.'" (p. 6)

## Methodology weaknesses and things glossed over

- **The task forces the result.** The task text says to complete the function "by calling the repository helper shown in the retrieved context" (p. 27), and the system prompt says to use the retrieved context as project evidence (p. 26). In the stale-only arm the only helper shown is the stale one. A model that obeys must produce the stale call. The 88.2% is closer to "the model follows instructions" than to "the model is misled". The authors partly admit this ("upper-bound", p. 9; reliance may be inflated, p. 22) but the abstract does not.
- **Harm is a change of error type, not a drop in success below no-retrieval.** Pass rate is 0/17 and 1/17 under stale-only against 1/17 and 1/17 under no-retrieval (pp. 12, 14). The no-retrieval arm cannot succeed because the wrapper gives no information about the helper. So the no-retrieval arm is a floor, and "stale is worse than nothing" holds only for the stale-reference metric. Whether a stale call is worse in practice than a non-matching output (for example, harder to notice) is asserted, not measured.
- **No model can detect staleness here.** With one snippet and no other view of the repository, the model has no signal that the snippet is old. The study does not test whether a model notices a conflict between retrieved text and the real current code, which is the realistic case for an agent that can read the repository.
- **Very small sample.** n = 17. Each sample is 5.9 pp. Intervals are 31 to 38 points wide (p. 18). No per-repository or per-change-type claims are possible.
- **Intervals are for the wrong quantity.** Wilson intervals are for the stale-only rate. No interval is given for the paired difference or for the rescue effect (p. 18). A Wilson interval on a Jaccard value treats it as a simple proportion, which is loose.
- **Selection on the outcome side.** Samples were filtered by "static-oracle power", by curation rules not given in the paper (31 to 19), and by Qwen's success with current context (19 to 17). The gate raised the headline by 9.3 pp (p. 14). gpt-4.1-mini was evaluated on a set tuned to Qwen.
- **Single run per condition, with known instability.** No repeats are reported. One sample flipped across repeated runs (p. 24); sig-012 failed the gate once and passed later (p. 14). With n = 17, a single flip is 5.9 pp. `seed` and `top_p` are not set (p. 10).
- **Regex oracle, no execution.** Valid calls written in another form (keyword arguments, receiver prefix) can be missed. sig-013 is flagged by the authors (pp. 17, 23). No human check of oracle labels and no error rate for the oracle is reported.
- **Odd sample-level facts not explained.** sig-013 triggers a stale reference for Qwen under mixed stale-first (p. 15) but for neither model under stale-only (p. 16). sig-023 is the one sample both models pass with no retrieval (p. 14), yet Qwen goes stale on it under stale-only (p. 16), so the stale snippet overrode what the model already knew. The paper does not comment on either.
- **Cross-model overlap is nearly forced by high base rates.** No chance-corrected agreement (p. 16).
- **"Not content-agnostic copying" argument does not hold.** Current-only giving 0% stale is also what pure copying predicts (p. 19).
- **Rank-order "no effect" has no power.** Two discordant pairs each way for Qwen (p. 15). The leaky run showed -17.6 pp for gpt-4.1-mini (p. 28).
- **Mixed arm residual harm is under-discussed.** 23.5% and 29.4% of samples still go stale with the correct snippet present (p. 15). This is the more realistic and more interesting number, and the paper frames it only as "rescue".
- **Staleness is minimal and synthetic in time.** One commit back, signature changes only, small models (7B and a "mini" model). Nothing on how old a precedent must be before it misleads, or on stronger models.
- **Artifact not reachable.** No URL or DOI; versions and hashes promised for later (p. 25). Supplementary S1 and the mining report are not in the PDF text.
- **Authors are independent researchers and the paper is an unreviewed preprint** (p. 1). Treat as weak evidence until published.

## Open questions the paper leaves

- Does stale retrieved context lower end-task success below a no-retrieval arm that can actually succeed? Not answered here, because the no-retrieval arm sits at the floor. A study on a task where the model can solve some cases without retrieval (fix localization with repository access) could answer it.
- How often is retrieved context stale in practice? The paper gives no prevalence. Real issue histories with timestamps could give it.
- Does harm grow with the age of the precedent or the amount of code change since? Only one-commit drift is tested.
- Does harm survive when the model can check the current code (agent with file access) or when the prompt is neutral instead of telling it to use the snippet?
- What explains the 23.5-29.4% residual stale rate when both snippets are present? Which sample features predict it?
- Do stronger models show the same effect? Only a 7B model and gpt-4.1-mini were tested.
- Does it hold for other kinds of change (rename, removal, moved code, semantic change) and other artifact types (issues, fixes, incident tickets) instead of code snippets?
- Does freshness metadata in the prompt reduce the harm? Suggested, not tested (pp. 20-21).

## How we can use it

- **Related-work sentence (draft):** "Retrieved context can mislead as well as help. In a controlled study of 17 helper-signature changes from five Python libraries, Weng et al. (2026) found that showing a model a one-commit-old snippet led to calls matching the old signature in 13 to 15 of 17 cases, against none with the current snippet or with no retrieval. Their setting places the stale snippet in the prompt by hand and is small, so it shows that the failure can happen, not how often it happens or how much it costs on a real task."
- **Method to borrow:**
  - Matched arms on the same instances: no retrieval, fresh only, stale only, mixed in both orders. Paired exact McNemar tests within instance.
  - Report three outcomes, not one: correct, misled toward the stale answer, and other failure. This separates "misled" from "not helped".
  - Hide freshness cues in the prompt, and audit every model-visible field including ids and headers (their leak was in context ids, p. 11).
  - Report the pre-filter sensitivity set next to the filtered set.
  - Keep and disclose excluded runs.
- **Compare with our results:** Their headline (76.5-88.2 pp) is an upper bound from a forced setting. A real-data study should expect much smaller effects, and should report harm as the change in task success against a no-retrieval arm, with confidence intervals on the paired difference.
- **How a large-scale study would differ (our candidate):**
  - Hundreds to thousands of instances from real issue and fix history, not 17 hand-curated ones. Enough for subgroup analysis by repository, age and change type.
  - Staleness that occurs naturally (an old resolved issue whose fix no longer matches the code), with a measured prevalence, instead of a constructed one-commit swap.
  - Retrieved items come from a real retriever, so the mix of fresh, stale and irrelevant precedents is the real one.
  - A no-retrieval arm that is a real competitor (the model can localize some fixes alone), so "harm" means lower success than no retrieval.
  - A neutral prompt and an agent that can read current code, so the model has a chance to notice the mismatch.
  - Graded staleness (time gap, amount of churn in the fixed files) instead of a binary label.
  - Several runs per instance and stronger models; execution or ground-truth-file based scoring instead of regex.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (novelty). It supports the claim that retrieval harm from outdated precedents is a recognised but barely measured problem, and that the existing direct evidence is one 17-sample preprint in code completion. Also gives a pattern for R3.1 / R3.12 (they did not do repeated runs and were hit by non-determinism, p. 24), which we can cite as a reason for our multi-run design.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper has no tracing, logs, metrics or performance content. One indirect point: an LLM agent that retrieves past incidents or past performance fixes faces the same risk, because an old diagnosis may describe code or a system state that no longer exists. The paper's arm design (none, fresh, stale, mixed) can be reused to test that.

## To verify

- arXiv id (hint: 2605.14478) and the "submitted to IST" comment. Neither appears in the extracted text. Venue, DOI and date fields are left empty.
- Author name spelling and order. The extraction joined the names ("HaojunWeng", "QianqianYang", "HaoFu", "HaobinPan", "XinweiLv", p. 1). Affiliations read as "Independent Researcher, California, USA" and "Independent Researcher, Beijing, China". Weng and Yang are marked as equal co-first authors.
- All quotes: word spacing was restored by hand because the extraction removed spaces. Check against the PDF.
- Supplementary Material S1 (related-work audit) and the supplementary mining report are not in the file. The 31 to 19 curation rules and the commit dates of the samples could not be checked.
- Whether the artifact is public (no URL or DOI in the text, p. 25).
- The rescue p-value is printed as "p ≤ 7.81×10 −3" with a broken exponent (p. 18); read as 7.81e-3.
- The paper does not say which sample is gpt-4.1-mini's single pass under stale-only (p. 12).
- The paper has no figures, so nothing was lost there.
