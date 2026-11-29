# OpsAgent: an evolving multi-agent system for incident management

## Citation

- **APA:** Luo, Y., Jiang, J., Feng, J., Tao, L., Zhang, Q., Wen, X., Sun, Y., Zhang, S., Liu, T., Zhang, W., & Pei, D. (2025). OpsAgent: An Evolving Multi-agent System for Incident Management in Microservices. {venue, arXiv id and DOI: to verify, see "To verify"}
- **In-text:** (Luo et al., 2025)
- **PDF:** `referenced-research-papers/Luo_2025_OpsAgent.pdf`
- **Version:** Preprint. The page header of our copy reads "ASE '26, October 12-16, 2026, Munich, Germany" (p. 2), and the code link is an anonymous repository (p. 2, p. 10). This looks like a submission formatted in the ASE template. Acceptance is not confirmed. Page numbers below are pages 1-12 of this copy and may differ in a published version.
- **Cite key:** luo2025opsagent

```bibtex
@misc{luo2025opsagent,
  author  = {Luo, Yu and Jiang, Jiamin and Feng, Jingfei and Tao, Lei and Zhang, Qingliang and Wen, Xidao and Sun, Yongqian and Zhang, Shenglin and Liu, Tong and Zhang, Wenjie and Pei, Dan},
  title   = {OpsAgent: An Evolving Multi-agent System for Incident Management in Microservices},
  journal = {},
  year    = {2025},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Author order is read from the title block (p. 1), row by row. The arXiv id 2510.24145 and the year 2025 come from the search metadata, not from the paper text. Both are to verify.

## Why it matters for our paper (2-4 lines)

OpsAgent is an incident-level RCA system with a memory of past diagnoses, tested on a public benchmark (OpenRCA) with fault ground truth. It has a with/without-memory ablation, so it is direct prior work for framing (a) "when does incident memory help RCA". Its memory is made of lessons the agent wrote about its own correct diagnoses. It is not human-written tickets, which is where our work differs. Use it in related work and in the comparison with incident-level systems (R1.5). Its evaluation gaps (no variance, random split, time-only cost) are useful examples for framing (b).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Method paper with a benchmark evaluation and an industrial deployment report |
| Data source | OpenRCA benchmark (public). Private: Lenovo production incidents |
| Scope (country, system, domain) | Microservice incident management. OpenRCA systems: Telecom, Bank, Market. Deployment: Lenovo, about 2.5 x 10^4 infrastructure instances (p. 8) |
| Period | OpenRCA period not stated. Deployment: 53 days, dates not given (p. 8) |
| Sample size (N, unit) | OpenRCA: 335 incident cases, over 68 GB telemetry (p. 6). Random split 60% train, rest test (p. 7). Test set works out to 133 cases (my calculation, see tables section). Deployment: 10,492 incidents; 150 sampled for human rating (p. 8, p. 9) |
| Main method | Three task agents (anomaly detection, failure triage, root cause localization) plus an orchestrator, on a 14B open model. Rule-based data processor turns metrics, logs, traces into text. Cross-review between agents. "Self-evolution" = PPO fine-tuning plus a reflection memory used by RAG |
| Evaluation (metric, baseline) | Correct (all requested subtasks right) and Partial (at least one right), in %, plus seconds per case. Baselines: CoT, ReAct, Reflexion, RCA-Agent (Claude 3.5 Sonnet), ART (p. 6-7) |
| Main finding (one line, with number) | With Qwen2.5-14B, OpsAgent gets 16.54% Correct and 41.35% Partial on average, against 11.28% and 32.33% for RCA-Agent with Claude 3.5 Sonnet (Table 1, p. 7). Removing the reflection memory drops this to 10.53% and 26.32% (Table 2, p. 8) |

## Section-by-section notes

### Abstract (p. 1)

- Claims existing automated incident management (IM) does not generalize, is hard to interpret, and is costly to deploy.
- OpsAgent is described as "lightweight" and "self-evolving". Three parts: a training-free data processor, multi-agent collaboration, and a "dual self-evolution mechanism" (model updates inside, experience accumulation outside).
- Claims state-of-the-art on OpenRCA and a deployment at Lenovo.

### 1. Introduction (p. 1-2)

- Motivating example: a Google Cloud outage on June 12, 2025 that lasted nearly eight hours and hit more than 80 GCP services (p. 1).
- IM is defined as three tasks: anomaly detection (AD), failure triage (FT), root cause localization (RCL) (p. 1).
- Two groups of prior work. Deep learning methods are black boxes and need per-system training data. LLM methods either diagnose from incident titles and summaries or match to similar past cases (p. 1).
- The paper criticizes retrieval-of-past-incidents methods directly. It says that without step-wise inference over raw telemetry, "the pipeline skews toward shallow similarity matching, which limits accuracy and offers no mechanism to accumulate expertise through continued usage" (p. 2). The cited targets are Ahmed et al., RCACopilot, and Zhang et al. (ICL with GPT-4). This criticism also applies to a ticket-retrieval system like ours, so we need an answer to it.
- Three challenges: C1 generalize over different systems, C2 interpretable reasoning, C3 continual capability growth (p. 2).
- On C3 the authors say parameter updates alone are "often unstable" and external knowledge alone (SOPs, knowledge base) "limits the improvement of the agent's intrinsic reasoning capability" (p. 2). This is the argument for using both. No evidence is given here for either claim.
- Reasoning core is a 14B-parameter model (p. 2).
- Contributions: the system, the dual self-evolution mechanism, the OpenRCA evaluation plus Lenovo deployment. Code, prompts and data are said to be released at an anonymous link (p. 2).

### 2. Background (p. 3)

- 2.1 defines metrics, logs, traces in the usual way.
- 2.2 describes PPO: a policy-gradient method with a clipped objective that limits how far each update moves the policy.
- 2.3 describes RAG.
- 2.4 Problem definition. Input is a natural-language query q plus telemetry X = (metrics, logs, traces). The query can ask for any mix of the three subtasks. AD outputs the "root cause occurrence time" t, meaning the earliest timestamp where anomalous behavior starts. FT picks one failure type from a fixed list. RCL picks one faulty component from a fixed candidate list (nodes, services, pods). Both FT and RCL are closed-set choices. This matters when reading the accuracy numbers: the answer space is small and known in advance.

### 3. Methodology (p. 3-6)

**3.1 Overview (p. 3).** Three modules, one per challenge. Model is a 14B open-source model.

**3.2 Training-free data processor (p. 3-4).** Turns raw telemetry into text so all agents read the same evidence.

- Metrics (p. 4): (1) 3-sigma rule in a sliding window, keep the deviation score in units of sigma. (2) A pre-trained CNN labels the anomaly shape (spike, steady increase, level shift) using 20 steps before and 10 after. (3) Write each anomaly as text `<service_instance, metric_name, anomaly_pattern: timestamp, deviation_score = k sigma>`. Keep the top-5 pods and top-5 metrics by summed deviation score.
- Footnote 2 (p. 4): the authors trained this CNN themselves, following PatternMatcher. So the processor is not fully training-free. The training data for the CNN is not stated.
- Logs (p. 4): (1) keyword filter with a fixed word list (fatal, error, crash, fail). (2) Drain3 templates, ranked by TF-IDF. Keep templates above the 80th percentile. Remove duplicates of the same template within one minute, keeping the earliest.
- Traces (p. 4): (1) mark a span as high latency if it is above the 95th percentile for its call type. (2) Group high-latency spans in 60 s windows per callee, giving `<time_interval, callee, count, max_latency, callers>`. Also count three-hop call paths (grandparent, caller, callee) among high-latency spans.
- What this means: the LLM never sees raw numbers. All accuracy later depends on these fixed filters keeping the right signal. A fault that does not show as a 3-sigma metric change, an error keyword, or a p95 latency span is invisible to the agents.

**3.3 Multi-agent collaboration (p. 4-5).**

- Workflow: an Intent Interpreter extracts the time window and requested tasks. The Orchestrator fetches telemetry and runs the data processor. Three expert agents (Anomaly Sentinel for AD, Failure Diagnoser for FT, Root Detective for RCL) reason in parallel over the same text with chain-of-thought prompts. Roles are split by task, not by data type, so each agent sees all three modalities (p. 4).
- Cross-review: each agent's answer and reasoning go to the other two agents. They return short advice on weak evidence, unclear reasoning, and other possible causes. Then each agent refines its answer. All messages go into the Root Cause Report (p. 5). The number of review rounds is not stated.
- Online and offline (p. 5): in production, engineers act on the report. A successful mitigation confirms the diagnosis. A failed mitigation triggers re-analysis: the Orchestrator adds "previous diagnosis was incorrect" to the query and runs again, "until a diagnosis is confirmed by successful mitigation". Accumulated reports feed the self-evolution step offline.

**3.4 Self-evolution mechanism (p. 5-6).** This is the part that matters most for us.

- 3.4.1 PPO training (p. 5-6). The three expert agents are fine-tuned with PPO. Reward = accuracy part (5 if the diagnosis is correct, 0 otherwise) combined with a reasoning-quality part. Reasoning quality is scored by a separate judge model, Qwen3-235B-A22B, on four dimensions (consistency, clarity, relevance, rationality), each 0-5, then averaged. A coefficient alpha in [0, 1] weights the two parts. Each agent is updated separately.
  - Not given: the exact reward formula, the alpha value used, whether full weights or adapters are trained, learning rate, number of updates, GPU time.
  - The judge is a much larger model than the 14B agent. The paper says this adds "only limited additional cost" (p. 6) but gives no number.
- 3.4.2 Reflection, the memory (p. 6).
  - **What is stored:** after an agent completes a task correctly, it "reflects on its reasoning trajectory and outcome, abstracting reusable knowledge, such as characteristic symptom-root cause patterns". Each entry is a pair `<symptoms, experience>`. The symptoms text is the retrieval key. So the memory holds distilled lessons written by the LLM about its own past correct diagnoses. It does not hold human-written tickets, raw telemetry, or full past cases.
  - **Only correct cases go in:** "only validated trajectories contribute to future reasoning". Failed diagnoses are not stored, so the memory has no "what not to do" entries.
  - **How it is stored:** embedded with a Sentence-Transformer and kept in a faiss vector index. The exact embedding model is not named. Each of the three agents has its own knowledge base.
  - **How it is retrieved:** for a new case the agent first writes a symptom key from the data descriptions, then queries its own knowledge base and puts the retrieved experiences into its prompt. Top-k and any similarity threshold are not stated.
  - **Maintenance:** entries with the same symptom key are merged. If two conflict, "the newer replaces the older to account for obsolete practices". If they agree, they are merged. How "conflict" is detected (by an LLM or by a rule) is not stated.
  - **Empty memory:** if retrieval fails, the agent uses plain chain-of-thought.
  - **Time order and leakage:** the paper does not say the memory is built in time order. The benchmark split is random (p. 7), see section 4.1.4 below.

### 4. Experiments (p. 6-8)

**4.1.1 Datasets (p. 6).** OpenRCA only: 335 incident cases, 3 systems, over 68 GB telemetry. Telecom: 5 failure types, 43 candidate components. Bank: 8 failure types, 14 components. Market: 15 failure types, 56 components. The paper says the labels were checked by 3 engineers and that the systems are "deployed in the real-world environment". Cases per system are not given in this paper.

**4.1.2 Baselines (p. 6-7).**

- IM-specific: ART (deep learning) and RCA-Agent (the official OpenRCA agent). General: CoT, ReAct, Reflexion.
- RCA-Agent is run only with Claude 3.5 Sonnet because it "becomes ineffective when instantiated with <=20B-scale models" (p. 7). The other LLM methods run on three small models: Qwen2.5-14B-Instruct-1M, gpt-oss-20b, Phi-3-medium-128k-instruct.
- Excluded: DeepHunt, DiagFusion, mABC, ICL_RCA, COMET (do not cover all three tasks), RCACopilot (not open source) (p. 7).
- No baseline is a retrieval-of-past-incidents method. So the paper's claim that such methods are "shallow similarity matching" is never tested.

**4.1.3 Evaluation metrics (p. 7).** How correctness is scored:

- AD is correct if the predicted time is within 60 seconds of the label.
- FT and RCL are correct only on an exact Top-1 match with the label.
- Correct = share of queries where every requested subtask is right. Partial = share of queries where at least one requested subtask is right.
- Scoring is rule-based against ground truth. No LLM judge is used for accuracy. The LLM judge appears only inside the PPO reward.

**4.1.4 Implementations (p. 7).** Python 3.10.16, PyTorch 2.6.0, Transformers 4.51.1. "We perform a random split, assigning 60% of the data to the training set and the remainder to the test set." Hardware: 16-core Xeon Gold 5416S, 376 GB RAM, 8 GPUs with 48 GB each. "We repeated each experiment five times and reported the average performance." No standard deviation or confidence interval appears anywhere.

**4.2 Performance evaluation (p. 7-8).** See Table 1 below. The text claims OpsAgent beats the previous best "by 46.63% in Correct and 27.90% in Partial" (p. 7). These are relative gains over RCA-Agent. Runtime: OpsAgent takes about 1 minute per case; RCA-Agent close to 5 minutes (p. 8).

**4.3 Ablation study (p. 8).** Four variants: A1 no data processor, A2 no cross-review, A3 no reflection (PPO only), A4 no PPO (reflection only). See Table 2 below. The text says both A3 and A4 have "lower Correct/Partial across systems", but the table only shows the average, so the per-system claim cannot be checked.

**4.4 Self-evolution evaluation (p. 8).** Training budget is varied (0, 20, 40, 60% of cases) and the same held-out test set is scored. See Table 3 below.

### 5. Discussion (p. 8-10)

**5.1 Deployment (p. 8-9).**

- Lenovo production, Qwen2.5-14B-Instruct-1M, VictoriaMetrics for metrics and OpenTelemetry for logs and traces. 10,492 incidents in 53 days (p. 8).
- Overall accuracy 84.09%. Accuracy here means the final validated report names the right cause and component, checked by engineer-confirmed mitigation (p. 8-9).
- The authors say this is higher than Table 1 because production queries carry more context, such as alert information, which "narrows the search space" (p. 9).
- Manual handling: "3 experienced OCEs for about 2.5 hours" per incident. OpsAgent: 126 seconds (p. 9). No source for the manual figure is given.
- About 70% of incidents were routine (for example Disk Space Exhaustion, Proxy Misconfiguration): 97% accuracy, 30 seconds on average. The rest got up to three re-analysis rounds and reached only 54% (p. 9). Check: 0.70 x 97 + 0.30 x 54 = 84.1, which matches the 84.09% headline (my calculation).
- Self-evolution in production is reported only as an observation: some incidents that first needed several rounds were later solved in one attempt (p. 9). No numbers, no curve over time.

**5.2 Case study (p. 9).** One anonymized disk-space case on `db-03`. Disk utilization rise, "No space left on device" logs, and slow spans from `order-service` to `db-03` all point to the same place. This is an easy case where every signal agrees. The confirmed case is then fed back for self-evolution.

**5.3 Interpretability in deployment (p. 9-10).** Three frontline engineers who use the system rated 150 randomly sampled reports on a 1-5 scale. Mean scores: consistency 4.6, clarity 4.3, relevance 4.7, rationality 4.0 (p. 9). No inter-rater agreement, no spread, no comparison system.

**5.4 Lessons learned (p. 10).** Two lessons: engineers need the evidence trail, not only the answer; static systems degrade as new incident types appear, so validated outcomes must be fed back. Both are stated without data.

### 6. Related work (p. 10)

- 6.1 Deep learning IM: overfits to one system, black box, static.
- 6.2 LLM IM: Ahmed et al. fine-tuned GPT-3.x on titles and summaries; RCACopilot and Zhang et al. retrieve similar past incidents for few-shot prompts. Criticism: "surface-level similarity matching", no transparent reasoning, closed models.
- Multi-agent IM: mABC, TrioXpert, D-Bot. On OpenRCA, the paper says even top closed models "only achieve 11.34% accuracy" (p. 10).
- Table 4 compares categories on four yes/no properties. The symbols were lost in text extraction.

### 7. Conclusion (p. 10)

Restates the three modules and the four claimed properties. No limitations and no future work are listed.

### 8. Data availability (p. 10)

Code, prompts and data at `https://anonymous.4open.science/r/OpsAgent-CCC0`. Not checked by us.

### Missing sections

There is no threats-to-validity section, no limitations section, no future-work section, and no appendix. References are on p. 11-12.

## Tables and figures explained

**Table 1 (p. 7): comparison with baselines.** Values are % of test queries. Last column is seconds per case.

| Seed LLM | Method | Avg Correct | Avg Partial | s/case |
| --- | --- | --- | --- | --- |
| Qwen2.5-14B | OpsAgent | 16.54 | 41.35 | 71.18 |
| Qwen2.5-14B | CoT | 1.50 | 9.77 | 16.83 |
| Qwen2.5-14B | ReAct | 0.75 | 6.01 | 164.24 |
| Qwen2.5-14B | Reflexion | 2.26 | 8.27 | 241.55 |
| gpt-oss-20b | OpsAgent | 11.28 | 20.30 | 53.48 |
| Phi-3-medium | OpsAgent | 3.01 | 13.53 | 57.94 |
| Claude 3.5 Sonnet | RCA-Agent | 11.28 | 32.33 | 287.71 |
| (none) | ART | 0.75 | 17.29 | 2.27 |

Per-system values for OpsAgent on Qwen2.5-14B: Telecom 30.00 / 45.00, Bank 18.52 / 40.74, Market 10.17 / 40.68 (Correct / Partial).

What the numbers mean:

- The task is very hard. The best system solves about 1 query in 6 fully. More than half of the queries get no subtask right even for the best system (Partial 41.35%).
- Test set size (my calculation, not stated in the paper). The per-system values are exact fractions of 20 (Telecom), 54 (Bank) and 59 (Market). For example 18.52% = 10/54 and 10.17% = 6/59. That gives 133 test cases, and the averages are exact fractions of 133: 16.54% = 22/133 and 41.35% = 55/133. So the average is over all test cases together, not a mean of the three systems.
- In counts, the headline gap is small. OpsAgent 22 fully correct cases against RCA-Agent 15 (11.28% = 15/133). The "46.63%" gain is 7 cases.
- On Telecom the test set is 20 cases. 30% against 20% for RCA-Agent is 6 cases against 4.
- The comparison is not like for like. OpsAgent used 60% of the cases for PPO and for building its memory. RCA-Agent, CoT, ReAct, Reflexion used no training cases. The fair zero-training comparison is OpsAgent (0%) at 8.27% Correct (Table 2), which is below RCA-Agent's 11.28%. The models also differ (14B open model against Claude 3.5 Sonnet), so this goes in both directions.
- Backbone sensitivity is large. Same system, different small model: 16.54%, 11.28%, 3.01% Correct. The paper does not say whether the gpt-oss and Phi rows also had PPO and reflection applied.
- Cost: s/case is the only cost measure. OpsAgent is about 4 times slower than CoT and about 4 times faster than RCA-Agent. The time for PPO training, memory building and the judge model is not included.
- Extraction note: some cells were glued together in the text file (for example "41.3571.18"). I split them by the two-decimal pattern. See "To verify".

**Table 2 (p. 8): ablation, Qwen2.5-14B, dataset average.**

| Variant | Correct | Partial | Count out of 133 (my calculation) |
| --- | --- | --- | --- |
| A1: w/o data processor | 2.26 | 6.02 | 3 / 8 |
| A2: w/o cross-review | 6.77 | 21.80 | 9 / 29 |
| A3: w/o reflection (PPO only) | 10.53 | 26.32 | 14 / 35 |
| A4: w/o PPO (reflection only) | 12.78 | 33.08 | 17 / 44 |
| OpsAgent (0%), no self-evolution | 8.27 | 27.07 | 11 / 36 |
| OpsAgent (60%), full | 16.54 | 41.35 | 22 / 55 |

What the numbers mean for the memory question:

- Memory on top of PPO: full against A3 is +6.01 points Correct (22 against 14 cases) and +15.03 points Partial (55 against 35 cases).
- Memory alone: A4 against OpsAgent (0%) is +4.51 points Correct (17 against 11 cases) and +6.01 points Partial (44 against 36).
- PPO alone: A3 against OpsAgent (0%) is +2.26 points Correct (14 against 11) and -0.75 points Partial (35 against 36). So PPO without memory slightly lowers Partial. The paper does not mention this.
- Memory gives more than PPO in this table, and it is far cheaper to build. The paper presents the two as equal partners.
- The data processor is the biggest factor: removing it costs 14.28 points Correct. Cross-review is second (9.77 points). Memory is third.
- Uncertainty: none reported. A rough binomial 95% interval for 22/133 is about plus or minus 6.3 points, and for 14/133 about plus or minus 5.2 points (my calculation). The 6-point memory gain on Correct is about the size of this noise. A paired test on the same 133 cases could be tighter, but the paper gives no per-case results. The Partial gain (20 cases) is larger and more likely real.
- All values in Tables 1-3 are exact multiples of 1/133. An average over five runs would normally not land on whole case counts every time. Either the runs were identical (for example temperature 0, which is not stated), or the reported values are not five-run averages. This needs checking.
- The ablation shows only the average. There is no per-system, per-task (AD/FT/RCL) or per-fault-type split. So we cannot see where memory helps and where it does not.

**Table 3 (p. 8): training budget.** Qwen2.5-14B. Training share 0 / 20 / 40 / 60% gives Correct 8.27 / 12.03 / 14.29 / 16.54 and Partial 27.06 / 33.83 / 38.35 / 41.35.

- In counts (my calculation): 11, 16, 19, 22 correct cases out of 133. Each extra 20% of training cases (about 40 cases) adds 3 to 5 correct test cases.
- The curve rises at every step but the steps get smaller on Correct (+5, +3, +3). It stops at 60% because that is the whole training set, so we do not know where it flattens.
- PPO and memory are varied together here. The table cannot say which one drives the growth.
- Small inconsistency: Partial at 0% is 27.06 in Table 3 and 27.07 in Table 2.

**Table 4 (p. 10).** Yes/partial/no marks for four properties across method categories. Symbols were lost in extraction. It is a qualitative table with no numbers.

**Figures.** Figures 1, 2, 4, 5 are architecture diagrams. Figure 3 is an example of data descriptions. Figure 6 is the case study. Figure 7 shows the four mean rating scores, which are also in the text (4.6, 4.3, 4.7, 4.0, p. 9). The figure content itself could not be recovered from the text file.

## Key findings to cite (with page numbers)

- OpenRCA has 335 incident cases from 3 systems with over 68 GB of telemetry (p. 6).
- OpsAgent with Qwen2.5-14B reaches 16.54% Correct and 41.35% Partial on average; RCA-Agent with Claude 3.5 Sonnet reaches 11.28% and 32.33% (Table 1, p. 7).
- Removing the reflection memory lowers the result from 16.54% / 41.35% to 10.53% / 26.32% (Table 2, p. 8).
- Reflection memory alone (no PPO) gives 12.78% / 33.08%; with no self-evolution at all the system gets 8.27% / 27.07% (Table 2, p. 8).
- Correct rises from 8.27% to 12.03%, 14.29% and 16.54% as 0, 20, 40 and 60% of cases are used for self-evolution (Table 3, p. 8).
- OpsAgent takes 71.18 s per case; RCA-Agent 287.71 s; CoT 16.83 s (Table 1, p. 7).
- The split is random, 60% train, and each experiment was repeated five times with only the average reported (p. 7).
- The memory stores `<symptoms, experience>` pairs written by the agent after correct diagnoses only, one knowledge base per agent, embedded with a Sentence-Transformer in faiss (p. 6).
- Lenovo deployment: 10,492 incidents in 53 days, 84.09% overall accuracy; 97% on the roughly 70% routine incidents; 54% on the rest even with up to three re-analysis rounds (p. 8-9).
- Three engineers rated 150 reports at 4.6, 4.3, 4.7 and 4.0 out of 5 for consistency, clarity, relevance and rationality (p. 9).
- Top closed models reach only 11.34% accuracy on OpenRCA, according to the authors (p. 10).

## Quotable sentences

Spaces were lost in the text extraction, so I restored them. Check the wording against the PDF before quoting.

> "without step-wise inference over raw observability data, the pipeline skews toward shallow similarity matching, which limits accuracy and offers no mechanism to accumulate expertise through continued usage" (p. 2)

> "After completing a diagnostic task correctly, the corresponding agent reflects on its reasoning trajectory and outcome, abstracting reusable knowledge, such as characteristic symptom-root cause patterns." (p. 6)

> "if two entries conflict, the newer replaces the older to account for obsolete practices; if they are complementary, we merge them so that multiple valid experiences can coexist." (p. 6)

> "We perform a random split, assigning 60% of the data to the training set and the remainder to the test set." (p. 7)

> "To ensure result reliability, we repeated each experiment five times and reported the average performance." (p. 7)

> "The remaining incidents characterized by cross-component interactions, ambiguous symptoms, or incomplete evidence were challenging, for which OpsAgent was allowed to perform up to three rounds of re-analysis yet still achieved only 54% accuracy." (p. 9)

## Methodology weaknesses and things glossed over

- Random split, not a time split: memory and PPO are built from a random 60% of cases. Training cases can come later in time than test cases, and can come from the same fault campaign on the same component. The memory can then hold a lesson about a near-identical fault. The test cases themselves are held out, so this is not direct test leakage, but it is not how a deployed memory would grow. The gain from memory is probably higher than a time-ordered build would give.
- No measure of train/test similarity: with 5 to 15 failure types and 14 to 56 components per system, many test cases likely share type and component with a training case. The paper does not report how often, so we cannot tell "recall of a seen fault" from "transfer to a new fault".
- No uncertainty: five runs, average only, no standard deviation, no significance test. The memory gain on Correct is 8 cases out of 133.
- Reported values are all whole case counts out of 133, which is odd for five-run averages. Not explained.
- Unequal information across methods: OpsAgent uses ground-truth labels of 60% of the benchmark (to decide what is "correct" for both the PPO reward and memory admission). No baseline gets these labels. Reflexion, which also has a kind of memory, is not given the training cases.
- No retrieval baseline: the paper calls past-incident retrieval "shallow similarity matching" but tests no such method. A simple baseline that retrieves the most similar training case and copies its label is missing. Without it we do not know how much of the memory gain is plain nearest-neighbour lookup.
- Memory is never analysed: no size, no examples of entries, no retrieval hit rate, no top-k, no case where a retrieved lesson was wrong or misleading. Memory helps on average in both ablation rows, and the paper reports no case where it hurts. That is absence of analysis, not evidence that it never hurts.
- Only successes are stored: wrong diagnoses are dropped. The "newer replaces older" rule can also delete a correct older lesson. Neither effect is measured.
- Ablation is average only: no per-system, per-task or per-fault breakdown, despite the text saying "across systems" (p. 8).
- Cost is time per case only: no tokens, no price, no GPU-hours for PPO, no cost for the 235B judge model, no cost for building memory. The "cost-efficient" claim rests on using a 14B model and on 71 s per case with 8 GPUs of 48 GB available.
- PPO details missing: reward formula, alpha, what parameters are trained, how many steps. Not reproducible from the paper alone.
- "Training-free" is overstated: the metric shape classifier is a CNN the authors trained (p. 4, footnote 2), and the agents are PPO fine-tuned.
- Fixed filters: 3-sigma, keyword list, p95 latency. Faults that do not trip these are invisible. No recall number for the data processor.
- Closed answer space: FT and RCL choose from known lists per system. Real incidents do not come with a candidate list.
- Deployment accuracy is not single-shot: the system re-runs after being told its last answer was wrong, and accuracy is judged on the final validated report (p. 5, p. 8-9). 84.09% is therefore an upper view. About 70% of incidents are recurring easy types.
- Deployment claims cannot be checked: private data, no baseline, the "3 engineers for 2.5 hours" figure has no source, and the self-evolution benefit in production is told as an observation with no numbers.
- Human rating is weak: 3 raters who are users of the system, no agreement statistic, no comparison condition, 1-5 scale on a different range than the 0-5 judge scale.
- Citation slip: ReAct is cited as [46] in section 4.1.2 and as [27] in Table 1 and section 4.2 (p. 7). Reference [27] is a different paper (Roy et al.). It is unclear which implementation was run.
- No threats-to-validity or limitations section at all.

## Open questions the paper leaves

- Does the memory still help if it is built in time order, using only incidents that happened before the test incident? Our work could answer this on OpenRCA or on our own benchmarks.
- Does memory help on new fault types, or only on faults that are near-duplicates of stored ones? We could split test cases by similarity to memory and report both groups.
- When does a retrieved lesson hurt? For example a similar-looking symptom with a different root cause. The paper has no hard-negative analysis. This is exactly framing (a).
- Is a distilled lesson better than the raw past case or a human-written ticket as memory content? Not compared. We have human-written Jira tickets and could compare the two forms.
- How much of the gain is simple label lookup from the nearest training case? A nearest-neighbour baseline would show it.
- What is the full cost of the memory and PPO in tokens and GPU-hours, and is the gain worth it? We could report this for our system (R2.7).
- How stable are the results over runs and over different random splits? Not reported.
- What happens to the memory over a long deployment: growth, stale entries, wrong entries admitted by a false "successful mitigation"? Left open.

## How we can use it

- **Related-work sentence (draft):** "OpsAgent adds a reflection memory of symptom-experience pairs distilled from the agent's own correct diagnoses and reports that removing it lowers fully correct diagnoses on OpenRCA from 16.54% to 10.53% (Luo et al., 2025). The memory is built from a random 60% split and no variance is reported, so it remains open when such memory helps, when it hurts, and whether the gain survives a time-ordered build."
- **Method to borrow:** the Correct / Partial scoring with a 60 s tolerance for time and exact match for type and component is simple and rule-based, with no LLM judge. The training-budget curve (Table 3) is a good design for showing memory growth, if done in time order and with memory separated from fine-tuning.
- **Compare with our results:** the memory effect size here is +6.0 points Correct and +15.0 points Partial on 133 cases. If we run a memory-on/off test on OpenRCA we can place our numbers next to these, with intervals. Their zero-training variant (8.27%) and RCA-Agent (11.28%) give reference points for a 14B model and for Claude 3.5 Sonnet.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: shows the gap. Prior incident-memory work reports one average gain and no analysis of when memory helps or hurts. A study of that question is new relative to this paper.
  - R1.1: their memory usefulness is shown only through downstream accuracy and a 150-report rating by 3 users with no agreement statistic. We can do better with a clearer protocol.
  - R1.3: OpenRCA is a public telemetry benchmark with fault ground truth that a current incident-level system uses as its only public evaluation. It is a candidate for our downstream RCA test.
  - R1.5: OpsAgent is an incident-level system to cite and, if the code is really available, to compare with.
  - R2.7: an example of thin cost reporting (seconds per case only). We should report tokens, calls and time, including the cost of building memory.
  - Also relevant to R3.1 / R3.12: five runs with no spread is the weak practice reviewers complained about in our paper.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The data processor is a concrete recipe for turning metrics, logs and traces into short text for an LLM agent: 3-sigma on a sliding window plus shape labels for metrics, Drain3 templates ranked by TF-IDF for logs, per-call-type p95 latency and three-hop call paths for traces (p. 4). The same idea could be used to summarize kernel trace events before giving them to an agent.
- The ablation shows this step matters more than anything else in the system: 2.26% Correct without it against 16.54% with it (p. 8). For LLM agents on telemetry, how the data is condensed decides most of the result.
- All telemetry is application and infrastructure level. There is no kernel tracing, no eBPF, no perf data. The link stops at the general logs/metrics/traces level.

## To verify

- Venue and year. The page header says "ASE '26, October 12-16, 2026, Munich, Germany" (p. 2), but the code link is anonymous, so this may be a submission and not an accepted paper. Check whether it was accepted at ASE 2026.
- arXiv id 2510.24145 and year 2025 come from the search metadata only. They are not in the paper text. Check on arXiv, and check which arXiv version our PDF is.
- DOI: none found in the text.
- Author order: read from the three-column title block on p. 1. Check against the arXiv listing.
- Table 1 cells that were glued in extraction: OpsAgent/Qwen average Partial 41.35 and s/case 71.18 (text shows "41.3571.18"). Check the full table against the PDF, including all per-system values.
- Test set size of 133 (20 Telecom, 54 Bank, 59 Market) is my inference from the percentages. The paper does not state it. Check against the released code or the OpenRCA per-system case counts.
- Whether the five runs were really averaged, given all values are whole counts out of 133. Check the repository for temperature and seeds.
- Whether the gpt-oss-20b and Phi-3 OpsAgent rows in Table 1 include PPO and reflection.
- The paper says OpenRCA systems are "deployed in the real-world environment" (p. 6). Check in the OpenRCA paper whether the faults are injected or natural. This matters for R1.3.
- Whether OpsAgent's Correct / Partial scoring matches the official OpenRCA scoring. The paper defines its own metrics in section 4.1.3 and does not say.
- ReAct reference: [46] in section 4.1.2 against [27] in Table 1.
- Table 4 symbols and all figure contents (Figures 1-7) could not be recovered from the text file.
- Whether the anonymous repository actually contains code, prompts, the memory contents and the train/test split.
- Exact wording of the quotes, because the extracted text had missing spaces.
