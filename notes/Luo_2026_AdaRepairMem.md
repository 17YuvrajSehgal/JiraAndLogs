# AdaRepair-Mem: adaptive retrieval of repair experiences for repository-level program repair

## Citation

- **APA:** Luo, Z., Guo, J., He, W., Wang, S., Yu, J., Zhao, F., Chen, Y., Cao, T., Liu, L., Zheng, N., Xu, W., Jiang, J., & Zhao, Z. (2026, to verify). AdaRepair-Mem: Adaptive experience orchestration for repository-level program repair. *arXiv preprint* (id to verify).
- **In-text:** (Luo et al., 2026)
- **PDF:** `referenced-research-papers/Luo_2026_AdaRepairMem.pdf`
- **Version:** preprint. No venue, date, DOI or arXiv id is printed in the extracted text. Page numbers here are the PDF's 12 pages (IEEE two-column layout) and may differ in a published version.
- **Cite key:** luo2026adarepairmem

```bibtex
@misc{luo2026adarepairmem,
  author  = {Luo, Zichen and Guo, Jiachen and He, Wenjun and Wang, Siyu and Yu, Jiongchi and Zhao, Fangming and Chen, Yuan and Cao, Te and Liu, Liqun and Zheng, Ning and Xu, Wei and Jiang, Jie and Zhao, Ziming},
  title   = {AdaRepair-Mem: Adaptive Experience Orchestration for Repository-Level Program Repair},
  journal = {},
  year    = {2026},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Author list and affiliations (Zhejiang University, Tencent) are from p. 1. Luo and Guo are marked as equal contributors, Ziming Zhao as corresponding author (p. 1). Year, arXiv id (hint from search: 2609.20130) and venue are not in the text. See "To verify".

## Why it matters for our paper (2-4 lines)

It is a recent memory-for-repair system that claims two things we care about: memory is uneven across repositories, and more memory does not reliably help. But it shows this with a new method plus small subsets, not with a measurement study. It never asks whether a useful earlier case exists for an issue, never orders memory by time, and never lets the system skip memory. So it is a good "closest prior work, and here is the gap" citation for the literature section and for the N.1 novelty argument.

## At a glance

| Item | Detail |
| --- | --- |
| Type | method (with a short motivating analysis) |
| Data source | SWE-Bench-Lite (300 issues) and SWE-Bench-Verified (500 issues) (p. 6) |
| Scope (country, system, domain) | Python open-source repositories; LLM-based repository-level program repair |
| Period | Not stated |
| Sample size (N, unit) | Main: 300 + 500 issues. Coverage analysis: 150-issue subset of Verified. Ablation: 24 issues. Model generalization: 24 issues (pp. 7-8) |
| Main method | Three retrieval add-ons on top of ExpeRepair: coverage-aware retrieval (CAR), quality-aware selection (QAS), stage-aware routing (SAR) (pp. 4-5) |
| Evaluation (metric, baseline) | pass@1, average cost in USD per issue, token efficiency, execution success rate (ESR). Closest baseline: ExpeRepair with the same LLMs (p. 6) |
| Main finding (one line, with number) | pass@1 goes from 57.2% to 63.2% on Verified and from 48.3% to 51.0% on Lite versus ExpeRepair, with lower average cost ($1.74 to $1.52 and $1.89 to $1.67) (p. 6, Table I). One run, no uncertainty reported |

## Section-by-section notes

### Abstract (p. 1)

- States three limits of current memory retrieval for repair:
  1. Episodic memory is "highly imbalanced across repositories".
  2. "more memory does not monotonically lead to higher repair success".
  3. Memory is "phase-misaligned": many reproduction experiences, few patch or refinement experiences.
- Proposes three mechanisms: coverage-aware retrieval (fall back to other repositories or to same repair type), quality-aware selection (rank by relevance, historical utility, specificity, redundancy), stage-aware routing (separate memories per repair stage).
- Claims gains on under-covered repositories, less noisy retrieval and better "failed-to-fixed patch refinement". The last two claims are never measured directly later in the paper (see weaknesses).

### I. Introduction (pp. 1-2)

- Setting: repository-level automated program repair (APR). Input is an issue report plus a repository. Output is a patch that passes tests (p. 1).
- ExpeRepair is the prior memory system this work builds on. It stores "repair demonstrations and distilled insights from prior trajectories" (p. 1).
- Criticism of prior work: memory is kept inside repository boundaries, retrieved by lexical or semantic similarity, and one shared pool is used for the whole repair. The authors call these choices "largely heuristic" (p. 1).
- Three problems are stated again. No numbers are given in the introduction text. The evidence is Fig. 2 (p. 2), whose content I could not recover from the text.
- Key statement for us: "Highly similar memories can still be unhelpful or misleading, while redundant memories consume context without providing additional guidance" (p. 2). This is asserted, not measured.
- Three contributions: the analysis, the framework, the evaluation (p. 2).
- The framework is said to be modular and to plug into existing memory systems without changing the repair pipeline (p. 2).

### II. Background and Motivation (pp. 2-4)

**A. Repository-level program repair (p. 2).** Short background. Most systems solve each issue alone and throw away past experience.

**B. Repair memories (pp. 2-3).** What a memory is:
- "a structured record extracted from a previous repair attempt" (p. 2).
- It "may include the issue description, retrieved code context, generated reproduction scripts, candidate patches, validation feedback, and the final successful repair artifact" (p. 3).
- So a memory is an agent trajectory record, not a human-written issue plus its human fix commit. This is a big difference from our "earlier resolved issue" idea.
- A memory can be "similar but unsuccessful, correct but too generic, or relevant to a different repair stage" (p. 3). So failed attempts are stored too.
- The authors frame retrieval as "a policy for selecting which prior experiences should be exposed to the repair agent, from where they should be retrieved, and at which stage they should be used" (p. 3). Note that "whether to use any memory at all" is not part of this policy.

**C. Motivating observations (pp. 3-4).**
- Observation 1: memory coverage is imbalanced across repositories. Evidence is Fig. 2(a). The text gives no counts here. The only counts in the text come later, in Table III (p. 7).
- Observation 2: "More memories do not necessarily imply better repair." The text gives reasons (noise, redundancy, limited context budget, failed attempts that look similar) but no number and no experiment (p. 3). Note that the caption of Fig. 2(b) says "Repair performance grows with the upper bound of available same-repository memory" (p. 2). That caption points the other way: more same-repository memory goes with better repair. The paper does not resolve this.
- Observation 3: memories are stage-dependent. Reproduction needs test setup knowledge, localization needs "examples of where similar symptoms were previously mapped in the codebase", refinement needs failed-to-fixed patch histories (p. 4). No counts per stage are given in the text, although the abstract says repositories "may contain many reproduction experiences but few patch or refinement experiences" (p. 1).

### III. Method (pp. 4-5)

The repair goes through five stages: issue reproduction, fault localization, patch generation, patch refinement, validation. Before the prompt for each stage is built, three retrieval steps run (p. 4).

**A. Coverage-Aware Retrieval, CAR (pp. 4-5).**
- Idea: prefer same-repository memories. Widen the search only when there are too few.
- Notation: M_r same-repository memories, M_c memories from other repositories, M_t memories of the same repair type, k minimum number of candidates, B cap on cross-repository candidates, A_s a stage-specific "admission rule" (p. 4).
- Equation 1 (p. 4): the candidate pool is M_r if it has at least k items. Otherwise M_r plus M_c. If that is still under k, add M_t.
- Algorithm 1 (p. 5) does the same and removes duplicates at the end.
- CAR only builds a candidate pool. It "does not determine which memories will ultimately be used" (p. 4).
- Not explained: what the admission rule A_s checks, how the repair type t of an issue is decided, and how the cross-repository candidates are chosen up to the cap.

**B. Quality-Aware Selection, QAS (pp. 4-5).** Four signals per candidate memory:
- Relevance: BM25 over stage-specific fields, following ExpeRepair's retrieval. Example: patch generation compares issue text with past patches; reproduction compares issue text with past test cases (p. 5).
- Repair utility: whether the memory comes from a successful outcome (reproduced the issue, made a valid patch, passed verification). Taken from outcomes stored in the memory (p. 5).
- Specificity: how much concrete content the memory has. In the implementation this is just "trajectory length" (p. 7).
- Redundancy: exact duplicates removed, then near-duplicates filtered by token-level Jaccard similarity (p. 5). No threshold given.
- Equation 2 (p. 5): Q(m) = R(m) + U(m) + S(m) - D(m). The equation has no weights. The implementation section says it is a weighted sum with relevance plus utility weighted 0.8 in total and specificity plus redundancy 0.2 in total (p. 7). The exact four weights are not given.
- The top-ranked memories are kept. There is no minimum quality score. So some memories are always passed on.

**C. Stage-Aware Routing, SAR (p. 5).**
- Memory is split into five partitions, one per stage (reproduction, localization, generation, refinement, validation). Each stage reads only its own partition. Equation 3 is just "pick the partition for stage s" (p. 5).
- Stage labels come from ExpeRepair's memory construction (p. 7). So SAR is a filter on an existing label, not a learned router.

What "adaptive" means here: the scope of the search widens when the same-repository pool is small. It does not mean the system decides when to use memory and when not. There is no abstention step anywhere in Section III.

### IV. Experiments (pp. 5-9)

**A.1 Benchmarks (p. 6).** SWE-Bench-Lite: 300 real GitHub issues from popular Python repositories. SWE-Bench-Verified: 500 human-validated issues.

**A.2 Baselines (p. 6).** Agent-based: SWE-agent, Aider, AutoCodeRover, SpecRover, OpenHands, DARS. Pipeline-based: Agentless, PatchPilot. Memory-based: ExpeRepair, "the closest baseline". AdaRepair-Mem "keeps the same repair setting but replaces its retrieval strategy" (p. 6). Table I's caption says baseline results "are taken from the corresponding papers and the official SWE-Bench leaderboard" (p. 6). So the main ExpeRepair numbers appear to be copied, not re-run.

**A.3 Metrics (p. 6).**
- Pass@1: percent of issues resolved on the first attempt.
- Average cost: inference cost per issue in USD.
- Token efficiency: "resolved tasks per 1,000 input tokens".
- ESR: percent of generated reproduction scripts that run without errors.

**A.4 Implementation details (pp. 6-7).**
- "We follow ExpeRepair's memory construction mechanism and repair pipeline, replacing only its retrieval strategy" (p. 6). This is the only description of how the memory is built. Nothing in this paper says which issues the memory comes from, or in which order.
- k_same = 10. Cross-repository pool capped at k_cross = 50 (p. 7).
- Top-3 memories selected per repair stage (p. 7).
- The design choices "were validated on a small held-out set of 24 issues (6 from each coverage group) before being applied to the main evaluation" (p. 7). There are only three coverage groups, so 6 per group gives 18, not 24. It is not said whether these 24 issues are part of the benchmark test sets.

**B.1 Overall performance (p. 7, Table I on p. 6).** Against ExpeRepair with the same LLM pair (Claude 3.5 Sonnet + o4-mini): Verified pass@1 57.2% to 63.2% (+6.0 points), cost $1.74 to $1.52. Lite 48.3% to 51.0%, cost $1.89 to $1.67. The authors read the lower cost as proof the gain is not from bigger prompts or more exploration (p. 7).

**B.2 Ablation (p. 7, Table IV on p. 9).** A "fixed 24-instance diagnostic subset from SWE-Bench-Verified" built from four outcome groups with six issues each: BaseMemo-resolved, AdaRepair-Mem-resolved, BaseMemo-unresolved, AdaRepair-Mem-unresolved (p. 7). Removing QAS gives the largest pass@1 drop. Removing SAR lowers pass@1 and ESR and raises cost. "BaseMemo" is used as a name for the base memory system without a definition; it seems to mean ExpeRepair's original retrieval.

**B.3 Repository coverage analysis (pp. 7-8, Table III).** A "fixed 150-instance stratified subset from SWE-Bench-Verified". Repositories are grouped by "the number of available repair memories before evaluation": django and sympy (high), flask and sphinx (medium), astropy and matplotlib (low) (pp. 7-8). The gain is largest in the medium group (41.2% to 52.3%).

**B.4 Token efficiency (p. 8, Fig. 5).** AdaRepair-Mem is higher on all six repositories. Examples: astropy 0.95 to 2.12, sympy 2.23 to 3.04, flask 2.30 to 3.14 (p. 8).

**B.5 Generalization across LLMs (p. 8).** 24-instance subset of Verified, eight per coverage level. Models: Kimi 2.5, Claude 4 Sonnet, Claude 3.5 Sonnet, DeepSeek R1. The text says the bar chart "consistently favors AdaRepair-Mem". No numbers in the text. The figure for this is not among the captions I could find in the extracted text.

**B.6 Cumulative resolution rates (p. 8, Fig. 7 on p. 9).** Running resolution rate across 12 Python repositories in Verified. On django the rate "stabilizes after about 50 processed issues". SymPy stays "above 60% for most of the process". Astropy and matplotlib curves "fluctuate more because of smaller sample sizes" (p. 8). The text says this "supports RQ1", but the paper never defines any research questions. The phrase "processed issues" suggests issues are handled one after another, with the memory updated after each (see Fig. 3 caption, p. 3). The order of processing is not stated.

**B.7 File localization analysis (pp. 8-9, Table II on p. 7).** On SWE-Bench Lite, AdaRepair-Mem is compared with Agentless Lite and RepoRepair. File retrieval is similar for all three (94% to 96%). File localization: 92.67% for AdaRepair-Mem, 79.00% for RepoRepair, 74.67% for Agentless Lite (p. 9). The authors credit SAR for routing localization examples to the localization stage. There is no comparison with ExpeRepair or with a no-memory version of the same pipeline here.

**B.8 Intersection analysis (p. 9, Fig. 6 on p. 8).** Seven systems together resolve 393 unique instances. 94 are solved by all seven. 73 instances are in small intersection groups left out of the figure (p. 9). The benchmark is not named (393 is more than 300, so it should be Verified). The six baselines are not named in the text. The number solved only by AdaRepair-Mem is not given in the text.

**B.9 Stage-specific memory records (p. 9, Fig. 8 on p. 10).** Each memory stores "the issue, retrieved context, generated artifact, failure feedback, and successful output". Retrieved context and failure feedback are said to be "the most informative for future retrieval" (p. 9). No experiment supports this ranking of fields.

### V. Related Work (pp. 9-10)

- A. Repository-level repair: agent-based and pipeline-based systems treat each issue as independent (p. 9).
- B. Memory-augmented repair: names HAFix, SWE-Exp, ExpeRepair and ConRAD as repository-level memory systems that "have validated the value of historical repair experience" (p. 9). Claimed gap: no prior work treats retrieval as one policy over coverage, quality and stage.
- C. Research gaps (p. 10): three questions, "which memories to retrieve, where to retrieve from, and when to use them". "When" means which repair stage. It does not mean "whether to use memory for this issue".

### VI. Conclusion (p. 10)

Repeats the claims: experiences are useful but uneven across repositories, vary in quality, and do not match stages. No limitations, no threats to validity, no future work.

### VII. Data Availability (p. 11)

An "anonymous replication package" at `https://anonymous.4open.science/r/AdaRepair-Mem-EB46/`. The description lists "controlled benchmark, seeded and held-out fault results, benign-transformation results, ablation data, diagnostic and witness data, runtime data" and "external-witness summaries" (p. 11). None of these (seeded faults, benign transformations, witnesses) appear anywhere in this paper. The paragraph looks like it was copied from a different paper.

### References (pp. 11-12)

60 references. No appendix.

## Tables and figures explained

**Table I (p. 6): main comparison.** Values are pass@1 in percent and average cost in USD per issue.

| Method | Lite pass@1 | Lite cost | Verified pass@1 | Verified cost |
| --- | --- | --- | --- | --- |
| ExpeRepair | 48.3 | 1.89 | 57.2 | 1.74 |
| AdaRepair-Mem | 51.0 | 1.67 | 63.2 | 1.52 |

- Meaning: +2.7 points on Lite is about 8 more issues out of 300. +6.0 points on Verified is about 30 more issues out of 500 (my arithmetic from the percentages).
- Cost falls by $0.22 per issue on both benchmarks, about 12% to 13%.
- This is the only full-benchmark with/without comparison, and it compares two retrieval policies. Both sides use memory. There is no "no memory" row for the same pipeline.
- One run each. No confidence interval, no repeated runs, no significance test. A 2.7-point gap on 300 issues is small enough that run-to-run variation of an LLM agent could explain a good part of it.
- Other rows (all p. 6): SWE-agent 23.0 / 33.6, Aider 26.3 (Lite only), AutoCodeRover 30.7 (Lite only), SpecRover 31.0 / 46.2, Agentless-1.5 40.7 / 50.8, OpenHands 41.7 / 53.0, PatchPilot 45.3 / 53.6, DARS 47.0 (Lite only, cost $12.24). These use different LLMs, so they are not a clean comparison.

**Table II (p. 7): file localization on SWE-Bench Lite.** Percent of issues, per repository. AL = Agentless Lite, RR = RepoRepair.

- Totals (300 issues): file retrieval 96.33 (AL), 94.00 (RR), 94.00 (AdaRepair-Mem). File localization 74.67 (AL), 79.00 (RR), 92.67 (AdaRepair-Mem).
- Meaning: 92.67% of 300 is 278 issues with the right file, against 237 for RepoRepair and 224 for Agentless Lite (my arithmetic).
- Biggest gaps: matplotlib 95.65 vs 43.48 (AL) and 69.57 (RR), 23 issues. pytest 100 vs 5.88 (RR), 17 issues. scikit-learn 95.65 vs 65.22 (AL), 23 issues. django 92.98 vs 85.09 and 87.72, 114 issues.
- Where it is not best: psf/requests 83.33 vs 100 for RR (6 issues). pylint 83.33 vs 100 for AL (6 issues). On file retrieval it is lowest on sympy (88.31 vs 94.81 for AL).
- The two metrics are not defined. For pytest, AdaRepair-Mem has 94.12% file retrieval but 100% file localization. If localization is a later step that picks from the retrieved files, it should not be higher. So the two columns probably measure different things, and the paper does not say what.
- RepoRepair at 5.88% on pytest (1 of 17) looks like a broken run, not a real ability gap. It inflates the overall difference.
- This table does not show what memory adds. The compared systems differ in the whole pipeline. The claim that the gain comes from memory or from SAR (p. 9) is not tested.
- Interesting for us: matplotlib has only 1 memory record in Table III yet gets 95.65% localization. If that count also holds for the Lite run, the same-repository memory cannot be the cause. Either cross-repository memory or the base pipeline is doing the work.

**Table III (p. 7): pass@1 by memory coverage level.** 150-issue subset of Verified.

| Coverage | Repositories (memories) | BaseMemo | AdaRepair-Mem | Gain |
| --- | --- | --- | --- | --- |
| High | django (82), sympy (31) | 63.1% | 65.8% | +2.7 |
| Medium | flask (18), sphinx (15) | 41.2% | 52.3% | +11.1 |
| Low | astropy (3), matplotlib (1) | 55.3% | 58.3% | +3.0 |

- This is the only place with memory counts per repository. The spread is 82 to 1, so memory really is uneven. But only six repositories are shown, hand-picked two per level.
- The "more memory is not always better" evidence, as far as the text goes, is this: the base system scores 55.3% on the low-memory group and only 41.2% on the medium-memory group. More memory did not give a higher score. But repositories differ in difficulty, so this does not separate "memory amount" from "repository hardness". The authors' own reading is only that "repair performance is not determined by memory quantity alone" (p. 8).
- The low-memory group, which the method is designed for, gains only 3.0 points. The headline claim of helping "under-covered repositories" rests mostly on the medium group.
- Group sizes are not given. I checked the arithmetic: no group size up to 150 gives both 41.2% and 52.3% as a plain "resolved / issues" ratio. The high pair needs 111 or 149 issues and the low pair needs 103 or 132, which cannot fit together in 150. So these numbers are probably averages (over repositories or runs), and the paper does not say which.
- No uncertainty. With small groups, 3 points can be one or two issues.

**Table IV (p. 9): ablation on 24 issues.** pass@1 %, ESR %, average cost USD. The extraction merged two columns in some rows; values below are my reading (see "To verify").

| Variant | Lite pass@1 | Lite ESR | Lite cost | Verified pass@1 | Verified ESR | Verified cost |
| --- | --- | --- | --- | --- | --- | --- |
| AdaRepair-Mem | 75.0 | 75.0 | 2.55 | 70.8 | 75.0 | 2.18 |
| w/o CAR | 75.0 | 62.5 | 2.43 | 50.0 | 62.5 | 2.13 |
| w/o QAS | 58.3 | 50.0 | 2.70 | 45.8 | 75.0 | 2.54 |
| w/o SAR | 66.7 | 45.8 | 2.70 | 62.5 | 66.7 | 2.39 |
| baseline | 45.8 | 45.8 | 2.91 | 45.8 | 50.0 | 2.78 |

- With 24 issues, one issue is 4.2 points. 70.8% is 17 of 24, 45.8% is 11 of 24.
- The subset was picked using the outcomes of the two systems being compared (six issues from each of four resolved/unresolved groups, p. 7). So the gap between the full system and the baseline on this subset is partly built in by the selection. It is not an unbiased estimate.
- Removing CAR does not change pass@1 on Lite (75.0 both). On Verified it drops by 20.8 points, which is 5 issues.
- Removing QAS on Verified falls to 45.8, the same as the baseline. This is the nearest thing in the paper to evidence that similarity-only selection lets in bad memories. But it is 6 issues out of 24, on a subset chosen by outcome.
- The text says "the lowest cost" for the full system, but w/o CAR is cheaper in both columns (2.43 vs 2.55 and 2.13 vs 2.18).
- The text says the ablation subset is from Verified, yet the table has a Lite column too. The source of the Lite 24 is not explained.
- Costs here ($2.18 to $2.91) are higher than the full-benchmark averages ($1.52 to $1.89), so this subset is harder or longer than average.

**Fig. 1 (p. 1).** Sketch comparing a unified memory with the adaptive pipeline. No data.

**Fig. 2 (p. 2).** Motivational study. Captions only: (a) "Imbalanced memory stock across different projects"; (b) "Repair performance grows with the upper bound of available same-repository memory"; (c) "Low-memory repositories are more sensitive to memory capacity restrictions". The plotted values are not in the text. Panel (b) seems to say more memory helps, which sits badly with Observation 2.

**Fig. 3 (p. 3).** System overview. Important sentence in the caption: "After patch execution and validation, new repair trajectories are updated back to the memory pool for future retrieval." So the memory grows during the run with the trajectories of the issues being evaluated.

**Fig. 4 (p. 6).** Sketch comparing previous memory-based repair with AdaRepair-Mem. No data.

**Fig. 5 (p. 8).** Token efficiency per repository. Three pairs given in the text (astropy 0.95 to 2.12, sympy 2.23 to 3.04, flask 2.30 to 3.14). The stated unit is "resolved tasks per 1,000 API input tokens". Values of 2 to 3 resolved tasks per 1,000 input tokens are not believable for an agent that spends about $1.5 per issue, so the real unit must be something else (maybe per million tokens). Treat these as relative only.

**Fig. 6 (p. 8).** Overlap of resolved instances across seven systems: 393 unique resolved, 94 by all, 73 in omitted small groups (p. 9).

**Fig. 7 (p. 9).** Cumulative resolution rate per repository on Verified, 12 repositories. Described in words only.

**Fig. 8 (p. 10).** Five example memory records, one per stage. Fields: memory_id, repair_stage, issue, retrieved_context, generated_test_or_patch, failure_feedback, successful_output. The example issues are from sphinx, requests and pytest, for instance "GET sends Content-Length" and "caplog.clear breaks synchronization" (p. 10). These are repositories in the benchmark. The paper does not say whether the stored issues are benchmark instances.

**Fig. 9 (p. 10).** Two solved cases from SymPy and Django. Content not in the text.

## Key findings to cite (with page numbers)

- pass@1 on SWE-Bench-Verified: 63.2% vs 57.2% for ExpeRepair, same LLMs, a gain of 6.0 points; average cost $1.52 vs $1.74 (p. 6 Table I, p. 7).
- pass@1 on SWE-Bench-Lite: 51.0% vs 48.3%; cost $1.67 vs $1.89 (p. 6 Table I).
- Memory records per repository range from 82 (django) and 31 (sympy) down to 3 (astropy) and 1 (matplotlib); flask 18, sphinx 15 (p. 7 Table III).
- By coverage level, pass@1 for base vs adaptive: high 63.1% to 65.8%, medium 41.2% to 52.3%, low 55.3% to 58.3% (p. 7 Table III, p. 8).
- The base memory system does better on the low-memory group (55.3%) than on the medium-memory group (41.2%) (p. 7 Table III).
- File localization on SWE-Bench Lite: 92.67% vs 79.00% (RepoRepair) and 74.67% (Agentless Lite); file retrieval is 94% to 96% for all three (p. 7 Table II, p. 9).
- Ablation on 24 issues (Verified): full 70.8%, without CAR 50.0%, without QAS 45.8%, without SAR 62.5%, baseline 45.8% (p. 9 Table IV).
- Retrieval settings: k_same = 10, cross-repository cap 50, top-3 memories per stage, relevance plus utility weighted 0.8 and specificity plus redundancy 0.2 (p. 7).
- Seven systems jointly resolve 393 unique instances; 94 are solved by all (p. 9).
- New trajectories are written back into the memory pool after validation (p. 3, Fig. 3 caption).

## Quotable sentences

> "more memory does not monotonically lead to higher repair success, suggesting that relevance, quality, and redundancy matter more than raw memory volume." (p. 1)

> "the key to memory-augmented repair is not simply accumulating more experiences, but retrieving the right experiences for the right repair context." (p. 1)

> "Highly similar memories can still be unhelpful or misleading, while redundant memories consume context without providing additional guidance." (p. 2)

> "A retrieved memory can be similar but unsuccessful, correct but too generic, or relevant to a different repair stage." (p. 3)

> "This imbalance makes the effectiveness of memory-augmented repair depend heavily on repository-specific memory availability rather than on the intrinsic usefulness of historical repair knowledge." (p. 3)

> "We follow ExpeRepair's memory construction mechanism and repair pipeline, replacing only its retrieval strategy." (p. 6)

> "After patch execution and validation, new repair trajectories are updated back to the memory pool for future retrieval." (p. 3)

## Methodology weaknesses and things glossed over

- No uncertainty anywhere. One run per setting, no repeated runs, no confidence intervals, no tests. The Lite gain is about 8 issues of 300. This is the same weakness our reviewers raised for us (R3.1, R3.12).
- Memory origin is not described. The paper only points to ExpeRepair. It does not say which issues produced the memory, how many records exist in total, or whether benchmark issues are in it.
- No time order. Nothing says a memory must come from an issue older than the one being repaired. Cross-repository fallback makes this worse, because a record from another project could be from any date. A fix that was made after the target issue was filed could inform the repair.
- Possible leakage through write-back. Trajectories of evaluated issues are added to the pool (p. 3). The "utility" signal marks a memory as successful. The paper does not say whether "successful" is judged by the agent's own tests or by the benchmark's hidden tests. If it is the second, test-set labels flow into later repairs.
- Tuning set unclear. Settings were "validated on a small held-out set of 24 issues (6 from each coverage group)" (p. 7). The count does not add up with three groups, and the paper does not say these issues were removed from the main evaluation.
- Ablation subset chosen by outcome. Picking issues by which system solved them biases the full-vs-baseline gap on that subset.
- Main baseline numbers are taken from other papers and the leaderboard (p. 6 caption), so the 57.2% and 48.3% ExpeRepair figures may come from a different run setup, date and API version than the new system's numbers.
- Observation 2 (more memory does not help) has no direct test. There is no experiment that varies memory size for a fixed repository and measures success. The text of Observation 2 has no numbers, and the Fig. 2(b) caption points the other way.
- Observation 3 (stage imbalance) has no numbers in the text.
- Abstract claims not measured: "reduces noisy memory retrieval" and "better supports failed-to-fixed patch refinement" (p. 1). No noise metric and no refinement-stage result is reported.
- No analysis of misleading memories. No count of cases where a retrieved memory made the repair worse, no examples of harmful retrievals, no per-issue win/loss table between base and adaptive.
- No "no memory" condition on the same pipeline. So the paper cannot say how much memory helps at all, only that one retrieval policy beats another.
- Table III percentages do not match any simple group size inside a 150-issue subset. How they were computed is not said.
- Table II compares against systems that are not the memory baseline, so it says nothing about memory. One baseline value (5.88% on pytest) looks broken.
- Token efficiency unit is not believable as written.
- Equation 2 is unweighted but the implementation is weighted; exact weights, Jaccard threshold, admission rule A_s and repair-type assignment are all missing.
- "RQ1" is mentioned (p. 8) but no research questions exist in the paper. The Data Availability text describes artifacts of a different study (p. 11). The conclusion says "AdaRepair-Mem, denoted as AdaRepair-Mem" (p. 10). These signs of hasty writing lower my trust in the details.
- No limitations or threats-to-validity section. Only Python, only SWE-Bench, which is widely suspected of being in LLM training data; the paper cites SWE-rebench [38] on decontamination but does not discuss it for its own results.

## Open questions the paper leaves

- For a given issue, does a truly useful earlier case exist in the pool at all? The paper counts records per repository, not useful precedents per issue. Our study question (1) measures exactly this.
- When the same-repository pool is empty or tiny, is cross-repository memory actually helpful, neutral or harmful? Low-coverage gain is only 3.0 points with no error bar. Our "precedent exists / none / only look-alikes" split would answer this.
- Should the system sometimes use no memory? Never tested. Our abstention question (4) is open.
- How often does a similar-looking but wrong memory hurt? Only asserted. Our look-alike condition would measure it.
- Does the gain survive a strict time-ordered pool with no benchmark issue and no later fix inside? Not tested. Our time-ordered design answers it.
- Does memory help localization specifically, compared with the same pipeline without memory? Table II does not test this. Our question (3) does.
- Do humans agree that the retrieved memories are relevant? No human check. Our question (5).
- Is the result stable across runs and seeds? Not reported.
- Does it hold outside Python and outside SWE-Bench, for example on Jira-tracked projects? Not tested.

## How we can use it

- **Related-work sentence (draft):** Recent memory-augmented repair systems report that stored repair experiences are spread very unevenly across repositories and that adding more of them does not reliably raise repair success (Luo et al., 2026). These reports come from agent trajectory memories on SWE-Bench, with single runs and no time-ordered pool, and they do not measure how often a useful precedent exists for an issue or what happens when only look-alike cases are retrieved.
- **Method to borrow:**
  - Stratifying results by how much memory a repository has (high / medium / low). We can do the same but per issue, by whether a precedent exists.
  - The quality signals (success of the past case, specificity, redundancy) as cheap baselines for a "should we trust this memory" score.
  - Co-reporting cost per issue next to accuracy in the main table.
- **Compare with our results:** Their only memory-size numbers are 82 / 31 / 18 / 15 / 3 / 1 records for six repositories (p. 7). We can report the same kind of spread for real issue trackers, with time order. Their with/without gap is 2.7 to 6.0 points between two retrieval policies (p. 6). Our study should report gaps with confidence intervals, and include a no-memory arm.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): shows that the closest recent work asserts "memory can mislead" and "more memory is not better" without measuring either. A measurement study with time-ordered real issues fills a gap this paper leaves open.
  - R1.5 (comparison with other systems): it is a repair-level system, not an incident-level one. It is useful as a neighbouring-field comparison point, and its retrieval policy (BM25 plus success plus de-duplication, top-3) is simple enough to re-implement as a baseline.
  - R2.7 (cost): gives a model for cost reporting (average USD per issue in the main table). It also shows what to avoid: an unclear token-efficiency unit and no memory-building cost.
  - R3.1, R3.12 (multiple runs): a negative example. Single runs with no variance are what our reviewers objected to.

**Which of our five study questions does it answer?**

1. How often a useful earlier issue exists at filing time: **not at all.** It counts memory records per repository for six repositories (p. 7). It does not check usefulness per issue and has no notion of filing time.
2. Whether it can be retrieved: **not at all** as a measurement. There is no retrieval metric (no recall, no hit rate), because there is no ground truth for which memory is the right one. Only end-to-end repair success is reported.
3. What it changes for fix localization, split by precedent exists / none / only look-alikes: **partly, and weakly.** Table II gives file localization numbers (p. 7), but against other systems, not with vs without memory, and with no split by precedent. Table III's coverage levels are a rough stand-in for "more or less precedent" at repository level, for repair success, not localization.
4. Abstention: **not at all.** The system always retrieves and always injects the top-3 per stage. When local memory is thin it adds more from elsewhere.
5. Human check: **not at all.** No human judgment of retrieved memories.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about code repair on SWE-Bench and uses no traces, logs or metrics. One loose idea carries over: an agent that analyses traces could keep per-stage memories (for example "how a similar symptom was localized before") instead of one shared pool, and the same caution applies that a similar-looking past case can mislead.

## To verify

- arXiv id (search hint: 2609.20130), submission date, year and any venue. None is printed in the extracted text. The year 2026 is inferred from the search hint and from references dated 2026.
- Fig. 2 values: memory counts per project in panel (a), and the curves in panels (b) and (c). Not recoverable from the text. Check whether panel (b) really shows performance rising with memory, which would weaken Observation 2.
- Fig. 5, Fig. 6, Fig. 7, Fig. 9 and the LLM generalization bar chart: values not recoverable from the text. The generalization figure has no caption in the extracted text; check the PDF for it.
- Table IV: in the extraction the Lite cost and the Verified pass@1 are joined for four rows (for example "2.4350.0"). I split them as cost 2.43 and pass@1 50.0, and the same way for the other rows. Check against the PDF.
- Table II total row is partly joined ("96.3394.00"). I read it as 96.33, 94.00, 94.00 for file retrieval, which matches the text on p. 9 ("94%-96%").
- Table III: how the percentages were computed and the number of issues per coverage group. Also whether SWE-Bench-Verified has enough flask issues for a meaningful medium group.
- Whether the memory pool contains SWE-Bench instances and whether there is any time ordering. This needs ExpeRepair (Mu et al., reference [23], Proc. ACM Softw. Eng. 3, FSE, pp. 3954-3976, 2026, as listed on p. 11) and the replication package.
- Whether the anonymous replication link works and matches this paper, since the Data Availability text describes different artifacts.
