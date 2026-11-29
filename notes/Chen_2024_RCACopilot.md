# RCACopilot: LLM root-cause category prediction with retrieved past incidents (Microsoft)

## Citation

- **APA:** Chen, Y., Xie, H., Ma, M., Kang, Y., Gao, X., Shi, L., Cao, Y., Gao, X., Fan, H., Wen, M., Zeng, J., Ghosh, S., Zhang, X., Zhang, C., Lin, Q., Rajmohan, S., Zhang, D., & Xu, T. (2024). Automatic root cause analysis via large language models for cloud incidents. In *EuroSys '24* (pp. 674-688). ACM. https://doi.org/10.1145/3627703.3629553
- **In-text:** (Chen et al., 2024)
- **PDF:** `referenced-research-papers/5.pdf`
- **Version:** published (ACM, EuroSys '24, April 22-25, 2024, Athens, Greece; p. 674). Page numbers in these notes are the printed proceedings pages 674-688. Text page N of 15 = printed page 673 + N.
- **Cite key:** chen2024rcacopilot

```bibtex
@inproceedings{chen2024rcacopilot,
  author    = {Chen, Yinfang and Xie, Huaibing and Ma, Minghua and Kang, Yu and Gao, Xin and Shi, Liu and Cao, Yunjie and Gao, Xuedong and Fan, Hao and Wen, Ming and Zeng, Jun and Ghosh, Supriyo and Zhang, Xuchao and Zhang, Chaoyun and Lin, Qingwei and Rajmohan, Saravan and Zhang, Dongmei and Xu, Tianyin},
  title     = {Automatic Root Cause Analysis via Large Language Models for Cloud Incidents},
  booktitle = {},
  year      = {2024},
  pages     = {674--688},
  publisher = {ACM},
  address   = {Athens, Greece},
  isbn      = {979-8-4007-0437-6},
  doi       = {10.1145/3627703.3629553}
}
```

`booktitle` is left empty on purpose. The paper only prints the short form "EuroSys '24, April 22-25, 2024, Athens, Greece" (p. 674). The full proceedings title is not in the text. See "To verify".

## Why it matters for our paper (2-4 lines)

This is the best-known "retrieve past incidents, put them in the prompt" RCA system, and reviewers will expect us to compare with it (R1.5). It is also the main source for the claim that incidents recur quickly ("93.80% within 20 days"). For our incident-memory study it matters in two ways. First, its recurrence numbers are weakly defined and come from one private service, so there is room for a careful public measurement (N.1). Second, it never reports accuracy separately for recurring and new incidents, and never measures when retrieved history misleads. Use in: intro, related work, results comparison, discussion.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method / tool, with a small empirical study and a deployment report |
| Data source | Incidents of Microsoft's "Transport" email service, root-cause categories labelled by hand by on-call engineers (p. 683). Private. |
| Scope (country, system, domain) | One service (Transport, about 150 billion messages a day) inside Microsoft (p. 676, p. 683). Collection module is used by 30+ teams, but the LLM part is evaluated on one service only (p. 685, p. 686). |
| Period | "one-year"; exact dates not given (p. 677, p. 683). A sample log in Figure 6 is dated 11/21/2022 (p. 681). |
| Sample size (N, unit) | 653 incidents; 75% train, 25% test (p. 683). Number of categories not stated. |
| Main method | Hand-built "incident handlers" collect diagnostic data per alert type. An LLM summarizes it. FastText embedding plus a time-decayed similarity picks K=5 past incidents from different categories. GPT-4 picks the one with the same root cause, or "Unseen incident", and explains (pp. 679-682). |
| Evaluation (metric, baseline) | Micro-F1 and Macro-F1 of the predicted root-cause category on the test set. Baselines: FastText, XGBoost, fine-tuned GPT-3.5; variants GPT-4 Prompt (no history) and GPT-4 Embed. (p. 683-684). |
| Main finding (one line, with number) | RCACopilot (GPT-4) reaches Micro-F1 0.766 and Macro-F1 0.533; the same model with no retrieved history gets 0.026 / 0.004 (Table 2, p. 684). |

## Section-by-section notes

### Abstract (p. 674)

- RCACopilot is an on-call system. It matches an incoming incident to a handler by alert type, collects runtime diagnostic information, predicts the root-cause category, and writes an explanation.
- Evaluated on "a year's worth of incidents from Microsoft". Accuracy "up to 0.766". The words "up to" suggest 0.766 is the best run, not a mean.
- The diagnostic collection part has been used at Microsoft "for over four years".

### 1. Introduction (pp. 674-675)

- Incident life cycle: detection, triaging, diagnosis, mitigation (p. 674).
- Problem framing: the "information spectrum". Engineers have either too little information or too much (p. 674-675).
- Troubleshooting guides (TSGs) are too many, go out of date, and do not cover new incident types (p. 675).
- Criticism of Ahmed et al. [1] (fine-tuned LLM using only title and summary): misses signals from logs and traces, is costly, and is hard to keep updated (p. 675).
- Claim that LLMs "lack intrinsic domain-specific knowledge", so they need help from handlers and past incidents (p. 675).
- Deployment claim: collection part in use over four years. The root-cause prediction part was prototyped and "has been actively deployed by an incident management team at Microsoft for a period spanning several months" (p. 675).
- Three contributions: the end-to-end system with handlers; the LLM that predicts category and explains; the adoption at Microsoft (p. 675-676).

### 2. Background and Motivation (pp. 676-677)

- 2.1: RCA has three steps: data collection, data analysis, hypothesis verification. Scale example: the email service delivers over 150 billion messages daily (p. 676).
- 2.2: multi-source data (traces, logs, metrics) gives a fuller view, but it is large, noisy, and sometimes conflicting (p. 676).
- 2.2.3: TSG limits: manual data integration, outdated information, not enough detail and coverage. Figure 1 shows a TSG for poisoned messages (p. 676-677).
- 2.3-2.4: the goal is to let experienced engineers build an automated diagnosis pipeline. This differs from AutoTSG [42], which builds workflows from existing TSGs (p. 677).

### 3. Insights from Incidents (pp. 677-679)

This is the section that matters most for our incident-memory study.

- Data: "the one-year incidents from an email service from Microsoft". Each incident was reviewed and categorized by experienced on-call engineers. The authors call it "rigorous qualitative analysis" but give no protocol, no number of raters, and no agreement score (p. 677). They also say the insights "were indeed intuitively derived" (p. 677).
- **Insight 1** (p. 677): one data source is often not enough. Example: Incident 2. The alert only said "connection failure to the front door server". The real cause was UDP hub port exhaustion, which the alert did not show.
- **Insight 2** (p. 678): incidents with similar or identical root causes often recur within a short period.
  - The number: "most recurring incidents (93.80%) tend to reappear within a brief span of 20 days, as shown in Figure 2" (p. 678).
  - What it means: among incidents that count as "recurring", 93.80% had a time gap of 20 days or less.
  - What is NOT defined: what makes an incident "recurring" (same category label, presumably); what the gap is measured to (the previous incident of the same category, or the first one); and the denominator (how many recurring incidents). Figure 2 ("Recurring incidents proportion vs. time interval", p. 677) could not be recovered from the text.
  - Examples: the InvalidJournaling category (Incident 9) "recurred 11 times in a span of merely 15 days". DispatcherTaskCancelled (No. 10) and DeliveryHang (No. 3) "reappeared 22 times and 6 times within a week and a single month, respectively" (p. 678).
  - Reasons the authors give (no data behind them): root cause not fully fixed the first time; systemic weaknesses that stay open; external dependencies that fail often (p. 678).
  - Conclusion they draw: past incidents can help identify the root cause of new incidents "with the same root cause" (p. 678).
- **Insight 3** (p. 679): incidents with new root causes are frequent and harder.
  - The number: "incidents with a new root cause category account for 24.96% (163 among 653) of all incidents" (p. 679, with reference to Figure 3).
  - What it means for us: about one incident in four had no earlier incident with the same category label. So for about 25% of incidents a perfect memory has nothing correct to return, and the right behaviour is to abstain.
  - The complement, 490 of 653 = 75.04%, had a category that was seen before. This number is my subtraction; the paper does not print it.
  - What is NOT defined: "new" is not defined exactly. The most natural reading is "first incident of its category in the year". If so, there are 163 distinct categories in 653 incidents. The paper never states the number of categories. Figure 3 ("Distribution of incident category frequency", p. 678) could not be recovered.
  - "New" is new by label, and labels are free keywords written by engineers. Two labels for the same cause would inflate this number. Not discussed.
  - Examples: Incident 1 (AuthCertIssue, severity 1), Incident 6 (MaliciousAttack, never seen before), Incident 5 (first time spammers abused the system) (p. 679).

### 4. RCACopilot (pp. 679-683)

Two stages (Figure 4, p. 680): diagnostic information collection, then root-cause prediction.

**4.1 Diagnostic information collection stage (pp. 679-680)**

- One handler per alert type. Incidents with the same alert type have similar symptoms but can have different root causes (p. 679).
- A handler is a decision-tree-like workflow built by hand by engineers. Handlers are versioned in a database and can be edited (p. 679).
- Three action types (p. 679-680):
  - Scope switching: change the scope of data collection, for example from forest to machine.
  - Query: query a data source or run an internal script; output is a key-value table or an enum that picks the next node. Example: a "Known issue?" node queries a database using the alert message.
  - Mitigation: suggested steps such as "restart service" or "engage other teams". Handlers do not always give a mitigation.
- 4.1.3: Figure 6 example. Error log and stack trace alone were not enough. Adding socket metrics showed UDP socket exhaustion (total UDP socket count 15276, 14923 of them from Transport.exe) (p. 680-681).
- For new incidents the handler still runs common checks (provisioning status, thread stacks) (p. 680).

**4.2 LLMs for incident explanation (pp. 680-682)**

- The task is categorization: predict the root-cause category that engineers assign by hand after investigation (p. 680).
- 4.2.1 Embedding (p. 681): FastText, trained on their own historical incidents. Reasons given: efficient, not sensitive to input length, dense vectors, easy Euclidean distance. They say a large pre-trained model as embedder is "costly and inefficient".
- 4.2.2 Nearest neighbor search (p. 681-682). The formula is garbled in the extracted text. My reading:
  - Distance(a, b) = ||a - b||_2 (Euclidean distance between incident vectors)
  - Similarity(a, b) = 1 / (1 + Distance(a, b)) * e^(-alpha * |T(a) - T(b)|)
  - T(x) is "the date of incident x". The time unit (days?) is not stated.
  - The time term comes from Insight 2: older incidents count less.
  - They "select the top K incidents from different categories as demonstrations". So the K examples each have a different category label.
  - alpha = 0.3 and K = 5, chosen "through empirical evaluation" (p. 682).
  - What alpha = 0.3 means, if T is in days (my calculation, not in the paper): the weight is about 0.74 after 1 day, 0.12 after 7 days, 0.05 after 10 days, 0.0025 after 20 days. So the memory is in practice only one to two weeks deep. An old precedent can only win if its text distance is very much smaller.
  - The formula uses the absolute time difference. Nothing in the paper says retrieval is limited to incidents that happened before the query incident.
- 4.2.3 Summary (p. 682): raw diagnostic information can exceed 2000 tokens. The LLM first summarizes it to "about 120 words, no more than 140 words" (prompt in Figure 7). The Figure 8 example is 113 tokens. Tokens counted with tiktoken.
- 4.2.4 Prediction prompt (p. 682):
  - Embedding and neighbor search use the ORIGINAL incident information. The prompt uses the SUMMARIZED information of the retrieved incidents.
  - Prompt (Figure 9): the new incident's summary, then options. Option A is always "Unseen incident". Options B, C, ... are summaries of retrieved incidents, each ending with its category label (for example "category: HubPortExhaustion").
  - The LLM is asked to "select the incident information that is most likely to have the same root cause and give your explanation (just give one answer). If not, please select the first item 'Unseen incident'".
  - So the past incidents are used as multiple-choice answers, not as background context. The predicted category is the label of the chosen past incident. The abstain option is built in.
  - They call this few-shot chain-of-thought. In practice it is a pick-one-of-K classification with an explanation.

**4.3 Implementation (p. 682-683)**

- 58,286 lines of code: 56,129 C# and 2,157 Python (p. 682).
- Handlers are built in a web GUI (Figure 10, p. 683).

### 5. Evaluation (pp. 683-685)

- Three questions: effectiveness and efficiency; contribution of components; fitness for production and trustworthiness (p. 683).
- Hardware: Intel Core i7-9700, 32 GB RAM, Windows 11 Enterprise (p. 683).

**5.1 Target system and dataset (p. 683)**

- Transport: Microsoft's global email service; about 150 billion messages a day.
- 653 incidents over one year, labelled with root-cause categories by experienced engineers. This is the ground truth.
- Split: train 75%, test 25%. The paper does not say whether the split is random or by time. 25% of 653 is about 163 test incidents (my arithmetic; the paper gives no count).
- Models: GPT-3.5-turbo and GPT-4 (8K tokens). GPT-4 is the default.

**5.2 Compared approaches (p. 683-684)**

- XGBoost, FastText classifier, fine-tuned GPT-3.5 (temperature 0, raw diagnostic information, no prompt design).
- GPT-4 Prompt: predicts the category from the summary only. "Its prompt only contains the incident being predicted, so there is no historical incident information as demonstrations" (p. 684).
- GPT-4 Embed.: same as RCACopilot but with GPT embeddings instead of FastText (p. 684).

**5.3 Effectiveness and efficiency (p. 684)**

- Table 2 results: see "Tables and figures explained".
- Authors' explanation for weak baselines: categories have a long-tail distribution, and trained models need much more data (p. 684).
- New categories: when the incident is unseen, RCACopilot can "generate a new category keyword". One example only: Incident 8 was predicted as "I/O Bottleneck"; engineers later labelled it "DiskFull". The authors say the two "align closely" (p. 684). No count of how often the generated label was acceptable.

**5.4 Comparison analysis / ablations (pp. 684-685)**

- Prompt context ablation (Table 3): diagnostic information alone beats alert info and action output. Mixing sources makes it worse. The authors conclude "an excess of information can negatively impact the LLM's prediction performance" (p. 685).
- Summarization: +0.077 Micro-F1 and +0.023 Macro-F1 over non-summarized diagnostic information (p. 685).
- Few-shot CoT / history: GPT-4 Prompt, with no samples, gets 0.026 / 0.004 (p. 685).
- K and alpha (Figure 12a, 12b): best is K = 5 and alpha = 0.3. "more samples in the CoT reasoning do not always incur an improvement", and "the value of the alpha plays an important role" (p. 685). The text gives no F1 numbers for any other K or alpha. The figure could not be recovered.

**5.5 Deployment status and scale (p. 685)**

- Collection module: over 30 teams, over four years.
- Table 4: top 10 teams by enabled handlers. Average handler run time ranges from 15 to 841 seconds according to the text (p. 685). The table itself shows a minimum of 22 seconds (Team 10). This does not match. See "To verify".
- "The root cause prediction module has also been rolled out in the Transport service" (p. 685).
- Feedback through notification emails: "most OCEs expressed satisfaction". No numbers, no survey design (p. 685).

**5.6 Trustworthiness (p. 685)**

- Each experiment was run three rounds. In each round Micro-F1 was "consistently above 0.70" and Macro-F1 "above 0.50". No mean, no standard deviation, no per-round values.

### 6. Discussion (pp. 685-686)

- Only OpenAI GPT models were tried.
- The prediction module was evaluated only on Transport. Evaluation across other services is future work (p. 686).
- Results depend on the quality of the human category labels (p. 686).
- A handler fires with "an accuracy rate of 100%" when one exists for the alert type. The system cannot help if monitors miss the incident or no handler exists (p. 686).
- LLM instability can cause variation across rounds. Two authors checked the code (p. 686).

### 7. Related Work (p. 686)

- Prior RCA work uses metrics, logs, or traces one at a time; this system combines them with an LLM.
- LLM work in software engineering: T5 fine-tuning for code tasks, LANCE, VulRepair, Ahmed et al. [1] for root cause and mitigation recommendation.
- No discussion of earlier incident-retrieval or similar-incident-linking work.

### 8. Conclusion (p. 686)

- Restates the two stages and the claim of better efficiency and accuracy. Nothing new.

### Appendices

- None. References are on pp. 686-688.

## Tables and figures explained

**Table 1 (p. 678): ten example incidents.** Columns: number, severity, scope, category, occurrences, symptom, cause. Occurrence counts: AuthCertIssue 3, HubPortExhaustion 27, DeliveryHang 6, CodeRegression 15, CertForBogusTenants 11, MaliciousAttack 2, UseRouteResolution 9, FullDisk 2, InvalidJournaling 11, DispatcherTaskCancelled 22. Meaning: even the hand-picked examples show a long tail, from 2 to 27 occurrences in a year. Several categories the text calls "never encountered before" still have 2 or 3 occurrences, so "new" means the first occurrence of a category, not a category that appears once.

**Table 2 (p. 684): effectiveness of methods.**

| Method | Micro-F1 | Macro-F1 | Train (s) | Infer (s) |
| --- | --- | --- | --- | --- |
| FastText | 0.076 | 0.004 | 10.592 | 0.524 |
| XGBoost | 0.022 | 0.009 | 11.581 | 1.211 |
| Fine-tune GPT | 0.103 | 0.144 | 3192 | 4.262 |
| GPT-4 Prompt | 0.026 | 0.004 | - | 3.251 |
| GPT-4 Embed. | 0.257 | 0.122 | 1925 | 3.522 |
| RCACopilot (GPT-3.5) | 0.761 | 0.505 | 10.562 | 4.221 |
| RCACopilot (GPT-4) | 0.766 | 0.533 | 10.562 | 4.205 |

What the numbers mean:
- Micro-F1 counts every test incident equally, so it is close to plain accuracy. 0.766 means about three of four test incidents got the right category.
- Macro-F1 averages over categories, so rare categories count as much as frequent ones. 0.533 is far below 0.766. The system is much weaker on rare categories. Frequent, recurring categories carry the headline.
- GPT-3.5 vs GPT-4: 0.761 vs 0.766. The LLM barely matters. The retrieved candidates do the work.
- GPT-4 Prompt (no history) at 0.026: almost always wrong. But this is not a clean test of "memory helps". With no examples the model never sees the label vocabulary (names like "HubPortExhaustion"), so it cannot produce the exact label. The paper does not say how a free-text label was matched to the ground truth.
- GPT-4 Embed. at 0.257: swapping only the embedder from FastText to GPT embeddings loses 0.509 Micro-F1. That is a huge drop for one component, and the paper gives no real explanation. It means the result is very sensitive to retrieval quality. It also raises the question of whether the FastText setup was tuned and the other was not.
- The classic baselines are close to zero (0.022 to 0.103). That is unusually low for a classifier with about 490 training examples, and suggests either very many classes or weakly tuned baselines.
- "Train" time of 10.562 s for RCACopilot is presumably FastText training. Inference is about 4.2 s per incident, which is LLM call time.

**Table 3 (p. 685): prompt context ablation (GPT-4).**

| AlertInfo | DiagnosticInfo | ActionOutput | Micro-F1 | Macro-F1 |
| --- | --- | --- | --- | --- |
| | yes | | 0.689 | 0.510 |
| | yes (summarized) | | 0.766 | 0.533 |
| yes | | | 0.379 | 0.245 |
| yes | yes | | 0.525 | 0.511 |
| yes | | yes | 0.431 | 0.247 |
| | yes | yes | 0.501 | 0.449 |
| yes | yes | yes | 0.440 | 0.349 |

What the numbers mean:
- Alert info alone gives 0.379. So the alert type by itself already predicts the category for more than a third of incidents.
- Adding more sources to diagnostic information lowers Micro-F1 from 0.689 to 0.525 (with alert info) or 0.501 (with action output), and to 0.440 with all three. More context hurt here. This is direct evidence for our "when does added context hurt" framing.
- Summarizing gives +0.077 Micro-F1 (0.689 to 0.766).
- The column positions of the check marks are inferred from the garbled text layout. See "To verify".

**Table 4 (p. 685): top 10 teams using the collection module.** Average handler execution time (s) / enabled handlers: Team 1 841 / 213; Team 2 378 / 204; Team 3 106 / 88; Team 4 449 / 42; Team 5 136 / 41; Team 6 91 / 34; Team 7 449 / 32; Team 8 255 / 32; Team 9 323 / 31; Team 10 22 / 18. Meaning: this is a usage table for the data collection part only. It says nothing about accuracy or about the LLM part.

**Figure 2 (p. 677):** recurring incidents proportion vs time interval. Source of the 93.80% within 20 days number. Content not recoverable.

**Figure 3 (p. 678):** distribution of incident category frequency. Source of the 24.96% number and the long-tail claim. Content not recoverable.

**Figure 4 (p. 680):** architecture. **Figure 5 (p. 681):** an example handler for "too many messages stuck in the delivery queue". Both not recoverable beyond the caption and the text description.

**Figure 6 (p. 681):** raw diagnostic information for hub port exhaustion (probe log, exception, UDP socket counts). **Figure 7 (p. 682):** the summary prompt. **Figure 8 (p. 682):** the summary. **Figure 9 (p. 682):** the prediction prompt with option A "Unseen incident". **Figure 11 (p. 684):** explanation for the "I/O Bottleneck" prediction. These are text and were read.

**Figure 12a/12b (p. 684):** Micro-F1 and Macro-F1 for different K and alpha. This is the only evidence for the time decay. Values not recoverable.

## Key findings to cite (with page numbers)

- 93.80% of recurring incidents reappear within 20 days, in one year of incidents from one Microsoft email service (p. 678).
- Incidents with a new root-cause category are 24.96% (163 of 653) of all incidents (p. 679).
- One category recurred 11 times in 15 days; another 22 times within a week (p. 678).
- Dataset: 653 incidents, one year, one service (Transport), hand-labelled, 75/25 split (p. 683).
- RCACopilot (GPT-4): Micro-F1 0.766, Macro-F1 0.533; with GPT-3.5: 0.761 / 0.505 (p. 684).
- Without retrieved historical incidents (GPT-4 Prompt): 0.026 / 0.004 (p. 684, p. 685).
- With GPT embeddings instead of FastText: 0.257 / 0.122 (p. 684).
- Retrieval: FastText embedding, Euclidean distance, exponential time decay with alpha = 0.3, top K = 5 from different categories (p. 681-682).
- Summarization adds 0.077 Micro-F1 and 0.023 Macro-F1 (p. 685).
- Adding alert info and action output to diagnostic information lowers Micro-F1 to 0.440 (p. 685).
- Inference time 4.205 s per incident (p. 683, p. 684).
- Three rounds per experiment; Micro-F1 above 0.70 and Macro-F1 above 0.50 in each (p. 685).
- Collection module deployed in over 30 teams for over four years (p. 685); prediction module deployed for "several months" in one team (p. 675).

## Quotable sentences

> "We found that most recurring incidents (93.80%) tend to reappear within a brief span of 20 days, as shown in Figure 2." (p. 678)

> "incidents with a new root cause category account for 24.96% (163 among 653) of all incidents." (p. 679)

> "These patterns suggest that by leveraging insights from previous incidents, we could swiftly identify the root cause of new occurrences with the same root cause." (p. 678)

> "Please select the incident information that is most likely to have the same root cause and give your explanation (just give one answer). If not, please select the first item 'Unseen incident'." (p. 682, Figure 9)

> "This demonstrates that an excess of information can negatively impact the LLM's prediction performance." (p. 685)

> "Note that more samples in the CoT reasoning do not always incur an improvement for RCACopilot" (p. 685)

> "a valuable future work would be to evaluate RCACopilot across different services to gain a more comprehensive understanding of its generalizability and adaptability." (p. 686)

Spaces in these quotes were restored by hand, because the extracted text drops many spaces. Check against the PDF before using them word for word.

## Methodology weaknesses and things glossed over

- Recurrence statistics are not defined. "Recurring", the time interval, and the denominator of 93.80% are never stated — we cannot reuse the number as a precise fact, only as "reported by the authors".
- "New category" depends on free-text labels from engineers — different names for the same cause would count as new. No label-consistency check, no inter-rater agreement.
- No accuracy split for recurring vs new-category incidents — the headline 0.766 mixes easy near-duplicates with hard new cases. The gap between Micro-F1 (0.766) and Macro-F1 (0.533) hints that rare categories do much worse, but it is never broken down.
- No measure of how often "Unseen incident" was chosen, or how often it was right — the abstain option exists in the prompt but is not evaluated. No false-abstain or missed-abstain rates.
- Scoring of new categories is not explained — a generated keyword like "I/O Bottleneck" cannot string-match "DiskFull". The paper does not say if such cases count as correct, or who judged them. One anecdote stands in for an evaluation.
- No measure of misleading history — no analysis of cases where a look-alike past incident with a different root cause pulled the model to the wrong label. Forcing the K candidates to come from different categories means at most one candidate can be right, so 4 of 5 are distractors by design. Their effect is not studied.
- Train/test split method is not stated — if it is random, test incidents have same-category neighbours a few days away in the training set, including later ones. With 93.80% of recurrences inside 20 days, the task becomes near-duplicate matching. The similarity formula uses the absolute time difference and no "past only" rule is stated, so retrieval from the future is possible.
- alpha and K appear to be tuned on the test set — no validation set is mentioned, and Section 5.4 picks the best values from results on the evaluation data.
- The time-decay ablation has no numbers in the text — only Figure 12. There is no stated result for alpha = 0 (no decay), so the benefit of time decay is not quantified in the text.
- The "no history" ablation is confounded — removing the examples also removes the label vocabulary. 0.026 vs 0.766 overstates the value of memory.
- GPT-4 Embed. drop (0.766 to 0.257) is not explained — suggests fragility or unequal tuning.
- Baselines are near zero — suspicious for trained classifiers. Hyperparameters and class count are not reported.
- Variance is not reported — three rounds, only lower bounds given. "Up to 0.766" suggests a best-of-three headline. Temperature for RCACopilot's own GPT calls is not stated.
- One service, one company, private data, no code — nothing can be replicated.
- Deployment claims are mostly about the collection module — the four years and 30 teams are not evidence for the LLM part. User feedback is "most OCEs expressed satisfaction" with no numbers.
- Handlers are hand-built per alert type — cost of building them is not measured. The 100% handler-matching "accuracy" is true by construction.
- Insights and evaluation use the same 653 incidents — the design (time decay) was motivated by statistics from the same data it is tested on.
- Explanations are not evaluated at all — no human rating of explanation quality.

## Open questions the paper leaves

- How much better is accuracy on recurring incidents than on new-category ones? — Yes, we can measure this directly with category or duplicate links on public trackers and on our fault-injection data.
- How often does a useful earlier resolved issue exist at filing time, outside one Microsoft service? — Yes. This is the core measurement of the incident-memory study. Their 75.04% (derived) is the only comparison point.
- How old are useful precedents? Is "within 20 days" true for public projects? — Yes. Their alpha = 0.3 assumes very short memory. Public issue trackers may show much longer gaps, which would make their decay harmful.
- When does a look-alike past incident mislead the model? — Yes. The paper never measures it. Our hard-negative and distractor work fits here (R2.3).
- Can the system abstain correctly when nothing useful exists? — Yes. They have the option in the prompt but no evaluation. We can report abstain precision and recall.
- Does time decay help, and by how much, compared with no decay? — Yes. We can report alpha = 0 against tuned alpha with real numbers.
- Does it generalize across services? — Partly. The authors name this as future work (p. 686).
- How stable are results across runs? — Yes. We can report mean and spread over seeds (R3.1, R3.12).
- Does retrieval help when the memory comes from a different system than the query? — Possibly, with our cross-app data.

## How we can use it

- **Related-work sentence (draft):** RCACopilot retrieves five past incidents with a FastText embedding and a time-decayed similarity, and asks an LLM to pick the one sharing the root cause or to answer "Unseen incident" (Chen et al., 2024). On 653 incidents from one Microsoft service it reports a Micro-F1 of 0.766, but it does not report accuracy separately for recurring and new root causes, and does not measure how often retrieved look-alikes mislead the model.
- **Method to borrow:** the time-decayed similarity as a baseline retrieval scorer (alpha = 0.3, K = 5, one candidate per category); the explicit "Unseen incident" option as a baseline abstention mechanism; the summarize-then-retrieve prompt layout.
- **Compare with our results:** their recurrence figures (93.80% within 20 days; 24.96% new category) against the same statistics computed with clear definitions on public trackers. Their Table 3 result that more context lowered Micro-F1 (0.689 to 0.440) supports our "memory can hurt" claim. Their near-identical GPT-3.5 and GPT-4 results support the view that retrieval, not the LLM, drives the outcome.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (their gaps give us a clear novelty statement: stratified recurring vs new results, measured misleading history, evaluated abstention, public data). R1.5 (this is the incident-level system to compare with; its retrieval scorer is simple enough to re-implement as a baseline, though the handlers and data are private). Also relevant to R3.1 and R3.12 (they report three rounds with no spread; we can do better) and R3.13 (their data is private; ours can be public).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The handlers are fixed, hand-written collection workflows over logs, exception stack traces, thread stacks, and socket metrics (p. 680-681). An LLM agent that chooses which tracing tool to run would replace this hand-built decision tree. The paper gives a production baseline for "fixed collection workflow, LLM only at the end".
- Insight 1 and Figure 6 are a concrete case where logs and stack traces were not enough and a low-level resource metric (UDP socket count per process) gave the root cause (p. 677, p. 681). This is the kind of signal kernel-level tracing exposes.
- Table 3 shows that feeding more telemetry into the prompt lowered accuracy, and that summarizing first helped (p. 685). This is a useful warning for any agent that passes raw trace output to an LLM.
- No kernel tracing, no performance analysis, and no agent loop in this paper.

## To verify

- Full proceedings title for `booktitle` (search hint: "Proceedings of the Nineteenth European Conference on Computer Systems"). Not printed in the paper text. Pages 674-688, DOI, ISBN, and the author list were confirmed from the text (p. 674, page footers).
- Author name spellings and order, read from a text extraction with missing spaces (p. 674). Two different authors are "Xin Gao" and "Xuedong Gao".
- The similarity formula (p. 681). The extraction is garbled. My reading is Similarity = 1 / (1 + Distance) * e^(-alpha |T(a) - T(b)|). Check in the PDF whether the exponential multiplies the whole fraction or sits elsewhere, and whether a time unit is given.
- Figure 2 (p. 677): the curve, the axis units, and whether it defines the time interval.
- Figure 3 (p. 678): the number of categories and whether it shows how "new category" was counted.
- Figure 12a/12b (p. 684): F1 values for each K and alpha, especially alpha = 0 if shown.
- Table 3 (p. 685): which columns the check marks belong to. Rows were assigned from the text layout.
- Table 4 vs text (p. 685): the text says average run time ranges "from 15 seconds to 841 seconds", but the lowest value in the extracted table is 22. Check the PDF.
- Table 2 (p. 684): the Fine-tune GPT row has Micro-F1 0.103 below Macro-F1 0.144, which is unusual. Check the values in the PDF.
- Whether the train/test split is random or by time. Not stated anywhere in the text I read.
- All quotes: spaces were restored by hand.
