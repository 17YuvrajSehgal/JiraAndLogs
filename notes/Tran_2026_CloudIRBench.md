# CloudIR-Bench: benchmark for RCA and mitigation from public cloud incident reports

## Citation

- **APA:** Tran, H., Ha, H., Dang, T. T., Chan, J., & Zhang, H. (2026). CloudIR-Bench: A Benchmark for Root Cause Analysis and Mitigation of Cloud Incidents. {venue, arXiv id and DOI: see "To verify"}
- **In-text:** (Tran et al., 2026)
- **PDF:** `referenced-research-papers/Tran_2026_CloudIRBench.pdf`
- **Version:** Preprint (per search metadata). The paper text itself prints no venue, no year, no arXiv id and no DOI. Page numbers below are the 12 pages of the extracted text (IEEE two-column layout). They may differ from a later published version.
- **Cite key:** tran2026cloudirbench

```bibtex
@misc{tran2026cloudirbench,
  author  = {Tran, Hoang and Ha, Huong and Dang, Tran Tri and Chan, Jeffrey and Zhang, Hongyu},
  title   = {CloudIR-Bench: A Benchmark for Root Cause Analysis and Mitigation of Cloud Incidents},
  journal = {},
  year    = {2026},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {},
  note    = {TO VERIFY: search metadata says arXiv 2610.29185 and "APSEC 2026" in the arXiv comment. Neither is printed in the paper text.}
}
```

Notes on the citation block:
- Author names and order are taken from the title page (p. 1): "1st Hoang Tran", "2nd Huong Ha", "3rd Tran Tri Dang", "4th Jeffrey Chan", "5th Hongyu Zhang". Four authors are at RMIT University, the fifth at Chongqing University (p. 1).
- Which part of "Tran Tri Dang" is the family name is not certain. His email is `tri.dangtran@rmit.edu.vn` (p. 1). I wrote "Dang, T. T." See "To verify".
- Year 2026 comes from the search metadata. The paper cites a 2026 paper (ref [9], p. 11), which is consistent, but the paper prints no date.

## Why it matters for our paper (2–4 lines)

This is the closest public prior work to our candidate idea. It builds a public set of 950 real incident reports and runs one "with retrieved past incidents vs without" experiment (RQ3, in-context learning). The retrieval part is small: two models, text-overlap scores only, no significance test, no telemetry, and the full comparison is only shown for three of five datasets in the main paper. So it tells us the question "when does incident memory help and when does it hurt" is still open, and it gives us a public dataset and a set of mistakes to avoid. Use in: related work, motivation in the intro, and the evaluation design (metric choice).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Benchmark (dataset + evaluation framework) with an empirical LLM study |
| Data source | Public post-incident reviews scraped from the status pages of Microsoft Azure, Google Cloud, Google Workspace, GitHub and Atlassian (p. 3-4; URLs in refs [30]-[35], p. 12) |
| Scope (country, system, domain) | Five large commercial cloud systems. Text-only incident reports. No logs, metrics or traces |
| Period | Not stated in the paper. The one example report is from 27 April 2022 (p. 5, Fig. 2) |
| Sample size (N, unit) | 950 incident reports, with 911 root-cause labels and 832 mitigation labels (p. 5). Per system: Atlassian 429, Google Cloud 176, GitHub 144, Azure 120, Google Workspace 81 (p. 5) |
| Main method | Zero-shot prompting of 8 LLMs with title + LLM-summarized summary as input. One extra in-context-learning (ICL) run with GPT-4.1 and GPT-5.2 that retrieves the 5 most similar past incidents (p. 6, p. 8) |
| Evaluation (metric, baseline) | BLEU-4, ROUGE-L, METEOR, BERTScore, each as Top1 and Top5 over 10 generated predictions (p. 6-7). No LLM judge (p. 6). Manual labeling of 750 predictions for correctness (p. 9-10) |
| Main finding (one line, with number) | Human-judged correctness is low: 26.4% for root cause and 25.87% for mitigation (p. 10). Retrieval gives small and mixed changes: BERTScore moves by about 0 to +3.4 points, and BLEU-4 drops to 0 on Google Cloud (p. 8-9, Table IV vs Tables II-III) |

## Section-by-section notes

### Abstract (p. 1)

- Problem: LLMs can predict root causes and mitigation steps from the text of incident reports, but all earlier work used private data.
- Claim: CloudIR-Bench is "the first publicly available benchmark providing a dataset and evaluation framework for incident report-based RCA and mitigation prediction" (p. 1).
- Content: reports from five cloud systems, an open-source framework with eight LLMs, zero-shot and in-context learning experiments, and a qualitative failure analysis.
- Repository: https://github.com/hoangtnm/CloudIR-Bench (p. 1). The appendix is not in the PDF. It lives in this repository (ref [39], p. 12).

### I. Introduction (p. 1-2)

- Motivation: incidents are costly. They cite one hour of Amazon downtime costing "up to $100 million" (p. 1, from a 2018 Business Insider article, ref [5]).
- They separate two research lines. Telemetry-based RCA uses logs, metrics and traces. Incident report-based RCA uses the free text engineers write. They say reports carry context that is "often invisible in raw telemetry data" (p. 1).
- Prior work they build on: Ahmed et al. ICSE 2023 [1] (fine-tuned LLMs on private Microsoft incidents), Zhang et al. FSE Companion 2024 [2] (in-context learning with GPT-4 over historical incidents), Ticket-BERT [12] (ticket classification) (p. 1).
- Two stated challenges (p. 1-2): no public datasets, and datasets are hard to build because report formats differ and labels need manual expert work.
- Three contributions (p. 2): the dataset, the evaluation framework, and an evaluation of recent LLMs.
- They also say the dataset supports "related tasks such as information retrieval" (p. 2). They do not run a retrieval evaluation themselves.

### II. Background (p. 2-3)

- A. Incident lifecycle in four stages: detection, triaging, diagnosis, mitigation (p. 2).
- B. They repeat that report-based RCA is "a fundamentally different input modality and research problem from telemetry-based RCA" (p. 2). The task: given the unstructured text, generate the root cause and the mitigation as free text.
- They mention retrieval-style prior work: BugFixer [23] and DeepRmd [18] recommend engineers or troubleshooting guides from historical reports (p. 3).
- C. LLM work: Ahmed et al. [1] first, then prompting work with in-context learning and chain-of-thought [2], [3], [4], [11] (p. 3). They say the size of the gap between closed and open-weight models on this task "remains unknown" (p. 3).
- D. Datasets: telemetry benchmarks LEMMA-RCA [27], OpenRCA [28], RCAEval [29] exist, but the authors say they "cannot be adapted for incident report analysis as they lack the unstructured textual context, human reasoning, and cross-service insights" (p. 3).
- What this means for us: the authors draw a hard line between text-only and telemetry-based RCA and stay on the text side. A study that joins retrieved incident text with telemetry queries sits in the space they explicitly leave out.

### III. The CloudIR-Bench dataset (p. 3-5)

**A. Objectives (p. 3).** Three criteria for choosing systems: real-world relevance, diversity of services and failure types, and reproducibility through automation. They say they open-source the dataset construction code (p. 3).

**B. Selecting systems (p. 3-4).**
- Nine candidates: Azure, Google Cloud, Google Workspace, Atlassian, AWS, GitHub, CircleCI, Notion, Alibaba Cloud (p. 3).
- CircleCI, Notion and Alibaba Cloud were dropped because most reports lacked root cause and mitigation detail (p. 4).
- AWS was dropped because it had "only 17" reports (p. 4).
- Five kept: Azure, Google Cloud, Google Workspace, Atlassian, GitHub (p. 4).
- Important design choice about the input: the sources are post-incident reviews, written after resolution. The authors say they keep, in the summary, "only the details presented during the initial incident reporting" (p. 3). This is their attempt to simulate what was known at report time.

**C. Data collection (p. 4).**
- No official APIs, so they scraped the public web pages with Selenium and Beautiful Soup. One script per source. About 1,500 lines of code. Output is one standard JSON format (p. 4).
- Nothing is said about licenses, terms of service of the status pages, or the license under which the dataset is released.

**D. Screening and quality (p. 4-5).**
- De-duplication (p. 4): one fault can be reported several times across services. They use per-system rules. Example: if reports share an incident ID, keep the earliest. Details are in appendix A1 (not in the PDF).
- Screening (p. 4): a keyword filter with fixed patterns removes reports unlikely to have a root cause or mitigation. Then manual review. Patterns are in appendix A2 (not in the PDF). The number of raw reports before filtering is not given in the main text.
- Label annotation (p. 4-5): fields are Title, Summary, Impact, Root Cause, Mitigation, Updates, Severity, Status, Timestamp. Severity, status and timestamp are extracted automatically. The rest is manual. Text is kept in its original wording, not paraphrased (p. 5).
- Leakage handling (p. 5): because the source is a post-incident review, the summary can contain sentences that reveal the root cause or mitigation. They call this "information leakage" and say they "identify and remove such information" (p. 5). This is a manual step done by the annotators.
- Two authors with software engineering background label each report independently, then resolve disagreements by discussion (p. 5).
- Agreement (p. 5): Cohen's kappa for Summary, Root Cause and Mitigation is 0.89-0.91 on Azure, Google Cloud and Google Workspace, and 0.63-0.64 on GitHub and Atlassian. Time fields and Updates: 0.71-1.00.
- What the kappa numbers mean: on GitHub and Atlassian the two annotators agreed clearly less often on what the root cause and mitigation text is. Those two sources are 573 of 950 reports (60%, my arithmetic from p. 5 counts). So the ground truth is weakest on the largest part of the data. The authors still call it "strong agreement" (p. 5). How kappa is computed on free-text span extraction is not explained in the main text (appendix A3).

**E. Statistics (p. 5-6, Table I).** 950 reports, 911 root causes, 832 mitigations (p. 5). Failure categories named: configuration errors, service dependencies, cascading failures, resource exhaustion, software bugs, infrastructure issues (p. 5). No counts per category are given. They claim the dataset is "comparable to or more representative than industry-private alternatives" (p. 5). No evidence is given for this claim.

### IV. Evaluation framework (p. 5-10)

**Research questions (p. 5).** RQ1 root cause quality. RQ2 mitigation quality. RQ3 does in-context learning help. RQ4 where and why do LLMs fail.

**A. Baselines and input pipeline (p. 5-6).**
- Eight models: GPT-5.2, GPT-4.1, DeepSeek-R1-Distill-Qwen-32B, DeepSeek-R1-Distill-Llama-8B, Qwen3-32B, Qwen3-30B-A3B, Llama-3.1-8B-Instruct, Ministral-8B-Instruct-2410 (p. 6).
- Input: the paper first says "the title, summary, and impact" are the input (p. 6). A few lines later it says "Both the incident title and the summarized summary are then used as inputs" (p. 6). So it is not fully clear whether Impact is fed directly or only through the summary.
- Each report is first compressed by an LLM summarizer, GPT-4.1 (p. 6). They argue this adds no leakage because leaked sentences were removed before summarization (p. 6).
- Output: free-text root cause and free-text mitigation.

**B. Metrics (p. 6-7).**
- Lexical: BLEU-4, ROUGE-L, METEOR. Semantic: BERTScore (p. 6-7).
- No LLM-as-a-judge. Three reasons given (p. 6): judges score their own model family higher, RCA needs domain knowledge, and judges are not stable across runs.
- They admit the metrics "do not always capture causal correctness. A prediction can achieve a high similarity score while misidentifying the underlying root cause" (p. 7).
- Top1 and Top5 (p. 7): ten predictions per incident. Top1 is the score of the model's most confident prediction. Top5 is the best score among the five highest-ranked predictions, so it is an upper bound that assumes someone can pick the best one. How "confidence" is obtained from each model is not explained.

**C.1 RQ1, root cause, zero-shot (p. 7-8, Table II).**
- GPT-4.1 is the most consistent. Qwen3-32B is the best open-weight model. Ministral-8B is the worst (p. 7).
- GitHub is the hardest: BLEU-4@Top1 is below 1.3 for all models (p. 7).
- The authors' own reading: "absolute scores remain modest across all datasets" (p. 7).

**C.2 RQ2, mitigation, zero-shot (p. 7, p. 9 Table III).**
- GPT-4.1 has the best METEOR@Top1 on all five datasets. Qwen3-30B-A3B beats GPT-4.1 on BERTScore on all five (p. 7).
- Mitigation BLEU-4 is near zero. The authors explain that mitigation "requires system-specific reasoning about mitigation actions that are not available from incident symptoms" and that models write "generic actions" (p. 7).

**C.3 RQ3, in-context learning = the retrieval experiment (p. 7-9, Table IV).**
- Models: GPT-4.1 and GPT-5.2 only (p. 7).
- Split: 70% of each dataset is the pool of examples, 30% is the evaluation set (p. 8). The paper does not say whether the split is random or by time.
- Retrieval: "we retrieved the five most relevant incidents from the ICL pool using semantic similarity (with OpenAI's GPT-OSS)" (p. 8). Nothing else is said: not which text is embedded (title, summary, or both), not which fields of the retrieved incident go into the prompt, and not how a generative model like GPT-OSS produces a similarity score.
- Main-paper results: Table IV, GPT-4.1, Top1 only, three datasets (Azure, Google Cloud, GitHub). Top5 and all GPT-5.2 results are in appendix Tables VIII and IX (p. 9), which are not in the PDF.
- Authors' reading for RCA (p. 8): "consistent but modest improvements in semantic similarity", lexical effect "inconsistent". Azure gains the most. On Google Cloud and GitHub, BERTScore improves "marginally" but "BLEU-4@Top1 collapses to 0 in both cases" (p. 8).
- Authors' reading for mitigation (p. 8-9): gains are more consistent. GitHub improves most. They suggest mitigation text is more "structured, action-oriented" so examples help more (p. 9).
- Their one-line conclusion: ICL "reliably strengthens semantic alignment with the ground truth across all datasets, but its benefit is dataset-dependent" (p. 8).
- The text also talks about Google Workspace and Atlassian under ICL (p. 8), but Table IV has no rows for them. Those numbers must be in the appendix.

**C.4 RQ4, qualitative analysis (p. 9-10, Tables V and VI, Fig. 4).**
- Sample: 25 incidents per system, 5 systems, 3 models (GPT-4.1, Qwen3-32B, DeepSeek-R1-Distill-Qwen-32B), for both tasks. The text says "700 predictions (375 root causes and 375 mitigations)" (p. 9). 375 + 375 is 750, so "700" is a typo.
- These are zero-shot predictions as far as the text says. The paper does not report a manual correctness check for the ICL (retrieval) predictions.
- Labels (p. 10). Correct: Precise, Imprecise, or Hallucination (right idea but with factual errors). Incorrect: Hallucination, Reasoning Error, Insufficient Evidence, Other.
- Result: RCA correctness 26.4%, mitigation correctness 25.87% (p. 10).
- Fig. 4 (p. 10) shows a wrong prediction that still scores well. The model says the file upload broke "likely due to an issue with the backend service, API, or database". The real cause was a config change in the Global Service Load Balancer.
- Their explanation (p. 10): root causes follow an "A due to B" pattern. A is the visible consequence, B is the real cause. "Models tend to reproduce A, which is usually mentioned in the incident summary, while failing to identify B." Overlap metrics reward A.

### V. Threats to validity (p. 11)

- Annotators are not the system owners, so labels may be subjective. Mitigated by two annotators and discussion.
- Public reports are incomplete. Ground truth reflects "what engineers choose to document under operational and disclosure constraints" (p. 11).
- Metrics measure overlap, not correctness. LLM-as-a-judge is left for future work.
- Data contamination: reports are public web pages, so models may have seen them. They argue low scores make memorization unlikely but "cannot entirely rule out potential data contamination" (p. 11).
- Fixed set of LLMs.
- 10 predictions per incident is presented as support for internal validity (p. 11).

### VI. Conclusions (p. 11)

- Summary of the contributions.
- Future work: "fine-tuning, retrieval-augmented generation (RAG), agent-based reasoning, and LLM-as-a-judge" (p. 11). So the authors themselves list RAG and agents as not yet done.

### References (p. 11-12)

- 49 references. Useful ones for us: [1] Ahmed et al. ICSE 2023, [2] Zhang et al. FSE Companion 2024 (ICL with GPT-4), [3] Chen et al. EuroSys 2024, [4] Goel et al. FSE Companion 2024, [11] Roy et al. FSE Companion 2024 (LLM agents for RCA, source of the error taxonomy), [28] OpenRCA, [29] RCAEval, [42] RCAgent.

### Appendices

- Not part of the PDF. Sections A1 (de-duplication), A2 (keyword patterns), A3 (annotation and agreement), and Tables VIII and IX (ICL Top5 and GPT-5.2) are on GitHub (p. 4, p. 5, p. 9, ref [39] p. 12). Not read.

## Tables and figures explained

**Fig. 1 (p. 4): dataset construction workflow.** Caption only. The figure content is lost in text extraction. From the text: select systems, scrape, de-duplicate, screen, annotate, verify.

**Fig. 2 (p. 5): sample Google Workspace report (Gmail, 27 April 2022).** Fields: Title, Summary, Impact, Reference root cause, Reference mitigation, Long-term mitigation, Updates, Status, Timestamp. What it shows for us: the Impact field contains "Some customers experienced delays in receiving email. A subset of inbound emails in this period were rejected by our APIs with a request for client systems to retry them." The Reference root cause contains almost the same two sentences (p. 5). So part of the ground-truth "root cause" text is symptom text that also appears in the input side of the report. A model that copies the symptoms earns overlap score without naming the cause.

**Table I (p. 6): field counts per system.**
- Titles: Azure 120, Google Cloud 176, Google Workspace 81, GitHub 144, Atlassian 429. Total 950.
- Root cause present: 119, 175, 81, 142, 394. Total 911.
- Mitigation present: 119, 148, 76, 134, 355. Total 832.
- Impact field: 0 for Azure, 175 Google Cloud, 81 Google Workspace, 0 for GitHub, 155 Atlassian. So two systems have no Impact text at all, and Atlassian has it for about one third.
- Long-term mitigation: 100, 86, 69, 125, 175.
- Updates (timeline): 20, 176, 81, 144, 424.
- Meaning: the inputs are not uniform across systems. Azure and GitHub models get only title and summary. Atlassian is 45% of all reports (429 of 950), so any pooled number is dominated by Atlassian.

**Fig. 3 (p. 6): evaluation workflow.** Caption only. Figure content lost. From the text: label generation, model inference, evaluation.

**Table II (p. 8): RCA, zero-shot, 8 models x 5 datasets, 4 metrics x Top1/Top5.** All values are on a 0-100 scale.
- GPT-4.1 Top1 values I could read cleanly: Azure BLEU-4 2.25, ROUGE-L 14.86, METEOR 19.19, BERTScore 81.66. Google Cloud 1.93, 14.41, 19.74, 81.02. GitHub 0.76, 11.46, 17.59, 79.81 (p. 8).
- What the numbers mean:
  - BLEU-4 of 1-3 out of 100 means almost no shared four-word sequences with the reference. In practice the wording is completely different.
  - ROUGE-L of 10-16 means only a small share of words appear in the same order.
  - BERTScore sits in a very narrow band: 77.45 (Ministral, Azure) to 82.02 (GPT-4.1, Google Workspace) at Top1 (p. 8). The best and worst model differ by about 4 points. BERTScore values for any two English texts on the same topic are usually high, so a band this narrow says the metric barely separates good from bad answers here. The paper's own Fig. 4 confirms a wrong answer still scores high.
  - Model ranking changes by metric. Example on Azure Top1: GPT-4.1 wins BLEU-4 (2.25) and BERTScore (81.66), Qwen3-32B wins ROUGE-L (15), DeepSeek-R1-Distill-Llama-8B wins METEOR (19.75) (p. 8). No single ranking can be trusted.
  - GPT-5.2 is below GPT-4.1 on every Azure metric (for example BERTScore 80.78 vs 81.66) (p. 8). The paper does not comment on the newer model being worse.
- Oddity: in most rows BLEU-4 Top5 is lower than BLEU-4 Top1 (for example GPT-5.2 Azure 1.57 Top1, 0.55 Top5, p. 8). By the paper's definition (p. 7) Top5 is the best of five, so it should be at least Top1. Either the extraction swapped columns or BLEU is computed in a different way. See "To verify".
- No confidence intervals, no standard deviations, no significance tests.

**Table III (p. 9): mitigation, zero-shot, same layout.**
- GPT-4.1 Top1: Azure 0.67, 10.94, 17.22, 78.38. Google Cloud 0.49, 10.24, 18.57, 77.59. GitHub 0.77, 8.82, 18.09, 76.88 (p. 9).
- Many BLEU-4 cells are exactly 0 (for example GPT-5.2 on Azure and Google Cloud) (p. 9).
- Meaning: mitigation is harder than RCA on every metric. BERTScore is about 2-3 points lower than for RCA with the same model. The 8B models fall to 71-75 BERTScore (for example Llama-3.1-8B GitHub 71.3) (p. 9), so the model-size gap is larger for mitigation than for RCA.

**Table IV (p. 9): ICL (retrieval), GPT-4.1, Top1.** The table gives only the ICL numbers. The zero-shot numbers to compare with are in Tables II and III. The differences below are my arithmetic.

| Task | Dataset | BLEU-4 zero / ICL | ROUGE-L zero / ICL | METEOR zero / ICL | BERTScore zero / ICL |
| --- | --- | --- | --- | --- | --- |
| RCA | Azure | 2.25 / 2.4 (+0.15) | 14.86 / 15.59 (+0.73) | 19.19 / 20.93 (+1.74) | 81.66 / 82.42 (+0.76) |
| RCA | Google Cloud | 1.93 / 0 (-1.93) | 14.41 / 12.33 (-2.08) | 19.74 / 17.42 (-2.32) | 81.02 / 81.08 (+0.06) |
| RCA | GitHub | 0.76 / 0 (-0.76) | 11.46 / 12.11 (+0.65) | 17.59 / 15.69 (-1.90) | 79.81 / 80.86 (+1.05) |
| Mitigation | Azure | 0.67 / 0.98 (+0.31) | 10.94 / 14.07 (+3.13) | 17.22 / 17.34 (+0.12) | 78.38 / 80.78 (+2.40) |
| Mitigation | Google Cloud | 0.49 / 0 (-0.49) | 10.24 / 12.14 (+1.90) | 18.57 / 20.49 (+1.92) | 77.59 / 79.61 (+2.02) |
| Mitigation | GitHub | 0.77 / 1.69 (+0.92) | 8.82 / 14.18 (+5.36) | 18.09 / 20.88 (+2.79) | 76.88 / 80.25 (+3.37) |

(Zero-shot from p. 8 and p. 9, ICL from p. 9.)

What this means:
- RCA: retrieval helps on Azure on all four metrics, but by under 2 points. On Google Cloud, three of four metrics go down and BERTScore is flat (+0.06). On GitHub, two go up and two go down. So for root cause, retrieved incidents sometimes help and sometimes hurt, and the paper has no explanation of why.
- Mitigation: retrieval helps on almost every cell. The largest gain is GitHub ROUGE-L, +5.36 points. This fits a simple story: mitigation text is formulaic ("rolled back the change"), so past examples teach the model the house style.
- Style vs substance: gains in ROUGE-L and BERTScore can come from copying the writing style of that provider's reports, not from finding the right cause. The paper has no human correctness check on the ICL outputs, so we cannot tell.
- Not the same population: the ICL numbers are on the 30% evaluation split (p. 8). The paper does not say that the zero-shot numbers in Tables II-III were recomputed on that same 30%. If Tables II-III are on the full data, the differences above mix a retrieval effect with a sample effect.
- Sample sizes are small. 30% of each dataset is roughly 36 Azure, 53 Google Cloud, 24 Google Workspace, 43 GitHub and 129 Atlassian reports (my arithmetic from the p. 5 counts; the paper gives no exact test-set sizes). Differences of 1-2 points on 36-53 items with no variance reported cannot be called real effects.

**Table V (p. 10): manual labels for RCA, 125 predictions per model.**

| Model | Correct (Precise / Imprecise / Halluc.) | Incorrect (Halluc. / Reasoning / Insuff. Ev. / Other) |
| --- | --- | --- |
| DeepSeek-R1-Distill-Qwen-32B | 33 (1 / 32 / 0) | 92 (26 / 22 / 6 / 38) |
| Qwen3-32B | 32 (2 / 28 / 2) | 93 (22 / 31 / 3 / 37) |
| GPT-4.1 | 34 (4 / 30 / 0) | 91 (36 / 20 / 7 / 28) |

- 99 of 375 are correct, which is the 26.4% in the text (p. 10).
- Only 7 of 375 (1.9%, my arithmetic) are "Precise". Almost every correct answer is a vague version of the truth.
- The three models are almost equal in human-judged correctness (32, 33, 34 of 125), while the automatic metrics rank them differently. This is direct evidence that the automatic metrics do not track correctness.
- "Other (unknown error)" is the largest single error class: 103 of 276 incorrect (37%, my arithmetic). The text says errors are "dominated by hallucinations and faulty reasoning" (p. 10). Together those two are 157 of 276 (57%).
- Models almost never abstain: "Insufficient Evidence" is 16 of 375.

**Table VI (p. 10): manual labels for mitigation, 125 per model.**

| Model | Correct (Precise / Imprecise / Halluc.) | Incorrect (Halluc. / Reasoning / Insuff. Ev. / Other) |
| --- | --- | --- |
| DeepSeek-R1-Distill-Qwen-32B | 20 (1 / 19 / 0) | 105 (57 / 11 / 5 / 32) |
| Qwen3-32B | 28 (2 / 22 / 4) | 97 (69 / 9 / 1 / 18) |
| GPT-4.1 | 49 (5 / 41 / 3) | 76 (51 / 9 / 0 / 16) |

- 97 of 375 correct = 25.87% (p. 10).
- Here models do differ: GPT-4.1 is correct on 49 of 125 (39.2%), DeepSeek on 20 of 125 (16%) (my arithmetic).
- Hallucination is 177 of 278 incorrect predictions (64%, my arithmetic). Without system-specific knowledge the model invents plausible steps. This is the strongest argument in the paper for why retrieved past incidents should help mitigation.
- The text says GPT-4.1 "reduces hallucinations at the cost of more reasoning errors" (p. 10). The table shows GPT-4.1 with 9 reasoning errors, the same as Qwen3-32B (9) and fewer than DeepSeek (11). The text and table do not match.

**Fig. 4 (p. 10): a failed prediction with high scores.** Explained above under C.4. No actual score values are given for this example.

## Key findings to cite (with page numbers)

- The dataset has 950 public incident reports from five cloud systems, with 911 root causes and 832 mitigation strategies (p. 5).
- Inputs are text only (title, summary, impact). No logs, metrics or traces. The authors call telemetry-based RCA "a fundamentally different input modality and research problem" (p. 2).
- Human-judged correctness of zero-shot LLM output is 26.4% for root cause and 25.87% for mitigation, on 375 predictions each (p. 10).
- Only 7 of 375 root-cause predictions were labeled "Precise" (p. 10, Table V; sum is my arithmetic).
- Retrieval of 5 similar past incidents (ICL) gives "consistent but modest improvements in semantic similarity" for RCA, while "BLEU-4@Top1 collapses to 0" on Google Cloud and GitHub (p. 8).
- ICL helps mitigation more consistently than RCA (p. 8-9). Largest gain: GitHub mitigation ROUGE-L from 8.82 to 14.18 with GPT-4.1 (p. 9).
- Overlap metrics reward wrong answers: models repeat the consequence "A" that is in the input and miss the cause "B" (p. 10).
- Inter-annotator kappa for the label fields is 0.89-0.91 on Azure, Google Cloud and Google Workspace, but 0.63-0.64 on GitHub and Atlassian (p. 5).
- RAG, agent-based reasoning and LLM-as-a-judge are listed as future work (p. 11).

## Quotable sentences

> "existing work relies on private data, which limits transparency, reproducibility, and generalization" (p. 1)

> "This represents a fundamentally different input modality and research problem from telemetry-based RCA." (p. 2)

> "A prediction can achieve a high similarity score while misidentifying the underlying root cause and actual mitigation steps." (p. 7)

> "For each validation incident, we retrieved the five most relevant incidents from the ICL pool using semantic similarity (with OpenAI's GPT-OSS)." (p. 8)

> "these results indicate that ICL reliably strengthens semantic alignment with the ground truth across all datasets, but its benefit is dataset-dependent." (p. 8)

> "Models tend to reproduce A, which is usually mentioned in the incident summary, while failing to identify B." (p. 10)

> "ground-truth root causes and mitigation actions reflect what engineers choose to document under operational and disclosure constraints and may not capture all causal factors." (p. 11)

> "For future work, we plan to explore strategies such as fine-tuning, retrieval-augmented generation (RAG), agent-based reasoning, and LLM-as-a-judge to advance LLM performance for our benchmark." (p. 11)

## Methodology weaknesses and things glossed over

- **The retrieval experiment is thin.** Two models, one k (5), one retriever, one split. Main paper shows only GPT-4.1 Top1 on three of five datasets (p. 9). Why it matters: the paper cannot say when retrieval helps. It only shows that the effect differs by dataset.
- **No significance tests or variance anywhere.** Differences of 0.06 to 2 points on evaluation sets of a few dozen reports are read as effects (p. 8-9). Why it matters: the "helps mitigation, mixed for RCA" story may be noise.
- **Zero-shot and ICL may be scored on different incident sets.** ICL uses the 30% split (p. 8). The paper does not say the zero-shot baseline was rescored on the same 30%. Why it matters: the with-vs-without comparison may not be a same-population comparison.
- **Retrieval is not evaluated on its own.** No Hit@k, no check that the 5 retrieved incidents share the cause. No control with 5 random examples, so we cannot separate "relevant memory helps" from "any examples teach the output style". No hard negatives.
- **Retrieval details are missing.** What text is embedded, what fields of the retrieved incident enter the prompt, and how "GPT-OSS" gives similarity (p. 8). Why it matters: not reproducible from the paper alone.
- **Split type not stated.** If the 70/30 split is random, the pool contains incidents that happened after the test incident. In real operations only the past is available. Related incidents (for example a repeat failure or the same event on Google Cloud and Google Workspace) could then leak the answer.
- **Partial circularity between input and ground truth.** The input is a post-incident review edited by hand to remove leaked sentences (p. 5). Removal is manual and its quality is not measured. The Fig. 2 example shows the reference root cause sharing whole sentences with the Impact field (p. 5). The authors themselves say models score by repeating the consequence that is in the summary (p. 10). Why it matters: overlap scores are inflated by symptom copying, in both zero-shot and ICL.
- **Input is not what an on-call engineer sees.** It is a cleaned post-mortem summary, further compressed by GPT-4.1 (p. 6), not a live alert or ticket with telemetry.
- **GPT-4.1 is both the summarizer of the input and one of the evaluated models** (p. 6). It may have an advantage on text it wrote.
- **Automatic metrics do not track correctness.** Human correctness is nearly equal for the three models on RCA (32-34 of 125, p. 10) while automatic metrics rank them. Yet RQ1-RQ3 conclusions rest only on those metrics.
- **No human check of ICL outputs.** The qualitative study appears to cover zero-shot only (p. 9). So there is no evidence that retrieval changes correctness, only that it changes text similarity.
- **Qualitative study details missing.** Who labeled, how many labelers, and agreement for the correct/incorrect labels are not reported (p. 9-10). The count "700" should be 750 (p. 9). The largest RCA error class is "Other (unknown)" (p. 10).
- **Text claims that do not match the tables.** (a) GPT-4.1 "more reasoning errors" in mitigation vs 9, 9, 11 in Table VI (p. 10). (b) DeepSeek-R1-Distill-Llama-8B is said to have the highest METEOR@Top1 on Google Cloud (p. 7), but Table II shows 19.6 for it and 19.74 for GPT-4.1 (p. 8).
- **Ground truth quality differs by source.** Kappa 0.63-0.64 on GitHub and Atlassian (p. 5), which are 60% of the data. Called "strong" anyway.
- **Ground truth is what the vendor chose to publish** (p. 11). Public post-mortems are written for customers and can be vague on purpose.
- **Top1 depends on "LLM's confidence scores"** (p. 7) with no description of how these are obtained from API models.
- **No license or terms-of-use discussion** for scraped status pages, and no dataset license stated in the paper.
- **Data contamination** is admitted but not tested (p. 11). All reports are public web pages that models may have seen in training.
- **No time period, no raw counts before filtering, no per-category counts** in the main text.
- **"First public benchmark" claim** (p. 1) is not checked against other public postmortem collections. I did not verify it either.
- **GPT-5.2 is worse than GPT-4.1** in the tables (p. 8-9) and this is never discussed.

## Open questions the paper leaves

- When does retrieved incident memory help RCA and when does it hurt? The paper sees both directions (Azure up, Google Cloud down, p. 8-9) and gives no cause. Our work could answer this by linking the effect to measurable properties: similarity of the retrieved incident, whether it shares the true cause, recurrence, and report quality.
- Does retrieval change correctness, or only wording? No human or structured correctness check on ICL outputs. Our work could answer this with fault ground truth that is a label (service, fault type), not free text.
- What happens with wrong but similar-looking retrieved incidents (hard negatives)? Not tested. We can test it directly.
- Does relevant retrieval beat random examples? No control. We can add it.
- Does retrieval still help under a time-ordered split, where only past incidents are in memory? Not stated here. We can enforce it.
- Does incident memory help when the model can also query telemetry? The paper is text-only and treats telemetry RCA as a separate problem (p. 2-3). This is the main gap our candidate idea fills.
- How good is the retriever itself on this data? Not measured.
- How much of the score is symptom copying? The authors describe the "A due to B" problem (p. 10) but do not measure it. A simple baseline that returns the input summary as the "root cause" would show the floor.
- Would an LLM judge or a structured label agree with the 26% human correctness? Left as future work (p. 11).
- Why does mitigation gain more than RCA from retrieval? The authors guess it is the action-oriented style (p. 9). Not tested.

## How we can use it

- **Related-work sentence (draft):** "CloudIR-Bench collects 950 public post-incident reports from five cloud providers and finds that adding the five most similar past incidents to the prompt changes text-similarity scores only slightly and in both directions across providers (Tran et al., 2026). The study uses report text only, scores answers by text overlap, and does not test when retrieved incidents help or mislead."
- **Method to borrow:**
  - The manual error taxonomy (Precise, Imprecise, Hallucination, Reasoning Error, Insufficient Evidence, Other; p. 10), which they adapt from Roy et al. [11].
  - The explicit leakage-removal step for query text (p. 5). We should do the same and also measure it.
  - Reporting human correctness next to automatic metrics, to show the gap.
  - The dataset itself as a second, real, public corpus of incident text for retrieval experiments (license must be checked first).
- **Compare with our results:**
  - Their zero-shot human correctness (26.4% RCA, 25.87% mitigation, p. 10) is a public reference point for "LLM without memory".
  - Their ICL deltas (table above) are the only public with-vs-without-retrieval numbers on real incident text. We should report ours on the same incidents for both arms, with confidence intervals, and say that theirs lacks both.
  - Not directly comparable: they have no telemetry and no retrieval metric, we have both.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): shows the closest public work treats retrieval as a side experiment with mixed, untested results and lists RAG and agents as future work (p. 11). This supports "when does memory help or hurt" as an open question.
  - R1.1 and R1.10 (usefulness of retrieved incidents): gives outside evidence that usefulness is not automatic. Retrieval lowered three of four RCA metrics on Google Cloud (p. 8-9).
  - R1.3 (real vs synthetic telemetry): this is real incident text but has no telemetry at all. It can serve as a real-text complement, not as a telemetry answer.
  - R1.5 (comparison with incident-level systems): points to the baseline family to compare with: ICL over historical incidents, Zhang et al. [2], and Ahmed et al. [1].
  - R2.3 (hard negatives): the paper has none, and has no random-example control. We can cite this as a gap and fill it.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link to kernel tracing or to logs, metrics and traces. The paper is text-only and says so (p. 2-3). Two small real links:
- It names telemetry RCA benchmarks we could use for the telemetry side (OpenRCA [28], RCAEval [29], LEMMA-RCA [27]; p. 3).
- Its metric lesson applies to any LLM-agent RCA evaluation: text-overlap scores gave high marks to wrong causes (p. 10), so an agent that reads traces or metrics should be scored against a structured fault label, not against free text.
- The incident reports include "performance degradations" as an incident type (p. 1), but there is no performance data to analyze.

## To verify

- Venue, year, arXiv id (2610.29185) and "APSEC 2026": from search metadata only. None is printed in the paper text. Check the arXiv page.
- DOI: none found in the text.
- Family name and APA form of the third author "Tran Tri Dang" (email `tri.dangtran@rmit.edu.vn`, p. 1).
- Dataset license and whether scraping the five status pages is allowed by their terms. Not in the paper. Check the GitHub repository.
- Time period covered by the reports. Not in the main text.
- Fig. 1 and Fig. 3 content: lost in text extraction, only captions and surrounding text were read.
- Table II and III: several cells were merged by extraction (for example "2.25 1.7414.86"). I split them by the two-decimal pattern. Bold marks for best results were lost. Check the cited cells against the PDF, in particular the GPT-4.1 rows used in the ICL comparison.
- BLEU-4 Top5 lower than Top1 in most rows of Tables II and III (p. 8-9). Check in the PDF whether the columns are as I read them.
- Whether zero-shot numbers in Tables II-III are on the full data or on the same 30% split as ICL. Check appendix or code.
- Whether the 70/30 split is random or by time. Check code.
- What "semantic similarity (with OpenAI's GPT-OSS)" means in practice, what text is embedded, and what fields of retrieved incidents enter the prompt. Check code.
- Appendix A1-A3 and Tables VIII-IX (ICL Top5, GPT-5.2, Google Workspace and Atlassian ICL rows) are on GitHub, not in the PDF. Not read.
- Whether the qualitative sample (Tables V-VI) is zero-shot only. The text implies it but does not say it.
- Exact evaluation-set sizes for ICL. My numbers (about 36, 53, 24, 43, 129) are 30% of the Table I counts, not from the paper.
- The "first publicly available" claim. Not checked against other public postmortem datasets.
