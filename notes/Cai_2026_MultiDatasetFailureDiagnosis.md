# AIOps2025 + RCA100: two fault-injection datasets with reasoning-process labels (Cai et al., 2026)

## Citation

- **APA:** Cai, Y., Nie, X., Yin, K., Pei, C., Sun, Y., Zhang, S., Liu, H., Liu, G., Wen, X., Situ, F., & Pei, D. (2026). *A multi-dataset benchmark for evaluating LLM agents in microservice failure diagnosis*. {venue / arXiv id: to verify, not printed in the extracted text}
- **In-text:** (Cai et al., 2026)
- **PDF:** `referenced-research-papers/Cai_2026_MultiDatasetFailureDiagnosis.pdf`
- **Version:** Preprint (assumed). The extracted text has no venue line, no arXiv stamp and no DOI. Page numbers below are pages 1-10 of this PDF and may differ in a later published version.
- **Cite key:** cai2026multidataset

```bibtex
@misc{cai2026multidataset,
  author  = {Cai, Yuanhong and Nie, Xiaohui and Yin, Kanglin and Pei, Changhua and Sun, Yongqian and Zhang, Shenglin and Liu, Haibin and Liu, Guiyang and Wen, Xidao and Situ, Fang and Pei, Dan},
  title   = {A Multi-Dataset Benchmark for Evaluating LLM Agents in Microservice Failure Diagnosis},
  year    = {2026},
  note    = {TO VERIFY: search hint says arXiv 2606.29193; the id is not in the paper text},
  eprint  = {},
  doi     = {}
}
```

Author order is read from the title-block layout (p. 1), left to right and top to bottom. The year 2026 is not printed on the paper; it comes from the search hint and from the paper citing 2026 arXiv work (refs [5], [15], p. 9). See "To verify".

## Why it matters for our paper (2-4 lines)

It releases two public fault-injection datasets on the same two demo apps we use: HipsterShop / Online Boutique (400 cases) and OpenTelemetry Demo (103 cases). So it is a ready-made candidate for framing (a): test "does incident memory help RCA" on telemetry we did not collect ourselves, with expert-checked labels (R1.3, R2.8). But it has no tickets, no incident history, no retrieval method and, importantly, reports no baseline or agent accuracy at all. Use: related work, dataset choice in method, and a discussion point on synthetic-vs-real.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Dataset / benchmark paper (no model experiments) |
| Data source | Chaos-injected faults. AIOps2025: Chaos-Mesh on self-hosted K8s (p. 4). RCA100: "Chaos Drills" on Alibaba Cloud ACK (p. 6) |
| Scope (country, system, domain) | AIOps2025: HipsterShop + TiDB + Redis, 13 services, 33 pods, 8 VMs (p. 4). RCA100: OpenTelemetry Demo Store, "roughly a dozen" services, managed RDS MySQL, Redis, message bus (p. 6) |
| Period | AIOps2025: 18 calendar days (p. 4); the one example case is dated 2025-06-05 (p. 5). RCA100: not stated |
| Sample size (N, unit) | 503 fault cases = 400 (AIOps2025) + 103 (RCA100) (p. 2). About 15.3 GB = 11.9 GB + 3.4 GB (pp. 2, 4, 7) |
| Main method | Inject faults, keep only cases with a clear footprint, label with detectors + 3 SRE experts + 1 senior adjudicator (pp. 5, 7) |
| Evaluation (metric, baseline) | AIOps2025: 0.4 LA + 0.4 TA + 0.1 Explainability + 0.1 Efficiency (p. 5). RCA100: 0.4 Entity + 0.3 Fault + 0.3 Process (p. 7). **No baseline is run.** |
| Main finding (one line, with number) | No accuracy result. The "findings" are dataset statistics, e.g. 62.5% of AIOps2025 cases need 2 or more modalities (p. 5-6), and the competitions drew 561 + 5,532 = 6,093 teams (p. 2) |

## Section-by-section notes

### Abstract (p. 1)

- Claim: existing benchmarks are "outcome-oriented". They score only the final answer, not how the agent got there.
- They offer two datasets, AIOps2025 and RCA100, scored on three things: Localization (where), Identification (what fault type), Reason (is the reasoning backed by the right evidence).
- "over 500 expert-labeled failure cases" on HipsterShop and OpenTelemetry Demo Store.
- Fault families: resource, network, runtime, middleware/database, application logic.
- "validated through large-scale competitions, supporting more than 6,000 participating teams".
- Data URL: https://www.aiops.cn/gitlab/aiops-live-benchmark/agenticopseval (p. 1, repeated p. 2).
- The phrase "real-world microservice environments" in the abstract is loose. Both systems are demo apps with injected faults (the authors admit this on p. 8-9).

### 1. Introduction (pp. 1-2)

- Motivation: a correct final answer "may result from keyword matching rather than systematic, evidence-grounded reasoning" (p. 2).
- Two stated challenges (p. 2): (1) benchmarks label only the final root cause, so there is no way to check evidence use; (2) datasets are tested only by small expert groups.
- AIOps2025 measures "key-evidence coverage": per-modality key observations are labelled. Input is an open-ended anomaly description. System is self-hosted HipsterShop (p. 2).
- RCA100 measures "causal-chain coverage": structured alert input and four-layer ground truth (fault category, root-cause entity, causal propagation chain, evidence checkpoints) on OTel Demo on Alibaba Cloud ACK (p. 2).
- Contributions (p. 2): the evaluation idea; 503 cases with about 15.3 GB of data and a "deterministic scoring protocol"; and competition use: 2025 CCF AIOps Challenge (561 teams) and Alibaba Cloud Tianchi 2025 AI-Native Programming Challenge (5,532 teams), 6,093 in total.
- Note: "validation" here means "many teams used it". It does not mean anyone measured label quality or metric validity through the competitions.

### 2. Related Work (p. 2)

- Three groups of datasets:
  - Traditional RCA: RCAEval, 735 cases, three systems, component-level labels only.
  - LLM-agent offline: OpenRCA, 335 cases, three enterprise systems, asks for (time, component, reason), "still grades the final answer only".
  - Live environments: AIOpsLab (88 tasks), ITBench (94 scenarios), SREGym (114 problems). Mostly pass/fail or efficiency. Only ITBench partly labels the reasoning process.
- They place their own datasets in the offline LLM-agent group and say the live environments are "complementary deployment targets, not substitutes" (p. 2).
- No mention of any incident-ticket dataset, incident retrieval, or memory-based RCA. Reference [11] (a troubleshooting-guide recommendation paper) is cited only as support for "domain expert" (p. 5).

### 3. Design Principles (pp. 2-4)

- 3.1 Multimodal coverage (pp. 2-3): metrics show trends, logs carry error text, traces show propagation. A benchmark should "force cross-modal fusion rather than allow shortcuts through any single modality" (p. 3). AIOps2025 has metrics, logs, traces. RCA100 adds events, alerts, topology.
- 3.2 Hierarchical fault coverage (p. 3): two axes.
  - Entity layer: service-level (all pods of a service), pod-level (one replica), node-level (all services on a host).
  - Fault category: resource (CPU, memory, disk, I/O), network (latency, loss, DNS), runtime (JVM CPU/GC/exception/latency), middleware and database (TiDB, Redis), application logic (erroneous deploy, traffic surge, rate limiting, null pointer).
- 3.3 Reasoning-process label (p. 4): a failure is a propagation path, and an agent diagnoses step by step. So labels should give the propagation structure and the evidence for each step.

### 4. AIOps2025: 2025 CCF AIOps Challenge Dataset (pp. 4-6)

- 400 fault cases "drawn from a single distribution" (p. 4). Input is a natural-language anomaly description plus a time window. The agent loads data, detects the anomaly and reasons across modalities by itself.
- 4.1 System (p. 4): three tiers. Frontend gateway + load generator; HipsterShop (10 services); storage with TiDB (PD, TiKV, TiFlash) and a Redis cache. Kubernetes on 8 VMs. "13 services and 33 pods (10 x 3 HipsterShop pods plus three TiDB components, 1 pod each)".
  - The stated difference from earlier HipsterShop datasets: faults are also injected on the storage tier (TiDB components and the Redis pod), so there is an application-to-storage propagation path (p. 4).
- 4.1 Fault injection (p. 4): Chaos-Mesh, at service / pod / node level. 9 categories, 18 fault types. Durations, magnitudes and targets are randomized within fixed ranges, "released alongside the dataset".
- 4.2 Data (p. 4): metrics from Prometheus (service/pod APM plus node and TiDB feeds), logs from Filebeat, traces from Jaeger. Shared service and pod names across modalities. 2,835 Parquet files, about 269M rows, 11.9 GB, over 18 calendar days. Partitioned by "phase / calendar day / modality" and sliced hourly. The data is one shared stream, not one folder per case.
- 4.3 Labelling (p. 5): three stages. (i) Anomaly detectors propose candidate evidence points. (ii) Three SRE experts independently confirm or revise per case. (iii) A senior SRE settles disagreements. Each fault scenario is "re-injected multiple times before admission". Labels are meant to reflect what an expert sees in the data, "not what the injection command did".
  - Label content (p. 5, Fig. 4): category, type, instance triple; instance type; service; instance; start_time and end_time; key_observations (per modality, with keywords); key_metrics (must-hit metric names); fault_description (a list of equivalent phrasings).
  - No agreement rate between the three experts is reported.
- 4.4 Metrics (p. 5):
  - LA (Location Accuracy): exact string match on the component. `emailservice` is not `emailservice-0`. Two relaxations: network attacks accept source or destination; pod faults need the exact pod id.
  - TA (Type Accuracy): keyword match against the ground-truth fault descriptions, "any hit yields full credit", with an embedding-similarity fallback. Only the first 20 words of the reason field are used.
  - Explainability = Em / Et: share of expected evidence points (key metrics + key observations) hit in the agent's trace, by strict metric-name, log-keyword or trace-node match. Only the first 20 characters of each observation count.
  - Efficiency: a decaying function of average reasoning-trace length over LA-correct cases (formula garbled in the extraction, see "To verify").
  - Final = (0.4 LA + 0.4 TA + 0.1 Exp + 0.1 Eff) x 100.
- 4.5 Empirical analysis (pp. 5-6): injection levels are service 195 / pod 123 / node 82. Four categories (pod fault, jvm fault, stress test, dns fault) appear at both service and pod level. 62.5% of cases need 2 or more modalities, 31% need all three. Per-modality need: metric 92.8%, log 56.2%, trace 43.0%.
- Competition (p. 6): 561 teams and 1,068 contestants. No leaderboard scores, no winning approach, no score distribution is given.

### 5. RCA100: 2025 Alibaba Tianchi AIOps Dataset (pp. 6-8)

- 103 fault events, chaos drills on OTel Demo Store on Alibaba Cloud ACK. Six modalities. About 3.4 GB. "released under CC BY-NC-SA 4.0" (p. 6).
- 5.1 System (p. 6): polyglot app (Java, C++, Rust, Python), managed RDS, Redis and message-bus backends. Telemetry via OpenTelemetry + Alibaba ARMS Agent (gives JVM-internal state and node signals that stock OTel does not). "Aliyun UModel" maps the same entity under different names to one entity ID.
- 5.1 Fault injection (p. 6): 28 root-cause types in 6 groups. Each case starts from one alert event. 90 of 103 cases have a single alert entity (usually `apm.operation` level). 13 are "composite scenarios with no alert entity". Answers are "distributed only via an independent answer-key package, never exposed in the public task contract".
- 5.2 Data (pp. 6-7): each task is a self-contained slice of 7 files: 5 Parquets (metrics, logs, traces, events, alerts), the task contract, and a topology snapshot. Events are K8s lifecycle signals. Alerts have about 30 events per case (trigger, escalation, recovery). Topology is a per-task entity graph at alert time. Total 721 files, about 116M rows, 3.4 GB. Ground-truth root-cause entities match the topology in 98.06% (101/103) of cases, so in 2 cases the labelled root cause is not in the topology file.
- 5.3 Labelling (p. 7): same pipeline as AIOps2025. Four layers: expected fault type (28 classes), target entity list (UModel ids), reasoning steps as cause -> propagation -> impact (91 three-step, 12 four-step chains), and per-step checkpoints. 661 checkpoints (about 6.42 per case). 99.5% carry a numeric condition (comparator, value, unit). Most common signals: request count (204), average request latency (178), error count (97).
- 5.4 Metrics (p. 7): Entity Localization (0.40), entity-ID match "with partial credit on topologically adjacent entities". Fault Identification (0.30), 28-class match. Reasoning Process (0.30), chain node match rate plus checkpoint hit rate. Final = (0.4 Entity + 0.3 Fault + 0.3 Process) x 100. The first two (70%) are deterministic, "with no LLM-as-judge component in the bulk of the protocol".
  - That wording leaves open whether the Process 30% uses an LLM judge. Not explained.
- 5.5 Empirical analysis (pp. 7-8): top four types (nodeCpuHigh, memoryPressure, httpError5xx, rateLimiting) are 44.7% of cases. Root cause at APM service level in 83 cases, K8s node in 17, K8s pod in 3. 20/103 (19.4%) chains cross the APM-K8s boundary. 98.2% of the 661 checkpoints are on metrics. 92.2% of chains pass 2 or more entity kinds. Average 4.02 of 6 modalities touched per case.
- Competition (p. 8): 5,532 teams. Again no scores.
- 5.6 Comparison (p. 8): AIOps2025 labels evidence as a flat list; RCA100 labels it as a typed chain. Key-evidence labels are cheaper; chain labels cost more but say more.

### 6. Discussion (pp. 8-9)

- 6.1 "Fault injections ≠ fault cases" (p. 8): many injections are not usable. Three reasons: (i) fault tolerance absorbs them (retries, degradation, autoscaling); (ii) the footprint is too faint for an expert to rebuild a chain; (iii) the real behaviour differs from intent, e.g. CPU pressure causing an OOM kill. The 400 and 103 cases come from "substantially larger injection pools". The pool sizes and rejection rates are not given.
  - This is a selection effect. Only clean, diagnosable cases survive. Results on this data will look better than on raw injections.
- 6.2 Data cleaning (p. 8): entity names aligned across modalities, redundant slices trimmed, fields standardized (timestamps, nulls, Parquet types). So the released data is cleaner than what a raw Prometheus/Loki/Tempo stack gives.
- 6.3 Limitations (pp. 8-9): (i) demo apps with about a dozen services, far from production scale; (ii) injected faults are "relatively clean (single root cause, controlled parameters)", unlike production failures with concurrent causes, intermittent flares, slow degradation; (iii) valid but unlabelled diagnostic paths get under-credited; (iv) Efficiency uses trace length and "does not capture end-to-end latency, token consumption, or tool-call cost".
- 6.4 Other uses (p. 9): multimodal anomaly detection, causal discovery / GNN methods, expert-vs-agent reasoning-path studies, fault-synthesis models. Retrieval or memory is not listed. They call the data "real-failure traces" here, which contradicts 6.3 (all faults are injected).

### 7. Conclusion (p. 9)

- Restates 400 + 103 cases, 6,093 teams, and says the datasets "are released with their scoring code".

### References and appendices (pp. 9-10)

- 29 references. No appendix. Page 10 holds only the end of the reference list.

## Tables and figures explained

- **Table 1 (p. 3)**, benchmark comparison. RCAEval 735, OpenRCA 335, AIOpsLab 88, ITBench 94, SREGym 114, AIOps2025 400, RCA100 103 cases. Meaning: only these two claim both process labels and "large-scale validation". The comparison is by features the authors chose. It has no column for "real incidents" or "incident text", where OpenRCA (enterprise systems) would look stronger.
- **Table 2 (p. 4)**, AIOps2025 fault taxonomy, 9 categories x 18 types (the extraction merges two row pairs, but all counts are readable and sum to 400):
  - node fault: node cpu stress 23, node memory stress 38, node disk fill 21
  - network attack: delay 25, loss 21, corrupt 27
  - pod fault: pod failure 45, pod kill 15
  - jvm fault: cpu 13, gc 14, exception 13, latency 15
  - stress test: cpu stress 22, memory stress 20
  - io fault 28; erroneous change (code error) 21; dns fault 21; misconfiguration (target port) 18
  - Meaning: every fault type has 13 to 45 cases. So each type repeats many times. This is what makes a "past incidents" pool possible. It also means a type-only retrieval will always find a same-type neighbour, which makes type-level retrieval trivial. The hard part is the instance (which service/pod/node).
- **Table 3 (p. 5)**, AIOps2025 statistics. Service 195 / pod 123 / node 82. 250/400 (62.5%) need 2 or more modalities; 124/400 (31%) need all three. Metric needed in 92.8% of cases, log 56.2%, trace 43.0%. 1,878 evidence entries (mean 4.7 per case), split metric 50.8%, log 40.0%, trace 9.2%.
  - Meaning: 37.5% of cases can be solved from one modality, and metrics matter in almost every case. Traces carry under one tenth of the labelled evidence. "Need" here is defined by which modalities the experts' key observations touch, not by an ablation where a modality is removed and accuracy drops.
- **Table 4 (p. 6)**, RCA100 taxonomy, 28 types in 6 groups: Application logic 38 (httpError5xx 11, rateLimiting 11, trafficSurge 6, nullPointerException 4, trafficHotspot 3, loadBalancerFailure 2, codeDefect 1); JVM runtime 16 (memoryPressure 12, threadExhaustion 2, fullGC 2); Cloud resource 14 (nodeCpuHigh 12, nodeDown 1, nodeMemoryOOM 1); Middleware and DB 13 (slowSQL 5, redisUnavailable 4, dbNetworkLatency 2, messageQueueBacklog 1, cacheBreakdown 1); K8s lifecycle 12 (replicaScaleDown 6, then six types with 1 case each); Resource and perf. 10 (cpuFullLoad 8, cpuDeadLoop 1, diskIOHigh 1).
  - Meaning: 13 of the 28 types have exactly one case. For those, no earlier same-type case can exist, so memory cannot help by type match. They are natural "novel incident" cases. Only about 6 types have 8 or more cases. Per-type results on 1-2 cases are noise.
- **Table 5 (p. 8)**, design comparison of the two datasets (12 rows). Key contrasts: per day x hour shared data vs per-task self-contained files; open text + time window vs structured alert; topology implicit vs explicit; no causal chain vs 3-4 step chain.
- **Table 6 (p. 8)**, RCA100 statistics: apm.svc 83 / k8s.node 17 / k8s.pod 3; top-4 types 44.7%; 95/103 chains pass 2 or more entity kinds; 20/103 cross APM-K8s; 4.02 of 6 modalities per case; step counts cause 103 / propagation 115 / impact 103.
  - Meaning: 81% of root causes are at the service level. With about a dozen services, the service-level prior is strong.
- **Figure 1 (p. 1)**, benchmark overview. Content not recoverable from text.
- **Figure 2 (p. 3)**, modality samples. Only the caption is readable.
- **Figure 3 (p. 4)** and **Figure 5 (p. 6)**, architectures. Captions only.
- **Figure 4 (p. 5)**, AIOps2025 ground-truth JSON example: uuid "345fbe93-80", cpu stress on emailservice, service level, start 2025-06-05T16:10:02Z, end 2025-06-05T16:31:02Z (a 21-minute window), three metric key observations (pod_processes, rrt / rrt_max, pod_cpu_usage), key_metrics ["pod_cpu_usage"], five fault-description phrasings.
- **Figure 6 (p. 7)**, RCA100 ground-truth JSON: case_id "F014-httpError5xx...", root cause `payment` (apm.service), chain payment -> checkout -> checkout::PlaceOrder with error_count / error_rate conditions. No timestamp field appears in the part of the JSON that is shown. The numeric values are garbled in extraction.

## Key findings to cite (with page numbers)

- 503 expert-labelled cases, about 15.3 GB, two systems (p. 2).
- AIOps2025: 400 cases, 9 categories, 18 fault types, Chaos-Mesh, HipsterShop + TiDB + Redis, 13 services / 33 pods / 8 VMs, 2,835 Parquet files, about 269M rows, 11.9 GB, 18 calendar days (p. 4).
- RCA100: 103 cases, 28 root-cause types in 6 groups, six modalities, 721 files, about 116M rows, 3.4 GB, CC BY-NC-SA 4.0 (pp. 6-7).
- Labelling: detectors propose, three SRE experts revise independently, one senior expert adjudicates; every scenario re-injected multiple times (pp. 5, 7).
- 62.5% of AIOps2025 cases need 2 or more modalities and 31% need all three (pp. 5-6).
- RCA100 top-4 fault types cover 44.7% of cases; 98.2% of 661 checkpoints are metric-based (pp. 7-8).
- Competitions: 561 teams (CCF AIOps Challenge) and 5,532 teams (Tianchi), 6,093 total (p. 2).
- The authors state that injected faults are "relatively clean (single root cause, controlled parameters)" (p. 8).
- Efficiency metric does not capture latency, tokens or tool-call cost (p. 9).

## Quotable sentences

> "a correct answer may result from keyword matching rather than systematic, evidence-grounded reasoning" (p. 2)

> "Benchmark difficulty is not the difficulty of injecting a fault, but the difficulty of diagnosing one from its observability footprint." (p. 8)

> "Chaos-injected faults are relatively clean (single root cause, controlled parameters), whereas production failures often present as concurrent causes, intermittent flares, or long-accumulated degradation." (pp. 8-9)

> "published labels reflect what a domain expert [1, 11] should observe in the data, not what the injection command did" (p. 5)

> "does not capture end-to-end latency, token consumption, or tool-call cost" (p. 9)

(Quotes are re-spaced by hand because the text extraction dropped most spaces. Check wording against the PDF before using.)

## Methodology weaknesses and things glossed over

- **No baseline and no results.** Not one agent, LLM or classical RCA method is scored. No competition leaderboard numbers. We cannot say how hard the datasets are, and there is no number to compare against. For a "benchmark" paper this is the biggest gap.
- **"Validated by competitions" is participation, not validation.** 6,093 teams registered. Nothing shows that the scores separate good reasoning from bad, or that labels were corrected from participant feedback.
- **The scoring can be gamed by the same keyword luck the paper criticizes.** TA gives full credit on any keyword hit (p. 5). Explainability is keyword / metric-name matching on the first 20 characters. An agent can list common metric names (`pod_cpu_usage`, `rrt`) at the start of each observation. Truncation limits stuffing but does not test whether the evidence was actually used.
- **TA embedding fallback is not specified.** No model, no threshold (p. 5). So "deterministic scoring" is not fully reproducible from the paper.
- **RCA100 Process score (30%) is vague.** "No LLM-as-judge component in the bulk of the protocol" (p. 7) suggests there may be one in the rest. The rule for partial credit on adjacent entities is not given.
- **No inter-annotator agreement.** Three experts label independently, but no agreement number, and no count of cases needing adjudication.
- **Selection bias, unquantified.** Cases were kept only if they had a "complete, expert-traceable observability footprint" (p. 8). Pool size and rejection rate are missing. Faint or absorbed faults, which are common in practice, are excluded by design.
- **Evidence labels start from detectors.** Experts confirm or revise detector candidates (p. 5), so labels may favour evidence that detectors find, and miss other valid paths (the authors admit under-crediting, p. 9).
- **"Cross-modal necessity" is label-derived, not tested.** No single-modality baseline is run. Metric evidence dominates (92.8% marginal need in AIOps2025; 98.2% of checkpoints in RCA100), so a metrics-only method may do well.
- **Class and level priors.** RCA100: top-4 types = 44.7%, 81% of root causes at service level, about a dozen services. AIOps2025: 13 services. Majority-class and frequency baselines are not reported.
- **Small counts.** 13 RCA100 fault types have one case each. Per-type numbers there mean nothing.
- **Service/pod count inconsistency.** The text says a Redis cache is deployed and faults are injected on the Redis pod, but "13 services and 33 pods" counts only HipsterShop + TiDB (p. 4). Redis seems not counted.
- **Loose wording on realism.** "real-world microservice environments" (p. 1) and "real-failure traces" (p. 9) versus all faults being chaos-injected on demo apps.
- **Access details missing.** AIOps2025 license is not stated. RCA100 answers come in a separate "answer-key package" (p. 6); the paper does not say how to get it. Hosting is a GitLab instance on aiops.cn, not Zenodo or Hugging Face, so long-term availability is not guaranteed.
- **Time information is thin.** AIOps2025 has start/end times per case and spans 18 days, but the dates, the "phase" split and whether faults overlap in time are not described. RCA100 gives no time span at all.

## Open questions the paper leaves

- How well do current agents score on either dataset? — We could give the first public baselines, which would itself be useful.
- Does anything other than the current telemetry help, such as past cases? — Not studied. This is exactly framing (a). We could answer it.
- Do faults of the same type on the same service look alike across repeats, or do the randomized parameters change the footprint enough to matter? — Decides whether retrieval is trivially easy here. We can measure it.
- Can a metrics-only or prior-only method reach a high score? — A shortcut audit fits framing (b).
- Do the Explainability and Process scores track real reasoning quality (e.g. versus human judgement)? — Not tested. Fits framing (b), links to R3.9.
- Does performance on these clean injected cases transfer to production incidents? — Stated as unverified (p. 8). We cannot answer it with this data alone.
- How are the 400 AIOps2025 cases split across competition phases, and is there an official train/test split? — Need to look at the repository.

## How we can use it

- **Related-work sentence (draft):** "Cai et al. (2026) release 503 expert-labelled fault-injection cases on HipsterShop and the OpenTelemetry Demo with evidence and causal-chain labels, but each case is diagnosed in isolation: there are no incident records, no history, and no retrieval or memory method is evaluated."
- **Method to borrow:**
  - The three-stage labelling pipeline (detector proposals, three independent experts, senior adjudication) as a model for our own human judgments (R1.1, R2.3), with the addition of reporting agreement, which they do not.
  - The idea of admitting only cases whose footprint is visible, and saying so openly ("fault injections ≠ fault cases", p. 8). We should report our own rejection rate.
  - Evidence-coverage scoring as a secondary metric next to final-answer accuracy.
- **Compare with our results:** No numbers to compare with. If we run on this data we set the baseline ourselves, and must score every baseline on the same cases.
- **Weakness or reviewer comment of ours it helps fix:**
  - **R1.3, R2.8 (real vs synthetic telemetry):** partial help only. It gives third-party, expert-labelled, competition-used telemetry on the same two apps, so reviewers cannot say we tuned the data to our method. It does **not** give real incidents. The authors themselves say the faults are clean single-root-cause injections (pp. 8-9). We must not present it as real data.
  - **N.1 (novelty):** the paper shows the gap. A 2026 benchmark with process-level labels still has no memory or retrieval condition and no baselines. "When does incident memory help or hurt RCA" is open on this data.
  - **R2.7 (cost):** their own limitation (iv) says trace length is a poor cost proxy (p. 9). Supports our reporting tokens, latency and tool calls.

### Can it serve as a "past incidents" corpus for a retrieval study?

- **Repeats: yes in AIOps2025.** 400 cases over 18 fault types, 13-45 cases per type (p. 4), on only 13 services / 33 pods / 8 nodes. Same type and same target must repeat often. The exact (type, instance) repeat counts are not in the paper; compute them from the labels.
- **Repeats in RCA100: uneven.** 6 types have 8-12 cases; 13 types have one case (p. 6). Good for a "seen vs novel fault" split, but small.
- **Time order: possible for AIOps2025.** Each case has `start_time` / `end_time` (p. 5) and the data covers 18 calendar days (p. 4), so a time-ordered memory (only earlier cases are retrievable) can be built. For RCA100 no timestamps or time span are described; cases are self-contained slices, so a time order may not be meaningful. To check in the files.
- **Incident text: none.** No tickets, no postmortems, no resolution or remediation text, no comments. The only text is the short input anomaly description (AIOps2025) or alert prompt (RCA100), plus the `fault_description` phrasings in the ground truth. A memory entry would have to be built by us from the ground truth (type, instance, key observations, chain). That is a synthetic "ticket", and using ground-truth fields in memory needs care to avoid leaking the answer format.
- **Memory or retrieval method evaluated: none.**
- **Leak risk to plan for:** randomized parameters within fixed ranges and repeated re-injection mean near-duplicate cases. A nearest-neighbour lookup by type may look strong for trivial reasons. Our experiment needs a novel-type hold-out and a same-type-different-service condition.

### How this differs from collecting our own Online Boutique / OTel Demo data

| Aspect | This paper | Our own collection |
| --- | --- | --- |
| Who built and labelled | Third party; 3 SREs + senior adjudicator (p. 5) | Us; labels come from our injection scripts |
| Label type | Root cause + evidence list (AIOps2025) or causal chain with numeric checkpoints (RCA100) | Root cause and our derived features; no expert evidence labels |
| HipsterShop stack | Plus TiDB and Redis, 3 replicas per service, storage-tier faults, 8 VMs (p. 4) | Stock Online Boutique |
| OTel Demo stack | On Alibaba ACK with managed RDS/Redis, ARMS Agent, UModel entity ids, plus events/alerts/topology (p. 6) | Stock OTel Demo with our Loki/Tempo/Prometheus stack; 15 services + Kafka |
| Telemetry format | Cleaned Parquet, aligned names (p. 8) | Raw Loki/Tempo exports |
| Case selection | Only cases with a clear footprint, from a larger pool (p. 8) | We control this and can keep faint cases |
| Incident text | None | We generate Jira-style tickets and have a real text-only Jira corpus |
| History / time order | 18 days with timestamps (AIOps2025); unknown for RCA100 | We control order and repeats |
| License | RCA100 CC BY-NC-SA 4.0 (p. 6); AIOps2025 not stated | Ours |
| Reviewer view | Independent, used by 6,093 teams, so less "tuned to the method" | Seen as self-made and synthetic (R1.3, R2.8) |

In short: this data is more credible as an outside benchmark and has better labels, but it is still injected faults on demo apps, and it lacks the one thing our method needs, which is incident records. The environment-specific parts (TiDB, ARMS, UModel ids) also mean our existing parsers will not run on it without adapters.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- Direct link at the application level: it is a benchmark for LLM agents that reason over metrics, logs and traces, with labels saying which metric, log keyword or trace node counts as evidence. That evidence-coverage idea could be reused to score an agent that reads performance traces.
- Many faults are performance faults (CPU stress, memory stress, I/O delay, JVM GC pause, network delay, slow SQL, CPU dead loop). The labelled evidence is user-space metrics such as `pod_cpu_usage` and request latency (p. 5).
- No kernel-level data. No perf, ftrace, eBPF or LTTng. Node-level signals come from Prometheus and the ARMS Agent only. So it cannot test kernel-trace analysis.
- The Efficiency limitation (no latency, token or tool-call cost, p. 9) matches a gap we also care about when measuring agents.

## To verify

- Venue, arXiv id (hint: 2606.29193), submission date and year. None are in the extracted text. Check the PDF first page or arXiv.
- Author order. Read from a multi-column title block; confirm against arXiv metadata.
- Efficiency formula (Eq. 3, p. 5). The extraction shows `min(1.0, exp(-APL-55))`. It is probably `exp(-(APL - 5)/5)`, but do not cite the constants without checking the PDF.
- LA formula (Eq. 1, p. 5) shows as "LA = Lc Lt", presumably Lc / Lt (correct over total). Confirm.
- Numeric values in the Figure 6 JSON (p. 7) are garbled (e.g. "882 9", "0 .50"). Do not cite them.
- Figures 1, 2, 3, 5 could not be read (captions only).
- Table 2: two row pairs are merged in extraction (pod failure 45 / pod kill 15; cpu stress 22 / memory stress 20). The counts sum to 400, so they are very likely right, but check the PDF.
- Whether Redis is counted in "13 services and 33 pods" (p. 4).
- AIOps2025 license, RCA100 answer-key access conditions, whether the scoring code is really in the repository, and whether aiops.cn GitLab needs registration. Not stated in the paper; check the repository.
- RCA100 time span and whether cases carry timestamps. Not stated.
- Number of (fault type, instance) repeats in AIOps2025 and the meaning of the "phase" partition. Not stated; compute from the label files.
- All quotes were re-spaced by hand; check exact wording in the PDF.
