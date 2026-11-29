# PatchRecall: patch-driven (history-based) file retrieval for program repair

## Citation

- **APA:** Dihan, M. L., Awal, F. B., & Ahsan, M. I. (2026). PatchRecall: Patch-driven retrieval for automated program repair. *arXiv preprint* arXiv:2604.10481. {year, arXiv id and "preprint" come from the search hint only; they are NOT printed in the extracted text. See "To verify".}
- **In-text:** (Dihan et al., 2026)
- **PDF:** `referenced-research-papers/Dihan_2026_PatchRecall.pdf`
- **Version:** preprint (from the search hint). The text shows no venue, no date, no DOI and no arXiv stamp. The layout looks like an ACL-style two-column template, but no venue is named. Page numbers here are the PDF pages 1-8 of the extracted text.
- **Cite key:** dihan2026patchrecall

```bibtex
@misc{dihan2026patchrecall,
  author        = {Dihan, Mahir Labib and Awal, Faria Binta and Ahsan, Md. Ishrak},
  title         = {PatchRecall: Patch-Driven Retrieval for Automated Program Repair},
  year          = {2026},
  eprint        = {2604.10481},
  archivePrefix = {arXiv},
  note          = {Preprint. Year and eprint id taken from search metadata, to verify.}
}
```

Authors and affiliation as printed (p. 1): Mahir Labib Dihan, Faria Binta Awal, Md. Ishrak Ahsan; Department of Computer Science and Engineering, Bangladesh University of Engineering and Technology (BUET).

## Why it matters for our paper (2-4 lines)

It uses the same mechanism as our sister system: similar past issues "vote" for the files their patches changed, and that list is fused with a normal codebase retrieval. So it is prior art we must cite for the mechanism (N.1, R1.5). But it is a short, weak paper: no time firewall, no numbers in the text (all results are in figures), no repair-rate result, and no analysis of when history helps or hurts. That gap is exactly where our study can stand. Use it in related work and as a "what was not measured" contrast.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method (retrieval heuristic) plus a small descriptive failure study |
| Data source | SWE-bench (Jimenez et al., 2023), split into SWE-bench-Verified and "the rest" |
| Scope (country, system, domain) | Python open-source repositories from SWE-bench ("12 widely used Python projects", p. 1); file-level localization for LLM program repair |
| Period | Not stated for the retrieval experiment. The failure study plots all-failed instances for 2018-2023 (p. 2, p. 4) |
| Sample size (N, unit) | Queries: 500 SWE-bench-Verified issue-patch pairs (p. 3, p. 5). History pool: 1,794 "unverified" instances (p. 5). Failure study: "268 real-world software engineering issues" (p. 2), which conflicts with the 500 figure |
| Main method | (A) embed the query issue with all-mpnet-base-v2, FAISS search over the unverified pool, take top-10 similar issues, collect files their patches modified, score them; (B) BM25 over the target repo; (C) min-max normalise both, fuse with H(f) = alpha * s'_ST(f) + (1 - alpha) * s'_BM25(f), keep top-k (p. 4-5) |
| Evaluation (metric, baseline) | File-level recall@k, k = 1..10, on SWE-bench-Verified. Baselines: BM25, TF-IDF, Sentence Transformer over file contents (p. 5-6). Also a visual comparison with the BM25 curve reported by MAGIS (p. 6-7) |
| Main finding (one line, with number) | Hybrid with alpha between 0.4 and 0.6 gives "the highest recall" (p. 6); no recall value is printed anywhere in the text. All results are in Figures 4-6 |

## Section-by-section notes

### Abstract (p. 1)

- Problem: picking the right files from a large codebase for Automated Program Repair (APR). More files give higher recall but add noise.
- Proposal: PatchRecall, a hybrid of (1) codebase retrieval (issue text matched against code) and (2) history-based retrieval, "where similar past issues are leveraged to identify edited files as candidate targets" (p. 1). The two candidate lists are merged and reranked.
- Claim: on SWE-bench it "achieves higher recall without significantly increasing retrieved file count" (p. 1). No number is given in the abstract, and none later in the text supports the "without significantly increasing file count" part.

### 1. Introduction (p. 1-2)

- Motivation: big repositories change fast. Django has "more than 34K reported issues" (p. 1). Fixes often touch several files, so localization is hard.
- Benchmarks like HumanEval and MBPP are too simple. SWE-bench uses real GitHub issues and pull requests from "12 widely used Python projects" (p. 1).
- Cited state of the art: Claude 2 solved "less than 2%" of SWE-bench tasks; MAGIS reached "up to 13.94%" (p. 1).
- Contribution statement: "a novel retrieval framework tailored for large-scale repositories" validated on SWE-bench (p. 2). The contribution is retrieval only. The intro does not promise an end-to-end repair result.
- Table 1 (p. 2) is a copy of SWE-bench Verified leaderboard rows. It is context, not the authors' result.

### 2. Empirical Study (p. 2-3)

This is a descriptive study of where repair agents fail. It is not about retrieval and it does not test the history idea.

- Setup: "the SWE-Bench benchmark, which consists of 268 real-world software engineering issues" and failures of TRAE (p. 2). Then the text switches to "all agents" and "18 agents" (p. 2-4). So the unit of analysis is unclear: one agent (TRAE) or 18 leaderboard agents.
- 2.1.1 Repositories: django/django has 23 instances where all agents failed; sympy/sympy 9; astroid/astroid 8 (p. 2).
- 2.1.2 Difficulty (the SWE-bench Verified time-to-fix labels): failure rate across all agents is 66.7% for ">4 hours" tasks, 42.9% for "1-4 hours", 12.3% for "15 min - 1 hour", 3.1% for "<15 min" (p. 2). Meaning: harder tasks fail far more often. This is expected and says nothing about retrieval.
- 2.1.3 Time: all-failed instances peak in 2020-2021 at "approximately 13 instances each year"; 2018 has 3 (p. 2). The authors offer a guess about why, with no test.
- 2.1.4 Error types: TypeError "nearly 100 occurrences" in sphinx-doc; AssertionError common in django, sympy, pydata, sphinx-doc; AttributeError in django and sphinx-doc; KeyError in django; ValueError modest in astropy and django (p. 2). How errors were extracted or counted is not explained.
- 2.1.5 Failure counts: 41 instances failed by only 1 agent; 30 instances failed by 2; 58 instances failed by all 18 agents. Mean failure count 9.3, median 8.0, max 18 (p. 2-3).
- 2.2 Implications (p. 3): four points (repo-specific adaptation, harder tasks need more than retrieval, error-type awareness, the 58 universal failures are a "historical learning opportunity"). The section then concludes that "file localization" is "a persistent bottleneck" (p. 3).
- Weak link: nothing in Section 2 measures whether the failures were caused by wrong file localization. The jump from "agents fail on hard tasks" to "retrieval is the bottleneck" is asserted, not shown.

### 3. Methodology (p. 3-5)

**3.1 Traditional file retrieval (p. 3).** The usual approach treats the issue as a query and ranks files with BM25, then feeds the top-k to the LLM. The authors analysed SWE-bench-Verified (500 human-validated issue-patch pairs) and found "in more than 400 cases (over 80% of the dataset)" the fix changes only one file (p. 3, Figure 2). Their conclusion: retrieval should return few files, because usually only one matters.

**3.2 Proposed hybrid retrieval (p. 3-5).**

- 3.2.1 History stream (p. 4-5). This is the part we care about. Exact procedure as written:
  1. SWE-bench-Verified (500) is the evaluation set. "The remainder of SWE-bench" is "an unverified pool of auxiliary data" (p. 4). Size given later: "the remaining 1,794 instances" (p. 5).
  2. For a new issue, "retrieve semantically similar issues from the unverified pool using a sentence transformer" (p. 4). Model: all-mpnet-base-v2, indexed with FAISS (p. 5).
  3. Take "the top-10 most relevant issues and extract their corresponding patch files" (p. 4).
  4. Why 10: "all the patches in the verified dataset required less than 10 files to modify" (p. 4). This reasoning mixes two things. Figure 2 is about files per patch. The 10 here is the number of past issues. One does not justify the other.
  5. "The files modified in these patches are then aggregated and scored according to their frequency and patch relevance" (p. 4-5). No formula is given. We do not know if the score is a count, a sum of similarities, or something else.
- 3.2.2 Codebase stream (p. 5). BM25 between the issue text and all files in the target repository; take top-k.
- 3.2.3 Fusion (p. 5). Take the union of both lists. Min-max normalise scores per method and per instance: s'_m(f) = (s_m(f) - min(s_m)) / (max(s_m) - min(s_m) + epsilon). Hybrid score H(f) = alpha * s'_ST(f) + (1 - alpha) * s'_BM25(f). "Files missing from one stream receive a normalized score of 0 for that stream" (p. 5). Sort by H and keep top-k.
- Sweep: alpha in [0, 1] and k in {1, ..., 10}, recall@k on SWE-bench-Verified (p. 5). The step size for alpha is not given.
- The top-k files "are then provided as context to the downstream LLM for patch generation" (p. 5). This is described as the pipeline, but no patch generation experiment is reported.

**What the method does not say (important for us):**

- No temporal rule. The text never says past issues must be created or resolved before the query issue. The pool is simply "SWE-bench minus Verified". SWE-bench instances span several years, so the pool will contain issues that are later in time than the query. The retrieved "past" issues are not guaranteed to be past.
- No repository filter is stated. The FAISS index is "over the unverified pool" (p. 5), which holds all repositories. If a top-10 issue comes from another repository, its file paths cannot match the target repo. The paper does not say whether retrieval is restricted to the same repository.
- No duplicate or same-fix exclusion. Nothing is said about issues fixed by the same commit or pull request, linked issues, or near-duplicate reports.
- No handling of file renames, moves or deletions between the time of the past patch and the query commit.

### 4. Experiments and Analysis (p. 5-6)

- 4.1 Setup (p. 5-6). Dataset split: Verified = 500, unverified = 1,794. Three baselines over the codebase: BM25, TF-IDF, Sentence Transformer (all-mpnet-base-v2 over issue text and file contents). Metric: recall, "the percentage of gold (ground-truth) edited files contained within the retrieved set" (p. 6).
- 4.2 Baselines (p. 6, Figure 4). The sentence transformer "consistently outperforms BM25 and TF-IDF across all settings". BM25 is competitive at low k but "saturates more quickly". TF-IDF is worst. No numbers in the text.
- 4.3 Hybrid (p. 6, Figure 5). "Hybrid retrieval improves robustness across different k values, with intermediate alpha values (e.g., alpha = 0.4 to 0.6) yielding the best overall performance" (p. 6). alpha = 0 is pure BM25; alpha = 1 is history only (Figure 5 caption, p. 6). No numbers in the text, no table, no confidence interval, no significance test.
- Meaning: the only supported statement is ordinal. Some mix of history and BM25 gives a higher recall curve than either alone, on this benchmark, with alpha chosen on the same 500 test issues. The size of the gain is unknown from the text.

### 5. Related Work (p. 6-7)

- Only one system is discussed: MAGIS (multi-agent issue resolution; 13.94% resolved vs 1.96% for Claude 2 on SWE-bench, p. 6).
- Figure 6 compares the authors' curves (with alpha = 0.4) with "the BM25 baseline used in MAGIS" (p. 7). The MAGIS curve is taken from the MAGIS paper, so the test instances may differ. It is not a same-population comparison.
- No mention of earlier history-based bug localization (for example BugLocator's use of similar fixed bugs), duplicate-issue retrieval, or any other SWE-bench localization method. This is a large gap in the related work.

### 6. Conclusion (p. 7)

- Restates: over 80% of Verified tasks edit one file; dense retrieval beats BM25 and TF-IDF; hybrid fusion "further improves recall across different retrieval depths".
- Future work: adaptive alpha based on issue complexity; structural signals from ASTs or dependency graphs; combining with generation and validation systems to raise end-to-end resolution rates (p. 7). The last item confirms that end-to-end repair was not measured.

### Threats to validity / limitations

There is no threats or limitations section. There are no appendices. References end on p. 8.

## Tables and figures explained

- **Table 1 (p. 2).** SWE-bench Verified leaderboard, % resolved: TRAE 75.20, Refact.ai Agent 74.40, Moatless Tools 70.80, OpenHands 70.40, SWE-agent 66.60 (all with Claude 4 Sonnet), SWE-Fixer 32.80 (Qwen-2.5-7b). These are other people's systems. They show how strong agents are today, which makes the choice of BM25 and MAGIS as comparison points look dated.
- **Figure 1 (p. 4).** Three panels on agent failures: repositories with most all-failed instances, failure rate by difficulty, all-failed instances per year 2018-2023, error types by repository, and a histogram of how many agents failed each instance (red bar: 58 instances failed by all 18 agents). Figure content is not in the extracted text; values above come from the body text.
- **Figure 2 (p. 4).** Histogram of files modified per patch in SWE-bench-Verified. More than 80% of patches touch one file; all patches touch fewer than 10 files. Meaning for us: on this benchmark, "file overlap with a past fix" is mostly a single-file match. A precedent either names that one file or it does not.
- **Figure 3 (p. 5).** Pipeline diagram: (A) history retrieval, (B) BM25 codebase retrieval, (C) fusion and re-ranking. Nothing beyond the text.
- **Figure 4 (p. 6).** Recall vs k for BM25, TF-IDF, Sentence Transformer. Only the ordering is recoverable: Sentence Transformer > BM25 > TF-IDF.
- **Figure 5 (p. 6).** Recall vs k for several alpha values. Only recoverable fact: alpha 0.4-0.6 is best. The curves for alpha = 0 (BM25 only) and alpha = 1 (history only) are the with/without comparison we need, but their values are not in the text.
- **Figure 6 (p. 7).** Recall@k of the authors' methods vs the MAGIS BM25 baseline. The caption calls the method "Our sentence transformer retriever, combined with hybrid scoring (alpha = 0.4)". Values not recoverable.

## Key findings to cite (with page numbers)

- History stream: top-10 similar issues retrieved with all-mpnet-base-v2 + FAISS from a pool of 1,794 SWE-bench instances that are not in Verified; files changed by their patches become candidates (p. 4-5).
- Fusion: per-instance min-max normalisation, H(f) = alpha * s'_ST(f) + (1 - alpha) * s'_BM25(f), missing files get 0 for that stream, keep top-k (p. 5).
- Evaluated on 500 SWE-bench-Verified issues, recall@k for k = 1..10 (p. 5).
- alpha between 0.4 and 0.6 gives the best recall; alpha = 0.4 is used in the MAGIS comparison (p. 6-7).
- More than 400 of 500 Verified fixes (over 80%) change a single file; all change fewer than 10 files (p. 3-4).
- Failure study: 58 instances failed by all 18 agents; failure rate 66.7% for ">4 hours" tasks vs 3.1% for "<15 min" tasks (p. 2-3).
- Not reported anywhere: any recall number, repair or resolve rate with the retrieved files, variance, cost, a temporal split, or how often the history stream contains the gold file.

## Quotable sentences

> "history-based retrieval, where similar past issues are leveraged to identify edited files as candidate targets" (p. 1)

> "we first retrieve semantically similar issues from the unverified pool using a sentence transformer" ... "we select the top-10 most relevant issues and extract their corresponding patch files" (p. 4)

> "The files modified in these patches are then aggregated and scored according to their frequency and patch relevance" (p. 4-5)

> "Files missing from one stream receive a normalized score of 0 for that stream." (p. 5)

> "retrieving too many files overwhelms the model with noise, while missing the true file leads to guaranteed failure" (p. 3)

Note: the extracted text has many missing spaces. Quotes above have spaces restored. Check wording against the PDF before using a quote in the paper.

## Methodology weaknesses and things glossed over

- No time firewall. The pool is "SWE-bench minus Verified", not "issues resolved before the query". Later issues and their patches can vote for files. Later patches to the same area are strong hints, so recall is likely inflated compared with a real deployment.
- No same-fix or duplicate exclusion. If two issues were closed by related pull requests, the history stream can copy the answer. The paper does not check this.
- No repository restriction stated. Cross-repo neighbours give files that cannot exist in the target repo. If the authors filtered by repo, they did not say so.
- No numbers in the text. Every result is a curve in a figure. There is no table, no effect size, no confidence interval, no significance test, no repeated runs. We cannot cite "history adds X points of recall" from this paper.
- alpha is tuned on the test set. The sweep and the reported best alpha both use the same 500 Verified issues. There is no validation split.
- No end-to-end result. The abstract says the method enables "more effective APR" (p. 1), but no patch is generated and no resolve rate is measured.
- "Without significantly increasing retrieved file count" (p. 1) has no supporting measurement. The top-k is fixed, so file count is fixed by design.
- The history scoring function is not defined ("frequency and patch relevance", p. 4-5). The method cannot be reproduced exactly from the paper. No code or data link is given in the text.
- The top-10 choice is justified with the wrong statistic (files per patch, not issues per query) (p. 4).
- Naming is confusing. "Sentence Transformer" is both a baseline over file contents (p. 5) and the label of the history stream in the fusion formula (p. 5). Figure 6's caption mixes the two (p. 7). It is not fully clear which dense signal the reported hybrid curve uses.
- Section 2 is inconsistent. SWE-bench is said to have "268" issues (p. 2), while Verified has 500 and the split implies 2,294 in total (500 + 1,794, p. 5). The study starts with TRAE failures and ends with "18 agents". astroid/astroid is listed as a failing repository (p. 2); I am not sure it is one of the 12 SWE-bench repositories, so this needs checking.
- Section 2 does not show that failures are caused by localization. The motivation for the method is asserted.
- The MAGIS comparison uses a curve from another paper, likely on a different instance set (p. 6-7).
- No analysis of when history is wrong: no per-issue breakdown, no case where a look-alike past issue pushes a wrong file up, no count of queries with zero useful neighbours.
- No cost or latency numbers.
- Related work covers one paper. Classic history-based localization is not cited, so the novelty claim ("novel retrieval framework", p. 2) is not defended.
- Reference check: the TRAE entry (Zhang et al., 2024, "Trae: Trajectory-based automated program repair", ICSE, p. 8) should be verified before we rely on anything attributed to it.

## Open questions the paper leaves

- How often does a similar earlier issue with overlapping fixed files exist at all? Not counted. Our real-data study can count it directly, behind a time firewall.
- How much recall remains when only issues resolved before the query are allowed? Not tested. This is our firewall experiment.
- How much of the gain comes from same-fix or duplicate issues? Not tested. We can report with and without such pairs.
- Does higher file recall turn into more resolved issues? Not tested. Our downstream RCA evaluation covers the matching question for incidents.
- When does history hurt (a look-alike issue that changed other files)? Not analysed. This is our "precedent exists / none / look-alike" split.
- Should the system skip the history stream when no neighbour is close enough? Fixed alpha, no abstention. We can test a similarity threshold.
- Is the gain stable across repositories of different size and history depth? Not broken down per repo.
- Would any developer judge the retrieved past issues as useful? No human check.

## How we can use it

- **Related-work sentence (draft):** "Recent repair pipelines reuse the old idea that similar resolved issues point to the files to change: PatchRecall retrieves the ten most similar SWE-bench issues and fuses the files their patches modified with BM25 codebase retrieval (Dihan et al., 2026). It reports recall curves only, applies no temporal filter to the issue pool, and does not study when the history signal is absent or misleading."
- **Method to borrow:** the simple fusion (per-query min-max, linear alpha mix, 0 for files missing from one stream) is a clean baseline for "history + content" ranking. Sweeping alpha from 0 to 1 gives the history-only and content-only ends for free.
- **Compare with our results:** we cannot compare numbers, because the paper prints none. We can compare design: our pool is time-firewalled and can exclude same-fix issues; theirs is not. If we run on SWE-bench issues we should report both the leaky pool (their setting) and the firewalled pool, to show the size of the leak.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (shows the mechanism itself is known, so our novelty must be the measurement of when it helps, not the mechanism). R1.5 (a history-based system to cite and contrast with). It gives no help for R1.1/R1.10 (no human judgments), R2.7 (no cost), or R3.1/R3.12 (no repeated runs).

Which of our five questions it answers:

1. How often a useful earlier issue exists: not answered. No count.
2. Retrievability: partly. It shows a dense retriever over issue text can surface issues whose patches contain the gold file often enough to lift recall@k, but only as figure curves and with a leaky pool.
3. Effect split by precedent exists / none / look-alike: not answered.
4. Abstention: not answered. alpha is fixed for all queries; adaptive alpha is future work (p. 7).
5. Human check: not answered.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about file retrieval for code repair and uses no logs, traces or metrics. The only loose link is the general idea of using past resolved cases as a ranking signal for an LLM agent's context.

## To verify

- Year (2026), arXiv id (2604.10481) and "preprint" status: from the search hint only. Not printed in the extracted text. Check the arXiv page and whether a venue version exists.
- All numeric recall values in Figures 4, 5 and 6: figures were dropped by text extraction. Read them from the PDF if we need an approximate effect size, and mark them as read from a plot.
- Figure 1 panels and Figure 2 histogram: values not recoverable from text beyond those quoted in the body.
- Whether history retrieval is restricted to the same repository: not stated. Check the PDF figure 3 or any released code.
- The exact history scoring formula ("frequency and patch relevance"): not given in the paper.
- "268" issues in Section 2 (p. 2) vs 500 Verified and 1,794 remaining (p. 5): confirm the wording in the PDF.
- astroid/astroid as a SWE-bench repository (p. 2): check against the SWE-bench repository list.
- The TRAE reference (Zhang et al., 2024, ICSE, p. 8): confirm it exists as cited.
- Quote wording: the extracted text lost many spaces; re-check each quote against the PDF.
- Whether code or data are released: no link appears in the extracted text.
