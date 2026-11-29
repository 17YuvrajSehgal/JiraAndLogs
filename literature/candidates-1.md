# Literature candidates, round 1 (2026-11-27)

**Round question:** what has prior work already shown about retrieving past incidents for triage and RCA, and which benchmarks and evaluation methods exist to prove usefulness? The answer decides the main contribution of the revised paper (PLAN.md row N.1).

**Sources that worked:** OpenAlex, arXiv API, Crossref, four GitHub READMEs, one web search (FLASH only).
**Sources that failed:** Semantic Scholar keyword search (HTTP 429 on every try), DBLP (blocked by a bot-protection page).
**Limits:** citation counts are from OpenAlex and are rough. Most rows were read at abstract level only. Full text was read for: CloudIR-Bench, OpsAgent, Zhang et al. FSE 2024, Thomas et al., Ahmed et al. MSR 2025, Lüders et al., Clarke and Dietz, Ahmed et al. ICSE 2023. Several 2026 rows are arXiv preprints that are not peer reviewed. OpenAlex often labels main-track ICSE/FSE papers as "Companion"; check the venue before citing.

Tier 1 = read before choosing the contribution. Tier 2 = needed for related work or the study design. Tier 3 = background, cite only.
"Known" = already in `referenced-research-papers/` (see `links.txt`).

## Tier 1: decides the contribution

| rank | title | authors | year | venue | cites | DOI / URL | OA PDF | why it matters |
|---|---|---|---|---|---|---|---|---|
| 1 | Automated Root Causing of Cloud Incidents using In-Context Learning with GPT-4 | Zhang et al. | 2024 | FSE 2024 (track unconfirmed) | 132 | 10.1145/3663529.3663846 | yes, arxiv.org/pdf/2401.13810 | Already has the with/without retrieved-incident ablation (relevant vs random, number of examples) on about 100K private incidents. Our claim must go beyond this. |
| 2 | CloudIR-Bench: A Benchmark for Root Cause Analysis and Mitigation of Cloud Incidents | Tran et al. | 2026 | arXiv (comment: APSEC 2026) | 0 | 10.48550/arxiv.2610.29185 | yes | Public: 950 post-incident reports, top-5 similar incidents vs zero-shot. Text only, text-overlap metrics, tiny gains. Closest public prior work. |
| 3 | When Does AI Actually Help in Incident Response? | unconfirmed | 2026 | ASE 2026 | unconfirmed | 10.1145/3832783.3837473 | unconfirmed | Title only. Sounds very close to a "when does it help" framing at our target venue. Must be read before we commit. |
| 4 | Where Does the Accuracy of LLM-Based Root-Cause Analysis Come From? An Empirical Study on Microservice Benchmarks | Hussain, Farrukh | 2026 | Research Square preprint | unconfirmed | 10.21203/rs.3.rs-11401166/v1 | unconfirmed | Title only. May overlap with a measurement framing. |
| 5 | Rethinking the Evaluation of Microservice RCA with a Fault Propagation-Aware Benchmark | Fang et al. | 2026 | Proc. ACM Softw. Eng. (FSE 2026) | 17 | 10.1145/3797100 | yes, arXiv 2510.04711 | Simple rules match SOTA on four public RCA benchmarks; new 1,430-case benchmark. "RCA benchmarks are too easy" is already claimed for fault localization. Also a candidate telemetry set. |
| 6 | What a Pooled Leaderboard Does Not Say: Auditing the Scope and Provenance of Method Comparisons in Microservice RCA Benchmarks | Hu et al. | 2026 | arXiv | 2 | 10.48550/arxiv.2606.29159 | yes | Audit of OpenRCA, RCAEval, PetShop: leads reverse across subsystems. Closest to our measurement framing. |
| 7 | READ-Bench: Benchmarking Historical Instance Retrieval for Time-Series Diagnosis | Pastrana et al. | 2026 | arXiv | 2 | 10.48550/arxiv.2609.32123 | yes | Retrieval of past cases from telemetry, relevance = same fault type. Nearest benchmark to "retrieve past incidents from telemetry". No ticket text in abstract. |
| 8 | Exploring LLM-based Agents for Root Cause Analysis | Roy et al. | 2024 | arXiv (venue unconfirmed) | unconfirmed | arxiv.org/abs/2403.04123 | yes | Negative result: adding incident discussions did not improve the agent. Private data. |
| 9 | OpsAgent: An Evolving Multi-agent System for Incident Management in Microservices | Luo et al. | 2025 | arXiv | unconfirmed | arxiv.org/abs/2510.24145 | yes | Memory ablation on public OpenRCA (10.53% vs 16.54%). Memory is the agent's own distilled lessons, not human tickets. |
| 10 | RCAEval: A Benchmark for Root Cause Analysis of Microservice Systems with Telemetry Data | Pham et al. | 2025 | WWW Companion | 116 | 10.1145/3701716.3715290 | yes, arXiv 2412.17015 | 735 injected cases, logs + metrics + traces, MIT, includes Online Boutique. Most practical public telemetry set (answer to Q-003). |
| 11 | Does Graph Structure Earn Its Place in Microservice Root-Cause Analysis? A Controlled Study on RCAEval | Buljić | 2026 | arXiv (not peer reviewed) | 1 | 10.48550/arxiv.2609.27069 | yes | RCAEval has a prior-only shortcut: a ranker that reads no telemetry scores 0.488 Avg@5. We must add a no-telemetry baseline if we use RCAEval. |
| 12 | OpenRCA: Can Large Language Models Locate the Root Cause of Software Failures? | Xu et al. | 2025 | ICLR | 80 | github.com/microsoft/OpenRCA | yes (ICLR proceedings) | Telemetry from Telecom, Bank, Market systems, MIT. Case count and real-vs-injected not confirmed in this search. |
| 13 | A Multi-Dataset Benchmark for Evaluating LLM Agents in Microservice Failure Diagnosis | Cai et al. | 2026 | arXiv | 11 | 10.48550/arxiv.2606.29193 | yes | Over 500 expert-labeled cases on HipsterShop and OpenTelemetry Demo, the same apps as ours. License unconfirmed. |
| 14 | Where Root Cause Analysis Fails: A Retrieval-Reranking Decomposition | Muhammad et al. | 2026 | arXiv (comment: NeurIPS 2026 E&D track) | 2 | 10.48550/arxiv.2609.36686 | yes | Splits error into retrieval misses and ranking errors. Same idea as linking Hit@k to downstream gain. |

## Tier 2: related work (R1.5) and human-study design (R1.10, R2.3)

| rank | title | authors | year | venue | cites | DOI / URL | OA PDF | why it matters |
|---|---|---|---|---|---|---|---|---|
| 15 | Large Language Models Can Provide Accurate and Interpretable Incident Triage (COMET) | Wang et al. | 2024 | ISSRE | 56 (Crossref 28) | 10.1109/issre62328.2024.00056 | no | This is COMET, named by R1. Private Microsoft data. |
| 16 | FLASH: A Workflow Automation Agent for Diagnosing Recurring Incidents | Zhang, Mittal, Bansal et al. | 2024 | Microsoft Research page (venue unconfirmed) | unconfirmed | microsoft.com/en-us/research/project/flash-a-reliable-workflow-automation-agent/publications/ | unconfirmed | This is FLASH, named by R1. Not indexed in arXiv, OpenAlex or Crossref. |
| 17 | Triangle: Empowering Incident Triage with Multi-Agent | Yu et al. | 2025 | ASE | 20 | 10.1109/ase63991.2025.00062 | no | Named by R1. Cited in our bib, PDF not in the papers folder. |
| 18 | eARCO: Efficient Automated Root Cause Analysis with Prompt Optimization | Goel et al. | 2025 | arXiv (OpenAlex: ASE 2026) | 11 | 10.1145/3832783.3834477 | yes, arXiv 2504.11505 | 180K private incidents, similar historical examples in the prompt. |
| 19 | PACE-LM / LM-PACE: confidence estimation for cloud incident root causing | Zhang et al. | 2023 / 2024 | arXiv; FSE 2024 (track unconfirmed) | 28 / 43 | 10.1145/3663529.3663858 | yes, arXiv 2309.05833 | Uses retrieved historical incidents for calibrated confidence. Relevant to our gating. |
| 20 | Leveraging Resolved Incident History for LLM-Assisted Software Bug Diagnosis (OM-RAG) | Guan et al. | 2026 | IEEE SMC | 0 | 10.1109/smc63593.2026.11789199 | yes, arXiv 2607.21911 | Resolved issues indexed as symptom / cause / fix. Private. |
| 21 | ESRO: Experience Assisted Service Reliability against Outages | Chakraborty et al. | 2023 | ASE | 14 | 10.1109/ase56229.2023.00131 | yes, arXiv 2309.07230 | Knowledge graph of past outage reports plus retrieval. Private. |
| 22 | Mining Root Cause Knowledge from Cloud Service Incident Investigations for AIOps | Saha et al. | 2022 | ICSE-SEIP | unconfirmed | 10.1145/3510457.3513030 | yes, arXiv 2204.11598 | Retrieval-based RCA over about 2K Salesforce investigations. Private. |
| 23 | Incident-aware Duplicate Ticket Aggregation for Cloud Systems (iPACK) | Liu et al. | 2023 | ICSE (track unconfirmed) | 31 | 10.1109/icse48619.2023.00193 | yes, arXiv 2302.09520 | Incident linking, intrinsic evaluation only. |
| 24 | Dependency Aware Incident Linking in Large Cloud Systems (DiLink) | Ghosh et al. | 2024 | WWW Companion | 11 | 10.1145/3589335.3648311 | yes, arXiv 2403.18639 | Incident linking, intrinsic evaluation only. |
| 25 | Intelligent Triage: Interpretable Incident Triage Workflow using LLM Extracted Triage Reasoning | unconfirmed | 2026 | ICSE-SEIP | 1 | 10.1145/3786583.3786887 | yes | Positions itself against retrieval-based triage. |
| 26 | Large Language Models can Accurately Predict Searcher Preferences | Thomas et al. | 2024 | SIGIR | 152 | 10.1145/3626772.3657707 | yes, arXiv 2309.10621 | Protocol to copy for the human study: graded rubric, judge prompt chosen by kappa against a human gold set. |
| 27 | Can LLMs Replace Manual Annotation of Software Engineering Artifacts? | Ahmed et al. | 2025 | MSR | 168 | 10.1109/msr66628.2025.00086 | yes, arXiv 2408.05534 | SE precedent for 2 to 3 raters and Krippendorff's alpha. An LLM may replace one rater, not all. |
| 28 | LLM-based relevance assessment still can't replace human relevance assessment | Clarke, Dietz | 2024 | arXiv | 69 | 10.48550/arxiv.2412.17156 | yes | Why human labels must stay the ground truth. |
| 29 | Duplicate Bug Report Detection: How Far Are We? | Zhang et al. | 2023 | TOSEM | 53 | 10.1145/3576042 | yes | Benchmark choices change which method wins. Supports our evaluation-validity points. |
| 30 | Beyond duplicates: towards understanding and predicting link types in issue tracking systems | Lüders et al. | 2022 | MSR | 15 | 10.1145/3524842.3528457 | yes, arXiv 2204.12893 | Jira link labels as ground truth; admits missing links; random non-links. A possible stronger relevance relation than project + component. |
| 31 | Failure Diagnosis in Microservice Systems: A Comprehensive Survey and Analysis | Zhang et al. | 2025 | TOSEM | 151 | 10.1145/3715005 | yes, arXiv 2407.01710 | 98 papers; lists datasets and metrics. Source for "how the field evaluates". |
| 32 | Root Cause Analysis for Microservice System based on Causal Inference: How Far Are We? | Pham et al. | 2024 | ASE | 110 | 10.1145/3691620.3695065 | yes | Peer-reviewed re-evaluation at our target venue. |

## Tier 3: background, cite only

| rank | title | authors | year | venue | cites | DOI / URL | OA PDF | why it matters |
|---|---|---|---|---|---|---|---|---|
| 33 | OpenRCA 2.0: From Outcome Labels to Causal Process Supervision | Fang et al. | 2026 | arXiv | 14 | 10.48550/arxiv.2606.27154 | yes | Outcome-only labels overstate ability. |
| 34 | Free to Look, Free to Reason: Simple LLM Harnesses Outdiagnose Hand-Crafted RCA Agents | Bi et al. | 2026 | arXiv | 0 | 10.48550/arxiv.2610.35767 | yes | Simple harness beats complex agents. |
| 35 | From General Agents to RCA Experts: A Self-Evolving Harness for Root Cause Analysis (OpsHarness) | Huang et al. | 2026 | arXiv | 4 | 10.48550/arxiv.2608.25661 | yes | Experience memory on public benchmarks. |
| 36 | Incident Memory: Training-Free Operational Memory through Sequential Pattern Mining and Velocity-Stratified Retrieval | Agrawal, Babu | 2026 | arXiv | 1 | 10.48550/arxiv.2609.01616 | yes | Stale memory problem, on ITSM workflow logs. |
| 37 | Cloud-OpsBench | Wang et al. | 2026 | arXiv | 26 | 10.48550/arxiv.2603.00468 | yes | 754 replayable cases; agents answer right without full evidence. |
| 38 | ITBench | Jha et al. | 2025 | ICML (per OpenAlex) | 103 | 10.48550/arxiv.2502.05352 | yes | Live agent benchmark, no incident history. |
| 39 | LEMMA-RCA | Zheng et al. | 2026 | CIKM | 27 | 10.1145/3799682.3840176 | yes, arXiv 2406.05375 | Claims real-world fault scenarios; details unconfirmed. |
| 40 | Nezha | Yu et al. | 2023 | ESEC/FSE | 237 | 10.1145/3611643.3616249 | no | 101 faults, too small for retrieval. |
| 41 | Eadro | Lee et al. | 2023 | ICSE | 267 | 10.1109/icse48619.2023.00150 | yes, arXiv 2302.05092 | Multi-source dataset; counts unconfirmed. |
| 42 | A Critical Review of Common Log Data Sets Used for Evaluation of Sequence-Based Anomaly Detection Techniques | Landauer et al. | 2024 | Proc. ACM Softw. Eng. (FSE 2024) | 108 | 10.1145/3660768 | yes | Template for a "dataset is too easy" argument. |
| 43 | Log-based Anomaly Detection with Deep Learning: How Far Are We? | Le, Zhang | 2022 | ICSE | 415 | 10.1145/3510003.3510155 | yes | Standard citation for evaluation pitfalls. |
| 44 | Current Time Series Anomaly Detection Benchmarks are Flawed and are Creating the Illusion of Progress | Wu, Keogh | 2021 | IEEE TKDE | 484 | 10.1109/tkde.2021.3112126 | yes | Reference critique of flawed benchmarks. |
| 45 | Towards a Rigorous Evaluation of Time-Series Anomaly Detection | Kim et al. | 2022 | AAAI | 420 | 10.1609/aaai.v36i7.20680 | yes | Protocol choice inflates scores. |
| 46 | Can LLMs Replace Human Evaluators? An Empirical Study of LLM-as-a-Judge in Software Engineering | Wang et al. | 2025 | Proc. ACM Softw. Eng. (issue unconfirmed) | 198 | 10.1145/3728963 | yes | LLM judge vs humans on SE tasks (not retrieval). |
| 47 | LLM-as-a-Judge for Software Engineering: Literature Review, Vision, and the Road Ahead | He et al. | 2026 | TOSEM | 55 | 10.1145/3797276 | yes | Survey of LLM judging in SE. |
| 48 | Perspectives on Large Language Models for Relevance Judgment | Faggioli et al. | 2023 | ICTIR | 367 | 10.1145/3578337.3605136 | yes | Framing of human-LLM judging. |
| 49 | Revisiting the Performance Evaluation of Automated Approaches for the Retrieval of Duplicate Issue Reports | Rakha et al. | 2017 (year unconfirmed) | TSE | 46 | 10.1109/tse.2017.2755005 | no | Short-window evaluation overestimates performance. |
| 50 | Sampling in software engineering research: a critical review and guidelines | Baltes, Ralph | 2022 | EMSE | 684 | 10.1007/s10664-021-10072-8 | yes | Justifies stratified sampling of rated pairs. |

Known papers that came back in the search (not re-listed): RCACopilot, Recommending Root-Cause and Mitigation Steps (Ahmed et al.), DeepCT, SoftNER, AIOpsLab.

## What this round found

Already done by others:
- Retrieved similar incidents as LLM context, with a with/without ablation, on private data (rank 1).
- A weak public version on text-only reports with text-overlap metrics (rank 2).
- Agent memory of self-generated lessons on public RCA benchmarks (ranks 9, 35).
- "RCA benchmarks are too easy / leaderboards do not hold" for fault localization (ranks 5, 6, 11, 34).
- Triage and team assignment on private Microsoft data (ranks 15, 17, 25, DeepCT).

Not found in this search (limits of the search, not proof of absence):
- A public test with telemetry as the query, human-style tickets as memory, and RCA correctness scored against injected-fault ground truth.
- A controlled study of when retrieved incidents hurt (distractors, stale or wrong tickets).
- A link from intrinsic retrieval quality (Hit@k) to downstream gain.
- A public dataset with real production telemetry plus linked tickets.
- A human usefulness study on similar-incident retrieval that reports an agreement statistic or uses hard same-project negatives.
- A validity study of incident-retrieval or triage evaluation (the existing critiques cover fault localization, logs and time series).

Ranks 3 and 4 could close some of these gaps. They are title-only so far.
