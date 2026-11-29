# Causal-inference RCA for microservices: How Far Are We? (Pham, Ha, Zhang, ASE 2024)

## Citation

- **APA:** Pham, L., Ha, H., & Zhang, H. (2024). Root cause analysis for microservices based on causal inference: How far are we? In *39th IEEE/ACM International Conference on Automated Software Engineering (ASE '24)*, October 27-November 1, 2024, Sacramento, CA, USA. ACM. 13 pages. https://doi.org/10.1145/3691620.3695065
- **In-text:** (Pham et al., 2024)
- **PDF:** `referenced-research-papers/Pham_2024_CausalRCAHowFar.pdf`
- **Version:** The file carries the ACM ASE '24 header, ACM reference format, ISBN 979-8-4007-1248-7/24/10 and DOI on p. 1, with "© 2024 Copyright held by the owner/author(s)". The task says it is the arXiv copy (2408.13729); the arXiv id is not printed anywhere in the text, so it is not confirmed from the file. Page numbers here are 1-13 of this file, not proceedings page numbers.
- **Cite key:** pham2024causalrca

```bibtex
@inproceedings{pham2024causalrca,
  author    = {Pham, Luan and Ha, Huong and Zhang, Hongyu},
  title     = {Root Cause Analysis for Microservices based on Causal Inference: How Far Are We?},
  booktitle = {39th IEEE/ACM International Conference on Automated Software Engineering (ASE '24)},
  year      = {2024},
  publisher = {ACM},
  address   = {New York, NY, USA},
  pages     = {},
  doi       = {10.1145/3691620.3695065}
}
```

Notes on the citation block:
- Title on p. 1 says "Microservices". The search hint and the paper's own artifact references [9]-[11] (p. 12) say "Microservice System". I used the p. 1 title. See "To verify".
- Proceedings page range is not in the file. Left empty.

## Why it matters for our paper (2-4 lines)

It is a peer-reviewed re-evaluation paper at ASE with no new method. Its contribution is a fair, repeated comparison of existing RCA methods plus findings and recommendations. This is a direct model for our framing (b) (measurement / benchmark-validity study) and partly for framing (a). It also gives citable evidence that results on synthetic data do not carry over to deployed benchmark systems, and it introduces a random "Dummy" baseline that exposed many published methods as no better than chance. Useful in intro, related work, method (protocol), and threats.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical re-evaluation study (no new method) |
| Data source | 6 synthetic datasets from 3 generators (CIRCA, RCD, CausIL) + 4 datasets from 3 benchmark systems (Sock Shop x2, Online Boutique, Train Ticket) (p. 2, p. 4) |
| Scope (country, system, domain) | Metric-based RCA for microservices; benchmark apps on a four-node Kubernetes cluster on AWS (p. 4). No production data. |
| Period | Not stated. Tool URLs retrieved Oct 10, 2023; artifacts dated August 2024 (p. 12) |
| Sample size (N, unit) | Synthetic: 200 cases each for CIRCA10/50 and RCD10/50, 10 cases each for CausIL10/50 (Table 1, p. 4). Real: 50 + 125 + 125 + 125 = 425 failure cases (Table 2, p. 4) |
| Main method | Run 9 causal discovery methods and 21 RCA methods with authors' code and default hyperparameters; repeat 10 times (5 for RQ4); report averages |
| Evaluation (metric, baseline) | Graphs: F1, F1-S (skeleton), SHD. RCA: AC@k, Avg@k (Avg@5 reported), at service level. Baseline: Dummy (random node). Running time in seconds per case |
| Main finding (one line, with number) | No method wins everywhere; causal-graph F1 is at most 0.54 (p. 5); most graph-based RCA methods score close to random; on Train Ticket (212 metrics) only BARO, NSigma and CIRCA with exact failure time stay high (Table 5, p. 7) |

## Section-by-section notes

### Abstract (p. 1)
- Evaluates "nine causal discovery methods and twenty-one root cause analysis methods" (p. 1).
- Goal: effectiveness, efficiency, and other factors that change performance.
- Claims: "no method stands out in all situations"; each method is weak in effectiveness, efficiency, or is sensitive to some parameter (p. 1).
- Synthetic results "may not accurately reflect their performance in real systems" (p. 1).

### 1. Introduction (p. 1-2)
- Motivation is standard: failures spread across services and metrics, manual RCA takes hours, downtime is costly (one hour of Amazon.com downtime could cost up to 100 million USD, p. 1, cited from [19, 22]).
- Describes the common two-step design: build a causal graph from metrics, then score nodes (random walk, PageRank, DFS, hypothesis test) (p. 1-2, Fig. 1).
- Gap: earlier evaluations cover few aspects and few datasets. Wu et al. [61] evaluated six methods but did not evaluate the graph construction step, did not include RCD, CIRCA, CausalRCA, RUN, and did not look at hyperparameter tuning or input data length (p. 2). [13] and [58] only evaluate Granger methods on log-derived series (p. 2).
- Four major findings are listed up front as bullets (p. 2): (1) causal discovery struggles with large graphs and edge direction; tuning helps small graphs only; (2) some RCA methods are better but pay in efficiency or sensitivity; (3) synthetic data may not reflect real systems; (4) running time grows a lot with system size; (5) longer input data helps some methods.
- Three contributions (p. 2): the comprehensive evaluation; the insights (most methods do not perform well in all scenarios, especially large systems); future research directions.
- Structure note: the introduction states the findings before the method. The contribution list has no new technique at all. The evaluation itself, the insights, and the directions are what count.

### 2. Causal inference-based RCA for microservice systems (p. 2-4)
- 2.1 Problem statement (p. 2). Failure = service cannot do its function; fault = root cause (high CPU, heavy workload, network congestion). Metrics are multivariate time series. Input D = metrics from before the failure (t0) to when RCA is called (t_rca > t_F). Output: the root cause.
- 2.2 Causal discovery methods (p. 3): PC and its time-lagged variant PCMCI; FCI (handles hidden confounders); Granger and neural Granger (NGCD); LiNGAM (linear, acyclic, no hidden confounders); GES and fGES (greedy, BIC score); NTLR (NOTEARS low-rank, gradient-based). NTLR has not been used for RCA before; they add it to test a newer method (p. 3). Details are in supplementary Sec. A (not in this file).
- 2.3 Scoring methods (p. 3): random walk (most visited node), PageRank, DFS over abnormal sub-graphs, hypothesis testing (failure treated as an intervention that shifts the pre-failure distribution).
- 2.4 RCA methods (p. 3-4): PC-based family (CloudRanger, Microscope, CauseInfer, AutoMap, MicroCause, MS-Rank); FCI-based (AirAlert); Granger-based; LiNGAM-based (MicroDiag); MicroCause (PCMCI + random walk); CIRCA (graph from call graph + regression-based hypothesis test); RCD (divide and conquer with Psi-PC); CausalRCA (DAG-GNN + PageRank); RUN (neural Granger + contrastive learning + personalized PageRank); NSigma (z-score, no graph); epsilon-Diagnosis (two-sample test, no graph); BARO (median and IQR hypothesis test, no graph); CausalAI (Salesforce library, PC then root nodes).
- Point to notice: NSigma, epsilon-Diagnosis and BARO build no causal graph (p. 3-4). They are still counted among the "causal inference-based" methods.

### 3. Study design (p. 4-5)
- Four RQs (p. 4):
  - RQ1: How effective are causal discovery algorithms at building causal graphs from metrics?
  - RQ2: How effective are causal inference-based RCA methods at locating the root cause?
  - RQ3: How efficient are both?
  - RQ4: How do both perform with different input data lengths?
- 3.1.1 Synthetic datasets (p. 4). Three generators from earlier RCA papers:
  - CIRCA generator: random DAG, data from a vector auto-regression model, fault = change the noise term "for two timestamps" (p. 4). So the fault is very short.
  - RCD generator: random DAG via pyAgrum, discrete values 0 to 5, fault = change a node's conditional probability distribution (p. 4).
  - CausIL generator: DAG of services and metrics from domain knowledge, data from regressors trained on real metrics. It cannot inject faults (p. 4).
  - Procedure: 10 DAGs per generator "whose nodes range from 10 to 50"; fault-free data with different seeds gives 100 cases for CIRCA and RCD and 10 for CausIL; then ten faults per DAG give 100 faulty cases for CIRCA and RCD (p. 4). Fault-free data tests causal discovery; faulty data tests RCA.
- 3.1.2 Benchmark systems (p. 4-5). Sock Shop (15 services), Online Boutique (12 services), Train Ticket (64 services) on a four-node Kubernetes cluster on AWS. Monitoring: Istio + Prometheus + cAdvisor, resource-level and service-level metrics. Load: the systems' own load generators, customised, 100 to 200 concurrent users. Five faults (CPU hog, memory leak, disk IO stress, network delay, packet loss) injected into five services per system (p. 4). They also reuse the Sock Shop data of the RCD paper [28] as "Sock Shop 1"; their own is "Sock Shop 2" (p. 4-5).
- 3.2 Metrics (p. 5). Graphs: F1 on the directed graph, F1-S on the skeleton (ignores direction), SHD = missing + extra + wrongly directed edges (lower is better). RCA: evaluated at the **service** level (the service that owns the top-ranked metric), with AC@k and Avg@k = mean of AC@1..AC@k (p. 5).
- 3.3 Settings (p. 5). Reuses published implementations. For CIRCA the call graph is not available, so following [28] they build the graph with PC (p. 5). Hyperparameters: "we use the default values suggested by their respective papers" (p. 5). They state they confirmed the code by reproducing results from the original and related papers (p. 5). Hardware: Linux servers, 8 CPUs, 16 GB RAM (p. 5).

### 4.1 RQ1: causal graph construction (p. 5-6)
- Nine methods on six synthetic datasets. "All experiments are repeated 10 times" and averages of F1, F1-S, SHD are reported (p. 5).
- Findings with defaults (Table 3):
  1. PC and FCI are best: PC best in 7 of 18 cases, FCI in 9 (p. 5). 18 = 6 datasets x 3 metrics.
  2. All methods are worse on direction than on skeleton: F1 is systematically below F1-S (p. 5).
  3. All methods drop a lot when the graph grows from 10 to 50 nodes (p. 5).
  4. F1 is "only within the range from 0.1 to 0.54" where 1 is perfect (p. 5).
- Tuning (Table 4), using the BIC score, details in supplementary Sec. C (p. 5):
  5. Tuning mostly helps on 10-node graphs (p. 5).
  6. Tuning does not help on larger graphs: "In CIRCA50, the tuned PC and FCI drop 23% and 10% respectively compared to the default settings" (p. 5).
- Boxed summary: causal discovery has trouble with large graphs and with edge direction, so using it directly for RCA in large systems "may not be effective" (p. 5).

### 4.2 RQ2: RCA effectiveness (p. 6-7)
- 21 methods on 4 synthetic (RCD10, RCD50, CIRCA10, CIRCA50) and 4 real datasets. For the six generic discovery methods they attach either PageRank or random walk. "All experiments are repeated 10 times, and average results are reported" (p. 6).
- They add **Dummy**, which picks a random node in the graph. "To the best of our knowledge, we are the first to use Dummy as a baseline and discover this problem" (p. 6).
- Failure time test. CIRCA, RCD, NSigma and epsilon-Diagnosis need the exact failure time t_F; BARO estimates it with its own anomaly detector (p. 6). Each of the five is run twice: with the perfect t_F (t_delta = 0) and with t_F + 60 seconds (t_delta = 60). The 60 s shift is motivated by one-minute sampling intervals used in earlier work [31] (p. 6).
- Findings (Table 5, Avg@5):
  1. CausalRCA, RCD, CIRCA, NSigma and BARO are generally better. PC/FCI/Granger/LiNGAM/fGES/NTLR with PageRank or random walk, CausalAI, RUN and MicroCause "mostly perform similarly to Dummy" (p. 6). They say reported results in earlier papers [28, 60, 62] lead to the same conclusion (p. 6).
  2. CIRCA and NSigma are sensitive to the failure time, especially on Train Ticket; RCD, epsilon-Diagnosis and BARO are more robust (p. 6).
  3. Synthetic performance does not match real-system performance. RCD is good on its own synthetic data, poor on CIRCA data. NSigma and BARO are good on CIRCA data, poor on RCD data. CausalRCA is good on Online Boutique and Sock Shop, bad on synthetic (p. 6-7). Their explanation: the RCD generator changes a conditional probability, while real anomalies are surges such as high CPU or workload drops (p. 7).
- Boxed summary (p. 7): these five are generally best; RCD, CIRCA, NSigma depend on the failure time; synthetic datasets from [28, 31] may not reflect real performance; large systems remain hard.

### 4.3 RQ3: efficiency (p. 7-8)
- Causal discovery running times are only in supplementary Table S1 (not in this file). Claims: going from 10 to 50 nodes makes methods "seven to thousands of times slower", up to hours per graph (p. 7). PC with the kernel KCI test takes "over 1 hour/case" for a 10-node graph (p. 7).
- RCA running time (Table 6):
  1. NSigma and BARO are always fastest, then RCD; CausalRCA, MicroCause, RUN and NTLR-based are slowest (p. 7-8).
  2. Sock Shop (38-46 metrics) and Online Boutique (49 metrics) run "within seconds" for most methods; Train Ticket (212 metrics) takes "from few minutes to one hour" (p. 8).
  3. For graph-plus-scoring methods the running time is mostly the graph construction time (p. 8).

### 4.4 RQ4: input data length (p. 8-9)
- Practical question: run RCA right after detection with little data, or wait for more data (p. 8).
- Causal discovery: 125 to 4000 data points, "approximately 2 to 60 minutes" (p. 8). RCA: 60 to 600 points, "1 to 10 minutes" (p. 8). So sampling is about one point per second.
- Prior work used fewer points: 60 in [59] and [62], 535 to 593 in [28] (p. 8).
- Repeats: five, not ten, because one repeat takes "over 400 hours on 8 CPU and 16GB RAM machines" (p. 8).
- Graph construction (Fig. 3, seven methods): PC, FCI, ICALiNGAM, fGES improve with more data, e.g. FCI on RCD10 goes from F1 0.25 to 0.5 when length goes from 125 to 4000 (p. 8). Granger and NTLR stay flat; PCMCI often gets worse (p. 8). On CausIL50 length makes little difference (p. 8).
- RCA (Fig. 4, fourteen methods):
  1. With exact failure time, NSigma, BARO and CIRCA do well even with little data. With a wrong failure time, more data does not help NSigma and CIRCA but does help BARO, credited to median and IQR instead of mean and standard deviation (p. 8).
  2. RCD gains a lot: on Online Boutique, RCD [t_delta = 0] Avg@5 goes from 0.13 to 0.79 when length goes from 60 to 600 (p. 8).
  3. CausalRCA improves steadily: Sock Shop 1 Avg@5 from 0.62 to 0.93 for 120 to 600 points (p. 9).
  4. The generic graph methods with PageRank, RUN, MicroCause, epsilon-Diagnosis and CausalAI stay low at any length (p. 9).
- Trade-off stated: more data means a later diagnosis (p. 9).

### 5. Discussion (p. 9-11)
- 5.1 Per-method pros and cons (p. 10):
  - Generic graph methods, RUN, CausalAI, MicroCause: inconsistent across datasets; "no better or only slightly better than random selection" on the 10 to 212 node settings; likely caused by poor graph construction.
  - CIRCA: needs a user-built graph and an exact failure time; much worse with a 1-minute shift.
  - RCD: efficient because of divide and conquer; needs enough data.
  - NSigma: very accurate with exact time, fastest, but breaks with a 1-minute shift.
  - BARO: very accurate, more robust to the time, very fast.
  - CausalRCA: needs no failure time, better than PC/FCI methods, but slow, especially above 200 metrics.
- 5.2 Seven future directions (p. 10-11): (1) large systems: metric selection, divide and conquer, blocked edges, call graphs; (2) efficiency; (3) sensitivity to failure time, evaluate inside a full anomaly detection + RCA pipeline; (4) use several datasets and systems, because good results on one do not transfer; (5) better synthetic data generation; (6) systematic hyperparameter tuning; (7) end-to-end anomaly detection + RCA.
- 5.3 Threats to validity (p. 11):
  - Construct: hyperparameter settings and metrics. Mitigation: tuning for causal discovery; defaults for RCA methods; standard metrics.
  - Internal: reused published code and replicated results; repeated runs and averages to handle randomness; tools and data released.
  - External: systems and "four common faults" (p. 11) are widely used, so they call them representative. (Other places say five faults; see weaknesses.)
  - Conclusion: fault types. Five fault types versus the usual 2-3 in earlier work (p. 11).

### 6. Related work (p. 11)
- Survey [50] has no evaluation. [13] and [58] only Granger on log-derived data. [61] evaluated six causal discovery methods with PageRank on Sock Shop and Train Ticket but skipped graph quality, scoring methods, recent methods, tuning and data length. [49] surveys causal inference in SE with no evaluation. [14, 25, 40] evaluate causal discovery on generic time series, not microservice metrics.
- Short section, placed late, used only to mark the gap against earlier evaluations.

### 7. Conclusion (p. 11)
- Restates: 9 causal discovery and 21 RCA methods; performance "can be further improved"; new datasets released; future directions.

### 8. Data availability (p. 11)
- Framework RCAEval on GitHub [10]; immutable artifact on Zenodo [11] (https://doi.org/10.5281/zenodo.13294049); datasets on Zenodo [9] (https://zenodo.org/records/13305663) (p. 11-12).

### Acknowledgments and references (p. 11-13)
- Funded by Australian Research Council Discovery Project DP220103044 and AWS Cloud Credit for Research (p. 11). 67 references.
- No appendix in the file. Supplementary material (Sec. A method details, Sec. C tuning procedure, Table S1 running times) is on the GitHub page and was not read.

## Tables and figures explained

**Table 1 (p. 4), synthetic datasets.** Readable.

| Name | nodes | edges | cases | type |
| --- | --- | --- | --- | --- |
| CIRCA10 | 10 | 20 | 200 | continuous |
| CIRCA50 | 50 | 100 | 200 | continuous |
| RCD10 | 10 | 13-19 | 200 | discrete |
| RCD50 | 50 | 85-104 | 200 | discrete |
| CausIL10 | 10 | 19 | 10 | continuous |
| CausIL50 | 50 | 125 | 10 | continuous |

Meaning: "large" here is only 50 nodes. The 200 cases appear to be 100 fault-free + 100 faulty (from the text on p. 4; the table does not split them). CausIL has only 10 cases per size, so its averages rest on very few graphs.

**Table 2 (p. 4), benchmark data.** Readable.

| Name | metrics | services | targeted services | fault types | cases |
| --- | --- | --- | --- | --- | --- |
| Sock Shop 1 | 38 | 13 | 5 | 2 | 50 |
| Sock Shop 2 | 46 | 15 | 5 | 5 | 125 |
| Online Boutique | 49 | 12 | 5 | 5 | 125 |
| Train Ticket | 212 | 64 | 5 | 5 | 125 |

Meaning: 125 = 5 services x 5 faults x 5, so about 5 repetitions per service-fault pair (my arithmetic; the paper does not state the factor 5). Only 5 services per system ever hold the fault. Train Ticket has about 3.3 metrics per service, the others 3 to 4, so the metric set is small.

**Table 3 (p. 6), nine causal discovery methods, default settings.** The extraction interleaves Table 3 and Table 4 rows. I separated them by row order and by the "-" cells that the Table 4 footnote explains. The split matches the text check "tuned PC and FCI drop 23% and 10%" on CIRCA50 when read as F1-S (0.47 to 0.36 is -23%; 0.48 to 0.43 is -10%). Still treat single cells as "to verify". Values are F1 / F1-S / SHD.

| Method | CIRCA10 | CIRCA50 | RCD10 | RCD50 | CausIL10 | CausIL50 |
| --- | --- | --- | --- | --- | --- | --- |
| PC | 0.49 / 0.65 / 16 | 0.38 / 0.47 / 104 | 0.3 / 0.59 / 14 | 0.24 / 0.46 / 120 | 0.45 / 0.75 / 16 | 0.3 / 0.46 / 145 |
| FCI | 0.43 / 0.63 / 19 | 0.33 / 0.48 / 115 | 0.36 / 0.59 / 16 | 0.3 / 0.46 / 137 | 0.5 / 0.76 / 16 | 0.31 / 0.47 / 144 |
| Granger | 0.46 / 0.6 / 26 | 0.18 / 0.23 / 463 | 0.1 / 0.21 / 19 | 0.19 / 0.42 / 86 | 0.44 / 0.62 / 28 | 0.13 / 0.22 / 650 |
| ICALiNGAM | 0.18 / 0.66 / 28 | 0.08 / 0.35 / 283 | 0.19 / 0.46 / 14 | 0.19 / 0.42 / 86 | 0.22 / 0.72 / 20 | 0.09 / 0.36 / 281 |
| DirectLiNGAM | 0.4 / 0.66 / 22 | 0.22 / 0.37 / 249 | 0.19 / 0.45 / 14 | 0.2 / 0.42 / 86 | 0.54 / 0.76 / 13 | 0.21 / 0.36 / 263 |
| GES | 0.42 / 0.66 / 20 | 0.34 / 0.44 / 160 | 0.23 / 0.32 / 15 | 0.23 / 0.32 / 92 | 0.47 / 0.67 / 18 | 0.22 / 0.41 / 205 |
| fGES | 0.3 / 0.67 / 22 | 0.18 / 0.44 / 165 | 0.25 / 0.32 / 15 | 0.24 / 0.31 / 92 | 0.36 / 0.76 / 19 | 0.23 / 0.41 / 195 |
| PCMCI | 0.12 / 0.18 / 32 | 0.04 / 0.07 / 986 | 0.22 / 0.38 / 44 | 0.06 / 0.11 / 1223 | 0.16 / 0.25 / 35 | 0.06 / 0.11 / 1101 |
| NTLR | 0.32 / 0.52 / 21 | 0.14 / 0.27 / 131 | 0.19 / 0.34 / 20 | - | 0.43 / 0.66 / 25 | 0.06 / 0.11 / 570 |

What it means:
- The best directed F1 anywhere is 0.54 (DirectLiNGAM, CausIL10). So even on a 10-node synthetic graph, about half of the directed edges are wrong or missing.
- Skeleton F1 on 10 nodes is 0.6 to 0.76 for most methods, but directed F1 is far lower (ICALiNGAM 0.66 vs 0.18 on CIRCA10). The methods find which pairs are linked much better than which way the cause runs. Direction is exactly what a root-cause ranking needs.
- From 10 to 50 nodes, PC on CIRCA falls 0.49 to 0.38 in F1 and SHD rises 16 to 104. A 50-node CIRCA graph has only 100 true edges, so SHD 104 means the number of edge errors is about the size of the true graph. PCMCI's SHD near 1000 means it adds hundreds of false edges.
- The text says F1 ranges "from 0.1 to 0.54" (p. 5), but the table as I read it has values down to 0.04 (PCMCI). Small inconsistency.

**Table 4 (p. 6), six methods with BIC-based tuning.** Reconstructed, same caveat.

| Method | CIRCA10 | CIRCA50 | RCD10 | RCD50 | CausIL10 | CausIL50 |
| --- | --- | --- | --- | --- | --- | --- |
| PC | 0.5 / 0.66 / 17 | 0.31 / 0.36 / 170 | 0.31 / 0.64 / 21 | - | 0.47 / 0.76 / 17 | 0.22 / 0.38 / 192 |
| FCI | 0.42 / 0.65 / 20 | 0.28 / 0.43 / 143 | 0.49 / 0.87 / 15 | - | 0.53 / 0.78 / 16 | 0.25 / 0.42 / 177 |
| Granger | 0.38 / 0.58 / 32 | 0.1 / 0.16 / 829 | 0.25 / 0.45 / 30 | 0.07 / 0.14 / 780 | 0.45 / 0.68 / 27 | 0.18 / 0.44 / 165 |
| ICALiNGAM | 0.18 / 0.66 / 28 | 0.08 / 0.35 / 282 | 0.19 / 0.47 / 14 | 0.19 / 0.42 / 86 | 0.21 / 0.72 / 20 | 0.1 / 0.37 / 255 |
| fGES | 0.31 / 0.66 / 22 | 0.18 / 0.44 / 164 | 0.31 / 0.39 / 15 | 0.24 / 0.31 / 92 | 0.34 / 0.77 / 19 | 0.23 / 0.41 / 192 |
| PCMCI | 0.12 / 0.18 / 32 | 0.04 / 0.07 / 925 | 0.22 / 0.38 / 44 | 0.05 / 0.1 / 1225 | 0.16 / 0.25 / 35 | 0.06 / 0.11 / 1119 |

Footnote (p. 6): PC and FCI on RCD50 hit out-of-memory errors. GES, DirectLiNGAM and NTLR were excluded for exceeding a 1-hour-per-case time-out.

What it means:
- Gains from tuning are small and uneven. The one large gain is FCI on RCD10 (F1 0.36 to 0.49, F1-S 0.59 to 0.87). PC on CIRCA10 moves 0.49 to 0.5, which is nothing. Granger on CIRCA10 gets worse (0.46 to 0.38). So "tuning helps on small graphs" is a mild statement.
- On 50-node graphs tuning hurts PC and FCI (PC SHD 104 to 170 on CIRCA50). The tuning criterion (BIC) does not track graph accuracy on larger graphs. The authors only guess at the reason (p. 5).
- Tuning itself was too expensive to finish for three of nine methods, and ran out of memory for two more on one dataset. So "we tuned" covers only part of the grid.

**Table 5 (p. 7), 21 RCA methods, Avg@5, 8 datasets.** Mostly readable; row labels are fused with text in the extraction but the 21 numbers per row are clean. Columns: RCD10, RCD50, CIRCA10, CIRCA50 (simulated faults); Online Boutique CPU/MEM/DISK/DELAY/LOSS; Sock Shop 1 CPU/MEM; Sock Shop 2 five faults; Train Ticket five faults. Selected rows:

| Method | RCD10 | RCD50 | CIRCA10 | CIRCA50 | Online Boutique (5) | Sock Shop 1 (2) | Sock Shop 2 (5) | Train Ticket (5) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dummy | 0.3 | 0.06 | 0.3 | 0.06 | 0.25 0.24 0.26 0.26 0.25 | 0.36 0.33 | 0.37 0.38 0.33 0.38 0.37 | 0.07 0.08 0.06 0.07 0.07 |
| PC-PR | 0.24 | 0.11 | 0.25 | 0.07 | 0.34 0.15 0.32 0.33 0.38 | 0.38 0.27 | 0.46 0.47 0.4 0.22 0.42 | 0.07 0.15 0.09 0.10 0.07 |
| CausalRCA | 0.1 | 0.04 | 0.05 | 0 | 0.97 0.98 0.71 0.92 0.52 | 0.84 0.84 | 0.49 0.82 0.74 0.61 0.47 | 0.53 0.3 0.13 0.17 0.11 |
| CausalAI | 0.08 | 0.06 | 0 | 0 | 0.62 0.30 0.45 0.18 0.24 | 0.42 0.42 | 0.38 0.18 0.14 0.41 0.51 | 0 0 0.04 0.07 0.06 |
| RUN | 0.1 | - | 0.3 | - | 0.57 0.56 0.60 0.35 0.33 | 0.48 0.42 | 0.46 0.47 0.48 0.33 0.48 | - - - - - |
| MicroCause | 0.13 | 0.04 | 0.37 | 0.09 | 0.34 0.45 0.37 0.57 0.42 | 0.4 0.55 | 0.47 0.43 0.33 0.22 0.46 | - - - - - |
| eps-Diagnosis [0] | 0 | 0 | 0 | 0 | 0.26 0.02 0.22 0.12 0.13 | 0.5 0.55 | 0.49 0.34 0.49 0.51 0.5 | 0 0.02 0 0 0.02 |
| BARO [0] | 0.22 | 0.05 | 0.92 | 0.87 | 0.97 1 0.91 0.98 0.67 | 0.99 0.99 | 1 0.98 0.94 0.98 0.87 | 0.90 0.96 0.84 0.77 0.66 |
| BARO [60] | 0.18 | 0.03 | 0.24 | 0.04 | 0.94 0.99 0.87 0.99 0.6 | 0.98 0.98 | 0.99 0.98 0.94 1 0.88 | 0.81 0.99 0.77 0.82 0.72 |
| NSigma [0] | 0.21 | 0.06 | 0.88 | 0.85 | 0.94 1 0.9 0.98 0.67 | 0.98 0.99 | 0.98 0.98 0.94 0.98 0.9 | 0.81 0.96 0.85 0.61 0.7 |
| NSigma [60] | 0.23 | 0.03 | 0.05 | 0 | 0.16 0.24 0.43 0.55 0.38 | 0.15 0.33 | 0.27 0.22 0.23 0.37 0.5 | 0.03 0 0.03 0.05 0.12 |
| CIRCA [0] | 0.34 | 0.08 | 0.34 | 0.06 | 0.94 0.97 0.7 0.92 0.55 | 0.7 0.8 | 0.97 0.98 0.92 0.98 0.88 | 0.66 0.93 0.64 0.64 0.57 |
| CIRCA [60] | 0.19 | 0.09 | 0.19 | 0.03 | 0.24 0.36 0.4 0.58 0.39 | 0.52 0.62 | 0.19 0.16 0.37 0.26 0.39 | 0 0 0.07 0.03 0.1 |
| RCD [0] | 0.89 | 0.62 | 0.28 | 0.05 | 0.91 0.74 0.67 0.38 0.47 | 0.63 0.66 | 0.62 0.46 0.62 0.48 0.37 | 0.08 0.01 0.31 0.09 0.12 |
| RCD [60] | 0.48 | 0.21 | 0.18 | 0.03 | 0.74 0.59 0.67 0.67 0.5 | 0.43 0.67 | 0.43 0.35 0.63 0.5 0.44 | 0.11 0.09 0.1 0.12 0.19 |

Footnote (p. 7): MicroCause, RUN and NTLR-based methods have missing results because they exceed 2 hours per case.

What it means:
- Dummy is the key reference. Random gives 0.3 on 10-node graphs and 0.06 on 50-node graphs, about 0.25 on Online Boutique, about 0.35 on Sock Shop, about 0.07 on Train Ticket. Any Avg@5 must be read against these. PC-PR on Sock Shop 2 (0.22 to 0.47) is at or barely above Dummy (0.33 to 0.38). A score of 0.45 looks decent alone but is almost chance on a 13-15 service system.
- No method is best in every column. BARO and NSigma with exact time lead on real systems and CIRCA data but sit at or below Dummy on RCD data (0.22 and 0.21 vs 0.3 on RCD10). RCD leads on its own generator (0.89, 0.62) and is at chance on CIRCA data and Train Ticket.
- Distance from perfect: on Train Ticket the best scores are 0.66 to 0.99 depending on fault (BARO), and every graph-building method that finished is at 0 to 0.53. Packet loss is the hardest fault for everyone (best 0.72 on Train Ticket, 0.67 on Online Boutique).
- Failure-time effect is very large. NSigma on Online Boutique CPU: 0.94 with exact time, 0.16 with a 60 s shift, which is below Dummy (0.25). CIRCA on Sock Shop 2 CPU: 0.97 to 0.19. On Train Ticket both fall to about 0.
- BARO is not robust everywhere: on CIRCA10/50 it falls from 0.92 / 0.87 to 0.24 / 0.04 with the 60 s shift. That is likely because CIRCA faults last only two timestamps (p. 4), so a 60 s shift moves the fault into the "normal" window. The paper's finding 2 calls BARO robust and does not mention this cell.
- Synthetic vs real: CausalRCA is below Dummy on all four synthetic sets (0 to 0.1) but reaches 0.97 on Online Boutique. A paper that tested only on synthetic data would rank methods in close to the opposite order.
- Not in the table excerpt above but visible in the full table (p. 7): the random-walk rows are close to identical across very different graph methods. For example Granger-RW, ICALiNGAM-RW and NTLR-RW all give 0.56 / 0.54 on Sock Shop 1 and 0.48 0.46 0.49 0.45 0.36 on Sock Shop 2, and PC-RW gives the same Sock Shop 2 row. FCI-RW gives 0.48 for all five Sock Shop 2 faults and 0 for all five Train Ticket faults. So the random-walk ranking seems almost independent of the learned graph. The authors do not comment on this.

**Table 6 (p. 8), running time in seconds per case.** Readable; two cells are fused in the extraction and I split them (CausalRCA "146.671326.34" as OB 146.67, TT 1326.34; CIRCA "4.193792.29" as OB 4.19, TT 3792.29). Columns: CIRCA10, RCD10, CIRCA50, RCD50, SS1, SS2, OB, TT.

| Method | CIRCA10 | RCD10 | CIRCA50 | RCD50 | SS1 | SS2 | OB | TT |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PC-PR | 0.18 | 0.05 | 1.78 | 0.39 | 1.53 | 2.16 | 3.39 | 129.65 |
| FCI-PR | 0.19 | 0.04 | 1.85 | 0.37 | 2.62 | 2.52 | 4.9 | 154.95 |
| Granger-PR | 1.05 | 1.3 | 36.32 | 27.55 | 5.72 | 13.28 | 12.9 | 196.3 |
| fGES-PR | 0.63 | 0.16 | 10.76 | 2.04 | 7.36 | 5.40 | 11.49 | 372.8 |
| NTLR-PR | 12.97 | 39.71 | 663.07 | 6179.77 | 487.88 | 471.11 | 448.94 | - |
| CausalRCA | 53.79 | 51.3 | 197.6 | 165.89 | 79.33 | 143.97 | 146.67 | 1326.34 |
| CausalAI | 0.12 | 0.13 | 6.49 | 1.12 | 7.86 | 17.7 | 16.37 | 643.29 |
| RUN | 1078.65 | 1095 | - | - | 2051.12 | 4938.75 | 1548.28 | - |
| MicroCause | 27.6 | 24.69 | 1900.77 | 1430.89 | 75.78 | 206.64 | 257.73 | - |
| eps-Diagnosis | 1 | 1 | 6.3 | 6.62 | 3.54 | 5.42 | 5.28 | 21.92 |
| RCD | 0.1 | 0.06 | 0.37 | 0.13 | 2.1 | 3.08 | 3.05 | 12.44 |
| CIRCA | 0.18 | 0.06 | 2.01 | 0.35 | 1.76 | 7 | 4.19 | 3792.29 |
| NSigma | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |
| BARO | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |

What it means:
- The two most accurate methods on real systems (BARO, NSigma) take 0.01 s. The slowest (RUN) takes 18 to 82 minutes per case on small systems and does not finish on Train Ticket within 2 hours. Accuracy and cost do not trade off here; the cheap statistical tests win on both.
- Going from about 46 metrics (Sock Shop 2) to 212 (Train Ticket) is 4.6x more metrics but PC-PR is 60x slower (2.16 to 129.65 s) and CIRCA is about 540x slower (7 to 3792 s, about 63 minutes). So time grows much faster than system size.
- CIRCA's 63 minutes on Train Ticket comes from building its graph with PC because no call graph was available (p. 5). It is a cost of this study's setup, not of CIRCA as designed.

**Figures.** Fig. 1 (pipeline overview, p. 1), Fig. 2 (setup, p. 4), Fig. 3 (seven causal discovery methods vs data length, p. 9), Fig. 4 (fourteen RCA methods vs data length, p. 9). Figure content is not recoverable from the text. Only the captions and the numbers quoted in the running text are noted above. Fig. 3 footnote: PC, FCI and NTLR on RCD50 are only partly available (OOM and time limit) (p. 9).

## Key findings to cite (with page numbers)

- The study evaluates 9 causal discovery methods and 21 RCA methods on 6 synthetic datasets and 4 datasets from 3 benchmark systems (p. 1, p. 2).
- "no method stands out in all situations" (p. 1).
- Causal graph F1 with defaults is at most 0.54; the text gives the range as 0.1 to 0.54 (p. 5).
- PC is best in 7 of 18 cases and FCI in 9 of 18 (p. 5).
- BIC-based tuning lowers PC and FCI on CIRCA50 by 23% and 10% versus defaults (p. 5).
- PC/FCI/Granger/LiNGAM/fGES/NTLR with PageRank or random walk, CausalAI, RUN and MicroCause "mostly perform similarly to Dummy" (random choice) (p. 6).
- A 60-second error in the failure time drops NSigma on Online Boutique CPU faults from 0.94 to 0.16 Avg@5 and CIRCA on Sock Shop 2 CPU faults from 0.97 to 0.19 (Table 5, p. 7).
- Synthetic and real rankings disagree: CausalRCA scores 0 to 0.1 on synthetic sets but 0.97 on Online Boutique CPU; RCD scores 0.89 on RCD10 but 0.01 to 0.31 on Train Ticket (Table 5, p. 7).
- Running time: NSigma and BARO 0.01 s per case on all datasets; CausalRCA 1326.34 s and CIRCA 3792.29 s on Train Ticket; RUN, MicroCause and NTLR-based exceed the 2-hour limit on Train Ticket (Table 6, p. 8; Table 5 note, p. 7).
- Most methods handle fewer than 50 metrics in seconds but slow down sharply on larger systems (p. 8 summary).
- RCD [t_delta = 0] on Online Boutique rises from 0.13 to 0.79 Avg@5 as data length goes from 60 to 600 points (p. 8). CausalRCA on Sock Shop 1 rises from 0.62 to 0.93 for 120 to 600 points (p. 9).
- Protocol: 10 repeats with averages for RQ1 and RQ2 (p. 5, p. 6); 5 repeats for RQ4 because one repeat takes over 400 hours on 8 CPUs and 16 GB RAM (p. 8).
- Five fault types versus 2-3 in typical earlier work (p. 11).

## Quotable sentences

> "no method stands out in all situations; each method tends to either fall short in effectiveness, efficiency, or shows sensitivity to specific parameters." (p. 1)

> "the performance of root cause analysis methods on synthetic datasets may not accurately reflect their performance in real systems." (p. 1)

> "Existing research works only assess the methods from a limited number of aspects on a restricted set of datasets, and thus, do not provide adequate insights into the capability of these methods." (p. 2)

> "To the best of our knowledge, we are the first to use Dummy as a baseline and discover this problem." (p. 6)

> "High performance on one dataset or microservice system does not necessarily reflect high performance on other datasets/systems" (p. 10)

> "we repeat the experiments multiple times for each dataset and method and report the average results." (p. 11)

(Quotes have spaces restored; the extracted text has many words run together.)

## Methodology weaknesses and things glossed over

- Only averages over repeats. No standard deviation, confidence interval or significance test anywhere. With 10 repeats they had the data to show spread. Claims such as "similar to Dummy" or "generally better" are made by eye.
- It is not said what changes between repeats (seed of the method, data resampling, or both), so we cannot tell how much non-determinism each method has.
- Hyperparameter fairness is partial. Causal discovery gets a tuning study, but the 21 RCA methods use paper defaults only (p. 5, p. 11). The "no better than random" verdict for graph-based RCA methods is therefore a verdict on defaults. The tuning itself timed out for 3 of 9 discovery methods and ran out of memory for PC and FCI on RCD50 (p. 6).
- BIC is used as the tuning target, with no check that BIC tracks graph accuracy. The result that tuning hurts on 50-node graphs suggests it does not. The procedure is only in the supplementary material.
- Conflict of interest not discussed. BARO [42] is by the same three authors (p. 12), and it is the top method on real systems. The paper also relies on BARO's own anomaly detector for its failure time while the other methods get either a perfect time or a fixed +60 s error (p. 6). That is not the same test for every method.
- The failure-time test uses a single shift (+60 s). There is no curve over several shifts and no negative shift. The data is sampled about once per second (p. 8), so 60 s is 60 points, and the choice is justified by one-minute sampling in another paper [31].
- The "BARO is robust" statement ignores CIRCA10/50, where BARO drops from 0.92 / 0.87 to 0.24 / 0.04 with the shift (Table 5, p. 7).
- "Real" means benchmark apps under injected faults and synthetic load on a four-node cluster. There is no production data. The synthetic-vs-real claim is really synthetic generators vs testbed fault injection.
- Scale is small. The largest "large-scale" case is 64 services and 212 metrics; "large" synthetic graphs have 50 nodes. Only 5 services per system receive faults (Table 2, p. 4).
- Evaluation is at service level only (p. 5). Methods that rank metrics are scored by the owning service. Nothing is said about finding the right metric or fault type.
- Avg@5 on a 12-15 service system is generous: random already gives 0.25 to 0.38. AC@1 and AC@3 are not shown in the main paper.
- The Dummy values on Sock Shop (0.33 to 0.38) are higher than pure random over 13 or 15 services would give for Avg@5 (about 0.23 and 0.20 by my arithmetic). The paper does not explain how Dummy maps nodes to services. Not an error I can prove, but unexplained.
- The random-walk variants give near-identical scores across different graph methods (Table 5, p. 7). That suggests the scoring step ignores the graph, or a shared implementation detail dominates. Not discussed.
- CIRCA is run without its call graph (PC is used instead, p. 5). So CIRCA's accuracy and its 63-minute running time on Train Ticket are for a degraded variant.
- Missing cells are handled by leaving them out (time-outs of 1 hour for tuning, 2 hours for RCA; OOM on 16 GB). A method that cannot finish is treated the same as missing data in the averages and in the "best in N of 18 cases" count.
- Causal discovery is evaluated only on synthetic data, because real systems have no ground-truth graph. So RQ1 says nothing direct about real systems, yet it is used to explain the RQ2 failures on real systems. The link is argued, not tested (p. 10 says "might arise from").
- Small inconsistencies: "four common faults" in the external validity paragraph (p. 11) vs five everywhere else; F1 range "0.1 to 0.54" (p. 5) vs table cells of 0.04; dataset procedure says DAG nodes "range from 10 to 50" (p. 4) while the datasets are exactly 10 and 50.
- CausIL sets have only 10 cases each (Table 1, p. 4).
- Sock Shop 1 is taken from another paper with 13 services, 38 metrics and only 2 fault types (Table 2, p. 4). It is mixed into the same table as their own data without discussing collection differences.
- Running time of causal discovery (RQ3 part 1) is only in the supplement, so the main paper states "seven to thousands of times slower" without visible numbers (p. 7).

## Open questions the paper leaves

- How do these methods behave inside a full pipeline where an anomaly detector gives the failure time? The authors ask for this themselves (p. 10-11). We do not do metric RCA, but the same question applies to us: how does retrieval behave when the incident window is detected, not given.
- Why exactly do graph-based methods fail on real data: bad graphs, bad scoring, or both? RQ1 and RQ2 are never joined by an experiment that feeds the true graph to the scorers.
- Would tuned RCA methods still be near random? Not tested.
- Does the ranking hold for traces and logs, or multi-source data? The paper is metrics only. Our project works on multi-channel telemetry plus text tickets, so this is outside their study and inside ours.
- How to generate synthetic data whose method ranking matches real systems (p. 10, direction 5). Our framing (b) could measure the same gap for incident retrieval: does a ranking of retrievers on synthetic fault-injection telemetry hold on real tickets.
- How results vary over runs. The paper has 10 repeats but shows no spread. A study that reports variance would add something this one lacks.
- Does history help? Every method here diagnoses one failure from its own window. None uses past incidents. Whether retrieved past incidents improve or hurt these same RCA methods on these same datasets is open, and is our framing (a).
- Larger systems. 212 metrics is the largest case. Nothing is known above that from this paper.

## How we can use it

- **Related-work sentence (draft):** A re-evaluation of 21 causal inference-based RCA methods found that no method is best in all settings and that many graph-based methods perform close to random selection on benchmark microservice systems; it also found that results on synthetic datasets do not predict results on deployed benchmark systems (Pham et al., 2024).
- **Method to borrow:**
  - A random baseline (their "Dummy") in every results table, so each score is read against chance for that dataset size. For us: a random-ticket or popularity retriever per corpus.
  - A fixed study skeleton for an empirical ASE paper: gap statement against earlier evaluations (intro), background taxonomy, study design with 3-4 RQs, datasets and metrics, one results subsection per RQ, numbered bold findings each followed by an italic implication, a boxed summary per RQ, then per-method pros and cons, numbered future directions, four-part threats section, short related work, data availability.
  - Sensitivity tests on an input that earlier work assumed perfect (their failure time). For us: perfect vs noisy incident window, or perfect vs noisy query.
  - Repeats with an explicit number per RQ and an honest reason when it is reduced (cost of 400 hours per repeat, p. 8).
  - State time-out and memory limits and mark the missing cells in the tables.
  - Release framework + immutable Zenodo artifact + datasets as three separate items (p. 11).
- **Compare with our results:** No direct numeric comparison; they rank root-cause services from metrics, we retrieve past incidents. Possible use: their RCAEval datasets (Online Boutique, Sock Shop, Train Ticket with fault ground truth) and the BARO / NSigma baselines could serve as the downstream RCA step for framing (a), since we also use Online Boutique. Dataset license and exact contents need checking in the artifact.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): shows that a re-evaluation with no new method was accepted at ASE when it (i) covers many methods and datasets under one protocol, (ii) reports a surprising negative result (near-random performance), and (iii) ends with concrete directions. Supports framing (b) and the "when does it help, when does it hurt" style of framing (a).
  - R3.1 (multiple runs, non-determinism): precedent for 10 repeats and averages, and for reducing to 5 with a stated cost reason. We should go further than they did and report spread, because they report none.
  - R3.13 (replicability): precedent for default hyperparameters taken from original papers, reproduction of original results before use, stated hardware, time-outs, and a public framework plus Zenodo artifact.
  - Also relevant to R1.3 / R2.4 (real vs synthetic): direct evidence that method rankings on synthetic data differ from rankings on benchmark systems, and a warning that our synthetic fault-injection results need a check on a second kind of data.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- The faults studied are performance faults (CPU hog, memory leak, disk IO stress, network delay, packet loss) and the data is resource and service metrics from cAdvisor, Prometheus and Istio (p. 4). This is the metrics part of the thesis topic.
- The finding that simple distribution tests on metrics (NSigma, BARO, 0.01 s per case) beat heavy causal graph learning (Table 5 and 6, p. 7-8) is a useful prior for any LLM agent that picks analysis tools: cheap statistical checks around the anomaly window should come first.
- The failure-time sensitivity result (p. 6-7) matters for trace or kernel-event analysis too: a wrong anomaly window can turn a good analyzer into a random one.
- No kernel tracing, no logs, no traces, no LLMs or agents in the paper. Reference [41] (Pan et al., 2021, kernel failure diagnosis from user space, p. 12) is only cited as a code source; I did not read it.

## To verify

- Title wording: p. 1 says "Root Cause Analysis for Microservices based on Causal Inference: How Far Are We?"; the search hint and the artifact entries [9]-[11] say "Microservice System". Check the ACM DL record before citing.
- Proceedings page range: not in the file. BibTeX `pages` left empty.
- arXiv id 2408.13729: given in the task, not printed in the text. Not confirmed.
- Tables 3 and 4 (p. 6): rows of the two tables are interleaved in the extracted text. I separated them by order and by the "-" cells; one text check (23% and 10% drop on CIRCA50 F1-S) agrees. Check every cell against the PDF before quoting any single value. In particular the fGES rows of the two tables may be swapped, and which cells are bold is lost.
- Table 5 (p. 7): numbers per row are clean, but bold marking of best results is lost and row labels are fused with other text. Rows I did not copy into the notes table (PC-RW, FCI-PR, FCI-RW, Granger-PR/RW, ICALiNGAM-PR/RW, fGES-PR/RW, NTLR-PR/RW) are in the text file lines 484-494.
- Table 6 (p. 8): two fused cells split by me (CausalRCA OB/TT, CIRCA OB/TT). The RUN row has "-2051.12" fused; I read it as RCD50 "-" and SS1 2051.12.
- Figures 1-4: content not recoverable. Trends for Fig. 3 and Fig. 4 are taken from the running text only.
- Supplementary material (Sec. A, Sec. C, Table S1) is on the GitHub page and was not read: tuning procedure, hyperparameter grids, causal discovery running times.
- "125 cases = 5 services x 5 faults x 5 repetitions" and "200 cases = 100 fault-free + 100 faulty" are my reading of p. 4, not explicit statements.
- Whether repeats vary the random seed, the data, or both is not stated.
- How Dummy maps nodes to services (its Sock Shop scores are above simple random by my arithmetic).
