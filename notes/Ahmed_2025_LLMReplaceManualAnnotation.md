# Can LLMs replace manual annotation of SE artifacts? (Ahmed et al.)

## Citation

- **APA:** Ahmed, T., Devanbu, P., Treude, C., & Pradel, M. ({year: to verify}). Can LLMs Replace Manual Annotation of Software Engineering Artifacts? {venue, pages, DOI: to verify, see "To verify"}
- **In-text:** (Ahmed et al., {year to verify})
- **PDF:** `referenced-research-papers/Ahmed_2025_LLMReplaceManualAnnotation.pdf`
- **Version:** Preprint (arXiv version, 13 pages). The extracted text shows no venue, year, DOI or arXiv stamp. Page numbers below are the preprint's pages (1-13) and will differ from the published proceedings version.
- **Cite key:** ahmed2025llmannotation <!-- key assumes year 2025 from the search hint; fix if the year is different -->

```bibtex
@inproceedings{ahmed2025llmannotation,
  author    = {Ahmed, Toufique and Devanbu, Premkumar and Treude, Christoph and Pradel, Michael},
  title     = {Can LLMs Replace Manual Annotation of Software Engineering Artifacts?},
  booktitle = {},
  year      = {},
  pages     = {},
  doi       = {}
}
```

Only authors and title are confirmed from the paper text (p. 1). Venue, year, pages and DOI are left empty on purpose (see "To verify").

Author affiliations as printed (p. 1): Toufique Ahmed (UC Davis; IBM Research, Yorktown Heights; University of Stuttgart), Premkumar Devanbu (UC Davis), Christoph Treude (Singapore Management University), Michael Pradel (University of Stuttgart). The affiliation symbols in the extracted text are partly garbled, so check them against the PDF.

## Why it matters for our paper (2-4 lines)

We plan a small human study (2-3 lab raters, 200-400 query/retrieved-ticket pairs, usefulness judgments) and want to add an LLM as an extra rater. This paper is the SE-specific source for (1) Krippendorff's alpha as the agreement statistic, (2) a concrete rule for when an LLM may replace ONE human rating, and (3) evidence that an LLM must never replace all raters. It goes into the method section (human study design, LLM-judge validation) and the threats section. It answers reviewer ids R1.10, R2.3 and R3.9.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical (re-analysis of existing human-annotated datasets) |
| Data source | 5 public datasets from prior SE papers that kept per-rater labels: code summarization (Haque et al.), name-value inconsistency / Nalin (Patra & Pradel), causality / CiRA (Fischbach et al.), semantic similarity / SeSaMe (Kamp et al.), static analysis warnings (Kang et al.) (pp. 3-4) |
| Scope (country, system, domain) | Software engineering annotation tasks with fixed answer categories (Likert, binary, 3-class). No open coding. |
| Period | Not stated. Models are GPT-4, Claude-3.5-Sonnet, Gemini-1.5-Pro era (p. 4) |
| Sample size (N, unit) | 10 annotation tasks, 6 LLMs. Items per dataset: 420 summaries; 40 name-value samples; 1,000 causality sentences; 786 method pairs; 200 warnings (pp. 3-4) |
| Main method | Few-shot prompt (3-4 shots) with the same guidelines the humans got. Pairwise Krippendorff's alpha for human-human, human-model, model-model. Then replace one human rating per item with GPT-4 and watch alpha (pp. 3-5, 7) |
| Evaluation (metric, baseline) | Krippendorff's alpha (categorical). Baseline is the human-human alpha of the original study, plus a random rater in the heatmaps (p. 5) |
| Main finding (one line, with number) | For 7 of 10 tasks one human rating per item can be replaced by GPT-4 without a significant change in alpha (p. 9). Model-model agreement predicts human-model agreement (Spearman 0.65, p < 0.05) (p. 7). Proposed threshold: model-model alpha > 0.5 (p. 9) |

## Section-by-section notes

### Abstract (p. 1)

- Human-subject studies in SE are expensive. The paper asks if LLM queries can replace some of the human annotation.
- Setup: 6 LLMs, 10 annotation tasks, 5 datasets from prior work.
- Claim: replacing some human effort with LLMs gives inter-rater agreement "equal or close to human-rater agreement".
- Two decision tools are proposed. Model-model agreement tells you if a task is suitable for LLMs at all. Model confidence tells you which single items are safe to hand to the LLM.
- The authors call it "the first step toward mixed human-LLM evaluations in software engineering". This is a "mixed" design, not a full replacement.

### I. Introduction (pp. 1-2)

- Motivation example: Haque et al. hired professional developers at $60 per hour to rate 420 code summaries, with three ratings per sample (p. 1). This is the cost anchor. It is also a precedent for "3 ratings per item, about 400 items".
- Students are cheaper but results may not generalize to professionals (p. 1). This applies to our lab raters too.
- The research question is "When, and how, can human subject responses be safely replaced by LLMs, in a mixed human-LLM evaluation scenario?" (p. 1).
- Figure 1 (p. 2) gives two code-summary examples. In one, all three raters and GPT-4 said "Strongly agree". In the other, the three humans gave "Agree", "Strongly Disagree" and "Disagree", and GPT-4 agreed with the first rater. The point: some items are hard for humans too.
- Three findings listed (p. 2):
  - On some tasks LLMs agree with humans about as much as humans agree with each other. Example: name-value inconsistency, mean human-human 0.52, mean human-model 0.49.
  - Model-model agreement "strongly correlates" with human-model agreement.
  - LLM confidence (output probability) picks items that do not need a human. Example: for summary similarity, handing 50% of one annotator's work to the LLM does not change alpha significantly.

### II. Background (pp. 2-3)

- Inter-rater reliability is usually measured with Cohen's kappa or Krippendorff's alpha. Both correct for chance agreement (p. 2).
- A single annotator carries a risk of personal bias. Multiple independent annotators show shared understanding (p. 2). This is the standard argument for having more than one rater.
- The scope is limited to "annotations with pre-existing categories" (p. 3). Open coding is left for future work.
- The authors speculate that LLMs give annotations that "normatively reflect 'most' developers" and "could reduce the biases introduced by human annotators" (p. 3). This is stated as a hope. The paper does not test bias (the conclusion admits this, p. 11).

### III. Methodology (pp. 3-5)

**A. Tasks and datasets (pp. 3-4).** Five datasets, ten tasks. The LLM gets the same instructions as the humans.

| Dataset (source) | Items used | Human raters | Ratings per item | Scale | Tasks |
| --- | --- | --- | --- | --- | --- |
| Code summarization (Haque et al.) | 420 summaries of 210 functions (human-written and model-written) | 6 raters (footnote 7, p. 4), professionals from Upwork at USD 60/hr | at least 3 | 4-point: Strongly agree / Agree / Disagree / Strongly disagree | 4: accuracy, adequacy, conciseness, similarity |
| Name-value inconsistency, "Nalin" (Patra & Pradel) | 40 | 11 | 11 (all raters rated all items) | Likert 1 to 5 | 1 |
| Causality in requirements, "CiRA" (Fischbach et al.) | 1,000 random from over 10,000, each with at least 2 raters | 6 | at least 2 (Table II uses 2) | binary 0/1 | 1 |
| Semantic similarity of Java methods, "SeSaMe" (Kamp et al.) | 786 of 857 pairs (the ones where both method bodies could be fetched) | pool of 8 | 3 | not stated in this paper (see "To verify") | 3: goals, operations, effects |
| Static analysis warnings (Kang et al.) | 200 random from 1,306 | 2 | 2 | 3 labels: open / closed / unknown | 1 |

- Code summarization prompts: two of the four statements were reworded to remove negation, because LLMs handle negation badly (footnote 2, p. 3). So the LLM did not see exactly the same wording as the humans.
- Few-shot prompting is used "to enhance model performance and maintain a specific output format". Prompt size limited them to three shots for most experiments (p. 3).
- The static analysis subset was cut to 200 because of rate limits (Claude, Gemini) and cost (p. 4). Its prompts are the longest because they include diffs and metadata.
- Full prompts are in the supplementary material, not in the paper (p. 4).

**B. Models (p. 4).** Closed: GPT-4, Claude-3.5-Sonnet, Gemini-1.5-Pro, plus GPT-3.5. Open: Llama3 (70B) and Mixtral (8x22B). No exact version strings, dates, temperature or other decoding settings are given in the paper body.

**C. Research questions (p. 4).** The RQ boxes are scrambled in the extracted text. My reconstruction:
- RQ1: When humans are replaced by LLMs to answer "human-rater" questions in SE research, what level of agreement is observed between humans and models?
- RQ2: How can we determine if LLMs are NOT usable for a specific task?
- RQ3: How can we determine if an answer from an LLM for a specific sample is likely to be in agreement with a human answer?
- RQ4: How much human annotation effort could be saved without sacrificing inter-rater agreement?

**D. Evaluation methodology (pp. 4-5).**
- RQ1: alpha is computed for every pair (human-human, human-model, model-model), only on the items both members of the pair rated. Example: P1 rated s1-s5, P2 rated s3-s7, so only s3-s5 are used (p. 5).
- Why alpha: it works for any number of annotators, for missing data, for any number of categories, and for binary, nominal, ordinal, interval and ratio data. This lets one metric cover all datasets (p. 5). This is the sentence to cite for our choice of alpha.
- RQ2: check if model-model alpha correlates with human-model alpha. Model-model alpha is cheap because it needs no humans (p. 5).
- RQ3: use the output probability of the model's answer as confidence. Replace human answers with LLM answers, starting from the items where the LLM is most confident, and track alpha (p. 5).
- RQ4: unit of effort is one label on one item. "Saving 100% of the effort for one rating" means the LLM gives one of the ratings on every item. Example: 300 annotations on 100 items, so 100 annotations saved (p. 5).

### IV. Results (pp. 5-9)

**A. RQ1: agreement levels (pp. 5-6).** All values in Table I use only the top three models (Claude, Gemini, GPT-4).

- Code summarization. A random rater is added to the heatmaps for reference. Model-model agreement is high on all four criteria (mean alpha 0.68-0.76). For accuracy, adequacy and conciseness, human-human and human-model are in similar ranges. For similarity, human-human (0.64) is clearly above human-model (0.44) (p. 5, Table I).
  - The text says human-model and human-human are "0.24-0.40 and 0.21-0.48". Table I shows the opposite order: human-human is 0.24-0.40 and human-model is 0.21-0.48. The text has the two ranges swapped (p. 5).
  - Llama-3 only picked "Strongly agree" or "Strongly disagree" and ignored the middle options. Human rater P2 was harsh on conciseness and so agreed less with everyone (p. 5).
- Name-value inconsistency. Human-model 0.49 vs human-human 0.52. Top-3 model-model 0.66. From here on the paper reports only the top three models "because we found that only these three models do not show bias or preference towards any specific answer" (p. 5).
- Causality. Human-model 0.22 is about half of human-human 0.44. Model-model is 0.39 (p. 5).
- Semantic similarity. High everywhere: human-human 0.71-0.83, human-model 0.64-0.77, model-model 0.69-0.83 (p. 5).
- Static analysis warnings. The two humans agree strongly (0.80). Human-model is 0.15 and model-model is 0.12. "These findings suggest that LLMs cannot safely substitute for human ratings in this task." (pp. 5-6).
- Overlap detail: in code summarization each pair of humans had 105 items in common. For causality the load was uneven and some human pairs share no items (empty heatmap cells) (p. 6).

**B. RQ2: is the task suitable? (p. 7)**
- Mean model-model alpha of the top 3 models correlates with mean human-model alpha: Spearman 0.65, p < 0.05, across the 10 tasks (Fig. 7).
- One outlier: code summarization conciseness has high model-model (0.74) but low human-model (0.21). The authors explain that human-human is also low there (0.24), so the human labels themselves are inconsistent.
- Conclusion: "if multiple LLMs reach similar solutions independently, then LLMs are likely suitable for the annotation task" (p. 7).

**C. RQ3: which items? (pp. 7-8)**
- From here on only GPT-4 is used, "because this model allows us to observe the output probability and is the best-performing model overall" (p. 7).
- Procedure: take X% of items, replace one randomly chosen human rating on each with GPT-4's rating, recompute alpha. Items are chosen either by highest GPT-4 probability or at random. Repeated 100 times per setting, mean and 95% confidence interval shown. The human-human reference band comes from a bootstrap: random 50% of items, 1,000 repeats (p. 7).
- Code summarization accuracy: alpha "does not change at all" even with one rating replaced on all items (p. 7). Adequacy and conciseness look the same (plots omitted).
- Code summarization similarity: agreement holds up to 50% of items when chosen by probability (p. 7).
- Name-value and semantic similarity: one rating on all items can be replaced. For name-value the human-human interval is wide because there are only 40 items (p. 7).
- Causality and static analysis: alpha goes down as more GPT-4 ratings enter. With confidence-based selection GPT-4 keeps similar agreement up to 60% (causality) and 50% (static analysis) of items (pp. 7-8).
- Probability-based selection is generally better than random selection (p. 7).

**D. RQ4: effort saved (pp. 8-9).** See Table II below. "Overall, for seven of the ten tasks, we can safely replace one human rater with a model." (p. 9). The few-shot labeling effort (3-4 items) is ignored in the estimate (p. 9).

### V. Discussion (p. 9)

- Headline: one human rating can be replaced for 50%-100% of items. "it appears risky to fully replace all humans" (p. 9).
- Proposed process (Fig. 12), two steps:
  1. Write few-shot examples (3-4), query multiple strong LLMs on all items, compute model-model agreement.
  2. If agreement is high (> 0.5 "based on our data"), replace one human rating per item with an LLM answer. Otherwise replace one rating only on items where the LLM is highly confident.
- Warning: "replacing more than one human can inflate inter-rater agreement because model-model agreements are much higher." (p. 9). So never count two LLMs as two raters.
- Confidence cutoff: GPT-4 is usually very confident. For causality and static analysis the first 50%-60% of items have probability around 0.80, then it drops (Fig. 13). The authors say a cutoff "can be computed" but give no fixed number (p. 9).
- Can all humans be replaced on selected items? Test: does GPT-4 match the human majority vote. For 2 raters the model must match both. For 11 raters it must match at least 6. Higher-probability items match the majority more often, but even in the top 10% there are errors. Apart from semantic similarity, no probability split gives consistent agreement with the majority. Conclusion: "we cannot replace all the humans for a sample with the current models" (p. 9).
- Other things they tried (p. 9):
  - Zero-shot gave unsatisfactory human-model agreement, even on datasets where few-shot worked very well. No numbers given.
  - Repeated sampling at higher temperature: models mostly gave the same answers. No numbers given.
  - Chain-of-thought and self-consistency were not tried, because the original human raters' reasoning was not recorded. They "strongly recommend collecting human thoughts" in future studies to use as few-shot examples.

### VI. Threats to validity (pp. 9-10)

- Only 10 tasks and 6 models. Per-rater labels are rarely published, so the dataset choice was limited (p. 9).
- Only categorical alpha fit all datasets. Ordinal alpha applies to some (for example code summarization) and gave "negligible change" (p. 9).
- Cohen's kappa was also computed for each human-model pair. Values were lower, but the gap between human-human and human-model stayed similar. Details are in the supplement (p. 9).
- The 0.50 threshold "may not always work (e.g., in scenarios where typical agreement values are higher or lower)" (p. 9).
- Alternative to the threshold: manually label a subset. If human-human and human-model agreement are similar on that subset, the model can replace one human (p. 9). This is the route that fits our study best.
- Few-shot examples: one randomly chosen example per category. Results may depend on which examples are used (pp. 9-10).
- Data leakage: some datasets may be in the LLMs' training data. The authors argue pre-processing (fetching function bodies, generating diffs) makes exact memorization unlikely, but admit possible bias from exposure to the GitHub repos (p. 10).

### VII. Related work (pp. 10-11)

- NLP studies comparing LLMs with crowd workers report mixed results: LLM labels can improve aggregated labels, sometimes beat crowd workers, but fail to represent demographic groups (p. 10).
- Bavaresco et al. built an NLP benchmark of human vs LLM judgments. The authors see their work as the SE equivalent (p. 10).
- Other human-LLM workflows have the LLM label first and humans verify. This paper instead uses model-model agreement and output probability to decide what to delegate (p. 10).
- LLM-as-judge work (MT-Bench, ChatEval) is described as mainly about human preference, while "many annotation tasks in software engineering have an objectively correct answer that humans can eventually agree upon" (p. 11). Our "usefulness of a retrieved ticket" judgment is closer to preference than to an objective label, so this distinction matters for us.
- Claim of being first to evaluate LLM annotation for SE artifacts with guidelines (p. 10).

### VIII. Conclusion (p. 11)

- Human-model agreement is "fairly consistent" with human-human agreement in most settings. Model-model agreement indicates human-model agreement. Output probability indicates agreement with the human majority on an item.
- Stated limits: only discrete multiple-choice answers, no free-form annotation. Model output bias and demographics were not studied.
- Artifact: https://zenodo.org/doi/10.5281/zenodo.13146386 (p. 11).

### Acknowledgments and references (pp. 11-13)

- Funding: NSF CISE SHF MEDIUM 2107592, ERC grants 851895 and 101155832, German Research Foundation (p. 11).
- 67 references. No appendix in this version. Supplementary material (prompts, Cohen's kappa results) is outside the PDF.

## Tables and figures explained

**Table I (p. 5): pairwise Krippendorff's alpha, top three models only.** Each cell is the mean or median over all pairs of that type.

| Task | H-H mean | H-H median | H-M mean | H-M median | M-M mean | M-M median |
| --- | --- | --- | --- | --- | --- | --- |
| Accuracy (code summ.) | 0.38 | 0.44 | 0.48 | 0.48 | 0.76 | 0.78 |
| Adequacy (code summ.) | 0.40 | 0.39 | 0.41 | 0.38 | 0.74 | 0.73 |
| Conciseness (code summ.) | 0.24 | 0.26 | 0.21 | 0.26 | 0.74 | 0.75 |
| Similarity (code summ.) | 0.64 | 0.66 | 0.44 | 0.43 | 0.68 | 0.68 |
| Name-value inconsistencies | 0.52 | 0.52 | 0.49 | 0.48 | 0.66 | 0.67 |
| Causality | 0.44 | 0.49 | 0.22 | 0.28 | 0.39 | 0.25 |
| Goals (sem. similarity) | 0.83 | 0.83 | 0.77 | 0.78 | 0.82 | 0.81 |
| Operations (sem. similarity) | 0.74 | 0.77 | 0.67 | 0.68 | 0.77 | 0.79 |
| Effects (sem. similarity) | 0.71 | 0.73 | 0.64 | 0.65 | 0.69 | 0.64 |
| Static analysis warning | 0.80 | 0.80 | 0.15 | 0.23 | 0.12 | 0.09 |

What the numbers mean:
- Alpha of 1 is perfect agreement, 0 is chance level. Human-human alpha in these published SE studies runs from 0.24 to 0.83. Five of the ten tasks have human-human alpha at or below 0.52, with paid professionals or trained raters. So a modest alpha between our lab raters would be normal for subjective SE judgments, not a sign of a broken study. The paper gives no "acceptable alpha" cutoff.
- Human-model is close to human-human (within about 0.10) on 7 tasks. On accuracy the model agrees with humans MORE than humans agree with each other (0.48 vs 0.38). The authors' reading is that models reflect the "majority opinion" (p. 5).
- Three clear gaps: similarity (0.64 vs 0.44), causality (0.44 vs 0.22), static analysis (0.80 vs 0.15). The static analysis case is the important warning: two humans agree strongly, and the LLMs agree neither with them nor with each other.
- Model-model is much higher than human-human on the code summarization tasks (0.74-0.76 vs 0.24-0.40). Models are more alike than humans are. This is why adding two LLMs as raters would inflate alpha.
- Model-model above 0.5 holds for 8 tasks, below for causality (0.39) and static analysis (0.12). These two are exactly the tasks with the worst human-model gap. That is the evidence for the 0.5 rule.

**Table II (p. 8): effort saved.**

| Task | Ratings per item | % of one rating saved | % of overall effort saved |
| --- | --- | --- | --- |
| Accuracy | 3 | 100% | 33% |
| Adequacy | 3 | 100% | 33% |
| Conciseness | 3 | 100% | 33% |
| Similarity (code summ.) | 3 | 50% | 16.5% |
| Nalin (name-value) | 11 | 100% | 9% |
| Causality | 2 | 60% | 30% |
| Goals (Sesame) | 3 | 100% | 33% |
| Operations (Sesame) | 3 | 100% | 33% |
| Effects (Sesame) | 3 | 100% | 33% |
| Static analysis warning | 2 | 50% | 25% |

What it means: "100%" means GPT-4 can supply one of the ratings on every item with alpha staying inside the human-human confidence band. Overall saving is that share divided by ratings per item (one of three raters is 33%). With 3 raters per item, the best case is turning "3 humans" into "2 humans + 1 LLM". The saving is capped by design, since only one rating is ever replaced.

**Fig. 1 (p. 2).** Two code-summary examples, one where raters agree, one where they disagree. The image content is not in the extracted text.

**Figs. 2-6 (p. 6).** Pairwise alpha heatmaps (humans, six models, random rater) for code summarization accuracy and similarity, name-value, causality, semantic similarity goals, and static analysis. Cell values cannot be recovered from the text. Per-model human-model alpha (for example GPT-4 alone vs Llama-3) is only in these figures.

**Fig. 7 (p. 7).** Scatter of mean model-model alpha against mean human-model alpha, one point per task, with human-human values as blue labels. Spearman 0.65, p < 0.05. Meaning: tasks where the LLMs agree with each other tend to be tasks where they agree with humans. It is a correlation over only 10 points.

**Figs. 8-11 (p. 8).** Alpha as the share of items with one GPT-4 rating goes from 0% to 100%, for accuracy, similarity, name-value, causality and static analysis. Red is probability-based selection, blue is random selection, dotted line is human-human. Curve values are not recoverable. The text gives the breakpoints: similarity 50%, causality 60%, static analysis 50%, all others 100%.

**Fig. 12 (p. 10).** Flowchart of the two-step decision process described in the Discussion.

**Fig. 13 (p. 10).** GPT-4 output probability across items sorted by probability. Text says about 0.80 for the first 50-60% of causality and static analysis items (p. 9).

**Fig. 14 (p. 10).** Share of items where GPT-4 matches the human majority vote, by probability-sorted fraction. Text says it is never consistently perfect except for semantic similarity (p. 9).

## Key findings to cite (with page numbers)

- Six LLMs on ten annotation tasks from five SE datasets (p. 1, p. 2).
- Krippendorff's alpha was chosen because it handles any number of annotators, missing data, any number of categories and any scale type (p. 5).
- Precedent for our design size: Haque et al. had 420 summaries, three ratings per sample, professional raters at $60 per hour (p. 1, p. 3). SeSaMe had 3 ratings per pair from a pool of 8 (p. 4). The static analysis dataset had 2 annotators (p. 4). The authors themselves used a 200-item random subset for static analysis (p. 4).
- Human-human alpha ranges from 0.24 (conciseness) to 0.83 (goals) across the ten tasks (Table I, p. 5).
- Human-model alpha is close to human-human on 7 tasks, for example name-value 0.49 vs 0.52 (p. 5).
- Failures: causality human-model 0.22 vs human-human 0.44, static analysis human-model 0.15 vs human-human 0.80 (pp. 5-6).
- Model-model alpha correlates with human-model alpha, Spearman 0.65, p < 0.05 (p. 7).
- Rule: if model-model alpha > 0.5, one human rating per item can be replaced by an LLM. Otherwise only on high-confidence items (p. 9).
- For seven of ten tasks one human rater can be replaced by a model (p. 9). Saving is up to 33% of total effort with 3 ratings per item (Table II, p. 8).
- Replacing more than one human inflates agreement because model-model agreement is much higher (p. 9).
- All humans cannot be replaced, even on high-confidence items (p. 9).
- Zero-shot prompting gave unsatisfactory human-model agreement. Few-shot with 3-4 examples was needed (p. 9).
- Ordinal vs categorical alpha: negligible difference. Cohen's kappa: lower values, same pattern (p. 9).
- Alternative validation: label a subset by hand and check that human-human and human-model agreement are similar (p. 9).

## Quotable sentences

> "When, and how, can human subject responses be safely replaced by LLMs, in a mixed human-LLM evaluation scenario?" (p. 1)

> "These findings suggest that LLMs cannot safely substitute for human ratings in this task." (p. 6, static analysis warnings)

> "Our results suggest that if multiple LLMs reach similar solutions independently, then LLMs are likely suitable for the annotation task." (p. 7)

> "We should emphasize that replacing more than one human can inflate inter-rater agreement because model-model agreements are much higher." (p. 9)

> "Therefore, we conclude that we cannot replace all the humans for a sample with the current models." (p. 9)

> "Overall, for seven of the ten tasks, we can safely replace one human rater with a model." (p. 9)

> "We proposed a 0.50 inter-model threshold based on our experiments; this may not always work (e.g., in scenarios where typical agreement values are higher or lower)." (p. 9)

> "Another possibility (besides using an inter-model agreement threshold), is to manually label a subset of the data; if human-human and human-model IRAs, are similar in this subset, the model could replace one human." (p. 9)

The extracted text has spacing damage in places. Check each quote against the PDF before using it.

## Methodology weaknesses and things glossed over

- The 0.5 threshold is read off 10 data points and tested on the same 10 points. There is no held-out task. The authors admit it "may not always work" (p. 9).
- The rule has an exception inside the paper's own data. Code summarization similarity has model-model 0.68 (above 0.5), yet only 50% of items could be replaced and human-model (0.44) is far below human-human (0.64) (Table I, Table II). So "above 0.5 means safe for all items" does not hold for 1 of the 8 tasks above the threshold.
- The correlation is thin. Spearman 0.65 on 10 tasks is very close to the edge of significance for a sample that small (my own check from standard critical-value tables, not from the paper). Also the 10 tasks are not independent: 4 come from one dataset and 3 from another, with the same items and raters.
- The conciseness outlier shows that model-model agreement can be high (0.74) while human-model is low (0.21). Models can agree with each other for reasons that have nothing to do with humans. The check is necessary, not sufficient.
- "Statistically indistinguishable" means the replaced-alpha interval overlaps the human-human bootstrap interval. This is not an equivalence test. Failing to see a difference is weak evidence, most of all for name-value with 40 items, where the authors say the interval is "much wider" (p. 7).
- Alpha staying the same does not show that the LLM labels are right. When human-human alpha is low (0.24 for conciseness), almost any rater, even a noisy one, will keep alpha in the band. The "safe to replace" verdict is weakest exactly where the human baseline is weakest. The paper never compares against a gold label or tests if downstream study conclusions change.
- Dropping three of six models after seeing results. GPT-3.5, Llama3 and Mixtral are excluded from Table I and from the correlation because they showed answer bias (p. 5). The rule therefore assumes "strong" models, and which models count as strong was decided after the fact.
- The per-item analysis (RQ3, RQ4) uses GPT-4 only, because it was the only model with visible output probabilities (p. 7). Confidence-based selection is not shown for Claude or Gemini.
- Output probability is used as confidence with no calibration check. Fig. 14 shows errors even in the top 10% of items (p. 9). No cutoff value is recommended.
- Zero-shot and repeated-sampling results are reported in words only, no numbers (p. 9).
- Few-shot examples were picked at random, one per category, and sensitivity to that choice was not measured (pp. 9-10). No run-to-run variance of the LLM labels is reported.
- Model versions, dates and decoding settings are not given in the paper body. Closed models change, so the numbers may not reproduce.
- Prompts for two code summarization statements were reworded to remove negation (footnote 2, p. 3), so humans and LLM did not get identical instructions.
- The text calls name-value agreement "very high values in all three zones" (p. 5), but the values are 0.52, 0.49 and 0.66. The paper never says what alpha level counts as acceptable.
- Text and table disagree on which range belongs to human-human vs human-model for code summarization (p. 5), a small reporting slip.
- Possible training-data leakage is argued away, not measured (p. 10).
- All tasks are about code or requirements text with fixed labels. None is a relevance or usefulness judgment of a retrieved document, and none involves incident tickets or telemetry.

## Open questions the paper leaves

- Does the 0.5 rule hold for relevance or usefulness judgments of retrieved incidents? Our study can test this directly: compute model-model alpha with 2-3 strong LLMs and compare human-human vs human-LLM alpha on our pairs.
- Does replacing one rater change the study's conclusion (for example which retriever ranks higher), not only alpha? We can check this by scoring our systems with and without the LLM rater.
- How stable is the LLM rater across repeated runs and across few-shot example choices? We can report this (links to R3.1, R3.12).
- Do newer models with reasoning change the failures on causality and static analysis? Not answerable from this paper.
- What confidence cutoff should be used when model-model agreement is low? The paper gives none.
- Would recording raters' reasoning help few-shot prompting, as the authors suggest (p. 9)? We could collect a one-line reason per judgment at low cost.

## How we can use it

- **Related-work sentence (draft):** Ahmed et al. studied six LLMs on ten SE annotation tasks and found that an LLM can stand in for one human rater on seven of them without a significant change in Krippendorff's alpha, but that it fails on some tasks (static analysis warnings: human-human 0.80, human-model 0.15) and should not replace all raters (Ahmed et al., year to verify). Following their advice, we treat the LLM as one additional rater and validate it against our human raters on the same items.
- **Method to borrow:**
  - Use Krippendorff's alpha, computed pairwise on shared items, and report human-human, human-LLM and LLM-LLM separately (p. 5). Report ordinal alpha too if our usefulness scale is ordered. The paper found negligible difference (p. 9).
  - Give the LLM the same written guidelines as the humans, plus 3-4 few-shot examples, one per category (pp. 3, 9-10). Do not use zero-shot (p. 9).
  - Run 2-3 strong LLMs and compute model-model alpha first. Above 0.5, the LLM may act as one extra rater. Below, use it only on high-confidence items or not at all (p. 9).
  - Stronger check, which the authors offer as an alternative (p. 9): since all our items get human labels anyway, show that human-LLM alpha is close to human-human alpha on the full set.
  - Replacement test: swap one human rating per item for the LLM rating, repeat 100 times, compare with a bootstrap band of human-human alpha (random 50% of items, 1,000 repeats) (p. 7).
  - Never pool two LLMs as two raters, and never report an alpha that mixes several LLMs with humans as if it were human agreement (p. 9).
  - Include a random rater as a floor in the agreement table (p. 5).
- **Compare with our results:** Our human-human alpha can be placed against the 0.24-0.83 range in Table I (p. 5). Our human-LLM gap can be placed against "within about 0.10" on the seven good tasks and against the failures (0.22 vs 0.44, 0.15 vs 0.80).
- **Defending "2-3 raters, 200-400 items, Krippendorff's alpha":**
  - Alpha: directly supported. It handles any number of raters, missing ratings and ordinal scales (p. 5), so it works if some of our raters skip items.
  - 2-3 raters: the reused published studies had 3 ratings per item (code summarization, SeSaMe) or 2 (static analysis, causality) (pp. 3-4, Table II). Our design matches accepted practice in the datasets this paper builds on.
  - 200-400 items: Haque et al. used 420 items (p. 3). The authors themselves ran the static analysis task on a 200-item random sample (p. 4). The name-value study had only 40 items, and the paper notes its confidence interval was much wider (p. 7), which is a reason to stay in the hundreds.
  - Limit of this defense: the paper does not argue that 2-3 raters or 200-400 items are enough. It contains no power analysis. It only shows that such sizes are common in prior SE studies and were enough for its own alpha comparisons. We should say "consistent with prior SE annotation studies", not "shown to be sufficient". We need another source for a sample-size argument.
- **Weakness or reviewer comment of ours it helps fix:**
  - R3.9 (LLM-judge method): gives a published validation procedure and the rule that an LLM judge is one rater that must be checked against humans.
  - R1.10 (human judgments of usefulness): supports a small human study with alpha, with an LLM as an added rater only.
  - R2.3 (hard negatives judged by engineers): supports keeping humans in the loop. Hard negatives are the items most likely to be low-confidence for the LLM, so by this paper's logic they are the items that most need human labels.
  - R1.2 (LLM-judge check only compared gold matches with random controls, and the judge is "still a model, not people"): this paper gives the missing step, which is to validate the judge against human raters on the same items with alpha, and to show human-LLM agreement is close to human-human agreement.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper has no tracing, logs, metrics or performance content. The only transfer is method: if the thesis ever needs human labels on agent outputs (for example "is this trace diagnosis correct"), the same check applies, which is to compare human-human with human-LLM alpha before trusting an LLM judge.

## To verify

- Venue, year, pages and DOI. The search hint says MSR 2025, DOI 10.1109/msr66628.2025.00086, arXiv 2408.05534. None of these appear in the extracted text. Check the publisher page before citing. If the published version is used, redo all page numbers.
- Whether the published MSR version has the same numbers as this preprint (Table I, Table II, the 0.65 correlation, "seven of ten").
- Author affiliation symbols on p. 1 are partly garbled in the text.
- RQ1-RQ4 wording on p. 4 was reconstructed from scrambled lines. Check against the PDF.
- Figures 1-14 are not in the text extraction. Per-pair heatmap values (Figs. 2-6), per-model human-model alpha, the scatter in Fig. 7 and the curves in Figs. 8-11, 13, 14 could not be read. Only what the body text says about them is recorded here.
- The answer scale of the SeSaMe semantic similarity tasks is not given in this paper. Check Kamp et al. if needed.
- Number of raters per item for causality: text says "at least two" (p. 3), Table II uses 2 (p. 8).
- Exact prompts, few-shot examples, model versions, temperature, and Cohen's kappa results are in the supplementary material / Zenodo record (10.5281/zenodo.13146386), not in the paper. Not read.
- My remark that Spearman 0.65 with 10 points is near the significance edge is my own check from memory of critical-value tables. Confirm before writing it anywhere.
- The swapped ranges on p. 5 ("0.24-0.40 and 0.21-0.48"): confirm in the PDF that this is the authors' wording and not an extraction artifact.
- Quotes: confirm spacing and wording against the PDF.
