# RCAEval: benchmark for root cause analysis of microservices (WWW Companion short paper)

## Citation

- **APA:** Pham, L., Zhang, H., Ha, H., Salim, F., & Zhang, X. (2025). RCAEval: A benchmark for root cause analysis of microservice systems with telemetry data. In *Companion Proceedings of the ACM Web Conference 2025 (WWW Companion '25)*. ACM. https://doi.org/10.1145/3701716.3715290
- **In-text:** (Pham et al., 2025)
- **PDF:** `referenced-research-papers/Pham_2025_RCAEval.pdf`
- **Version:** Published, WWW Companion '25 short version (4 pages). The file carries the ACM header "WWW Companion '25, April 28-May 2, 2025, Sydney, NSW, Australia", the ACM reference format, ISBN 979-8-4007-1331-6/25/04 and the DOI (p. 1). It is not the arXiv preprint. The arXiv id 2412.17015 from the search metadata does not appear anywhere in the file. Page numbers here are 1-4 of the file, not the proceedings page range.
- **Cite key:** pham2025rcaeval

```bibtex
@inproceedings{pham2025rcaeval,
  author    = {Pham, Luan and Zhang, Hongyu and Ha, Huong and Salim, Flora and Zhang, Xiuzhen},
  title     = {RCAEval: A Benchmark for Root Cause Analysis of Microservice Systems with Telemetry Data},
  booktitle = {Companion Proceedings of the ACM Web Conference 2025 (WWW Companion '25)},
  year      = {2025},
  publisher = {ACM},
  address   = {New York, NY, USA},
  pages     = {},
  doi       = {10.1145/3701716.3715290}
}
```

Note: the ACM reference format says only "4 pages" (p. 1). The proceedings page range is not in the file, so `pages` is left empty.

## Why it matters for our paper (2-4 lines)

RCAEval is a public telemetry benchmark with fault ground truth on three systems, including Online Boutique, which we also use. It is a candidate test bed for framing (a): "does retrieved incident memory help downstream RCA". It also gives us a citation for the fact that even the standard public RCA benchmarks are fault injection, not production incidents (R1.3, R2.8). It would be used in related work, in the dataset section, and possibly as an extra evaluation set.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Benchmark / dataset + tool (short resource paper) |
| Data source | Fault injection on three open-source demo systems deployed on Kubernetes (p. 3) |
| Scope (country, system, domain) | Online Boutique (12 services), Sock Shop (15 services), Train Ticket (64 services) (p. 2) |
| Period | Not stated |
| Sample size (N, unit) | 735 failure cases: RE1 375, RE2 270, RE3 90 (p. 2, Table 2) |
| Main method | Inject one fault into one running service, record metrics / logs / traces before and after; ship 15 baseline RCA methods in an open-source library (p. 3) |
| Evaluation (metric, baseline) | AC@k and Avg@k, at service level (coarse) and indicator level (fine); 11 baselines run on Train Ticket RE2 only (p. 4) |
| Main finding (one line, with number) | On Train Ticket RE2 the best methods reach average AC@1 of only 0.69 (multi-source BARO), 0.67 (metric BARO), 0.66 (TraceRCA); most others are below 0.5 (p. 4, Table 6) |

## Section-by-section notes

### Abstract (p. 1)

- Claim: there is "still no standard benchmark" for RCA with large datasets and a full evaluation environment.
- Contribution 1: three datasets, 735 failure cases, three microservice systems, "various fault types observed in real-world failures".
- Contribution 2: an evaluation framework with fifteen reproducible baselines, for coarse-grained and fine-grained RCA.
- Note the wording: the fault types are said to be observed in real failures. The cases themselves are injected. The abstract does not say "injected".

### 1. Introduction (p. 1)

- RCA is defined as using metrics, logs and traces during a failure to find the "root cause service and root cause indicators (e.g., specific metrics or logs pointing to the root cause)".
- Problems with earlier evaluation: studies use only 1-2 systems with 2-3 fault types; Eadro uses an unrealistic load of 2-3 requests per second; PyRCA is metric-only and uses synthetic data; the AIOps 2020 dataset has metrics and traces but no logs; their own earlier work [6] covers only metric-based methods.
- RCAEval: 735 cases, three systems, 11 fault types, all three modalities.
- The framework is an upgrade of the one used in their ASE'24 study [6]. New here: trace-based and multi-source RCA support.
- Code and data link: https://github.com/phamquiluan/RCAEval.
- The paper text itself is under CC BY 4.0 (p. 1 footer). This is the paper's license. No license is stated for the dataset or the code.

### 2. Background and Related Work (p. 2)

- Terms: a failure is a service not doing its job; a fault is the underlying cause (example: memory leak).
- Earlier work injects 2-3 faults into 1-2 systems, or uses private data (AWS, Oracle).
- Their own earlier result [6]: performance on synthetic datasets "often fails to reflect RCA performance on real systems". Here "synthetic" means generated time series (PyRCA style), and "real systems" means real software with injected faults. This is a different meaning of "real" from the one our reviewers used (production incidents).
- Related work is very short. No LLM-based RCA, no incident-retrieval work, no mention of other benchmarks such as Nezha's data beyond one sentence.

### 3. Datasets (p. 2)

Each case has an annotated root cause service and a root cause indicator (a metric or a log).

- **RE1** (from the earlier ASE'24 paper [6]): 375 cases, 125 per system. Five fault types (CPU, MEM, DISK, DELAY, LOSS) x five services x five repetitions per fault-service pair. Metrics only, no logs or traces. 49 to 212 metrics per case, depending on system size.
- **RE2** (new): 270 cases, 90 per system. Six fault types (RE1's five plus SOCKET) x five services x three repetitions per fault-service pair. Metrics, logs, traces. Logs: 8.6 to 26.9 million lines per system. Traces: 39.6 to 76.7 million per system.
- **RE3** (new): 90 cases, 30 per system. Five code-level fault types F1-F5. Metrics, logs, traces. Intended use: find code-level faults from stack traces in logs or response codes in traces.
- The arithmetic checks out for RE1 (3 x 5 x 5 x 5 = 375) and RE2 (3 x 6 x 5 x 3 = 270). For RE3 the paper gives no number of services and no number of repetitions. 30 cases per system with 5 fault types means 6 cases per fault type per system, but how these split into services and repeats is not said.

#### 3.1 Microservice Systems (p. 2)

- Online Boutique: 12 services, gRPC.
- Sock Shop: 15 services, HTTP.
- Train Ticket: 64 services, sync and async calls, more complex call chains. Called "the largest benchmark microservice system" to their knowledge.
- The authors admit that "no single system can fully capture the diversity of real-world environments" and argue that mixed languages (Java, Go, Python, C#) and protocols make up for it. This is the only limitation statement in the paper.

#### 3.2 Fault Types (p. 3)

11 fault types: 4 resource, 2 network, 5 code-level.

- **Resource faults**: injected into the running container with `stress-ng`. CPU hog (CPU), memory leak (MEM), disk stress (DISK), socket stress (SOCK). Root cause indicator = the resource usage metric of that container (example: container CPU usage for a CPU hog).
- **Network faults**: injected with traffic control (`tc`) on the container. Delay (DELAY) and random packet drop. Root cause indicator = the latency metric for DELAY; failed-request metric and/or error response codes in traces for LOSS.
- **Code-level faults**: the authors "modify the source code of random services" to add five bug types taken from an OpenStack failure study [5]: incorrect parameter values (F1), missing parameters (F2), missing function call (F3), incorrect return values (F4), missing exception handlers (F5). Root cause is found from stack traces in the service's logs, "which indicate the faulty line of code". If there is no stack trace, the indicator comes from error logs or response codes.
- Claim: first datasets to cover code-level faults for microservice RCA.
- What "code level" means here: the ground truth is still a service plus an indicator (a log line or response code). The paper does not say that the label contains a file name, function name or line number. The stack trace may point to a line, but that is evidence in the logs, not a stated label field.

#### 3.3 Telemetry Data Collection Process (p. 3)

- Systems run on Kubernetes clusters. Load: random, 10-200 requests per second across all services.
- Metrics: Prometheus, cAdvisor, Istio (application-level and resource-level). Logs: Vector and Loki, stored in Elasticsearch. Traces: Jaeger, sent to Elasticsearch.
- Procedure: run normally to collect normal data, then "inject a fault into a randomly selected running service" and collect abnormal data. So each case has one fault in one service.
- Quality control: one DevOps engineer with five years of experience helped with deployment, collection and verification. No detail on what "verification" checked.
- Not stated: cluster size, node types, how long the normal and abnormal windows are, fault duration, fault intensity (stress-ng and tc parameters), time between cases, whether the system was reset between cases.

#### 3.4 Data Format (p. 3)

- CSV files. Metrics: one row per timestamp, one column per metric (example columns `cart_cpu`, `cart_mem`). Logs: one CSV per case with timestamp, service, message. Traces: one CSV per case with timestamp, trace_id, span_id, service, operation, duration, response code if present.
- "A complete dataset with full structure can be downloaded from our GitHub repository."

### 4. Evaluation Framework (p. 3-4)

- Open-source library, installable from PyPI. Docs on GitHub.

#### 4.1 Evaluation Baselines (p. 3-4)

- 15 baselines in total.
  - Metric-based (9): RUN, CausalRCA, CIRCA, RCD, MicroCause, EasyRCA, MSCRED, BARO, epsilon-Diagnosis.
  - Trace-based (2): TraceRCA, MicroRank.
  - Multi-source (4): PDiagnose, multi-source BARO, multi-source RCD, multi-source CIRCA.
- Most use the original code with default hyperparameters from the original papers. The authors say they checked correctness by reproducing published results. No numbers shown for that check.
- The three "multi-source" versions of BARO, RCD and CIRCA are the authors' own changes: logs and traces are turned into time series and fed to the metric method. PDiagnose was re-implemented from the paper because its code is not public.
- No log-based baseline. No LLM or agent baseline. No retrieval-based baseline.

#### 4.2 Evaluation Metrics (p. 4)

- AC@k: over all cases, the share of true root causes that appear in the top k results, divided by min(k, number of true root causes). With one root cause per case this is just "is the true service in the top k". Range 0 to 1. The formula is garbled in the extracted text; this reading is my reconstruction.
- Avg@k: the mean of AC@1 ... AC@k. It rewards putting the answer high in the list.
- Coarse-grained = root cause service. Fine-grained = root cause indicator.

### 5. Preliminary Experiments (p. 4)

- Only one slice is evaluated: Train Ticket in RE2, six fault types, coarse-grained (service level).
- 11 of the 15 baselines are run "due to space constraints".
- Text summary: "there is still ample room for further improvement"; methods "mostly obtain moderate results"; BARO is strong on resource faults (DISK) but weak on network faults (DELAY, LOSS).
- Code-level results (RE3) are not in the paper. Only "a demonstration" on GitHub is mentioned.
- No fine-grained results, no RE1 results, no Online Boutique or Sock Shop results, no run time, no variance.

### 6. Conclusion (p. 4)

- Restates: three datasets, 735 cases, 11 fault types, reproducible baselines. Claims to be "the first comprehensive benchmark for RCA of microservices".
- No threats to validity section, no limitations section, no future work section, no appendix.

### Acknowledgments (p. 4)

- Australian Research Council DP220103044, RMIT Race Hub compute, AWS credits. The AWS credit suggests the clusters ran on AWS, but the paper does not say so.

## Tables and figures explained

**Table 1, comparison of studies (p. 1).** PyRCA: synthetic faults, metrics only. AIOps 2020: resource and network faults, metrics and traces. Pham et al. [6]: resource and network, metrics only. RCAEval: resource, network and code-level, with metrics, logs and traces. Meaning: the selling point is three modalities plus code-level faults. Only three other resources are compared, which is a small list.

**Table 2, dataset statistics (p. 2).**

| Dataset | Systems | Fault types | Cases | Metrics per case | Logs (millions) | Traces (millions) |
| --- | --- | --- | --- | --- | --- | --- |
| RE1 | 3 | 3 resource, 2 network | 375 | 49-212 | N/A | N/A |
| RE2 | 3 | 4 resource, 2 network | 270 | 77-376 | 8.6-26.9 | 39.6-76.7 |
| RE3 | 3 | 5 code-level | 90 | 68-322 | 1.7-2.7 | 4.5-4.7 |

Meaning: RE3 is small. 90 cases over 3 systems and 5 fault types is 6 cases per fault type per system. Any per-fault accuracy on RE3 moves by about 17 points for one case. RE2 logs and traces are large, so any LLM pipeline needs heavy filtering first. The log and trace ranges appear to be per system (the text says "each system generates"), not per case.

**Tables 3, 4, 5, data format (p. 3).** The three small tables are merged into one block in the extracted text. Recoverable columns: metrics (`time`, `cart_cpu`, `cart_mem`, ...), logs (`time`, `service`, `message`), traces (`time`, `id`, `service`, `operation`, `duration`). Row values are not reliable in the extraction.

**Figure 1 (overview) and Figure 2 (data collection setup).** Captions only (p. 2, p. 3). Content not recoverable from the text.

**Table 6, RCA performance on Train Ticket, RE2 (p. 4).** Values are AC@1 / AC@3 / Avg@5 at service level. The AVERAGE column is the mean over the six fault types.

| Data | Method | CPU | MEM | DISK | SOCKET | DELAY | LOSS | AVERAGE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Metric | BARO | 0.47 / 0.8 / 0.72 | 0.93 / 1 / 0.99 | 1 / 1 / 1 | 0.6 / 0.87 / 0.83 | 0.47 / 0.67 / 0.63 | 0.53 / 0.6 / 0.64 | 0.67 / 0.82 / 0.8 |
| Metric | CausalRCA | 0.4 / 0.63 / 0.59 | 0.1 / 0.27 / 0.24 | 0.43 / 0.83 / 0.75 | 0.23 / 0.5 / 0.45 | 0.13 / 0.23 / 0.21 | 0.03 / 0.37 / 0.33 | 0.22 / 0.47 / 0.43 |
| Metric | CIRCA | 0.27 / 0.27 / 0.28 | 0.47 / 0.73 / 0.68 | 0.53 / 0.67 / 0.64 | 0.27 / 0.53 / 0.52 | 0.2 / 0.27 / 0.28 | 0.2 / 0.33 / 0.35 | 0.32 / 0.47 / 0.46 |
| Metric | MicroCause | 0.19 / 0.44 / 0.4 | 0 / 0.09 / 0.07 | 0.4 / 0.4 / 0.4 | 0 / 0.17 / 0.15 | 0 / 0.22 / 0.13 | 0 / 0 / 0.07 | 0.1 / 0.22 / 0.2 |
| Metric | RCD | 0.13 / 0.13 / 0.16 | 0.07 / 0.07 / 0.07 | 0 / 0.07 / 0.05 | 0.13 / 0.33 / 0.29 | 0.13 / 0.13 / 0.15 | 0.07 / 0.07 / 0.07 | 0.09 / 0.13 / 0.13 |
| Trace | MicroRank | 0.21 / 0.43 / 0.34 | 0.25 / 0.38 / 0.33 | 0 / 0.36 / 0.27 | 0.3 / 0.4 / 0.36 | 0.08 / 0.31 / 0.23 | 0.14 / 0.36 / 0.3 | 0.16 / 0.37 / 0.31 |
| Trace | TraceRCA | 0.64 / 0.79 / 0.74 | 0.63 / 0.88 / 0.83 | 0.64 / 0.71 / 0.74 | 0.6 / 0.8 / 0.76 | 0.85 / 0.85 / 0.88 | 0.57 / 0.71 / 0.67 | 0.66 / 0.79 / 0.77 |
| Multi-source | BARO | 0.47 / 0.8 / 0.75 | 0.93 / 1 / 0.99 | 1 / 1 / 1 | 0.6 / 0.8 / 0.79 | 0.47 / 0.67 / 0.61 | 0.67 / 0.67 / 0.71 | 0.69 / 0.82 / 0.81 |
| Multi-source | CIRCA | 0 / 0.07 / 0.09 | 0.07 / 0.13 / 0.21 | 0 / 0.07 / 0.09 | 0.07 / 0.13 / 0.16 | 0.07 / 0.07 / 0.07 | 0.13 / 0.2 / 0.17 | 0.06 / 0.11 / 0.13 |
| Multi-source | PDiagnose | 0.6 / 0.87 / 0.81 | 0.4 / 0.47 / 0.48 | 0.33 / 0.73 / 0.69 | 0.33 / 0.67 / 0.6 | 0.87 / 0.87 / 0.87 | 0.33 / 0.6 / 0.57 | 0.48 / 0.7 / 0.67 |
| Multi-source | RCD | 0.17 / 0.84 / 0.72 | 0 / 0.44 / 0.39 | 0.07 / 0.76 / 0.62 | 0.21 / 0.77 / 0.66 | 0.05 / 0.28 / 0.25 | 0.07 / 0.75 / 0.6 | 0.1 / 0.64 / 0.54 |

All values are on p. 4. The table was extracted as text with loose spacing; the row and column assignment above is my reading and should be checked against the PDF.

What the numbers mean:

- **The best method is right on the first guess about two times in three.** Multi-source BARO 0.69, metric BARO 0.67, TraceRCA 0.66 average AC@1. With 64 services, random guessing is about 0.016, so these methods do carry real signal. But one case in three still needs a second look.
- **Adding logs and traces to BARO gains almost nothing**: 0.67 to 0.69 AC@1, 0.80 to 0.81 Avg@5. The only fault type that moves is LOSS (0.53 to 0.67). Resource faults are already visible in metrics.
- **Adding logs and traces to CIRCA makes it much worse**: 0.32 to 0.06 AC@1. More data sources hurt this method. This is a useful precedent for our "when does extra context hurt" framing: more input is not always better.
- **RCD changes shape**: AC@1 stays near 0.1, but AC@3 jumps from 0.13 to 0.64. The true service lands in the top 3 but rarely first.
- **Network faults are the hard class for metric methods**: BARO drops from 1.0 (DISK) to 0.47 (DELAY) AC@1. Trace methods and PDiagnose are best there (0.85, 0.87).
- **Each number rests on very few cases.** Train Ticket RE2 has 90 cases and six fault types, so 15 cases per fault type (5 services x 3 repetitions, p. 2). Values like 0.47, 0.93, 0.6 are 7/15, 14/15, 9/15. One case is 6.7 points. No confidence intervals are given. Many differences in the table are within one or two cases.
- **Some rows seem to use a different number of cases** (my inference, not stated in the paper). TraceRCA and MicroRank show values such as 0.64, 0.21, 0.63, 0.85, 0.08 that are not multiples of 1/15 (they fit 14, 8 or 13 cases). MicroCause shows 0.19 and 0.44 (fits 16) and 0.09 (fits 11). So some methods may have failed or been skipped on some cases, or results are averaged over runs. The paper does not explain it. If true, rows are not compared on the same population.

## Key findings to cite (with page numbers)

- RCAEval has 735 failure cases from three microservice systems and 11 fault types (4 resource, 2 network, 5 code-level) (p. 1, p. 3).
- RE1: 375 cases, metrics only; RE2: 270 cases, metrics + logs + traces; RE3: 90 cases with code-level faults, metrics + logs + traces (p. 2, Table 2).
- All faults are injected: `stress-ng` for resource faults, `tc` for network faults, source code edits for code-level faults; one fault in one randomly selected service per case (p. 3).
- Systems: Online Boutique (12 services), Sock Shop (15), Train Ticket (64); load 10-200 requests per second (p. 2, p. 3).
- Repetitions: five per fault-service pair in RE1, three in RE2 (p. 2).
- 15 baselines in the framework; 11 evaluated in the paper, on Train Ticket RE2 only (p. 3, p. 4).
- Best average AC@1 on Train Ticket RE2: multi-source BARO 0.69, metric BARO 0.67, TraceRCA 0.66 (p. 4, Table 6).
- Multi-source CIRCA is worse than metric-only CIRCA: average AC@1 0.06 vs 0.32 (p. 4, Table 6).
- The authors' own earlier result: performance on synthetic datasets often does not reflect performance on real systems (p. 2).

## Quotable sentences

> "there is still no standard benchmark that includes large-scale datasets and supports comprehensive evaluation environments." (p. 1)

> "existing studies [8, 10, 13] typically evaluate their methods on only 1-2 systems with 2-3 fault types." (p. 1)

> "Our prior work [6] demonstrates that performance on synthetic datasets often fails to reflect RCA performance on real systems." (p. 2)

> "While no single system can fully capture the diversity of real-world environments, the developers of these systems have intentionally included diverse features" (p. 2)

> "we inject a fault into a randomly selected running service and collect the abnormal telemetry data." (p. 3)

> "To the best of our knowledge, our datasets are the first to cover code-level faults for RCA in microservice systems." (p. 3)

> "Our preliminary results show that there is still ample room for further improvement. Existing methods mostly obtain moderate results." (p. 4)

Note: the extracted text has many missing spaces. Spacing in these quotes was restored by hand. Check the exact wording against the PDF before using a quote in the paper.

## Methodology weaknesses and things glossed over

- **All cases are injected, on demo applications.** No production incident. The abstract's phrase "fault types observed in real-world failures" refers to the fault categories, not the cases. For us: using RCAEval does not answer R1.3 / R2.8 by itself. It only moves us to a community-accepted synthetic benchmark.
- **One fault, one service, per case.** No multi-root-cause cases, no cascades started by two faults, no config or deployment faults, no dependency (database, queue) faults. Real incidents are messier.
- **Only five services per system receive faults in RE1 and RE2.** Train Ticket has 64 services. The paper does not say which five or how they were picked. The text also says "randomly selected", which does not fit well with a fixed 5 x fault grid.
- **RE3 design is not described.** 30 cases per system and 5 fault types, but no count of services, no count of repetitions, no list of the actual code edits.
- **Fault parameters are missing.** No stress-ng load levels, no tc delay or loss rate, no fault duration, no window lengths. Difficulty of the benchmark depends on these.
- **Experiments cover a small slice.** One system (Train Ticket), one dataset (RE2), coarse-grained only. No RE3 results, no fine-grained results, even though both are named as main contributions.
- **Tiny per-cell samples and no uncertainty.** 15 cases per fault type; no confidence intervals, no repeated runs reported, no seeds.
- **Rows may not share the same cases.** Fractions in Table 6 suggest different denominators for trace methods and MicroCause (see above). Not explained.
- **Internal inconsistencies:**
  - Table 6 caption says "eight baselines"; the table has 11 rows; the text says 11 (p. 4).
  - The text says "5 metric-based RCA methods" but names only four (BARO, CausalRCA, CIRCA, MicroCause); RCD is in the table (p. 4).
  - RE2 metric count: text says 77 to 327, Table 2 says 77-376 (p. 2).
  - The packet-drop fault is called DROP in one sentence and LOSS everywhere else (p. 3).
  - The text says "CIRCA and RCD obtain the best average Avg@5 score of 0.46 and 0.54" (p. 4), but BARO (0.80, 0.81), TraceRCA (0.77) and PDiagnose (0.67) are higher in the same table. The sentence is wrong or badly worded.
  - References [6] and [15] look like the same ASE'24 paper listed twice (p. 4).
- **"Multi-source" baselines are the authors' own adaptations** of metric methods. A bad result (CIRCA 0.06) may come from the adaptation, not from the original method.
- **Ground-truth quality rests on one engineer.** No inter-rater check, no description of how indicators were labeled.
- **Fine-grained labels for code-level faults are loose.** The indicator may be a stack trace, an error log or a response code, depending on what is available. No stated file or line label.
- **No dataset license, no hosting details, no dataset size on disk** in the paper. Only a GitHub link.
- **No limitations or threats section at all.** It is a 4-page resource paper, so depth is limited, but readers must go to the repository for almost every design detail.

## Open questions the paper leaves

- Do the repeated cases (5x in RE1, 3x in RE2) differ in any meaningful way (load, time, fault strength), or are they near copies? This decides whether they can act as honest "past incidents". We could measure this directly from the data.
- Does past-incident memory help RCA on this benchmark, and when does it hurt? Not studied here. This is our framing (a).
- How do methods do on RE3 code-level faults? No numbers in this paper.
- How do LLM agents compare with these 11 baselines on the same cases? Not covered here.
- Is a method that wins on injected stress-ng / tc faults also good on real incidents? The paper gives no evidence either way.
- Why does adding logs and traces hurt CIRCA so much? Method issue or adaptation issue?

## How we can use it

- **Related-work sentence (draft):** "Public RCA benchmarks with telemetry and fault ground truth, such as RCAEval (Pham et al., 2025), are built by injecting resource, network and code-level faults into open-source demo systems (Online Boutique, Sock Shop, Train Ticket); they contain no production incidents and no incident reports."
- **Method to borrow:**
  - AC@k and Avg@k at service level, so our downstream RCA numbers are comparable with the baselines here.
  - The fault-service-repetition grid gives a natural leave-one-out memory design: for a query case, the other repetitions of the same fault on the same service are the "matching past incidents" (4 in RE1, 2 in RE2). Cases with the same fault type on a different service, or a different fault on the same service, are ready-made hard negatives.
- **Compare with our results:** Our Online Boutique fault-injection data can be put side by side with RCAEval's Online Boutique cases. The Table 6 baselines (BARO 0.67-0.69 AC@1, TraceRCA 0.66) are reference points only for Train Ticket RE2; numbers for Online Boutique must come from the repository or the longer version.
- **Weakness or reviewer comment of ours it helps fix:**
  - R1.3, R2.8 (real vs synthetic telemetry): partial help only. It lets us say that we evaluate on a public, third-party benchmark with ground truth that we did not build. It does not give real telemetry. We should state this openly.
  - R3.13 (replicability): public data plus a PyPI library with baselines.
  - R3.1, R3.12 (multiple runs): this paper reports no variance; we should not copy that.
- **Limits for a retrieval study, to keep in mind:**
  - There are no textual incident reports, tickets or resolutions. Any "past incident" text would have to be generated by us from the labels and telemetry. That brings back the synthetic-ticket criticism.
  - If repetitions are near copies, retrieval is trivially easy and the "memory helps" result would be inflated. A time-ordered or cross-service split is needed.
  - RE3 is too small (90 cases) for strong claims on its own.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The resource faults (CPU hog, memory leak, disk stress, socket stress via `stress-ng`) and network faults (delay, loss via `tc`) are classic performance faults. The data gives metrics, logs and traces for them with a known cause. This is usable as labeled input for an LLM agent that analyzes metrics, logs and traces.
- The telemetry is application and container level only (Prometheus, cAdvisor, Istio, Loki, Jaeger) (p. 3). There are no kernel traces, no perf or eBPF data, no LTTng. Kernel-level work would need a re-run of the fault injection with our own tracers; the stress-ng and tc method is easy to reproduce for that.
- No LLM or agent is used in this paper.

## To verify

- Proceedings page range for the BibTeX entry (not in the file).
- Whether arXiv 2412.17015 is the same 4-page text or a longer version with more results (the id is not in this file).
- Luan Pham's affiliation: the extracted layout shows "University of New South Wales, Sydney" under the first author column after RMIT. Check on the PDF whether this is a second affiliation of Luan Pham.
- Exact wording and spacing of every quote (the extraction dropped many spaces).
- Table 6 cell values and their row/column assignment, and whether the caption really says "eight baselines".
- AC@k formula (garbled in the extraction; my reading is given in section 4.2).
- Figures 1 and 2: content not recoverable from text.
- Tables 3-5: sample rows not recoverable.
- RE2 metric count: 327 (text) or 376 (Table 2).
- My inference that some Table 6 rows use fewer than 15 cases per fault type.

To check in the repository (the paper does not say):

- Dataset license and code license.
- Where the data files are hosted (the paper gives only the GitHub link), download size, and whether raw logs and traces or only processed files are shipped.
- RE3 design: which services, how many repetitions, the actual code diffs, and whether the label includes file / function / line.
- Which five services per system are injected in RE1 and RE2.
- Label file format: fault injection timestamp, root cause service, root cause indicator.
- Fault parameters and durations; length of the normal and abnormal windows.
- Whether repetitions of the same fault-service pair were run back to back under the same load (near duplicates) or under different conditions; whether case timestamps allow a time-ordered split.
- Results for Online Boutique, Sock Shop, RE1, RE3 and fine-grained evaluation.
- Whether any newer LLM-based baselines were added after publication.
