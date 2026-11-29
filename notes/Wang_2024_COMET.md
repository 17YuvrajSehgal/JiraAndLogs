# COMET: LLM keyword extraction from logs + similar-incident recall for team assignment

## Citation

- **APA:** Wang, Z., Li, J., Ma, M., Li, Z., Kang, Y., Zhang, C., Bansal, C., Chintalapati, M., Rajmohan, S., Lin, Q., Zhang, D., Pei, C., & Xie, G. (2024). Large language models can provide accurate and interpretable incident triage. In *2024 IEEE 35th International Symposium on Software Reliability Engineering (ISSRE)* (pp. 523-534). IEEE. https://doi.org/10.1109/ISSRE62328.2024.00056
- **In-text:** (Wang et al., 2024)
- **PDF:** `referenced-research-papers/Wang_2024_COMET.pdf`
- **Version:** published (IEEE Xplore copy, page numbers 523-534 printed on the pages). Notes below use the paper's own page numbers, with the PDF page in brackets where helpful (PDF p. 1 = p. 523).
- **Cite key:** wang2024comet

```bibtex
@inproceedings{wang2024comet,
  author    = {Wang, Zexin and Li, Jianhui and Ma, Minghua and Li, Ze and Kang, Yu and Zhang, Chaoyun and Bansal, Chetan and Chintalapati, Murali and Rajmohan, Saravan and Lin, Qingwei and Zhang, Dongmei and Pei, Changhua and Xie, Gaogang},
  title     = {Large Language Models Can Provide Accurate and Interpretable Incident Triage},
  booktitle = {2024 IEEE 35th International Symposium on Software Reliability Engineering (ISSRE)},
  year      = {2024},
  pages     = {523--534},
  publisher = {IEEE},
  doi       = {10.1109/ISSRE62328.2024.00056}
}
```

Author list, title, venue, DOI and pages were all read from the paper itself (p. 523 header and footer, p. 534 last page number). Conference month and city are not printed in the text, so they are left out.

## Why it matters for our paper (2-4 lines)

Reviewer R1 named COMET as an incident-level system we must compare with (R1.5). COMET is the closest of the four to our idea in one respect: it predicts by recalling similar historical incidents and it shows those incidents to the engineer. But its task is team assignment, its data is private Microsoft data, and it never measures whether the shown incidents are relevant or useful. We use it in related work and in the task-and-capability comparison table, not as an experimental baseline.

## At a glance

| Item | Detail |
| --- | --- |
| Type | method + industrial deployment report |
| Data source | Private. Incidents from two Microsoft cloud services that provide virtual machines (p. 524, p. 531) |
| Scope (country, system, domain) | Microsoft, two large VM-provisioning services ("System A" and "System B"), incident triage = team assignment |
| Period | One year of incidents for the offline study (p. 524, p. 531). One month of incidents for the online evaluation (p. 530). Deployed "over six months" (p. 523). No calendar dates given |
| Sample size (N, unit) | "thousands of incidents", "over 70 distinct teams" (p. 531). No exact counts. Test set = most recent 25% of incidents (p. 531) |
| Main method | Rule-based log filtering (AutoExtractor -> "TrimmedLogs") -> LLM keyword extraction with domain-knowledge prompt -> fine-tuned FastText embedding of keywords + title -> nearest historical incidents via Faiss -> their teams are the prediction (pp. 526-529) |
| Evaluation (metric, baseline) | ACC@1 and ACC@5 of team prediction. Baselines: DeepCT, DeepTriage and its five sub-models (MART, LGBM, II, SI, DNN). Online baseline: the existing rule-based decision tree (pp. 530-531) |
| Main finding (one line, with number) | Offline, all incidents: COMET(GPT-4) ACC@1 0.65 / ACC@5 0.82 vs DeepCT 0.56 / 0.74 (Table V, p. 531). Online: ACC@1 0.61 vs 0.47 for rules, TTM -35% (Table IV, p. 530) |

## Section-by-section notes

### Abstract (p. 523)

- Triage here means "assigns incidents to dedicated teams for resolution" (p. 523). It is not severity ranking and not root-cause analysis.
- Stated problem: rule-based triage needs constant rule updates. Text-based classifiers and clustering suffer from too much noisy text.
- COMET = AutoExtractor (drops non-critical logs) + LLM keyword extraction with domain knowledge.
- Deployment claim: "multiple cloud services within Microsoft, where it has operated continuously for over six months" (p. 523). The body says two services (p. 524).
- No numbers in the abstract. Only "enhanced accuracy and reduced Time to Mitigation (TTM)".

### I. Introduction (pp. 523-524)

- Fig. 1 shows Microsoft's incident flow: monitors report an incident, triage assigns a team, the team mitigates. Current triage is "automated decision trees with predefined rules" (p. 523). A wrong first assignment leads to cross-team discussion and reassignment, which costs time.
- Three challenges the paper sets up:
  1. Which text to use: logs or engineer discussions? Logs are too many and too long. Discussions take time to build up and are noisy (p. 524).
  2. How to pull key points from a large text. Embedding the whole text loses information. LLM summaries add "randomness and irrelevant words, resulting in inconsistent summaries for the same text" (p. 524).
  3. How to add domain knowledge. Example: models drop abbreviations that engineers care about most (p. 524).
- Pipeline summary (p. 524): log template matching, rule filtering to get TrimmedLogs, LLM keywords, fine-tune a pre-trained FastText model, embed incidents. Online: compare the new incident's embedding with historical incidents, retrieve similar ones, "The teams associated with these incidents are then predicted as the final assignment" (p. 524).
- Contributions (p. 524): AutoExtractor; "pioneer using keywords for incident triage"; deployment on two services for six months with "improves accuracy by 30% and reduces the TTM by 35%".
- What "30%" means: it is a relative gain. Online ACC@1 goes from 0.47 to 0.61 (Table IV, p. 530). That is +14 percentage points, or about +30% relative. The paper does not say this itself. Elsewhere it uses "%" to mean percentage points (see Section V), so the units are mixed.

### II. Background: empirical study (pp. 524-526)

One year of data from the same two services (p. 524).

**A. Incident Triage at Microsoft (pp. 524-525)**
- Incidents that need only one triage hop are "no more than 40%" (p. 524, Fig. 2a). So more than 60% are assigned wrongly the first time.
- "12% of incidents exceed" three hops (p. 524).
- "less than 10% of incidents are resolved within a single time unit" (p. 524, Fig. 2b). "50% of incidents are resolved after surpassing 10 time units" (p. 525).
- The "time unit" is never defined. All time results in the paper are in this hidden unit.
- Lesson 1: cutting the number of hops is the main lever for TTM (p. 525).

**B. Textual Information Comparison (p. 525)**
- Argument against discussions (the input of DeepCT): after 1 time unit the average number of discussion entries is only 6. Getting 10 entries takes about 5 time units (Fig. 2c). Early entries are machine-generated. Human entries can be "a few phrases, an image, or a link" (p. 525).
- Argument against raw logs: "millions of log entries produced in just one second" (p. 525, citing their ref [25]); templates keep changing; many entries come from software shared by all teams and carry no team signal.
- Test: run DeepCT with its original input (discussions) and with TrimmedLogs instead. Table I (p. 525): Discussions 0.54 / 0.76, TrimmedLogs 0.57 / 0.78 (ACC@1 / ACC@5).
- Meaning: the gain is 3 points ACC@1 and 2 points ACC@5. This is small, there is no variance or significance test, and it is one model. The real advantage of logs is that they exist at time zero, while discussions need hours to appear. The accuracy gain alone would not carry Lesson 2.
- ACC@N formula (Eq. 1, p. 525): number of test incidents whose correct team is in the top N predicted teams, divided by test size.

**C. Textual Information Compression (p. 526)**
- TrimmedLogs is still "several thousand words" (p. 526). Too long to embed well.
- TF-IDF style keyword picking is rejected because "high word frequency does not necessarily indicate the importance of information"; rare team-specific words matter more (p. 526).
- Table II (p. 526): Keywords 0.65 / 0.82, Summary 0.22 / 0.55.
- Meaning: replacing keywords with an LLM summary, inside the same FastText pipeline, drops ACC@1 by 43 points. This is a very large effect. But the comparison is not neutral. FastText averages word vectors, so it suits short keyword lists and is a poor fit for full sentences. A sentence encoder on the summaries was not tried. So Lesson 3 ("keywords beat summaries") is shown only for this embedding choice.
- Fig. 3 shows one incident's keywords and summary side by side. The figure content is not in the extracted text.

### III. Approach (pp. 526-529)

Two phases, offline and online (Fig. 4, p. 527). Stated inputs and outputs: COMET "analyzes the status of the virtual machine where the incident occurred, along with logs and other relevant data, to ultimately determine the team responsible for the incident, as well as provide key insights and a summary of the incident" (p. 526).

**A.1 AutoAnalysis (pp. 526-527)**
- This is the existing rule-based decision tree. Input: VM status. Output: a text explanation of the root cause (p. 526). Sub-modules named: HINodeTriage (rule-based triage) and HostRCA (rule-based RCA, decides hardware vs operating system).
- When no rule matches it returns "Inconclusive", which is "common in real-world scenarios" (p. 527).
- COMET keeps this output and uses it as the incident title (p. 527). So COMET is built on top of the old rule system, not a replacement for it.

**A.2 AutoExtractor (pp. 527-528)**
- Log categories used (p. 527): Change Management Logs, Crash Logs ("real-time kernel and user mode crashes with call stack attribution"), System Event Logs (voltage, temperature, fan, BIOS), Windows/Linux host and guest OS event logs, Container Management Logs (container/VM life cycle).
- Log Parser: raw logs come from the database via Kusto functions. Public parsers are said to be unsuitable. They use an internal parser "similar to [36]" (SPINE) with clustering, scheduling and a feedback loop (p. 528). No parser accuracy is reported.
- Selection Mechanism (p. 528): two rules.
  1. Hand-written rules from operations staff. Logs with predefined words such as "crash" and "hardware issue" are always kept.
  2. A "TF-IDF-like approach": entries that are frequent across teams get low priority, rare ones get high priority.
- Output is "TrimmedLogs", typically "only a few dozen" log entries (p. 528). Note the tension with "several thousand words" on p. 526; both can be true if entries are long, but the paper does not reconcile them.

**A.3 Extracting Keywords (pp. 528-529)**
- Preprocessing: remove web links, image URLs and identifiers such as container IDs to save tokens (p. 528).
- Domain knowledge goes into the prompt, not into fine-tuning, because fine-tuning the LLM "incurs significant additional costs" (p. 528).
- Table III (p. 528) lists the five prompt instructions: (1) focus on failure/error words and what failed; (2) note fault codes and event IDs; (3) for hardware terms such as FPGA, say what is going wrong; (4) attend to tools and deployments; (5) avoid common words.
- Hallucination handling (p. 529): explain domain abbreviations in the prompt; tell the LLM that TrimmedLogs is a list of JSON objects; explain the meaning of the frequent log categories. No hallucination rate is measured.
- The full prompt text is not given. Only the five rules.

**A.4 Training Embedding Model (p. 529)**
- Why not exact keyword matching: phrases like "fail to start", "fail while starting", "fail to initialize" mean the same but differ in words (p. 529).
- A pre-trained FastText model is fine-tuned on the extracted keywords.
- Data augmentation: for teams with few incidents, run the LLM extraction several times with changed parameters "such as temperature" to get varied keyword sets (p. 529). This relies on the same LLM randomness that the paper called "unacceptable" for summaries on p. 524.
- Incident embedding = average of all keyword vectors, plus the vector of the title (p. 529). How the title vector is "incorporated" (added, concatenated, averaged) is not stated.

**B. Online Phase (p. 529)**
- New incident -> same steps -> embedding. Similarity with historical incidents by Eq. 2: Similarity = 1 / (1 + Euclidean distance), computed with Faiss (p. 529).
- "we select the team affiliation of the top-ranking similar incidents as our predictive result" (p. 529).
- Why recall instead of a classifier: it handles class imbalance and uses the fact that "similar incidents typically belong to the same team" (p. 529).
- No reranking step, to save time and resources (p. 529).
- Not stated: how many neighbours are recalled, and how neighbours are turned into a ranked list of five distinct teams for ACC@5.

### IV. Online Deployment Status (pp. 529-530)

- What the engineer sees on the incident web page (p. 529, Fig. 8): AutoAnalysis output as the title; TrimmedLogs as a discussion entry; predicted team; similar incidents; keywords; an LLM summary of TrimmedLogs.
- Purpose of showing similar incidents: they "not only provided evidence supporting the correctness of our predicted teams but also offered valuable references for effective mitigation measures" (pp. 529-530). This is the "interpretable" part of the title. It is asserted, not measured.
- Online evaluation: incidents from "a one-month timeframe", all resolved. Predicted team vs actual team. TTM compared "before and after deploying COMET" (p. 530).
- Table IV (p. 530): Baseline (rules) ACC@1 0.47, no ACC@5 (it gives one team at most), first triage time 7.85 TU. COMET ACC@1 0.61, ACC@5 0.88, first triage time 1.30 TU, TTM -35%.
- "a significant portion of the time attributed to the latency incurred by invoking the LLM" (p. 530). So the 1.30 TU is mostly LLM latency.
- Implementation: Azure web app, triggered when a new incident is created. Uses GPT-3.5 "because it performs similarly to GPT-4 but at a significantly lower price" (p. 530). Two LLM calls per incident, one for keywords and one for the summary (p. 530).
- Safety: COMET only adds entries to the incident page. Engineers decide whether to follow the recommended team (p. 530). So it is advisory, not auto-routing. This also means the TTM gain depends on engineers choosing to act on it.
- Case study (p. 530, Fig. 8): an OS crash in TrimmedLogs is captured in both keywords and summary. Claim: similar incidents let engineers see "how similar incidents were resolved with just a click, thereby greatly reducing TTM". One example, no user data.

### V. Offline Evaluation (pp. 531-532)

**A. Settings (p. 531)**
- One year of data from the two services, "thousands of incidents", "over 70 distinct teams". Most recent 25% for testing, so the split is by time, which is the right choice.
- Baselines: DeepCT [17] (GRU over discussions plus attention using title and summary) and DeepTriage [19] (ensemble of MART, LGBM, Inverted Index, similarity/LSH model "SI", DNN). Sub-models are also reported alone.
- No LLM-only baseline (for example, give TrimmedLogs to GPT-4 and ask for the team). No general text-embedding retrieval baseline on raw TrimmedLogs.

**B. RQ1 Overall Performance (p. 531)**
- Table V, see next section for all values.
- Claim: COMET(GPT-4) beats the best baseline "by 5% and 4% in ACC@1, as well as 10% and 6% in ACC@5, for the two evaluated systems" (p. 531). These are percentage points: System A 0.30 vs 0.25 and 0.57 vs 0.47; System B 0.85 vs 0.81 and 0.96 vs 0.90.
- Authors' reading of DeepCT: its result "largely relies on the influence of incident titles" and discussions are too noisy for the GRU (p. 531). No experiment is shown for this.

**C. RQ2 Ablation (pp. 531-532)**
- Table VI, five variants. Each step adds one component: embedding, domain-knowledge prompt, augmentation, title.
- Variant 1 has no embedding. It recalls incidents by the largest number of exactly matched keywords (p. 531).
- Reported gains (percentage points): embedding +12 ACC@1 / +4 ACC@5; domain knowledge +7 / +2; augmentation +5 / +2; title +5 / +4 (pp. 531-532).

### VI. Discussion (pp. 532-533)

**A. Noise in Keywords (p. 532)**
- Idea tested: use TF-IDF per team on training keywords and drop low-ranked ones. Problem: this cannot be done online, since the team is unknown. Workaround: restrict online keywords to the training vocabulary. Risk: loses new words.
- Three experiment sets on the same test data (Fig. 9): (1) drop different numbers of keywords by TF-IDF; (2) same, plus vocabulary restriction online; (3) same as 1, plus title.
- Text results only: dropping keywords by TF-IDF "has a limited impact"; the vocabulary restriction is "noticeably worse"; adding the title is better (p. 532). The numbers are in Fig. 9, which is not in the extracted text.
- Meaning: the keyword filter adds nothing, and closing the vocabulary hurts. New, unseen words matter for triage.

**B. Embedding Models Comparison (pp. 532-533)**
- FastText vs BERT. Reasons given for FastText: lower memory and training cost; keywords are short so context modelling is not needed (p. 532).
- Fig. 10: FastText is said to be better on ACC@1 and ACC@5 and much faster to train (p. 532-533). Values not recoverable.
- Only BERT is compared. No modern sentence-embedding model is tried.

**C. Parameter Sensitivity (p. 533)**
- Fig. 11: accuracy for different training epochs and learning rates. The text says only that the results "validate the versatility of our approach" (p. 533). No numbers in text.
- The paragraph speaks of generalisation to "various domains", but the test only varies two training settings on the same data. This does not show cross-domain generalisation.

### VII. Related Work (p. 533)

- Classifier-based triage: SG [15] (ensemble, SVM), CNN Triager [16], DeepCT [17], DeepTriage [19].
- Clustering-based recall [19]: cluster incidents by topic, assign by topic. SI converts incident text to embeddings and finds the nearest incident.
- LLMs in incident management, listed in one sentence only: RCACopilot [22], RCAgent [42], React Agent [43], "MonitorCopilot" [44], Xpert [45]. No comparison with any of them. (Reference [44] is titled "MonitorAssistant" on p. 534; the body text calls it MonitorCopilot.)
- Very short section, about half a column. No discussion of similar-incident retrieval as its own research line.

### VIII. Conclusion (p. 533)

- Repeats the pipeline and the "30%" and "35%" online claims. No limitations and no future work.

### IX. Acknowledgement (p. 533)

- Funding from Chinese national programmes. Nothing relevant to us.

### Missing sections

- There is no threats-to-validity section, no limitations section, no future-work section, no appendix, and no data or code availability statement anywhere in the 12 pages.

## Tables and figures explained

**Table I (p. 525): DeepCT with two different inputs.** Values are ACC@1 / ACC@5 as fractions.
- Discussions: 0.54 / 0.76. TrimmedLogs: 0.57 / 0.78.
- Meaning: filtered logs do slightly better than engineer discussions (+3 and +2 points). Small effect, no error bars. The practical point is availability at incident start, not accuracy.

**Table II (p. 526): keywords vs summary as the text fed to COMET's embedding.**
- Keywords 0.65 / 0.82. Summary 0.22 / 0.55.
- Meaning: summaries fail badly here (-43 points ACC@1). Likely partly because FastText averaging is a poor match for sentences. Do not cite this as a general "summaries are worse than keywords" result.

**Table III (p. 528):** the five domain-knowledge prompt rules. Listed above. These are generic operations rules, not Microsoft-specific secrets, so they could be reused.

**Table IV (p. 530): online results, one month.**

| | ACC@1 | ACC@5 | First triage time | TTM |
| --- | --- | --- | --- | --- |
| Baseline (rules) | 0.47 | - | 7.85 TU | - |
| COMET | 0.61 | 0.88 | 1.30 TU | -35% |

- Meaning of ACC@1: 61 of 100 incidents get the right team first time, against 47 with rules. Still 39 of 100 are wrong at top-1.
- Meaning of ACC@5 0.88: the right team is in a list of five for 88 of 100 incidents. An engineer still has to pick from five, so this is not the same as correct routing.
- Online ACC@1 0.61 is close to offline COMET(GPT-3.5) 0.62 (Table V). Production runs GPT-3.5 (p. 530), so offline and online agree.
- First triage time drops about 6 times (7.85 to 1.30 TU). The unit is hidden, so we cannot say if this is minutes or hours.
- TTM -35% is a before/after comparison. No absolute TTM, no control group, no check that incident mix or severity was the same in both periods.

**Table V (p. 531): offline accuracy, ACC@1 / ACC@5.**

| Approach | System A | System B | All |
| --- | --- | --- | --- |
| DeepCT | 0.17 / 0.47 | 0.81 / 0.90 | 0.56 / 0.74 |
| MART | 0.25 / 0.45 | 0.66 / 0.89 | 0.51 / 0.72 |
| LGBM | 0.18 / 0.45 | 0.64 / 0.89 | 0.47 / 0.72 |
| II | 0.01 / 0.17 | 0.11 / 0.12 | 0.04 / 0.15 |
| SI | 0.16 / 0.38 | 0.52 / 0.82 | 0.39 / 0.66 |
| DNN | 0.04 / 0.32 | 0.15 / 0.43 | 0.11 / 0.39 |
| DeepTriage (DT) | 0.25 / 0.41 | 0.66 / 0.88 | 0.51 / 0.70 |
| COMET (GPT-3.5) | 0.26 / 0.54 | 0.84 / 0.93 | 0.62 / 0.78 |
| COMET (GPT-4) | 0.30 / 0.57 | 0.85 / 0.96 | 0.65 / 0.82 |

- The two systems behave very differently. On System A every method is weak: the best is COMET(GPT-4) at 0.30 ACC@1, so 7 of 10 incidents are still sent to the wrong team first. On System B everything except II and DNN is strong, and DeepCT is already at 0.81.
- So the headline "All" numbers (0.65 / 0.82) hide a hard system and an easy one. The paper says only that System A has incidents "distributed across a diverse range of teams" (p. 531). It does not give the number of teams or incidents per system.
- My own inference, not in the paper: since "All" ACC@1 values sit closer to the System B values, System B has more test incidents than System A (roughly 60% vs 40% if "All" is a pooled average).
- COMET(GPT-3.5) vs the best baseline on System A is only +1 point ACC@1 (0.26 vs 0.25). The larger margin needs GPT-4, which is not what is deployed.
- GPT-4 over GPT-3.5: +3 / +4 points on "All". Single run, no variance, so a gap this small is not established.
- The SI sub-model is an embedding nearest-incident baseline (p. 533). COMET beats it by 26 points ACC@1 on "All" (0.65 vs 0.39). This is the nearest thing to a "retrieval vs retrieval" comparison in the paper.
- Table I says DeepCT on discussions scores 0.54 / 0.76. Table V says DeepCT scores 0.56 / 0.74 on "All". These should be the same setting but the numbers differ. Not explained.

**Table VI (p. 531): ablation, ACC@1 / ACC@5.**

| # | Embedding | Domain knowledge | Data augment | Title | ACC@1 | ACC@5 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | - | - | - | - | 0.36 | 0.70 |
| 2 | yes | - | - | - | 0.48 | 0.74 |
| 3 | yes | yes | - | - | 0.55 | 0.76 |
| 4 | yes | yes | yes | - | 0.60 | 0.78 |
| 5 (COMET) | yes | yes | yes | yes | 0.65 | 0.82 |

- Row 5 equals COMET(GPT-4) "All" in Table V, so the ablation seems to use GPT-4, though this is not stated.
- Row 1 (LLM keywords + plain keyword-count matching, no embedding) gets ACC@5 0.70. That already equals DeepTriage (0.70) and is near DeepCT (0.74) on ACC@5. So most of the top-5 quality comes from the keyword extraction itself. The embedding mainly improves the top-1 ordering (+12 points).
- Components are added one at a time in a fixed order. This is not a leave-one-out design, so each gain is conditional on the order. For example, the value of the title without the domain-knowledge prompt is unknown.
- Each step is 5 to 12 points ACC@1. With "thousands" of incidents and a 25% test split these are probably real, but no test or interval is given.

**Fig. 1 (p. 523):** incident management flow at Microsoft. Described in text.
**Fig. 2 (p. 525):** hop distribution, TTM distribution, discussions over time, discussions per resolved incident. Only the numbers quoted in the text are recoverable.
**Fig. 3 (p. 526):** keywords and summary of one incident. Not recoverable.
**Fig. 4 (p. 527):** architecture. Not recoverable beyond the text description.
**Fig. 5 (p. 527):** sample AutoAnalysis decision tree. Not recoverable.
**Fig. 6 (p. 527):** AutoExtractor architecture. Not recoverable.
**Fig. 7 (p. 530):** CDF of baseline time to triage. Only the mean 7.85 TU is in the text.
**Fig. 8 (p. 530):** screenshot of an incident page with COMET output. Not recoverable.
**Fig. 9 (p. 532):** ACC@1 for TF-IDF / vocabulary / title settings. Not recoverable.
**Fig. 10 (p. 533):** FastText vs BERT accuracy and training time. Not recoverable.
**Fig. 11 (p. 533):** accuracy vs epochs and learning rate. Not recoverable.

## Key findings to cite (with page numbers)

- At two Microsoft VM services, no more than 40% of incidents are assigned to the right team in one hop, and 12% need more than three hops (p. 524).
- Offline, over one year of data and more than 70 teams, COMET(GPT-4) reaches ACC@1 0.65 and ACC@5 0.82, against 0.56 and 0.74 for DeepCT and 0.51 and 0.70 for DeepTriage (Table V, p. 531).
- Results differ strongly by service: COMET(GPT-4) ACC@1 is 0.30 on System A and 0.85 on System B (Table V, p. 531).
- Online, over one month, ACC@1 is 0.61 against 0.47 for the rule-based baseline, ACC@5 is 0.88, first triage time falls from 7.85 to 1.30 time units, and TTM falls by 35% (Table IV, p. 530).
- LLM keywords are far better than LLM summaries as input to the FastText recall step: 0.65 / 0.82 against 0.22 / 0.55 (Table II, p. 526).
- Filtered logs slightly beat engineer discussions as DeepCT input: 0.57 / 0.78 against 0.54 / 0.76 (Table I, p. 525).
- Ablation: embedding +12 points ACC@1, domain-knowledge prompt +7, LLM data augmentation +5, title from the rule system +5 (Table VI, pp. 531-532).
- Production uses GPT-3.5 with two LLM calls per incident, and LLM latency is a large part of the 1.30 TU triage time (p. 530).
- Prediction is by recall of similar historical incidents with Faiss, with no reranking (p. 529).

## Quotable sentences

> "Incident triage is a critical process that assigns incidents to dedicated teams for resolution." (p. 523)

> "During the online phase, the system calculates the similarity between the embeddings of historical incidents and the embedding of the new incident to retrieve similar historical incidents. The teams associated with these incidents are then predicted as the final assignment." (p. 524)

> "Based on the similarity rankings, we recall incidents with higher similarity, and we select the team affiliation of the top-ranking similar incidents as our predictive result." (p. 529)

> "The inclusion of similar incidents not only provided evidence supporting the correctness of our predicted teams but also offered valuable references for effective mitigation measures." (pp. 529-530)

> "In COMET, we use GPT-3.5 because it performs similarly to GPT-4 but at a significantly lower price." (p. 530)

> "During the one-year period, thousands of incidents were resolved in these systems, involving over 70 distinct teams. The most recent 25% of incidents were used for testing." (p. 531)

(Spaces were restored in quotes where the text extraction had glued words together. Check the wording against the PDF before using a quote in the paper.)

## Methodology weaknesses and things glossed over

- **Private data, nothing released.** No dataset, no code, no full prompt. The results cannot be reproduced. This matters for R1.5: we cannot run COMET.
- **Sample size is vague.** "thousands of incidents" and "over 70 distinct teams" (p. 531). No counts per system, no class distribution. We cannot judge how hard the task is or compute intervals.
- **Hidden time unit.** All time results (7.85 TU, 1.30 TU, Fig. 2) use an undefined unit. The practical size of the speed-up is unknown.
- **TTM -35% is a before/after comparison** on one month (p. 530). No control group, no absolute values, no check of incident mix, severity or seasonal effects, no significance test. Other changes in the same period could explain part of it.
- **Mixed use of "%".** The headline "30%" is relative (0.47 to 0.61). The offline and ablation gains use "%" for percentage points. A reader can easily over-read the headline.
- **No repeated runs and no variance.** The pipeline has an LLM step, and augmentation even raises the temperature on purpose. Every table is a single number. Gaps of 1 to 4 points (GPT-3.5 vs GPT-4, Table I, System A vs best baseline) are not established.
- **"Interpretable" is in the title but never evaluated.** No user study, no rating of keywords or summaries, no check that the shown similar incidents are relevant or helpful. One case study only (p. 530).
- **Retrieved incidents are scored only through the team label.** A retrieved incident counts as good if its team matches. Two incidents from the same team can have different root causes. Whether the retrieved incident is actually the same problem, or has a useful mitigation, is never measured.
- **The recall step is under-specified.** Number of neighbours, how neighbours become a top-5 team list, and how the title vector is combined are not stated (p. 529).
- **Weak baseline set for 2024.** Baselines are from 2019 and 2020. No LLM-only baseline, no dense retrieval on raw TrimmedLogs with a modern embedding model, only BERT as an alternative embedder.
- **Baseline inputs are unclear.** DeepCT needs discussions. It is not stated at what time point the discussions were cut for the comparison, or whether DeepTriage got TrimmedLogs. If baselines got full post-resolution discussions, they had information COMET would not have at triage time; if they got early discussions, they were handicapped. Either way it is not said.
- **Table I and Table V disagree on DeepCT** (0.54 / 0.76 vs 0.56 / 0.74). No explanation.
- **Keywords vs summaries test is tied to FastText.** Averaged word vectors suit keywords. The 43-point gap may shrink a lot with a sentence encoder.
- **Inconsistent stance on randomness.** LLM randomness is called "unacceptable" for summaries (p. 524) but is used as a feature for data augmentation (p. 529). The run-to-run stability of the keywords themselves is not measured.
- **Ablation is cumulative in one order,** not leave-one-out. Component interactions are unknown.
- **Depends on existing in-house systems.** AutoAnalysis rules (title), a Microsoft log parser, hand-written selection rules and abbreviation glossaries. The cost of building these is not counted, and porting to another organisation is not shown. "Generality" is claimed from two VM services of one company (p. 531).
- **Hard system glossed over.** ACC@1 of 0.30 on System A gets one sentence. No error analysis of why it is so low.
- **No cost numbers.** No tokens, no dollars, no latency in seconds. Only "significantly lower price" for GPT-3.5 and "two calls" per incident (p. 530). Fig. 10b shows embedding training time, but only as a figure.
- **Only resolved incidents are evaluated** (p. 530). Ground truth is the final team. Incidents that needed several teams, or were closed without a clear owner, are not discussed.
- **No threats-to-validity, limitations or future-work section.**

## Open questions the paper leaves

- Are the retrieved similar incidents actually the same kind of problem, and do they help the engineer fix it? COMET only checks the team label. This is exactly what our work measures (retrieval relevance and downstream RCA use). Yes, our work can answer it on our data.
- When does a retrieved past incident mislead? A near neighbour from the wrong team sends the incident to the wrong place. The paper gives no analysis of wrong recalls. Our framing (a), "when does incident memory help and when does it hurt", addresses this directly.
- How stable are LLM keywords across runs, and how much does ACC@1 move? Not measured. We can report multi-run variance for our pipeline (R3.1, R3.12).
- What does it cost per incident in tokens, dollars and seconds? Not reported. We can report measured cost (R2.7).
- Does the method work with only incident text and no raw logs or rule-system title? Table VI row 4 (no title) gives 0.60 / 0.78, but there is no test without logs. Our Jira corpus is text-only, so we could test a keyword + FastText variant there, as our own re-implementation.
- Does it transfer outside Microsoft VM services, or to microservice telemetry (metrics, traces)? Not tested. COMET uses logs and VM status only.
- Why is System A so much harder? Number of teams, class imbalance or log quality? Not analysed.
- Would a modern embedding model on TrimmedLogs match the keyword pipeline? Not tested.

## How we can use it

- **Related-work sentence (draft):** "COMET (Wang et al., 2024) assigns incidents to teams by extracting keywords from filtered logs with an LLM and recalling similar historical incidents by embedding similarity; it reports ACC@1 of 0.65 offline and 0.61 online on two Microsoft services. The recalled incidents are shown to engineers as supporting evidence, but their relevance and usefulness are not evaluated, and the data and code are not public."
- **Method to borrow:**
  - The log selection idea: keep entries that match operator keywords, down-weight entries that are common across all teams (p. 528). Simple and cheap before any LLM call.
  - The five domain-knowledge prompt rules in Table III (p. 528) as a template for keyword extraction prompts.
  - Keywords + cheap embedding + Faiss as a low-cost retrieval baseline. We could add a "COMET-style" baseline to our retrieval comparison. It must be labelled as our re-implementation of the idea, since the prompt, parser and rules are not public.
  - Time-ordered split, most recent 25% as test (p. 531).
- **Compare with our results:** Not directly comparable. Row for the R1.5 table:

| Dimension | COMET |
| --- | --- |
| Task | Team assignment (which team should own the incident). Not RCA, not severity |
| Inputs | VM status (through the AutoAnalysis rule tree, giving the title) and raw logs of five categories, filtered to TrimmedLogs. No metrics, no traces. Engineer discussions are deliberately not used |
| Outputs | Ranked teams (top 1 and top 5), plus similar incidents, keywords and an LLM summary shown on the incident page |
| Historical incidents | Yes, central. All past incidents are embedded (keywords + title, fine-tuned FastText). New incident is matched by Euclidean-distance similarity in Faiss. Teams of the nearest incidents are the prediction. No reranking. Similar incidents are also shown to engineers |
| Data | Private, Microsoft, two VM services, one year, "thousands" of incidents, over 70 teams. Not released |
| Metrics | ACC@1, ACC@5 of team; online first triage time and TTM change |
| Baselines | DeepCT, DeepTriage and its sub-models; rule-based tree online |
| Headline | Offline 0.65 / 0.82 (GPT-4) vs DeepCT 0.56 / 0.74. Online 0.61 vs 0.47 ACC@1, TTM -35% |
| Deployment | Yes. Two services, over six months, advisory output on the incident page |
| Cost | Not measured. GPT-3.5 chosen for price, two LLM calls per incident, LLM latency dominates triage time |
| Retrieval quality evaluated? | No. Only the team label of the neighbours |
| Public reproduction possible? | No |

  - Is an experimental comparison meaningful on public data? My judgment: not as a head-to-head. COMET predicts a team, and public fault-injection benchmarks (Online Boutique, OpenTelemetry Demo) have no team labels and no organisation of 70 teams. COMET's inputs (VM status rule output, Microsoft log categories, operator rules) do not exist there. What is feasible is a COMET-style retrieval baseline (LLM keywords + FastText + nearest incidents), scored with our retrieval metrics. That tests the retrieval idea, not the COMET system, and we should say so.
- **Weakness or reviewer comment of ours it helps fix:**
  - R1.5: gives the COMET row of the inputs / outputs / evaluation table, and a clear reason why a direct experiment is not possible (different task, private data, no code).
  - N.1: COMET uses past incidents only as a label source for a kNN vote. It does not ask whether the retrieved incident is relevant or whether it helps or harms later diagnosis. That gap supports framing (a).
  - R2.7: COMET gives no measured cost. If we report measured tokens, dollars and latency, we do more than this deployed system reports.
  - R3.1, R3.12: single-run results with an LLM in the loop are the norm in this paper. Our multi-run reporting is a point in our favour.
  - R1.1, R1.10: COMET claims similar incidents help engineers, with no human judgment. Shows the gap is open in the literature, and that even an industry paper did not close it.
  - R1.3, R2.8: COMET's evidence is real production data but fully private. Useful when we discuss the trade-off between real-but-closed and synthetic-but-open telemetry.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- Log reduction before the LLM. COMET does not give raw logs to the LLM. It parses templates, keeps operator-flagged entries, and drops entries common to all teams, ending with "a few dozen" entries (p. 528). The same problem exists for kernel traces and large log sets with LLM agents: the context window is the limit, so a cheap filter must come first.
- Crash logs with "kernel and user mode crashes with call stack attribution" are one of the five log inputs (p. 527). This is the only kernel-level signal in the paper, and it is used as text, not analysed as a trace.
- COMET uses no metrics and no distributed traces. It is a single-pass pipeline, not an agent: no tools, no iteration.
- The finding that short keyword lists work better than LLM summaries for similarity search (Table II, p. 526) is a design hint for building a memory of past performance incidents, with the caveat that it was shown only with FastText.

## To verify

- Figures 1 to 11 are not in the extracted text. Values in Fig. 2, 7, 9, 10 and 11 beyond those quoted in the body could not be read. Check the PDF if any figure value is needed.
- Tables I, II, IV, V and VI were readable. Table V and VI rows ran into the neighbouring text column in the extraction; the values above were separated by hand and look consistent (each "All" value lies between its System A and System B values). Check Table V against the PDF before copying numbers into our paper.
- Table VI: the check marks for rows 2 to 5 were read from a garbled layout. The row meaning was confirmed from the text on pp. 531-532.
- Eq. 2 was garbled. Read as Similarity = 1 / (1 + Distance), Distance = Euclidean distance. Check the PDF.
- Quotes: the extraction glued some words together; spaces were restored. Check exact wording in the PDF.
- Conference month and location: not printed in the text. Left out of the citation.
- Whether the ablation (Table VI) used GPT-4: inferred from row 5 matching Table V, not stated.
- "System B has more test incidents than System A": my inference from the pooled numbers, not stated in the paper.
- The Table I vs Table V mismatch for DeepCT (0.54 / 0.76 vs 0.56 / 0.74): confirm in the PDF that it is in the paper and not an extraction error.
- Whether any COMET code or data was released elsewhere (for example a repository): the paper has no link. Not checked outside the paper.
