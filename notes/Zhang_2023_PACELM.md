# PACE-LM / LM-PACE: calibrated confidence for LLM-predicted root causes using retrieved past incidents

## Citation

- **APA:** Zhang, S. D., Zhang, X., Bansal, C., Las-Casas, P., Fonseca, R., & Rajmohan, S. (2023). *PACE-LM: Prompting and augmentation for calibrated confidence estimation with GPT-4 in cloud incident root cause analysis*. Preprint. {arXiv id: to verify, see "To verify"}
- **In-text:** (Zhang et al., 2023)
- **PDF:** `referenced-research-papers/Zhang_2023_PACELM.pdf`
- **Version:** Preprint (arXiv version, dated October 2023 in the page footer, 21 pages). It is NOT the final published version. The footer uses an ACM journal template with placeholders ("Vol. 1, No. 1, Article . Publication date: October 2023", p. 1), so there is no real venue, volume or page range in this file. A later conference version may exist (see "To verify"); its page numbers, numbers and even the method name may differ. All page numbers below are from this 21-page preprint.
- **Cite key:** zhang2023pacelm

```bibtex
@misc{zhang2023pacelm,
  author  = {Zhang, Shizhuo Dylan and Zhang, Xuchao and Bansal, Chetan and Las-Casas, Pedro and Fonseca, Rodrigo and Rajmohan, Saravan},
  title   = {{PACE-LM}: Prompting and Augmentation for Calibrated Confidence Estimation with {GPT-4} in Cloud Incident Root Cause Analysis},
  year    = {2023},
  note    = {Preprint, 21 pages. arXiv id and DOI not printed in the file: to verify},
  eprint  = {},
  doi     = {}
}
```

Author affiliations as printed (p. 1): first author at University of Illinois Urbana-Champaign; the other five at Microsoft.

## Why it matters for our paper (2–4 lines)

This is the closest prior work to our confidence gate. It gives a clear definition of confidence (the probability that the predicted root cause is correct) and a way to estimate it from retrieved past incidents, and it evaluates it with reliability diagrams and ECE. We can use its definition and evaluation recipe in our method section to answer the "undefined confidence score" criticism. Its gaps (no discrimination metric, no cost, LLM-made labels, no test of misleading retrieval) are places where our revised paper can do more. Use in: related work, method (gate definition), discussion.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method paper with an empirical evaluation |
| Data source | Private incident data from "CompanyX" (p. 12). Not released. Authors are from Microsoft (p. 1). |
| Scope (country, system, domain) | Cloud incident management at one large company; text-only incident descriptions and root-cause text. No logs, metrics or traces are used. |
| Period | Not stated |
| Sample size (N, unit) | "a total of 121,308 incidents"; 98,308 retrieval set, 2,000 validation, 3,000 test (p. 12). These three numbers add up to 103,308, not 121,308 (see weaknesses). |
| Main method | Two prompted GPT-4 scores over retrieved past incidents: COE ("do I have enough evidence?") and RCE ("how good is this predicted root cause?"), then an optimization step that maps the two scores to confidence bins by minimizing ECE on the validation set (pp. 8-12) |
| Evaluation (metric, baseline) | Reliability diagrams and ECE on 5 root-cause generator settings; ablations (no COE, uniform binning, no retrieved context, no analysis step); a small human check of the 80-100% bin (pp. 12-18). No external baseline method. |
| Main finding (one line, with number) | Full method ECE is 0.053 to 0.084 across five generators; dropping the COE score raises ECE to 0.156 to 0.219 (Table 2, p. 16) |

## Section-by-section notes

### Abstract (p. 1)

- Problem: LLM root-cause predictors have low accuracy and hallucinate, and the wrong answers look convincing. Engineers cannot tell which predictions to trust.
- Idea: estimate a confidence for each prediction so the on-call engineer can decide "whether to adopt the model prediction" (p. 1).
- Constraint: the predictor is a black box (no logits, no weights), so fine-tuning and temperature scaling are not possible.
- Method in one line: the confidence estimator LLM first rates how well grounded it is in the retrieved reference data for this incident, then rates the predicted root cause against the historical references, then an optimization step combines the two scores.
- Claims: calibrated confidence, "validate the usefulness of retrieved historical data and the prompting strategy", and generalization across root-cause predictors.
- Naming: the title says PACE-LM, the body says LM-PACE (p. 3). Same method.

### 1. Introduction (pp. 1-4)

- Motivation is practical: wrong LLM recommendations waste on-call time and can mislead engineers. Figure 1 (p. 3) is an illustration of one incident with several predicted root causes of mixed quality. The figure content is lost in the text extraction.
- Three stated challenges (p. 2): (1) the predictor changes over time and across services, so the confidence method must be decoupled from it; (2) GPT-3.5/GPT-4 logits are not available; (3) root cause is open-ended text, so there is no fixed label space and no direct supervision signal.
- Key argument for retrieval (p. 2): an LLM trained on general web text cannot judge a cloud root cause from common sense, because "There is no surface-level connection between an incident description to its root cause". So they give the estimator historical incidents and their root causes as reference data.
- Four research questions (p. 3): RQ1 can confidence be estimated accurately; RQ2 do historical records improve calibration; RQ3 does letting the model write an analysis first help; RQ4 does it generalize across root-cause models.

### 2. Background (pp. 4-6)

- 2.1 (p. 4): standard background on LLMs, retrieval augmentation and hallucination.
- 2.2 (p. 5): Table 1 gives the correctness of the root-cause predictors they will calibrate. GPT-4 with 8,000 tokens of similar incidents is correct 43.40% of the time; the GPT-3.5-Turbo and Text-DaVinci-003 settings are between 22.30% and 30.50%. This matters: more than half of all predictions are wrong even for the best model, so a confidence signal has real work to do. Note that "correct" here is decided by the GPT-4 pseudo-label described in 5.1.1, not by humans.
- Figure 4 (p. 9) is a worked example of a misleading prediction: the model says an OS upgrade failed because of firmware incompatibility; the true cause was a kernel scheduler group-configuration bug. Both read as plausible. This is their example of why engineers need help.
- 2.3 (pp. 5-6): the definition of calibration. Equation 1 (p. 5): among predictions given confidence p, a fraction p should be correct. They generalize the "correct" event to open-ended answers. ECE (Equation 2, p. 6) is the weighted average, over bins, of the gap between the accuracy in the bin and the mean confidence in the bin.

### 3. Problem definition (pp. 6-8)

- Input: incident description and the predicted root cause text only. Output: a confidence that the predicted root cause is correct (p. 7).
- The predictor is treated as a full black box: they do not use its prompt, its retrieved context, its weights or its probabilities (p. 7). This is a strong and useful design choice. It means the estimator can sit on top of any RCA system, including ours.
- RQ1 to RQ4 are restated with motivation (pp. 7-8).

### 4. Methodology (pp. 8-12)

**4.1 Retrieval (p. 9).** A dense retriever embeds the query incident description and every historical incident description with the same encoder and ranks by inner product. Historical items are pairs (description, ground-truth root cause). They take the top-ranked incidents until a token budget L is full. The encoder model is not named.

**4.2 Confidence-of-Evaluation (COE) (pp. 10-11).** This is the part most relevant to us.
- The estimator sees the retrieved incidents H and the query incident description, but NOT the predicted root cause.
- It is asked whether there is enough evidence in H to reason about the root cause of the current incident.
- Stated reason (p. 10): retrieved incidents differ in relevance and "might not offer sufficient guidance"; and if the model lacks information, "its evaluation of the generated root cause would also be less trustworthy".
- Procedure: sample k1 free-text analyses, then for each analysis sample k2 Yes/No answers. The COE score is the mean of all k1 x k2 binary answers (p. 11). So COE is a number in [0, 1]: the fraction of sampled runs in which the model says "yes, I have enough evidence".
- The values of k1 and k2 are not given.

**4.3 Root Cause Evaluation (RCE) (p. 11).**
- The estimator sees the same H plus the query incident and the predicted root cause.
- It writes k1' analyses following a rubric, then gives k2' scores per analysis "on a specified scale". The RCE score is the mean.
- Rubric dimensions named in the text: truthfulness (false information?), groundedness (do historical incidents support or contradict it?), informativeness (enough detail to guide troubleshooting, compared with the guidance in similar past incidents).
- The scale, k1' and k2' are not given. The prompts are not printed (Figure 5, p. 10, is an illustration and is lost in extraction).

**4.4 Combining COE and RCE (pp. 11-12).**
- They define m confidence categories that split [0, 1] evenly, a transformation function pi(COE, RCE) that maps the two scores to one value in [0, 1], and thresholds t0 < t1 < ... < tm on that value.
- They search for thresholds and parameters theta that minimize a weighted calibration gap per bin (Equation 3, p. 12). With bin-size weights the objective is exactly ECE, and that is what they use.
- In plain words: the raw LLM scores are not probabilities. A fitted mapping, learned on a validation set with correctness labels, turns them into confidence bins. This is a post-hoc recalibration of the estimator's own scores.
- Not given: the form of pi, what theta is, the number of bins m, the optimizer. Equation 3 is garbled in the text extraction.
- They note the weights can be changed to care more about the high-confidence bins (p. 12). They do not try this.

### 5. Experiments (pp. 12-18)

**5.1.1 Dataset and labels (p. 12).**
- Private data from "CompanyX", "different services and levels of severity", total 121,308 incidents. Split: 98,308 retrieval, 2,000 validation, 3,000 test.
- Token budget L = 3896 for retrieved incidents, which gives "around 15" historical incidents per query on average.
- Correctness labels are NOT human labels. "Due to the cost of human labeling, we generated pseudo-labels with GPT-4" (p. 12). GPT-4 is given the true root cause and the predicted root cause and rates similarity from 1 to 3. They "sample 128 scores per query and query 4 times per input", average the 512 scores, and call the prediction correct if the mean is >= 2.3.
- The 2.3 threshold was chosen as the value that "gives the maximum F1 score on an independent validation set with human annotations" (p. 12). The size of that human-annotated set, who annotated it, and the F1 value itself are not reported.

**5.1.2 Evaluation protocol (p. 12).** Reliability diagrams, ECE, and human evaluation. No discrimination metric (AUROC, accuracy at a threshold, risk-coverage) is used.

**5.1.3 Root cause generators (p. 13).** GPT-4, GPT-3.5-Turbo, Text-DaVinci-003. "-3-shot" means the three most similar past incidents in the generator's prompt; "-3896" means as many similar incidents as fit in 3896 tokens; "-8K" means 8000 tokens. Root cause output is capped at 200 tokens.

**5.1.4 Implementation (p. 13).** The estimator is GPT-4 (8K context) at temperature 1, with at most 256 completion tokens for an analysis.

**5.2.1 RQ1: is confidence accurate? (pp. 13-14).**
- Claim: the full method gives well-calibrated estimates in all five generator settings (reliability diagrams in Figures 6 and 12, ECE in Table 2).
- RCE alone, even with the same optimization step, is "seriously mis-calibrated" (p. 13). Their explanation: COE "counters the score hallucination effect in situations where the calibrator model is not well-informed enough" (p. 13).
- Low-COE analysis (p. 13): when COE is low, the model tends to overestimate wrong root causes and undervalue correct ones; the effect is weaker when COE is high. They conclude the model "is indeed more confused when there is less evidence from historical incidents". This is reported only through histograms (Figures 9, 10), with no numbers in the text.
- Uniform binning (linear projection of the scores to [0, 1]) is worse than optimized binning, because the raw scores are not uniformly scaled (pp. 13-14).

**5.2.2 RQ2: do historical records help? (pp. 14-15).**
- This is what the abstract calls validating "the usefulness of retrieved historical data". It means: run the estimator with no retrieved incidents in the prompt and see whether calibration gets worse.
- The text gives NO numbers for this. The evidence is two reliability diagrams (Figure 6e "without Context", Figure 6g "without Analysis & without Context", p. 14), which are lost in the extraction. Table 2 has no "without context" column.
- The rest of the section is argument, not measurement: without history the model leans on "general-domain knowledge and superficial correspondences" (p. 14); with history, when "a recurring issue is detected, the confidence estimator is empowered to directly verify the accuracy of the identified root cause" (p. 15).
- Important scope point: this tests whether history helps the CONFIDENCE ESTIMATOR. It does not test whether history helps the RCA prediction itself.

**5.2.3 RQ3: does writing an analysis first help? (pp. 15-16).**
- Without the analysis step, COE scores are low for most cases "regardless of how informed it actually is" (p. 15, Figure 10). So a direct "do you have enough evidence?" question gives a useless, biased-low signal.
- Without the analysis step, RCE separates correct from incorrect cases less well (Figure 9).
- Again no ECE numbers for the no-analysis variants; only Figures 6f, 6g, 9, 10.

**5.2.4 RQ4: generalization (pp. 16-17).** The same estimator stays calibrated across the five generator settings (Table 2, Figure 12). All five are OpenAI models on the same incident data, so this is generalization across generators, not across datasets or companies.

**5.3 Human evaluation (p. 18).**
- Labelers rate similarity of the predicted root cause to the true root cause on a 5-point scale: 1 Totally Irrelevant, 2 Vague or Distant Relevance, 3 Has Similarities, 4 Clearly Similar, 5 Very Similar and Highly Relevant.
- "Consensus labeling": an item gets a label when the minimum number of labelers agree; otherwise more labelers are added. "The minimum required number of labelers in our case is 3."
- Only ONE slice was labeled: GPT-4-8K predictions whose confidence fell in the 80%-100% bin.
- Result: "86% of the cases (scored 5 and 4) are labeled by humans as highly similar to ground truth root causes, which falls within the range of 80%-100%" (p. 18).
- Not reported: how many items were labeled, who the labelers were (engineers or crowd), any agreement statistic, how many items needed extra labelers.

### 6. Related work (pp. 18-19)

- 6.1: LLM-based RCA at Microsoft and elsewhere (refs [1], [8], [17]); the shared problem is hallucination.
- 6.2: confidence calibration for language models. Positioning: trained calibrators need model internals (Mielke et al.); verbalized confidence by fine-tuning (Lin et al.) is not feasible for black boxes; Zhao et al. needs a finite label space; Tian et al. and Xiong et al. study prompt-based confidence for factual QA, and Xiong et al. report it struggles on tasks needing domain knowledge; Jiang et al. show retrieval helps calibration but only for multiple-choice or extractive QA (p. 19). The paper's stated novelty is retrieval-augmented, prompt-based calibration for open-ended domain-specific answers.

### 7. Conclusion (p. 19)

- Restates the two-phase design and the claim of calibrated estimates across generators.
- Calls itself "a pioneering effort in prompting retrieval-augmented LLMs for confidence calibration in open-ended question-answering tasks in domain-specific scenarios" (p. 19).
- Future direction is one sentence: the approach could be used for other domain-specific AIOps tasks.
- There is no threats-to-validity section, no limitations section and no appendix in this version.

## Tables and figures explained

**Table 1 (p. 5): correctness of the root-cause predictors.**

| Model | Strategy | Correct |
| --- | --- | --- |
| GPT-4 | 8000 tokens of most relevant historical incidents | 43.40% |
| GPT-3.5-Turbo | 3896 tokens | 22.30% |
| GPT-3.5-Turbo | 3 most relevant incidents | 23.70% |
| Text-DaVinci-003 | 3896 tokens | 30.50% |
| Text-DaVinci-003 | 3 most relevant incidents | 25.60% |

What it means: these are the base rates the confidence estimator works against. With GPT-4, a little under half of predictions are right. With the GPT-3.5 family, about one in four. Two side observations the authors do not discuss: (1) for GPT-3.5-Turbo, giving more retrieved incidents (3896 tokens) is slightly WORSE than giving 3 (22.30% vs 23.70%), while for Text-DaVinci-003 more context helps (30.50% vs 25.60%). So more retrieved incident memory does not always help the predictor. (2) "Correct" is the GPT-4 pseudo-label, so these rates carry the judge's error.

**Table 2 (p. 16): ECE (lower is better). Numbers in brackets are the increase over the full method.**

| Root cause generator | Full LM-PACE | RCE only, optimized bins | COE+RCE, uniform bins | RCE only, uniform bins |
| --- | --- | --- | --- | --- |
| GPT-4-8K | 0.082 | 0.157 (+0.075) | 0.118 (+0.036) | 0.261 (+0.179) |
| GPT-3.5-Turbo-3shot | 0.084 | 0.192 (+0.108) | 0.121 (+0.037) | 0.327 (+0.243) |
| Text-DaVinci-003-3shot | 0.081 | 0.219 (+0.138) | 0.132 (+0.051) | 0.459 (+0.378) |
| GPT-3.5-Turbo-3896 | 0.053 | 0.156 (+0.103) | 0.112 (+0.059) | 0.355 (+0.302) |
| Text-DaVinci-003-3896 | 0.072 | 0.189 (+0.117) | 0.176 (+0.104) | 0.395 (+0.323) |

What it means:
- ECE of 0.08 means that, on average, the stated confidence is about 8 percentage points away from the real accuracy of that confidence bin. ECE 0.459 means the raw score is off by about 46 points on average, which is useless as a probability.
- Removing COE roughly doubles to almost triples the error (0.082 to 0.157 for GPT-4; 0.081 to 0.219 for DaVinci-3shot). So the "do I have enough evidence?" score carries real information that the "is this answer good?" score does not.
- Removing the fitted mapping but keeping both scores costs less (+0.036 to +0.104). So of the two components, COE matters more than the optimized binning in four of five rows.
- Raw RCE with uniform bins is the worst (0.261 to 0.459). This is the closest thing in the paper to "just ask the LLM to score the answer". It says a raw LLM score must not be read as a probability.
- All five differences in brackets match the subtraction; I checked them.
- Caveat on reading these: ECE measures calibration only. A constant confidence equal to the base rate (for example 0.43 for every GPT-4 prediction) would have ECE near 0 and be useless for deciding anything. The paper never reports this trivial baseline and never reports a metric that shows the scores separate right from wrong (AUROC or similar). The reliability diagrams would show whether confidence is spread over several bins, but they are lost in extraction.
- No confidence intervals, no repeated runs, although the estimator samples at temperature 1.

**Figure 6 (p. 14): reliability diagrams for GPT-4-8K.** Seven panels: (a) full method; (b) without COE; (c) uniform binning; (d) no COE and uniform binning; (e) without retrieved context, calibrated binning; (f) without analysis, calibrated binning; (g) without analysis and without context. Panels (e) and (g) are the only evidence for RQ2, panels (f) and (g) for RQ3. The plotted values cannot be recovered from the text.

**Figure 8 (p. 15):** histograms of RCE score vs final confidence for INCORRECT predictions, for three generators. The caption says the two distributions "are very different". The intended reading is that raw RCE gives many wrong answers a high score and the final confidence moves them down. Values not recoverable.

**Figure 9 (p. 16):** RCE score distributions for high and low ground-truth-score items. Used to argue that zero-shot scoring separates the two groups worse. Values not recoverable.

**Figure 10 (p. 16):** COE scores with and without the analysis step, and the per-incident difference. Caption: "Lack of analysis makes the model unable to leverage its analysis to score rationally and therefore yields meaninglessly low scores." Values not recoverable.

**Figure 11 (p. 17):** (a) the consensus labeling procedure; (b) human label distribution for the high-confidence bin. Only the 86% figure from the text (p. 18) is recoverable.

**Figure 12 (p. 17):** reliability diagrams for the four GPT-3.5-Turbo and Text-DaVinci-003 settings, with and without COE. Values not recoverable.

**Figures 1, 2, 3, 4, 5, 7:** Figure 1 example incident with mixed-quality predictions (p. 3); Figure 2 overview (p. 4); Figure 3 pipeline overview, noting different prompts for COE and RCE (p. 8); Figure 4 misleading-prediction example (p. 9, text recovered); Figure 5 the prompting-based scoring procedure (p. 10, lost); Figure 7 a high-confidence correct example about ARM64 machines losing heartbeat (p. 15, text recovered).

## Key findings to cite (with page numbers)

- LLM root-cause predictors on real cloud incidents are wrong most of the time: GPT-4 with 8000 tokens of retrieved incidents is correct on 43.40%; GPT-3.5-Turbo and Text-DaVinci-003 settings on 22.30% to 30.50% (Table 1, p. 5). Correctness is a GPT-4 pseudo-label.
- Confidence is defined as a calibrated probability of correctness: among predictions with confidence p, a fraction p should be correct (Eq. 1, p. 5).
- The full method reaches ECE 0.053 to 0.084 across five generator settings (Table 2, p. 16).
- Using only the answer-quality score (RCE) with the same fitted mapping gives ECE 0.156 to 0.219, an increase of 0.075 to 0.138 (Table 2, p. 16).
- Using the raw answer-quality score with uniform bins gives ECE 0.261 to 0.459 (Table 2, p. 16).
- When the evidence-sufficiency score (COE) is low, the estimator tends to overestimate incorrect root causes and undervalue correct ones (p. 13; qualitative, figures only).
- Asking the "enough evidence?" question directly, without a written analysis first, gives low scores for most cases regardless of how informed the model is (p. 15).
- Human check of the 80%-100% confidence bin for GPT-4-8K: 86% of cases rated 4 or 5 on a 5-point similarity scale (p. 18). Number of items not reported.
- Data: 121,308 private incidents; 98,308 retrieval, 2,000 validation, 3,000 test; about 15 retrieved incidents per query under a 3896-token budget (p. 12).
- Correctness labels: GPT-4 similarity rating 1 to 3, mean of 512 samples, threshold >= 2.3 tuned for F1 on a human-annotated set of unreported size (p. 12).

## Quotable sentences

Spaces between words are restored below; the text extraction dropped many of them. Check wording against the PDF before quoting in the paper.

> "There is no surface-level connection between an incident description to its root cause" (p. 2)

> "If the model is low in confidence of determining the root cause due to the lack of information, its evaluation of the generated root cause would also be less trustworthy." (p. 10)

> "the historical incidents retrieved using the semantic similarity-based retriever might encompass a range of situations, differing in relevance to the current incident. Consequently, these incidents might not offer sufficient guidance to the model" (p. 10)

> "Due to the cost of human labeling, we generated pseudo-labels with GPT-4" (p. 12)

> "the confidence scores are seriously mis-calibrated when using only RCE scores" (p. 13)

> "It implies that the model is indeed more confused when there is less evidence from historical incidents." (p. 13)

> "Engineers face a dilemma: blindly trusting AI can be risky, but ignoring all the model predictions means missing out on its benefits." (p. 5)

## Methodology weaknesses and things glossed over

- **Correctness labels come from GPT-4, and the estimator is also GPT-4.** The "ground truth" for calibration is an LLM similarity judgment (p. 12). The judge sees the true root cause and the estimator does not, so it is not a direct leak. But both share the same model's idea of what a good root cause reads like. Good calibration against GPT-4 labels is not the same as good calibration against engineer judgment.
- **The judge is barely validated.** The threshold 2.3 was tuned on a human-annotated set, but its size, the annotators, the F1 achieved and the judge's error rate are all missing (p. 12). We cannot tell how noisy the labels are.
- **Human evaluation is tiny in scope.** Only one bin (80%-100%) of one generator (GPT-4-8K) was labeled (p. 18). No item count, no agreement statistic, no description of labelers. "Consensus labeling" adds labelers until agreement, which hides disagreement by design. Low-confidence bins were never checked by humans, so we do not know if low confidence really means wrong.
- **Scale mismatch.** Pseudo-labels use a 1-3 scale with a 2.3 cut; humans use a 1-5 scale and "4 or 5" counts as correct (pp. 12, 18). The mapping between the two is not discussed.
- **Calibration only, no discrimination.** There is no AUROC, no accuracy at a decision threshold, no risk-coverage curve. A constant base-rate predictor would also have near-zero ECE. For a gate that must decide "show or escalate", calibration alone is not enough evidence.
- **The mapping is fitted to minimize the same metric it is scored on.** Thresholds are optimized for ECE on validation and ECE is reported on test (p. 12). This is a fair split, but the number of bins m, the function pi and the parameters theta are not given, and ECE is known to be sensitive to binning. Non-uniform, fitted thresholds make the reported ECE hard to compare with other papers.
- **RQ2 (usefulness of retrieved history) has no numbers.** The claim "compelling evidence" (p. 14) rests on two reliability diagrams (Figure 6e, 6g) and argument. There is no ECE for the no-context variant in Table 2. Same for RQ3 (no-analysis variants).
- **Does not test misleading retrieval.** COE asks the model whether it has enough evidence. Nobody checks whether COE agrees with an objective measure of retrieval quality (for example, whether an incident with the same true root cause is in the retrieved set, or the retriever similarity score). There is no experiment with injected irrelevant or wrong-but-similar incidents. So the paper shows that COE improves calibration; it does not show that COE detects insufficient or misleading history.
- **Wrong figure cross-references.** The text cites Figure 10b for "overestimates incorrect root causes" (p. 13), but the Figure 10b caption is "Distribution COE score difference w./w.o. analysis" (p. 16). The text lists "6b" as the full method (p. 13) while the caption of 6b is "Without COE estimation" and 6a is the full method (p. 14). Figure 12 panels (f) and (g) have the same caption, "GPT-3.5-Turbo-3896 w/o COE" (p. 17); one is probably the 3shot setting. This reads as an unpolished preprint.
- **Dataset numbers do not add up.** 98,308 + 2,000 + 3,000 = 103,308, but the total is given as 121,308 (p. 12). The remaining 18,000 incidents are not explained. One of the numbers may be a typo.
- **No time-based split is stated.** If the retrieval set contains incidents that happened after the test incident, or duplicates/linked incidents of it, the estimator can simply look up the answer. The paper itself says that for recurring issues the estimator can "directly verify" the root cause (p. 15). Good calibration may come mostly from recurring incidents. No breakdown of recurring vs novel incidents is given.
- **No cost or latency.** The estimator makes k1 x k2 + k1' x k2' GPT-4 calls per prediction at temperature 1, with up to 3896 tokens of context each, and the labeler takes 512 samples per item. None of k1, k2, k1', k2' are reported, and no token, dollar or time cost is given. For an on-call tool this is a major omission.
- **No variance.** Sampling at temperature 1 with no repeated runs, no confidence intervals, no significance test.
- **No external baselines.** All comparisons are ablations of their own method. No comparison with verbalized confidence, self-consistency over the predictor, retriever similarity score as confidence, or a small trained classifier on the same two scores.
- **Not reproducible.** Private data, no code, prompts not printed, retriever encoder not named, key hyperparameters missing.
- **Generalization is narrow.** Five settings of three OpenAI models, one company, one dataset.
- **The predictor and estimator may see the same retrieved incidents.** The predictor in the "-3896" settings and the estimator both use a 3896-token budget of most similar incidents (pp. 12-13). If the retrieved set is misleading, both are misled in the same direction. Not discussed.
- **No limitations or threats section at all.**

## Open questions the paper leaves

- Does the evidence-sufficiency score (COE) really track retrieval quality? For example, is COE higher when an incident with the same root cause is in the retrieved set? — Yes, we can answer this. Our synthetic telemetry datasets have fault ground truth, so we know exactly when the retrieved set contains a same-fault incident.
- What happens to confidence when retrieved incidents are misleading (similar symptoms, different cause)? — Yes. This is our framing (a). We can inject hard negatives and measure whether the gate fires.
- Is the confidence useful for a decision, not just calibrated? What is the risk-coverage curve, or the escalation precision/recall at the chosen threshold? — Yes, we can report this for our gate.
- How does calibration differ for recurring vs novel incidents? — Yes, our novel-recall split already separates these.
- How much does the estimator cost per incident, and does a cheap signal (retriever score, rank gap, agreement among top-k) get most of the benefit? — Yes, we measure cost per skill call already.
- How stable is the confidence across repeated runs at temperature 1? — Yes, with multi-seed runs.
- Does calibration hold against human correctness labels across all bins, not only the top bin? — Partly; depends on whether we run a human study.
- Does calibration transfer to another company's incidents or to a public dataset? — Partly; we can test across Online Boutique, OTel Demo and the real Jira corpus.
- Does the method still work when the estimator is not the same model family as the label judge? — Could be tested with our hosted open models.

## How we can use it

- **Related-work sentence (draft):** "Zhang et al. (2023) estimate confidence for LLM-predicted root causes by prompting GPT-4 over retrieved historical incidents, combining an evidence-sufficiency score with an answer-quality score, and report expected calibration error between 0.053 and 0.084 on private incident data from one company. Their correctness labels are produced by GPT-4, they report calibration but no discrimination or cost metric, and they do not test whether the confidence drops when the retrieved incidents are insufficient or misleading."
- **Method to borrow:**
  - A written definition of our gate's score: confidence is the estimated probability that the top answer is correct, and it is evaluated by Eq. 1 (p. 5). This directly answers "undefined confidence score".
  - Split the score in two: (1) is the retrieved evidence enough for this incident, judged WITHOUT seeing the answer (COE); (2) is the answer supported by the evidence (RCE). Table 2 shows the first part carries most of the calibration gain.
  - Never use a raw model score as a probability. Fit a mapping on a held-out validation set with correctness labels and report on a separate test set (p. 12).
  - Report reliability diagrams and ECE, plus ablations that remove each part of the score.
  - Do a targeted human check on the bin where errors cost the most (the high-confidence bin), as in Section 5.3.
  - Their note that bin weights can be changed to emphasize high-confidence cases (p. 12) fits an escalation gate, where a wrong "confident" answer is the costly error.
- **What we should add beyond this paper:** AUROC or risk-coverage for the gate; the trivial base-rate baseline next to every ECE; cheap baselines (retriever similarity, top-k agreement); cost per decision; variance over seeds; an explicit test with insufficient and misleading retrieved sets; a recurring vs novel breakdown; the number of bins and the binning rule stated.
- **Compare with our results:** No direct numeric comparison is possible (private data, different task output: they score free-text root causes, we rank past tickets). We can compare in kind: our gate's ECE and reliability diagram on our test split against their 0.053-0.084 range, clearly marked as different data.
- **Weakness or reviewer comment of ours it helps fix:**
  - R2.6 (confidence gate / undefined score, id not listed in the reader brief, taken from the task): gives the definition and the evaluation recipe.
  - R2.7 (cost): it is a negative example. It reports no cost for a method that needs many GPT-4 calls per incident. We can state our cost and note that prior work omits it.
  - R1.5 (comparison with incident-level systems): this is an incident-level confidence system on real industrial incidents; it belongs in the comparison table as "confidence estimation on top of RCA, private data, no code".
  - N.1 (novelty): supports framing (a). The paper shows history helps the confidence estimator but never tests when history is insufficient or misleading, and Table 1 even shows more retrieved context slightly lowering GPT-3.5-Turbo accuracy (22.30% vs 23.70%, p. 5) without comment. That gap is ours to fill.
  - Also relevant to R3.9 (LLM-judge method): their GPT-4 judge with a threshold tuned on human labels is a pattern we could follow, but we should report the judge's agreement with humans, which they do not.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The method uses only incident description text and root-cause text; it uses no logs, metrics, traces or kernel data. The only indirect point: the same two-part confidence idea (is the evidence enough, then is the answer supported) could be applied to an LLM agent that diagnoses from telemetry, where "evidence" would be the collected trace and metric signals instead of retrieved incidents. The paper does not study this.

## To verify

- arXiv id (hint from search metadata: 2309.05833) is not printed anywhere in the extracted text. Confirm before putting it in the bibtex `eprint` field.
- A later published version may exist (hint: FSE 2024 companion/industry track, under the name LM-PACE, DOI 10.1145/3663529.3663858). Not confirmed from this file. If it exists, cite that version and re-check every number and page, because the title, method name and results may differ.
- Dataset split: 98,308 + 2,000 + 3,000 = 103,308, but total is stated as 121,308 (p. 12). Check the PDF and the published version for the correct retrieval-set size.
- All reliability diagrams (Figures 6, 12) and histograms (Figures 8, 9, 10, 11b) are lost in text extraction. Open the PDF to see: whether confidence is spread over several bins or concentrated near the base rate; how bad the "without context" panels 6e and 6g look; the human label distribution in 11b.
- Figure 5 (p. 10) may show the actual prompts or the score scale for RCE. Check the PDF.
- Equation 3 (p. 12) is garbled in the extraction. Check the exact objective, and whether m, pi and theta are specified anywhere in the PDF.
- Figure cross-references that look wrong in the text (6b vs 6a for the full method, p. 13; Figure 10b for overestimation, p. 13; duplicate captions 12f and 12g, p. 17). Check the PDF to see which panels are meant.
- Table 1 says GPT-4 used "8000 Tokens of Most Relevant Historical Incidents" (p. 5), while Figure 6's caption says "8K tokens of context (including query incident)" (p. 14). Minor; check which is right.
- Quotes above have spaces restored by hand. Check exact wording against the PDF before quoting.
- Reviewer id R2.6 is not in the reader brief's id list; I assumed it is the confidence-gate comment from the task text. Confirm against PLAN.md.
