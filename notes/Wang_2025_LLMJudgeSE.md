# Can LLMs Replace Human Evaluators? LLM-as-a-Judge in Software Engineering

## Citation

- **APA:** Wang, R., Guo, J., Gao, C., Fan, G., Chong, C. Y., & Xia, X. (2025). Can LLMs replace human evaluators? An empirical study of LLM-as-a-judge in software engineering. *Proceedings of the ACM on Software Engineering, 2*(ISSTA), Article ISSTA086, 23 pages. https://doi.org/10.1145/3728963
- **In-text:** (Wang et al., 2025)
- **PDF:** `referenced-research-papers/Wang_2025_LLMJudgeSE.pdf`
- **Version:** The extracted text carries the ACM reference format and the running footer "Proc. ACM Softw. Eng., Vol. 2, No. ISSTA, Article ISSTA086. Publication date: July 2025" on every page (p. 1). So the page layout matches the published ISSTA 2025 article (pages ISSTA086:1 to ISSTA086:23). The task said this file came from arXiv (2502.06193); the arXiv id is not printed in the text, so it is not confirmed here. Page numbers below are the 1-23 page markers of the file. "Received 2024-10-31; accepted 2025-03-31" (p. 23).
- **Cite key:** wang2025llmjudgese

```bibtex
@article{wang2025llmjudgese,
  author  = {Wang, Ruiqi and Guo, Jiyu and Gao, Cuiyun and Fan, Guodong and Chong, Chun Yong and Xia, Xin},
  title   = {Can LLMs Replace Human Evaluators? An Empirical Study of LLM-as-a-Judge in Software Engineering},
  journal = {Proceedings of the ACM on Software Engineering},
  year    = {2025},
  volume  = {2},
  number  = {ISSTA},
  pages   = {},
  articleno = {ISSTA086},
  numpages = {23},
  doi     = {10.1145/3728963}
}
```

## Why it matters for our paper (2–4 lines)

It is the SE-venue evidence that an LLM judge cannot be trusted by default: how well it agrees with humans changes a lot from task to task (Pearson R about 81 on code translation, about 26 on code summarization, p. 12). This supports our plan to validate our own judge against 2-3 lab raters before using it (R3.9, R1.10). Its human-study protocol (2 raters, 1-5 rubric, average, report rater-rater correlation) is a small design we can copy and improve. Use in: method (judge validation), threats to validity, related work.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical (meta-evaluation of evaluation methods) |
| Data source | 3 public SE datasets: CodeTransOcean (MultilingualTrans subset), ComplexCodeEval, CodeXGLUE code-text subset (p. 7) |
| Scope (country, system, domain) | Code translation, code generation, code summarization; languages limited to Java, Python, C, C++ (p. 7) |
| Period | Not stated. GPT-4o version 2024-08-06 (p. 8, footnote 8); submitted 2024-10-31 (p. 23) |
| Sample size (N, unit) | 50 instructions per task x 3 responses = 150 responses per task, 450 responses and 900 ordered response pairs in total (p. 8). 2 human raters score all 450 (p. 9) |
| Main method | Score each response with 5 conventional metrics and 7 LLM-judge methods plus 2 fine-tuned judges and their 2 base models; correlate with the human score |
| Evaluation (metric, baseline) | Spearman rho, Pearson R, Kendall tau vs the mean of two human scores; for pairwise: Accuracy and swap Agreement. Baselines: BLEU, ROUGE-L, METEOR, ChrF++, CrystalBLEU (pp. 9-11) |
| Main finding (one line, with number) | Best judge reaches R = 81.32 on translation and 68.51 on generation, but at most 26.19 on summarization, where ROUGE-L gets 47.01 (p. 12, Table 3) |

## Section-by-section notes

All correlations, accuracies and agreements in the paper are multiplied by 100 (p. 11). So "81.32" means r = 0.8132.

### Abstract (p. 1)

- Problem: Pass@k needs unit tests and cannot score text; BLEU-type metrics measure word overlap, not meaning. LLM-as-a-judge is the new trend but its agreement with humans on SE tasks "remains unexplored".
- Design: 7 LLM-judge methods using general LLMs, plus 2 LLMs fine-tuned for evaluation. Responses are generated and manually scored on 3 SE datasets, then each method scores the same responses.
- Headline: output-based methods reach Pearson 81.32 (translation) and 68.51 (generation), against ChrF++ at 34.23 and 64.92.
- Claim: the best methods "can potentially replace human evaluations in certain SE tasks".
- Note: the abstract does not mention the summarization failure. The gap on generation is small (68.51 vs 64.92), so "noticeably outperforming" is true only for translation.

### 1. Introduction (pp. 2-3)

- Motivation repeats the abstract. Existing judge benchmarks contain few and simple coding tasks, so results there may not hold on real SE tasks.
- Sample: 50 random instructions per dataset, 3 of 12 code LLMs answer each, giving 450 (instruction, response, score) triplets (p. 2).
- RQ1: which judge method agrees best with humans, and do they beat conventional metrics.
- RQ2: how do judge scores behave (correlation between methods, score distributions).
- RQ3: how do judges do on pairwise comparison (pick the better of two, or a tie). Only output-based methods are tested here.
- Stated conclusions (p. 3): agreement "heavily depend[s] on the SE tasks"; output-based methods with large LLMs are best; pairwise comparison is inaccurate and unstable when the two responses swap position.
- Claimed contribution: "the first empirical study" of LLM-as-a-judge specifically on SE tasks (p. 3).

### 2. Related Work (pp. 4-5)

- 2.1 Code LLMs: background only (CodeBERT, CodeT5, Codex, CodeLlama, DeepSeek-Coder).
- 2.2 SE benchmarks and metrics: most benchmarks have instructions and references but no responses of mixed quality with human scores, so they cannot test a metric. Two exceptions named: NoFunEval and CodeUltraFeedback (p. 4).
- 2.3 LLM-as-a-judge in NLP, three families (p. 5):
  - Embedding-based (BERTScore, MoverScore, CodeBERTScore): compare token embeddings of response and reference. Still a similarity-to-reference measure.
  - Probability-based (BARTScore, GPTScore, FFLM): use the probability the LLM gives to the response.
  - Output-based (G-Eval, ChatEval; fine-tuned judges InstructScore, PandaLM, X-Eval): the LLM writes a verdict. Works with closed models and can explain the score.

### 3. LLM-as-a-Judge Framework Overview (pp. 5-6)

- Formal notation for the three families. Fig. 1 is the overview picture (not recoverable from text).
- Scales: embedding methods give [0,1]; probability methods give log-probabilities (negative numbers); most output-based methods use 1-5 or 1-10 (p. 6).
- Individual scoring is used in RQ1 and RQ2, pairwise in RQ3.

### 4. Study Design (pp. 6-11)

**4.1.1 Instruction collection (p. 7)**
- Code translation: CodeTransOcean, MultilingualTrans subset, 7545 samples, 8 languages, average test-set length 491 tokens. Source is Rosetta Code.
- Code summarization: CodeXGLUE code-text subset (filtered CodeSearchNet), 14918 Python and 10955 Java samples after filtering. The "reference" is the function docstring.
- Code generation: ComplexCodeEval, 3897 Java and 7184 Python samples, with project dependencies.
- Only test sets used. Languages limited to Java, Python, C, C++ "according to the human evaluators' expertise".
- Length limits: 1536 tokens for instructions, 1536 for reference answers, 1024 for judge outputs.
- 50 instructions sampled per dataset, 150 in total (p. 8).

**4.1.2 Response generation (p. 8)**
- 12 code LLMs from 7 families (Table 1), run with vLLM on 4 A100-40GB GPUs.
- For each instruction, 3 LLMs are picked at random and give responses A, B, C.
- Pairs: (A,B), (A,C), (B,C) and the reversed (B,A), (C,A), (C,B). So 150 responses and 300 ordered pairs per task.
- Two repairs after pilot runs, both important:
  - Many CodeXGLUE reference summaries "are in fact incorrect". They required at least 15 tokens in the reference, re-sampled, and checked each instruction by hand.
  - On code generation the LLMs could not use the dependencies, which made human scoring "almost impossible to yield meaningful scores". They re-sampled instructions with at most 5 dependencies and used GPT-4o to write a signature and short description for each dependency, taken from the reference answer. They checked by hand that nothing else leaked.

**4.1.3 Manual evaluation (pp. 8-9)**
- Two aspects per task. Aspect 1 is fit to the instruction (for example "Consistency with Code" for summarization). Aspect 2 is the quality of the response itself (for example "Readability & Idiomatic Usage" for translation).
- Integer scale 1 to 5 with written criteria per score. Meaning: 5 is near perfect, 4 or 3 has minor or major issues but still makes sense, 2 or 1 is "practically useless" (p. 9).
- Example rubric printed (Readability for summarization): 5 "Extremely clear, concise, and well-structured"; 1 "Very confusing, with significant language or structural issues" (p. 9). Other rubrics are only in the repository.
- "Two human evaluators with expertise in the chosen programming languages" judge each of the 450 responses (p. 9).
- Raters see the instruction, the reference answer and the response.
- Each rater scores both aspects first, then gives an overall score, which need not be the average of the two aspects.
- Final human score = mean of the two raters' overall scores.
- Rater agreement (footnote 10, p. 9), in the order translation, generation, summarization: Spearman rho (83.07, 75.42, 74.20), Pearson R (85.86, 79.70, 73.74), Kendall tau (72.26, 63.40, 62.57). The paper calls this "a high level of agreement".
- Pairwise human labels are not collected separately. They are derived: if the two final scores differ by less than 0.5 it is a tie, else the higher score wins. The 0.5 threshold was chosen so about one third of pairs are ties (footnote 11, p. 9).

**4.2 Selected methods (pp. 9-11)**
- Conventional (need response and reference, not the instruction): BLEU, ROUGE-L, METEOR, ChrF++, CrystalBLEU. Tokenizer swapped to Tiktoken o200k_base where possible.
- Embedding-based: BERTScore and MoverScore, with UniXcoder as the encoder.
- Probability-based: GPTScore and FFLM, using davinci-002 because newer OpenAI models do not return prompt-token probabilities. GPTScore was changed: the instruction is added to both conditions (p. 10).
- Output-based, prompt contains only instruction, response and the two aspects. No reference answer (p. 10).
  - Vanilla: one pass, temperature 0, score each aspect then the overall score. Models: DeepSeek-Coder-V2-Lite (local), DeepSeek-V2.5 and GPT-4o (API).
  - G-Eval (GPT-4o): the LLM first writes evaluation steps; then 20 passes at temperature 1.0, scores averaged; score asked first with a 20-token limit. Pairwise: results coded 1, -1, 0 and averaged; a draw if the absolute mean is below 0.7 (p. 11).
  - BatchEval (GPT-4o): 5 rounds, batches of 10 responses per pass, temperature 0.2. Batches mix score levels so the LLM sees a spread.
  - SFT group: Auto-J and Prometheus-v2-BGB-8x7B, with their base models Llama2-13B-Chat and Mixtral-8x7B-Instruct. Greedy decoding. Aspects are left out for Auto-J and Llama2 because Auto-J's template has no slot for them.
- Verdict parsing by regular expressions ("Overall: X", "[[X]]", "First/Second/Draw"). If no valid verdict is found or the score is above 10, the method gets a score of -1, or "draw" for pairwise, "as a penalty" (p. 11).
- So the count is: 2 embedding + 2 probability + 3 output-based designs (Vanilla, G-Eval, BatchEval) = 7 methods; plus 2 fine-tuned judges and their bases. Table 3 has 14 judge rows and 5 metric rows.

**4.3 Meta-evaluation (p. 11)**
- Individual scoring: Spearman rho, Pearson R, Kendall tau against the human score. p < 0.05 checked for each coefficient in RQ1.
- Pairwise: Accuracy against the derived human label, and Agreement = whether the judge gives the same judgment after the two responses swap position.

### 5. Study Results (pp. 11-17)

**5.1 RQ1: alignment with human scores (pp. 11-14, Table 3)**
- Translation: BatchEval is best at rho 73.67, R 81.32, tau 59.80. G-Eval, DeepSeek-V2.5 and GPT-4o also reach R > 70 or rho > 60. Conventional metrics top out at R 34.23, rho 31.30 (p. 11).
  - Authors' reason: translated code often copies the source with small language changes, while the reference may be written quite differently. Reference-based metrics punish this; reference-free judges do not (p. 12).
- Generation: best conventional metric is METEOR at rho 67.11, R 65.55, tau 49.66. DeepSeek-V2.5 is "the only LLM outperforming them" at rho 66.39, R 68.51, tau 54.74 (p. 12). Note its rho is in fact slightly below METEOR's.
  - Authors' reason: ComplexCodeEval is about calling project dependencies correctly, so word overlap with the reference is informative, and the LLM knows little about those dependencies (pp. 12-13).
- Summarization: judges "hardly" reach 30 on any coefficient and some are negative. Conventional metrics are also weak: rho, R < 50 and tau < 40 (p. 13).
  - Authors' reason: many response LLMs explain the code step by step instead of summarizing; the judges do not detect this.
- Finding 1 (p. 13): low generalizability. Judges beat metrics on translation, tie on generation, lose on summarization.
- Embedding and probability methods are capped at R = 34.77, 47.35, 29.44 for the three tasks, against output-based 81.32, 68.51, 26.19 and conventional 34.23, 65.55, 47.01 (p. 13). The authors call them "impractical for evaluating SE tasks".
- Fine-tuned judges: Auto-J and Prometheus 2 beat their base models "with a 5.18% to 16.03% increase in Pearson's R", reaching R = 38.92 and 40.33 on generation, but stay far below large LLMs. Possible reasons given: small size (13B and 47B) and training on NLP, not SE, evaluation (p. 13).
- Inference strategies on GPT-4o add at most delta R = 2.21, 6.03, 3.04 (p. 13). They cost more tokens. The authors conclude plain greedy decoding with a top LLM "remains a viable" solution.
- Finding 2 (p. 14): output-based methods with large state-of-the-art LLMs are best, whatever the inference strategy.

**5.2 RQ2: score characteristics (pp. 14-16, Tables 4-5, Fig. 2)**
- Methods in the same family correlate with each other (rho_inner > 60 in most non-SFT cases) and not with other families (rho_other < 50 everywhere) (p. 14).
- Fine-tuned judges disagree even with each other (rho_inner 24.25, 27.44, 23.44).
- Large-LLM judges agree with each other: rho > 80 on translation and > 65 on generation. Small-LLM judges give rho < 50 with large ones and < 30 among themselves (p. 15, Table 5).
- Finding 3 (p. 15).
- Only embedding methods look like conventional metrics (rho_conv = 81.45, 79.78, 57.07) (p. 15).
- Score distributions (Fig. 2): GPT-4o, G-Eval and DeepSeek-V2.5 peak between 0.6 and 0.8 on the rescaled [0,1] axis, like humans. ChrF++ and MoverScore peak much lower. Prometheus 2 also has a human-like shape but does not agree with humans (p. 16).
- Finding 4 (p. 16).

**5.3 RQ3: pairwise comparison (pp. 16-17, Table 6)**
- Translation: G-Eval 64.67 and BatchEval 65.33 Accuracy; all methods outside GPT-4o and DeepSeek-V2.5 are below 50.
- Generation: even the best "struggle to achieve 50 Accuracy". Summarization: "completely unusable".
- Consistency: the most accurate methods on translation and generation have Agreement "below 25". The most consistent ones (SFT group) are barely above the 1/3 random level in accuracy.
- Inference strategies help more here than in scoring: BatchEval gives +8 Accuracy for GPT-4o on translation, compared with +3 Spearman in RQ1 (p. 16).
- Finding 5 (pp. 16-17).

### 6. Discussion (pp. 17-19)

**6.1 Case study (p. 17, Fig. 3)**
- Pass case, translation: C code with a seeded custom random generator is translated to Python that calls the standard library with no seed and a wrong range [0,1000000]. GPT-4o spots the lost intent and gives 3/5, but misses the range error.
- Fail case, summarization: a response gives an over-detailed, step-by-step summary. GPT-4o gives 5/5. The authors link this to verbosity bias.
- Only two cases, both hand-picked. No count of how often each failure type happens.

**6.2 Implications (pp. 18-19)**
- For developers:
  - Use output-based methods with large LLMs such as GPT-4o or DeepSeek-V2.5.
  - "Individual scoring should be preferred over pairwise comparison with current methods."
  - Translation and generation: judges can be used alone, mainly when there is no reference or an explanation is needed.
  - Summarization: judges "should not be used directly or alone"; they may complement conventional metrics if prompts are designed against known biases.
- For researchers:
  - Build SE-specific human-preference datasets to fine-tune smaller judges.
  - Design SE-specific or task-specific evaluation methods instead of general frameworks.
  - Give the judge insights from earlier evaluation sessions and several responses at once, as humans do.
  - Multi-agent judges, to copy human discussion.
  - The summarization failure shows a mismatch between what the benchmark wants (short docstring-style summaries) and what the LLM assumes the task is (detailed explanation).

### 7. Conclusion (p. 19)

- Performance ranges "from near-human to unusable" for individual scoring, and is generally worse for pairwise comparison.
- Data availability: code and data at https://github.com/BackOnTruck/llm-judge-empirical (ref. [46], p. 22).

### Missing sections

- There is no threats-to-validity section, no limitations section, and no appendix. References run pp. 19-23.

## Tables and figures explained

**Table 1 (p. 8).** Response-generating LLMs: CodeLlama-Instruct 7/13/34B, DeepSeek-Coder 1.3/6.7/33B, MagiCoder-S-DS 6.7B, Codestral-v0.1 22B, DeepSeek-Coder-V2-Lite 16B, CodeGeeX4-ALL 9.4B, Qwen2.5-Coder 1.5/7B. Sizes from 1.3B to 34B. Meaning: the mix of weak and strong models is what creates a spread of response quality. Without a spread, correlation with humans would be close to zero for any judge.

**Table 2 (p. 8).** Context given to the response LLMs: original code for translation and summarization; signature, description and dependencies for generation.

**Table 3 (p. 12).** The main table. Values are correlation x 100 with the mean human score, n = 150 responses per task. Order in each cell below: rho / R / tau.

| Method | Translation | Generation | Summarization |
| --- | --- | --- | --- |
| BLEU | 31.12 / 28.08 / 22.43 | 58.08 / 55.83 / 41.90 | 19.80 / 24.77 / 16.78 |
| ROUGE-L | 28.55 / 28.57 / 20.29 | 55.72 / 57.62 / 40.81 | 48.45 / 47.01 / 35.47 |
| METEOR | 22.48 / 31.79 / 15.98 | 67.11 / 65.55 / 49.66 | 38.83 / 40.01 / 28.27 |
| ChrF++ | 31.30 / 34.23 / 22.65 | 64.02 / 64.92 / 46.60 | 47.26 / 44.65 / 33.86 |
| CrystalBLEU | 23.63 / 25.26 / 17.43 | 59.02 / 56.65 / 42.88 | 23.19 / 24.96 / 17.24 |
| BERTScore | 27.72 / 32.49 / 19.54 | 41.39 / 44.74 / 30.36 | 21.71 / 21.89 / 15.57 |
| MoverScore | 28.29 / 26.22 / 19.99 | 46.64 / 47.35 / 33.66 | 31.86 / 29.44 / 22.82 |
| GPTScore | 33.53 / 34.77 / 25.12 | 46.65 / 45.42 / 35.00 | -13.34 / -15.04 / -9.28 |
| FFLM | 34.03 / 29.37 / 25.50 | 29.31 / 29.62 / 21.65 | -2.29 / -8.71 / -1.94 |
| DSC2-Lite (vanilla) | 33.10 / 46.26 / 26.56 | 15.71 / 28.28 / 12.50 (*) | -17.76 / -17.47 / -15.25 |
| DeepSeek-V2.5 (vanilla) | 62.43 / 70.27 / 49.48 | 66.39 / 68.51 / 54.74 | 17.73 / 18.10 / 14.14 |
| GPT-4o (vanilla) | 70.67 / 79.11 / 57.85 | 54.70 / 57.02 / 43.56 | 24.52 / 23.15 / 19.27 |
| G-Eval (GPT-4o) | 68.96 / 77.14 / 52.90 | 60.71 / 63.05 / 46.36 | 23.34 / 26.19 / 17.18 |
| BatchEval (GPT-4o) | 73.67 / 81.32 / 59.80 | 59.54 / 63.04 / 48.62 | 22.56 / 22.46 / 18.39 |
| Llama2 | 2.61 / 1.03 / 1.92 (*) | 23.91 / 22.89 / 18.94 | -15.61 / -15.81 / -12.82 |
| Auto-J | 20.99 / 14.43 / 17.45 (*) | 36.53 / 38.92 / 29.79 | -5.13 / -4.92 / -4.36 |
| Mixtral | 24.67 / 34.07 / 19.52 | 14.41 / 25.32 / 11.18 (*) | -3.97 / -8.98 / -3.39 |
| Prometheus | 32.42 / 39.25 / 26.60 | 29.03 / 40.33 / 23.09 | -17.12 / -17.14 / -14.24 |

(*) These cells were glued together in the text extraction (for example "15.7128.2812.50"). I split them on the two-decimal pattern. The split matches numbers quoted in the prose (for example 40.33 - 25.32 and 38.92 - 22.89), but check against the PDF. The paper marks coefficients with p > 0.05 in red; the colour is lost in the text, so which cells are not significant is unknown.

What the numbers mean:
- Translation: the best judge (R = 0.81) is close to the two humans' agreement with each other (R = 0.86, p. 9). The best non-LLM metric is at 0.34. So here the judge is a real replacement and overlap metrics are close to useless.
- Generation: best judge 0.685 vs best metric 0.656 (METEOR). A gap of about 0.03 with n = 150 is well inside sampling noise. The honest reading is "a tie", which is what Finding 1 says, not what the abstract suggests. Human-human is 0.80, so there is a clear gap of about 0.11 to humans.
- Generation, GPT-4o alone: R = 57.02, below METEOR, ChrF++ and ROUGE-L. Only DeepSeek-V2.5 beats the metrics. So "use GPT-4o" is not supported on this task.
- Summarization: best judge R = 0.26 vs ROUGE-L 0.47 vs human-human 0.74. An R of 0.26 means the judge explains about 7% of the variance in human scores (0.26 squared). It is not usable. Several judges are negatively correlated with humans, so they rank worse responses higher.
- Model choice matters much more than prompting tricks: going from GPT-4o vanilla to BatchEval adds 2.21 R points on translation; going from a 16B model to GPT-4o adds about 33 points (46.26 to 79.11).
- No judge is best on all three tasks. BatchEval wins translation, DeepSeek-V2.5 wins generation, G-Eval has the top judge R on summarization.

**Table 4 (p. 14).** For each family, the maximum Spearman rho with conventional metrics, with other families, and inside the family. Embedding-based: rho_conv 81.45 / 79.78 / 57.07, so they are basically another overlap metric. Output-based without SFT: rho_inner 90.64 / 88.25 / 79.43. Meaning: the large-LLM judges agree strongly with each other even on summarization (79.43), where they all disagree with humans. High agreement between judges is not evidence that they are right. This is a useful warning for us: agreement between two LLM judges cannot replace a human check.

**Table 5 (p. 14).** Min and max rho between output-based methods by model size. Large-Large: 83.04 to 90.64 (translation), 68.63 to 88.25 (generation), 31.50 to 79.43 (summarization). Small-Small: max 24.25 / 27.44 / 23.44. Small-Large: max 48.92 / 37.84 / 48.21. Meaning: small judges (< 50B) give scores that are close to unrelated to each other and to the large judges. Note three of the "Large" methods share one model (GPT-4o), so part of the high Large-Large agreement is the same model agreeing with itself.

**Table 6 (p. 17).** Pairwise comparison, three classes (first better, second better, tie), random = 33.33.

| Method | Trans. Acc / Agr | Gen. Acc / Agr | Summ. Acc / Agr |
| --- | --- | --- | --- |
| DSC2-Lite | 44.67 / 36.00 | 38.67 / 36.67 | 30.33 / 32.00 |
| DeepSeek-V2.5 | 51.00 / 10.67 | 48.33 / 16.67 | 26.67 / 16.67 |
| GPT-4o | 57.33 / 13.33 | 49.33 / 13.33 | 25.00 / 16.00 |
| G-Eval | 64.67 / 17.33 | 54.67 / 15.33 | 34.33 / 32.67 |
| BatchEval | 65.33 / 21.33 | 52.67 / 24.00 | 36.33 / 38.00 |
| Llama2 | 36.00 / 78.67 | 34.67 / 72.67 | 31.67 / 56.00 |
| Auto-J | 33.33 / 52.00 | 38.33 / 28.67 | 23.33 / 16.00 |
| Mixtral | 29.00 / 48.67 | 32.00 / 40.00 | 32.67 / 48.67 |
| Prometheus | 33.67 / 35.33 | 37.67 / 31.33 | 42.00 / 26.00 |

What the numbers mean:
- Best accuracy is 65.33, only about twice the random level. On summarization GPT-4o and DeepSeek-V2.5 are below random (25.00 and 26.67).
- Agreement of 10 to 24 for the large judges is below the 33.33 a random labeller would get. If Agreement means "same winner after the swap", this says the verdict changes in roughly 80-90% of pairs, which would be very strong position bias. The paper does not define Agreement precisely enough to rule out another reading (for example a literal match of the output label "First"/"Second"). See "To verify".
- Llama2 has the top Agreement (78.67) with near-random accuracy (36.00). The likely reason is that it gives nearly the same answer every time. High consistency says nothing about correctness.

**Fig. 1 (p. 6).** Diagram of the three method families. Content not recoverable from text.

**Fig. 2 (p. 15).** Nine score-distribution plots (KDE, scores rescaled to [0,1]) with mean and variance per task. The curves and the mean/variance values are not recoverable from text. Only the prose description on p. 16 is available.

**Fig. 3 (p. 18).** The two case-study examples. Images not recoverable; described in the text on p. 17.

## Key findings to cite (with page numbers)

- Two human raters scoring 450 LLM responses on a 1-5 rubric agree with Pearson R of 85.86, 79.70 and 73.74 on code translation, generation and summarization (p. 9, footnote 10).
- Best LLM judge vs humans: Pearson R = 81.32 (translation, BatchEval with GPT-4o), 68.51 (generation, DeepSeek-V2.5), 26.19 (summarization, G-Eval) (pp. 12-13).
- Best conventional metric vs humans: R = 34.23 (translation), 65.55 (generation), 47.01 (summarization) (p. 13).
- On code summarization, LLM judges "are completely defeated by conventional metrics, hardly reaching a score of 30 in any correlation coefficient or even demonstrating a negative correlation" (p. 13).
- Inference strategies (G-Eval, BatchEval) on GPT-4o add at most 2.21, 6.03 and 3.04 Pearson points over one greedy pass (p. 13).
- Judges fine-tuned for NLP evaluation (Auto-J, Prometheus 2) reach only R = 38.92 and 40.33 on code generation (p. 13).
- Large-LLM judges correlate with each other at rho up to 79.43 on summarization (Tables 4-5, p. 14) while correlating with humans at 26 or less (p. 12).
- Pairwise comparison: best Accuracy 65.33 on translation; the most accurate methods have swap Agreement below 25 (pp. 16-17).
- Recommendation: "Individual scoring should be preferred over pairwise comparison with current methods." (p. 18)

## Quotable sentences

The extraction removed many spaces between words. I restored the spaces; the wording is unchanged. Check against the PDF before quoting in print.

> "Current LLM-as-a-judge methods lack generalizability, as they demonstrate drastically different performance in different tasks and scenarios." (p. 11)

> "Finding 1: Current LLM-as-a-judge methods demonstrate low generalizability in aligning with human evaluation, outperforming conventional metrics in code translation, performing on par with them in code generation, while being outperformed in code summarization." (p. 13)

> "For code summarization, LLM-as-a-judge methods should not be used directly or alone due to their insufficient alignment with human judgments." (pp. 18-19)

> "Finding 5: Current LLM-as-a-judge methods exhibit disappointing Accuracy in pairwise comparisons and often yield inconsistent results when the order of two responses is reversed." (p. 16)

> "Our results indicate that these methods demonstrate task-dependent performance, ranging from near-human to unusable when scoring individual responses, and generally perform worse in pairwise comparisons." (p. 19)

## Methodology weaknesses and things glossed over

- **No threats-to-validity or limitations section at all** — the reader has to find every limit alone. For an empirical study at an SE venue this is a clear gap.
- **Only two raters, and nothing said about who they are** — no statement on whether they are authors, students or developers, how they were trained, whether they rated independently, or whether they were blind to which LLM wrote a response. With authors as raters the rubric and the judge prompt may share the authors' own reading of the task.
- **Agreement is reported only as correlation** — no weighted kappa, Krippendorff's alpha or ICC. Correlation ignores a constant offset: one rater could score one point lower on every item and still get R = 1. So "high level of agreement" (p. 9) is not fully shown. Also, R of 73.74 on summarization means the two humans share only about 54% of variance; the "ground truth" itself is noisy on the task where judges fail.
- **Judge-vs-human and human-vs-human numbers are not on the same footing** — judges are compared with the mean of two raters, raters are compared with each other. A mean of two raters is less noisy than one rater, so the fair human ceiling is not exactly 85.86 / 79.70 / 73.74. "Near-human" (p. 11) is an informal claim.
- **Humans saw the reference answer; the output-based judges did not** (pp. 9-10) — humans and judges did not score from the same information. Part of the gap, mainly on generation and summarization, may come from this and not from the judge's ability. No ablation gives the judge the reference.
- **Human scores may be anchored on the reference, which helps reference-based metrics** — on summarization the raters saw the docstring and overlap metrics also use the docstring. The win of ROUGE-L there may partly reflect this shared anchor.
- **Small sample, no confidence intervals** — n = 150 per task, and the 150 are 50 instructions x 3 responses, so they are not independent. My own rough calculation (Fisher z, assuming independence): R = 0.81 has a 95% interval of about 0.75 to 0.86; R = 0.23 has about 0.07 to 0.38. Many differences in Table 3 (for example 68.51 vs 65.55) are inside this noise. No test of differences between methods, no correction for the many p-values.
- **Single run** — no repeated runs of the vanilla judges and no variance reported. API models at temperature 0 are not fully deterministic. G-Eval at temperature 1.0 is averaged over 20 samples but its run-to-run spread is not given.
- **Failed parses are scored -1** (p. 11) — a judge that often breaks the output format gets a lower correlation for a formatting reason. The number of invalid outputs per method is not reported. This may explain part of the poor results of small and fine-tuned models.
- **Fine-tuned judges were not treated equally** — aspects were dropped for Auto-J and Llama2 (p. 11), and each SFT model used its own template. So the SFT group is not a clean comparison with the GPT-4o prompts.
- **The "5.18% to 16.03% increase" claim for fine-tuned judges is selective** (p. 13) — these are percentage points, not percent. On summarization, Prometheus is worse than its base Mixtral (R -17.14 vs -8.98, Table 3). The range quoted leaves that out.
- **GPT-4o is used both to prepare the generation task and to judge it** — it wrote the dependency descriptions (p. 8) and is the judge in three methods. Possible small advantage, not discussed. It did not help: GPT-4o is weak on generation.
- **Dataset repairs changed the tasks** — generation was made easier (at most 5 dependencies), summarization references were filtered to at least 15 tokens and hand-checked. Results describe these cleaned subsets, not the original benchmarks.
- **Pairwise human labels are derived, not collected** — humans never compared two responses. Mean scores move in steps of 0.5, so "difference smaller than 0.5" means exactly equal means. The threshold was tuned to give one third ties. Low judge accuracy may partly reflect noisy labels near the tie boundary.
- **G-Eval pairwise tie threshold (0.7) was tuned on the same data** to produce one third ties (footnote 14, p. 11) — a small leak of the label distribution into the method.
- **Agreement metric is loosely defined** — see Table 6 notes. Values far below random are surprising and get no explanation beyond "poor consistency".
- **Summarization failure is explained but not tested** — the verbosity-bias reason rests on one case in Fig. 3. No prompt variant ("penalise step-by-step explanations") was tried, although the authors say such prompts could help (p. 18).
- **The two per-aspect human scores are collected but never analysed** — no per-aspect agreement between judge and human. We cannot tell whether judges fail on "consistency" or on "readability".
- **Only 3 tasks, 4 languages, 2 closed judge models** — "SE" in the title is wider than what is covered. No retrieval, no bug reports, no logs, no review comments. Results are tied to GPT-4o-2024-08-06 and DeepSeek-V2.5 and may not hold for newer models.
- **No cost numbers** — the paper says G-Eval and BatchEval cost more tokens (p. 13) but gives no token counts or prices.

## Open questions the paper leaves

- Does a large-LLM judge agree with humans when the task is "is this retrieved artifact relevant or useful", not "is this generated output good"? — Not covered. Our human study can answer this for retrieved incidents.
- Would the summarization result change if the judge saw the reference, or if the rubric told it to penalise long explanations? — Not tested. We can run this ablation cheaply on our own items (judge with and without the gold root cause).
- How stable are judge scores across repeated runs and across model versions? — Not reported. We can report run-to-run spread (R3.1, R3.12).
- Is the low pairwise swap Agreement real position bias or a metric definition issue? — Needs the repository. Either way, if we use pairwise judgments we must run both orders.
- Do judges fail in the same way on all text-judgment tasks, or only when the task definition is implicit (docstring style)? — Our relevance task has an explicit definition, so we can test whether a clear rubric avoids the failure.
- How much do 3 raters improve on 2? — Not studied. We plan 2-3 raters and can report agreement per pair.

## How we can use it

- **Related-work sentence (draft):** "LLM judges do not agree with human raters equally well on all SE tasks: Wang et al. (2025) report Pearson correlations with human scores of 0.81 for code translation but at most 0.26 for code summarization, where simple overlap metrics did better. We therefore validate our judge against human raters on our own task before relying on it."
- **Method to borrow:**
  - Rubric with a written meaning for each score from 1 to 5, a small number of aspects (they use 2), then an overall score (p. 9).
  - Give the judge the same aspects and rubric as the humans (footnotes 12-13, p. 10).
  - Report rater-rater agreement next to judge-rater agreement, per task, with rho, R and tau (p. 9, Table 3).
  - Keep an overlap-style baseline in the same table, so the reader sees whether the judge adds anything over a cheap metric.
  - Use one greedy pass with a strong model as the default judge; the extra strategies add at most 2 to 6 points (p. 13).
  - Prefer individual scoring over pairwise comparison (p. 18). If pairwise is used, run both orders.
- **What to do better than they did (for our 2-3 rater study):**
  - Report a chance-corrected statistic for ordinal labels (weighted kappa or Krippendorff's alpha), not correlation alone.
  - Give judge and humans the same information.
  - Say who the raters are, that they were blind to the system, and how disagreements were handled.
  - Report confidence intervals (bootstrap over items) and the count of unparseable judge outputs.
  - Run the judge several times and report the spread.
  - Compare the judge against each single rater as well as the mean, so the human ceiling is on the same footing.
- **Compare with our results:** Their human-human R of 0.74 to 0.86 and best judge-human R of 0.26 to 0.81 give a range to place our own numbers in. If our judge-human agreement on incident relevance is far below our rater-rater agreement, we are in their "summarization" situation and must not use the judge alone.
- **Weakness or reviewer comment of ours it helps fix:**
  - R3.9 (LLM-judge method): main support for "the judge must be validated per task"; gives the protocol and a published precedent with only 2 raters at ISSTA.
  - R1.10 (usefulness of retrieved incidents and human judgments): supports collecting human scores at all; shows a 2-rater, 450-item design was accepted. It does not show that judges work for usefulness judgments.
  - R1.2: the task brief lists this id but the reader brief does not define it, so I cannot map it. If it is about human evaluation of retrieved results, the R1.10 points apply.
  - R3.1 / R3.12 (multiple runs): this paper is a negative example; it reports single runs. We should not copy that.

**Direct answers to the "need to know" list**

- SE tasks and datasets: code translation (CodeTransOcean MultilingualTrans), code generation (ComplexCodeEval), code summarization (CodeXGLUE code-text) (p. 7).
- Human scores: 2 raters, 450 responses (150 per task), integer 1-5 with rubric, two aspects then an overall score, final = mean of the two overall scores (p. 9). Agreement given only as correlation: R = 85.86 / 79.70 / 73.74 (p. 9).
- Judge methods compared: BERTScore, MoverScore (embedding); GPTScore, FFLM (probability); Vanilla with DeepSeek-Coder-V2-Lite, DeepSeek-V2.5, GPT-4o; G-Eval; BatchEval; fine-tuned Auto-J and Prometheus 2 with bases Llama2-13B and Mixtral-8x7B; plus 5 conventional metrics (pp. 9-11).
- Agreement with humans per task: see Table 3 above.
- Where judges fail: code summarization (all judges, R at most 26.19); pairwise comparison on all tasks; small and NLP-fine-tuned judges on all tasks; GPT-4o on code generation is below overlap metrics.
- Relevance or usefulness of retrieved artifacts: **none of the three tasks is this.** All three judge the quality of generated code or text. CodeSearchNet is mentioned as a code-search dataset (p. 7) but is used here only for summarization. The closest task to ours is summarization (judging a text against a source), and that is the one where judges fail.
- Recommendations and limits: see sections 6.2 and "Methodology weaknesses" above.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper has no logs, traces, metrics or performance data.

One indirect link: when an LLM agent writes a diagnosis or root-cause summary from traces and logs, scoring that text with an LLM judge is the same kind of task as their summarization case, where judges preferred long step-by-step answers (verbosity bias, p. 17). An agent that writes long RCA reports could get inflated judge scores. Any LLM-judged score for agent-written analysis text needs a human check and a length control.

## To verify

- Table 3 cells marked (*) were glued together in the text extraction and split by me on the two-decimal pattern. Check them in the PDF: DSC2-Lite generation, Llama2 translation, Auto-J translation, Mixtral generation; also the negative summarization cells for GPTScore, FFLM, Llama2, Auto-J and Mixtral, which had no spaces between values.
- Which Table 3 coefficients have p > 0.05 (red in the PDF). The colour is lost in the text.
- Bold and underline marks in Tables 3, 4 and 6 are lost; "best per column" was read from the values.
- Fig. 1, Fig. 2 and Fig. 3 could not be read. The means and variances printed in Fig. 2 are unknown.
- Exact definition of "Agreement" in Table 6 (same winner after the swap, or same literal label). Check the repository code at https://github.com/BackOnTruck/llm-judge-empirical.
- Who the two human raters were. Not stated in the paper; the repository may say.
- The full rubrics for all six aspects are only in the repository, not in the paper.
- Version: the text has the ACM ISSTA footer and article number. Confirm whether the stored PDF is the ACM version of record or the arXiv copy with the same layout, and whether the arXiv id is 2502.06193 (not printed in the text).
- BibTeX `pages` left empty on purpose: PACMSE uses an article number (ISSTA086) and 23 pages, not a page range. Check the ACM Digital Library entry for the issue label and any page range before final citation.
- Quoted sentences had their spaces restored by me because the extraction removed them. Check exact wording and punctuation in the PDF.
- R1.2 is named in the task but is not defined in the reader brief; mapping to that id is not confirmed.
- The 95% intervals given under "Small sample" are my own rough calculation, not from the paper.
