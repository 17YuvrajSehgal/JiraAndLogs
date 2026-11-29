# Rethinking RCA evaluation with a fault propagation-aware benchmark (Fang et al.)

## Citation

- **APA:** Fang, A., Zhang, S., Yang, Y., Wu, H., Xu, J., Wang, X., Wang, R., Wang, M., Lu, Q., & He, P. ({year: to verify}). Rethinking the evaluation of microservice RCA with a fault propagation-aware benchmark. {venue, volume, issue, pages, DOI: to verify. The file we read has only ACM template placeholders.}
- **In-text:** (Fang et al., {year to verify})
- **PDF:** `referenced-research-papers/Fang_2026_RethinkingRCAEvaluation.pdf`
- **Version:** Preprint (arXiv version, per the search metadata). The file still has the unfilled ACM template: "Conference acronym 'XX", "2018", "https://doi.org/XXXXXXX.XXXXXXX", "Publication date: December 2018", placeholder CCS concepts and keywords (p. 1). So venue, year, DOI and page range cannot be confirmed from this file. Page numbers in these notes are the preprint's (1-20) and will differ from the published version.
- **Cite key:** fang2026rethinking

```bibtex
@article{fang2026rethinking,
  author  = {Fang, Aoyang and Zhang, Songhan and Yang, Yifan and Wu, Haotong and Xu, Junjielong and Wang, Xuyang and Wang, Rui and Wang, Manyi and Lu, Qisheng and He, Pinjia},
  title   = {Rethinking the Evaluation of Microservice RCA with a Fault Propagation-Aware Benchmark},
  journal = {},
  year    = {},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Unverified search metadata (not in the file, do not cite until checked): Proc. ACM Softw. Eng. (FSE 2026), DOI 10.1145/3797100, arXiv 2510.04711.

Authors and affiliation as printed (p. 1): all ten authors are at The Chinese University of Hong Kong, Shenzhen. Pinjia He is the corresponding author.

## Why it matters for our paper (2–4 lines)

It is the strongest published evidence that public RCA benchmarks are too easy: a rule that counts alerts per service matches or beats published SOTA on most of them. That supports a benchmark-validity framing (b) and warns us that any "RCA improves with retrieved memory" result on Online Boutique style data can be explained by easy faults. It also gives a new, harder Train-Ticket dataset (1,430 cases, 25 fault types, fault-type and service labels) that could be the telemetry side of framing (a). Use in: intro, related work, threats, and dataset choice.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical benchmark-validity study + new benchmark + re-evaluation of 11 methods |
| Data source | Existing: Nezha (TT, OB), Eadro (TT, SN), RCAEval RE2 and RE3 (TT, OB, SS), AIOps-2021, GAIA (stats only). New: own fault injection on Train-Ticket (p. 4, p. 8) |
| Scope (country, system, domain) | Microservice RCA. New data is one system only: Train-Ticket, 50 services, on Kubernetes (p. 9, p. 12) |
| Period | Not stated. New dataset covers 188.1 hours of collection (p. 13) |
| Sample size (N, unit) | Old benchmarks: 737 fault cases in 11 sub-datasets (Table 3, p. 7). New: 1,430 validated failure cases kept from 9,152 injections (p. 12-13) |
| Main method | (1) SimpleRCA heuristic vs published SOTA numbers. (2) Classify each old case as Type I/II/III by where the symptom is strongest. (3) Build a new benchmark with SLI-based validation. (4) Re-run 11 RCA methods on it |
| Evaluation (metric, baseline) | Top@1/3/5, Avg@3/5, MRR, running time. Service-level labels only. Baseline: SimpleRCA (p. 4, p. 10 footnote 3) |
| Main finding (one line, with number) | SimpleRCA beats or comes within 0.1 Top@1 of SOTA on 9 of 11 old sub-datasets (it wins on 7). 86% of old cases are Type I or II. On the new benchmark 11 SOTA methods average Top@1 0.21, best 0.37 (p. 6, p. 7-8, p. 14) |

## Section-by-section notes

### Abstract (p. 1)

- Claim: benchmarks used to evaluate RCA models are "often too simple to reflect real-world scenarios".
- Evidence 1: simple rule-based methods match or beat SOTA on "four widely used public benchmarks". The four are the benchmark families Nezha, Eadro, RCAEval and AIOps-2021. They split into 11 sub-datasets in Table 2.
- New dataset: 1,430 validated failure cases from 9,152 injections, 25 fault types in 6 categories, dynamic workload, hierarchical labels from service down to code level.
- Each case is validated to have an impact on user-facing SLIs.
- Re-evaluation: 11 SOTA models, average Top@1 0.21, best 0.37. Run time goes from seconds to hours.
- Three failure patterns: scalability issues, observability blind spots, modeling bottlenecks.
- Says the framework, dataset and re-implemented models are publicly released. No link is given in this file.

### 1. Introduction (p. 1-3)

- Motivation: downtime cost "estimated to exceed $23,000 per minute" (p. 2). The source is a CloudZero blog [15], not a study. Do not reuse this number.
- Core question (p. 2): is reported SOTA progress real, or an effect of simple benchmarks?
- Key observation (p. 2): in most cases of existing datasets, the root-cause service shows the most prominent symptom. So simple correlation finds it. No causal reasoning is needed.
- Framework novelties (p. 2):
  1. Systematic fault generation: 31 fault types in 6 categories, "layered random sampling".
  2. Impact-driven validation: keep a fault only if it degrades user-facing SLIs (success rate, latency). 25 of 31 types survive.
  3. Dynamic environment: Train-Ticket with 50 services, state-machine workload.
- "A large portion of injected faults are silent" (p. 2). This is presented as an overlooked fact about fault injection.
- Honest caveat (p. 2): the 25 fault types "may not perfectly mirror the distribution of production incidents".
- The 11 methods were re-engineered into one containerized framework with a standard input format, deployable on Kubernetes (p. 2-3).
- Scalability example: CausalRCA needs over 10 minutes for one case of 8 minutes of data (p. 3).
- Five contributions listed (p. 3): show over-simplicity; new benchmark framework; failure patterns; unified evaluation ecosystem; guidelines plus artifact.

### 2. Related Work (p. 3-4)

- 2.1: RCA methods by modality: metric-based, log-based, trace-based, then multi-modal fusion. Only a listing, no analysis.
- 2.2: Pham et al. [32] (ASE 2024, "How Far Are We?") benchmarked 9 causal discovery and 21 RCA methods. Finding: no method is best everywhere and many struggle to beat random selection on large systems (p. 3). Performance on synthetic datasets does not predict performance on real systems (p. 4).
- Positioning: Pham et al. found the symptom (inconsistent results). This paper says it addresses the cause (how benchmarks are built).
- Related work is very short (about half a page). No LLM-based or agent-based RCA is discussed. No retrieval or incident-history method is discussed.

### 3. Preliminary Study (p. 4-8)

Three questions (p. 4): RQ1 what do existing datasets look like; RQ2 how does a simple heuristic do against SOTA; RQ3 why does the heuristic do well.

**3.1.1 Datasets (p. 4).** Eadro (TT, SN), Nezha (TT, OB), RCAEval RE2 and RE3 (RE1 dropped because it is metrics only), AIOps-2021, GAIA.

**3.1.2 SimpleRCA (p. 4).** This is the simple baseline. It runs rule-based detectors per service, counts alerts, and ranks the service with the most alerts first.
- Metrics: threshold detector per metric. Threshold from 3-sigma or the 95th percentile of history.
- Traces: P95 latency per service. Alert if it is a multiple (example given: 3x) of the normal-period baseline.
- Logs: count lines with keywords such as ERROR, FAIL, EXCEPTION. Alert if the count passes a preset threshold.
- The authors say it "is not a practical RCA solution, but a tool to test" datasets (p. 4).
- The exact thresholds are given only as examples ("e.g."). It is not said whether they were tuned per dataset.

**3.1.3 Setup (p. 4-5).** SOTA baseline per dataset is the best method from that benchmark's own paper (Eadro, Nezha, Baro) or a general method (ART for AIOps-2021). Metrics: Top@K, Avg@K, MRR, running time. Note: the text defines Avg@K as "the average rank of the correct root cause within the top K" (p. 4), but the values in the tables are between 0 and 1 and rise with K, so it is really the mean of Top@1..Top@K.

**3.2.1 RQ1: dataset characteristics (p. 5).** Three limits:
1. Few cases. All except GAIA have fewer than 200 faults. Eadro and Nezha sub-datasets have under 100. AIOps-2021 has 159.
2. Simple request structure. RE2-TT and RE3-TT deploy 69 services but requests touch only 27. Seven datasets have max call depth 2-3.
3. Narrow fault spectrum. Most have one or two fault categories, or are strongly skewed (GAIA).

**3.2.2 RQ2: SimpleRCA vs SOTA (p. 6).** See Table 2 below. SOTA numbers are copied from the original papers, not re-run. GAIA is left out because of inconsistent ground truth (footnote 1, p. 6): many injected faults show in logs but only a subset is labeled.
- Authors' summary: where SOTA wins, "the gap is within 0.1, except for Eadro". They explain Eadro's high score by "substantial overlaps in patterns between the training and testing sets" (p. 6). No evidence is shown for this overlap claim.
- Efficiency: SimpleRCA is much faster than SOTA except Baro. Baro is faster but worse: average Top@1 on RCAEval is 0.24 vs 0.58 for SimpleRCA (p. 6).

**3.2.3 RQ3: why (p. 7-8).** Two checks on each dataset.
- Observability completeness. Two rules: (a) each fault type must have the telemetry that can show it (network faults need full traces, CPU faults need CPU metrics); (b) the fault must reach user-facing status codes. Result: 0.99 of cases (733 of 737) miss at least one type of data. Only 4 cases, all in RE2-OB, pass (p. 7).
- Fault pattern classes. A service has a "pronounced" symptom if a fault-relevant metric or the log error count in the fault period passes a threshold, for example twice the average of the normal period (p. 7).
  - Type I: pronounced symptom only in the injected service (too local).
  - Type II: no pronounced symptom anywhere (fault too weak).
  - Type III: stronger symptom in a service other than the injected one.
- Result: Type I + Type II = 0.86 of all cases (p. 8). Type I alone is 0.68. This is the paper's explanation: Type I is why SimpleRCA wins, Type II is why all methods sometimes fail.
- Nezha-TT and Nezha-OB have zero Type III cases (p. 8).
- RE3-OB has 0.70 Type III, but the authors doubt it: most are code-level faults seen in logs, and their rule only counts error lines (p. 8). So the classifier itself is rough for log-visible faults.
- Fig. 2 (p. 7): three CPU faults in Eadro where only the injected service moves and others stay flat. The plot itself is not in the text extraction.

### 4. Dataset Construction (p. 8-11)

**4.1 Overview (p. 8).** Six-stage loop (Fig. 3): system (Train-Ticket) -> load generator -> controller with fault space -> OpenTelemetry collection -> hierarchical ground truth -> validator. A feedback step lets humans steer later injections toward under-represented fault types ("human-in-the-loop").

**4.2 System (p. 8-9).**
- Train-Ticket, 50 services, "largest-to-date (as far as we know)" open-source microservice system. Built on the Nezha release of Train-Ticket, which puts trace IDs into logs (footnote 2, p. 9).
- Monitoring stack: references [11-13] are Hubble (Cilium), kube-prometheus, OpenTelemetry Collector.
- They fixed bugs and bottlenecks in Train-Ticket. Example: JVM heap too small for several services caused random latency spikes under load. So their Train-Ticket is a modified one.

**4.3 Workload (p. 9).** State-machine load generator. A request needs parameters. Each can be filled in different ways, some of which start sub-workflows. Example: booking has 6 x 3 x 2 = 36 path combinations. The generator "will be made publicly available".

**4.4 Fault space (p. 9-10).** Chaos Mesh. 31 fault types. Text says "seven categories" but Table 4 lists six. Continuous parameters are discretized. Fault space is more than 10^16 configurations.

**4.5 Data collection (p. 10).** OpenTelemetry stack. Modalities: Kubernetes-level metrics, trace-correlated logs, distributed traces, L4/L7 network telemetry. Unified schema stored in ClickHouse. Schema is said to be in their repository (no link in the file).

**4.6 Ground truth (p. 10).** Labels come directly from the injection parameters: fault type and target. Hierarchy (Fig. 5): Service, Pod, Container, and where it applies Metric, Span or Function. Footnote 3: "In this study, we only use service level labels, since it is the only common granularity across all methods." So the fine labels exist but are never evaluated.

**4.7 Impact-driven selection (p. 10).** A fault is kept "if and only if it produces a discernible anomaly at the system's entry points". Success rate: Z-test for a significant drop. Latency: hard threshold (example 10 seconds) plus adaptive statistical thresholds. Output: "Has Anomaly" or "No Anomaly". The authors admit this drops subtle gray failures.

**4.8 Injection strategy (p. 10-11).** Stratified random sampling: strata are the fault categories, random parameters inside each.

### 5. Study Design (p. 11-12)

- RQ4: how the new benchmark differs in scale, diversity, complexity. RQ5: how SOTA does on it and how it fails.
- Extra scalability test: run time vs trace volume from 2,000 to 18,000 traces, for trace/log methods (p. 11).
- 11 methods (p. 11): graph-based MicroRank, MicroRCA, MicroHECL, MicroDig; learning-based DiagFusion, Eadro, Art; causal/statistical ShapleyIQ, Nezha, CausalRCA, Baro.
- "Systematic, best-effort hyperparameter tuning" for each model on the new benchmark (p. 11-12). No tuning details given.
- Case protocol (p. 12): 4 minutes warm-up, 4 minutes normal data, 4 minutes fault data. The whole environment is redeployed after each injection. So each case is one single-fault 8-minute window, independent of the others.
- Trained models (Art, DiagFusion, Eadro): split "by fault type", 80% train, 20% test (p. 12).
- Hardware (p. 12): server with two EPYC 9754 CPUs and 1.48 TiB memory. Kubernetes cluster of 1 master and 6 workers, each worker 128 cores and 128 GB. Each algorithm limited to 128 cores and 128 GB.

### 6. Study Results (p. 12-17)

**6.1.1 Injection outcome (p. 12-13).**
- 9,152 injections over 31 fault types gave 1,430 validated cases. 84.4% were "No Anomaly" (p. 13). So only about 1 in 6 injections had user-visible impact.
- Two reasons:
  - Intensity. CPUStress and MemoryStress: "near 100%" of first injections had no impact. Too low does nothing. Too high and the OOM killer or scheduler kills the stress process (p. 13).
  - Location. JVM faults (JVMReturn, JVMCPUStress) often hit methods the workload never calls (p. 13).
- Faults that almost always hit: HTTPResponseReplaceCode 98%, HTTPRequestAbort 100% (p. 13).
- 6 fault types never produced impact and were dropped. Final: 1,430 unique fault configurations, 25 fault types (p. 13). The paper does not name the 6 dropped types in the text.
- Counts per fault type are not balanced on purpose. No duplicate injections (p. 13). Counts per type are only in Fig. 6, which the extraction lost.

**6.1.2 Comparison with old benchmarks (p. 13-14).**
- Workload: average 16.47 QPS, max 37.6. 154.7 million log lines, 11.2 million traces, 188.1 hours (p. 13). Old Train-Ticket datasets: Nezha-TT 0.14, Eadro-TT 0.25, RE2-TT 4.35, RE3-TT 1.34 QPS (p. 13).
- Coverage: 84% of services touched by requests (42 of 50). RE2-TT 39% (27/69), Nezha-TT 61% (28/46), Eadro-TT 48% (13/27) (p. 14).
- Depth: max call depth 7 (trace length 20). Others are mostly 2-4 (p. 14).
- Metrics: 78 metric types. Eadro has 7, GAIA 949 (p. 14).
- "Symptom drift" is named: the worst symptom appears far downstream of the root cause (p. 14).

**6.2.1 Overall (p. 14).** Mean Top@1 over the 11 SOTA methods is 0.21. Best is MicroRCA at 0.37. SimpleRCA gets 0.28. See Table 5 below.

**6.2.2 By fault type (p. 15, Fig. 8).**
- Easy: ContainerKill, PodKill, JVMMemoryStress. Baro MRR 0.87 on ContainerKill and 0.95 on JVMMemoryStress.
- Hard: network faults (NetworkCorrupt, NetworkLoss) and JVMReturn. Best MRR on NetworkCorrupt is 0.40 (ShapleyIQ).
- Near zero for almost all: DNSRandom, TimeSkew. The Fig. 8 caption also lists CPU and memory stress and MySQL faults as poor.
- ShapleyIQ gets MRR > 0.97 on HTTPRequestDelay and HTTPResponseDelay.

**6.2.3 By algorithm (p. 15-16, Fig. 9).**
- "All-or-nothing" methods: Eadro, MicroHECL, partly MicroDig and MicroRCA. Top@1 = Top@3 = Top@5.
- Good rankers: SimpleRCA, ShapleyIQ, Baro. Example: on HTTPRequestAbort SimpleRCA has Top@1 0.13 but Top@5 0.93 (p. 16).
- No method is best on all fault types.
- SimpleRCA MRR: ContainerKill 0.75, JVMMemoryStress 0.76. It drops on network faults. The authors read this as proof that the root cause is "decoupled from the most obvious symptoms" (p. 16).

**6.2.4 Failure modes (p. 16-17).**
- Manual analysis of 262 cases where at least 10 of the 12 models failed (11 SOTA + SimpleRCA). Inductive coding. A case can have several labels.
- Scalability: CausalRCA 927.11 s and Nezha 94.62 s on average per 8-minute window with no resource limit (p. 17). With 4 cores, time grows at least linearly with data volume for all except SimpleRCA (Fig. 11).
- Observability blind spots, three kinds (p. 17):
  - Signal loss: telemetry stops (PodKill) and the model does not treat silence as a signal.
  - Infrastructure level: fault is in an unmonitored part such as a database. The authors included these on purpose.
  - Semantic gap: telemetry sources disagree, for example an error log with a "success" trace status.
- Modeling bottlenecks: assumptions break. Nezha assumes faults raise event frequency. PodKill removes events, so Nezha reads it as normal (p. 17).
- The shares of the three modes are only in Fig. 10. No numbers in the text.

### 7. Discussion (p. 17-18)

**7.1 Threats.**
- Internal: baseline configuration (they say they used "official implementations and prescribed setups"), framework bugs, human error in the failure coding (three authors cross-checked) (p. 17).
- External: one system only (Train-Ticket). 11 models may not cover the field (p. 18).
- Construct: QPS and coverage are proxies and "may not fully capture diagnostic difficulty". Top@K and MRR do not reflect operator needs such as interpretability. "Full utility evaluation requires human studies" (p. 18).

**7.2 Implications.**
- Benchmark design (p. 18): the "oracle problem". Using user-facing SLIs as the filter labels subtle real degradations as ineffective. Future benchmarks should include system-level issues such as metastable states. Top@K ignores the cost of checking a ranked list. They want metrics for "diagnostic coherence" (not defined).
- Model design (p. 18): fault-aware algorithms, holistic modeling instead of "loudest noise", lightweight methods.

### 8. Conclusion (p. 18)

Repeats the main numbers (0.21 average, 0.37 best). Calls for co-design of models and benchmarks.

### 9. Data Availability (p. 18)

One sentence: "We promise that we will release all the code, baseline implementations, and datasets as open source." No URL, no DOI, no license in this version.

### Appendices

None. The file ends with the reference list (52 entries, p. 18-20).

## Tables and figures explained

**Table 1 (p. 5): statistics of existing benchmarks.** Columns: cases, services, services touched by requests, max call depth, logs (millions), metric count, sampling interval, traces (millions), duration, QPS.

| Dataset | System | Cases | Svcs | Svcs by requests | Max depth | QPS |
| --- | --- | --- | --- | --- | --- | --- |
| Nezha-TT | Train-Ticket | 45 | 46 | 28 | 4 | 0.13 |
| Nezha-OB | Online Boutique | 56 | 10 | 10 | 2 | 1.59 |
| Eadro-TT | Train-Ticket | 81 | 27 | 13 | 3 | 0.25 |
| Eadro-SN | SocialNetwork | 36 | 12 | 12 | 3 | 8.38 |
| AIOps-2021 | E-commerce | 159 | 18 | 12 | 4 | 61.63 |
| GAIA | MicroSS | 1097 | 10 | 10 | 2 | 1.16 |
| RE2-TT | Train-Ticket | 90 | 69 | 27 | 5 | 4.35 |
| RE3-TT | Train-Ticket | 30 | 69 | 27 | 3 | 1.34 |
| RE2-OB | Online Boutique | 90 | 17 | 7 | 2 | 16.42 |
| RE3-OB | Online Boutique | 30 | 28 | 7 | 2 | 6.51 |
| RE2-SS | Sock Shop | 90 | 16 | NA | NA | NA |
| RE3-SS | Sock Shop | 30 | 26 | NA | NA | NA |

What it means: the datasets are small (30 to 159 cases, except GAIA). On Online Boutique, requests are only 2 hops deep and in RCAEval touch only 7 services. With 2 hops there is almost no room for a fault to travel, so the faulty service is nearly always the loudest one. This applies directly to our Online Boutique data. One oddity: the RE2-OB trace count prints as "2.1M" in a column already in millions (likely a typo for 2.1).

**Table 2 (p. 6): SimpleRCA vs SOTA.** Values are Top@1 unless noted. SOTA numbers are from the original papers. The first three RCAEval rows were interleaved with footnote text in the extraction. I rebuilt them and checked them against the stated averages (BARO 0.24, SimpleRCA 0.58), which match. Still listed in "To verify".

| Dataset | SOTA method | SOTA Top@1 | SimpleRCA Top@1 | SimpleRCA Top@5 | Who wins Top@1 |
| --- | --- | --- | --- | --- | --- |
| RE2-OB | BARO | 0.14 | 0.47 | 1.00 | SimpleRCA |
| RE2-TT | BARO | 0.67 | 0.80 | 0.93 | SimpleRCA |
| RE2-SS | BARO | 0.14 | 0.24 | 0.97 | SimpleRCA |
| RE3-OB | BARO | 0.00 | 0.30 | 0.90 | SimpleRCA |
| RE3-TT | BARO | 0.50 | 0.83 | 1.00 | SimpleRCA |
| RE3-SS | BARO | 0.00 | 0.83 | 0.90 | SimpleRCA |
| Nezha-TT | Nezha | 0.87 | 0.93 | 0.98 | SimpleRCA |
| Nezha-OB | Nezha | 0.93 | 0.91 | 0.91 | Nezha by 0.02 |
| Eadro-TT | Eadro | 0.99 | 0.81 | 0.83 | Eadro by 0.18 |
| Eadro-SN | Eadro | 0.97 | 0.83 | 0.83 | Eadro by 0.14 |
| AIOps-2021 | ART | 0.72 | 0.63 | 0.91 | ART by 0.09 |

What it means:
- SimpleRCA wins Top@1 on 7 of 11 sub-datasets and is within 0.1 on 2 more. Only Eadro's own datasets show a clear SOTA lead.
- The RCAEval comparison is weak evidence. BARO uses metrics only, while SimpleRCA uses metrics, logs and traces. A Top@1 of 0.00 for BARO on RE3 means BARO cannot see code-level faults that show in logs. So that gap shows "logs matter", not "SOTA is no better than rules".
- SimpleRCA Top@1 is not high everywhere: 0.24 on RE2-SS, 0.30 on RE3-OB, 0.47 on RE2-OB. "Too easy" is best supported for Nezha-TT, Nezha-OB, RE2-TT, RE3-TT, RE3-SS and the Eadro pair (all 0.80 or more).
- Run time for SimpleRCA is 0.11 s to 5.99 s per dataset row. Most SOTA rows have NA time because numbers come from the papers.

**Table 3 (p. 7): observability completeness and fault pattern types.**

| Dataset | Cases | Incomplete | Type I | Type II | Type III | I + II |
| --- | --- | --- | --- | --- | --- | --- |
| Nezha-TT | 45 | 45 (1.00) | 0.93 | 0.07 | 0.00 | 1.00 |
| Nezha-OB | 56 | 56 (1.00) | 0.91 | 0.09 | 0.00 | 1.00 |
| Eadro-TT | 81 | 81 (1.00) | 0.75 | 0.25 | 0.00 | 1.00 |
| Eadro-SN | 36 | 36 (1.00) | 0.50 | 0.44 | 0.06 | 0.96 (as printed) |
| AIOps-2021 | 159 | 159 (1.00) | 0.63 | 0.16 | 0.21 | 0.79 |
| RE2-TT | 90 | 90 (1.00) | 0.67 | 0.17 | 0.17 | 0.83 |
| RE3-TT | 30 | 30 (1.00) | 0.83 | 0.00 | 0.17 | 0.83 |
| RE2-OB | 90 | 86 (0.96) | 0.59 | 0.28 | 0.13 | 0.87 |
| RE3-OB | 30 | 30 (1.00) | 0.30 | 0.00 | 0.70 | 0.30 |
| RE2-SS | 90 | 90 (1.00) | 0.60 | 0.27 | 0.13 | 0.87 |
| RE3-SS | 30 | 30 (1.00) | 0.83 | 0.00 | 0.17 | 0.83 |
| All | 737 | 733 (0.99) | 0.68 | 0.18 | 0.14 | 0.86 |

What it means:
- Only 14% of all cases (about 103 of 737) have the strongest symptom somewhere other than the injected service. Those are the only cases where a method must reason about propagation.
- Type I rate lines up with SimpleRCA Top@1 for Nezha-TT (0.93 vs 0.93) and Nezha-OB (0.91 vs 0.91). This is the cleanest support for the paper's explanation.
- The "incomplete" column is close to 1.00 everywhere, so it does not separate datasets. The completeness rule is strict and defined by the authors. It mostly shows that old datasets do not check user-facing impact.
- The printed 0.96 for Eadro-SN does not equal 0.50 + 0.44 = 0.94. Rounding or a typo.

**Table 4 (p. 10): the 31 fault types.**
- Resource: PodKill, PodFailure, ContainerKill, MemoryStress, CPUStress.
- Network: Delay, Loss, Duplicate, Corrupt, Bandwidth, Partition.
- HTTP: ReqAbort, RespAbort, ReqDelay, RespDelay, RespReplaceBody, RespPatchBody, ReqReplacePath, ReqReplaceMethod, RespReplaceCode.
- Code (JVM): Latency, Return, Exception, GC, CPUStress, MemoryStress, MySQLLatency, MySQLException.
- DNS: DNSError, DNSRandom.
- Time: TimeSkew.

Six categories, 31 types. Which 25 survive is not listed.

**Table 5 (p. 14): results on the new benchmark.**

| Algorithm | Top@1 | Top@3 | Top@5 | MRR | Time (s) |
| --- | --- | --- | --- | --- | --- |
| Baro | 0.36 | 0.50 | 0.58 | 0.44 | 0.99 |
| CausalRCA | 0.22 | 0.40 | 0.42 | 0.31 | 927.11 |
| MicroDig | 0.35 | 0.61 | 0.67 | 0.48 | 19.03 |
| MicroHECL | 0.34 | 0.34 | 0.34 | 0.34 | 34.82 |
| MicroRank | 0.04 | 0.18 | 0.25 | 0.12 | 36.29 |
| MicroRCA | 0.37 | 0.50 | 0.64 | 0.45 | 35.64 |
| Nezha | 0.04 | 0.08 | 0.08 | 0.05 | 94.62 |
| ShapleyIQ | 0.22 | 0.36 | 0.52 | 0.31 | 42.74 |
| SimpleRCA | 0.28 | 0.60 | 0.80 | 0.47 | 0.90 |
| DiagFusion (test set) | 0.13 | 0.17 | 0.22 | 0.16 | 3.03 |
| Eadro (test set) | 0.16 | 0.16 | 0.16 | 0.16 | 32.75 |
| Art (test set) | 0.04 | 0.08 | 0.10 | 0.06 | 8.10 |

What it means:
- The 0.21 average is correct for the 11 SOTA methods (I recomputed: 2.27 / 11 = 0.206).
- The simple baseline is still competitive on the new benchmark. SimpleRCA has the best Top@5 of all (0.80) and the second-best Top@3 and MRR (0.60 and 0.47, behind MicroDig 0.61 and 0.48). Its Top@1 of 0.28 beats 7 of the 11 SOTA methods. So the new benchmark does not show that complex methods beat the simple rule. It shows that everything is bad at Top@1.
- Top@5 = 0.80 for SimpleRCA means the true service is among the five noisiest services in 4 of 5 cases. Out of about 42-50 candidate services this is far above chance. The root cause is usually loud, just not the loudest.
- Baro (metrics only, 0.99 s) is one point below the best method (0.36 vs 0.37). The gap among the top four (0.34 to 0.37) is small and has no confidence intervals.
- The three trained methods are scored on a 20% test set, the other nine on the full dataset. These rows are not on the same population.
- Nezha falls from 0.87 / 0.93 Top@1 on its own data (Table 2) to 0.04 here. Eadro falls from 0.99 / 0.97 to 0.16. Largest drops in the paper.
- Bold marks (best result per column) are lost in the extraction.

**Figures (content not recoverable from text; captions only).**
- Fig. 1 (p. 5): fault type distribution of existing datasets.
- Fig. 2 (p. 7): Eadro CPU fault case study.
- Fig. 3 (p. 8): six-stage pipeline.
- Fig. 4 (p. 9): state-machine workload model.
- Fig. 5 (p. 10): label hierarchy.
- Fig. 6 (p. 12): per fault type, how many injections were Has Anomaly vs No Anomaly. The caption says "three types" of datasets but the text names only two classes.
- Fig. 7 (p. 14): radar-style comparison on "eight key attributes"; caption lists only five.
- Fig. 8 (p. 15): Top@1, MRR, Avg@5 per algorithm per fault type.
- Fig. 9 (p. 16): failure rate per algorithm per fault type at Top@1/3/5.
- Fig. 10 (p. 17): shares of the three failure modes.
- Fig. 11 (p. 17): run time vs trace volume with 4 cores.

## Key findings to cite (with page numbers)

- A rule-based baseline (count alerts per service) reaches Top@1 0.93 on Nezha-TT vs 0.87 for Nezha, and 0.83 on RE3-TT and RE3-SS vs 0.50 and 0.00 for BARO (p. 6).
- Where SOTA wins, the gap is within 0.1 Top@1 except on the Eadro datasets (p. 6).
- On RCAEval (six sub-datasets) BARO averages Top@1 0.24 vs 0.58 for SimpleRCA (p. 6).
- 86% of 737 cases in 11 public sub-datasets are Type I (symptom only in the injected service, 68%) or Type II (no clear symptom, 18%). Only 14% are Type III (p. 7-8).
- Nezha-TT and Nezha-OB contain only Type I/II cases (p. 7-8).
- 99% of cases (733 of 737) lack at least one kind of observability data under the authors' criterion (p. 7).
- All public datasets except GAIA have fewer than 200 fault cases (p. 5).
- Online Boutique datasets have max call depth 2 (Table 1, p. 5).
- 84.4% of 9,152 fault injections on Train-Ticket produced no user-visible anomaly (p. 13).
- New benchmark: 1,430 cases, 25 fault types, 16.47 average QPS, 154.7 M log lines, 11.2 M traces, 188.1 hours, 84% service coverage, max depth 7, 78 metric types (p. 13-14).
- 11 SOTA methods average Top@1 0.21 on the new benchmark; best is MicroRCA at 0.37; SimpleRCA 0.28 (p. 14).
- CausalRCA takes 927.11 s on average for one 8-minute case (p. 14, p. 17).
- In 262 cases at least 10 of 12 methods fail (p. 16). That is 18% of 1,430.
- GAIA has inconsistent ground-truth annotation (p. 6, footnote 1).

## Quotable sentences

> "Is the reported progress of SOTA algorithms a true reflection of their advanced designs, or is it an artifact of the inherent simplicity of the benchmarks used for their evaluation?" (p. 2)

> "SimpleRCA is not a practical RCA solution, but a tool to test whether existing datasets capture real-world complex fault-cause relationships." (p. 4)

> "The prevalence of Type I cases explains why SimpleRCA achieves surprisingly strong performance-faults confined to a single service are inherently easy to localize." (p. 8)

> "Current RCA benchmarks suffer from two systemic shortcomings: (i) incomplete observability depriving models of essential diagnostic signals, and (ii) oversimplified or under-expressed fault patterns making evaluation unreliable." (p. 8, finding box)

> "a significant methodological flaw in existing benchmarks is the often-unspoken assumption that every injected fault manifests as an observable problem." (p. 10)

> "Although this set of 25 fault types may not perfectly mirror the distribution of production incidents, it represents a far broader and more structured exploration of failure modes" (p. 2)

> "standard evaluation metrics (e.g., Top@K, MRR) do not fully reflect the practical needs of an operator" ... "full utility evaluation requires human studies." (p. 18)

> "We promise that we will release all the code, baseline implementations, and datasets as open source." (p. 18)

(Spaces were lost in the text extraction; quotes above are re-spaced. Check wording against the PDF before using.)

## Methodology weaknesses and things glossed over

- **The new benchmark is never put through the paper's own Type I/II/III test.** The whole case against old benchmarks rests on Table 3. The same table is not shown for the new dataset. "Fault propagation-aware" in the title is supported only by proxies (depth, coverage, QPS) and by low scores. This is the largest gap.
- **The simple baseline is still competitive on the new benchmark.** SimpleRCA has the best Top@5 (0.80) and beats 7 of 11 SOTA methods at Top@1. Metrics-only Baro is second-best at Top@1 in under a second. The text says simple rules "cannot" capture the failures (p. 14), which the table does not support beyond Top@1.
- **Low scores can come from hard cases or from bad signal.** Infrastructure faults in unmonitored databases were added on purpose (p. 17). DNS and TimeSkew faults give near-zero scores for all methods and may leave no usable telemetry. The paper does not separate "hard but solvable" from "not solvable from the data". There is no upper bound, no human or oracle baseline.
- **SOTA numbers in Table 2 are copied from the original papers.** Different splits and preprocessing. SimpleRCA is run by the authors with their own thresholds. Not a same-population comparison.
- **RCAEval comparison is unequal in modality.** BARO is metrics-only; SimpleRCA uses three modalities.
- **SimpleRCA thresholds are not specified.** Only examples (3-sigma, P95, 3x, "predefined threshold"). No statement on whether they were tuned per dataset or with knowledge of labels. No sensitivity analysis.
- **Type classification threshold is also an example** ("e.g., twice the average"). The authors admit the rule is too rough for log-visible code faults (RE3-OB, p. 8). No sensitivity analysis.
- **Eadro's lead is dismissed without evidence.** "Substantial overlaps in patterns between the training and testing sets" (p. 6) is asserted only.
- **Mixed populations in Table 5.** Trained models on a 20% test set, others on all 1,430 cases. The meaning of "partition by fault type" is unclear: stratified by type, or whole types held out?
- **Contradiction on baseline setup.** Section 5.3 says they tuned hyperparameters and did not use defaults (p. 11-12). Threats says they used "official implementations and prescribed setups" (p. 17). The intro says methods were "re-engineered" (p. 2-3). A re-implementation bug could explain some very low scores (Nezha 0.04, MicroRank 0.04, Art 0.04). No check that the re-implementations reproduce the original numbers on the original datasets.
- **No statistics.** No confidence intervals, no significance tests, no repeated runs or seeds.
- **Selection by SLI impact biases the dataset.** It keeps faults that break user requests. HTTP abort faults pass 98-100% of the time, so they are likely over-represented. Counts per fault type are only in a figure. Overall averages depend on this mix.
- **Single system, single-fault, short windows.** One modified Train-Ticket. One fault per case. 4 minutes normal + 4 minutes fault. Fresh redeploy each time. Real incidents are longer, overlap, and happen on systems with history.
- **Label granularity is promised but unused.** Only service-level evaluation (footnote 3, p. 10).
- **Inconsistent numbers.** 6 vs 7 fault categories (p. 1 and Table 4 vs p. 9, p. 11). Nezha-TT QPS 0.13 (Table 1) vs 0.14 (p. 13). Eadro-SN I+II printed 0.96 vs 0.94 from the columns. Fig. 7 caption "eight attributes" lists five. Fig. 6 caption "three types" vs two classes.
- **Failure-mode study.** 262 cases coded by three authors. No agreement score. Shares only in a figure.
- **Availability is a promise.** No link, DOI or license in this version. Placeholder ACM metadata shows the file was not final.
- **Realism claim is untested.** The paper argues the benchmark is closer to production but compares nothing with production incident data.
- **Related work is thin** and has no LLM or agent-based RCA, though the benchmark is likely to be used for that.

## Open questions the paper leaves

- What share of the 1,430 new cases is Type III? — We could compute it from the released data. It is a cheap, citable measurement for framing (b).
- How many of the hard cases are solvable from the telemetry at all? — A retrieval or agent study with an oracle check could answer this.
- Does knowledge of past similar faults help on the hard classes (network, DNS, TimeSkew, JVMReturn)? — This is exactly framing (a). The paper has no memory, retrieval or history-based method.
- Do LLM or agent RCA methods behave differently from the 11 classic methods here? — Not tested.
- Are the fine labels (pod, span, function) accurate and usable? — Never evaluated.
- Do the findings hold on a second system (for example OpenTelemetry Demo)? — Not tested. Our OTel Demo data could be a second point.
- How should gray failures and faults with no SLI impact be validated? — The authors name this "oracle problem" and leave it open (p. 18).
- What metric reflects operator cost better than Top@K? — Left open ("diagnostic coherence", undefined, p. 18).
- How does SimpleRCA behave under different thresholds? — Not reported.

## How we can use it

- **Related-work sentence (draft):** "Fang et al. show that a rule that ranks services by alert count matches or beats published state-of-the-art RCA methods on most public benchmarks, and that 86% of 737 public fault cases show clear symptoms only at the injected service or nowhere (Fang et al., year to verify). On their harder Train-Ticket benchmark, eleven methods average 0.21 Top@1." Check venue and year before use.
- **Method to borrow:**
  - Always report a SimpleRCA-style trivial baseline next to any RCA or retrieval result. For us: a "most alerts wins" localizer and a "nearest past incident by fault signature" retriever.
  - The Type I/II/III split as a difficulty stratifier. Report results per type, so a gain from incident memory can be tied to Type III cases, where the loudest service is not the cause.
  - The SLI-impact filter (Z-test on success rate, latency thresholds) as a validation step for our own injected cases.
  - Per-fault-type breakdown instead of one overall average.
- **Use as data for framing (a), "telemetry query + past incidents of the same fault":**
  - Feasible in principle. Each case is an independent 8-minute window with metrics, logs, traces and network telemetry, and is labeled with fault type and target service (and finer levels). So "same fault" can be defined as same fault type, or same fault type plus same service.
  - 1,430 cases over 25 types is about 57 per type on average, but the mix is skewed and the per-type counts are only in Fig. 6. Need the real counts before planning a leave-one-out design.
  - There is no incident text. No tickets, no resolution notes. Past incidents would have to be built from the labels and telemetry (synthetic tickets again), which keeps reviewer concern R1.3 partly open.
  - All cases are single-fault on one system with identical setup. Retrieval of "same fault type on same service" may be near trivial here. A fair design needs splits that hold out the service or the parameter range.
  - Data format is ClickHouse with a unified schema. Size is large (154.7 M log lines, 11.2 M traces). Download size and license unknown.
- **Compare with our results:** Our Online Boutique and OTel Demo datasets are of the kind this paper calls too easy (Online Boutique: max depth 2, 7-10 services touched). We should run the SimpleRCA rule and the Type I/II/III split on our own data and report the result before a reviewer does.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): shows that benchmark validity is a publishable FSE-level contribution, and leaves a clear hole (no memory or retrieval method, no Type analysis on the new data) that framing (a) or (b) can fill.
  - R1.3 and R2.8 (real or realistic telemetry): gives a harder public telemetry benchmark with fault ground truth. It is still synthetic fault injection, so it supports "more realistic", not "real". The authors say so themselves (p. 2).
  - R2.4 (synthetic vs real comparison): no direct help. The paper compares synthetic with synthetic. It does give vocabulary and a measured reason (Type I dominance) for why synthetic results can overstate performance.
  - R3.13 (replicability and thoroughness): mixed. Its unified containerized evaluation is a good model. Its own missing details (thresholds, splits, tuning) are an example of what to avoid.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- Direct link to the logs, metrics and traces part: this is a benchmark of all three modalities plus L4/L7 network telemetry collected with OpenTelemetry and Hubble (Cilium, eBPF-based) (p. 9-10, refs [11-13]).
- The "observability blind spots" (p. 17) are places where kernel-level tracing could add signal that application telemetry lacks: DNS faults, time skew, network corruption and loss, CPU and memory stress absorbed by the scheduler or OOM killer. The paper does not use kernel traces. Testing whether eBPF or LTTng signals close these blind spots is an open idea.
- The CPU/memory stress finding (p. 13) is a performance-analysis fact: stress injected as a separate process often has no effect on the target, or gets killed. Relevant when designing performance fault injection.
- No LLM or agent method is evaluated. The benchmark is a candidate testbed for LLM-agent RCA, with the 8-minute, high-volume windows (run time grows with trace volume, Fig. 11) as a cost concern for agents.

## To verify

- Venue, year, volume, issue, article number, pages, DOI. The file has only ACM template placeholders (p. 1). Search metadata says Proc. ACM Softw. Eng. (FSE 2026), DOI 10.1145/3797100, arXiv 2510.04711. Not confirmed from the paper.
- Author name spelling "Junjielong Xu" (printed as "JUNJIELONGXU", p. 1).
- Dataset and code URL, DOI and license. Not in this version (p. 18). Check the published version and the repository.
- Table 2 rows RE2-OB, RE2-TT, RE2-SS: rebuilt from interleaved text. Row assignment matches the stated averages (0.24, 0.58) but check against the PDF. Also check which Avg@3/Avg@5/MRR/time values belong to which row.
- Table 3: confirm Eadro-SN "R. of Type I&II" is 0.96 as printed (columns sum to 0.94).
- Table 5: bold marks lost. Avg3 and Avg5 columns for MicroDig and SimpleRCA were run together in the text (read as 0.49/0.56 and 0.46/0.58); check.
- Table 1: RE2-OB trace count "2.1M"; Nezha-TT QPS 0.13 vs 0.14 in the text (p. 13).
- Number of fault categories: 6 (p. 1, Table 4) or 7 (p. 9, p. 11).
- Which 6 fault types were dropped, and the number of cases per fault type (Fig. 6 not recoverable).
- All figure contents (Figs. 1-11). Only captions were read. Fig. 10 failure-mode shares and Fig. 11 scalability curves have no numbers in the text.
- Meaning of "partition the dataset by fault type" for the 80/20 split (p. 12).
- Exact wording of all quotes (spaces were dropped in extraction).
- Whether the published version adds a Type I/II/III analysis of the new benchmark or an appendix. This file has neither.
