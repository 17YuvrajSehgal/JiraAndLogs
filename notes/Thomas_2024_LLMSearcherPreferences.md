# LLMs can accurately predict searcher preferences (Thomas et al., SIGIR 2024)

## Citation

- **APA:** Thomas, P., Spielman, S., Craswell, N., & Mitra, B. (2024). Large language models can accurately predict searcher preferences. In *Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '24)*, July 14-18, 2024, Washington, DC, USA. ACM. 11 pages. https://doi.org/10.1145/3626772.3657707
- **In-text:** (Thomas et al., 2024)
- **PDF:** `referenced-research-papers/Thomas_2024_LLMSearcherPreferences.pdf`
- **Version:** The task said this file is the arXiv version (arXiv 2309.10621). The text itself carries the SIGIR '24 header, the ACM reference format, the DOI and ISBN 979-8-4007-0431-4/24/07 (p. 1), so it has the published layout. Page numbers in these notes are 1-11 of this file. The page range inside the proceedings volume is not printed in the file.
- **Cite key:** thomas2024llmsearcher

```bibtex
@inproceedings{thomas2024llmsearcher,
  author    = {Thomas, Paul and Spielman, Seth and Craswell, Nick and Mitra, Bhaskar},
  title     = {Large Language Models can Accurately Predict Searcher Preferences},
  booktitle = {Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '24)},
  year      = {2024},
  publisher = {ACM},
  address   = {New York, NY, USA},
  pages     = {},
  doi       = {10.1145/3626772.3657707}
}
```

`pages` is empty on purpose: the proceedings page range is not in the file (see To verify).

## Why it matters for our paper (2-4 lines)

This is the standard reference for "validate an LLM relevance judge against a small human gold set, then use the LLM at scale". It gives us a ready 0-2 rubric, a prompt-variant design (32 templates, 42 paraphrases), a train/test check for prompt selection, and reference kappa values to compare our own numbers with. We use it in the method section (LLM-judge protocol, R3.9) and in threats to validity (prompt sensitivity, the LLM is stricter than humans).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study plus an industry experience report |
| Data source | TREC-Robust 2004 (queries, documents, official qrels); Bing internal gold corpus (not released) |
| Scope (country, system, domain) | Web/news ad-hoc search. Bing corpus: about ten languages, about fifty countries (p. 8) |
| Period | Bing has used LLM labels "since late 2022" (p. 8). TREC-Robust is from 2004 |
| Sample size (N, unit) | 3000 query:document pairs, 1000 per label level (p. 2). 250 topics, 110 runs, 14 groups for ranking tests (p. 7). Bing gold: about 2.5 million preference pairs (p. 8) |
| Main method | Zero-shot GPT-4 prompt with 5 optional features (2^5 = 32 templates) and 42 paraphrases of the best one; compare to TREC assessor labels |
| Evaluation (metric, baseline) | MAE, Cohen's kappa on binarised labels, pairwise AUC; RBO and Kendall tau for query/run/group rankings. Baseline is the prompt with no optional feature |
| Main finding (one line, with number) | Best template "-DNA-" reaches kappa 0.64 vs TREC assessors (p. 5); paraphrases of it range from 0.50 to 0.72 (p. 6); top three runs are the same under human and LLM labels (p. 7) |

## Section-by-section notes

Note on quotes: the text extraction removed most spaces between words. I put the spaces back in every quote below. The words are unchanged, but please check exact wording against the PDF before quoting in the paper.

### Abstract (p. 1)

- Search evaluation depends on relevance labels. Real searchers are the best source but do not scale, so companies use third-party labellers of mixed quality.
- The proposal: collect careful feedback from real searchers (the "gold" set), then pick the LLM and prompt that agree best with it. The LLM then labels at scale.
- Claims: LLMs are "as accurate as human labellers" and equally useful for finding the best systems and the hardest queries.
- Warning already in the abstract: performance changes with prompt features and also "unpredictably with simple paraphrases". This is the reason a gold set is needed.

### 1. Labelling relevance (p. 1-2)

- Label quality is always measured against gold labels "from the person who had the need" (p. 1). Gold can be a TREC assessor who wrote the topic and then labelled results, or better, a real searcher in the real situation.
- Third-party labellers can be **biased**, not only noisy. Example: they do not understand navigational queries. More labels from the same pool do not fix a bias (p. 1).
- Old pipeline (Figure 1, p. 1-2): learn from real searchers, write guidelines, trusted workers make "silver" labels, crowd workers are monitored against silver. Google uses "over 170 pages of guidelines" (p. 2).
- New pipeline: use the small gold set to select the LLM prompt directly.
- Claim in the intro: LLMs do better than every human labeller population they studied (crowd, trained crowd, staff) when measured against first-party gold (p. 2). Evidence for this comes only in Section 5 and only as relative numbers.

### 2. Labelling relevance with an LLM (p. 2-3)

**2.1 Machinery and data (p. 2)**

- TREC-Robust 2004: 250 topics, one query each. One topic has no relevant documents and always scores zero (footnote 1, p. 2).
- The official qrels were made by trained assessors who also wrote the topics. So the labeller is the owner of the information need. The authors treat this as gold: any deviation by a third party (human or LLM) "is considered an error" (p. 2).
- Original qrels: 1031 "highly relevant", 16381 "relevant", 293998 "not relevant" (p. 2).
- **Sampling for the main experiment: a stratified random sample of 1000 qrels per label, 3000 topic:document pairs in total** (p. 2). This means almost all highly relevant items are in, and non-relevant items are heavily under-sampled compared with the real mix (about 94% non-relevant in the full qrels).
- Later experiments: all documents returned at ranks 1-100 by the Robust 2004 runs, where TREC had judged them (p. 2).
- Model: "an in-house version of GPT-4". Temperature 0, top p = 1, frequency penalty 0.5, presence penalty 0, no stop words (p. 2).
- Memorisation check, one sentence only: without the prompts, the model could not reproduce TREC documents or qrels "with any accuracy above chance" (p. 2).

**2.2 Prompting (p. 2-3, Figure 2 on p. 3)**

The prompt has four parts. Five features can be switched on or off:

- **R (role):** "You are a search quality rater evaluating the relevance of web pages." Borrowed from Google's rater guidelines wording (p. 2).
- **D (description)** and **N (narrative):** the extra TREC topic fields. Description says what the query means; narrative says which documents count as responsive (p. 2). Added as "They were looking for: description narrative" (p. 3).
- **A (aspects):** ask for a score for intent match (M) and for trustworthiness (T) before the overall score (O). The aspects have no further definition (p. 3).
- **M (multiple judges):** ask the model to simulate five raters in one call and return five scores. The authors say these are not independent because they are generated in sequence (p. 3).

The instructions are based on the TREC assessor instructions with two changes: text about label consistency was dropped, and the role phrase replaced text about assessors' past TREC experience (p. 2).

**The rubric and scale as worded in Figure 2 (p. 3):**

> "Given a query and a web page, you must provide a score on an integer scale of 0 to 2 with the following meanings:
> 2 = highly relevant, very helpful for this query
> 1 = relevant, may be partly helpful but might contain other irrelevant content
> 0 = not relevant, should never be shown for this query
> Assume that you are writing a report on the subject of the topic. If you would use any of the information contained in the web page in such a report, mark it 1. If the web page is primarily about the topic, or contains vital information about the topic, mark it 2. Otherwise, mark it 0."

Rest of the prompt (p. 3):

- "Query. A person has typed [query] into a search engine." then optional "They were looking for: description narrative".
- "Result. Consider the following web page. -BEGIN WEB PAGE CONTENT- page text -END WEB PAGE CONTENT-".
- "Instructions. Split this problem into steps: Consider the underlying intent of the search." Optional: "Measure how well the content matches a likely intent of the query (M)." Optional: "Measure how trustworthy the web page is (T)." Then: "Consider the aspects above and the relative importance of each, and decide on a final score (O)."
- Optional M: "We asked five search engine raters to evaluate the relevance of the web page for the query. Each rater used their own independent judgement."
- Output: "Produce a JSON array of scores without providing any reasoning. Example: [{"M": 2, "T": 1, "O": 1}, {"M": 1 . . ." then "Results [{" to start the answer.

Other points:

- It is zero-shot. TREC documents are too long to fit even one example; few-shot is left for future work (p. 3).
- The model is told to give **no reasoning**. So "step by step" here means scoring aspects first, not writing a chain of thought.
- The authors do not claim this is the best prompt, model or format (p. 3).

### 3. Evaluating the labels (p. 3-4)

- Main criterion is validity: new labels should agree with gold (p. 3).
- **3.1 Document labels (p. 3-4):** confusion matrix; MAE after mapping the two levels to 0 and 1 (0 = always agree, 1 = maximally different); Cohen's kappa. **Kappa is computed "over binarised labels, where partly- and highly-relevant are conflated"** to match Faggioli et al. (p. 4). So binarisation is {0} vs {1, 2}.
- **3.2 Document preference (p. 4):** pairwise accuracy / AUC. Given two documents where the human prefers one, does the model prefer the same one? 1 = always agrees, 0.5 = chance. This ignores scale differences between judges (one uses 1-5, another 0-99).
- **3.3 Query ordering (p. 4):** score each query with a metric under human labels and again under LLM labels, sort from worst to best, compare the two orders with rank-biased overlap (RBO). RBO is normalised to 0-1 using the minimum for permutations (0 = exactly opposite, 1 = identical). Persistence phi = 0.9, which models a person who looks at about the first ten queries.
- **3.4 System ordering (p. 4):** same idea for systems, phi = 0.7 (a person looks at the top three or four).
- **3.5 Ground-truth preferences (p. 4):** agreement with human labels does not prove validity. If agreement is 80%, the other 20% could be the machine's fault or the humans' fault. Section 5 addresses this with real searcher preferences.
- **3.6 Other criteria (p. 4):** cost, time, reliability, scalability, flexibility, ease of debugging. Their experience: LLMs beat crowd on all of these, and beat experts on all except debuggability. This is stated as experience, with no data here.

### 4. Results (p. 4-7)

- Labels were converted to a score in [0, 2]. With multiple simulated judges the score is the mean. With aspects, only the overall label O is used (p. 4).
- Unparseable output was dropped: "90 out of 96000 cases" (p. 4). 96000 = 32 templates x 3000 pairs.
- Topics up to 650 have binary TREC labels; topics 651-700 have three levels. The prompt always produces 0-2, and everything is binarised for comparison (p. 4).

**4.1 Comparing scores (p. 4-5, Table 1)**

- Kappa ranges from 0.20 (template "R---M") to 0.64 (template "-DNA-") (p. 5). Same model, same data, only the template changes.
- Reference points from other papers that the authors use as the "human level" (p. 5):
  - Damessie et al.: re-judged 120 TREC-Robust documents; kappa 0.24 to 0.52 for crowd workers, 0.58 for workers in a controlled lab.
  - Cormack et al.: second group of trained assessors on TREC ad-hoc; the authors compute kappa = 0.52 from that data.
  - Castillo et al.: 0.56 (web spam). Hersh et al.: 0.41 (OHSUMED relevance). Agarwal et al.: 0.44 (news sentiment).
  - Scholer et al.: assessors seeing a document a second time agreed with their own first label only 52% of the time.
  - Faggioli et al. (LLM vs human, simpler prompt, GPT-3.5): kappa 0.26 to 0.40 on binarised TREC-8 and TREC Deep Learning labels.
- 6 of 32 templates beat 0.58 and only 3 of 32 are below 0.24 (p. 5). I counted the rows in Table 1 and both counts are right.
- Conclusion on p. 5: with little iteration, LLMs are "already at human quality for this collection and for some prompts".
- Important: **the paper did not run its own human-human agreement study.** All human-human numbers are borrowed from other papers and other samples.

**4.2 Effect of prompt features (p. 5-6, Table 2)**

- Average change in kappa when a feature is on: Role -0.04, Description +0.01, Narrative +0.06, Aspects +0.21, Multiple judges -0.13. All "statistically significant", each ±0.005 at 95% CI (p. 5).
- Role and multiple judges hurt on average. The authors did not expect this.
- Aspects is the big win. They think the gain comes from the step-by-step structure and not from the two specific aspects (p. 5-6).
- Effects are not additive. Role plus multiple judges together improves kappa even though each one hurts alone (p. 6).

**4.3 Effect of paraphrasing prompts (p. 6, Figures 3 and 4)**

- They took "-DNA-" and wrote 42 paraphrases of the rubric text and of the step instructions (p. 6). The paper does not say who or what wrote the paraphrases.
- Mean kappa goes from 0.50 to 0.72 across paraphrases. Empirical 95% interval over all bootstraps and paraphrases: 0.50-0.71 (p. 6).
- Figure 3 shows the original (kappa 0.64) next to a simpler paraphrase (kappa 0.72) that reads: "Rate each web page for how well it matches the query, using these numbers: 0 = no match, 1 = some match, 2 = great match. ..." (p. 6).
- It is "not at all apparent which versions would score higher or why" (p. 6).
- No consistent effect of prompt or document length (p. 6, details in A.2).
- Two lessons (p. 6): any single prompt's score is one sample from a wide range; fix the overall design first, then explore wording.

**4.4 Effect of document selection (p. 6-7)**

This is their guard against overfitting the prompt to the gold set.

- 1000 iterations. Each time split the 3000 pairs randomly into two halves of 1500. Pick the best prompt by kappa on the first half, measure it again on the second half (p. 6).
- Templates: in 1000/1000 iterations the winner on half one still beat the plain baseline on half two. "-DNA-" won in 829/1000; "--NA-" won in 139/1000 (p. 6-7).
- Paraphrases: in 989/1000 iterations the winner on half one still beat the original "-DNA-" on half two. Variant #13 won in 838/1000 (p. 7).
- Their reading: "there is little chance of regret" when you switch to the best variant (p. 7).

**4.5 Query difficulty and run effectiveness (p. 7, Table 3)**

- Every document retrieved to depth 100 in every run was labelled with "-DNA-", except documents TREC never judged, which are assumed not relevant (p. 7).
- Then queries, 110 runs, and the best run from each of 14 groups are ranked under TREC labels and under LLM labels, for P@10, RBP@100 (phi = 0.6) and MAP@100.
- Top three runs are the same under all metrics. Top five groups match under P@10, top three under RBP@100, three of the top four under MAP@100. The worst query is the same under P@10 and RBP@100 (p. 7).
- Reference: Voorhees reports tau = 0.94 across runs with labels from different human assessors (different data, only 33 runs). Faggioli et al. report tau 0.76 to 0.86 on TREC Deep Learning (p. 7).
- The text says they see tau from 0.77 (MAP@100) to 0.86 (P@10) for the 110 runs (p. 7). In the extracted Table 3 the P@10 run tau is 0.82 and the RBP@100 run tau is 0.86. See To verify.

**4.6 Observations (p. 7)**

- Better than Faggioli et al. for two reasons: a stronger model (GPT-4 "with local modifications" vs stock GPT-3.5) and a longer prompt built on Bing experience.
- Time spent on prompt design is compared to time spent on instructions for human workers.

### 5. Web search at Bing (p. 8)

**5.1 Experience with LLMs (Table 4)**

- Four labeller groups: full-time employees (scientists and engineers on the metrics team), best crowd workers (recruited, trained, closely watched), typical crowd, and the LLM.
- LLMs "have proved more accurate than any third-party labeller, including staff" (p. 8). Used for most offline metrics since late 2022, together with expert human labellers.

**5.2 Evaluating labellers and prompts**

- Bing prefers breadth: a little data for many queries, not deep pools for a few queries (p. 8).
- Gold labels are collected in situ from employees and contractors during normal search activity, and from public feedback. Collected at or near the time of need, by the person with the need, looking at the full result page (p. 8).
- Each gold item: query, description of need, metadata (location, date), and at least two example results tagged by the searcher as good, neutral or bad. Tags may be reviewed by Microsoft staff (p. 8).
- From tags they build preference pairs (preferred vs non-preferred) and score labellers with pairwise agreement. About 2.5 million pairs, about ten languages, about fifty countries (p. 8).
- They stratify the gold triples by result attributes such as language, recency, authority, topicality. It is deliberately not a uniform sample, so that weak areas can be found (p. 8).
- Three tags mix small and large differences (good vs neutral, good vs bad). They accept that because preferences are easier to give than absolute labels (p. 8).

**5.3 Monitoring the LLM system**

- Every week a stratified sample of recent LLM labels is re-labelled by trained assessors. They watch the disagreement rate and the pattern of disagreement. Large changes are rare and are "resolved in favour of the LLM as often as in favour of the humans" (p. 8).
- A fixed large query set is relabelled all the time; no change is expected day to day. It is a health check for the labelling system (p. 8).
- LLM labels do not replace safety systems (spam, misinformation, sensitive topics, diversity) (p. 8).

### 6. Potential limitations and pitfalls (p. 8-9)

- Unknown bias in LLM relevance labels; may add to existing harms of search systems.
- Possible under-estimation of relevance for longer documents (cited from other work) (p. 9).
- Using several prompts or models may not help if they share the same biases (p. 9).
- Labels may differ in quality across languages, locations and demographic groups (p. 9).
- Optimising towards LLM labels can overfit to the LLM's quirks (Goodhart's law). They say this is not a problem yet (p. 9).
- LLM labels may favour rankers that themselves use LLMs (p. 9).
- Differences between LLM and human attention; content authors could exploit this (p. 9).
- Ecological cost (p. 9).

### 7. Concluding remarks (p. 9)

- Retraining parts of the Bing ranker on LLM labels, all else constant, gave "about six months' relevance improvement in a single step" (p. 9). No numbers behind this.
- Quality control is hard because in most cases the LLM is "beyond human" quality and third-party assessors can no longer be the reference (p. 9).
- Real searchers in the gold set can still be misled by distracting captions or unreliable results (p. 9).
- The authors call this "an easy case": the model was trained on web text and labels web text. No private, corporate or domain-specific knowledge is needed. For private corpora: "we cannot verify this will be effective, and this remains for future work" (p. 9). **This is our case.**
- Both test sets have clear task descriptions. With raw queries sampled from a running system and no description, "our labels would be less accurate" (p. 9).
- Results are for one model; new models need new tests (p. 9).
- As models improve the measures saturate, so Bing builds harder gold sets over time. Open datasets have no such mechanism (p. 9).
- Final message: it is possible, but many choices matter, so you need "metrics-for-metrics", ongoing audits and human verification (p. 9).

### Acknowledgments and references (p. 9-11)

- Ian Soboroff provided the TREC-Robust judging guidelines (p. 9). 57 references.

### Appendix A. Further experimental results (p. 11)

**A.1 Confusion matrix (Table 5)**, template "-DNA-", binarised:

| | Model says 0 | Model says 1 or 2 |
| --- | --- | --- |
| TREC assessor 0 | 866 | 95 |
| TREC assessor 1 or 2 | 405 | 1585 |

- The LLM says "not relevant" more often than TREC assessors do (44% vs 33%) (p. 11).
- When the LLM says "not relevant" it agrees with TREC only 68% of the time. When it says "relevant" or "highly relevant" it agrees 94% of the time (p. 11).
- 1.6% of qrels are missing because the output could not be parsed (Table 5 caption, p. 11).

**A.2 Effect of prompt length**

- They model the LLM's signed error against prompt length. Shift per character between -9 x 10^-6 and 1 x 10^-5, which is a score shift of -0.05 to 0.06 at the median prompt length. Statistically significant but too small to matter next to the MAEs in Table 1 (p. 11).

## Tables and figures explained

**Figure 1 (p. 1).** A cost vs accuracy picture of the labelling options at Bing (gold, silver, crowd, LLM). The figure itself is lost in the text extraction. Only the caption is readable.

**Figure 2 (p. 3).** The prompt schema. Fully recovered above. Shaded (optional) parts could only be told apart through the left-column feature names (role, description/narrative, aspects, multiple).

**Table 1 (p. 5).** 32 rows, one per template. Columns: MAE, kappa, AUC, each with a 95% interval from 20 bootstraps over documents. Selected rows:

| Template | MAE | kappa | AUC |
| --- | --- | --- | --- |
| ----- (baseline) | 0.34±0.01 | 0.38±0.02 | 0.73±0.01 |
| R---- | 0.38±0.02 | 0.32±0.02 | 0.71±0.01 |
| ---A- | 0.19±0.02 | 0.60±0.03 | 0.82±0.02 |
| ----M | 0.46±0.02 | 0.22±0.02 | 0.65±0.01 |
| R---M (worst kappa) | 0.49±0.02 | 0.20±0.02 | 0.64±0.01 |
| --NA- | 0.18±0.01 | 0.62±0.02 | 0.84±0.01 |
| -DNA- (best kappa, AUC) | 0.17±0.01 | 0.64±0.02 | 0.85±0.01 |
| RDNA- | 0.19±0.01 | 0.61±0.02 | 0.84±0.01 |
| RDNAM (best MAE) | 0.16±0.02 | 0.51±0.06 | 0.77±0.03 |

What it means:

- The baseline prompt gives kappa 0.38, which is "fair" agreement and inside the crowd-worker range. Adding only the aspects step lifts it to 0.60. So most of the gain is one design choice.
- The spread from 0.20 to 0.64 is larger than the gap between crowd workers and lab assessors in the cited studies. Prompt choice matters more than who the human rater is.
- AUC 0.85 means: take two documents that the TREC assessor ranked differently; the LLM orders them the same way 85% of the time. Baseline is 0.73, chance is 0.50.
- MAE 0.17 on a 0-1 scale is close to "17% of labels differ", but not exactly, because averaged multi-judge scores can be fractions.
- Odd row: "RDNAM" has the best MAE (0.16) but only kappa 0.51 with a wide interval (±0.06). The paper does not explain this. A likely reason is that averaging five simulated judges gives fractional scores, which helps MAE but not a binarised kappa. This is my guess, not the paper's.
- The ★ test is described as a one-sided t test, p < 0.05, against the next-best performer.

**Table 2 (p. 5).** Average kappa change per feature: R -0.04, D +0.01, N +0.06, A +0.21, M -0.13 (each ±0.005). Meaning: a persona line and a "five raters" trick are not free wins; they hurt here. Structured sub-scores before the final score are the one thing that clearly helps. These are main effects averaged over the other features, and the paper says the effects interact.

**Figure 3 (p. 6).** Original rubric text (kappa 0.64) and one paraphrase (kappa 0.72). The better paraphrase is shorter and uses plainer words ("0 = no match, 1 = some match, 2 = great match"). One example only, so no general rule.

**Figure 4 (p. 6).** Kappa for each of the 42 paraphrases with bootstrap intervals. The plot is lost in extraction. From the text: means run from 0.50 to 0.72. Meaning: rewording the same rubric moves kappa by up to 0.22, as much as adding the aspects feature.

**Table 3 (p. 7).** Agreement between rankings made with TREC labels and with LLM labels.

| Metric | Hardest queries RBO | Hardest queries tau | Best runs RBO | Best runs tau | Best groups RBO | Best groups tau |
| --- | --- | --- | --- | --- | --- | --- |
| P@10 | 0.40 | 0.43 | 0.79 | 0.82 | 0.97 | 0.86 |
| RBP@100, phi=0.6 | 0.42 | 0.44 | 0.63 | 0.86 | 0.91 | 0.80 |
| MAP@100 | 0.48 | 0.42 | 0.50 | 0.77 | 0.58 | 0.65 |

What it means:

- System ranking is preserved well at the top: run tau 0.77-0.86, and the top three runs are identical. Compare with tau 0.94 between two human assessor sets (Voorhees, other data).
- **Per-query ranking is preserved badly:** RBO 0.40-0.48 and tau 0.42-0.44. The LLM labels are fine for "which system is best" and much weaker for "which queries are hard". The abstract says LLM labels are as useful "for finding the best systems and hardest queries"; the hardest-queries half of that claim is weakly supported.
- MAP is the most fragile metric at system level (group RBO 0.58 vs 0.97 for P@10). MAP depends on recall, and the LLM marks fewer documents relevant (Table 5), so recall-based metrics shift more.
- 14 groups is a small number of items for tau.

**Table 4 (p. 8).** Bing labelling options, all relative to typical crowd.

| Labeller | Relative accuracy | Latency | Relative throughput | Relative cost |
| --- | --- | --- | --- | --- |
| Employees | +24% | hours-days | x1/100 | x8 |
| Best crowd | +19% | hours-days | x1/15 | x5 |
| Typical crowd | baseline | hours | x1 | x1 |
| LLM (GPT-4) | +28% | minutes-hours | x10 | x1/20 |

What it means: the LLM is 4 points more accurate than staff and 9 points more than the best crowd, at one twentieth of the crowd cost and 160 times cheaper than staff (8 divided by 1/20). But there are no absolute values, no sample size, no intervals, and the metric behind "accuracy" is not named in the table (the text suggests pairwise agreement with searcher preferences). The LLM row is "the best-performing prompt from private experiments", and the caption says the comparison depends on Bing's own resources, contracts and training. This table cannot be reproduced.

**Table 5 (p. 11).** Confusion matrix above. My own arithmetic from the four cells (not in the paper): 2951 pairs, raw agreement 2451/2951 = 83.1%, kappa about 0.64, which matches Table 1. The errors are one-sided: 405 false "not relevant" vs 95 false "relevant". The LLM is a strict judge. Its positive labels can be trusted; its negative labels are wrong about one time in three on this sample.

## Key findings to cite (with page numbers)

- Gold sample is 3000 topic:document pairs, 1000 per label level, drawn from qrels with 1031 / 16381 / 293998 items per level (p. 2).
- 32 prompt templates give kappa from 0.20 to 0.64 against TREC assessors on binarised labels (p. 5).
- Best template "-DNA-": MAE 0.17±0.01, kappa 0.64±0.02, AUC 0.85±0.01 (p. 5, Table 1).
- Feature effects on kappa: aspects +0.21, narrative +0.06, description +0.01, role -0.04, multiple judges -0.13 (p. 5, Table 2).
- 42 paraphrases of one prompt give mean kappa from 0.50 to 0.72 (p. 6).
- Human reference values cited: crowd 0.24-0.52 and lab 0.58 (Damessie et al.); two trained assessor groups 0.52 (Cormack et al.) (p. 5).
- Split-half selection: winner on one half beats baseline on the other half in 1000/1000 iterations for templates and 989/1000 for paraphrases (p. 6-7).
- Run ranking: tau 0.77-0.86 across 110 runs; top three runs identical under all three metrics (p. 7). Human-human reference tau = 0.94 (Voorhees) (p. 7).
- Hardest-query ranking: RBO 0.40-0.48, tau 0.42-0.44 (p. 7, Table 3).
- LLM says "not relevant" 44% of the time vs 33% for TREC; agreement is 68% on LLM negatives and 94% on LLM positives (p. 11).
- Bing: LLM +28% relative accuracy, x10 throughput, x1/20 cost vs typical crowd; employees +24%, x8 cost (p. 8, Table 4).
- Bing gold corpus: about 2.5 million preference pairs, about ten languages, about fifty countries (p. 8).
- Weekly audit: stratified sample of LLM labels re-labelled by trained assessors (p. 8).

## Quotable sentences

(Spaces restored by me; check against the PDF.)

> "LLM performance varies with prompt features, but also varies unpredictably with simple paraphrases. This unpredictability reinforces the need for high-quality 'gold' labels." (p. 1)

> "We need to be accordingly careful interpreting any claim based on a single prompt, especially where that prompt has not been tuned against some existing labels" (p. 5)

> "the measured performance of any prompt—including those in Table 1—should be taken as a single sample from a wider range of potential performance." (p. 6)

> "If we choose the best variant on some set of documents, performance on unseen documents will almost never turn out to be worse than the baseline." (p. 7)

> "In some ways, this is an easy case: the language model was trained on web text and we are labelling web text." (p. 9)

> "Using LLMs for labelling suggests new and more difficult applications, for example labelling private corpora where we cannot give human assessors access. From the experiments above, we cannot verify this will be effective, and this remains for future work." (p. 9)

> "There are many choices that make a difference, meaning we need metrics-for-metrics to distinguish a good from a bad system, as well as ongoing audits and human verification." (p. 9)

## Methodology weaknesses and things glossed over

- **No human-human agreement measured in this study.** The "human level" kappa values (0.24-0.58) come from other papers, other samples and other class balances. Kappa depends on class balance, so the comparison is loose. For us: we must compute rater-rater kappa on our own items.
- **Stratified sample is far from the real label mix.** 1000 per level vs about 94% non-relevant in the full qrels (p. 2). Kappa and MAE on a balanced sample do not tell you kappa on the natural distribution. The paper does not discuss this.
- **One TREC assessor per topic is the gold.** A single judge has noise (the paper itself cites 52% self-agreement from Scholer et al., p. 5). Some "LLM errors" may be assessor errors. Section 3.5 admits the general point but Section 4 does not correct for it.
- **Title and main claim rest on the unreleased Bing data.** "More accurate than any human labeller population" is supported only by Table 4: relative numbers, no N, no intervals, no metric definition, private prompt.
- **The hardest-queries claim is weak.** RBO 0.40-0.48 and tau about 0.43 (Table 3) is modest agreement, yet the abstract and Section 4.6 present it as a success.
- **Text and Table 3 do not match** for run-level tau (text: 0.86 for P@10; table as extracted: 0.82 for P@10, 0.86 for RBP@100) (p. 7). Kendall tau also appears in results without being introduced in Section 3.
- **Parse-failure rates do not match.** "90 out of 96000" (p. 4) is 0.09%. Table 5 caption says 1.6% for "-DNA-" (p. 11), which is about 49 of 3000 for one template alone. Both cannot describe the same thing unless the first number counts something else.
- **Small inconsistency in the kappa range:** "0.20 to 0.62" in one sentence and 0.20 to 0.64 in another (p. 5).
- **Only 20 bootstraps** for the confidence intervals (p. 5). That is few; the intervals are rough.
- **Selection and evaluation share one pool.** The split-half test (4.4) only shows the winner beats the baseline on the other half. It does not report an unbiased kappa for the selected prompt, and both halves have the same topics, so it says nothing about new topics. No split by topic.
- **One model, in-house, with "local modifications"** (p. 7). Not reproducible. No second LLM, no open model.
- **Temperature 0 and one run per item.** No repeat runs, so run-to-run variation is not measured.
- **Memorisation check is one sentence** (p. 2). TREC-Robust is old public data. No detail on how the check was done.
- **Who wrote the 42 paraphrases is not stated.** Not released in the paper.
- **The "trust" aspect has no definition** and no analysis of whether it matters separately from topicality.
- **Unjudged documents are assumed not relevant** in 4.5 (p. 7). This is TREC practice, but it means LLM labels were never tested on documents outside the old pools.
- **Costs are relative only.** No dollars, no tokens, no time per label.
- **Bing gold set comes partly from employees and contractors**, who are not typical searchers, and tags "may be reviewed by Microsoft staff", which is a second human in the loop.

## Open questions the paper leaves

- Does the method work on private, domain-specific text where the model lacks background knowledge? The authors say they cannot verify it (p. 9). Our Jira-ticket study is a direct small test of this.
- How small can the gold set be and still select the right prompt? They only test 1500/1500 halves. We could report selection stability at n = 100-200 with the same split-half method.
- Would a different model rank the prompts in the same order? Not tested. We could run two models on the same items.
- Does asking for written reasoning (true chain of thought) help or hurt? Their prompt forbids reasoning.
- How does agreement change with graded (0/1/2) labels and a weighted kappa instead of binarised labels? Not reported. We can report both.
- Is the LLM's strictness (too many "not relevant") stable across domains? We can check the same confusion-matrix asymmetry on tickets.
- Why is per-query agreement so much worse than per-system agreement, and can it be fixed? Matters to us because our analysis is often per-query (per incident window).

## How we can use it

- **Related-work sentence (draft):** "Thomas et al. (2024) show that a GPT-4 judge, selected by its agreement with a small gold set, reaches Cohen's kappa of 0.64 with TREC assessors on binarised labels and keeps the top-ranked systems unchanged, but also that simple paraphrases of the same prompt move kappa between 0.50 and 0.72. We follow their protocol of selecting the judge prompt against human gold labels and report the same agreement measures."
- **Method to borrow (transfers to a 2-3 rater, 200-400 pair study):**
  - The 0-2 rubric with a concrete use test. Their test is "would you use this in a report on the topic". Ours could be "would this past ticket help you triage or fix this incident". Give raters and the LLM the same wording.
  - Give the judge the information need, not only the query. Description and narrative together add about +0.07 kappa (p. 5). For us: include the incident summary or window context with the query.
  - Ask for aspect scores before the overall score (+0.21 kappa). Our aspects could be "same symptom/component" and "resolution is usable".
  - Stratify the sampled pairs by label level or retrieval rank so every level has enough items. Report the strata, and also report the natural mix so kappa can be interpreted.
  - Report MAE, kappa on binarised labels ({0} vs {1,2}), pairwise AUC, and the full confusion matrix. Add a weighted kappa on 0/1/2 since we have graded labels.
  - Treat the prompt as a hyper-parameter: fix the design, try a few variants and paraphrases, and report the range, not only the best one.
  - Split-half selection check (pick on one half, test on the other, repeat 1000 times). With 300 pairs this is cheap. Better: split by query so no query is in both halves.
  - Check that system rankings are preserved: score every pipeline under human labels and under LLM labels and compare the order (tau, and "is the top system the same").
  - Temperature 0, structured JSON output, count and report parse failures.
  - Report the direction of LLM errors (strict or lenient), not only the kappa.
- **Does not transfer:**
  - In-situ gold from real searchers at Bing scale (2.5 million pairs). Our raters are third-party lab members, which this paper would call "silver", not gold. Ticket authors or on-call engineers would be gold.
  - Rank-correlation over 110 runs. We have a handful of pipelines, so tau is nearly meaningless. Use top-system identity and per-pair preference agreement instead.
  - Their precision. Intervals of ±0.02 come from n = 3000. With 200-400 pairs our kappa interval will be several times wider, so we cannot separate close prompts. We must show bootstrap intervals (more than 20 resamples).
  - Table 4 cost and accuracy ratios are Bing-specific and cannot be cited as general costs. We must measure our own cost (tokens, dollars, rater minutes), which also answers R2.7.
  - The human-level reference kappas. They are for web/news relevance; our rater-rater kappa is the only valid ceiling for our task.
  - Weekly re-labelling audits. A one-time audit is enough for a paper.
- **Compare with our results:** put our LLM-human kappa next to their 0.64 (best template) and 0.38 (plain prompt), and our rater-rater kappa next to the cited 0.52-0.58 for trained assessors. State clearly that the tasks differ.
- **Weakness or reviewer comment of ours it helps fix:**
  - R3.9 (LLM-judge method): main support. Gives the validation protocol and the citation.
  - R1.10 (usefulness of retrieved incidents and human judgments): rubric wording and the gold-set idea.
  - R2.3 (hard negatives judged by engineers): Table 5 shows the LLM over-calls "not relevant" (68% agreement on negatives). So LLM-labelled negatives need a human check; this supports having engineers judge the hard negatives.
  - R1.2: this id is in the task but not in the reader brief's list, so I do not know its text. If it is about usefulness judgments, the points under R1.10 apply.
  - Also useful for R3.1/R3.12: the paper runs each item once at temperature 0 and does not measure run-to-run variation; we can do better by repeating the judge.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link to kernel tracing or telemetry analysis. Two indirect links for evaluation work:

- If an LLM judge is used to score agent outputs (for example "is this retrieved incident or this diagnosis useful"), this paper is the reference for validating that judge against a small human gold set and for reporting prompt sensitivity.
- The authors warn that their setting is easy because it needs no domain-specific or private knowledge (p. 9). Logs, traces and incident tickets need exactly that knowledge, so agreement numbers from this paper should not be assumed for our domain.

## To verify

- Proceedings page range (not in the file). Check the ACM DL entry for DOI 10.1145/3626772.3657707.
- Whether this file is the arXiv version or the ACM published version. The text has the ACM header and reference format; the arXiv id 2309.10621 from the task hint does not appear in the extracted text.
- All quotes: spaces were restored by me because extraction removed them. Check exact wording and punctuation in the PDF. In Figure 2 the begin/end markers and dashes may differ from how I typed them.
- Figure 1 (cost vs accuracy plot) and Figure 4 (paraphrase kappa plot): content not recoverable from text. No values were taken from them.
- Figure 2: which exact lines are shaded (optional). I inferred this from the left-column labels. In particular check whether "Consider the aspects above ... decide on a final score (O)" is part of the optional aspects block.
- Table 3: confirm the run-level tau values (P@10 = 0.82, RBP@100 = 0.86, MAP@100 = 0.77). The text on p. 7 says 0.86 is for P@10.
- Table 1: columns were extracted cleanly and the row count is 32, but check the ★ positions (kappa and AUC on "-DNA-", MAE on "RDNAM").
- Parse-failure rate: "90 out of 96000" (p. 4) vs "1.6%" (Table 5 caption, p. 11).
- Kappa range sentence "0.20 to 0.62" (p. 5) vs 0.64 elsewhere.
- Table 4: what "relative accuracy" measures. It is not defined in the table.
- My derived numbers from Table 5 (2951 pairs, 83.1% raw agreement, kappa about 0.64) are my arithmetic, not stated in the paper.
- The text of reviewer comment R1.2 (not in the reader brief).
