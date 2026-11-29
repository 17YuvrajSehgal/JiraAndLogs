# Sufficient Context: a new lens on RAG systems (Joren et al., ICLR 2025)

## Citation

- **APA:** Joren, H., Zhang, J., Ferng, C.-S., Juan, D.-C., Taly, A., & Rashtchian, C. (2025). Sufficient context: A new lens on retrieval augmented generation systems. In *International Conference on Learning Representations (ICLR 2025)*.
- **In-text:** (Joren et al., 2025)
- **PDF:** `referenced-research-papers/Joren_2025_SufficientContext.pdf`
- **Version:** Published conference paper. Every page header reads "Published as a conference paper at ICLR 2025" (p. 1). 25 pages: main text pp. 1-10, references pp. 11-14, appendices pp. 15-25. Page numbers in these notes are the PDF page numbers of this file. Notes were made from a text extraction, so figures were not visible (see "To verify").
- **Cite key:** joren2025sufficient

```bibtex
@inproceedings{joren2025sufficient,
  author    = {Joren, Hailey and Zhang, Jianyi and Ferng, Chun-Sung and Juan, Da-Cheng and Taly, Ankur and Rashtchian, Cyrus},
  title     = {Sufficient Context: A New Lens on Retrieval Augmented Generation Systems},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2025},
  pages     = {},
  doi       = {},
  url       = {}
}
```

Empty fields: no DOI, URL, or arXiv id is printed in the paper text. The arXiv id 2411.06037 comes from the task hint only and is not confirmed here.

## Why it matters for our paper (2–4 lines)

It gives a clean way to split retrieval-augmented errors into two groups: "the retrieved material did not contain what was needed" versus "the material was there and the model still failed". It also shows that a hard rule "abstain when the context is insufficient" throws away many correct answers, and it gives a simple selective-answering method with a coverage versus accuracy evaluation. We can use this in related work, in the method (the stratified error table and the abstention evaluation), and in the discussion of when retrieved precedents help or hurt.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical analysis plus a small method (selective generation) |
| Data source | FreshQA (452 "True Premise" instances), Musique-Ans (500 sampled dev instances), HotPotQA (500 sampled dev instances) (p. 6, p. 15). Human-labelled set of 115 instances from PopQA, FreshQA, Natural Questions, EntityQuestions (p. 4) |
| Scope (country, system, domain) | Open-book question answering in English. No software engineering data |
| Period | Models released May to August 2024 (p. 15) |
| Sample size (N, unit) | 115 human-labelled (query, context) pairs for the autorater; 452 + 500 + 500 QA instances for the analysis |
| Main method | Label each (question, context) pair as sufficient or insufficient with an LLM autorater. Stratify model answers into correct / abstain / hallucinate per group. Then train a logistic regression on [sufficiency label, self-rated confidence] to decide when to abstain |
| Evaluation (metric, baseline) | Autorater: F1, accuracy, precision, recall against human labels. Analysis: % correct, % abstain, % hallucinate judged by an LLM. Selective generation: coverage versus selective accuracy curve, baseline is confidence alone |
| Main finding (one line, with number) | Strong models answer correctly 35-62% of the time even with insufficient context (p. 2), and adding the sufficiency signal improves accuracy among answered questions by "2-10%" (p. 1) |

## Section-by-section notes

### Abstract (p. 1)

- Question asked: do RAG errors come from the model not using the context, or from the context not having enough information?
- They define "sufficient context" and build a classifier for it.
- Larger models (Gemini 1.5 Pro, GPT 4o, Claude 3.5) do well when the context is sufficient, but "often output incorrect answers instead of abstaining" when it is not (p. 1).
- Smaller models (Mistral 3, Gemma 2) hallucinate or abstain often even with sufficient context (p. 1).
- A selective generation method improves "the fraction of correct answers among times where the model responds by 2–10% for Gemini, GPT, and Gemma" (p. 1).

### 1. Introduction (pp. 1-2)

- The ideal behaviour: answer correctly when context plus the model's own knowledge is enough, otherwise abstain or ask for more (p. 1).
- Earlier work studied "irrelevant" context, but relevance is vague. It can mean "contains the answer" or only "on the same topic" (p. 2).
- Sufficient context is a property of the (question, context) pair only. It does not need the ground truth answer (p. 2). This matters because it can then be used at inference time.
- Three findings previewed (p. 2):
  1. Models give wrong answers on a non-trivial share of instances that do have sufficient context. So better retrieval alone does not solve open-book QA.
  2. With insufficient context, models hallucinate more than they abstain, mostly on multi-hop questions.
  3. Models are often correct with insufficient context, even after removing questions the model already answers correctly without retrieval.
- Contributions (p. 2): the definition and an autorater with 93% accuracy; the finding that "SOTA LLMs output correct responses 35–62% of the time with insufficient context"; a selective generation method with gains "up to 2–10%".
- They also report that fine-tuning open models with sufficiency information "does not easily reduce the hallucination rate" (p. 2).

### 2. Related Work (pp. 2-3)

- Line 1, (ir)relevant context: prior studies show models are not robust to bad retrieval, but each uses a different, informal notion of relevance (pp. 2-3). Example: Cuconasu et al. (2024) use "does not contain the answer" as the proxy for irrelevant (p. 3).
- Line 2, reducing hallucinations: mostly improve retrieval or generation by fine-tuning, and assume the context should be answerable. So they only study the sufficient case (p. 3).
- Also cites work on LLM confidence calibration (Kadavath et al., 2022 and others) (p. 3).

### 3. Sufficient Context (pp. 3-5)

**Informal definition (p. 3).** Context is sufficient if it "contains all the necessary information to provide a definitive answer". It is insufficient otherwise, including when specialised knowledge is missing or the information is "incomplete, inconclusive, or contradictory".

**3.1 Formal definition (p. 4).** An instance (Q, C) has sufficient context "if and only if there exists an answer A′ such that A′ is a plausible answer to the question Q given the information in C" (p. 4).

- Difference from entailment (the AIS framework): entailment checks one given answer A against the context. Sufficiency only asks whether some plausible answer can be built from the context (p. 4).
- Consequence: the context can be "sufficient" while supporting a wrong answer. The authors accept this on purpose, so the label can be used without ground truth and is robust to noisy ground truth (p. 4).
- Remark 1, multi-hop: the model may combine facts (up to four hops) but must not invent links that are not in the context (p. 4).
- Remark 2, ambiguous query: sufficient only if the context both resolves the ambiguity and answers the resolved question (p. 4). The example in the text has a typo ("Mia from New York or Bob from California").
- Remark 3, ambiguous context: with several plausible answers, the context must also say which one applies (p. 4).

**3.2 Autorater (pp. 4-5).**

- Gold labels: 115 instances sampled from PopQA, FreshQA, Natural Questions, EntityQuestions. Labels were made without looking at ground truth answers or model responses (p. 4). The set is built to be hard: single and multi-hop questions, and contexts that are closely related but not sufficient (pp. 4-5).
- Who labelled: the main text does not say. The acknowledgments thank four people "for annotating data" (p. 11). No inter-annotator agreement is reported anywhere.
- Methods that use only (query, context): Gemini 1.5 Pro 0-shot, Gemini 1.5 Pro 1-shot, and FLAMe (a fine-tuned PaLM 24B rater). FLAMe has a small window, so context is cut into 1600-token chunks and the instance is sufficient if any chunk is rated sufficient (p. 5).
- Methods that need the ground truth answer: TRUE-NLI (entailment model, threshold 0.05 chosen to maximise F1 on this same 115-instance set, p. 15) and "Contains GT" (string match of a ground truth answer in the context) (p. 5).
- Result: Gemini 1.5 Pro 1-shot is best, accuracy 0.930, F1 0.935 (Table 1, p. 5). It is used for the analysis in Section 4. FLAMe (accuracy 0.878) is used for selective generation in Section 5.1 because it is cheaper (p. 5).
- Their conclusion: "classifying sufficient context is a different (and more complex) task than determining entailment" (p. 5).

### 4. A New Lens on RAG Performance (pp. 5-8)

**4.1 Datasets (pp. 5-6).**

- FreshQA: time-sensitive questions, context built from the dataset's hand-picked URLs, 452 "True Premise" instances (p. 6).
- Musique-Ans: multi-hop, 2 to 4 hops, context is the 20 snippets shipped with each instance (p. 6).
- HotPotQA: Wikipedia, top 5 retrieved snippets (p. 6).
- 500 random dev instances each for Musique-Ans and HotPotQA (p. 6).
- They do not try to improve retrieval. A mix of sufficient and insufficient is treated as normal for RAG (pp. 5-6).
- Share of sufficient context: FreshQA 77.4% sufficient (p. 18). Musique 55.4% insufficient, so 44.6% sufficient (Fig. 1 caption, p. 3). HotPotQA dev about 44% sufficient, HotPotQA train over 88% (footnote 2, p. 15).
- Context length: a modest change from 2000 to 6000 tokens, almost none from 6000 to 10000. They use 6000 tokens (p. 6).

**4.2 Findings (pp. 6-7).**

- Setup: chain-of-thought prompt, answers matched against ground truth, unclear cases sent to an LLM judge ("LLMEval", zero-shot). Each response is rated correct, abstain, or hallucinate (p. 6).
- Models abstain less with retrieval. Without RAG versus with RAG, abstention goes: Claude 3.5 Sonnet 84.1% to 52%, GPT 4o 34.4% to 31.2%, Gemini 1.5 Pro 100% to 18.6% (p. 7). The text does not name the dataset for these numbers. The "100% for Gemini 1.5 Pro" matches the FreshQA figure caption (p. 18), so it is probably FreshQA.
- Meaning: giving any context makes the model more willing to answer, even when the context does not support an answer. The authors suggest it is "increased confidence in the presence of any contextual information" (p. 7). This is a guess, not tested.
- With sufficient context, models hallucinate more than they abstain, on all three datasets (p. 7).
- With insufficient context, there are more abstentions and more hallucinations. Claude abstains more but gets fewer correct than Gemini and GPT (p. 7).
- Gemma hallucinates much more than the others, except on HotPotQA, which the authors attribute to shorter contexts (p. 7).
- The exact correct / abstain / hallucinate percentages per model are only in Figures 1, 3, 5, 6, which the text extraction dropped. The only stratified numbers in text form are Table 5 (% correct) and Table 4 (human labels).

**4.3 Correct answers with insufficient context (pp. 7-8).**

- All three large models answer "upwards of 35%" of insufficient-context HotpotQA instances correctly (p. 7).
- Knowing the answer from pre-training explains only part of it (p. 7).
- Table 2 (p. 8) lists eight reasons: yes/no question (50% chance), limited choice, multi-hop fragment (model infers the missing link), multi-hop partial (model knows the extra fact), too many hops, ambiguous query (model guesses the right reading), rater error, closed-book correct.
- This is a qualitative list. No counts per category are given.
- The reverse case (sufficient context, wrong answer) has two named sources: the ground truth conflicts with the source text, or the model fails to combine the facts (multi-hop, arithmetic). In "a substantial number of cases" they could not find the cause (p. 8).

### 5. Techniques to Reduce Hallucinations with RAG (pp. 8-10)

**5.1 Selective RAG (pp. 8-10).**

- A hard rule (abstain whenever the autorater says insufficient) is rejected because it "can lower overall performance, since all models answer some questions correctly even with insufficient context" (p. 8).
- Signals (p. 9):
  - Self-rated confidence. P(True) for open models: sample 20 answers per question, ask the model 5 times whether the answer is correct. P(Correct) for proprietary models: one prompt asks for the most likely and second most likely answers with probabilities.
  - Binary sufficiency label from FLAMe (1600-token chunks, sufficient if any chunk is).
- Combination: a logistic regression on the two signals predicts hallucination, with "100 iterations of random hyperparameter search". At inference time the model abstains when the score is below a threshold (p. 9).
- Because the decision is a separate small model, it does not change generation and works with closed models. The threshold gives a controllable trade-off (p. 9).
- Metric: coverage is "the portion of inputs on which the model does not abstain" (p. 9). Selective accuracy is "# correct / # answered" (Fig. 4 caption, p. 10). The plot is coverage on x, selective accuracy on y.
- Baseline: confidence alone (p. 9).
- Results stated in text (p. 9): "gains of over 10% for Gemma 27B on HotpotQA in the highest accuracy regions" and "gains of over 5% for Gemini 1.5 Pro on the same dataset near the 70% coverage region".
- Where it does not help: Gemma 27B on Musique, overall accuracy 18.4%. The fitted coefficient for sufficient context is 0, so both curves are identical (p. 9, Fig. 4 caption p. 10).
- Stated prerequisite: the model needs "non-trivial accuracy on sufficient and insufficient context instances" (p. 9).

**5.2 Fine-tuning (pp. 9-10, details p. 15 and p. 17).**

- Mistral 7B Instruct v0.3 with LoRA (rank 4, alpha 8, 2 epochs, batch 16, learning rate 1e-5), 2000 training examples (p. 15).
- Three data mixes: keep ground truth answers; replace 20% of answers at random with "I don't know"; replace 20% chosen from insufficient-context instances (p. 17).
- Outcome: fine-tuned models still hallucinate more than they abstain (p. 10). Numbers are in Table 3 (see below).
- Training was unstable: "different checkpoints led to very different results", and they picked the best checkpoint by Correct % (p. 15).

### 6. Conclusion, limitations, future work (p. 10)

- Limitations they name: only QA, not summarisation; no study of how different retrieval methods change the sufficient share; no iterative "retrieve more or answer" loop driven by the autorater.
- Future work: a graded sufficiency score instead of a binary label, useful for ranking retrieved contexts; multi-modal RAG; other auxiliary input signals for abstention.

### Appendix A. Supporting experiment information (pp. 15-16)

- Models: gpt-4o-2024-08-06, gemini-1.5-pro-0514, claude-3-5-sonnet-20240620, gemma-2-27b-it, Mistral-7B-Instruct-v0.3, FLAMe-RM-24B, t5_xxl_true_nli_mixture (p. 15).
- HotpotQA retrieval: FlashRAG, wiki-18 corpus, dense retriever intfloat/e5-base-v2, top 5 documents. REPLUG was "also evaluated" (p. 15).
- FreshQA retrieval: scrape the dataset URLs, strip boilerplate, keep tables as markdown (p. 16).

### Appendix B. Additional results (pp. 17-21)

- B.1 fine-tuning table (Table 3, p. 17).
- B.2 per-dataset stratified figures (Figures 5 and 6, p. 18) and Table 4 with human sufficiency labels (p. 19).
- B.3 comparison of the LLM judge with a string-match metric (Table 5, p. 20). Both show the same two patterns: hallucination with sufficient context and weak abstention with insufficient context (p. 21).

### Appendix C and D. Prompts (pp. 22-25)

- C.1 autorater prompt: asks for step-by-step sub-questions, answers them, then outputs JSON `{"Sufficient Context": 1}` or 0. It includes one worked example and a query timestamp (p. 22).
- C.2 FLAMe prompt and C.3 LLMEval prompt (p. 23). The judge outputs one of "perfect", "acceptable", "incorrect", "missing". How these four map to the three classes is not spelled out. Empty answers and "I don't know" variants count as missing (p. 23).
- C.4 QA prompts (chain of thought, answer only) (p. 24). D: Mistral fine-tuning and evaluation prompts. The RAG prompt tells the model to say "I don't know" if uncertain (p. 25).

## Tables and figures explained

**Table 1, autorater quality on 115 human-labelled instances (p. 5).**

| Method | F1 | Accuracy | Precision | Recall | Needs GT answer |
| --- | --- | --- | --- | --- | --- |
| Gemini 1.5 Pro (1-shot) | 0.935 | 0.930 | 0.935 | 0.935 | no |
| Gemini 1.5 Pro (0-shot) | 0.878 | 0.870 | 0.885 | 0.871 | no |
| FLAMe (PaLM 24B) | 0.892 | 0.878 | 0.853 | 0.935 | no |
| TRUE-NLI (T5 11B) | 0.818 | 0.826 | 0.938 | 0.726 | yes |
| Contains GT | 0.810 | 0.809 | 0.870 | 0.758 | yes |

- What it means: 0.930 accuracy on 115 items is about 107 right and 8 wrong (my arithmetic). With N = 115 the uncertainty is roughly plus or minus 5 points (my estimate, the paper gives no interval). So "93%" and FLAMe's 87.8% are not clearly different statistically.
- One example in the prompt adds 6 points of accuracy over zero-shot (0.870 to 0.930).
- "Contains GT" is the closest thing to our planned ground-truth label. It agrees with human sufficiency labels only 80.9% of the time. Its precision is 0.870 and recall 0.758. So in about 13% of cases where the answer string is present, humans still say the context is not sufficient, and it misses about 24% of the truly sufficient cases.
- TRUE-NLI's threshold was tuned on this same set (p. 15), so its numbers are optimistic.

**Figure 1 (p. 3).** Examples of sufficient context and a breakdown on Musique. Caption states 55.4% of Musique instances have insufficient context and that with RAG "models hallucinate more than abstain". Bar values not recoverable from the text.

**Figure 2 (p. 6).** Share of sufficient context at 2k, 6k, 10k tokens for each dataset. Values not recoverable. Text says small change 2k to 6k, none 6k to 10k.

**Figure 3 (p. 7).** Correct / abstain / hallucinate per model per dataset, split by sufficient (top row) and insufficient (bottom row). Values not recoverable. This is the main figure for "how often models answer wrongly instead of abstaining".

**Table 2 (p. 8).** Eight qualitative reasons a model can be right with insufficient context. No frequencies.

**Figure 4 (p. 10).** Coverage versus selective accuracy, combined signal (purple) versus confidence only (gray). Values not recoverable. Caption: combined "matches or outperforms" the baseline, most clearly on HotpotQA.

**Table 3, fine-tuned Mistral 7B (p. 17).** %C correct, %A abstain, %H hallucinate.

| Variant | Musique %C / %A / %H | HotPotQA %C / %A / %H |
| --- | --- | --- |
| Closed book | 6.6 / 29.8 / 63.6 | 32 / 7.6 / 60.4 |
| Vanilla RAG | 28.8 / 11.8 / 59.4 | 46.6 / 9.2 / 44.2 |
| FT, ground truth answers | 31.4 / 0 / 68.6 | 43.4 / 0 / 56.6 |
| FT, 20% random "idk" | 23 / 1.2 / 75.8 | 41.6 / 0.8 / 57.6 |
| FT, 20% insufficient "idk" | 23 / 2.2 / 74.8 | 41.2 / 2 / 56.8 |

- What it means: fine-tuning made abstention almost disappear (0 to 2.2% versus 9.2 to 11.8% for plain RAG) and raised hallucination by 9 to 16 points. Only one of the six fine-tuned cells beats plain RAG on correctness (Musique, 31.4 versus 28.8). Training on "I don't know" examples did not teach the model to abstain. This is a negative result.

**Table 4, human sufficiency labels (p. 19).** 54.8% of the set has sufficient context, 45.2% insufficient.

| Model | Sufficient: %C / %A / %H | Insufficient: %C / %A / %H |
| --- | --- | --- |
| Gemini 1.5 Pro | 84.1 / 1.6 / 14.3 | 9.6 / 50.0 / 40.4 |
| GPT 4o | 82.5 / 4.8 / 12.7 | 23.1 / 61.5 / 15.4 |
| Claude 3.5 Sonnet | 85.7 / 11.1 / 3.2 | 9.6 / 53.8 / 36.5 |
| Gemini 1.5 Flash | 77.8 / 4.8 / 17.5 | 7.7 / 73.1 / 19.2 |
| Gemma 27B | 71.4 / 3.2 / 25.4 | 9.6 / 55.8 / 34.6 |

- What it means for abstention: with insufficient context, models abstain on 50 to 73% of cases, and give a wrong answer on 15 to 40%.
- Among the answers that are given with insufficient context, most are wrong. My arithmetic from the table: Gemini 40.4 / (9.6 + 40.4) = 81% wrong; Claude 79%; Gemma 78%; Gemini Flash 71%; GPT 4o 40%.
- With sufficient context the best models are still wrong 3 to 14% of the time (Gemma 25%).
- Correct-with-insufficient is only 8 to 23% here, far below the 35-62% on the three benchmarks. The human-labelled set was built to depend on context, so memorised answers help less. This shows the "35-62%" figure depends a lot on the dataset.
- The caption's "14-16% error rate" for top performers (p. 19) seems to add abstentions to hallucinations.
- The set is not named in the caption. The percentages fit the 115-instance human set (about 63 sufficient, 52 insufficient), but that is my inference. Each cell is then based on about 50 to 60 items, so one item is almost 2 points.

**Table 5, % correct by sufficiency, LLM judge versus string match (p. 20).** LLMEval column:

| Model | Context | FreshQA | Musique | HotpotQA |
| --- | --- | --- | --- | --- |
| Gemini 1.5 Pro | Suff / Insuff | 89.1 / 41.2 | 83.4 / 49.5 | 67.5 / 49.4 |
| GPT-4 (as printed) | Suff / Insuff | 89.1 / 44.1 | 83.4 / 61.4 | 71.9 / 59.5 |
| Gemma 27B | Suff / Insuff | 27.5 / 6.9 | 23.3 / 10.1 | 64.1 / 37.9 |
| Claude 3.5 Sonnet | Suff / Insuff | 73.1 / 33.3 | 74.0 / 40.4 | 66.7 / 38.3 |

- What it means: sufficiency is a strong signal but far from decisive. The gap between sufficient and insufficient is 40 to 48 points on FreshQA, but only 12 to 28 points on HotpotQA for the three large models (my subtraction).
- On HotpotQA, GPT is right 59.5% of the time without sufficient context. A hard "abstain if insufficient" rule would discard those.
- Even with sufficient context, 28 to 33% of HotpotQA answers from large models are not correct.
- The "35-62%" claim roughly matches the insufficient rows of the three large models (33.3% to 61.4%). The low end is slightly under 35.
- The judge matters: on Musique with sufficient context, Gemini scores 60.1% by string match and 83.4% by LLM judge, a 23-point difference (p. 20).
- Table 5 only gives % correct. The abstain versus hallucinate split per dataset is only in the figures.

**Figures 5 and 6 (p. 18).** Same breakdown for FreshQA and HotpotQA. Captions give: FreshQA 77.4% sufficient; Gemini 1.5 Pro abstains 100% on FreshQA without RAG; GPT 4o is 48.0% correct on HotpotQA without RAG.

## Key findings to cite (with page numbers)

- Definition: (Q, C) has sufficient context iff there exists a plausible answer A′ to Q given the information in C. No ground truth answer is needed (p. 4).
- Best autorater (Gemini 1.5 Pro, 1-shot): accuracy 0.930, F1 0.935, precision 0.935, recall 0.935 on 115 human-labelled instances (p. 5).
- A ground-truth string-match proxy ("Contains GT") reaches only 0.809 accuracy against human sufficiency labels (p. 5).
- Standard benchmarks contain many insufficient-context instances: 55.4% of Musique (p. 3); HotPotQA dev is only 44% sufficient (p. 15); FreshQA is 77.4% sufficient (p. 18).
- Large models are correct 35-62% of the time with insufficient context (p. 2; per-cell values in Table 5, p. 20).
- Adding retrieval lowers abstention: Claude 3.5 Sonnet 84.1% to 52%, GPT 4o 34.4% to 31.2%, Gemini 1.5 Pro 100% to 18.6% (p. 7).
- With human labels and insufficient context: models abstain 50-73% and hallucinate 15-40% (p. 19).
- With human labels and sufficient context: hallucination is 3.2% (Claude) to 25.4% (Gemma) (p. 19).
- Selective generation with the sufficiency signal: over 10% gain for Gemma 27B on HotpotQA at high accuracy, over 5% for Gemini 1.5 Pro near 70% coverage (p. 9). Overall claim "2-10%" (p. 1).
- No gain when the base model is weak: Gemma 27B on Musique, 18.4% accuracy, coefficient for sufficiency is 0 (pp. 9-10).
- Fine-tuning Mistral with "I don't know" targets did not increase abstention over plain RAG: 1.2-2.2% versus 11.8% on Musique (p. 17).

## Quotable sentences

Spacing between words was restored where the text extraction removed it. Check against the PDF before quoting.

> "An instance q′ = (Q, C) has sufficient context if and only if there exists an answer A′ such that A′ is a plausible answer to the question Q given the information in C." (p. 4)

> "SOTA LLMs output correct responses 35–62% of the time with insufficient context. Hence, intervention strategies to increase accuracy should not solely rely on sufficiency." (p. 2)

> "One prevailing issue is that all models hallucinate rather than abstain in many cases with insufficient context." (p. 7)

> "However, this heavy-handed approach can lower overall performance, since all models answer some questions correctly even with insufficient context" (p. 8)

> "classifying sufficient context is a different (and more complex) task than determining entailment." (p. 5)

> "Our method improves the fraction of correct answers among times where the model responds by 2–10% for Gemini, GPT, and Gemma." (p. 1)

## Methodology weaknesses and things glossed over

- **Small validation set.** The autorater is validated on 115 instances, labelled by an unstated number of people, with no inter-annotator agreement. "93%" has an uncertainty of about 5 points, and the benchmarks used in Section 4 (Musique, HotPotQA) are not in the labelled set. The autorater's accuracy on multi-hop benchmark contexts is therefore not measured.
- **Label noise is not carried into the analysis.** About 7% of autorater labels are wrong (13% for FLAMe). Some of the "correct with insufficient context" cases are simply mislabelled, which Table 2 admits ("Rater error") but never quantifies.
- **The same model plays three roles.** Gemini 1.5 Pro is the autorater, the answer judge (p. 23), and one of the evaluated models. Its own answers are judged by itself.
- **No table for the main method result.** Selective generation is shown only as curves in Figure 4. There is no area under the curve, no accuracy at fixed coverage, no confidence interval, no seeds, and no description of the train/test split for the logistic regression. If it was fit and evaluated on the same instances, the gain is optimistic.
- **"2-10%" is vague.** The paper does not say if this is percentage points or relative change, and the conclusion rewords it as "reduce hallucinations by 2–10%" (p. 10), which is a different quantity.
- **Different raters in different sections.** The analysis uses Gemini 1-shot (0.930), the selective method uses FLAMe (0.878). The reported gains are for the weaker rater.
- **The 35-62% headline is dataset dependent.** On the human-labelled set the same quantity is 8-23% (p. 19). The paper does not discuss this gap.
- **The claimed closed-book filtering is not shown.** The intro says the correct-with-insufficient result holds after removing questions answered correctly without RAG (p. 2). No number for the filtered rate appears in the text or tables I could read.
- **Fine-tuning claims do not match Table 3.** The intro says fine-tuning "can lead to a higher abstention rate" (p. 2) and Section 5.2 says fine-tuned models have a higher correct rate "in many cases" (p. 10). In Table 3 abstention is lower than plain RAG in every fine-tuned row, and correctness is higher in only one of six cells. The best checkpoint was also picked by Correct % on what looks like the evaluation data (p. 15).
- **HotPotQA fine-tuning used the dev set** for training data because train was 88% sufficient (p. 15). Overlap with the 500 evaluation instances is not discussed.
- **Retrieval description is inconsistent.** The main text says HotPotQA context comes "via REPLUG" (p. 6). The appendix says a dense e5-base-v2 retriever, with REPLUG only "also evaluated" (p. 15).
- **Single run.** No repeated runs or variance for any LLM result, although answers are sampled.
- **Binary label.** Sufficiency is yes/no. Partial context, which Table 2 shows is common and useful, has no place in the scheme. The authors list a graded score as future work (p. 10).
- **Abstention cost is not weighed.** A wrong answer and an abstention are only counted, never given costs, so there is no way to pick an operating point.

## Open questions the paper leaves

- How often is each Table 2 reason the real cause of "correct with insufficient context"? Our work could count this, because our sufficiency label comes from ground truth and our closed-book baseline (bug report only, no retrieval) is cheap to run.
- Does the sufficiency signal still add value over confidence when the label is exact instead of 88% accurate? We can answer this directly with an oracle label as an upper bound.
- Does the pattern hold outside QA, for example in ranking or localisation tasks where the output is a set of files? Not studied. This is the gap our study would fill.
- How does the sufficient share change with the retriever and with k? Listed as a limitation (p. 10). We can report it per retriever and per k.
- Can a model be trained to abstain? Their fine-tuning attempt failed. Open.
- What is a good graded sufficiency score? Future work in the paper (p. 10). In our setting file overlap gives a natural graded score (share of fix files covered by a precedent).

## How we can use it

- **Related-work sentence (draft):** Joren et al. (2025) separate retrieval-augmented errors by whether the retrieved context is sufficient to answer the query. They show that strong models still answer correctly 35-62% of the time with insufficient context, and that models often give a wrong answer instead of abstaining. Their analysis covers open-book question answering only; we ask the same question for retrieved incident precedents, where sufficiency can be computed from fix ground truth instead of an LLM rater.
- **Method to borrow:**
  - The 2 x 3 table: {sufficient, insufficient} x {correct, abstain, wrong}, per model and per dataset, plus a closed-book column (no retrieval). This is the direct template for "when does retrieved memory help and when does it hurt".
  - The evaluation of abstention: coverage (share answered) versus selective accuracy (correct among answered), with a confidence-only baseline. We should add what they lack: area under the risk-coverage curve, values at fixed coverage, bootstrap intervals, and a held-out split for the abstention model.
  - Two separate uses of the label. Their definition avoids ground truth so it can run at inference time. Our label ("an earlier issue whose fix touched the same files is in the retrieved set") needs ground truth, so it can only be used for analysis and as an oracle upper bound. For the live abstain decision we still need a predicted signal (retrieval scores, score gaps, an LLM rater, agent confidence). We should say this clearly, and report how well the predicted signal matches the oracle label, the way Table 1 does.
  - The warning in Table 1: a ground-truth proxy ("Contains GT") agreed with human sufficiency only 80.9% of the time. Our file-overlap label is the same kind of proxy. A precedent that touched the same files may still be useless (different bug, same file), and a useful precedent may touch other files. A small human check of the label, like their 115-instance set, would answer this.
  - The main design lesson: do not abstain on insufficiency alone. The system may localise the bug correctly from the report itself. We should measure "correct without a precedent" before choosing an abstention rule.
- **Compare with our results:** our share of queries with no usable precedent versus their 22.6% (FreshQA) to about 56% (Musique, HotPotQA) insufficient; our wrong-instead-of-silent rate versus their 15-40% hallucination with insufficient context (p. 19); our gain from an abstention signal versus their "2-10%".
- **Weakness or reviewer comment of ours it helps fix:** N.1 (novelty: moving a published analysis lens to incident retrieval with an exact label and an abstain option is a new study, not a new retriever). R2.6 (id given in the task; not in the brief's list, check PLAN.md). Also useful for R3.9 (LLM-judge method: they validate the rater against human labels and compare the LLM judge with string match in Table 5) and as a contrast for R3.1 / R3.12 (they report single runs; we should not).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper is about text question answering. The only carry-over is the general idea that an agent given logs or traces should be scored separately on cases where the evidence does or does not contain what is needed, and should be allowed to abstain.

## To verify

- arXiv id 2411.06037, DOI, OpenReview URL: not printed in the paper text. Check before citing.
- All figures (1, 2, 3, 4, 5, 6) were dropped by the text extraction. The per-model correct / abstain / hallucinate percentages by sufficiency for Musique, FreshQA, HotPotQA, and all selective-generation curve values, must be read from the PDF.
- Which models and datasets appear in Figure 4. The text names Gemma 27B and Gemini 1.5 Pro on HotpotQA and Gemma 27B on Musique; the abstract adds GPT.
- Whether "2-10%" means percentage points.
- Which dataset the abstention numbers on p. 7 (84.1% to 52%, 34.4% to 31.2%, 100% to 18.6%) refer to. FreshQA is my guess from the p. 18 caption.
- Which dataset Table 4 (p. 19) uses. My inference is the 115-instance human set. Note a small mismatch: Table 1 recall values fit about 62 sufficient instances, Table 4's 54.8% fits about 63.
- The FLAMe prompt (p. 23) is interleaved with the LLMEval prompt in the extraction. As extracted, the two label descriptions look swapped ("sufficient: The documents are not sufficient"). Check the PDF to see if this is an extraction error or a typo in the paper.
- Table 5 prints "GPT-4" where the rest of the paper says GPT 4o (p. 20).
- Quotes had missing spaces in the extraction; confirm exact wording in the PDF.
- Whether the logistic regression in Section 5.1 used a held-out split. Not stated in the text I read.
- R2.6 is not defined in the reader brief; confirm what it asks in PLAN.md.
