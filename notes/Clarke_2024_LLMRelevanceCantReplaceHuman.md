# LLM-based relevance assessment still can't replace human relevance assessment

## Citation

- **APA:** Clarke, C. L. A., & Dietz, L. (2024). LLM-based relevance assessment still can't replace human relevance assessment. arXiv preprint arXiv:2412.17156. {arXiv id and year come from the search metadata, not from the extracted text. See "To verify".}
- **In-text:** (Clarke & Dietz, 2024)
- **PDF:** `referenced-research-papers/Clarke_2024_LLMRelevanceCantReplaceHuman.pdf`
- **Version:** preprint (arXiv). The extracted text shows no venue, no date and no arXiv stamp. The reference list cites two 2025 items (Balog et al. 2025, arXiv:2503.19092; Soboroff, March 2025) (p. 5), so this copy is a later revision than the first December 2024 posting. Page numbers and some numbers may differ from other versions.
- **Cite key:** clarke2024llmrelevance

```bibtex
@article{clarke2024llmrelevance,
  author  = {Clarke, Charles L. A. and Dietz, Laura},
  title   = {LLM-based Relevance Assessment Still Can't Replace Human Relevance Assessment},
  journal = {arXiv preprint arXiv:2412.17156},
  year    = {2024},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

## Why it matters for our paper (2-4 lines)

This is the short, citable argument that an LLM judge is not a gold standard when the system being judged also uses an LLM. Our retrieval system and our judge are both LLM-related, and reviewers asked for human judgments (R1.10, R2.3, R3.9). The paper gives concrete TREC numbers for how much rankings drift under such circular evaluation. We use it in threats to validity, in the evaluation-method section, and (for framing b) as a core reference for a benchmark-validity study.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Critique / position paper with a small empirical re-analysis and a simulation |
| Data source | TREC 2024 RAG track, retrieval ("R") task. Runs, human labels and Umbrela (LLM) labels. Data was given by the Upadhyay et al. authors with limited access (p. 2, footnote 2) |
| Scope (country, system, domain) | Ad hoc passage retrieval over MS MARCO Segment V2.1. Web-style queries. Not software engineering |
| Period | TREC 2024 |
| Sample size (N, unit) | 75 submitted systems (p. 2). 301 queries in the task, top 100 passages per query (p. 1). Only 27 queries were manually judged (p. 3) |
| Main method | (1) Recompute Kendall's tau between human-based and LLM-based system rankings on top-k subsets. (2) Two adversarial/illustrative runs submitted to the track (uwc1, uwc2). (3) Simulation: re-rank every system with the Umbrela labels, then evaluate with the same Umbrela labels |
| Evaluation (metric, baseline) | Kendall's tau of system rankings (NDCG-based), human labels taken as the gold standard. Baseline claim under attack: tau = 0.89 from Upadhyay et al. |
| Main finding (one line, with number) | Overall agreement looks high (tau 0.89), but among the top 20 systems it is only 0.51, and under simulated circular use it falls to 0.63 (top 60) and -0.40 (top 5) (pp. 2, 4) |

## Section-by-section notes

### Abstract (p. 1)

- Target of the critique: Upadhyay et al. [11], who claim from TREC 2024 data that LLM judgments from the Umbrela tool can fully replace human judgments in TREC-style evaluation.
- Three empirical moves are announced:
  1. Question whether the reported evidence supports the claim, mainly when the test collection will be reused as a benchmark for future systems.
  2. Submit a system built on purpose to exploit the automatic metric, to show scores can be inflated without real quality gain.
  3. Simulate circularity: what happens to Kendall's tau if every system used Umbrela as its final re-ranker.
- Three theoretical concerns: "narcissism" of LLMs, overfitting to LLM-based metrics, and possible degradation of future LLM performance.
- Note: the third concern (degradation of future LLMs) appears in the abstract but is never developed in the body. Section 6 only says systems will train on automatically generated data (p. 4).

### 1. Introduction (pp. 1-2)

- History. Faggioli et al. [6] used GPT-3.5 (text-davinci-003) in early 2023 to re-assess runs from the TREC 2021 Deep Learning track and got Kendall's tau = 0.86 between human and LLM assessment on NDCG@10 (p. 1). Even with that high number, Faggioli et al. warned against dropping human assessment. Both authors of this paper are co-authors of Faggioli et al. (reference [6], p. 5).
- The three old warnings from Faggioli et al., restated (p. 1): unknown biases; circularity (LLMs judging the output of other LLMs); and "LLMs are not people". Retrieval systems serve humans, so evaluation must reflect human judgment.
- What Upadhyay et al. did (p. 1): TREC 2024 RAG track retrieval task, 301 queries, MS MARCO Segment V2.1, 100 ranked passages per query. Four assessment procedures: (1) fully automatic with Umbrela, (2) fully manual with TREC protocol, (3) hybrid where Umbrela filters what humans judge, (4) hybrid where humans refine Umbrela labels. This paper looks only at (1) versus (2).
- The claim under attack (quoted on p. 1): Umbrela judgments "can replace fully manual judgments to accurately capture run-level effectiveness", and human-in-the-loop costs "do not bring obvious tangible benefits".
- The authors' position: "We disagree." Two reasons given here. The new correlation is not stronger evidence than Faggioli et al. already had. And runs submitted by team WaterlooClarke, built to subvert LLM judging, contradict the conclusion (p. 1).
- Central conceptual argument (p. 1): an LLM relevance assessor and an LLM re-ranker are the same kind of thing. Both predict a score for how relevant a passage is to a query. Human judgments are "privileged" only because humans made them. So a high correlation with humans may just mean the LLM assessor is a strong ranker, not that it is a valid measure.
- What they grant to Upadhyay et al. (p. 2): the collection is new with fresh queries, so the LLM could not have been trained on it. This confirms that the Faggioli et al. correlation was not an artifact of training-data leakage.

### 2. Reproduction of Umbrela results (p. 2)

- Upadhyay et al. report overall Kendall's tau = 0.89 between manual and Umbrela-based rankings (p. 2).
- Problem: some systems are much worse than the rest. Weak systems are easy to separate, and this inflates tau.
- Check: drop the bottom 15 of 75 systems, recompute on the top 60. Tau = 0.84, which is about 8% of system pairs swapped (p. 2). The authors say this "broadly confirm[s]" the original result.
- One clear outlier: a system with LLM-based score 0.81 but manual score 0.63 (p. 2). This is explained later as the WaterlooClarke run.
- "Top-performing" always means ranked by the manual labels (p. 2, footnote 1).

### 3. Differences among top-performing systems (pp. 2-3)

- Why the top matters: papers reuse a test collection to claim they beat the state of the art. So the judge must be accurate exactly where systems are close together.
- Numbers (p. 2): top 60 systems tau = 0.85 (8% swaps); top 20 tau = 0.51 (24% swaps); top 15 tau = 0.56 (21% swaps).
- Meaning: among the best 20 systems, the LLM judge and humans disagree about which of two systems is better for about 1 pair in 4. A random judge would disagree on 50%. So at the top the LLM judge is about halfway between perfect and random.
- Examples from the Upadhyay et al. scatter plot (p. 2): the system ranked 1st by the LLM judge is 5th under humans. The system ranked 1st by humans is 6th under the LLM judge. One run is 5th under the LLM judge and 28th under humans.
- Caveat stated by the authors (p. 3): only 27 queries were manually judged and there are no error bars, so some differences may be noise. Their conclusion is careful: the evidence is "insufficient to justify the replacement", not proof that replacement fails.

### 4. Subverting automatic evaluation (pp. 3-4)

- General argument (p. 3): if labels come from a publicly known automatic process, anyone can run that process over a pool of candidates and submit the result as a "system". In principle this gives perfect scores. Hiding the prompt or the model does not fix it, because participants can approximate the process.

#### 4.1 Empirical demonstration of the risk (p. 3)

- Run `uwc1` from team WaterlooClarke was built to game the judge.
- Recipe: pool the top 20 documents from 15 preliminary runs (neural and traditional, with and without query expansion). Judge the pool with GPT-4o using the Faggioli et al. prompt. Then judge the top-graded passages pairwise with an LLM, following Clarke et al. [4]. Final sort: LLM preference first, LLM relevance grade second, reciprocal rank fusion as tie-breaker.
- Result: 5th under automatic assessment, 28th under manual assessment (p. 3).
- Meaning: a 23-place jump with no real quality gain. Also important: uwc1 did not use Umbrela itself. It used a different prompt and procedure and still fooled the Umbrela judge. So a similar LLM judge is enough.

#### 4.2 LLM-based relevance assessment for re-ranking (p. 3)

- Quotes Soboroff [10]: retrieval and evaluation are the same problem.
- How to turn a judge into a re-ranker: ask the LLM for a relevance grade for each top-k passage, sort by grade, keep the old order inside ties.
- Run `uwc2`: re-ranked the track baseline with the Arabzadeh and Clarke [2] prompt. It moved from 9th to 4th under manual assessment and from 7th to 3rd under automatic assessment (p. 3).
- Meaning: here the LLM re-ranking is a real improvement, confirmed by humans. So the paper does not say LLM judges are bad at relevance. It says a tool that is a good ranker cannot also be the neutral yardstick.

#### 4.3 Simulation of circularity (p. 4)

- Setup: take every submitted system and re-rank its output using the track's own Umbrela labels. Then score the re-ranked systems twice: with human labels and with the same Umbrela labels.
- Under human labels, re-ranking "consistently improves system performance" (Figure 3, p. 4). So a well-meaning team has a real reason to add the judge to its pipeline.
- Under Umbrela labels the evaluation breaks (p. 4):
  - Top 60: discordant pairs rise to 18%, tau = 0.63 (was 0.84-0.85 without re-ranking).
  - Top 20: tau = 0.44. Top 15: 0.49. Top 10: 0.38. Top 5: -0.40.
  - Twelve systems get Umbrela-based NDCG above 0.95 but manual NDCG of only 0.68 to 0.72.
- Meaning: the judge now says twelve systems are nearly perfect, while humans see them as about 0.25 NDCG points lower. A negative tau among the top 5 means the judge ranks the best systems in roughly the reverse order of humans. With only 5 systems (10 pairs) this single number is very noisy, but the direction across top-60, 20, 15, 10, 5 is consistent.
- Conclusion of the section: evaluating systems with the Umbrela assessor when those systems use Umbrela-based re-ranking is "an invalid circular experimental evaluation" (p. 4). Claims of significantly beating strong baselines would "no longer be credible" under such evaluation.
- The phrase to remember is "without safeguards against feedback loops" (p. 4). The paper does not say what the safeguards should be.

### 5. Automatic judgments are not gold standards (p. 4)

- Prompts for LLM judges look like instructions for human assessors. The authors call this likeness "superficial". The output is one of many possible point-wise ranker scores, not a human judgment.
- Gold standard argument: an LLM lacks "the grounding of a human carrying out an information task", so it cannot define usefulness.
- Bias toward LLM-based systems: Balog et al. [3] report LLM judges show "a clear and substantial bias in favor of LLM-based rankers". The same self-preference ("narcissism") is cited from Liu et al. [8], Panickssery et al. [9] and Wang et al. [13]. This evidence is cited, not measured in this paper.
- Manipulation through content: Alaofi et al. [1] show prompt attacks placed inside documents can make an LLM label irrelevant text as relevant. Also cited, not measured here.

### 6. When automatic judgments become useless (pp. 4-5)

- uwc1 shows a bad actor. But most participants mean well. The worry is that honest future systems will prompt LLMs for relevance as a normal step, so they will copy the judge by accident.
- Future systems will also train on automatically generated labels. Goodhart's law is cited: when a measure becomes a target it stops being a good measure (p. 4).
- Prediction (not tested): the present strong correlation between human and LLM assessment will get worse as LLM evaluation parts are built into systems (p. 4).
- If the whole pipeline is automated, from query writing to labeling, the evaluation becomes "an LLM assessing its own assessments" (p. 5). The authors say circularity "has already begun to manifest in practice" (p. 5).

### 7. Conclusion (p. 5)

- The Upadhyay et al. analysis is preliminary but strongly implies replacement is fine. Because its authors are well known, the claim could be accepted without scrutiny. Faggioli et al. reached the opposite conclusion from similar evidence nearly two years earlier, and their concerns are still not answered.
- No future work section. No limitations section.

### Acknowledgments (p. 5)

- The authors discussed the concerns with some Upadhyay et al. authors, who gave early data access. Funded in part by NSF Grant No. 1846017.

### Appendices

- None. The paper ends with the reference list (13 references) on p. 5.

## Tables and figures explained

There are no tables. The four figures are scatter plots. The text extraction dropped the plots, so only captions and in-text numbers are available.

- **Figure 1 (p. 2).** Taken from Figure 3 of Upadhyay et al. Manual score on the y-axis, automatic score on the x-axis. Red dots are runs averaged over queries. Blue dots are every run-query pair. An inset zooms on the top systems. It is the source of the "1st becomes 5th", "1st becomes 6th" and "5th becomes 28th" examples. The run circled in green is uwc1.
- **Figure 2 (p. 2).** The authors' own reproduction on the top 60 systems. One dot per system. Red dots are the WaterlooClarke runs. Tau = 0.84 in the text. Shows the outlier at LLM score 0.81 versus manual score 0.63. The caption also notes that only a few submitted systems used LLM-judge-like methods. This matters: the high tau was measured on a population where circularity was rare.
- **Figure 3 (p. 3).** Original versus Umbrela-re-ranked versions of all systems, both scored with human labels. Re-ranking helps almost every system. Meaning: the judge is a good ranker, so teams have a real incentive to use it.
- **Figure 4 (p. 3).** The circularity result. Re-ranked systems scored by human labels versus Umbrela labels, same top 60 as Figure 2. Tau drops from 0.84 to 0.63, and the top of the leaderboard no longer agrees with humans.

Summary of the Kendall's tau numbers (all from text, pp. 2 and 4). Swap % is the share of system pairs where the two judges disagree on which is better; 50% would be random.

| Subset (ranked by human labels) | Original runs | After all systems use Umbrela re-ranking |
| --- | --- | --- |
| All 75 | 0.89 (from Upadhyay et al.) | not given |
| Top 60 | 0.84 in Sec. 2, 0.85 in Sec. 3 (8% swaps) | 0.63 (18% swaps) |
| Top 20 | 0.51 (24% swaps) | 0.44 |
| Top 15 | 0.56 (21% swaps) | 0.49 |
| Top 10 | not given | 0.38 |
| Top 5 | not given | -0.40 |

How to read this: the drop from circular use at top 20 is small (0.51 to 0.44) because agreement at the top was already weak before any circularity. The large drop is at top 60 (0.84 to 0.63), where swaps more than double from 8% to 18%.

## Key findings to cite (with page numbers)

- Overall Kendall's tau between human-based and Umbrela-based system rankings is 0.89, but it is 0.51 among the top 20 systems (24% swaps) and 0.56 among the top 15 (21% swaps) (p. 2).
- Removing the 15 weakest of 75 systems lowers tau only to 0.84 (about 8% swaps) (p. 2).
- The system ranked 1st by the LLM judge is 5th under human labels. The system ranked 1st by humans is 6th under the LLM judge (p. 2).
- A run built to exploit LLM judging (uwc1) ranked 5th under automatic assessment and 28th under manual assessment (p. 3). One outlier system scored 0.81 with the LLM judge and 0.63 with humans (p. 2).
- Using an LLM judge prompt as a re-ranker really helps: uwc2 moved the baseline from 9th to 4th under manual assessment (p. 3).
- Simulated circularity: if all systems re-rank with the judge's own labels, tau among the top 60 falls to 0.63 (18% discordant pairs), 0.44 for top 20, 0.38 for top 10, and -0.40 for top 5 (p. 4).
- Score inflation under circularity: twelve systems exceed NDCG 0.95 under the LLM judge while their manual NDCG is 0.68 to 0.72 (p. 4).
- Only 27 queries were manually judged and no error bars were given in the study being criticized (p. 3).
- Cited from Balog et al.: LLM judges show a bias in favor of LLM-based rankers (p. 4).

## Quotable sentences

Spaces are restored by hand because the text extraction merged words. Check the exact wording against the PDF before quoting.

> "Conceptually, there is no fundamental difference between an LLM-based relevance assessment and an LLM-based re-ranking method." (p. 1)

> "The observation that LLM-based relevance judgments closely mimic the outcomes of human relevance judgments suggests that these LLM assessments may themselves represent a strong ranking method, rather than a valid evaluation metric." (p. 1)

> "LLMs are not people." (p. 1, quoting Faggioli et al.)

> "A Kendall's tau@15 of 0.56 suggests that automatic Umbrela assessments fail to demonstrate strong alignment with manual judgments at the top of the leaderboard." (p. 2)

> "Once we adopt Umbrela as both a system component and an evaluation metric, it leads to an invalid circular evaluation." (p. 4)

> "LLM-based relevance assessments cannot serve as a gold standard because they lack the grounding of a human carrying out an information task necessary to evaluate the usefulness of retrieval systems." (p. 4)

> "one clear and concerning bias is that LLM-based relevance assessments tend to favor LLM-based ranking systems." (p. 4)

> "When a measure becomes a target, it ceases to be a good measure." (p. 4, Goodhart's law as quoted by the authors)

> "The circularity feared by Faggioli et al. is no longer a hypothetical concern; it has already begun to manifest in practice." (p. 5)

## Methodology weaknesses and things glossed over

- **Very small sample at the top.** Tau on 20, 15, 10 or 5 systems over 27 judged queries is noisy. No confidence intervals, no significance test, no bootstrap. The authors admit the noise for the original study (p. 3) but give no error bars for their own numbers either. Tau = -0.40 on 5 systems is only 10 pairs.
- **Non-monotonic numbers.** Top 20 gives 0.51 but top 15 gives 0.56 (p. 2); top 20 gives 0.44 but top 15 gives 0.49 (p. 4). This pattern is what noise looks like. It weakens any claim that rests on one cut-off.
- **Small inconsistency.** Top-60 tau is 0.84 in Section 2 and 0.85 in Section 3 (p. 2). Probably rounding or a different run of the analysis. Not explained.
- **The simulation is a worst case.** Every system re-ranks with the exact labels later used to score it. That is an oracle for the metric, so inflation is guaranteed by construction. Real systems would use a similar but not identical LLM. The authors do say real use would be "more refined" (p. 4), and uwc1 partly covers this gap because it used a different prompt and still jumped 23 places. But uwc1 is one run.
- **Human labels are assumed to be the gold standard, not tested.** No inter-assessor agreement is reported. If two human assessors would also disagree on about 20% of top-system pairs, the 0.51 would look less bad. The paper does not give this human-versus-human baseline.
- **Bias and manipulation evidence is second-hand.** The bias toward LLM rankers (Balog et al.) and the prompt-attack result (Alaofi et al.) are cited, not measured here. The paper's own data shows circularity, not model-family bias in general.
- **One collection, one judge.** Only TREC 2024 RAG and Umbrela. Web passage retrieval. No claim is tested on other domains.
- **Hybrid procedures are ignored.** Upadhyay et al. also tested two human-plus-LLM procedures. This paper sets them aside (p. 1), so it says nothing about whether partial human checking is enough.
- **No constructive guidance.** The paper does not list what an acceptable use of LLM judges looks like or what "safeguards against feedback loops" are.
- **Conflict of position.** The authors submitted the adversarial runs themselves and are co-authors of the earlier warning paper. The data is not fully public (p. 2, footnote 2), so the numbers cannot be checked independently from this paper alone.
- **Abstract promises more than the body gives.** "Degradation of future LLM performance" is named in the abstract (p. 1) and not argued in the body.

## Open questions the paper leaves

- How large is the judge bias when the system and the judge are different LLMs from different families? The paper only shows the same-tool case. We could measure this on our data by changing the judge model.
- How many human labels are enough to validate an LLM judge? The paper gives no rule. A small human-labeled sample with agreement statistics is the obvious next step for us.
- What does human-versus-human disagreement look like on the same top-system pairs? Not reported.
- Does the argument carry over to incident retrieval, where "relevant" means "this past ticket helps fix the present incident"? The usefulness notion is even more human-grounded there, so the argument is likely stronger, but nobody has tested it. Our framing (b) could.
- Can an outcome-based ground truth (the injected fault label) replace relevance judgments altogether? The paper never considers ground truth that is neither human nor LLM. This is our framing (a).
- Do the hybrid protocols (LLM filters, human refines) remove the circularity problem? Left open.

## How we can use it

- **Related-work sentence (draft):** "LLM-based relevance labels correlate well with human labels on average, but agreement drops sharply among the strongest systems (Kendall's tau 0.51 for the top 20 TREC 2024 RAG runs), and it degrades further when the evaluated systems themselves use an LLM relevance step (Clarke & Dietz, 2024). We therefore do not treat our LLM judge as a gold standard."
- **Method to borrow:**
  - Report rank agreement between judges separately for the top systems, not only overall. Overall tau hides disagreement where it matters.
  - Report swap rate (share of system pairs where two judges disagree) next to tau. It is easier to read.
  - Run a circularity check: score our pipelines with a judge from the same model family and with one from a different family, and show whether the ranking of pipelines changes.
  - Treat the judge as a ranker: if our LLM judge, used as a re-ranker, beats our retrieval system under human or fault-label ground truth, say so. The paper shows this is the honest reading of a "good" judge.
- **Compare with our results:** No direct number comparison. Their task is web passage retrieval, ours is incident retrieval. What transfers is the pattern: high average agreement, weak agreement among close systems, inflation when system and judge share an LLM.
- **Weakness or reviewer comment of ours it helps fix:**
  - **R3.9 (LLM-judge method):** this paper is the strongest support for the reviewer, not for us. Our answer must be a validation, not a citation: a human-labeled subset, agreement statistics with error bars, a judge model different from any model inside the pipeline, and a statement of which pipeline stages use an LLM.
  - **R1.10 (human judgments of usefulness):** the paper's argument that only a human doing the task can define usefulness (p. 4) is exactly this comment. It means we cannot answer R1.10 with more LLM judging. We need a small human study or we must narrow the claim.
  - **R2.3 (hard negatives judged by engineers):** hard negatives are the "close systems" case, where the paper shows LLM and human judges agree least (top-20 tau 0.51, p. 2). So LLM-only labels on hard negatives are the weakest part of our evaluation, and engineer labels there have the highest value per label.
  - **R1.2 (PLAN.md: the LLM-judge check compares gold matches with random controls, which only shows "less random than random"):** this paper explains why the reviewer is right. Random controls are the "weak systems are easy to separate" case that inflates agreement (p. 2). The judge must be tested where candidates are close. Our hard-negative judge run (3.65 vs 3.10 in PLAN.md) is the right kind of test, but it is still a model judging, so by this paper's argument it cannot close the comment without human labels on the same hard-negative pairs.
  - **Framing choice:** for framing (a), fault-injection ground truth is neither human nor LLM, so the RCA outcome is free of this circularity. That is a real advantage we can state. For framing (b), this paper is a template for a validity study: take a reported evaluation, show where the metric breaks.
  - **What the paper says is acceptable:** very little, and we should not cite it for permission. It only (i) repeats that Faggioli et al. see value in LLMs "as part of the relevance assessment process" (p. 1), (ii) grants that fresh queries rule out training leakage (p. 2), and (iii) implies that LLM evaluation needs "safeguards against feedback loops" (p. 4) and human labels as the reference. It objects to full replacement and to using the same tool as component and metric.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link to kernel tracing or telemetry analysis. There is one indirect link for evaluation design: if an LLM agent analyses traces or logs and another LLM grades its diagnosis, the same circularity applies. Ground truth that comes from the system itself (injected fault, measured latency change, a known root cause) avoids the problem, and should be preferred over an LLM judge wherever it exists.

## To verify

- arXiv id 2412.17156 and year 2024 come from the search metadata. The extracted text has no arXiv stamp, date or venue. Check the first page of the PDF.
- This copy cites 2025 references (p. 5), so it is a later arXiv version. Find the version number, and check whether a peer-reviewed version exists (if yes, cite that one and update venue, year and pages).
- Author names and affiliations as extracted: Charles L. A. Clarke (University of Waterloo, Canada), Laura Dietz (University of New Hampshire, USA) (p. 1). Confirm against the PDF.
- All quotes had merged words in the extraction. Spaces were restored by hand. Check each quote against the PDF before using it. "tau" stands for the Greek letter in the original.
- Figures 1-4 were dropped by the extraction. Their content here comes only from captions and in-text numbers. Axis ranges, the green-circled run and the red dots were not seen.
- Top-60 tau is given as 0.84 (Section 2) and 0.85 (Section 3) on p. 2. Check which one the PDF and Figure 2 show.
- The paper does not say which LLM Umbrela used in the track. Do not state it from this source.
- Numbers attributed to Balog et al. [3] and Alaofi et al. [1] are not in this paper. Read those papers before citing any size of bias.
