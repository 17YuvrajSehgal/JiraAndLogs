# READ-Bench: benchmarking historical instance retrieval for time-series diagnosis

## Citation

- **APA:** Pastrana, G., Li, H., Mehta, D., Vyas, A., Khoshfetrat Pakazad, S., Ohlsson, H., & Paparrizos, J. ({year: to verify}). READ-Bench: Benchmarking historical instance retrieval for time-series diagnosis. *arXiv preprint* {arXiv id: to verify}.
- **In-text:** (Pastrana et al., {year to verify})
- **PDF:** `referenced-research-papers/Pastrana_2026_READBench.pdf`
- **Version:** preprint. The page header says only "Arxiv Preprint" (p. 1). No venue, no date, no arXiv number is printed in the extracted text. Page numbers here are the preprint's own (61 pages).
- **Cite key:** pastrana2026readbench

```bibtex
@article{pastrana2026readbench,
  author  = {Pastrana, Gerardo and Li, Haojun and Mehta, Dhruv and Vyas, Anoushka and Khoshfetrat Pakazad, Sina and Ohlsson, Henrik and Paparrizos, John},
  title   = {READ-Bench: Benchmarking Historical Instance Retrieval for Time-Series Diagnosis},
  journal = {arXiv preprint},
  year    = {},
  volume  = {},
  number  = {},
  pages   = {},
  doi     = {}
}
```

Affiliations (p. 1): C3 AI (Pastrana, Mehta, Vyas, Khoshfetrat Pakazad, Ohlsson) and The Ohio State University (Li, Paparrizos). Pastrana and Li are equal contribution; Li did the work as a C3 AI intern (p. 1 footnote).

## Why it matters for our paper (2–4 lines)

This is the nearest public benchmark to "retrieve past incidents from telemetry". It retrieves past **telemetry windows** for a new telemetry window, and calls a hit "same fault type". It has no tickets, no text corpus and no downstream RCA step. We use it in related work (to position ARISE), in the method section (its relevance definition, pollution test and significance test are reusable), and in the discussion: its headline result ("learned embeddings do not beat classical baselines") and its metric-dependent reranker result both support a measurement / validity framing.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Benchmark + empirical comparison + a proposed pipeline |
| Data source | 12 existing public time-series datasets, re-organised into query / corpus / relevance (p. 4, Table 3 p. 17) |
| Scope (country, system, domain) | Five "diagnostic domains": condition monitoring, industrial control, microservice and telecom operations, automotive intrusion, physiological signals (p. 4). Only RCAEval is clearly microservice telemetry |
| Period | Not stated |
| Sample size (N, unit) | Per dataset: corpus 71 to 1000 windows (capped), 18 to 100 query windows (Table 3, p. 17). Uncapped corpora "up to over a million windows" (p. 29) |
| Main method | Base retriever (distance / symbolic BM25 / frozen foundation-model embedding) -> optional RRF fusion -> optional reranker (label-free, label-aware, or LLM) |
| Evaluation (metric, baseline) | P@K, HR@K, NDCG@K, K in {1,3,5,10,20}; headline NDCG@10 macro-averaged over 12 datasets; Friedman + Nemenyi test over the 12 datasets (p. 7, p. 24) |
| Main finding (one line, with number) | Label-free retrievers all sit at NDCG@10 0.41 to 0.51; a label-aware GP reranker plus fusion reaches 0.687; supervised classifier reference is 0.776 (Table 1, p. 8) |

## Section-by-section notes

### Abstract (p. 1)

- Claim: diagnostic systems rarely retrieve past cases, and when they do, retrieval is only judged through the downstream task.
- READ-Bench: 12 datasets, relevance = "shared fault or event type rather than signal shape" (p. 1).
- Pipeline view copied from RAG: base retriever, then reranker.
- Finding 1: "pretrained representations offer no statistically detectable advantage over strong classical and symbolic baselines for search alone" (p. 1).
- Finding 2: the big lever is a little label supervision at rerank time (a Gaussian-process classifier, GPC, on neighbour labels).
- Their system: CHARM embedding with normal-residual (NR) scoring, fused with DTW by reciprocal-rank fusion (RRF), reranked by GPC. Gains: +0.11 NDCG@10 from the rerank step, +0.18 over "the strongest single base retriever applied uniformly" (p. 1).
- Leaderboard on Hugging Face (p. 1).

### 1. Introduction (pp. 1-3)

- Motivation: operations keep histories with metadata such as "maintenance records, shift notes, incident logs" (p. 1). A retrieved case "can serve as the entry point to its associated metadata and unstructured records" (p. 2). This is stated as motivation only. The benchmark never uses such records.
- Argument for scoring retrieval alone: end-to-end metrics "cannot isolate retrieval quality, since it depends both on which cases are retrieved and on how those cases are subsequently used" (p. 2).
- Positioning against TSRBench (Hu et al., 2026): its open data ties relevance to shape, its diagnostic part is telecom only, and it has no fusion or reranking (p. 2).
- Central claim: "diagnostic relevance is not equivalent to signal similarity" (p. 2).
- Three contributions: the benchmark, a study of retrieval design, and a retrieval component (pp. 2-3).

### 2. Related work (p. 3)

- Diagnosis systems with LLMs: ChatTS, Time-RA, ARFBench (QA over real software-incident telemetry), AnomaMind. Retrieval-before-task systems: LLMAD, PHM retrieval, ZARA, RAFT/RAF/TS-RAG for forecasting. Their point: these are "usually evaluated on the final task" (p. 3).
- Text-linked retrieval work is named but not used: CTSR (series + metadata), TRACE (series + textual context, cross-modal) (p. 3).
- Benchmarks: TS-Haystack (events inside long contexts, not corpus ranking), TSRBench (closest) (p. 3).
- No incident-management or ticket-retrieval literature is cited (no AIOps incident-similarity work).

### 3.1 Problem formulation (pp. 3-4)

- Unit: a window x of T timesteps by C channels. Query and corpus item may differ in T and C (p. 4).
- Task: score every corpus window for a query, rank, return top-K. A reranker reorders the candidate pool from the first stage (p. 4).
- Relevance (Eq. 1, p. 4): item is relevant if it has the same non-normal fault label as the query. Binary. Many relevant items per query. Normal windows are never relevant. Queries are always anomalous.
- The query label is never given to any method. Corpus labels are given only to methods marked supervised or label-aware (p. 4).

### 3.2 Benchmark construction (pp. 4-5)

- 12 datasets: CTSR, DAMADICS, Exathlon, HAI, MIT-BIH, Petrobras 3W, RATS40K, RCAEval, ROAD, TelecomTS, Tennessee Eastman, Voraus (p. 4).
- Ranges: 1 to 664 channels, window length 16 to 1024, 4 to 94 fault classes, class imbalance up to 342:1 (p. 4).
- Window label (Eq. 2, p. 5): a fault labels the window if it covers more than half the timesteps; if not, a short fault still labels the window when it fills most of its own span inside the window; else the window is normal. Onset and steady-phase codes of the same fault are merged (p. 4, p. 18).
- Split (p. 5): queries from the test split, corpus from the train split. Native split is kept where it exists. Otherwise split by a group larger than a window (fault instance, recording, entity, run, patient). Fixed seed. Stratified subsampling keeps the class imbalance.
- The split is **not time-ordered**. Nothing says corpus items come before the query in time.
- Corpus pollution (p. 5): normal windows are added at about 0%, 10%, 20% of the corpus to test robustness to easy negatives. Other-fault windows are the hard negatives.

### 3.3 Methods (pp. 5-6)

- Base retrievers: Euclidean, SBD (shape-based distance), DTW independent per channel (DTW-I) or shared alignment (DTW-D); symbolic SAX and SFA words scored with BM25; frozen foundation models CHARM, Chronos-2, MantisV2, TiRex with Euclidean distance on embeddings (p. 5).
- Channel handling: every embedder encodes each channel alone and mean-pools over channels (p. 5, p. 21). This is the "common channel-independent retrieval interface" of the abstract.
- Normal-Residual (NR) scoring (Eq. 3, p. 6): subtract from each embedding the mean of its 30 nearest normal-window embeddings (from the train split), then compare residual directions by cosine. Needs normal windows, no fault labels.
- Supervised reference: MR-Hydra and RDST classifiers trained on the labelled corpus; class posterior turned into a ranking. Treated as a ceiling, "rather than as directly comparable retrievers" (p. 6).
- Fusion: one embedder + one shape/symbolic leg, by RRF (k0=60), z-scored weighted sum, or two-step cascade (p. 6, p. 22).
- Rerankers (p. 6): label-free PRF and Purity; label-aware Majority-Vote, QPurity, and GPC. GPC fits a Gaussian-process classifier on the labelled candidates in the pool and ranks by the probability that a candidate has the query's inferred class (Eq. 4). Fit window K=20, PCA 0.95 variance, fixed L1 kernel (Table 7, p. 25).
- LLM rerankers: Toto-1.0-QA, ChatTS, Claude, Claude+TSAD (p. 6). They rerank the CHARM top-20 pool and are shown each candidate's class label (p. 23).

### 3.4 Evaluation protocol (p. 7)

- Metrics: P@K, HR@K, NDCG@K. They say they report all three "because a method can satisfy one axis while failing the other" (p. 7). The main text then reports only NDCG@10.
- Significance: Friedman test with Nemenyi post-hoc, blocking on 12 datasets, alpha 0.05 (p. 7, p. 24).
- They admit "12 datasets are too few to serve as a reliable blocking unit for hypothesis testing" for the per-dataset view (p. 7).

### 4.1 Base retrievers (p. 7; Table 1 p. 8; Table 8 p. 29)

- All label-free retrievers are close to each other and far below the supervised reference.
- The test separates only SBD-D from the rest. "the top four (MantisV2, SAX-BM25, CHARM, TiRex) are statistically indistinguishable" (p. 7).
- Corpora are capped to a common size; uncapped results in A.7.2.

### 4.2 Normal-residual scoring and pollution (p. 8; Table 10 p. 30)

- Pollution hurts every retriever. Raw distances fall fastest.
- NR helps every embedder except TiRex on clean data and "roughly halves the degradation under pollution" (p. 8).
- MantisV2+NR is the best single base retriever (0.555 clean, p. 30).

### 4.3 Fusion and reranking (pp. 8-9; Table 2 p. 8; Tables 11-14 pp. 30-31)

- Fusion: small gain; best leg is always DTW-I with RRF (p. 8, p. 30).
- Reranking, three tiers (p. 9): label-aware GPC helps every pool; label-free reranking "hurts most pools"; LLM reranking "barely moves NDCG@10".
- LLMs asked to classify the fault type with no retrieval score "near the random floor" (p. 9).
- Their reading: "retrieval is what makes the language model useful, its reasoning over the raw series adds little" (p. 9).

### 4.4 Combining fusion and reranking (p. 9; Table 15 p. 32)

- Best system CHARM+NR|DTW-I+GPC: 0.687 / 0.640 / 0.619 at 0 / 10 / 20% pollution (p. 9).
- Without NR (CHARM|DTW-I+GPC): 0.631 (p. 9). So NR adds about 0.056.
- Cost: GPC "adds only a fraction of a second per query" (p. 9). No table of times; only Figure 7a (not recoverable from text).

### 5. Conclusion and limitations (pp. 9-10)

- Three conclusions: no advantage for pretrained embeddings; labels or normal data are the lever; fusion helps only sometimes and "LLMs provide almost no benefit in this setting" (p. 10).
- The conclusion says the benchmark addresses "the gap between raw anomaly detection and actionable root-cause localization" (p. 9). The task is fault-type matching, not root-cause localization, so this wording is stronger than what was measured.
- Limitations (p. 10): bounded by source label quality and label granularity; may hide cascading or multi-fault cases; windowing and labeling choices affect conclusions.
- Future work (p. 10): a dynamic multi-turn QA environment where a system inspects telemetry windows, consults documentation and refines conclusions; coding agents; uncertainty quantification.

### Ethics, AI use, reproducibility (p. 10)

- Only public datasets; they "retain each source's original license and attribution" (p. 10). **No per-dataset license is listed anywhere.**
- Generative AI used for writing polish only (p. 10).
- Curated corpora, queries and relevance judgments are on Hugging Face. Code "will be released" (p. 10), so not yet available at the time of this version.

### Appendix A.1 Dataset details (pp. 16-18)

Table 3 (p. 17), readable in the extracted text:

| Dataset | Channels C | Window T | Fault classes | Corpus at 0/10/20% | Queries | rel/q | Imbalance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CTSR | 1 | 512 | 94 | 1000/1111/1250 | 100 | 10.6 | 1.2 |
| DAMADICS | 32 | 256 | 4 | 1000/1111/1250 | 18 | 308.8 | 83.9 |
| Exathlon | 51 | 256 | 6 | 1000/1111/1250 | 100 | 215.9 | 13.2 |
| HAI | 79 | 256 | 6 | 305/339/381 | 28 | 60.8 | 10.0 |
| MIT-BIH | 2 | 256 | 4 | 1000/1111/1250 | 100 | 336.9 | 10.7 |
| Petrobras 3W | 2-7 | 256 | 9 | 1000/1111/1250 | 100 | 146.8 | 23.7 |
| RATS40K | 1-9 | 16-128 | 20 | 1000/1111/1250 | 100 | 151.2 | 342.0 |
| RCAEval | 429 | 256 | 5 | 700/778/875 | 50 | 140.0 | 1.0 |
| ROAD | 664 | 256 | 6 | 71/79/89 | 25 | 22.4 | 37.0 |
| TelecomTS | 18 | 128 | 11 | 977/1086/1221 | 100 | 117.8 | 5.3 |
| Tennessee Eastman | 52 | 256 | 20 | 1000/1111/1250 | 100 | 50.0 | 1.0 |
| Voraus | 130 | 1024 | 12 | 528/587/660 | 100 | 68.9 | 15.6 |

What the paper says about each dataset's nature (it says little):

- **RCAEval** (Pham et al., 2025): the only clearly microservice one. Reference title: "a benchmark for root cause analysis of microservice systems with telemetry data" (p. 13). 429 channels, 5 fault types, balanced by construction (p. 17). Label = per-timestep fault type; split unit = service x fault (Table 4, p. 18). The paper does not name the 5 fault types and does not say which RCAEval subset or which telemetry (metrics only? logs? traces?) was used.
- **TelecomTS** (Feng et al., 2025): reference title "A multi-modal observability dataset for time series and language analysis" (p. 12). 18 channels, 11 anomaly types, native per-window label, "shuffled split" (Table 4). Its language part is not used.
- **Exathlon** (Jacob et al., 2021): "explainable anomaly detection over time series" (p. 12). 51 channels, 6 classes, label from disturbance intervals, split by trace (Table 4). The paper does not describe the system behind it.
- **CTSR**: univariate, from the UCR archive. "Its classes are not anomalies" (p. 17). Kept as a shape-driven reference. Random hold-out split.
- **DAMADICS** (actuator faults), **HAI** (attack schedule, industrial control security), **ROAD** (CAN-bus attack families), **Tennessee Eastman** (simulated process faults; "run-to-failure simulation data", p. 11), **Petrobras 3W** (oil wells; reference title says "rare undesirable real events", p. 14), **MIT-BIH** (heartbeat classes), **Voraus** (robot anomalies), **RATS40K** (per-window anomaly type from Time-RA).
- Real vs injected: the paper gives no column for this. The only direct statement is that "the intrusion, control, and disturbance datasets" have "brief injected events" (p. 18).
- Missing values: forward-fill, back-fill, zero for absent channels; Petrobras 3W drops rows (p. 17).
- Rarest classes in RATS40K and ROAD have a single corpus window (p. 17).
- Table 4 (p. 18) gives label source, label rule and split unit per dataset. Split units: CTSR random hold-out; DAMADICS fault instance; Exathlon trace; HAI attack instance; MIT-BIH patient recording; Petrobras instance; RATS40K native split; RCAEval service x fault; ROAD capture; TelecomTS shuffled split; Tennessee Eastman simulation run; Voraus recording.

### Appendix A.2 Method definitions (pp. 18-23)

- Trivial floors: Random and Majority (p. 20).
- Formal definitions of ED, SBD, DTW, cosine, NR, BM25 on SAX/SFA words, the four embedders, classifiers, fusion and rerankers (pp. 20-23).
- A sweep of k for NR "finds k=1 consistently weakest and a mid-range k (about 30) best" (p. 21). The sweep was done on the same 12 datasets used for reporting.
- CHARM is trained with JEPA and its features are "conditioned on textual channel descriptions" (p. 22). CHARM is from the same group (Dutta, Pastrana, Pakazad, Ohlsson; p. 12).
- LLM rerankers (p. 23): pool = CHARM top-20; each window cut to its 20 highest-variance channels; pointwise (Toto-1.0-QA, ChatTS) = one call per pair; listwise (Claude, Claude+TSAD) = one call per query. Every candidate is shown **with its class label**, so these are label-aware.

### Appendix A.3-A.5 Metrics, tests, hyperparameters (pp. 23-26)

- Standard P@K, HR@K, NDCG@K with query-specific ideal (pp. 23-24).
- Nemenyi critical difference formula, alpha 0.05, n=12 (p. 24). No critical-difference value, mean ranks or p-values appear in the text.
- DTW band 10% of T; SAX window 96, stride 8; SFA window 128, stride 8; BM25 k1=1.5, b=0.75 (Table 5, p. 24).
- Embedding sizes: CHARM 384, Chronos-2 768, MantisV2 256 per channel, TiRex 12x512 (Table 6, p. 25).
- Claude = "Claude Sonnet 5 (1M-context)" through AWS Bedrock, default temperature, extended thinking off, up to 2048 output tokens, up to four retries (p. 25). Toto and ChatTS decode greedily.
- Hardware: one node, two A100 80 GB GPUs, 96-core Xeon, 1.1 TiB RAM (p. 25).

### Appendix A.6 Prompts (pp. 26-28)

- Full prompts are given. Each rerank prompt appends: "this CANDIDATE is drawn from the class: {label}. This class membership does NOT indicate similarity to the QUERY -- base your similarity judgment ONLY on the actual time-series pattern." (p. 27).
- So the LLM is given the label and then told to ignore it. Under the benchmark's own definition the label *is* the relevance signal. This instruction works against the task.
- No-retrieval baseline: the query is compared with one labelled example per class and the model gives a 0-100 confidence per class (p. 28).

### Appendix A.7 Additional results (pp. 28-32)

See the next section for Tables 8-15.

### Appendix A.8 Per-dataset results (pp. 32-61)

- Tables 16-73: one table per method, 12 datasets x 3 pollution levels x 11 metrics.
- Covered: Random, Majority, "ED", SBD-D, DTW-I, DTW-D, SAX-BM25, SFA-BM25, the embedders with and without NR, every reranker on CHARM, CHARM+NR, DTW-I, MantisV2, MantisV2+NR, TiRex, TiRex+NR, Chronos-2+NR, and MR-Hydra, RDST.
- **Fusion systems have no per-dataset table** ("Fusion combinations are reported in Appendix A.7", p. 32). So the best system (CHARM+NR|DTW-I+GPC) has only macro numbers. The claim "on all 12 datasets" cannot be checked from the tables.

## Tables and figures explained

**Table 1 (p. 8), NDCG@10 macro over 12 datasets, at 0 / 10 / 20% pollution.**

| Method | Family | 0% | 10% | 20% |
| --- | --- | --- | --- | --- |
| Random | floor | 0.189 | 0.168 | 0.155 |
| Majority | floor | 0.246 | 0.242 | 0.166 |
| SBD-D | raw distance | 0.328 | 0.271 | 0.245 |
| DTW-I | raw distance | 0.480 | 0.414 | 0.395 |
| SAX-BM25 | symbolic | 0.489 | 0.457 | 0.431 |
| SFA-BM25 | symbolic | 0.409 | 0.386 | 0.376 |
| Chronos-2 | FM embedder | 0.471 | 0.455 | 0.432 |
| MantisV2 | FM embedder | 0.510 | 0.474 | 0.454 |
| TiRex | FM embedder | 0.483 | 0.449 | 0.433 |
| CHARM | FM embedder | 0.486 | 0.461 | 0.437 |
| CHARM+NR\|DTW-I+GPC | their system | 0.687 | 0.640 | 0.619 |
| MR-Hydra | supervised ref. | 0.776 | 0.672 | 0.658 |
| RDST | supervised ref. | 0.711 | 0.634 | 0.590 |

What it means:
- The best learned embedding (MantisV2, 0.510) beats the best classical baseline (SAX-BM25, 0.489) by 0.021. DTW-I (0.480) is within 0.03. The authors' test finds no significant difference. So the answer to "do learned representations beat classical baselines" is: by about 0.02 NDCG@10, not significant.
- All label-free methods are roughly 0.25 to 0.30 above random and 0.27 to 0.37 below the supervised classifier. Most of the gap is closed only by using labels.
- Under 20% pollution the supervised reference drops a lot (MR-Hydra 0.776 to 0.658) and their system comes within 0.04 of it.

**Table 2 (p. 8), LLM methods on the CHARM pool, NDCG@10.**
- CHARM base 0.486. Reranked: Toto-1.0-QA 0.493, ChatTS 0.475, Claude 0.496, Claude+TSAD 0.492.
- Meaning: the best LLM gain is +0.010. GPC on the same pool gives +0.070 (0.556, Table 13). LLMs had the same candidate labels and still did not use them well (they were told not to).
- No-retrieval classification: 0.159, 0.169, 0.180, 0.184. These are **below** the random floor of Table 1 (0.189) and below Majority (0.246). The text says "near the random floor" (p. 9). The no-retrieval score uses a different scoring rule (class confidence spread over corpus items, p. 23), so it is not the same quantity as the rerank scores.
- No variance, no repeated runs, no cost or token counts.

**Table 8 (p. 29), full metric grid at 0%.**
- HR@10 for label-free retrievers is high: SAX-BM25 0.897, CHARM 0.897, TiRex 0.905, MantisV2 0.878, DTW-I 0.857. Even Random has HR@10 0.699.
- Meaning: with 10 to 337 relevant items per query (Table 3), "at least one hit in the top 10" is easy. HR@10 has a high chance floor here. P@1 is the harder number: 0.55 to 0.58 for the best label-free methods, 0.759 for MR-Hydra.
- Cross-dataset standard deviation of NDCG@10 is 0.11 to 0.20, which is 5 to 10 times the gaps between the top methods. CHARM has the smallest (0.11).

**Table 9 (p. 29), capped vs full corpus (embedders only).**
- CHARM 0.486 to 0.437; CHARM+NR 0.523 to 0.442; Chronos-2 0.471 to 0.437; MantisV2 0.510 to 0.447; TiRex 0.483 to 0.434.
- Meaning: on full corpora all embedders collapse to 0.434 to 0.447. The NR gain almost vanishes (+0.037 capped becomes +0.005 full). Classical methods, rerankers and the full system were **not** run at full scale. The abstract says the reranking gain "holds ... at full corpus scale" (p. 1). I found no table that shows GPC at full corpus scale.

**Table 10 (p. 30), NR vs Euclidean.**
- CHARM 0.486 to 0.523; MantisV2 0.510 to 0.555; Chronos-2 0.471 to 0.474; TiRex 0.483 to 0.481.
- Drop from 0% to 20% pollution: about -0.05 with ED, about -0.02 to -0.03 with NR.
- Meaning: NR is worth +0.04 on two embedders and nothing on the other two. Its clear value is under pollution.

**Table 11 (p. 30), fusion leg x mode.** DTW-I with RRF is best in every block. CHARM 0.486 to 0.536; CHARM+NR 0.523 to 0.575; MantisV2+NR 0.555 to 0.590. Fusion is worth +0.035 to +0.05.

**Tables 12 and 14 (p. 31).** The grids are in the extracted text but the two tables are interleaved line by line. Values I could align with other tables are used; the rest are in "To verify".

**Table 13 (p. 31), rerankers at 0%.**

| Pool | Base | +GPC | +MajVote | +QPurity | +PRF | +Purity |
| --- | --- | --- | --- | --- | --- | --- |
| CHARM | 0.486 | 0.556 | 0.538 | 0.511 | 0.455 | 0.386 |
| CHARM+NR | 0.523 | 0.608 | 0.612 | 0.558 | 0.528 | 0.461 |
| DTW-I | 0.480 | 0.573 | 0.525 | 0.500 | 0.483 | 0.342 |
| MantisV2 | 0.510 | 0.604 | 0.571 | 0.528 | 0.501 | 0.445 |
| MantisV2+NR | 0.555 | 0.645 | 0.616 | 0.562 | 0.511 | 0.489 |
| Chronos-2+NR | 0.474 | 0.582 | 0.545 | 0.512 | 0.463 | 0.432 |
| TiRex | 0.483 | 0.528 | 0.517 | 0.485 | 0.463 | 0.394 |
| TiRex+NR | 0.481 | 0.541 | 0.568 | 0.518 | 0.445 | 0.426 |

- GPC adds +0.045 to +0.108. A plain majority vote over neighbour labels gets most of that and beats GPC on two pools. So the "Gaussian process" part matters less than "use neighbour labels".

**Table 15 (p. 32), fusion + GPC.** CHARM+NR|DTW-I: 0.575 fused, 0.687 / 0.640 / 0.619 with GPC. MantisV2+NR|DTW-I: 0.590 fused, 0.665 / 0.641 / 0.604. CHARM|DTW-I: 0.536, 0.631 / 0.582 / 0.535. MantisV2|DTW-I: 0.532, 0.609 / 0.564 / 0.552.

**Per-dataset tables: what GPC reranking really does (Tables 24, 25, 29, 32, 37, 52; pp. 36-50).**
- For GPC and MajVote rows, P@1 = P@5 = P@10 = HR@1 = HR@5 = HR@10 = NDCG@K on almost every dataset. Example CHARM+GPC on RCAEval: 0.540 in every column (Table 32, p. 40).
- Meaning: the reranker predicts one class for the query and puts that class on top. Each query is all-or-nothing. The "retrieval" score is the accuracy of a k-nearest-neighbour style classifier.
- Effect on hit rate, macro at 0%:
  - CHARM: HR@10 0.897 base (p. 36) vs 0.561 with GPC (p. 40). NDCG@10 0.486 vs 0.556.
  - CHARM+NR: HR@10 0.897 (p. 37) vs 0.609 (p. 43). NDCG@10 0.520 vs 0.608.
  - MantisV2+NR: HR@10 0.909 (p. 39) vs 0.684 (p. 50). NDCG@10 0.555 vs 0.645.
- So the reranker raises NDCG@10 by about 0.09 and **lowers HR@10 by about 0.23 to 0.34**. Before reranking about 10% of queries had no relevant item in the top 10. After reranking 32% to 44% have none. The main text reports only NDCG@10 and never mentions this.
- macro-F1 also drops for CHARM: 0.481 base vs 0.445 with GPC (pp. 36, 40).

**RCAEval rows (the microservice dataset), NDCG@10 at 0%.**
- Random 0.204 (p. 32), Majority 0.200 (p. 33). 5 balanced classes, so chance is 0.20.
- SBD-D 0.373 (p. 34), DTW-I 0.297 (p. 34), DTW-D 0.280 (p. 35), SAX-BM25 0.673 (p. 35), SFA-BM25 0.555 (p. 36).
- CHARM 0.498 (p. 36), CHARM+NR 0.481 (p. 37), Chronos-2 0.475 (p. 37), MantisV2 0.335 (p. 38), TiRex 0.480 (p. 39).
- CHARM+GPC 0.540 (p. 40), CHARM+NR+GPC 0.640 (p. 43), MantisV2+NR+GPC 0.438 (p. 50).
- MR-Hydra 0.805 (p. 60), RDST 0.860 (p. 61).
- Meaning: on microservice telemetry the **symbolic BM25 baseline beats every foundation model** by 0.17 or more, and matches or beats the label-aware reranked embedders. A classifier trained on labels is far ahead (0.86). The best overall embedder (MantisV2) is one of the worst here.
- Several Purity/QPurity rows on RCAEval are exactly 0.200 or have P@1 = 0.000 (e.g. Table 44, p. 46), i.e. they collapse to one class.

**Figures.** Figures 1-7 are not in the extracted text. Captions only: Fig. 1 radar of per-dataset NDCG@10 (p. 2); Fig. 2 example where the right retrieval looks different and the wrong one looks similar (p. 4); Fig. 3 NR vs non-NR under pollution (p. 9); Fig. 4 GPC arrows per base retriever (p. 9); Fig. 5-6 example fault signatures (pp. 18-19); Fig. 7 accuracy vs wall-clock time and per-dataset box plots (p. 26).

## Key findings to cite (with page numbers)

- Relevance is same non-normal fault type; binary; multi-target (Eq. 1, p. 4).
- 12 datasets, 4 to 94 fault classes, 1 to 664 channels, imbalance up to 342:1 (p. 4; Table 3, p. 17).
- Label-free retrievers span NDCG@10 0.328 to 0.510 at 0% pollution; best embedder MantisV2 0.510, best classical SAX-BM25 0.489, DTW-I 0.480 (Table 1, p. 8).
- Top four label-free methods are statistically indistinguishable (p. 7).
- Supervised reference: MR-Hydra 0.776, RDST 0.711 (Table 1, p. 8).
- NR scoring: CHARM 0.486 to 0.523, MantisV2 0.510 to 0.555; pollution drop about halved (Table 10, p. 30).
- GPC reranking: +0.045 to +0.108 NDCG@10 on every pool (Table 13, p. 31).
- LLM reranking of CHARM top-20: 0.475 to 0.496 vs base 0.486 (Table 2, p. 8).
- LLM no-retrieval fault classification: 0.159 to 0.184 (Table 2, p. 8).
- Best system 0.687 / 0.640 / 0.619 (p. 9; Table 15, p. 32).
- Full corpus: embedders fall to 0.434 to 0.447 (Table 9, p. 29).
- Macro HR@10 falls from 0.897 to 0.561 when GPC reranks the CHARM pool (Tables 24 and 32, pp. 36, 40).
- RCAEval: SAX-BM25 0.673 vs CHARM 0.498 vs MantisV2 0.335; RDST 0.860 (pp. 35, 36, 38, 61).

## Quotable sentences

> "defines relevance by shared fault or event type rather than signal shape, so that visually different traces of the same fault count as relevant while similar-looking traces of different faults do not" (p. 1)

> "pretrained representations offer no statistically detectable advantage over strong classical and symbolic baselines for search alone" (p. 1)

> "The central challenge is that diagnostic relevance is not equivalent to signal similarity." (p. 2)

> "downstream prediction or end-to-end performance alone cannot isolate retrieval quality, since it depends both on which cases are retrieved and on how those cases are subsequently used" (p. 2)

> "A retrieved historical case can serve as the entry point to its associated metadata and unstructured records, providing richer context for diagnosis." (p. 2)

> "12 datasets are too few to serve as a reliable blocking unit for hypothesis testing" (p. 7)

> "retrieval is what makes the language model useful, its reasoning over the raw series adds little, while a small amount of label information at rerank time adds the most" (p. 9)

> "Our evaluation is bounded by the original labeling fidelity and categorization granularity of the source repositories, which may occasionally obscure subtle cascading failures or multi-fault interactions" (p. 10)

(Spaces in quotes are restored; the extraction dropped many spaces. Check wording against the PDF before quoting.)

## Methodology weaknesses and things glossed over

- **Relevance is coarse.** Same fault type only. On RCAEval that means 5 classes and 140 relevant items per query out of 700 (Table 3, p. 17). Two incidents with the same fault type on different services count as a match. Root-cause service, cause and fix play no role. This is far from "the past incident that helps me fix this one".
- **No downstream link.** The paper argues that retrieval must be scored alone (p. 2) and then never tests whether better retrieval gives better diagnosis. The only downstream-like number is macro-F1 of the induced fault-type classification. The LLM "no retrieval" baseline is the closest thing and it is scored with a different rule.
- **The headline reranker turns retrieval into classification.** GPC and MajVote give all-or-nothing rankings. NDCG@10 rises while HR@10 falls by 0.23 to 0.34 (pp. 36-50). The paper says it reports three metrics because a method can win on one and lose on another (p. 7), but the main text shows only NDCG@10. With HR@10 as the headline, the conclusion "label-aware reranking is the only addition that reliably helps" (p. 9) would flip.
- **"A few neighbor labels" understates supervision.** The label-aware rerankers read true labels of corpus candidates. The corpus is fully labelled, so this is k-NN classification on the embedding. MajVote does nearly as well as GPC (Table 13).
- **Not time-ordered.** Corpus = train split, queries = test split, grouped but not ordered in time (p. 5). A real incident memory only holds the past. Future-to-past leakage is possible.
- **Possible window leakage on two datasets.** The text says the split unit "is always coarser than a window" (p. 17). Table 4 lists "random hold-out" for CTSR and "shuffled split" for TelecomTS (p. 18). If windows overlap or come from the same recording, near-duplicates can sit on both sides. The window stride used for segmentation is not stated.
- **RCAEval split is by service x fault** (p. 18). Good for leakage. But the paper gives no detail on the RCAEval subset, the 429 channels, or the fault names.
- **Channel-independent mean pooling.** Every embedder encodes channels one by one and averages (p. 21). With 429 or 664 channels, a fault that touches a few channels is averaged away. The abstract scopes the null result to this interface (p. 1), but the conclusion drops the caveat (p. 9). It is a finding about this interface, not about foundation models in general.
- **Small and uneven query sets.** 18 queries for DAMADICS, 25 for ROAD, 28 for HAI, 50 for RCAEval (Table 3). One query is 2 to 5.6 points of P@1. No confidence intervals per dataset.
- **Single seed, single run.** "All splits use a fixed seed" (p. 5). No seed variance. LLM rerankers run once; Claude at default temperature (p. 25).
- **Significance test has little power and is not shown.** n = 12 blocks. No mean ranks, critical difference or p-values in the text. "No statistically detectable advantage" may be a power problem. The authors half admit it (p. 7).
- **Macro average over very different domains.** ECG, robots, CAN bus, oil wells and one microservice set are averaged. Per-dataset ranks flip (MantisV2 is best overall and near the bottom on RCAEval and MIT-BIH, p. 38).
- **Hyperparameters tuned on the test benchmark.** The NR k sweep, the fusion leg and the fusion mode were picked on the same 12 datasets (pp. 21, 30). No held-out datasets.
- **Scale claim is not backed for the full system.** Full-corpus results exist only for five embedder variants (Table 9). GPC, fusion and classical methods were not run at scale. NR's gain shrinks to +0.005 there.
- **Number mismatches.**
  - Table 18 is titled "ED" but is identical, cell by cell, to Table 24 "CHARM" (pp. 33, 36). Raw Euclidean distance is described as a base retriever (p. 5) but has no row in Table 1 or Table 8. Raw-ED results seem missing or mislabelled.
  - Table 1 vs per-dataset macros differ slightly: DTW-I 0.414 / 0.395 (p. 8) vs 0.418 / 0.398 (p. 34); SAX-BM25 0.457 / 0.431 vs 0.461 / 0.435 (p. 35); SFA-BM25 0.386 / 0.376 vs 0.389 / 0.379 (p. 36).
  - CHARM+NR: 0.523 / 0.511 / 0.502 in Table 10 (p. 30) vs 0.520 / 0.515 / 0.490 in Table 25 (p. 37).
- **The "+0.18" is against a weaker baseline than the paper's own best.** 0.687 - 0.510 (MantisV2) = 0.177. The paper calls MantisV2+NR (0.555) "the strongest single base retriever" (p. 8). Against that the gain is 0.132.
- **"All 12 datasets" claim is not checkable.** No per-dataset table for any fused system (p. 32).
- **LLM reranker setup is weak.** Top-20 pool only, 20 highest-variance channels only, labels shown but the model told to ignore them (p. 27). Not a fair test of "LLMs provide almost no benefit" (p. 10). No cost or latency numbers.
- **Conflict of interest not discussed.** CHARM is the authors' own model (p. 12) and is in the winning system, though MantisV2+NR+GPC (0.645) beats CHARM+NR+GPC (0.608) without fusion (Table 13).
- **macro-F1 for retrievers is undefined.** It is defined only for the supervised classifiers (p. 22) but reported for every method.
- **No licenses listed, no real-vs-injected column, no time period** for any dataset.
- **Corpus cap** of about 1000 windows is tiny next to a real incident history.

## Open questions the paper leaves

- Does better retrieval of same-fault-type windows improve downstream diagnosis or RCA accuracy? — Yes, this is our framing (a). They explicitly leave it out.
- When does a retrieved case hurt? Their GPC result hints at it: when the neighbour vote is wrong, the whole top-10 is wrong (HR@10 0.56). — We can measure "harm from confidently wrong memory" on RCA.
- Does the null result for learned embeddings hold with cross-channel encoders, or with fine-grained relevance (same root-cause service, same fix)? — We can test a finer relevance level on RCAEval-style data.
- What happens when the memory is text (tickets) and the query is telemetry? — Not touched. This is exactly ARISE.
- Does the result hold under a time-ordered memory? — We can report time-ordered splits.
- Which metric should be the headline when relevance is a coarse class with hundreds of relevant items? — Good material for framing (b).
- Would LLM rerankers help if allowed to use the labels or the incident text? — We can test with ticket text.
- Is a fully supervised fault-type classifier simply the better tool when labels exist (0.776 vs 0.687)? — Same question applies to our triage labels.

## How we can use it

- **Related-work sentence (draft):** "READ-Bench (Pastrana et al., {year}) is the closest benchmark to our task. It retrieves past telemetry windows for a query window across 12 datasets and counts a hit when both share a fault type. It contains no incident text and does not measure downstream diagnosis. Under that setup, pretrained time-series embeddings were not significantly better than DTW or symbolic BM25, and only label-aware reranking gave large gains. Our work differs in three ways: the memory is resolved tickets (text), the query is multi-modal telemetry, and we measure the effect of retrieved incidents on RCA accuracy."
- **Method to borrow:**
  - Corpus pollution levels (0 / 10 / 20% easy negatives) as a robustness axis. It matches our distractor-robustness sub-claim.
  - Random and Majority floors next to every metric.
  - Friedman + Nemenyi across datasets, with the honest note about low power.
  - Normal-residual scoring: subtract the "expected if normal" embedding. Cheap to try on our telemetry-window embeddings.
  - RRF of an embedding leg with a classical leg (we already do this).
  - Reporting P@K, HR@K, NDCG@K together, and actually showing all of them.
- **Compare with our results:**
  - Their RCAEval numbers (SAX-BM25 0.673, CHARM 0.498, RDST 0.860 NDCG@10) are reference points if we run telemetry-to-telemetry retrieval on RCAEval. Not comparable with our Hit@5 on tickets: different relevance, different corpus.
  - Their HR@10 is inflated by 10 to 337 relevant items per query. Our ticket retrieval has few relevant items per query, so our Hit@k is a harder number. Say this when a reviewer compares.
- **Weakness or reviewer comment of ours it helps fix:**
  - **N.1 (novelty):** shows the open space. The nearest benchmark stops at same-fault-type telemetry matching, with no tickets and no downstream RCA. Telemetry-to-ticket retrieval plus an extrinsic RCA evaluation is not covered.
  - **R1.5 (comparison with incident-level systems):** gives us named telemetry-retrieval baselines (DTW-I, SAX-BM25, frozen FM embedding + NR, neighbour-label rerank) and a benchmark to cite as the incident-level retrieval reference.
  - **R1.3 / R2.8 (real vs synthetic telemetry):** partial help only. Their one microservice dataset (RCAEval) is itself fault injection, and they do not discuss real vs injected. It shows the field's public telemetry benchmarks are in the same position as ours. It does not give us real production telemetry.
  - Also useful for framing (b): the NDCG-vs-hit-rate flip and the coarse relevance definition are concrete validity problems in how incident retrieval is evaluated.

**How our telemetry-to-ticket retrieval differs (short list):**

| Aspect | READ-Bench | ARISE (ours) |
| --- | --- | --- |
| Query | one telemetry window (metrics-like series) | telemetry window with logs, metrics, traces features |
| Memory item | another telemetry window | a resolved Jira ticket (text) |
| Modality gap | none (series to series) | cross-modal (telemetry to text) |
| Relevance | same fault-type label | ticket that matches the incident / root cause |
| Relevant items per query | 10 to 337 | few |
| Time order | not enforced | can be enforced |
| Downstream | none | RCA with and without retrieved incidents |
| Text | none used | core |

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- RCAEval and Exathlon are system telemetry. On RCAEval a cheap symbolic bag-of-words over metric shapes (SAX-BM25, 0.673) beats every time-series foundation model (best 0.498). For matching a new performance anomaly with past ones from metric or trace-derived series, start with cheap symbolic or DTW baselines before any learned embedding.
- Normal-residual scoring is a "difference from baseline" idea. It is the same logic as comparing a trace or metric window with a known-good run before matching it with past regressions.
- LLMs reading raw numeric series plus plots did almost nothing as rerankers (+0.010) and were near chance as zero-shot fault classifiers (Table 2, p. 8). This supports giving LLM agents derived features or tool outputs (for example summarised perf / eBPF signals) and not raw series.
- The paper's planned next step is an agentic multi-turn environment that inspects telemetry windows and documentation (p. 10). That is close to LLM-agent trace analysis, but nothing is built yet.
- No kernel tracing, no logs, no distributed traces are used. Only numeric multivariate series.

## To verify

- arXiv number (hint from search: 2609.32123) and year (hint: 2026). Neither is printed in the extracted text; only "Arxiv Preprint" (p. 1). Check the PDF first page / arXiv listing.
- Whether a venue exists (none stated).
- Pages 50-61 (Tables 52-73): I read every table caption, every macro row, every RCAEval row and all non-table lines. I did not read the other 11 datasets' rows on those pages line by line. Pages 1-49 were read in full.
- Tables 12 and 14 (p. 31): the two grids are interleaved in the extracted text. I used only values that match Tables 13, 15 and the per-dataset macros. Check the full grids in the PDF.
- Table 1 (p. 8): bold / underline marks are lost. The Majority 20% value reads "0.1668" in the text; I take it as 0.166 followed by the page number 8 (Table 17 gives 0.167, p. 33).
- Table 18 "ED" equals Table 24 "CHARM" exactly. Confirm in the PDF whether this is the paper's own duplication or an extraction mix-up.
- Figures 1-7: content not recoverable. In particular Figure 1 (per-dataset radar, basis for "improves on all 12 datasets") and Figure 7a (runtime) need the PDF.
- Which datasets belong to which of the "five diagnostic domains": only shown in Figure 1.
- RCAEval details: which subset (RE1/RE2/RE3), which system, the 5 fault names, and whether logs/traces are used. Not in this paper; check Pham et al. (2025).
- Exathlon system description and real-vs-injected status of each dataset: not in this paper; check each source.
- Licenses of the 12 datasets: not listed; check the Hugging Face dataset card.
- "Claude Sonnet 5 (1M-context)" is the model name as printed (p. 25).
- Exact wording of all quotes (extraction dropped spaces).
- The abstract's claim that the rerank gain holds "at full corpus scale": I found no table with GPC on the full corpus. Check the PDF for a figure or table I could not see.
