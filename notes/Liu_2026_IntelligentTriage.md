# Intelligent Triage: incident triage with LLM-extracted triage rules (Microsoft Azure)

## Citation

- **APA:** Liu, J., Ren, H., Kang, Y., Ma, M., Yang, F., Xu, Y., Gao, X., Zhang, M., Wang, H., Gao, X., Lin, Q., Dang, Y., Rajmohan, S., Zhang, D., Zhang, Q., Bansal, C., & Zhou, Y. (2026). Intelligent Triage: Interpretable incident triage workflow using LLM extracted triage reasoning. In *2026 IEEE/ACM 48th International Conference on Software Engineering (ICSE-SEIP '26)*, April 12-18, 2026, Rio de Janeiro, Brazil. ACM. 12 pages. https://doi.org/10.1145/3786583.3786887
- **In-text:** (Liu et al., 2026)
- **PDF:** `referenced-research-papers/Liu_2026_IntelligentTriage.pdf` (first author's family name is **Liu**; file can be renamed to `Liu_2026_IntelligentTriage`)
- **Version:** published (ACM, CC BY 4.0, ISBN 979-8-4007-2426-8/26/04) (p. 1). Page numbers in these notes are PDF pages 1-12, not proceedings page numbers.
- **Cite key:** liu2026intelligenttriage

Author order was taken from the title block (p. 1) and matches the "ACM Reference Format" line (p. 2). Jianing Liu and Hao Ren are marked as equal contribution; Yu Kang is the corresponding author (p. 1). There are two different "Gao": Xin Gao and Xuedong Gao.

```bibtex
@inproceedings{liu2026intelligenttriage,
  author    = {Liu, Jianing and Ren, Hao and Kang, Yu and Ma, Minghua and Yang, Fangkai and Xu, Yong and Gao, Xin and Zhang, Meng and Wang, Hongbin and Gao, Xuedong and Lin, Qingwei and Dang, Yingnong and Rajmohan, Saravan and Zhang, Dongmei and Zhang, Qi and Bansal, Chetan and Zhou, Yangfan},
  title     = {Intelligent Triage: Interpretable Incident Triage Workflow using LLM Extracted Triage Reasoning},
  booktitle = {2026 IEEE/ACM 48th International Conference on Software Engineering (ICSE-SEIP '26)},
  year      = {2026},
  publisher = {ACM},
  address   = {New York, NY, USA},
  pages     = {},
  numpages  = {12},
  doi       = {10.1145/3786583.3786887}
}
```

`pages` is empty on purpose: the paper only says "12 pages" (p. 2). See "To verify".

## Why it matters for our paper (2-4 lines)

This is a recent industry paper (ICSE-SEIP 2026, Microsoft Azure) that argues against the thing ARISE does: retrieving whole similar past incidents. It says whole past incidents are too coarse and too noisy, and that step-wise "triage rules" extracted from them work better. But its evidence is thin: one confounded comparison with COMET and no direct test of "retrieved incident vs extracted rule". That gap is useful for our framing (a): nobody here measured when retrieved incidents help or hurt. Use in related work, the novelty argument (N.1), and the comparison with incident-level systems (R1.5).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method + industry deployment report |
| Data source | Private Microsoft Azure incident and routing metadata from two production service systems, "System A" and "System B" (p. 7) |
| Scope (country, system, domain) | Microsoft Azure cloud incident management; task is team assignment (triage) |
| Period | One year (p. 7). The year is not stated; the bad-case sample is "data in 2024" (p. 9). Deployed "more than six months" (p. 1) |
| Sample size (N, unit) | "thousands of incidents", "about 70 different teams" (p. 7). No exact N. Test set = most recent 25% of incidents (p. 7) |
| Main method | Offline: an LLM turns each past triage (human-labeled reason + domain info) into step-wise "triage rules". Online: an LLM turns the new incident into "insights", retrieves top-K rules, then a second LLM pass ("rule inspection") picks the team (pp. 4-6) |
| Evaluation (metric, baseline) | ACC@1, ACC@3 (p. 7). Baselines: DeepTriage and its sub-models, DeepCT, COMET (p. 7). Also an engineer satisfaction rating (p. 9) |
| Main finding (one line, with number) | On all data, ACC@1 0.63 vs COMET 0.53, and ACC@3 0.73 vs 0.60 (Table 2, p. 8). No confidence intervals, no repeated runs |

## Section-by-section notes

### Abstract (p. 1)

- Task: incident triage, meaning sending an incident to the team that should handle it. Wrong transfers are costly.
- Position against prior work: earlier methods "primarily seek similar triage solution in the past via machine learning and information retrieval". The claim is that similar end-to-end solutions "don't exist or extremely hard to retrieve", but if you break past solutions into steps, "the step-wise reasoning logic can be reused" (p. 1).
- Second motive is the ecosystem. Upstream tools (diagnosis, data cleaning) need feedback when they cause a wrong triage. Downstream teams need a justification for why the incident was sent to them.
- Solution: break an end-to-end triage solution into a "triage rule" and use rules as the core data unit.
- Claims: deployed "across various services in continuous operation for more than six months in Microsoft Azure"; "accuracy rate 10% higher"; "reduced Time to Mitigation (TTM)" (p. 1).
- Note: the TTM claim has no number anywhere in the paper.

### 1. Introduction (p. 2)

- Motivation: the CrowdStrike outage cost Delta about $500 million [31] (p. 2). Incident flow is detect, triage, diagnose, mitigate.
- Cites an earlier study [7] that incident reassignment rates caused by inaccurate triage range "from 4.11% to 91.58%" (p. 2). This number is from another paper, not measured here.
- What is wrong with earlier RAG/ML triage, in the authors' words: they "package all past faults as reference solutions and use the answers to the faults matched by RAG or machine learning methods as reference answers for new faults. This crude approach can lead to inaccurate characterization and matching" (p. 2).
- Two named bottlenecks (p. 2): (1) "data noise and redundancy caused by packaging the whole data as a reference"; (2) "coarse granularity and inaccurate matching caused by treating a multi-stage fault attribution as a whole".
- Second complaint: earlier methods give "a black-box triage answer without a precise explanation" (p. 2).
- Headline claim: "improves the average accuracy of incident triage by more than 10%" compared with state of the art (p. 2).
- Three contributions (p. 2): the white-box workflow; the finding "through extensive actual cases and our experience" that detailed triage logic is needed instead of triage solutions; case studies on which component causes wrong decisions.
- Note the wording of contribution 2: the evidence for the core claim is "actual cases and our experience", not a measurement.

### 1.1 The Automation of Incident Triage (pp. 2-3)

- Logs, metrics and traces are the data source. Upstream automated tools already produce findings from them, and triage builds on that output (p. 3).
- Challenge 1: integration into the cloud system. They reuse RCACopilot [10], which gives the same interface for triage (p. 3).
- Challenge 2: finding the right team and justifying it. Prior work is deep-learning classification or information retrieval; with LLMs the two "merged" through text embeddings (p. 3).
- They admit earlier methods "can successfully resolve many incidents, especially when the incident has a simple nature" (p. 3). The stated problems are explainability and "accuracy over hard incidents". "Hard incidents" are never defined or measured separately.

### 1.2 Interpretability (p. 3)

- Neural models are black boxes.
- RAG with an LLM can write a justification from the retrieved item, but "it can't justify how a RAG workflow make a triage", because distance between high-dimensional text vectors is hard for a user to interpret (p. 3).
- This is an argument only. Note that Intelligent Triage also retrieves rules by embedding distance (p. 8, "sort the retrieved triage rules by its distance"), so the same criticism applies to its own retrieval step.

### 1.3 The Problem of "Coarse-grain Knowledge" and "Data Redundancy" (pp. 3-4)

This is the core argument against retrieving similar past incidents.

- Concession: "Sometimes a similar past incident can serve as a reusable triage solution" for simple incidents (p. 3).
- "Data Redundancy": each past solution carries too much data (logs, metrics) to be summarized into a solution (p. 3). Noise makes LLMs inefficient and "can also interfere with most of the retrieval algorithms, such as BM25 or text embedding" (p. 4).
- "Coarse-grain Knowledge": a whole triage solution is too coarse, so it is hard to find a reusable one. But decomposed rules can be reused (p. 3).
- Why decomposition is natural: triage is continuous [9]. Early on, the data to find the final team is not available, so incidents are passed to the "most pertinent team" at each stage. The chain of these transfers is the end-to-end logic (p. 3).
- Drift example: an incident with exception E1 went to the network team. After an upgrade E1 is replaced by E2. "We won't be able to find any reusable solutions for E2" (p. 3). So a knowledge base of whole solutions "might not have enough knowledge even for very simple incidents" (p. 3).
- Flaws of auto-generated preliminary diagnosis: it contains much irrelevant data, and diagnosis tools are static so they miss information found elsewhere, such as the incident discussion (p. 4).
- All of this is reasoning and an invented example (E1/E2). There are no numbers: no rate of "no similar incident exists", no rate of "the retrieved incident pointed to the wrong team".
- Naming is not stable: the same problem is called "Coarse-grain Knowledge" (p. 3) and "Knowledge Granularity" (p. 4).

### 2. Approach (p. 4)

- Analogy: a map that is too detailed or too coarse. Second analogy: peeling an onion in advance instead of giving the chef a whole, maybe moldy, onion (p. 4).
- Two parts (Figure 1, p. 4):
  - Offline: takes triage-related diagnosis from automatic diagnosis tools plus domain-specific material fetched from the cloud system. An LLM extracts semi-structured triage rules. This builds the knowledge base.
  - Online: for a new incident, an LLM extracts "insights", these retrieve triage rules, the most relevant rules go through another LLM inspection, and that gives the triage decision. The paper says this runs "iteratively with human in the loop" (p. 4), but the human step is never described.
- Offline and online "sync periodically" (p. 4). The period is not given.

### 2.1 Comprehensive Data-driven Study for Intelligent Triage (pp. 4-5)

- Two data sources drive the design: (1) the workflow's own failures, the "bad case study" (section 3.4); (2) the "data selection study" of which incident fields to use.
- Each field is rated on generality (do most incidents have it) and importance. Table 1 (p. 5) gives the ratings. Ratings are qualitative labels, no counts behind them.
- Example: discussion text is high importance; parent incident is high importance but low generality because it often does not exist early in triage (p. 5).

### 2.2 Triage Rule Knowledge Base Construction (pp. 5-6)

How past solutions become rules:

- One general prompt (Figure 2, p. 5). Input: a "simplified human-labeled triage reason" (the "reference reason") and domain-specific info such as TSGs or config files that map teams to their scopes. Output: a JSON list of `{"summary": <RULE>, "team": <TEAM>}`. One past triage can give several rules, one per step.
- The reference reason exists because the incident management system requires engineers to write a reason for a transfer (p. 5). It is not used directly as a rule because human reasons "tend to over-simplify the triage reasoning, sometimes even leaving out critical observations" (p. 5).
- Domain knowledge: only a table of major cloud components with primary and secondary owning team, fetched from the system configuration file (p. 5). It is not used to route directly because the owning team is not always the responsible team for an incident (p. 5).
- Few-shot examples: one set shared across all monitors, picked from bad cases and checked by domain experts (p. 5).
- Prompt is tuned iteratively: for each prompt version they do a bad-case analysis and re-engineer "until such bad cases go away" (p. 5). It is not said whether the bad cases come from the test split. If they do, the reported accuracy is tuned on test data.
- They say rule extraction "is not as complicated as we expected, when using the latest GPT models" (p. 5).
- Traceability claim: when a downstream team rejects a transfer, the applied rule can be traced back, then the rule's source data, to decide if the fault is in rule extraction or upstream (p. 6).

### 2.3 Triage Rule Application (p. 6)

- 2.3.1 Incident Insights Extraction. Raw incident data looks very different from a refined rule, which hurts retrieval. So the LLM rewrites the incident (raw logs, metrics, discussions) into "insights": a JSON list with `insight_index`, `parent_insight`, `insight` (Figure 3, p. 6). The parent link makes a chain of reasoning steps. The prompt pushes the LLM to bridge gaps between observations. Insights are concatenated and used as the retrieval query. They admit "the best match of retriever isn't always correct" (pp. 6).
- 2.3.2 Domain Knowledge Integrated Retrieval. The design copies how an expert works (p. 6):
  1. Pre-screening with two optional, tunable filters. First by "incident handler"; they use **alert type**. Second by **similarity between the incident behind the rule and the incoming incident**. Their words: "similar to previous methods, coarse-grained similar incident retrieval is easy to do so we filter rules by the similarity between the incidents associated to the rule and the incoming incident" (p. 6).
  2. Retrieve top-K rules.
  3. LLM "rule inspection" (reflection) over the top-K rules plus domain material; it picks the most logically coherent rules and finalizes the team.
- Important for us: the system does not remove similar-incident retrieval. It uses it as a coarse first filter and then retrieves rules inside that set. So the paper's real position is "similar incidents are fine as a coarse filter, not as the final evidence".
- Missing: the value of K, the embedding model, the similarity threshold, the vector store.

### 3. Evaluation (pp. 6-7)

Three research questions: RQ1 ablation; RQ2 bad-case distribution over components; RQ3 sensitivity to time decay, incident type and LLM version, and scalability (pp. 6-7).

### 3.1 Experiment Settings (pp. 7-8)

- Data: "a one-year dataset from two large production service systems in Microsoft Azure" (p. 7). Only internal incident and routing metadata, de-identified, no customer data (p. 7). "thousands of incidents", "about 70 different teams" (p. 7). The most recent 25% is the test set (p. 7), so the split is by time, which is good. Private; no release.
- Metric: ACC@N = share of test cases with the correct team in the top N (Eq. 1-2, p. 7). **A team counts as correct if "it matches any teams transferred in the incident's history, excluding the original owning team"** (p. 7). This is a lenient definition: any team the incident passed through counts, even a team that was itself a wrong hop.
- Baselines (p. 7): DeepTriage (DT) [26], an ensemble of MART, LGBM, Inverted Index (II), LSH and DNN; DeepCT [9], a GRU with attention over discussions; COMET [33], which extracts keywords from historical incidents, fine-tunes FastText, retrieves the N most similar historical incidents and recommends the owning team from them.
- Baseline changes (pp. 7-8): for COMET only the evaluation metric was changed. For the deep-learning baselines the task was changed "from a binary classification to a multi-classification problem" and parameters were re-tuned. "The modification has been confirmed with the authors" (p. 8).
- The text says this is "due to the redefinition of the triage task in 2.3" (p. 8). Section 2.3 does not clearly redefine the task. The redefinition seems to be the lenient "any team in history" target (p. 7).

### 3.2 Overall Performance (p. 8)

- Table 2 (see below). Intelligent Triage is best in every column.
- Authors' explanation for COMET: its result "is comparable to Intelligent Triage workflow because it effectively extracts keyword text from incidents. However, it is also impacted by the coarse granularity of the incident-level problem definition and tends to over-focus on recommending the final owning team. As a result, the recommended owning team often deviates from the team we actually intend" (p. 8).
- Authors' explanation for DeepCT: it relies on discussions of historical incidents, which "are often not closely related to the incoming incidents" (p. 8).
- DeepTriage's small models do poorly on "large amounts of noisy text" (p. 8).
- These explanations are not backed by any analysis. "Often deviates" has no count.

### 3.3 RQ1: Ablation study (p. 8)

- Table 3 (see below). Four cumulative settings: zero-shot prompt; + prompt engineering; + domain knowledge in the prompt; + rule inspection.
- The text for domain knowledge still has placeholders: "ACC@1 and ACC@3 increased by x and y respectively" (p. 8). From Table 3 the values are +0.04 and +0.12.
- The text says rule inspection improves "ACC@1 and ACC@3" (p. 8). Table 3 shows ACC@3 unchanged at 0.73.
- The ablation changes prompts and steps of the rule pipeline only. **There is no setting where the rule knowledge base is replaced by whole past incidents with the rest held fixed.**

### 3.4 RQ2: Bad Cases Study (pp. 8-9)

- Failure taxonomy (p. 8): incorrect rule inspection (valid rules judged irrelevant) and incorrect rule retrieval. Retrieval failures split into insight quality, workflow design (pre-screening or retrieval), and rule quality. Figure 5 (p. 9) shows the method; content not recoverable from text.
- Then grouped into three types said to be general to all RAG workflows: data, LLM model, workflow (p. 9).
- "achieves 63% accuracy overall, meaning there are 37% incidents that we fail" (p. 9). Bad cases were sampled from "data in 2024" (p. 9). Sample size not given.
- Table 4 (p. 9): Data 68%, LLM Model 21%, Workflow 11%.
- Satisfaction study (p. 9): on-call engineers rated each baseline's suggestions. DeepTriage and DeepCT give no explanation; COMET gives an explanation and the most similar historical incident. Table 5: DT 72, DeepCT 84, COMET 91, Intelligent Triage 95.
- Failure source 1, upstream data quality (p. 9): e.g. upgrades add new exceptions that old diagnosis tools miss. The workflow feeds this back to upstream teams. "In an experimental analysis of 450 incidents, our system uncovered two previously unmonitored errors"; one was judged critical and led to monitoring improvements (p. 9). No specific examples because of confidentiality (p. 9).
- Failure source 2, LLM limits (p. 9): diagnoses are long, so GPT can "crash", return a badly formatted result or nothing. Table 6 compares GPT versions.
- Failure source 3, retrieval design (pp. 9-10): pre-screening, matching, rule inspection. These are "complex incidents that are difficult even for experts" (p. 9). The answer offered is observability, not a fix.

### 3.5 RQ3: Sensitivity and Scalability (p. 10)

- Question: does old knowledge hurt, and should rules be scoped to a monitor?
- Scoping rules to a monitor may cut false matches but loses cross-monitor knowledge. Their design lets each incident see the global rule base (p. 10).
- Table 7 (see below): time filters and the alert filter do not help; the unrestricted setting is best (ACC@1 0.63, ACC@3 0.73).
- Authors' reading: the system "can cherry-pick applicable triage logic from incidents that occurred a long time ago and apply it to the latest incident" (p. 10), and can use rules from other monitors (p. 10).
- Scalability (p. 10): APIs let downstream users update domain knowledge, e.g. a renamed team, then the rule base is updated asynchronously. The prompts hold no service-specific knowledge. This is a design argument; no scaling measurement (no load, latency, or number-of-services test).

### 4. Future work (p. 10)

- Goal is end-to-end automatic incident resolution, adding automatic diagnosis and mitigation. This needs plugins that gather incident information. They say breaking solutions into small action units like rules makes this extension natural. Still experimenting; they cite time, resources and "the coding capability of ML models" as limits (p. 10).

### 5. Conclusion (p. 10)

- Repeats the claims. Says "Online evaluation in Microsoft Azure shows that while offering direct justification to its output, Intelligent Triage workflow improves accuracy by 10% compared to SOTA approach" (p. 10). The paper shows no separate online numbers; the only 10-point gap is in the offline Table 2.

### Acknowledgments (p. 10)

- NSFC Project No. 62572127 covers travel, registration and Fudan personnel costs. The first author was a Microsoft intern during the work. Microsoft gave compute and infrastructure.

### References (pp. 11-12)

- 40 entries. Several are duplicates: [21] and [22] are the same paper; [35], [36], [37] are the same paper; [8] and [9] are the same ASE 2019 paper with different years. This suggests the reference list was not carefully checked.

### Threats to validity / limitations

- The paper has no threats-to-validity or limitations section. There are no appendices.

## Tables and figures explained

**Figure 1 (p. 4), Overview of the workflow.** Not recoverable from text. From the prose: an offline rule-extraction part and an online part (insights, pre-screening, rule retrieval, rule inspection).

**Table 1 (p. 5), data fields and their properties.**

| Field | Generality | Importance |
| --- | --- | --- |
| IncidentId | High | High |
| AlertType | High | High |
| Initial Diagnosis | High | High |
| Discussion Text | Medium | High |
| Severity | High | Medium |
| Discussion Time | Medium | High |
| Associated TSG | Low | Medium |
| Parent Incident | Low | High |

Meaning: these are judgment labels, not measurements. They tell which fields feed the prompts. Odd point: the prose says discussion "has a high generality" (p. 5) but the table says Medium.

**Figure 2 (p. 5), rule-generation prompt.** Text recovered; see section 2.2.

**Figure 3 (p. 6), insight-generation prompt.** Text recovered; see section 2.3.1.

**Figure 4 (p. 7), overall example.** Not recoverable from text. This is the only worked example of a rule, so we cannot see what a real rule looks like.

**Table 2 (p. 8), accuracy across systems.** Values are fractions of test incidents (0 to 1). Columns were squeezed together in the text extraction; this is my reading of them.

| Approach | A ACC@1 | A ACC@3 | B ACC@1 | B ACC@3 | ALL ACC@1 | ALL ACC@3 |
| --- | --- | --- | --- | --- | --- | --- |
| DeepCT | 0.47 | 0.70 | 0.33 | 0.50 | 0.44 | 0.48 |
| MART | 0.45 | 0.56 | 0.26 | 0.42 | 0.36 | 0.47 |
| LGBM | 0.30 | 0.67 | 0.23 | 0.46 | 0.26 | 0.52 |
| II | 0.21 | 0.59 | 0.15 | 0.34 | 0.15 | 0.44 |
| SI | 0.21 | 0.51 | 0.11 | 0.19 | 0.16 | 0.26 |
| DNN | 0.34 | 0.75 | 0.21 | 0.46 | 0.29 | 0.53 |
| DT | 0.27 | 0.58 | 0.25 | 0.45 | 0.27 | 0.49 |
| COMET | 0.66 | 0.79 | 0.41 | 0.51 | 0.53 | 0.60 |
| Intelligent Triage | 0.73 | 0.88 | 0.55 | 0.65 | 0.63 | 0.73 |

What it means:
- The "10% higher" claim is 10 percentage points of ACC@1 on ALL (0.63 vs 0.53). In relative terms that is about 19% more correct top-1 answers. ACC@3 gap is 13 points (0.73 vs 0.60).
- The gap over COMET is smaller on the easier System A (7 points ACC@1, 9 points ACC@3) and larger on System B (14 points on both). System B has incidents spread over more teams (p. 8). So the gain from rules is bigger where the task is harder. This fits the paper's story, but with two systems it is two data points.
- Even the best system is wrong on the top answer for 37% of incidents overall and 45% on System B. And this is under a lenient "any team in the transfer history" target.
- COMET, the retrieve-similar-incidents baseline, is far ahead of all classifiers (0.53 vs 0.44 for the next best on ALL ACC@1). So in this data, retrieving similar incidents beats classification. The paper does not stress this.
- Problem 1: for DeepCT, ALL ACC@3 is 0.48, which is lower than both System A (0.70) and System B (0.50). A pooled accuracy must lie between the two. So either "ALL" is a separate model trained on merged data (not said), or a number is wrong.
- Problem 2: "SI" is not defined. The DeepTriage sub-models listed in the text are MART, LGBM, II, LSH and DNN (p. 7). SI may be the LSH/similarity model, but the paper does not say.
- Problem 3: DT (the ensemble) scores below its own sub-model MART on ACC@1 (0.27 vs 0.36 on ALL). Not explained.
- No confidence intervals, no number of runs, no test-set size. With "thousands" of incidents and a 25% test split the test set may be a few hundred to a few thousand cases; a 4-5 point gap could be within noise at the low end.

**Table 3 (p. 8), ablation.** Cumulative; all on the full data, as row 4 equals the ALL column of Table 2.

| # | Prompt engineering | Domain knowledge | Rule inspection | ACC@1 | ACC@3 |
| --- | --- | --- | --- | --- | --- |
| 1 | - | - | - | 0.31 | 0.45 |
| 2 | yes | - | - | 0.54 | 0.61 |
| 3 | yes | yes | - | 0.58 | 0.73 |
| 4 | yes | yes | yes | 0.63 | 0.73 |

What it means:
- The biggest step by far is prompt engineering: +23 points ACC@1 (0.31 to 0.54). Domain knowledge adds +4 ACC@1 and +12 ACC@3. Rule inspection adds +5 ACC@1 and 0 ACC@3 (it only re-orders the top 3).
- **Rules with a zero-shot prompt (0.31 ACC@1) are much worse than COMET's similar-incident retrieval (0.53).** Rules with tuned prompts but no domain knowledge (0.54) are about equal to COMET (0.53). The win over COMET only appears after adding the team-ownership table and the LLM inspection step. So the gain cannot be credited to "rules instead of incidents" alone. It may come from domain knowledge and an extra GPT-4 pass, which COMET does not get.
- Since prompts were tuned by looking at bad cases (p. 5), row 2's large gain may partly be fitting to the evaluation data.

**Figure 5 (p. 9), bad case study overview.** Not recoverable from text.

**Table 4 (p. 9), bad case distribution.** Data 68%, LLM Model 21%, Workflow 11%.
- Meaning: two thirds of failures are blamed on input quality (bad or missing upstream diagnosis, weak rule or insight data), not on retrieval design. Only 11% are blamed on retrieval. But "data" here includes "data quality problem of rule and insight" (p. 9), so a bad extracted rule counts as a data problem. The boundary with "LLM model" (extraction of rule and insight) is blurry. Number of cases, who labeled them, and agreement are not given.

**Table 5 (p. 9), satisfaction rating.** DT 72, DeepCT 84, COMET 91, Intelligent Triage 95.
- Meaning: engineers preferred rules over COMET's "explanation + most similar historical incident" by 4 points. This is the only human comparison of a retrieved similar incident against extracted rules. It is weak evidence: the scale, the number of engineers, the number of incidents, blinding, and variance are all missing. The rating mixes accuracy and justification quality (p. 9), so the 4 points may just reflect the higher accuracy. Also strange: DT and DeepCT give no explanation at all yet score 72 and 84.

**Table 6 (p. 9), GPT version.**

| | GPT-3.5 | GPT-4-32k | GPT-4-128k |
| --- | --- | --- | --- |
| Formatting success rate | 0.94 | 0.95 | 0.98 |
| Accuracy in System A | 0.63 | 0.72 | 0.73 |

- Meaning: the model matters as much as the method. Moving from GPT-3.5 to GPT-4 gives +9 to +10 points on System A, about the same size as the whole gain over COMET. With GPT-3.5 the system (0.63) is below COMET on System A (0.66, Table 2). The accuracy is presumably ACC@1, since 0.73 matches Table 2; the table does not say. 2-6% of LLM calls return unusable output; what happens to those incidents is not said.

**Table 7 (p. 10), time filter and alert filter.** Column layout was hard to read in the text; this is my reading.

| # | Time filter | Alert filter | ACC@1 | ACC@3 |
| --- | --- | --- | --- | --- |
| 1 | 3 | yes | 0.60 | 0.72 |
| 2 | 6 | yes | 0.59 | 0.69 |
| 3 | none | yes | 0.60 | 0.70 |
| 4 | 3 | no | 0.59 | 0.70 |
| 5 | 6 | no | 0.58 | 0.69 |
| 6 | none | no | 0.63 | 0.73 |

- The unit of "3" and "6" is not stated (probably months).
- Meaning: limiting rules to recent ones or to the same alert type does not help. Unrestricted is best by 3-5 points ACC@1. The authors read this as "old rules stay useful".
- But it conflicts with the design in section 2.3.2, where alert-type pre-screening is a named component (p. 6). Here turning it on costs 3 points ACC@1 (row 3 vs row 6). The paper does not comment on this.
- It also sits oddly with the E1-to-E2 drift story of section 1.3. If old knowledge goes stale, a time filter should help. It does not. So either rules resist drift (the authors' reading) or the drift problem is small in this data.
- The pattern is not monotonic (3 is equal or better than 6, none is best without the alert filter but not with it). Differences of 1-2 points with no error bars are likely noise.

## Key findings to cite (with page numbers)

- Position: prior methods retrieve similar past triage solutions; the authors claim similar end-to-end solutions "don't exist or extremely hard to retrieve" while step-wise logic can be reused (p. 1).
- Stated causes of error in retrieval-based triage: noise and redundancy from using whole incident data as the reference, and coarse granularity from treating multi-stage attribution as one unit (p. 2).
- Concession: for simple incidents "a similar past incident can serve as a reusable triage solution" (p. 3).
- Data: one year, two Azure production systems, thousands of incidents, about 70 teams, latest 25% as test (p. 7). Private.
- Overall: ACC@1 0.63 and ACC@3 0.73, against COMET 0.53 and 0.60 (Table 2, p. 8).
- System A: 0.73 vs 0.66 ACC@1. System B: 0.55 vs 0.41 ACC@1 (Table 2, p. 8).
- Ablation: zero-shot rules 0.31 ACC@1; + prompt engineering 0.54; + domain knowledge 0.58; + rule inspection 0.63 (Table 3, p. 8).
- Failures: 68% data, 21% LLM model, 11% workflow (Table 4, p. 9).
- Satisfaction: COMET 91 vs Intelligent Triage 95 (Table 5, p. 9).
- GPT version: System A accuracy 0.63 (GPT-3.5), 0.72 (GPT-4-32k), 0.73 (GPT-4-128k); formatting success 0.94, 0.95, 0.98 (Table 6, p. 9).
- Restricting rules by time or alert type does not improve accuracy; unrestricted is best at 0.63 / 0.73 (Table 7, p. 10).
- In 450 incidents the system surfaced two errors not covered by upstream monitors; one was judged critical (p. 9).
- Deployment: more than six months in Azure across various services (p. 1).
- Reassignment rates from prior work [7]: 4.11% to 91.58% (p. 2).

## Quotable sentences

Spaces were lost in the text extraction; I restored them. Check wording against the PDF before quoting.

> "In prior works, similar end-to-end solutions don't exist or extremely hard to retrieve, yet when we break down past solutions, the step-wise reasoning logic can be reused." (p. 1)

> "previous automation attempts aim to package all past faults as reference solutions and use the answers to the faults matched by RAG or machine learning methods as reference answers for new faults. This crude approach can lead to inaccurate characterization and matching, thus reducing the accuracy of the reference." (p. 2)

> "As systems are constantly evolving and known issues are being fixed, even for simple incidents, reusable solutions can hardly exist." (p. 3)

> "For information retrieval, the noise can also interfere with most of the retrieval algorithms, such as BM25 or text embedding" (p. 4)

> "it is also impacted by the coarse granularity of the incident-level problem definition and tends to over-focus on recommending the final owning team." (p. 8, about COMET)

> "similar to previous methods, coarse-grained similar incident retrieval is easy to do so we filter rules by the similarity between the incidents associated to the rule and the incoming incident." (p. 6)

## Methodology weaknesses and things glossed over

- No controlled test of the central claim — The claim is "rules beat whole past incidents". The only comparison is with COMET, which differs in many things at once: FastText keywords vs GPT-4, no domain knowledge vs an ownership table, no inspection step vs an LLM re-check, no human-labeled reference reasons vs using them. No run keeps the LLM, domain knowledge and inspection fixed and swaps only the knowledge unit.
- The ablation points the other way — Rules alone reach 0.31 (zero-shot) or 0.54 (tuned prompt) ACC@1 against COMET's 0.53 (pp. 8). The lead comes after domain knowledge and inspection are added. The paper does not discuss this.
- No evidence that similar-incident retrieval misleads — The harm is argued with an invented example (E1/E2, p. 3) and "our experience" (p. 2). There is no count of how often the nearest past incident had a different team, and no analysis of COMET's errors.
- No uncertainty at all — No confidence intervals, no repeated LLM runs, no significance tests, no test-set size. LLM outputs are not deterministic, and 2-6% of calls fail formatting (p. 9).
- Lenient and changed metric — Any team in the transfer history counts as correct (p. 7). Baselines were re-fitted to this new target (p. 8). Results cannot be compared with the numbers in the original baseline papers.
- Possible tuning on test data — Prompts and few-shot examples were refined from bad cases "until such bad cases go away" (p. 5). The paper does not say these cases are outside the test split.
- Inconsistent numbers and text — DeepCT's ALL ACC@3 (0.48) is below both systems (p. 8). The ablation text has "increased by x and y" placeholders (p. 8). The text claims rule inspection raises ACC@3, but it stays 0.73 (p. 8). "SI" is undefined (p. 8). Duplicate references (pp. 11-12).
- Online claims without numbers — "reduced TTM" (p. 1) and "online evaluation ... improves accuracy by 10%" (p. 10) have no supporting online data, no before/after, no A/B test.
- Satisfaction study is not described — No scale, raters, sample, blinding or variance (p. 9).
- Bad-case study is not described — No sample size, no labeling procedure, overlapping categories (p. 9).
- No cost reported — Each incident needs at least two LLM calls (insights, inspection) plus offline extraction for every past incident. No tokens, latency, or money. Baselines like COMET are far cheaper.
- Missing settings — K, embedding model, similarity thresholds, few-shot examples, sync period, exact GPT version used for the headline numbers.
- Depends on human-written transfer reasons — Rule extraction needs the "reference reason" that this company's incident system forces engineers to write (p. 5). Sites without this field cannot copy the method directly. Text-only corpora like Jira may or may not have an equivalent.
- Own design contradicts own result — Alert-type pre-screening is presented as a component (p. 6) but lowers accuracy in Table 7 (p. 10).
- "Human in the loop" online step is mentioned (p. 4) but never explained or evaluated.
- No limitations or threats section; private data; nothing released. Not replicable.

## Open questions the paper leaves

- With the same LLM, same domain knowledge and same inspection step, do extracted rules beat retrieved whole incidents? — Not tested here. We can test this on public benchmarks with fault ground truth. This is close to our framing (a).
- How often does the most similar past incident point to the wrong team or cause, and under what conditions (system drift, hard incidents, noisy text)? — The paper asserts it and gives no rate. Our "help vs hurt" study would give the first numbers.
- Does the gain hold on hard incidents specifically? — "Hard" is the stated target (p. 3) but results are not split by difficulty. The A vs B split hints at it. We can split by fault type or by retrieval-distance.
- Do old memories go stale? — Table 7 says a time filter does not help, against the paper's own drift argument. We could test memory age directly.
- Is the 4-point satisfaction edge over COMET about the explanation or about accuracy? — Not separable here. Relevant to our human-judgment comments (R1.1, R1.10).
- What is the cost per incident, and is the accuracy gain worth it against a cheap retriever? — Open; links to our cost comment (R2.7).
- How stable are extracted rules across LLM runs? — Open; links to R3.1, R3.12.
- Does any of this move from triage (team assignment) to RCA? — The paper only does team assignment and lists diagnosis as future work (p. 10). Our downstream task is RCA.

## How we can use it

- **Related-work sentence (draft):** "Liu et al. (2026) argue that retrieving whole past incidents gives coarse and noisy references, and instead extract step-wise triage rules from past incidents with an LLM; on private Azure data they report ACC@1 of 0.63 against 0.53 for the incident-retrieval baseline COMET. However, the comparison changes the model, the domain knowledge and the knowledge unit at the same time, and the paper does not measure how often a retrieved incident misleads."
- **Method to borrow:**
  - The idea of an intermediate query form ("insights" with parent links) to close the gap between raw telemetry and the stored memory (p. 6).
  - The three-way failure split (data / LLM / workflow) for our error analysis (p. 9), but with clear definitions and counts.
  - Filter ablations by memory age and by alert type (Table 7) as a template for "when does memory help" conditions.
  - The LLM inspection pass over top-K items as a baseline arm: retrieved incidents with and without an inspection step.
- **Compare with our results:** Not directly comparable. Their task is team assignment with ACC@1/ACC@3 on private data and a lenient target. We can compare shapes only: retrieval of similar incidents (COMET) beats classifiers here, and extra LLM steps add 4-5 points each.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): this paper shows the field now claims "whole-incident retrieval is flawed" with no measurement. A study that measures when retrieved incidents help or hurt fills a stated but untested gap.
  - R1.5 (incident-level systems): this is a current incident-level system to cite and position against. A "rules extracted from past incidents" arm would be a fair incident-level comparator, if we add it.
  - Also touches R1.1/R1.10 (its satisfaction rating is an example of an under-specified human study we should not copy), R2.7 (no cost reported), R3.1/R3.12 (no repeated runs), R3.13 (not replicable).

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

Weak link only. The system reads logs, metrics and discussions through upstream diagnosis tools and has an LLM turn them into "insights" (p. 6); it does no tracing or performance analysis itself. One point carries over: 68% of failures are blamed on upstream data quality (Table 4, p. 9), and stale monitors missed new exceptions (p. 9). For an LLM agent working on traces and metrics this means the quality and coverage of the collected telemetry limits the result more than the retrieval design does.

## To verify

- Exact table values against the PDF. Table 2 and Table 7 columns were squeezed in the text extraction; my column split should be checked, especially DeepCT's ALL ACC@3 = 0.48 and which rows of Table 7 have the alert filter on.
- Figures 1, 4 and 5 could not be read (text extraction drops figures). Figure 4 is the only worked example of a real triage rule.
- Proceedings page range: not in the paper ("12 pages" only). BibTeX `pages` left empty.
- Publisher wording: the copyright block says ACM and the reference format says "IEEE/ACM 48th International Conference on Software Engineering (ICSE-SEIP '26)". Check the ACM DL entry for the exact proceedings title.
- Quotes: spaces were restored by hand; check wording against the PDF.
- Unit of the "3" and "6" time filters in Table 7 (probably months; not stated in the text).
- What "SI" in Table 2 stands for.
- Whether the accuracy row of Table 6 is ACC@1 (it matches Table 2's 0.73 for System A).
- The calendar year of the one-year dataset (only "data in 2024" for the bad-case sample, p. 9).
