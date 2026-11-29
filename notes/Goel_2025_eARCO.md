# eARCO: prompt optimization plus retrieved past incidents for RCA text generation (Microsoft)

## Citation

- **APA:** Goel, D., Magazine, R., Ghosh, S., Nambi, A., Deshpande, P., Zhang, X., Bansal, C., & Rajmohan, S. (2025). eARCO: Efficient Automated Root Cause Analysis with Prompt Optimization. {venue: to verify}. {DOI: to verify}
- **In-text:** (Goel et al., 2025)
- **PDF:** `referenced-research-papers/Goel_2025_eARCO.pdf`
- **Version:** Looks like a preprint. The extracted text has no venue header, no DOI, no date and no page range. Page numbers below are the PDF pages 1-11 of this copy and may differ in a published version.
- **Cite key:** goel2025earco

```bibtex
@misc{goel2025earco,
  author  = {Goel, Drishti and Magazine, Raghav and Ghosh, Supriyo and Nambi, Akshay and Deshpande, Prathamesh and Zhang, Xuchao and Bansal, Chetan and Rajmohan, Saravan},
  title   = {{eARCO}: Efficient Automated Root Cause Analysis with Prompt Optimization},
  journal = {},
  year    = {2025},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Notes on the citation block:
- Title, author list and affiliation (Microsoft) are taken from p. 1 of the text.
- Year 2025, arXiv id 2504.11505, "ASE 2026" and DOI 10.1145/3832783.3834477 come only from the search metadata. None of them appears in the paper text. They are left out of the BibTeX fields (except the year) until checked. See "To verify".

## Why it matters for our paper (2–4 lines)

This is the closest industry system to ARISE's core idea: retrieve the top-10 similar past incidents and put them in the prompt for RCA. It has one table (Table 5) that varies the number of retrieved incidents from 0 to 10, which is a direct "does retrieved memory help" measurement. It never asks when retrieval hurts, has no random or hard-negative arm, and reports no cost numbers. Use it in related work (N.1, R1.5) and as a contrast for our evaluation design (R1.1, R2.7).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method + empirical evaluation, industry setting |
| Data source | Microsoft internal incident management portal (IcM). Private, not released (p. 3) |
| Scope (country, system, domain) | Microsoft cloud services, "over 1,000 services" (p. 2). High-severity incidents only (p. 3) |
| Period | January 2022 to June 2024 (p. 3) |
| Sample size (N, unit) | About 180K incidents total. Split: 160K+ train, 10K validation, 2,891 test (p. 5). Split is by time: older for training, newer for testing (p. 5) |
| Main method | PromptWizard optimizes the instruction once. At inference, FAISS retrieves the top-10 similar past incidents (title + summary embedding, L2 distance) and they are added to the prompt. Second track: fine-tuned Phi-3 small models with the optimized instruction |
| Evaluation (metric, baseline) | GPT-4 judge score from 1 to 5 against the ground-truth root cause text, on the whole test set. Small human rating study. Baseline: Manual-SS, the hand-written prompt + top-10 similar incidents from Zhang et al. [32] |
| Main finding (one line, with number) | GPT-4o with optimized instruction + 10 retrieved incidents scores 2.51 vs 2.07 for the manual prompt + the same kind of retrieval (complete test set, 1-5 scale), the "21%" gain (p. 8) |

## Section-by-section notes

### Abstract (p. 1)

- Problem: existing LLM-based RCA uses fine-tuning or RAG with "static, manually designed prompts" (p. 1).
- Idea: use PromptWizard to find the best instruction, then combine it with "semantically similar historical examples" (p. 1).
- Also fine-tune small language models (SLMs) on "more than 180K historical incident data from Microsoft" (p. 1).
- Headline claims: accuracy improves "by 21% and 13% on 3K test incidents over RAG-based LLMs and finetuned SLMs, respectively" (p. 1).
- Claims gains come "without increasing computational overhead" (p. 1). The paper never measures overhead (see weaknesses).

### 1. Introduction (pp. 1-2)

- RCA depends on troubleshooting guides, past similar incidents, service properties and incident metadata (p. 1).
- Prior work: Ahmed et al. [3] fine-tuned GPT-3 on title, initial summary and owning service. Zhang et al. [32] used RAG-based in-context learning with a hand-written prompt (p. 1).
- Three stated problems with RAG-ICL: static prompts, sub-optimal guidance, cost and scalability (p. 1).
- Three research questions (p. 1):
  - RQ1: do optimized instructions beat manual static ones?
  - RQ2: does optimized instruction + selected in-context examples beat either alone?
  - RQ3: can SLMs with optimized prompts be a cheap alternative to large LLMs?
- PromptWizard needs "fewer than 100" LLM queries for the optimization (p. 2). This is the only cost figure for prompt optimization in the paper.
- Results are "tested on 2,900 real-world incidents from Microsoft" (p. 2).
- Fine-tuned models: Phi-3-Mini, Phi-3-Medium, Phi-3.5-Mini (p. 2).
- SLM claim: optimized prompts improve "RCA accuracy by 13% compared to using incident context alone" (p. 2).

### 2. Background (pp. 2-3)

- 2.1 Incident lifecycle: detection, triaging, root cause analysis, mitigation (p. 2). Standard background.
- 2.2 LLMs in incident management. Says static prompts are sub-optimal and "running LLMs with long context lengths for ICL remains costly" (p. 2). No number given.
- 2.3 Research questions restated. The second one is worded differently here: compare "static in-context examples identified by 'PromptWizard' against dynamically retrieved semantically similar examples" (p. 3). This is the comparison closest to our interest.
- 2.4 Data preparation (p. 3):
  - About 180K "high-severity historical incidents from January 2022 to June 2024" (p. 3).
  - Fields per incident: title, initial summary (written at incident time), owning service name, and the ground-truth root cause written by on-call engineers (p. 3).
  - No logs, metrics or traces are used. The input is text only.
  - Cleaning stage 1: remove HTML tags, stack traces, image tags (p. 3).
  - Cleaning stage 2: GPT-3.5-turbo summarizes the root cause and summary fields, with the prompt from Zhang et al. [32]. The same step is used to "identify and filter out noisy or non-informative root causes" (p. 3).
  - What this means: the ground truth used for scoring is an LLM summary of the engineer's text, not the raw text. How many incidents were filtered out is not reported.

### 3. Prompt Optimization for RCA (pp. 3-5)

- 3.1 PromptWizard (PW) (pp. 3-4):
  - Four steps run in a loop: Mutate, Score, Critique, Synthesize (p. 3).
  - Instruction tuning: mutate the starting prompt, score variants on a batch of training samples, critique the best one, synthesize a better one, repeat (p. 3).
  - In-context example tuning: starts from "a random set of 25 diverse examples, covering both positive and negative instances" and ends with a mix of "positive, negative, and synthesized examples" (pp. 3-4). So the static examples are partly synthetic, not real incidents.
  - Then chain-of-thought reasoning is added to the examples, and a validation stage checks them (p. 4).
  - A task intent and an expert persona (on-call engineer) are added (p. 4).
  - Optimization is "a one-time process"; the same prompt is reused for all incidents (p. 4).
  - For RCA: start from "25 to 30 diverse historical incident examples" chosen to cover root-cause categories, and the manual prompt of Zhang et al. [32] as the seed (p. 4).
  - Figure 1 (p. 4) shows the final instruction, found with GPT-4o. It has 8 steps. Step 4 tells the model to "Reflect on similar incidents and any historical data that might provide insights" (p. 4). So the optimized instruction itself tells the model to use the retrieved incidents.
- 3.2 In-context example selection (p. 5):
  - Reason given for retrieval: static examples "may not be suitable for all incidents" because incident context varies a lot (p. 5).
  - Index: "each of the 180K incidents in training corpus". Text embedded = title + cleaned, summarized initial summary (p. 5).
  - Encoder: "the Sentence Transformer model [24]" (p. 5). The exact model is not named. Reference [24] is the Dense Passage Retrieval paper (p. 11), so it is unclear which encoder was used.
  - Search: FAISS, top-K by L2 distance (p. 5). FAISS compression "may result in a marginal reduction in search precision" (p. 5).
  - No filter by service, time, or root-cause category is mentioned. No re-ranking. No similarity threshold.
- 3.3 Putting it together (p. 5):
  - Query = title + initial summary of the new incident, "available at the time of incident creation" (p. 5).
  - Retrieve "the top 10 semantically similar incidents" (p. 5).
  - Prompt = optimized instruction + incident metadata + the 10 retrieved examples.
  - Each example carries title, summary, owning service name and ground-truth root cause (stated for the Manual-SS baseline on p. 7; the PW-SS arm uses the same retrieval).

### 4. eARCO for Finetuned SLMs (pp. 5-6)

- Argument: fine-tuning removes the need for a retrieval corpus, long prompts and inference-time retrieval, and "significantly reduces the risk of hallucinations" (p. 5). The hallucination claim has no evidence in the paper.
- Models: Phi-3.5-mini, Phi-3-mini, Phi-3-medium, trained with the Hugging Face SFT Trainer (p. 5).
- Split: "10K data points for validation, 2,891 for testing, and utilized the remainder for training (160K+)" (p. 5).
- Time-ordered split: "The data was split temporally, with older incidents designated for training and more recent cases for testing" (p. 5). This is good practice and matters for us: it avoids future incidents leaking into the retrieval pool, at least in principle.
- Training: 3 epochs, batch size 64, AdamW with weight decay, linear schedule with warm-up, on 8x V100 or 8x A100 (p. 5).
- Inference: temperature "approximately zero", max 200 new tokens, chosen to match engineer readability needs and the average length of ground-truth root causes (p. 6).
- Table 1 gives training time (p. 6). See tables section.

### 5. Experimental Setup (pp. 6-7)

- 5.1 PW settings (pp. 6-7): 25 random input-output pairs from IcM as training data; mutate_refine_iterations 3, mutation_rounds 3, refine_task_eg_iterations 3, questions_batch_size 5, min_correct_count 3, few_shot_count 10.
  - Note: p. 4 says "25 to 30 diverse" examples chosen for category coverage, p. 6 says "25 random" pairs. These do not agree.
- 5.2 Methods (p. 7). The text says "8 strategies":
  - Manual-SS: hand-written prompt from [32] + top-10 retrieved incidents + incident details. Run on GPT-4, GPT-4o and base SLMs. Not run on fine-tuned SLMs, on purpose: including examples "defeats the purpose of finetuning the models" (p. 7).
  - PW-Default: PW instruction + PW static examples + incident details. Same 10 examples for every test incident.
  - PW-SS: PW instruction, static examples removed, top-10 retrieved incidents instead. This is the eARCO configuration.
  - FtSLM: fine-tuned SLM, plain prompt (title, summary, owning service).
  - FtSLM PW: fine-tuned SLM + PW instruction + PW static examples.
  - FtSLM PW noEx.: fine-tuned SLM + PW instruction only.
  - BaseSLM PW: base SLM + PW instruction + static examples.
  - BaseSLM PW noEx.: base SLM + PW instruction only.
- 5.3 Metrics (p. 7):
  - Authors say lexical and semantic text metrics "often fail to capture the nuanced, domain-specific similarities" (p. 7), citing [16, 32]. So no BLEU/ROUGE/BERTScore is reported at all.
  - 5.3.1 GPT-4 judge: scores the generated root cause against the reference on a 1 to 5 scale for "content coverage, nuance, and accuracy", with a justification. The judge also sees the incident summary (p. 7). Run on the whole test set of "2900 incidents" (p. 7).
  - 5.3.2 Human evaluation: incident owners (on-call engineers) of recent incidents, plus researchers who are not domain experts. Two criteria, each 1 to 5: accuracy against the ground truth, and readability (p. 7). "Detailed guidelines" were given but are not shown.

### 6. Experimental Results (pp. 7-9)

- 6.1 Large models (pp. 7-8):
  - Two test sets: complete, and "filtered", which keeps only incidents that have a summary (p. 8). The size of the filtered set is not given.
  - PW-Default 2.07 (GPT-4) and 2.13 (GPT-4o) vs Manual-SS 2.03 and 2.07 (p. 8). The authors read this as: an optimized prompt with fixed examples beats a manual prompt with retrieved examples.
  - PW-SS reaches 2.33 (GPT-4) and 2.51 (GPT-4o), "a massive 21% gain" (p. 8).
  - Table 3 ablation over PW stages. The text claims "a consistent improvement in performance" (p. 8). The filtered column does not show that (see tables section).
- 6.2 Small models (pp. 8-9):
  - Best SLM setting: fine-tuned Phi-3.5-mini + PW instruction + static examples, 2.37 filtered and 2.01 complete (pp. 8-9).
  - Removing the static examples drops Phi-3.5-mini to 2.13 filtered and 1.90 complete (p. 9).
  - Base Phi-3.5-mini with PW prompt: 2.26 filtered, vs 1.79 with Manual-SS (p. 9).
  - Manual-SS on base SLMs is the lowest setting. Phi-3-medium "produces in null responses" in this setting (p. 9).
- 6.3 Ablation on number of retrieved examples (p. 9): 0 to 10 examples with the PW instruction on GPT-4o. From 1.97 to 2.51 (complete) and 2.13 to 2.91 (filtered). Reported as "around 27%" and "37%" improvement (p. 9).
- 6.4 Human evaluation (p. 9):
  - "we reached out to 47 OCEs involved in recent incident resolutions" (p. 9). How many answered and how many incidents they rated is not stated.
  - Arms rated: GPT-4 Manual-SS, GPT-4o Manual-SS, GPT-4o PW-SS, Phi-3.5-mini FtSLM PW (p. 9).
  - OCE result: PW-SS accuracy 2.91, described as "a 14.12% and 7.45% improvement over GPT-4 and GPT-4o using Manual-SS" (p. 9).
  - Fine-tuned SLM got 2.23 and "even provided better recommendations than LLMs for a small number of incidents" (p. 9). No count given.
  - Second group: "10 researchers who are not incident management domain experts", two groups, 25 incidents each, 50 incidents in total (p. 9). PW-SS highest: 3.50 accuracy, 4.30 readability (p. 9).

### 7. Discussion (pp. 9-10)

- Promise of prompt optimization: general claims, no new data (pp. 9-10).
- Deployment: an ICL-based RCA service has been "serving more than hundred internal service teams for more than six months" (p. 10). The fine-tuned SLM was recently deployed to add to it. eARCO itself is not deployed yet: "we plan to deploy eARCO ... in near future" (p. 10).
- Important detail: "the recommendations for Manual-SS with GPT-4 method are directly obtained from production environment" (p. 10). So this baseline arm was not re-run in the same offline setup as the other arms.
- Threats to validity (p. 10):
  - Results depend on the underlying model.
  - Microsoft data only.
  - GPT-4 judge "can be slightly noisy due to hallucination problem of LLMs".
  - Human evaluation is small.
  - The model may produce "hallucinated responses and additional noisy mitigation suggestions, which can be problematic and misguide incident owners".
  - Only Phi-series SLMs tried.
- Future work: other open-source SLMs, RLHF-style domain adaptation (p. 10).

### 8. Related Work (p. 10)

- 8.1 Incident management: empirical studies and AIOps for detection, triage, diagnosis, mitigation.
- 8.2 LLMs for RCA: Ahmed et al. [3] (fine-tuned GPT), Zhang et al. [32] (RAG in-context learning), Chen et al. [11] (RCACopilot, cited twice as [10] and [11] with the same entry, p. 11).
- 8.3 Prompt optimization: soft-prompt methods [8, 27], candidate-prompt methods [12, 17, 34], PromptWizard [2].
- The claimed difference from prior work is only the optimized instruction and the SLMs. Retrieval is taken as-is from [32].

### 9. Conclusion (p. 10)

- Restates the claims. No new numbers.

### References (p. 11)

- 34 entries. No appendix in this copy.

## Tables and figures explained

All scores below are GPT-4 judge scores on a 1 to 5 scale unless marked human. The "±" values look like standard deviations across test incidents, not across repeated runs. The paper does not say which. With a spread near 1.0 on every row, every reported difference is small compared with the per-incident spread. No significance test and no confidence interval is given anywhere.

**Figure 1 (p. 4).** The optimized instruction text, 8 numbered steps ending in answer tags. Readable in the extraction. Step 4 explicitly asks the model to review similar past incidents.

**Figure 2 (p. 6).** Architecture diagram. Only the caption survived extraction. Content not recovered.

**Table 1 (p. 6). Fine-tuning time.**

| Model | Params | GPUs | Hours |
| --- | --- | --- | --- |
| Phi-3-mini | 3.8B | 8x A100 | 6.5 |
| Phi-3.5-mini | 3.8B | 8x V100 | 13.5 |
| Phi-3-medium | 14B | 8x V100 | 30 |

Meaning: this is the only resource number in the paper. In GPU-hours it is 52, 108 and 240. The two mini models ran on different GPU types, so their times cannot be compared with each other.

**Table 2 (p. 8). Large models, three prompt setups.**

| Model | Setup | Complete | Filtered |
| --- | --- | --- | --- |
| GPT-4 | Manual-SS | 2.03 ±0.93 | 2.35 ±0.94 |
| GPT-4 | PW-Default | 2.07 ±0.91 | 2.37 ±0.92 |
| GPT-4 | PW-SS | 2.33 ±0.98 | 2.68 ±0.98 |
| GPT-4o | Manual-SS | 2.07 ±1.01 | 2.33 ±1.05 |
| GPT-4o | PW-Default | 2.13 ±0.97 | 2.41 ±0.95 |
| GPT-4o | PW-SS | 2.51 ±1.01 | 2.91 ±1.01 |

What the numbers mean:
- The best system averages 2.51 out of 5 on the full test set. In absolute terms this is a low score. The scale meaning of each point is not given, so we cannot turn it into "percent correct".
- Instruction effect with retrieval held fixed (Manual-SS vs PW-SS): +0.30 for GPT-4 and +0.44 for GPT-4o on the complete set. 2.51 / 2.07 is the 21% headline.
- Retrieved vs static examples with the PW instruction held fixed (PW-Default vs PW-SS): +0.26 for GPT-4 and +0.38 for GPT-4o on the complete set. This is the cleanest "similar incidents vs non-similar examples" contrast in the paper. It is not a random-example control, because the static examples are optimized, partly synthetic, and carry chain-of-thought reasoning.
- Manual-SS vs PW-Default differs by 0.04 to 0.08 points. With spreads near 0.9 to 1.0, the claim that PW-Default "outperforms" Manual-SS is very weak. A fair reading is "about the same".
- Filtered is always higher than complete, by about 0.3 to 0.4. Incidents without a summary are harder. The filtered set size is unknown.

**Table 3 (p. 8). PW optimization stages, GPT-4o.**

| Stage | Complete | Filtered |
| --- | --- | --- |
| Base prompt (Manual-SS) | 2.07 ±1.01 | 2.33 ±1.05 |
| After prompt instruction tuning | 2.10 ±0.91 | 2.22 ±0.95 |
| After in-context examples tuning | 2.22 ±1.05 | 2.30 ±0.91 |
| PW final prompt (PW-SS) | 2.51 ±1.01 | 2.91 ±1.01 |

What the numbers mean:
- On the complete set scores rise at each stage. On the filtered set the two middle stages (2.22, 2.30) are below the base prompt (2.33). The text's "consistent improvement" (p. 8) is not true for the filtered column.
- Most of the gain appears only at the last step (+0.29 complete, +0.61 filtered). The paper does not say what examples each intermediate prompt was run with, so we cannot tell if the last jump is from the reasoning/validation/persona stages or from switching to retrieved examples.
- The extraction of this table was interleaved with Table 4 rows. The column order was read from the header line "OptimizationStage CompleteTestDataset FilteredTestDataset". Check against the PDF.

**Table 4 (p. 8). Small models.** Column order in this table is Filtered first, then Complete (opposite to Tables 2, 3, 5).

| Model | Setup | Filtered | Complete |
| --- | --- | --- | --- |
| Phi-3.5-mini | FtSLM | 2.09 ±0.90 | 1.79 ±0.87 |
| Phi-3.5-mini | FtSLM PW noEx. | 2.13 ±0.87 | 1.90 ±0.87 |
| Phi-3.5-mini | FtSLM PW | 2.37 ±0.79 | 2.01 ±0.84 |
| Phi-3.5-mini | BaseSLM PW | 2.26 ±0.71 | 1.93 ±0.77 |
| Phi-3.5-mini | BaseSLM PW noEx. | 2.14 ±0.61 | 1.82 ±0.69 |
| Phi-3.5-mini | Manual-SS-BaseSLM | 1.79 ±0.58 | 1.55 ±0.60 |
| Phi-3-medium | FtSLM | 2.11 ±0.99 | 1.82 ±0.93 |
| Phi-3-medium | FtSLM PW noEx. | 2.17 ±0.84 | 1.87 ±0.86 |
| Phi-3-medium | FtSLM PW | 2.21 ±0.86 | 1.93 ±0.90 |
| Phi-3-medium | BaseSLM PW | 2.00 ±0.44 | 1.68 ±0.57 |
| Phi-3-medium | BaseSLM PW noEx. | 2.01 ±0.58 | 1.69 ±0.65 |
| Phi-3-medium | Manual-SS-BaseSLM | - | - |
| Phi-3-mini | FtSLM | 2.08 ±0.99 | 1.79 ±0.92 |
| Phi-3-mini | FtSLM PW noEx. | 1.98 ±0.74 | 1.77 ±0.74 |
| Phi-3-mini | FtSLM PW | 2.12 ±0.84 | 1.83 ±0.84 |
| Phi-3-mini | BaseSLM PW | 1.66 ±0.59 | 1.44 ±0.67 |
| Phi-3-mini | BaseSLM PW noEx. | 2.10 ±0.63 | 1.74 ±0.70 |
| Phi-3-mini | Manual-SS-BaseSLM | 1.83 ±0.66 | 1.58 ±0.66 |

What the numbers mean:
- The "13%" headline is Phi-3.5-mini FtSLM vs FtSLM PW: 2.09 to 2.37 filtered, 1.79 to 2.01 complete. For the other two models the same comparison gives only +0.10 and +0.04 filtered. The headline is the best of three models.
- Fine-tuning on 160K+ incidents buys little. Base Phi-3.5-mini with the PW prompt (2.26 filtered) beats the fine-tuned model with the plain prompt (2.09). Only fine-tuning plus the PW prompt is ahead (2.37).
- For base small models, 10 retrieved similar incidents with the manual prompt is the worst setting in every model: Phi-3.5-mini 1.79 filtered, below the same model with no examples at all and the PW instruction (2.14). Phi-3-medium returned null answers. This is a case where adding retrieved incidents goes together with worse output. It is confounded with the instruction change, so it does not prove retrieval hurt, but the authors do not look into it.
- Static examples hurt base Phi-3-mini a lot: 2.10 without examples vs 1.66 with them (filtered). The text does not mention this drop.
- For fine-tuned Phi-3-mini, adding the PW instruction alone lowers the score (2.08 to 1.98 filtered). Also not discussed.
- There is no PW-SS row for any SLM. So "optimized instruction + retrieved incidents" was never tested on small models, base or fine-tuned.
- Best SLM (2.01 complete) is about equal to GPT-4o with the PW instruction and zero examples (1.97, Table 5) and below GPT-4o PW-SS (2.51).
- The table rows were interleaved with Tables 2 and 3 in the extraction. Values match the numbers quoted in the text on pp. 8-9 where the text quotes them (2.37, 2.01, 2.13, 1.90, 2.26, 1.79). The other cells need a check against the PDF.

**Table 5 (p. 9). Number of retrieved similar incidents, PW instruction, GPT-4o.**

| Examples | Complete | Filtered |
| --- | --- | --- |
| 0 | 1.97 ±0.91 | 2.13 ±0.88 |
| 3 | 2.07 ±0.98 | 2.25 ±0.90 |
| 5 | 2.24 ±1.02 | 2.41 ±0.91 |
| 7 | 2.40 ±0.97 | 2.72 ±0.94 |
| 10 | 2.51 ±1.01 | 2.91 ±1.01 |

What the numbers mean:
- This is the paper's no-retrieval arm (0 examples) and the only direct measurement of the value of retrieved incidents.
- Going from 0 to 10 retrieved incidents adds 0.54 points on the complete set and 0.78 on the filtered set, on a 5-point scale. Relative to the per-incident spread of about 1.0, that is roughly half to three quarters of one standard deviation. A medium-size average effect.
- The curve is still rising at 10. The authors stop at 10 and do not test where it flattens or turns down.
- Retrieval helps more when the incident has a summary (+0.78) than over the whole set (+0.54). A better query gives better neighbours. The paper does not comment on this.
- With zero examples, the PW instruction on GPT-4o (1.97) is below the manual prompt with 10 retrieved examples (2.07, Table 2). So most of the system's quality comes from the retrieved incidents, not from the optimized instruction alone.
- Only averages are given. We do not learn on how many incidents retrieval made the answer worse, or what happens when the retrieved incidents have a different root cause.

**Table 6 (p. 9). Human scores from on-call engineers (OCEs).**

| Model | Accuracy | Readability |
| --- | --- | --- |
| GPT-4 (Manual-SS) | 2.55 ±1.26 | 4.08 ±0.90 |
| GPT-4o (Manual-SS) | 2.74 ±1.42 | 4.21 ±0.90 |
| PW-SS (GPT-4o) | 2.91 ±1.36 | 4.21 ±0.95 |
| FtSLM PW (Phi-3.5-mini) | 2.23 ±1.30 | 3.68 ±1.23 |

What the numbers mean:
- Engineers rate the best system 2.91 out of 5 on accuracy. The gain over the same model with the manual prompt is 0.17 points, with spreads of 1.3 to 1.4. With an unknown and probably small number of ratings this difference may be noise.
- The text says 7.45% improvement over GPT-4o Manual-SS (p. 9). From the table, 2.91 / 2.74 is about 6.2%. The 14.12% over GPT-4 does match (2.91 / 2.55). One of the numbers is wrong or the table was extracted wrongly.
- Readability is high and the same for both GPT-4o arms (4.21). The outputs read well even when they are not accurate. This is a risk the authors name in threats (p. 10).
- The fine-tuned SLM is clearly worse for engineers: 2.23 vs 2.91.

**Table 7 (p. 9). Human scores from 10 non-expert researchers, 50 incidents.**

| Model | Accuracy | Readability |
| --- | --- | --- |
| GPT-4 (Manual-SS) | 3.15 ±1.25 | 3.93 ±0.79 |
| GPT-4o (Manual-SS) | 3.38 ±1.20 | 4.06 ±0.82 |
| PW-SS (GPT-4o) | 3.50 ±1.20 | 4.30 ±0.64 |
| FtSLM PW (Phi-3.5-mini) | 2.89 ±1.13 | 3.86 ±0.65 |

What the numbers mean:
- The caption says "domain experts" but the text says these raters "are not incident management domain experts" (p. 9). The caption looks wrong.
- Non-experts score every system about 0.6 higher on accuracy than the engineers do (3.50 vs 2.91 for PW-SS). People without domain knowledge are more generous. This is useful evidence for us that who the rater is changes the score.
- The ranking of systems is the same in Tables 6 and 7 and in the GPT-4 judge results. That is the only support for the judge that the paper gives, and it is only an ordering of four systems.

## Key findings to cite (with page numbers)

- Data: about 180K high-severity Microsoft incidents, January 2022 to June 2024, private (p. 3). Split by time: 160K+ train, 10K validation, 2,891 test (p. 5).
- Retrieval: top-10 past incidents by L2 distance over sentence embeddings of title + summarized initial summary, FAISS index (p. 5).
- GPT-4o, optimized instruction + 10 retrieved incidents: 2.51 ±1.01 (complete) and 2.91 ±1.01 (filtered) on a 1-5 GPT-4 judge scale, vs 2.07 ±1.01 and 2.33 ±1.05 for the manual prompt with retrieval (p. 8).
- No-retrieval vs retrieval, same optimized instruction, GPT-4o: 1.97 with 0 examples vs 2.51 with 10 examples on the complete set; 2.13 vs 2.91 on the filtered set (p. 9).
- Static optimized examples vs retrieved similar incidents, GPT-4o: 2.13 vs 2.51 complete (p. 8).
- Fine-tuned Phi-3.5-mini with optimized prompt and static examples: 2.37 filtered, 2.01 complete; plain fine-tuned: 2.09 and 1.79 (pp. 8-9).
- Base small models with the manual prompt + 10 retrieved incidents are the worst setting; Phi-3-medium returned null responses (p. 9).
- On-call engineers rate the best system 2.91 ±1.36 for accuracy and 4.21 ±0.95 for readability (p. 9).
- Non-expert researchers rate the same system 3.50 ±1.20 for accuracy on 50 incidents (p. 9).
- An ICL-based RCA service has served more than a hundred internal teams for more than six months (p. 10).
- Fine-tuning time: 6.5 h (Phi-3-mini, 8x A100), 13.5 h (Phi-3.5-mini, 8x V100), 30 h (Phi-3-medium, 8x V100) (p. 6).

## Quotable sentences

The extracted text lost many spaces between words. The quotes below have the spaces put back. Check the exact wording against the PDF before using them.

> "Although PW generates a set of static in-context examples which shown superior performance on traditional NLP tasks, the context for each incident typically varies significantly. Therefore, a set of static examples may not be suitable for all incidents." (p. 5)

> "The data was split temporally, with older incidents designated for training and more recent cases for testing." (p. 5)

> "While expert evaluations from the OCEs would provide the most accurate assessments, conducting such large-scale human evaluation is not a practical option due to time constraints of OCEs." (p. 7)

> "While the GPT-4 based accuracy evaluation has been widely adopted, these evaluation results can be slightly noisy due to hallucination problem of LLMs." (p. 10)

> "In some cases, the model may potentially generate hallucinated responses and additional noisy mitigation suggestions, which can be problematic and misguide incident owners." (p. 10)

> "For our experiments, the recommendations for Manual-SS with GPT-4 method are directly obtained from production environment." (p. 10)

## Methodology weaknesses and things glossed over

- No random-example arm and no hard-negative arm. The only controls for retrieval are "zero examples" (Table 5) and "static optimized examples" (PW-Default). We cannot tell whether the gain comes from similar incidents or just from seeing any 10 real incident/root-cause pairs in the right format.
- Only averages are reported. There is no count of incidents where retrieval made the answer worse, no breakdown by retrieval quality, by service, or by whether a true recurrence exists in the corpus. The question "when does it hurt" is never asked.
- Retrieval quality is never measured on its own. No Hit@k, no check of how often a retrieved incident shares the true root cause.
- Possible answer copying. With 180K incidents many are probably recurrences. If a retrieved incident has almost the same root cause text, the model can copy it. The score then measures recurrence rate, not reasoning. The paper does not separate recurring from new incidents.
- Index content is unclear. p. 5 says the index holds "each of the 180K incidents in training corpus", but the training split is 160K+ and 180K is the whole dataset. If test or validation incidents are in the index, a test incident could retrieve itself. Probably loose wording, but it is not stated.
- The judge is GPT-4, and GPT-4 is one of the systems being judged. No check for self-preference. No judge-human agreement number, no repeated judging, no judge prompt shown.
- The ground truth is a GPT-3.5 summary of the engineer's root cause, and the same LLM step filtered out "noisy" root causes (p. 3). The count removed is not given. This may keep the easier incidents.
- No statistical tests, no confidence intervals. Several claimed wins are 0.04 to 0.08 points against a spread near 1.0 (PW-Default vs Manual-SS).
- Single run per setup. Temperature is "approximately zero" (p. 6) but there are no repeated runs or seeds, and PromptWizard itself is a random search run once with 25 examples.
- The "±" values are not defined.
- The Manual-SS GPT-4 baseline comes from production logs (p. 10), not from the same offline run. Its retrieval corpus, model version and timing may differ from the other arms. For GPT-4o the baseline seems to be offline, but this is not said.
- Table 3 text claims consistent improvement, but the filtered column goes down at the two middle stages.
- Negative results in Table 4 are not discussed: static examples hurt base Phi-3-mini (2.10 to 1.66), PW instruction alone hurts fine-tuned Phi-3-mini (2.08 to 1.98), null outputs from Phi-3-medium.
- The headline "13%" is from the best of three SLMs.
- Cost is claimed, not measured. No tokens, no dollars, no latency, no prompt length with 10 examples vs 0, no inference cost of SLM vs GPT-4o. "Cost-effective" and "without increasing computational overhead" rest on Table 1 training hours and "fewer than 100" optimization queries only (pp. 1, 2, 6).
- Human study is thin: 47 engineers were contacted, but the number who answered and the number of incidents rated are missing. No inter-rater agreement. Whether raters were blind to the system is not stated. The 7.45% figure does not match Table 6. Table 7's caption contradicts the text.
- The encoder is not identified, and the cited reference [24] is a different method (DPR).
- Test size is given as "3K" (p. 1), "2,900" (p. 2), 2,891 (p. 5) and "2900" (p. 7). Filtered set size is never given.
- Input is text only (title, summary, service name). No telemetry. The "root cause" is a free-text sentence, not a labelled faulty component, so there is no objective correctness check.
- Nothing is released: no data, no prompts beyond Figure 1, no code, no judge prompt. Not reproducible outside Microsoft.
- The novelty over Zhang et al. [32] is the instruction optimizer and the SLMs. Retrieval is reused unchanged.

## Open questions the paper leaves

- When do retrieved incidents hurt? Only means are shown. — Yes. This is our framing (a). On benchmarks with fault ground truth we can count per-incident wins and losses.
- Is the gain from similarity or from any examples? No random arm. — Yes. We can add random, same-service, and hard-negative arms.
- How much of the gain is copying the root cause of a recurring incident? — Yes. We can split test incidents by whether a matching past incident exists, and run with the matching one removed.
- What happens when the top-10 contains similar-looking incidents with a different root cause? — Yes. This is our distractor / hard-negative setting.
- Does the curve keep rising past 10 examples, or flatten or fall? — Partly. We can extend the depth curve.
- Does the GPT-4 judge agree with engineers per incident, not just in system ranking? — Partly. With fault labels we can compare a judge with an objective label.
- What is the real cost per incident (tokens, latency, dollars) for 0 vs 10 retrieved incidents and for SLM vs LLM? — Yes. We can measure it directly.
- Does retrieval help small models at all with a good instruction? The PW-SS arm was never run on SLMs. — Possibly, if we run more than one model size.
- Does the result hold outside Microsoft and with telemetry input instead of ticket text? — Yes, on public telemetry benchmarks.
- How stable are the results across repeated runs and across PromptWizard runs? — Yes for repeated runs of our own pipeline.

## How we can use it

- **Related-work sentence (draft):** Industry RCA systems at Microsoft place the top-10 most similar past incidents in the prompt and report that this raises an LLM-judged accuracy score from 1.97 to 2.51 on a 5-point scale compared with no retrieved incidents (Goel et al., 2025). The comparison reports only average scores, has no random or hard-negative example condition, and does not measure cost, so it does not show when retrieved incidents fail to help or mislead the model.
- **Method to borrow:**
  - The example-count ablation (0, 3, 5, 7, 10) as a simple dose-response design.
  - A time-ordered split with the retrieval pool taken only from older incidents.
  - Reporting a "filtered" subset where the query is richer, next to the full set.
  - Rating by both incident owners and non-experts, which shows the rater gap (2.91 vs 3.50 for the same system).
- **Compare with our results:** Our depth curve can be put next to their Table 5. Their effect is about +0.54 on a 1-5 judge scale from 0 to 10 examples. We can report the same contrast with objective fault labels, plus the arms they lack (random, hard negative, recurrence removed) and per-incident help/hurt counts.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: shows that "retrieve similar incidents and prompt an LLM" is already deployed practice, so our novelty cannot be the retrieval itself. It supports moving to framing (a): the conditions under which retrieval helps or hurts are untested even in the strongest industry paper.
  - R1.1: gives a concrete prior number for usefulness of retrieved incidents, and shows the accepted evidence standard (LLM judge + small human rating). We can match it and go further with objective labels.
  - R1.5: this is an incident-level system to compare against. Its Manual-SS and PW-SS setups (top-10 by embedding similarity, examples carry title, summary, service, root cause) are simple enough to re-implement as a baseline on our data. The PromptWizard instruction is printed in Figure 1.
  - R2.7: shows the gap. A paper with "Efficient" in its title reports no inference cost. Measured tokens, latency and dollars per incident would be a clear point where we do more.
  - Also relevant to R3.9 (judge method: GPT-4 judge with no agreement check, judge is also a contestant) and R3.1 (single run, no seeds).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The system uses only incident ticket text (title, summary, service name). It uses no logs, metrics, traces or kernel data, and it is a single prompt, not an agent. The one indirect point: the optimized instruction asks the model to "Examine logs and error messages for recurring patterns" (p. 4), but only as far as such text appears in the incident summary, and stack traces are removed during cleaning (p. 3).

## To verify

- Venue, year, DOI, pages. The text shows none of them. Search metadata says arXiv 2504.11505 (2025) and OpenAlex lists ASE 2026 with DOI 10.1145/3832783.3834477. Both are unconfirmed. Check the arXiv page and the ACM DL before citing a venue.
- Whether a published version exists with different page numbers or extra content (appendix, judge prompt).
- Table 2, 3 and 4 cell values. The three tables were interleaved in the extraction on p. 8. Values were matched to rows by order and by the numbers quoted in the text. Table 4 has the Filtered column first; Tables 2, 3, 5 have Complete first. Check every cell against the PDF.
- Table 3 filtered column (2.33, 2.22, 2.30, 2.91): confirm the middle stages really are below the base prompt.
- Table 6: the text says 7.45% improvement over GPT-4o Manual-SS, the table values give about 6.2%. Check the GPT-4o accuracy cell (2.74) in the PDF.
- Table 7 caption says "domain experts", text says non-experts. Check the PDF caption.
- Figure 2 (architecture) content was not recovered from the text.
- Exact wording of all quotes. Spaces were restored by hand because the extraction joined words.
- Which sentence encoder was used. The paper cites [24], which is the DPR paper.
- Whether the retrieval index holds 160K+ training incidents or all 180K.
- Number of on-call engineers who responded and number of incidents they rated.
- Size of the filtered test set.
