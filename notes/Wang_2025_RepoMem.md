# RepoMem: code localization with repository memory (commit history as agent memory)

## Citation

- **APA:** Wang, B., Xu, W., Li, Y., Gao, M., Xie, Y., Sun, H., & Chen, D. (2026). Improving code localization with repository memory. In *International Conference on Learning Representations (ICLR 2026)*. {pages, URL, DOI: to verify}
- **In-text:** (Wang et al., 2026)
- **PDF:** `referenced-research-papers/Wang_2025_RepoMem.pdf`
- **Version:** The page header of every page says "Published as a conference paper at ICLR 2026" (p. 1). So this is the camera-ready style version. The arXiv id 2510.01003 (2025 preprint) comes from our search metadata only; it is not printed in the text I read. Page numbers below are the pages of this 20-page PDF.
- **Cite key:** wang2026repomem <!-- file name says 2025 (arXiv year); the paper itself says ICLR 2026. Pick one year and keep it. -->

```bibtex
@inproceedings{wang2026repomem,
  author    = {Wang, Boshi and Xu, Weijian and Li, Yunsheng and Gao, Mei and Xie, Yujia and Sun, Huan and Chen, Dongdong},
  title     = {Improving Code Localization with Repository Memory},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2026},
  pages     = {},
  url       = {},
  doi       = {}
}
```

Affiliations (p. 1): The Ohio State University (Wang, Sun) and Microsoft (Xu, Li, Gao, Xie, Chen). First author did the work as a Microsoft intern (p. 1 footnote).

## Why it matters for our paper (2-4 lines)

This is the closest published system to our "incident memory" idea: it gives an LLM agent a memory of past commits and linked issues and measures fix-file localization with and without it. It reports one negative result (memory hurts on short-history repositories, -13.1 points) but never measures whether a useful precedent exists, never splits results by that, and has no abstention. So it is the main system to cite in related work and the main thing our measurement study must go beyond (N.1, R1.5). It also gives a cost comparison we can mirror (R2.7).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method paper (agent tool add-on) with a small empirical evaluation |
| Data source | SWE-bench-verified; a subset of SWE-bench-live; git commit history and linked GitHub issues of each repository (p. 6) |
| Scope (country, system, domain) | Open-source Python repositories; file-level bug/issue localization |
| Period | Not stated. Memory = the 7,000 commits before each issue's base commit (p. 6) |
| Sample size (N, unit) | 500 issues from 12 repositories (SWE-bench-verified); 130 issues from 62 repositories (SWE-bench-live subset) (p. 6) |
| Main method | LocAgent (ReAct agent over a code graph) plus 4 memory tools: SearchCommit, ExamineCommit, ViewSummary, SearchSummary. BM25 retrieval over commit messages (p. 5) |
| Evaluation (metric, baseline) | File-level Acc@1/3/5 (top-k files must cover ALL ground-truth files). Baselines: CodeRankEmbed, Agentless, LocAgent. GPT-4o (2024-05-13) (p. 6) |
| Main finding (one line, with number) | Acc@5 71.6 -> 76.5 on SWE-bench-verified and 63.1 -> 66.2 on SWE-bench-live; but 67.4 -> 54.3 (-13.1) on the group of repositories with under 10K commits (p. 7) |

## Section-by-section notes

### Abstract (p. 1)

- Claim: current localization agents handle each issue "from scratch", with no memory of the repository.
- Idea: build a non-parametric memory from the commit history. It holds (1) recent past commits and their linked issues, and (2) LLM-written summaries of the most actively edited files.
- Result claim: this "can significantly improve LocAgent" on SWE-bench-verified and SWE-bench-live. Note the word "significantly" is used with no statistical test anywhere in the paper.

### 1. Introduction (pp. 1-3)

- Motivation by analogy with human developers, who remember what modules do and which bug types map to which fix locations (p. 1).
- Motivating example: `django__django-14580` (migration writer misses an import). LocAgent finds early entities but stops too soon and gives the wrong location (p. 3, Figure 2). The authors say a plain keyword search ("migration", "import") over commit messages already finds related past patches, and the target file shows up as a frequently edited file (p. 2).
- Two memory types (p. 3):
  - Episodic memory: past commits plus linked data, searched by matching the query against commit messages; single commits can be opened to see the patch and linked issues.
  - Semantic memory: the most frequently edited files get an LLM-written summary of what they do.
- Three contributions listed (p. 3): naming the lack of long-term memory as a limit; using commit history as the memory source; showing gains in localization.
- What this means: the intro only argues from one hand-picked success case. It gives no count of how often a related past commit exists.

### 2. Related work (p. 4)

- 2.1 Code localization: three families. Retrieval-based (CoRNStack / CodeRankEmbed as state of the art), agentic (LocAgent as state of the art), procedural (Agentless).
- 2.2 Just-in-time defect prediction (JiT-SDP): the authors borrow the idea that "hotspots" (frequently changed files) and past commit context show where defects are (p. 4). This is their justification for the semantic memory.
- 2.3 Memory-enhanced agents: closest prior work is SWE-Exp (Chen et al., 2025a), which distills knowledge from the agent's own past trajectories. RepoMem differs by using the repository's commit history instead of agent experience (p. 4).
- Missing from related work: classic bug-localization work that already uses past bug reports and fix history (for example BugLocator-style "similar bugs" scores, history-based IR localization) is not cited. Only JiT-SDP is. This is a gap we can point out.

### 3. Repository memory (pp. 4-6)

**3.1 Episodic memory of past commits (p. 5)**

- Content: code patches, commit messages, timestamps, links to associated issues.
- Temporal rule: "The corpus only includes commits made prior to the issue to be resolved (to avoid contamination)." (p. 5). In the setup this is made concrete: the 7,000 commits before the issue's base commit (p. 6).
- Leakage filter: they also remove issues "that have overlapping text with the test instance" and the commits linked to those issues (p. 5). How overlap is measured, and what threshold, is not stated.
- Tool `SearchCommit(query, top_k)`: BM25 over **commit messages only**. Returns commit SHA, message, and the list of files changed (p. 5). So the issue text and the diff are not searched; they are only visible after opening a commit.
- Tool `ExamineCommit(id)`: returns the full diff and any linked issues (p. 5).
- What this means for us: the memory unit is a commit, not an issue. A past issue is reachable only if a commit links to it. The search result already shows the changed files, so a matching commit directly hints at fix files.

**3.2 Semantic memory of active code functionality (p. 5)**

- Take the top-k most edited files from the commit history (k = 200, p. 6). For each, an LLM reads the code and writes a high-level summary.
- Tool `ViewSummary(file_name)`: cached summary of one file, if it is in memory.
- Tool `SearchSummary(query, top_k)`: keyword search over all summaries, returns (file, summary) pairs.
- Rationale: frequently changed files are more defect-prone (cites Nagappan & Ball 2005, Zhao et al. 2023) (p. 5).
- What this means: this part is mostly a "popular files" prior with a text description. It is not memory of past incidents.

**3.3 Integration with LocAgent (pp. 5-6)**

- LocAgent is a ReAct loop with three tools: SearchEntity, TraverseGraph, RetrieveEntity (p. 6).
- RepoMem only adds the four memory tools to the action space. The agent decides when to call them. The task prompt is the unchanged LocAgent prompt (p. 20, Appendix D).
- What this means: memory use is optional and not instructed. The paper does not report how often the agent actually calls each memory tool per instance in numbers (Figure 3 shows a distribution, but I could not recover the values).

### 4. Experiments (pp. 6-9)

**4.1 Setup (p. 6)**

- SWE-bench-verified: 500 examples, 12 repositories.
- SWE-bench-live: intersection of its 'lite' and 'verified' splits, keeping only instances that change five or fewer files: 130 examples, 62 repositories. This is about 2 examples per repository on average.
- Metric: Acc@k = share of examples where the top-k predicted files **completely cover** the ground-truth files. This is strict: a multi-file fix needs all files in the top k.
- Model: GPT-4o (2024-05-13) for everything.
- Memory: 7,000 commits before the base commit; top 200 most edited files for summaries. The authors call the fixed window "a straightforward heuristic" and leave time-decay or co-change filtering to future work.
- Not stated: number of runs, temperature, seeds, step or cost budget.

**4.2 Main results (pp. 6-7)** - see tables section below for the numbers.

- Text claim: Acc@5 76.5% on SWE-bench-verified, "a 4.9% absolute improvement" over LocAgent (p. 6).
- Ablation: episodic-only and semantic-only each beat LocAgent at Acc@5; both together are best (p. 7).
- Per-repository claim: "repositories with a rich commit history benefit the most" and for the "others" group "performance degrades" (p. 7).
- Authors' explanation of the drop: "This is likely because the memory contains too little relevant information, and the agent's exploration of this sparse history can be more distracting than helpful." (p. 7). The word "likely" matters: this is a guess. No experiment tests it.

**4.3 Analysis (pp. 7-9), SWE-bench-verified only**

- Shift in agent behavior (p. 7, Figure 3): with memory the agent uses TraverseGraph and RetrieveEntity less. The authors read this as "hypothesis-driven investigation". Exact shares are in the figure only (not recoverable from text).
- Efficiency (pp. 7-8, Table 3, Figure 4): cost per example goes up in all four outcome groups. The biggest rise is where LocAgent fails. Per-example cost has high variance; some examples get much cheaper, some much more expensive. The authors say the expensive ones are "likely on problems where the memory proved fruitless and only added overhead and distractions" (p. 8).
- Future direction they name (p. 8): train agents to decide when to use memory, by first judging how novel the problem is.
- Retrieval methods (pp. 8-9, Table 4): on django only, BM25 with an "LLM-based tokenizer that recognizes code entity names" beats BM25 with whitespace tokens, which beats dense retrieval with GritLM-7B. Their explanation: code vocabulary is rigid; `MigrationWriter` and `OperationWriter` are close in embedding space but different in function (p. 9).
- Error analysis (p. 9): "small-scale", no counts, no sample size. Main failure mode: memory retrieval gives little useful information, "either the novelty of the issue or shortcomings in the retrieval methods". Irrelevant results "pollute its reasoning context and distract it". They say this "can lead to performance worse than the baseline, as observed in repositories with sparse histories (Table 2)".

### 5. Conclusion (p. 9)

- Calls the work "an initial step". Repeats the gain and the behavior shift. No limitations paragraph. There is no "Limitations" or "Threats to validity" section anywhere in the paper.

### Ethics and reproducibility statements (p. 10)

- Public datasets only, no human subjects.
- Code "will also be made publicly available upon publication" (p. 10). No URL in the text. So at the time of this PDF there is no artifact to check.

### Appendix A. Memory construction and operational costs (p. 14)

- A.1: summaries are written by running the LocAgent framework itself on each file, so the summarizer can look at other files. Cost: $0.23 per file on average (p. 14). With 200 files that is about $46 per repository snapshot (my multiplication, not a number in the paper).
- A.1 limitation admitted: episodic memory relies on explicit commit-issue links such as "Fixes #123". These links "can be noisy or missing", which "potentially lowers the recall of our memory retrieval" (p. 14). How many of the 7,000 commits have a linked issue is not reported.
- A.2 offline cost: on SymPy ("over 60k historical commits"), building memory took about 45 minutes: 37 minutes crawling, 8 minutes preprocessing and summary generation. "one-time setup cost per repository" (p. 14).
- A.2 online latency: on a random 50-example subset, 28.6 s average per instance; memory tools take 0.22 s per instance, LocAgent tools 0.37 s (p. 14). So tool time is negligible; LLM calls dominate.
- A.2 tool output sizes in tokens (p. 14): RetrieveEntity 7.10K, TraverseGraph 2.98K, SearchEntity 1.66K; SearchCommit 2.11K, ExamineCommit 1.81K, ViewSummary 1.67K, SearchSummary 6.18K.
- Glossed over: "one-time per repository" is not true under their own temporal rule. Each test issue has a different base commit, so the 7,000-commit window and the top-200 file list differ per issue. How summaries are reused or rebuilt across base commits is not explained.

### Appendix B. Additional results (pp. 14-15)

- B.1 sensitivity to K (django only). Django is described as "our primary repository for preliminary analysis and prototyping" (p. 14). Tables 5 and 6, see below.
- B.2 downstream issue resolution with the Agentless patch pipeline (10 candidate patches, re-ranked with tests), GPT-4o. Table 7, see below.
- B.3 tokenizer ablation per repository. Table 8, see below.

### Appendix C, D, E (pp. 15-20)

- C: Figures 5-8 show tool documentation and example outputs. These are images; the text extraction has only the captions.
- D: the task prompt is the original LocAgent prompt (Figure 9, image only).
- E: LLMs were used only to polish writing (p. 20).

## Tables and figures explained

**Table 1 (p. 7): main results, Acc@1 / Acc@3 / Acc@5**

| Method | Verified @1 | @3 | @5 | Live @1 | @3 | @5 |
| --- | --- | --- | --- | --- | --- | --- |
| CodeRankEmbed | 29.6 | 45.1 | 54.3 | 26.2 | 44.6 | 52.3 |
| Agentless | 53.3 | 67.8 | 71.4 | 40.0 | 60.0 | 62.3 |
| LocAgent | 64.8 | 70.4 | 71.6 | 59.2 | 60.8 | 63.1 |
| RepoMem (episodic-only) | 67.8 | 72.4 | 74.3 | 60.0 | 61.5 | 64.6 |
| RepoMem (semantic-only) | 65.0 | 71.0 | 72.8 | 56.9 | 61.5 | 63.9 |
| RepoMem | 68.6 | 74.5 | 76.5 | 60.8 | 63.9 | 66.2 |

What the numbers mean:
- Verified: memory adds +3.8 (Acc@1), +4.1 (Acc@3), +4.9 (Acc@5) points over LocAgent. On 500 issues, +4.9 points is about 24 more issues with all fix files in the top 5.
- Live: +1.6, +3.1, +3.1 points. On 130 issues, +3.1 points at Acc@5 is 4 issues (82 -> 86, my count from the percentages). +1.6 at Acc@1 is 2 issues. This is far too small to call "consistent gains" without a test. A paired test on 4 net changes out of 130 would not be significant.
- Semantic-only on Live Acc@1 is 56.9, **below** LocAgent's 59.2. So the hot-file summaries alone hurt top-1 on the newer, more varied benchmark. The paper text says semantic-only "also improves performance" (p. 7) and does not mention this drop.
- Episodic-only gives most of the gain on Verified: +2.7 of the +4.9 points at Acc@5. Semantic-only gives +1.2.
- Agentless is almost tied with LocAgent at Acc@5 (71.4 vs 71.6 on Verified; 62.3 vs 63.1 on Live). So the agent machinery mostly helps Acc@1.

**Table 2 (p. 7): Acc@5 per repository on SWE-bench-verified, sorted by average number of historical commits**

| Repo | #Examples | #Avg. commits | LocAgent | RepoMem | Diff |
| --- | --- | --- | --- | --- | --- |
| matplotlib | 34 | 43.9K | 76.5 | 82.4 | +5.9 |
| sympy | 73 | 39.8K | 69.9 | 72.6 | +2.7 |
| astropy | 22 | 31.2K | 86.4 | 86.4 | +0.0 |
| django | 231 | 29.2K | 72.3 | 79.7 | +7.4 |
| scikit-learn | 32 | 25.1K | 93.8 | 96.9 | +3.1 |
| sphinx | 44 | 17.2K | 47.7 | 59.1 | +11.4 |
| pytest | 18 | 12.4K | 61.1 | 77.8 | +16.7 |
| others (repos with < 10K commits) | 46 | 4.5K | 67.4 | 54.3 | -13.1 |

What the numbers mean:
- In issue counts (my arithmetic from the percentages): matplotlib +2, sympy +2, astropy 0, django +17, scikit-learn +1, sphinx +5, pytest +3, others -6. Django alone gives 17 of the 30 gained issues. Django is also the repository they prototyped and tuned on (p. 14).
- The "others" group loses about 6 of 46 issues (31 -> 25). The group is "the union of repos with less than 10K commits" (p. 7). The paper does not name the repositories in it and gives no per-repository numbers inside it. 12 repositories minus 7 named leaves 5.
- The authors' claim of "a clear correlation" between history size and gain (p. 7) is not supported by the named rows. The two largest gains are the two named repositories with the **shortest** history (pytest 12.4K, +16.7; sphinx 17.2K, +11.4). The three longest-history repositories gain +5.9, +2.7 and 0.0. The only evidence for the claim is the single "others" bucket.
- Also, the memory only holds 7,000 commits (p. 6). Every named repository has more than 7,000 commits, so they all get the same memory size. Total history length is therefore not the memory size. Only "others" (average 4.5K) has a memory smaller than the window. So the table really shows one contrast: full 7,000-commit window vs a shorter one, mixed up with repository identity.
- Small cells: astropy 22, pytest 18, scikit-learn 32. One issue is 3 to 5.6 points there. No confidence intervals.
- There is no per-repository table for SWE-bench-live. That benchmark has 62 repositories, many of them probably with short history, and the overall gain there is smaller (+3.1). The paper does not connect these two facts.

**Table 3 (p. 8): average LLM API cost per example, LocAgent -> RepoMem, by outcome group**

| | RepoMem succeeds | RepoMem fails |
| --- | --- | --- |
| LocAgent succeeds | $0.58 -> $0.68 | $0.59 -> $0.66 |
| LocAgent fails | $0.54 -> $0.89 | $0.59 -> $0.87 |

(The table was garbled in extraction and I rebuilt the layout from the caption and the stray rows. See "To verify".)

What the numbers mean:
- Cost rises in every group: about +17%, +12%, +65% and +47%.
- The authors call the rise on LocAgent-fail cases "a strategic investment" (p. 8). But the "both fail" group also rises 47% ($0.59 -> $0.87) with nothing gained. So the extra spend is not targeted at cases memory can solve; it happens on hard cases whether or not memory helps.
- The top-right cell proves there are issues that LocAgent solved and RepoMem lost. The paper never reports how many issues are in each of the four cells. This is the "memory misleads" count we would want, and it is missing.
- No overall average cost per issue is given for either system. No token counts per issue. Memory build cost is not included in these numbers.

**Table 4 (p. 8): retrieval method for the memory tools, django only**

| Retrieval | Acc@1 | Acc@3 | Acc@5 |
| --- | --- | --- | --- |
| Dense (GritLM-7B) | 65.8 | 71.9 | 73.6 |
| BM25 (whitespace) | 67.1 | 74.5 | 77.9 |
| BM25 (LLM tokenizer) | 70.1 | 76.6 | 79.7 |

What the numbers mean: LocAgent without memory gets 72.3 Acc@5 on django (Table 2). With dense retrieval the memory adds only +1.3 points; with the tuned BM25 it adds +7.4. So most of the benefit depends on the retriever choice, and that choice was made on django, which is 46% of the test set (231 of 500). This is end-task accuracy only. There is no direct retrieval metric (for example: did the search return a past commit that touched the true fix file?).

**Table 5 (p. 14): share of target (buggy) files that are inside the top-K most edited files, django**

| K | 50 | 100 | 200 | 300 | 400 |
| --- | --- | --- | --- | --- | --- |
| Coverage (%) | 39.4 | 62.3 | 83.1 | 87.4 | 90.9 |

What the numbers mean: in django, 83.1% of the files that need fixing are among the 200 most edited files. This is the only "does history contain the answer" number in the paper, and it is about hot files, not about a relevant past commit or issue. It also shows a strong popularity prior: a baseline that simply prefers frequently edited files could do well. No such baseline is run.

**Table 6 (p. 15): Acc@5 on django by K**

| K | 50 | 100 | 200 | 300 | 400 |
| --- | --- | --- | --- | --- | --- |
| Acc@5 (%) | 74.4 | 76.2 | 79.7 | 80.5 | 81.0 |

What the numbers mean: accuracy keeps rising with K. They pick K = 200 as "optimal" to balance cost, though 400 is higher. K was chosen on test instances of django and then reused for all repositories.

**Table 7 (p. 15): localization Acc@5 and issue resolve rate, SWE-bench-verified**

| Method | Loc Acc@5 | Resolve rate |
| --- | --- | --- |
| CodeRankEmbed | 54.3 | 26.8 |
| Agentless | 71.4 | 36.2 |
| LocAgent | 71.6 | 37.0 |
| RepoMem (episodic-only) | 74.3 | 38.8 |
| RepoMem (semantic-only) | 72.8 | 37.6 |
| RepoMem (full) | 76.5 | 40.4 |

What the numbers mean: +4.9 points of localization become +3.4 points of resolved issues (37.0 -> 40.4), which is 17 issues of 500. One run, no variance. Patch generation with 10 sampled candidates is random, so a 3.4-point gap from a single run is weak evidence.

**Table 8 (p. 15): Acc@5 per repository, standard BM25 tokenizer vs LLM-based tokenizer**

| Method | Matplotlib | Sympy | Astropy | Django | Sklearn | Sphinx | Pytest | Others |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BM25 (standard) | 79.4 | 69.9 | 81.8 | 77.9 | 90.6 | 59.1 | 72.2 | 47.8 |
| BM25 (LLM-based) | 82.4 | 72.6 | 86.4 | 79.7 | 96.9 | 59.1 | 77.8 | 54.3 |

What the numbers mean (comparing with the LocAgent row of Table 2): with the standard tokenizer, memory is **worse than no memory** on astropy (81.8 vs 86.4), scikit-learn (90.6 vs 93.8) and others (47.8 vs 67.4, a drop of 19.6 points), and equal on sympy (69.9 vs 69.9). The authors only use this table to say the LLM tokenizer is better. They do not point out that with an ordinary retriever the memory hurts or does nothing on 4 of 8 groups. The "LLM-based tokenizer" itself is never described beyond one phrase (p. 8).

**Figure 1 (p. 2):** overview diagram of memory building and tools. Caption only.
**Figure 2 (p. 3):** the django-14580 failure case and what memory would have shown. Caption only.
**Figure 3 (p. 8):** tool-use distribution, LocAgent vs RepoMem. Values not recoverable from text.
**Figure 4 (p. 9):** scatter of per-example cost, LocAgent (x) vs RepoMem (y). Points not recoverable. The caption says high variance, with points both far below and far above the diagonal.
**Figures 5-9 (pp. 16-20):** tool docs, example outputs, agent prompt. Images only.

## Key findings to cite (with page numbers)

- Memory = the 7,000 commits before the issue's base commit, plus LLM summaries of the 200 most edited files (p. 6).
- Only commits before the issue are used; issues with overlapping text with the test instance, and their linked commits, are filtered out (p. 5).
- Commit search is BM25 over commit messages only (p. 5).
- SWE-bench-verified (500 issues, 12 repos): Acc@5 71.6 -> 76.5; Acc@1 64.8 -> 68.6 (p. 7, Table 1).
- SWE-bench-live subset (130 issues, 62 repos): Acc@5 63.1 -> 66.2; Acc@1 59.2 -> 60.8 (p. 7, Table 1).
- Semantic-only memory lowers Acc@1 on SWE-bench-live: 59.2 -> 56.9 (p. 7, Table 1).
- Repositories with under 10K commits (46 issues, average 4.5K commits): Acc@5 67.4 -> 54.3, a 13.1-point drop (p. 7, Table 2).
- Largest per-repository gains: pytest +16.7 (18 issues), sphinx +11.4 (44 issues), django +7.4 (231 issues); astropy +0.0 (p. 7, Table 2).
- Cost per example rises in all four outcome groups, for example $0.54 -> $0.89 when LocAgent fails and RepoMem succeeds, and $0.59 -> $0.87 when both fail (p. 8, Table 3).
- Dense retrieval (GritLM-7B) gives 73.6 Acc@5 on django vs 79.7 for BM25 with the LLM tokenizer (p. 8, Table 4).
- In django, 83.1% of target files are in the top 200 most edited files (p. 14, Table 5).
- Resolve rate 37.0 -> 40.4 with the Agentless patch pipeline (p. 15, Table 7).
- Memory build: about 45 minutes for SymPy; $0.23 per file summary; memory tools add 0.22 s per instance of 28.6 s total (p. 14).
- With a standard BM25 tokenizer the "others" group falls to 47.8 (p. 15, Table 8).

## Quotable sentences

(The extracted text lost many spaces between words. I restored the spaces. Check wording against the PDF before quoting in the paper.)

> "The corpus only includes commits made prior to the issue to be resolved (to avoid contamination). We further filter this datastore to remove issues that have overlapping text with the test instance and commits that are linked to these issues, to prevent leakage." (p. 5)

> "Conversely, for the "others" group which consists of repositories with limited history, performance degrades. This is likely because the memory contains too little relevant information, and the agent's exploration of this sparse history can be more distracting than helpful." (p. 7)

> "An agent that could first assess a problem's novelty might learn to rely on memory for issues that are related to the past experience, while defaulting to first-principle explorations for unprecedented ones, optimizing the cost-effectiveness trade-off." (p. 8)

> "As expected, the primary failure mode occurs when memory retrieval yields little useful information about the issue, a problem stemming from either the novelty of the issue or shortcomings in the retrieval methods. In such instances, the agent receives irrelevant information that can pollute its reasoning context and distract it" (p. 9)

> "This heterogeneity highlights that average cost can be a misleading metric, and the efficiency of our memory-augmented agent is highly dependent on the relationship between the current problem and the repository's history." (p. 8)

> "We acknowledge that such explicit links can be noisy or missing, a limitation well-documented in existing literature (Bachmann et al., 2010). The absence of these links potentially lowers the recall of our memory retrieval." (p. 14)

## Methodology weaknesses and things glossed over

- **No measurement of whether a relevant past commit or issue exists.** The paper never counts how often the memory holds a commit that touched the true fix files, or a linked earlier issue. So it cannot separate "nothing useful was there" from "it was there but not retrieved" from "it was retrieved but the agent ignored or misused it". The error analysis names the first two causes together and gives no numbers (p. 9).
- **No split of results by precedent.** The only split is by repository. The short-history explanation is a guess ("likely", p. 7) and is never tested, for example by truncating the history of a long-history repository.
- **The history-size correlation claim does not hold in their own table.** Among named repositories the largest gains are at the shortest histories (pytest, sphinx), and all named repositories get the same 7,000-commit window. The claim rests on one pooled bucket of 46 issues from unnamed repositories (p. 7).
- **"Others" is confounded.** It differs from the rest in repository identity, project size, issue style and possibly link coverage, not only in history length. Five repositories are pooled and not named.
- **No statistics.** No repeated runs, no seeds, no confidence intervals, no paired test, though the agent is an LLM and non-deterministic. "Significantly" is used loosely. On SWE-bench-live the whole Acc@5 gain is 4 issues.
- **Numbers that do not add up (see "To verify").** Table 2 rows weighted by #Examples give about 71.2 (LocAgent) and 76.0 (RepoMem), not 71.6 and 76.5 as in Table 1. Also 76.5% of 500 is 382.5 issues, which is not a whole number; several other Table 1 values have the same problem. Possible reasons are averaging over runs or dropped instances; the paper states neither.
- **Tuning on the test set.** Django (231 of 500 issues) was used for prototyping, for choosing K = 200 and for choosing the retriever (pp. 8, 14). There is no development split. Django also gives 17 of the 30 gained issues.
- **Semantic memory is partly a popularity prior.** 83.1% of django target files are in the top 200 edited files (p. 14). There is no baseline that just boosts frequently edited files, so we cannot tell how much comes from the summaries.
- **Harm is under-reported.** Semantic-only lowers Acc@1 on Live (56.9 vs 59.2). With the standard tokenizer memory hurts astropy, scikit-learn and others. Table 3 shows a "LocAgent succeeds, RepoMem fails" cell but no count. None of this is discussed as harm.
- **Leakage controls are thin.** (1) The text-overlap filter has no definition or threshold. (2) GPT-4o may have memorized these famous repositories and their fixes; this affects both arms, but it is not discussed. (3) Linked issues are crawled today; comments added to an old issue after the test issue's date could leak later knowledge. Not discussed. (4) At which commit the summarized file contents are read is not stated.
- **Episodic memory depends on explicit "Fixes #123" links** (p. 14). The share of commits with a linked issue is not reported, so we do not know how much "issue memory" there really is versus plain commit messages.
- **Search only matches commit messages.** A past issue that describes the same symptom in different words from its commit message cannot be found.
- **Cost reporting is partial.** Only API dollars per outcome group. No overall mean, no tokens, no memory build cost per issue. "One-time per repository" conflicts with a per-issue base commit.
- **One model, one agent.** Only GPT-4o (2024-05-13) and only LocAgent. No check that the gain holds for a stronger model, where memory may matter less, or for a plain retriever with memory.
- **Strict metric hides partial effects.** Acc@k needs all ground-truth files. No recall@k or MRR. Live subset is limited to fixes of five or fewer files.
- **Python-only, popular open-source libraries.** No logs, no stack-trace analysis, no operational incidents.
- **No limitations or threats section. No human evaluation. Code not yet released** (p. 10).

## Open questions the paper leaves

- How often does a useful precedent exist at issue time (a past commit that touched the same files, or a linked earlier issue)? Not measured. Our question 1 answers this directly on 38,001 reports.
- When a precedent exists, how often is it retrieved? Not measured; only end-task accuracy by retriever on django. Our question 2.
- Does memory help only when a precedent exists, and hurt when only look-alikes exist? The paper guesses yes (pp. 7, 9) but has no split. Our question 3.
- Is the short-history drop caused by history length, by missing links, or by the repositories themselves? Open. We can test with time-truncated memory pools.
- Can the system detect "no useful precedent" and skip memory? Named as future work twice (pp. 8, 9). Our question 4.
- How many issues does memory flip from right to wrong? The cell exists in Table 3 but the count is not given.
- Does the gain survive repeated runs and other LLMs? Open.
- Does it hold outside Python and outside SWE-bench, for bug reports with logs, across many issue trackers? Open.
- Do humans agree that the retrieved commits are relevant? No human check. Our question 5.

## How we can use it

- **Related-work sentence (draft):** Wang et al. (2026) add a memory of past commits, linked issues and file summaries to the LocAgent localization agent and report Acc@5 gains of 4.9 points on SWE-bench-verified and 3.1 points on a 130-issue SWE-bench-live subset, but also a 13.1-point drop on repositories with short commit history, which they attribute, without testing it, to sparse and distracting memory. They do not measure how often a relevant precedent exists, do not split results by it, and leave deciding when to rely on memory to future work.
- **Method to borrow:**
  - The temporal rule (only history before the issue's base commit) plus removal of near-duplicate issue text and their linked commits (p. 5). We should state our own rule at least this precisely, and define the overlap threshold, which they do not.
  - The 2x2 cost table by outcome (baseline right/wrong x memory right/wrong) (p. 8). We should fill it with counts as well as cost.
  - BM25 with code-entity-aware tokens as a strong memory retriever; dense retrieval was worse on django (p. 8). Use both as retriever arms.
  - Downstream check with a fixed patch pipeline (p. 15) as a model for "what does better localization buy".
- **Compare with our results:**
  - Their headline effect is +3 to +5 points Acc@5 for an agent. Our with/without-memory deltas for a retriever and for an LLM can be put next to these.
  - Their -13.1 on short-history repositories is the one published sign that memory can hurt. Our "no precedent" and "only look-alikes" strata can show whether that harm is about missing precedent, and how big it is with proper counts.
  - Scale: 630 issues from 74 Python repositories vs our 38,001 reports from 27 projects and a pool of 172,331 earlier issues.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: this paper shows that "memory helps localization" as a system claim is already taken. Our novelty must be the measurement: precedent prevalence, retrievability, stratified effect, abstention, human check. The authors' own future-work sentences (pp. 8, 9) can be quoted as the stated gap.
  - R1.1: it has no human judgment of usefulness of retrieved items, so a human check on our side is a real addition.
  - R1.5: it is the incident/issue-level memory system to compare with or at least discuss. Code is not public yet, so a direct rerun may not be possible; say so.
  - R2.7: their cost numbers (Table 3; $0.23 per summary; 0.22 s tool latency) give a reference point, and their own remark that average cost is misleading supports reporting cost per stratum.

**Verdict against our five questions**

| Our question | Answered by this paper? | Why |
| --- | --- | --- |
| 1. How often a useful earlier issue exists at filing time | **Not at all** | No count of relevant past commits or issues. The only nearby number is hot-file coverage in django (83.1% at K = 200, p. 14), which is a different thing. |
| 2. Whether it can be retrieved | **Partly (weakly)** | Compares three retrievers, but only by end-task accuracy on django (p. 8). No retrieval recall or precision against a relevance ground truth. |
| 3. What it changes for fix localization, by retriever and by LLM, split by precedent exists / none / look-alikes | **Partly** | Gives with/without-memory numbers for one LLM agent, overall and per repository (p. 7). No retriever-only arm with memory. No split by precedent. The short-history result is a rough stand-in for "no precedent", explained by a guess. |
| 4. Whether the system can abstain | **Not at all** | The agent chooses tools freely, but there is no abstention mechanism and no measurement. Named as future work (pp. 8, 9). |
| 5. Human check | **Not at all** | No human evaluation. The error analysis is "small-scale" with no counts (p. 9). |

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper has no logs, traces, metrics or performance work. Two indirect points only: (1) the design pattern of adding history-search tools to a ReAct agent, and the finding that optional tools change the agent's behavior and cost unevenly (pp. 7-9), applies to any trace-analysis agent that gets a "past incidents" tool; (2) the result that exact-match BM25 beats dense retrieval on rigid code vocabulary (p. 8) is likely relevant to retrieval over log templates and kernel symbol names, but the paper does not test that.

## To verify

- Citation: ICLR 2026 is taken from the page header (p. 1). arXiv id 2510.01003, proceedings pages, OpenReview URL and DOI are not in the text. Check before citing. Decide the cite-key year (2025 arXiv vs 2026 ICLR).
- Table 3 layout was garbled in extraction (rows were interleaved with Table 4). I assigned: LA succeeds/RM succeeds $0.58 -> $0.68; LA succeeds/RM fails $0.59 -> $0.66; LA fails/RM succeeds $0.54 -> $0.89; LA fails/RM fails $0.59 -> $0.87. Check cell positions in the PDF.
- Table 4 rows were also interleaved; the values I list (dense 65.8/71.9/73.6; whitespace 67.1/74.5/77.9; LLM 70.1/76.6/79.7) match the text order but should be checked.
- Table 2: the weighted average of the per-repository rows is about 71.2 (LocAgent) and 76.0 (RepoMem) by my arithmetic, against 71.6 and 76.5 in Table 1. Also 76.5%, 74.3%, 74.5%, 54.3%, 45.1%, 53.3% of 500 are not whole numbers of issues. Check the PDF for a note on averaging over runs or excluded instances.
- Appendix A.2 says SymPy has "the largest history" with "over 60k" commits (p. 14); Table 2 lists matplotlib with the highest average (43.9K) and sympy at 39.8K (p. 7). Probably maximum vs average at base commit, but not explained.
- Figure 3 (tool-use shares) and Figure 4 (cost scatter): values not recoverable from the text. Figures 5-9 (tool docs, examples, prompt): content not recoverable. If we need the exact tool descriptions or example outputs, open the PDF.
- Which five repositories form "others" is not stated in the text.
- All quotes had missing spaces in the extraction; I restored them. Confirm exact wording and punctuation in the PDF.
- Whether the code has been released since publication (p. 10 says "upon publication").
