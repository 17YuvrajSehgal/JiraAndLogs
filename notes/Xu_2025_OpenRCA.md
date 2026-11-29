# OpenRCA: can LLMs find the root cause of software failures?

## Citation

- **APA:** Xu, J., Zhang, Q., Zhong, Z., He, S., Zhang, C., Lin, Q., Pei, D., He, P., Zhang, D., & Zhang, Q. (2025). OpenRCA: Can large language models locate the root cause of software failures? In *International Conference on Learning Representations (ICLR 2025)*. {pages, URL/DOI: to verify}
- **In-text:** (Xu et al., 2025)
- **PDF:** `referenced-research-papers/Xu_2025_OpenRCA.pdf`
- **Version:** published. Every page carries the header "Published as a conference paper at ICLR 2025" (p. 1). 29 pages: main text pp. 1-10, references pp. 10-13, appendices pp. 14-29.
- **Cite key:** xu2025openrca

```bibtex
@inproceedings{xu2025openrca,
  author    = {Xu, Junjielong and Zhang, Qinan and Zhong, Zhiqing and He, Shilin and Zhang, Chaoyun and Lin, Qingwei and Pei, Dan and He, Pinjia and Zhang, Dongmei and Zhang, Qi},
  title     = {{OpenRCA}: Can Large Language Models Locate the Root Cause of Software Failures?},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2025},
  pages     = {},
  url       = {}
}
```

Author order and affiliations are taken from p. 1 (CUHK-Shenzhen, Microsoft, Tsinghua). Pages, URL and DOI are not in the text. See "To verify".

## Why it matters for our paper (2-4 lines)

OpenRCA is the most used public benchmark for LLM-based RCA over logs, metrics and traces. It is a candidate test bed for our framing (a) "when does incident memory help RCA": it has ground truth (time, component, reason), absolute timestamps, and a closed set of fault types. It has no incident text and no tickets, and the paper never tests any memory of past cases. It also gives material for framing (b): 19% of the down-sampled source labels were thrown away because they did not match the telemetry (p. 4, p. 17). Used in: literature, method (dataset choice), discussion (R1.3, R2.8, N.1).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Benchmark dataset + evaluation framework + a baseline agent (RCA-agent) |
| Data source | AIOps Challenge series data sets (held yearly since 2018), cleaned and relabelled by the authors (p. 4, p. 10) |
| Scope (country, system, domain) | Three systems: a telecom database system, a banking system, an online market system (p. 4). All distributed systems (p. 9) |
| Period | Not stated as a period. Examples show Bank data in March 2021 (epoch 1614787200, p. 14; "March 6", p. 8) and Market data on March 21, 2022 (p. 27). Telecom dates are not shown |
| Sample size (N, unit) | 335 failure cases = 335 queries (one query per case). Telecom 51, Bank 136, Market 148. 68.5 GB, 523M telemetry lines (Table 1, p. 4) |
| Main method | Each case becomes one natural-language query with one of 7 goals (subsets of time / component / reason). LLMs answer in JSON. Three ways to give telemetry: balanced sampling, oracle sampling, RCA-agent (code-writing agent) (pp. 3-6) |
| Evaluation (metric, baseline) | Exact-match accuracy: 1 point only if all asked elements are right, else 0 (p. 3). "Partial" = at least one asked element right (p. 7). Six LLMs. No classical (non-LLM) RCA baseline |
| Main finding (one line, with number) | Best result is Claude 3.5 Sonnet with RCA-agent: 11.34% of 335 cases solved (about 38 cases). No method solves any 3-element query (Table 2, Table 3, p. 7) |

## Section-by-section notes

### Abstract (p. 1)

- OpenRCA is a benchmark data set and evaluation framework for testing whether LLMs can find the root cause of software failures.
- 335 failures from three "enterprise software systems", with over 68 GB of logs, metrics and traces.
- Best model (Claude 3.5 with the RCA-agent) solves 11.34% of cases.
- The claim is "current models can only handle the simplest cases".

### 1. Introduction (pp. 1-2)

- Motivation: LLM work in software engineering focuses on early stages (code generation). Operations and on-call work is ignored.
- Research question: "Can current LLMs be effective in solving RCA challenges?" (p. 1).
- Each failure case is paired with a natural-language query. The model must return root cause elements: time, component, reason (p. 2, Figure 1 caption).
- Headline numbers given early: Claude 3.5 solves 5.37% with oracle telemetry, 3.88% with balanced sampling, 11.34% with RCA-agent (p. 2).
- The paper calls the failures "real-world failures" (Figure 1 caption, p. 2) and the systems "deployed in the real world" (p. 2). It never says if the failures happened naturally or were injected. See weaknesses.

### 2. OpenRCA (pp. 2-5)

**2.1 Preliminaries (pp. 2-3).**
- A root cause has three parts: originating component (which part failed), start time (when), failure reason (why, for example CPU overload).
- Failures spread to other components through service calls or shared hosts. This is what makes the origin hard to find.
- Telemetry = metrics (KPI time series), traces (call graph), logs (semi-structured text).

**2.2 Features (p. 3).** Five claimed features:
- Real-world scenarios. Other data sets are "either synthetic or small-scale" (p. 3).
- Goal-driven task design. Older data sets ask one fixed question (for example, only the component).
- Large and mixed data (CPU / memory / network faults at container / node / service level).
- Full LLM assessment (understanding, reasoning, decisions).
- Updatable. They "plan to keep OpenRCA updated to maintain its challenge and prevent data contamination" (p. 3). No concrete plan is given.

**2.3 Task formulation (p. 3).**
- Seven tasks: 3 ask one element, 3 ask two elements, 1 asks all three.
- Input: query text + telemetry. Output: JSON.
- Scoring: 1 point if all asked elements match, 0 otherwise. Accuracy is the mean.
- All possible reasons and components are listed in the prompt, so the answer is a pick from a closed list. This avoids string-matching problems. It also turns the task into multiple choice.

**2.4 Dataset construction (pp. 4-5).** Four stages:
- Stage 1, system selection. Source is the AIOps Challenge series. Many systems were dropped because they had no root cause labels or only metrics. Three systems kept, with 1,753 failure records (p. 4).
- Stage 2, data balancing. Data volumes differed "up to 100-fold". Larger sets were down-sampled. 412 records remained (p. 4). The paper does not say how the down-sampling was done (random? by time? by fault type?).
- Stage 3, data calibration. Names were standardised. Three engineers checked by hand whether each label could be found in the telemetry. A record was removed if (1) no root cause could be identified from telemetry, (2) telemetry was missing, or (3) the root cause seen in telemetry did not match the label. 335 records remained (p. 4). So 77 of 412 (18.7%, my arithmetic) were removed.
- Stage 4, query synthesis. Real failure reports were not available. For each record, one of the seven goals is picked at random. The goal, a 30-minute time range, the system name and the number of failures in the window form a "specification". An LLM ("LLMs like GPT-4", p. 5; "GPT-4o", p. 19) turns this into a query. Human annotators check it (p. 5).
- Multiple root causes can happen one after another in the same 30-minute window. The number of failures is told to the model in the query (p. 5).

### 3. RCA-agent (pp. 5-6)

- Problem 1: telemetry is too big for the context window. Problem 2: telemetry is mostly numbers and rare tokens (GUIDs, error codes) that LLMs handle badly.
- Solution: the LLM writes Python that loads and analyses the data. Raw telemetry never enters the context.
- Two agents. The Controller decides steps and reads results. It is told to follow anomaly detection, then fault identification, then root cause localization, and to look at metric, then trace, then log. Directory layout and data schema are injected into its prompt (p. 5).
- The Executor writes Python and runs it in a stateful IPython kernel. On error it reads the stack trace and retries.
- The loop is ReAct style: instruct, run, observe, repeat (p. 5).
- Stated weakness: performance depends on how well the model recovers from code errors (p. 6).

### 4. Experimental setup (p. 6)

**4.1 Sampling-based methods.**
- All telemetry (trace, log, metric) is down-sampled to one value per minute (the first value in each minute).
- Because of this, a time answer counts as correct if within one minute of the truth.
- Oracle sampling: engineers picked a fixed set of "golden" KPIs during benchmark building. Only these are given. This cuts KPIs "by 95% (from 1263 to 53)" (p. 6). This uses ground-truth knowledge, so it is an upper bound and not a realistic setting.
- Balanced sampling: pick one random unique KPI type from each metric file, repeat until the count equals the oracle count. Run three times, report the median. Variation is stated as "a low variation of 1%" (p. 6).
- Prompts are about 100K tokens (GPT-4o tokenizer) (p. 6).

**4.2 Models.** Claude 3.5 Sonnet, GPT-4o, Gemini 1.5 Pro, Mistral Large 2, Command R+, Llama 3.1 Instruct (70B). All need at least 128K context (p. 6, Table 7 on p. 25).

### 5. Experimental result (pp. 6-8)

- Proprietary models beat open-source models. RCA-agent beats sampling. Oracle beats balanced (p. 6).
- Accuracy follows system complexity. All models do best on Telecom. Telecom has the least telemetry, the fewest root cause types, no fault tolerance (no replicated pods), and the fewest pods (p. 7). Figure 5 has the per-system numbers but they are not in the extracted text.
- More elements asked means lower accuracy. Accuracy drops by at least half from 1 to 2 elements. No method solves any 3-element query (Table 3, p. 7).
- Agents use short reasoning but do better with long reasoning. About half of the runs end within 10 steps. Accuracy is higher when runs go past 10 steps (Figure 6, p. 8). The authors call current LLMs "lazy". Claude gets about 20% on the few runs that end within 5 steps. These were the simplest cases with little propagation (p. 8).
- Error tolerance limits the agent. Gemini is the best sampling model but the worst agent, because it rarely uses execution feedback to fix code (p. 8, Table 4).

### 6. Case study (pp. 8-9)

- A Bank query asks for the root cause component between 23:00 and 23:30 on March 6.
- The agent took KPI series for the window, used a P95 threshold to flag anomalies, dropped isolated noise points, pulled traces of the affected components, ranked them by shared call dependencies, and picked Tomcat01 because of many self-calls at the downstream end. Logs then pointed to network trouble and memory leaks. It concluded packet loss.
- Only the component was asked, so the answer counted as correct. The reason it gave was not checked. So a right component with a possibly wrong story still scores 1.

### 7. Related work (p. 9)

- LLMs for software engineering: coding, testing, logging, debugging. Post-deployment work mostly uses LLMs to summarise incidents and relies on "proprietary datasets and manual evaluation" (p. 9). They cite Ahmed et al. 2023 and Chen et al. 2024b (RCACopilot) here.
- RCA: goals differ by which telemetry is available. Existing data sets "focus on single goals" (p. 9).
- No discussion of historical-incident retrieval as a research line.

### 8. Discussion (pp. 9-10)

- Limitation 1: only distributed systems.
- Limitation 2: no first-hand failure reports from users or engineers, "due to privacy and security concerns" (p. 9). Queries are synthetic. They hope to get real anonymised failure reports later.
- Limitation 3: RCA-agent needs strong error tolerance from the model.
- Conclusion repeats the main points (p. 10).

### Ethics statement (p. 10)

- Telemetry comes from the AIOps Challenge series, under CC BY-NC 4.0 (non-commercial, share-alike wording is used: "any derivatives are shared under identical license terms").
- Data was already anonymised by the original challenges.
- RCA-agent is "strictly intended for academic benchmarking purposes".

### Appendix A: Benchmark details (pp. 14-21)

- Table 5 (p. 14): component levels, failure resources and data types per system. See tables section.
- A.1 License (p. 14): CC BY-NC 4.0 for all telemetry.
- A.2 Systems (p. 14):
  - Telecom: 22 VM operating systems, 8 pods, 13 database services, 12 Redis services, several business services. Candidate root causes are all OSes, pods and databases. Five failure causes in CPU, network, database groups. **No logs**, only traces and metrics.
  - Bank: 14 pods, 6 services, several nodes. Five services run on two pods each, one on four pods. Candidate root causes are the 14 pods. Eight causes in CPU, memory, disk, network, JVM groups. Metrics, traces, logs.
  - Market: 6 nodes, 40 pods, 10 services, each service on 4 pods. Candidates are all 6 nodes, 40 pods and 10 services. If all pods of a service fail it is labelled a service-level failure. 15 causes across CPU, memory, disk, network, process termination. Metrics, traces, logs.
  - All timestamps are in UTC+8.
- A.3 Telemetry (pp. 14-17): all data is CSV.
  - Metrics: `timestamp, cmdb_id, kpi_name, value`. Example KPIs are OS-level (CPU util, sys time, user time, packets in/out), MySQL InnoDB counters, Redis counters. Sample interval in the example is 60 to 120 seconds (p. 15).
  - Traces: `timestamp, cmdb_id, parent_id, span_id, trace_id, duration`. Only timing and call structure. No status code or error field is shown.
  - Logs: `log_id, timestamp, cmdb_id, log_name, value`. The example is JVM GC logs from Tomcat (p. 17). No application error text is shown.
- A.4 (p. 17): motivation for goal-driven RCA. Different situations need different outputs.
- A.5 Data calibration (p. 17):
  - Three SREs with over three years of RCA experience.
  - For each record they took telemetry of the labelled root cause component 30 minutes before and after the labelled time. They plotted KPIs of the resource type named in the label (CPU, memory, network, disk I/O). Anomaly = value outside mean ± 3 standard deviations.
  - When type KPIs showed nothing, they used business KPIs (rr, sr, mrt) plus logs and traces.
  - "We do not verify telemetry for non-root cause components" (p. 17).
  - Records with no clear anomaly on the root cause component were removed.
  - A record was removed if the telemetry point nearest to the labelled time was not the first point of an anomalous run (Figures 10-12, p. 18).
  - Engineers cross-checked each other. They disagreed on 8 of 412 cases ("less than 2%") and resolved all by discussion (p. 17).
- A.6 Query synthesis (pp. 19-20): system prompt asks the LLM to "generate an issue related to DevOps failure diagnosis" that is "realistic enough that an engineer could encounter at work". Rule 1: do not tell the user how to solve it. The seven task specs all have the same input (time range, number of failures). Outputs: task 1 time; task 2 reason; task 3 component; task 4 time + reason; task 5 time + component; task 6 component + reason; task 7 all three.
- A.7 Evaluation (p. 21): answer JSON has one numbered entry per failure, each with datetime (`%Y-%m-%d %H:%M:%S`), component and reason. The model must get all asked elements right for all failures in the window. Extra fields that were not asked are ignored.

### Appendix B: RCA-agent details (pp. 22-24)

- B.1: claimed properties are scalability, clarity, efficiency, generalizability.
- B.2: Controller, Executor and Summary prompts. The rule lists are cut with "..." in the paper, so the full prompts are only in the repository.
- B.3: a "background" prompt per system gives the data schema, all possible root cause reasons and all possible root cause components. The same background is given to sampling methods (p. 23).

### Appendix C: Experimental setup (pp. 25-29)

- C.1 "Why not retrieval-based methods" (p. 25): RAG is hard for RCA because telemetry has no natural features (like function names) to retrieve on. This is about retrieving telemetry pieces. It says nothing about retrieving past incidents.
- C.1 "Why not chain-of-thought" (p. 25, Table 6): asking for step-by-step reasoning made GPT-4o worse in three repeated tries.
- Models were called by API. Llama 3.1 70B was used because the 405B version had no 128K context on Together.AI. For open-source models some prompts were too long, so the number of KPIs was cut further (p. 25).
- A time answer within a one-minute window counts as correct for sampling methods (p. 25).
- C.2: full sampling prompt. It contains a strong hint: if abnormal components are linked by calls, the root cause is "the component at the downstream end of the call chain", and "the number of failures occurring within half an hour does not exceed three" (p. 26).
- C.3 CoT case study (pp. 27-29): Market query for March 21, 2022, 12:00-12:30 on "cloudbed-1". Without CoT GPT-4o answered `productcatalogservice` (correct). With CoT it picked `frontend`, the service with the largest latency, and ignored the trace hint.

### Appendix D: Supplementary analysis (p. 29)

- Which element is hardest? They compare per-element accuracy with random guessing.
- Random guess: reason 11.06%, component 4.92%, time 3.33% (1 in 30 minutes) (p. 29).
- Reason is the hardest element for every method (Table 8).

## Tables and figures explained

**Table 1 (p. 4): data set summary.**

| Dataset | Cases | Unique components | Unique reasons | Size | Lines |
| --- | --- | --- | --- | --- | --- |
| Telecom | 51 | 15 | 5 | 17.6 GB | 154M |
| Bank | 136 | 14 | 8 | 26.4 GB | 248M |
| Market | 148 | 44 | 15 | 24.5 GB | 121M |
| Total | 335 | 73 | 28 | 68.5 GB | 523M |

- Meaning: the label space is small. With only 5 to 15 reasons per system, the same reason must repeat many times (Telecom about 10 cases per reason, Bank 17, Market about 10; my arithmetic). Components also repeat (Telecom 3.4 cases per component, Bank 9.7, Market 3.4).
- Exact (component, reason) pairs are a different story. Possible pairs: Telecom 15 x 5 = 75, Bank 14 x 8 = 112, Market 44 x 15 = 660 (upper bounds, my arithmetic; not all pairs are valid). With 148 Market cases over up to 660 pairs, exact repeats may be rare there. The paper gives no per-pair counts.
- A.2 says Telecom has 22 OSes + 8 pods + 13 databases as candidates (43), but Table 1 shows only 15 unique components in the 51 cases. Market: 56 candidates, 44 appear. Bank: 14 candidates, 14 appear.

**Table 2 (p. 7): accuracy in % of 335 cases.**

| Model | Balanced Correct | Balanced Partial | Oracle Correct | Oracle Partial | Agent Correct | Agent Partial |
| --- | --- | --- | --- | --- | --- | --- |
| Claude 3.5 Sonnet | 3.88 | 18.81 | 5.37 | 17.61 | 11.34 | 17.31 |
| GPT-4o | 3.28 | 14.33 | 6.27 | 15.82 | 8.96 | 17.91 |
| Gemini 1.5 Pro | 6.27 | 24.18 | 7.16 | 23.58 | 2.69 | 6.87 |
| Mistral Large 2 | 3.58 | 6.40 | 4.48 | 10.45 | N/A | N/A |
| Command R+ | 4.18 | 8.96 | 4.78 | 7.46 | N/A | N/A |
| Llama 3.1 Instruct | 2.99 | 14.63 | 3.88 | 14.93 | 3.28 | 5.67 |

- In case counts (my arithmetic): 11.34% = 38 cases, 8.96% = 30, 5.37% = 18, 3.88% = 13. One case is 0.30 points. So the gap between GPT-4o and Claude with oracle sampling (6.27 vs 5.37) is 3 cases. Differences of this size are not reliable without repeated runs.
- The oracle setting gives the model the engineer-chosen KPIs and still gets under 8%. So the problem is not only "finding the right KPI". Reasoning over the data is the limit.
- Claude's "Partial" barely moves across methods (18.81, 17.61, 17.31) while "Correct" triples. The agent turns partly-right answers into fully-right ones. It does not make the model right about more cases.
- Mistral and Command R+ were not run with the agent "due to budget constraints" (p. 7).

**Table 3 (p. 7): accuracy by difficulty.**

| Model | Method | Easy (1 element) | Mid (2) | Hard (3) |
| --- | --- | --- | --- | --- |
| Claude | Oracle | 8.72 | 3.50 | 0.00 |
| Claude | RCA-agent | 16.78 | 9.09 | 0.00 |
| GPT | Oracle | 9.40 | 4.90 | 0.00 |
| GPT | RCA-agent | 13.42 | 6.99 | 0.00 |
| Llama | Oracle | 7.38 | 1.40 | 0.00 |
| Llama | RCA-agent | 6.71 | 0.70 | 0.00 |

- The group sizes are not stated. Working back from the percentages and the 38 correct cases, a consistent split is Easy 149, Mid 143, Hard 43 (my inference: 25/149 = 16.78%, 13/143 = 9.09%). To verify against the data.
- Even on single-element questions the best system is right 1 time in 6. For comparison, random guessing a single element gives 3% to 11% (p. 29). So the best "Easy" score is only a few points above chance for the reason element.
- "Hard = 0%" rests on about 43 cases. It is a strong result but the sample is small.

**Table 4 (p. 8): accuracy on agent runs that had a failed code execution.**

| Model | Correct | Drop |
| --- | --- | --- |
| Claude | 9.31 | 17.90 |
| GPT | 7.56 | 15.63 |
| Gemini | 0.85 | 68.40 |
| Llama | 3.18 | 18.04 |

- Meaning: when at least one code step fails, Gemini almost never recovers. Claude and GPT lose a little.
- The text on p. 8 says Claude and GPT decline "15.6% and 17.9%, respectively". The table has them the other way round. One of the two is wrong.
- Llama: 3.28 to 3.18 is a 3% relative drop by my arithmetic, not 18.04%. Either the table is wrong or the extraction is garbled. To verify in the PDF.

**Table 5 (p. 14): composition.**

| Dataset | Component level | Failure resource | Data type |
| --- | --- | --- | --- |
| Telecom | os, pod, db | cpu, net, db | trace, metric |
| Bank | pod | cpu, mem, io, net, jvm | log, trace, metric |
| Market | node, pod, service | cpu, mem, io, net, process | log, trace, metric |

- All fault types are resource-level faults (CPU, memory, I/O, network, JVM, process kill). There are no code bugs, config errors or deployment errors.

**Table 6 (p. 25): GPT-4o with and without CoT, three tries.**

| | Balanced Original | Balanced CoT | Oracle Original | Oracle CoT |
| --- | --- | --- | --- | --- |
| Try-1 | 3.28 | 2.39 | 6.27 | 4.48 |
| Try-2 | 3.28 | 2.99 | 6.27 | 5.37 |
| Try-3 | 3.58 | 2.69 | 5.37 | 5.37 |
| Median | 3.58 | 2.99 | 6.27 | 5.37 |

- Meaning: run-to-run spread is about 0.3 to 0.9 points (1 to 3 cases). CoT is lower by about 0.6 to 1.8 points. With swings this small the CoT effect is weak evidence.
- The "Median" row for Balanced is not the median. The median of 3.28, 3.28, 3.58 is 3.28, and of 2.39, 2.99, 2.69 is 2.69. The table shows the maximum. Table 2 reports 3.28 for GPT-4o balanced, which matches the true median.
- This is the only place in the paper that shows repeated runs.

**Table 7 (p. 25): model checkpoints.** claude-3-5-sonnet-20240620, gpt-4o-20240513, gemini-1.5-pro-exp-0801, mistral-large-instruct-2407, command-r-plus-08-2024, meta-llama-70B-instruct.

**Table 8 (p. 29): per-element accuracy (%) and gain over random.**

| Type | Model | R | C | T | Delta R | Delta C | Delta T |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Oracle | Claude | 12.56 | 13.54 | 11.30 | +1.50 | +8.62 | +7.97 |
| Oracle | GPT-4o | 13.39 | 12.56 | 12.14 | +2.33 | +7.64 | +8.81 |
| Oracle | Llama | 11.30 | 11.72 | 6.70 | +0.24 | +6.80 | +3.37 |
| Agent | Claude | 19.67 | 18.00 | 14.23 | +8.61 | +13.08 | +10.90 |
| Agent | GPT-4o | 18.00 | 14.65 | 13.39 | +6.94 | +9.73 | +10.06 |
| Agent | Llama | 7.53 | 3.35 | 2.51 | -3.53 | -1.57 | -0.82 |
| Random | - | 11.06 | 4.92 | 3.33 | | | |

- Meaning: with sampled telemetry in the prompt, models guess the reason at almost chance level (+0.2 to +2.3 points over random). Even the best agent is only 8.6 points over chance on reason.
- The reason ("why") is exactly what a similar past incident would tell you. This is the element where incident memory has the most room to help.
- Llama with the agent is below random on all three elements, because many runs fail before giving an answer.
- The denominator for these percentages is not stated (all 335 cases, or only cases where that element was asked).

**Figures.** The extracted text has captions only.
- Figure 1 (p. 2): overview. Failures spread across services; query asks for time / component / reason.
- Figure 2 (p. 4): composition by size. Values not recoverable.
- Figure 3 (p. 4): the four-stage build workflow.
- Figure 4 (p. 5): RCA-agent structure.
- Figure 5 (p. 7): accuracy per system. Text says Telecom is highest for all models and gains most from oracle and agent. Values not recoverable.
- Figure 6 (p. 8): left, number of reasoning steps; right, accuracy by step count. Text: about half of runs end within 10 steps, accuracy is higher past 10 steps, Claude gets about 20% on runs within 5 steps.
- Figure 7 (p. 9): summarised reasoning chain of the Bank case study.
- Figures 8-9 (pp. 15-16): example KPI series and trace dependency graph.
- Figures 10-12 (p. 18): calibration examples. Figure 10 and 12 are kept (label time equals the first anomalous point). Figure 11 is removed (label time falls on a normal point).

## Key findings to cite (with page numbers)

- OpenRCA has 335 failure cases from three systems with 68.5 GB and 523M lines of telemetry (Table 1, p. 4).
- Source is the AIOps Challenge series. 1,753 raw failure records were cut to 412 by down-sampling, then to 335 by manual checking (p. 4).
- Three SREs removed records whose label could not be confirmed from the telemetry. They disagreed on 8 of 412 cases (p. 17).
- Best accuracy is 11.34% (Claude 3.5 Sonnet + RCA-agent). With oracle KPIs in the prompt the best is 7.16% (Gemini 1.5 Pro) (Table 2, p. 7).
- No model solves any query that asks for all three elements (Table 3, p. 7).
- Accuracy at least halves from one to two asked elements (p. 7).
- Oracle sampling cuts KPIs from 1263 to 53, a 95% reduction (p. 6).
- Random-guess accuracy: reason 11.06%, component 4.92%, time 3.33% (p. 29).
- The failure reason is the hardest element. With oracle sampling models are +0.24 to +2.33 points over random on reason (Table 8, p. 29).
- Gemini is the best sampling model but the worst agent (2.69%), and drops 68.4% on runs with a failed execution (Table 2 p. 7, Table 4 p. 8).
- Chain-of-thought prompting lowered GPT-4o accuracy in three repeated tries (Table 6, p. 25).
- Queries are synthetic because real failure reports were not available (p. 5, p. 9).
- Telemetry license is CC BY-NC 4.0 (p. 10, p. 14).

## Quotable sentences

> "OpenRCA includes 335 failures from three enterprise software systems, along with over 68 GB of telemetry data (logs, metrics, and traces)." (p. 1; spaces restored, the extraction ran words together)

> "Even with the specially designed RCA-agent, the best-performing model, Claude 3.5, solved only 11.34% failure cases." (p. 1; spaces restored)

> "More importantly, there is a significant amount of 'dirty' data, such as missing telemetry data, mismatched failure reasons, inconsistent failure times, and incorrect root cause labels." (p. 4; spaces restored)

> "we synthesize queries in natural language from failure records because (1) real failure queries are usually unavailable" (p. 5; spaces restored)

> "due to privacy and security concerns, OpenRCA is currently unable to gather first-hand failure reports from users or engineers." (p. 9; spaces restored)

> "We do not verify telemetry for non-root cause components." (p. 17)

> "RCA faces challenges in identifying effective retrieval strategies due to the absence of such features in telemetry data." (p. 25; spaces restored)

> "Typically, the number of failures occurring within half an hour does not exceed three." (p. 26, inside the prompt)

All quotes should be checked against the PDF for exact spacing and punctuation before use.

## Methodology weaknesses and things glossed over

- **"Real-world failures" is never defined.** The paper says the systems are real and the failures are "real-world" (p. 2, p. 3). It never says whether failures happened naturally in production or were injected. Signs inside the paper point to injection: a closed list of 5 / 8 / 15 resource-level reasons (p. 14); reason names such as "container read I/O load" (p. 18); Market service names `frontend`, `checkoutservice`, `recommendationservice`, `productcatalogservice` on a test bed called `cloudbed-1` (pp. 27-28), which are Online Boutique service names; a prompt stating at most three failures per half hour (p. 26). This is my reading, not a statement in the paper. If true, OpenRCA is also fault injection, only on larger or more realistic deployments. This matters a lot for R1.3 and R2.8.
- **Labels come from the challenge organisers, then filtered.** The original labels were not made by the authors. The three SREs only kept or removed records; they did not relabel (p. 4, p. 17).
- **Selection bias from calibration.** Records were kept only when the root cause component itself shows a clear anomaly (mean ± 3 SD) in a KPI of the labelled resource type, starting exactly at the labelled time (p. 17). Hard cases, where the root cause is silent and only downstream services look bad, were removed. The benchmark is therefore easier than real RCA in one way, and a simple detector on resource KPIs could do well. The paper does not test such a detector.
- **No classical RCA baselines.** No causal-discovery, graph or statistical method is run, although the paper cites many (p. 1). So "11.34%" cannot be compared with non-LLM methods on the same cases.
- **One query per case, goal picked at random.** Each case is tested on only one of seven goals (p. 5). Per-goal results rest on about 48 cases on average. The difficulty groups mix different cases, so "Easy vs Hard" compares different failures, not the same failure asked in different ways.
- **Hints in the input.** The query gives the 30-minute window and the number of failures (p. 5). The prompt gives the full list of candidate components and reasons (p. 3). The prompt also states that the root cause is at the downstream end of the call chain (p. 26). None of this exists in real on-call work.
- **Oracle KPIs are label-derived.** The "golden" KPIs were chosen by engineers during benchmark building (p. 6). The authors say this is unrealistic. They do not say whether golden KPIs are per system or per failure type.
- **Almost no repeated runs.** Balanced sampling: three runs, median. Table 6 shows three tries for GPT-4o. Oracle and RCA-agent results in Table 2 look like single runs. No temperature, no seeds, no confidence intervals. Run-to-run swing of 1 to 3 cases (Table 6) is the same size as several model-to-model gaps.
- **Small counts.** 38 solved cases carry the headline. Per-system and per-difficulty results rest on far fewer.
- **No cost data.** Tokens, dollars, wall time and number of steps per query are not reported (only "around 100K tokens" for sampling prompts, p. 6). "Budget constraints" stopped two models from the agent run (p. 7).
- **Time tolerance for the agent is unclear.** The one-minute tolerance is described for sampling methods (p. 6, p. 25). The paper does not say what tolerance the agent gets. Random-guess time accuracy of 1/30 assumes minute resolution.
- **Down-sampling is not described.** How 1,753 became 412 is not explained (p. 4). If it was random, time gaps between kept cases grow and repeat structure changes.
- **Data contamination.** AIOps Challenge data has been public for years. The paper mentions contamination only as a reason to update later (p. 3). With 3% to 11% accuracy it is not the main issue today, but it is not measured.
- **Numbers that do not agree.** Table 4 vs text on which of Claude and GPT drops 15.6% vs 17.9% (p. 8). Llama's 18.04% drop does not match 3.28 to 3.18. The "Median" row of Table 6 is not the median for Balanced (p. 25). GPT-4 (p. 5) vs GPT-4o (p. 19) for query writing.
- **Component counts.** A.2 lists 43 candidate components for Telecom but only 15 appear as root causes (p. 14, p. 4). If the prompt lists all 43, the true random-guess rate is lower than the 1/15 used in Appendix D.
- **Partial score is loose.** "At least one required element is correct" (p. 7) can be reached by chance, as the authors admit (p. 29).
- **Telemetry is thin for "why".** Traces have no status or error field in the shown schema (p. 15). Log examples are GC logs (p. 17). Telecom has no logs at all (p. 14).
- **Prompts are cut.** Rule lists end with "..." (pp. 19, 22, 23). Full prompts need the repository.
- **Query checking is vague.** "verified by human annotators" (p. 5) with no count, no criteria, no agreement number.

## Open questions the paper leaves

- Does knowing about earlier failures on the same system help? The paper treats every case as independent. No memory, no few-shot examples from past cases, no retrieval of past incidents. Our framing (a) can test this directly: order cases by timestamp, give the agent the labelled cases before the current one, and measure the change per element. The reason element is the natural target (near chance today, p. 29).
- When would memory hurt? Likely when an earlier case shares the reason but not the component, or the same component with a different reason. The per-pair repeat counts are not in the paper, so this needs the data.
- How often do (component, reason) pairs repeat in each system, and how far apart in time? Not reported. We must compute it from the label files before we commit to this data set.
- Are the failures injected? If yes, are they injected on a schedule that a time-ordered memory could exploit as a shortcut (for example, the same fault type cycling through pods)? This would be a leakage risk for any memory study.
- How would a simple non-LLM detector score, given that kept cases all have a clear anomaly on the root cause component in the labelled resource KPI? This is a benchmark-validity question that fits framing (b).
- How stable are agent results across repeated runs? Not measured for the agent.
- What does a solved case cost in tokens, dollars and time? Not measured. We could report it (R2.7).
- Would real incident text change the task? The authors name this as future work (p. 9). We could attach ticket-like text to past cases, but that text would be synthetic, which brings back R1.3 / R2.4.
- Do results change if all seven goals are asked for every case? This would separate case difficulty from question difficulty.

## How we can use it

- **Related-work sentence (draft):** "OpenRCA frames RCA as a goal-driven question over logs, metrics and traces from three AIOps Challenge systems, and reports that the best LLM agent solves 11.34% of 335 cases (Xu et al., 2025). Each case is solved in isolation, with no access to earlier failures of the same system, and queries are synthetic because real failure reports could not be released."
- **Method to borrow:**
  - The three-element label (time, component, reason) and all-or-nothing scoring, plus per-element accuracy against a random-guess baseline (Appendix D). The per-element view is the right way to show where memory helps.
  - Closed candidate lists in the prompt to avoid an LLM judge. This removes the judge problem (R3.9) for this part of the evaluation.
  - The calibration protocol (three engineers, removal rules, 8/412 disagreement) as a model for how to report label checking.
- **Compare with our results:** Run the released RCA-agent as the no-memory baseline. Add retrieved past cases (strictly earlier by timestamp) as the treatment. Report change in Correct, and in R / C / T accuracy, per system. Re-score the baseline on exactly the same cases as the treatment. Repeat runs and give intervals, since the paper's own numbers swing by 1 to 3 cases.
- **Weakness or reviewer comment of ours it helps fix:**
  - **R1.3, R2.8 (real vs synthetic telemetry):** partly. OpenRCA is accepted by the community as "real-world" and comes from telecom, bank and market systems. But the paper does not show that the failures are natural, and signs point to injection. We should not write "real production failures" based on this paper. Safer wording: "telemetry from three enterprise-style systems released by the AIOps Challenge". Check the challenge documents first.
  - **N.1 (novelty):** yes. The paper never uses past incidents. It even argues retrieval is hard for RCA (p. 25), meaning telemetry retrieval. Its own limitation says no incident text exists (p. 9). "When does incident memory help or hurt on OpenRCA" is not answered here.
  - **R3.1, R3.12 (multiple runs):** the paper is weak here, so doing repeated runs on the same benchmark is a clear improvement we can claim.
  - **R2.7 (cost):** not reported in the paper. We can add it.
  - **R1.1, R1.10, R2.3 (human judgments):** no help. No human study of usefulness.
- **Limits for our use:**
  - No incident text, no tickets, no history. A "past incident" in OpenRCA is only a label tuple (time, component, reason) plus the telemetry around it. Any ticket text we add is synthetic.
  - License is CC BY-NC 4.0 with share-alike wording (p. 10). Fine for research. Any derived data we release should keep the same license.
  - Small N per system (51 / 136 / 148). In a time-ordered design the first cases have no memory, so the usable test set is smaller.
  - Telecom has no logs.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The RCA-agent design is directly relevant: the LLM never reads raw telemetry. It writes Python that loads CSV metrics, traces and logs, and reasons over the printed results (p. 5). The same pattern applies to large kernel traces (LTTng, perf, eBPF output), which also do not fit in a context window.
- The paper shows a trade-off for this pattern: it scales to large data but needs a model that recovers from code errors (Table 4, p. 8). Any trace-analysis agent should log failed executions and report accuracy with and without them.
- Putting about 100K tokens of sampled telemetry in the prompt performs worse than code execution (Table 2, p. 7). This supports tool-based access over raw-dump prompting for metric and trace analysis.
- Agents stop early: about half of runs end within 10 steps, while longer runs are more accurate (Figure 6, p. 8). This matches the pattern of agents skipping optional work. Required analysis steps should be enforced by the harness, not only asked for in the prompt.
- The metrics are OS-level and middleware KPIs (CPU util, sys/user time, network packets, InnoDB, Redis, JVM GC) at 1 to 2 minute intervals (pp. 14-17). There is no kernel-level or syscall-level tracing. The "reason" labels (CPU, memory, I/O, network) are the kind of cause that kernel tracing could confirm, but this data cannot test that.

## To verify

- Pages, URL (OpenReview) and DOI for the ICLR 2025 proceedings entry. Not in the text.
- Repository URL. The paper only says "available at GitHub" (p. 2 footnote); the link target was lost in extraction. The task hint says github.com/microsoft/OpenRCA. Also check the license of the code (the paper states only the data license).
- Whether failures are injected or natural, and which AIOps Challenge year each system comes from. Not stated in the paper. Check the AIOps Challenge documents and the repository README.
- Exact dates covered by each system, and whether the Telecom data has absolute timestamps like Bank and Market. Needed for a time-ordered memory design.
- Counts of repeated (component, reason) pairs and of repeated reasons per system, with time gaps. Compute from the label files; the paper gives only unique counts (Table 1).
- Difficulty group sizes (my inference: Easy 149, Mid 143, Hard 43) and the number of cases per task type.
- Table 4 (p. 8): Claude vs GPT drop values are swapped between table and text; Llama's 18.04% drop does not match 3.28 to 3.18. Check the PDF, the table was extracted out of place.
- Table 6 (p. 25): "Median" row for Balanced does not equal the median of the three tries. Check the PDF.
- Figures 2, 5 and 6: values are not in the extracted text. Per-system accuracy (Figure 5) is important for us and must be read from the PDF.
- Time tolerance used when scoring the RCA-agent (one minute, as for sampling methods?). Check the evaluation script.
- Whether golden KPIs (53) are defined per system or per failure type, and whether they are in the release.
- Which component list is put in the prompt for Telecom (15 seen in labels, or all 43 candidates from A.2).
- Whether the query-writing model was GPT-4 (p. 5) or GPT-4o (p. 19).
- Exact wording and spacing of all quotes. The extraction joined many words.
