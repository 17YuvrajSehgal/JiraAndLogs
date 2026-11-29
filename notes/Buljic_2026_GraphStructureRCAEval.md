# Does graph structure help RCA on RCAEval, and what RCAEval really measures (Buljić)

## Citation

- **APA:** Buljić, I. (2026). *Does graph structure earn its place in microservice root-cause analysis? A controlled study on RCAEval, and what the benchmark was really measuring*. Preprint. {arXiv id and DOI: to verify, see "To verify"}
- **In-text:** (Buljić, 2026)
- **PDF:** `referenced-research-papers/Buljic_2026_GraphStructureRCAEval.pdf`
- **Version:** preprint, single author, no venue named anywhere in the text. The paper calls itself a "preprint" (p. 16, "preprint.tex"). Not peer reviewed as far as the text shows. The layout looks like Springer LNCS but no conference is named. Page numbers here are the preprint's own (1-17).
- **Cite key:** buljic2026graphstructure

```bibtex
@misc{buljic2026graphstructure,
  author  = {Bulji{\'c}, Imad},
  title   = {Does Graph Structure Earn Its Place in Microservice Root-Cause Analysis? A Controlled Study on {RCAEval}, and What the Benchmark Was Really Measuring},
  year    = {2026},
  howpublished = {Preprint},
  eprint  = {},
  doi     = {},
  note    = {Author affiliation: Polytechnic Faculty, University of Zenica. arXiv id and DOI to verify.}
}
```

## Why it matters for our paper (2–4 lines)

It shows that RCAEval RE1 has a strong shortcut: only five services per system are ever injected, so a ranker that reads no telemetry gets Avg@5 0.488 and puts the culprit in the top five 99.7% of the time (p. 7). Any study on RCAEval, including a retrieval-memory study, must report this prior as the floor, or the "gain" may be the benchmark's own prior. It also reports a silent data defect (250 of 375 RE1 cases load as zero telemetry with a naive column lookup, p. 4). We use it in the method section (controls and splits), in threats to validity, and in a benchmark-validity framing (b).

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical controlled study + benchmark audit + exploratory model + checklist |
| Data source | RCAEval RE1 (Zenodo 14590730, MIT licence), 375 fault injections; RCAEval RE2 Sock Shop, 90 cases (p. 4) |
| Scope (country, system, domain) | Online Boutique, Sock Shop, Train Ticket (RE1); Sock Shop only (RE2). Microservice root-cause service localization from metrics |
| Period | Not stated. BARO reference code accessed 2026-09-16 (p. 17) |
| Sample size (N, unit) | 375 RE1 cases; 6 disjoint stratified folds in-distribution; 3 held-out systems cross-system; 90 RE2 cases (pp. 4-5) |
| Main method | Three learned arms (GNN, same GNN minus neighbour term, flat MLP) under one matched training protocol; telemetry-blind "culprit prior" ranker; max-deviation heuristic; BARO reproduction; PSC-GRCA model that splits the score into prior + evidence + graph residual |
| Evaluation (metric, baseline) | AC@k and Avg@5 (mean of AC@1..AC@5); paired Wilcoxon over folds; bootstrap 95% intervals at fold level. Baselines: random, culprit prior, max-deviation heuristic, BARO |
| Main finding (one line, with number) | Graph term adds +0.005 Avg@5 (p = 0.313); a no-telemetry prior scores Avg@5 0.488 vs random 0.137 in-distribution and falls to 0.192 across systems (p. 6) |

## Section-by-section notes

### Abstract (pp. 1-2)

- Question: recent papers say a flat model matches GNN pipelines for microservice RCA. Those papers compare whole pipelines, so they cannot say if the graph is useless or only redundant. This paper changes only one term, `W_neigh · (Â h)`, between graph arms (p. 1).
- Result: no reliable graph effect across "two RCAEval benchmarks, two topology sources and four regimes". In-distribution the graph model leads the flat model by 0.003 Avg@5, p = 0.844, n = 6 disjoint folds (p. 1).
- Audit finding 1: RCAEval injects faults into only five services per system while 12-70 services appear in telemetry. A ranker reading no telemetry puts the true culprit in the top five on 99.7% of held-out incidents and scores Avg@5 0.488. Uniform random is 0.137. The prior falls to 0.192 across systems (p. 1).
- Audit finding 2: a non-uniform column schema "silently zeroes telemetry for most RE1 cases" (p. 1).
- BARO (RCAEval's own reference baseline) reproduced. On the one system with a clean schema it is within 0.004 of the author's naive heuristic (p. 1).
- New model PSC-GRCA: 0.915 Avg@5 in-distribution vs 0.864 MLP and 0.862 no-neighbour control, Wilcoxon p = 0.03125 (the smallest p possible at n = 6). Transfer: 0.747 vs 0.671 for MLP. Ablations: prior-only 0.488, prior-free 0.850, graph residual alone 0.800. So the gain comes from the prior, not from the graph (p. 1).
- The prior-swap penalty is exactly zero in this architecture. It is a guard, not the mechanism (pp. 1-2).
- Author calls the results exploratory: three systems, one architecture family, one prior feature (p. 2).
- Ends with a twelve-item checklist, taken from sixty-two defects recorded during the work (p. 2).

### 1. Introduction (pp. 2-3)

- Three prior results motivate the paper: a topology-agnostic MLP matched GNN-based multimodal diagnosis on five datasets; a graph-free method reached 68% Top-1 on RCAEval's 735 failures; a propagation-aware re-evaluation dropped eleven state-of-the-art models to 0.21 average Top@1 (p. 2, refs [1-3]).
- Problem with those: they compare systems, not representations. Encoder, features, training budget and preprocessing all change at once (p. 2).
- Design: three learned arms (p. 2).
  - `gnn`: graph encoder.
  - `gnn_no_neigh`: same encoder with the neighbour term and its parameters removed. Depth, residual backbone, width, head and optimiser identical.
  - `mlp`: a conventional flat scorer.
- Only gnn vs gnn_no_neigh differs by exactly one term. gnn vs mlp also differs by 5.8x in parameter count and four layers of depth (p. 2). The author says the literature often reports the second contrast and calls it the first.
- Contributions (p. 3): (1) controlled isolation of graph access, no reliable effect; (2) benchmark-audit findings: the 0.488 prior that collapses to 0.192, the schema that zeroes telemetry for most RE1 cases, what BARO shows through that lens; (3) twelve-item checklist plus PSC-GRCA, presented as "an exploratory attribution instrument rather than a performance contribution".

### 2. Related Work (pp. 3-4)

- Graph methods: MicroEGRCL, CHASE, Eadro, LEMMA-RCA dataset, RCAEval with BARO (p. 3).
- The paper does not propose another encoder. It asks if the graph term helps when all else is fixed (p. 3).
- Evaluation practice: Demšar (non-parametric tests, do not reuse the test set), Dietterich (paired tests), Bouthillier et al. (variance from data sampling, init, hyperparameters), Henderson et al. (seeds can invert a ranking), Sculley et al., Agarwal et al. (interval estimates at small n) (pp. 3-4). The fold design and paired testing follow this line.

### 3. Experimental Setup (pp. 4-5)

- **Data.** RE1: 375 fault injections across Online Boutique, Sock Shop, Train Ticket. RE2 Sock Shop: 90 cases with `pod-node-*.csv`, the real Kubernetes placement, so co-location is exact (p. 4).
- **Task and metrics.** Rank the system's services so the injected one is as high as possible. AC@k and Avg@5 = (1/5) Σ AC@k for k = 1..5, as the benchmark defines them (p. 4).
- **Schema trap (the silent data defect).** RE1's column schema is not uniform. Online Boutique exposes `{svc}_latency` / `_load`. Delay and loss cases expose `latency-50`, `latency-90`, `workload`. Sock Shop and Train Ticket expose raw cAdvisor counters. "A single literal lookup silently returns nothing for 250 of 375 cases, yielding zero-filled telemetry and empty graphs while appearing to work. Any reimplementation meets this." (p. 4). Meaning: a loader written for one naming style runs without error on two thirds of RE1 but feeds the model zeros. This is a loader/schema hazard, not corrupted files.
- **Matched protocol.** Hidden width 64, dropout 0.2, same two-layer head, AdamW with same learning rate and weight decay, gradient clipping 1.0, 15% validation split, early stopping patience 20 (p. 4).
- **Folds.** Six disjoint folds stratified by (system, fault type), each case in exactly one fold. An earlier version drew an independent 70/30 resample per seed. Any two such "folds" shared 32% of test cases and 69% of train cases. That gave a significant-looking result that the real partition reduced to noise (p. 4). Cross-system folds are the three held-out systems.
- **Statistics.** Paired Wilcoxon signed-rank over per-fold values, bootstrap intervals. Repeated measurements of one fold are averaged before testing. At n = 3 (cross-system) no p below 0.25 is reachable, so testing there is underpowered by construction. At n = 6 the minimum two-sided p is 0.03125 (p. 5). Per-fold values are reported next to aggregates.
- Figure 1 (p. 5): diagram of the isolation. Caption only; the two arms differ by the single bolded term.

### 4. Localization: Structure Has No Reliable Effect (pp. 5-6)

- Graph model leads by 0.003 Avg@5 in-distribution and trails by 0.058 cross-system. Neither is significant (p = 0.844 at n = 6; p = 0.25 at n = 3) (p. 5).
- Decomposition in-distribution (p. 6):
  - gnn − gnn_no_neigh (message passing alone): +0.005, p = 0.313.
  - gnn_no_neigh − mlp (depth and capacity alone): −0.001, p = 1.000.
  - gnn − mlp (both): +0.003, p = 0.844.
  - Per-fold gnn − mlp: [+0.022, +0.013, +0.001, −0.003, −0.012, −0.001]. Signs go both ways.
- "A resample is not a partition": the earlier overlapping-resample analysis gave a clean significant result that vanished under the true six-fold partition (p. 6).
- Cross-system the decomposition points the other way: structure term +0.101, capacity term −0.159, both p = 0.25. The author declines to claim it. The plain MLP beats the full graph model cross-system. "A structure term that buys back a deficit its own architecture introduced is evidence of entanglement, not of structure helping." (p. 6).

### 5. What the Benchmark Was Really Measuring (pp. 6-8)

**5.1 A telemetry-blind ranker scores 0.488 (pp. 6-7)**

- RCAEval injects faults into a small fixed subset of services: "five per system on RE1, against 12, 23 and 70 services actually emitting telemetry, and five of fifteen on RE2" (p. 6).
- The prior ranker "knows only which service names were injected during training, and never touches a feature vector" (p. 6).
- In-distribution: Avg@5 0.488, AC@5 0.997. On 99.7% of held-out incidents the true culprit is in the top five "from a predictor that cannot see the incident" (p. 7).
- "That, not uniform-random 0.137, is the honest in-distribution floor on this benchmark. Read against it, the best learned arm's margin is 0.379, not 0.730." (p. 7). So about half of the apparent gain over random (0.867 − 0.137 = 0.730) is already given by the prior (0.488 − 0.137 = 0.351).
- Author's position: this is "a property of the benchmark rather than a bug in it", because an injection campaign must choose targets, but "it conditions every Avg@5 ever reported on RE1" (p. 7).

**5.2 A candidate mechanism for the transfer collapse (pp. 7-8)**

- Cross-system the prior falls to Avg@5 0.192, per held-out system 0.560 / 0.016 / 0.000, "because service names do not transfer" (p. 7). The paper does not say which system gets which value.
- Drops under transfer: prior −0.296, MLP −0.193, GNN −0.254, max-deviation heuristic 0.000 (0.797 → 0.797) (p. 7).
- Hypothesis: part of what learned models learn in-distribution is which services the benchmark injects into. The learned models' drops sit between the prior's and the heuristic's, closer to the prior (p. 8).
- The author is clear this is "a hypothesis, not a measurement". The decomposition bounds the memorisation part, it does not measure it, and n = 3 cannot separate the parts (p. 8).
- **Hygiene note (second, smaller data issue).** On Sock Shop and Train Ticket the service list built from column names includes node-exporter targets (for example `192-168-15-8-9100`) next to real services. This inflates ranking difficulty, not the prior (p. 8). Meaning: the candidate list has non-service entries, so AC@k on those systems is computed over a longer list than the real service count.

### 6. A Prior-Separated Decomposition (PSC-GRCA) (pp. 8-11)

- Motivation: a single high score does not tell whether the model reads the prior or the incident (p. 8).
- Score: s_i = p_i + e_i + r_i. p = system prior from training-time distribution of injected services; e = telemetry evidence from the service's own feature vector; r = graph residual from a two-layer relational encoder over the induced adjacency (p. 8, Eq. 1).
- Centred residual: r has zero mean over the candidate set, so it cannot absorb a constant offset (p. 8, Eq. 2).
- Prior-swap penalty (Eq. 3, p. 9): asks e + r to be the same when the prior is permuted. Because e and r take no prior input and the passes are deterministic, the penalty is exactly zero and gives no gradient. Kept only as a guard. Weight 0.05 when enabled.
- Protocol: same six folds and three held-out systems; AdamW lr 1e-3, weight decay 1e-5, clipping 1.0, patience 20, max 200 epochs. One model trained per fold on the full score. Ablation arms are scoring-time selections of one term of the same trained model, not separate training runs (p. 9).
- In-distribution (pp. 9-10): full 0.915 vs MLP 0.864 and no-neighbour 0.862; positive in every fold; Wilcoxon p = 0.03125. Prior-free 0.850 (below the flat baseline). Prior-only 0.488. Graph-only 0.800, adds nothing on top of evidence-only 0.853. The author reads this as "evidence that a learned model can exploit the benchmark prior", not that graph structure is needed (p. 10).
- Cross-system (p. 10): full 0.747 vs MLP 0.671. Prior-free also 0.747. Reason: the prior is a training-frequency count over service names, and "on 374 of the 375 held-out cases every candidate carries a zero count". A constant term cannot change a ranking. Prior-only 0.079 only measures the tie order of numpy argsort, not prior knowledge.
- Checks (p. 10): no-swap arm scores 0.747 cross-system; eight independent stratified seeds span 0.914 to 0.928 (mean 0.921).
- "What this is not" (pp. 10-11): exploratory; arms describe which term the fitted model uses, not what training without it would give. An earlier PSC run labelled RE2 was in fact scored on RE1 folds; the author withdraws it and makes no PSC claim on RE2.

### 7. What a Published Baseline Reveals About the Schema (pp. 11-12)

- BARO taken from the RCAEval authors' repository, scored on the same cases, folds and metric (p. 11).
- Table 3 (p. 11): Online Boutique BARO 0.880 vs max-deviation 0.877; Sock Shop 0.557 vs 0.888; Train Ticket 0.277 vs 0.627; overall 0.571 vs 0.797.
- The two methods score differently: BARO fits a RobustScaler (median, IQR) on the pre-fault window and ranks raw columns by the max signed transformed sample. The heuristic uses mean/std z-score of the post-fault window mean, absolute value, clipped, max over four curated metric families aggregated to services (p. 11).
- The harness supplies the injection time, so BARO's online change-point detection is not used. Only the scoring stage is compared (p. 11).
- The gap on Sock Shop and Train Ticket is "a schema effect, not a quality one". BARO ranks hundreds to over a thousand raw cAdvisor counters, so any one spiking counter lifts a service. BARO's 0.571 should be read as "BARO under our column-to-service mapping, without dataset-specific column selection" (p. 12).
- Raw frame widths: Online Boutique 51-60 columns, Sock Shop 421-439, Train Ticket 1180-1446 (p. 11).

### 8. RE2: A Real Topology Does Not Change the Answer (p. 12)

- RE1 ships no dependency graph, so the graph is induced from correlation. RE2 gives real Kubernetes co-location. Four of six RE2 fault types are resource contention that spreads through a shared machine (p. 12).
- Fully observed, all arms are near ceiling. AC@1: MLP 0.978, no-neighbour 0.967, induced graph 0.970, real co-location 0.963. No pairwise difference near significance at n = 3 (p. 12). Meaning: RE2 Sock Shop is too easy to separate methods.
- Blind-spot regime: the faulty pod stops exporting telemetry. A single-seed pilot supported a graph advantage; full replication did not. At 100% masking: no-neighbour control 0.104, induced graph 0.056, real co-location graph 0.000. Only aggregate point estimates were kept, so no significance claim (p. 12).
- At partial masking, learned arms sit above the naive heuristic; at 100% masking the heuristic and real-topology arm fall to zero (p. 12).

### 9. A Checklist for Graph-versus-Flat Ablation Studies (pp. 12-14)

Twelve checks from sixty-two recorded defects. About half of the failures "produced numbers that looked plausible rather than obviously wrong" (p. 12).

1. Audit label leakage at the task level, not the feature level. An early graph encoded its own ground truth (p. 13).
2. Assert that message passing reaches the scored nodes. No inverse relations meant the fault node got zero messages; this looks the same as a clean negative result (p. 13).
3. Same training protocol for every compared model, checked. A control with a double sigmoid and 50 fixed epochs vs the graph's 200 with early stopping; fixing it reversed the headline (p. 13).
4. Never let an oracle answer the question it is meant to test (p. 13).
5. Significance over independent folds, never repeated measurements. Recording a deterministic baseline once per seed inflated n from 3 to 9 and produced p = 0.0117 (p. 13).
6. Treat every single-run result as a pilot (p. 14).
7. Verify the verification tooling with a negative control every time it changes. Caught twice (p. 14).
8. Never accept a between-arms verdict without a real test (p. 14).
9. Generate every figure from evidence files; deterministic build (p. 14).
10. Write the decision rule down before seeing the result (p. 14).
11. A resample is not a partition. Folds sharing 32% of test cases gave p = 0.031 for an effect a true partition puts at p = 0.844 (p. 14).
12. Check that every baseline and control can vary its output. A "compatibility oracle" gave the same output for all 375 incidents; an ablation gave one output for the whole test set; both were reported as independent controls and were bit-for-bit identical (p. 14).

### 10. Limitations (pp. 14-15)

- One published baseline (BARO, metric-only, training-free). The graph-based methods the paper argues with are not reproduced (p. 14).
- One architecture family: GraphSAGE-style aggregator with one edge type (p. 14).
- Cross-system transfer is three folds (p. 14).
- RE2 is one system, 90 cases (p. 14).
- Blind-spot regime is simulated; real telemetry loss correlates with the fault (p. 14).
- PSC-GRCA is exploratory; arms are scoring evaluations of one trained model; no PSC claim on RE2 (pp. 14-15).
- Some studies pair each fold with a single model initialisation, so fold identity and initialisation are aliased. The author says this adds noise but no bias (p. 15).

### 11. Conclusion and follow-up (pp. 15-16)

- No reliable graph effect under matched protocol. What separates arms is whether the model is learned at all, and which hard condition is tested (p. 15).
- "Half of the in-distribution Avg@5 on RCAEval RE1 is obtainable by a ranker that reads no telemetry, because the injection campaign targets five services per system and the metric is Avg@5." (p. 15).
- Follow-up: a second architecture family, a second prior feature, a larger set of held-out systems so transfer can be tested and not only estimated (p. 16).
- Artifact: code, seed manifests, sixty-two-entry defect register, scripts, and a checker that validates the preprint's numbers against manifests. "Public artifact release is separate from this preprint." (p. 16). So the artifact is not shown to be public in this text.

### References (pp. 16-17)

16 references. Most relevant for us: [1] Gao et al. 2025 (arXiv 2501.02766), [2] Pham 2026 "Graph-Free Root Cause Analysis" (arXiv 2601.21359), [3] Fang et al. 2025 (arXiv 2510.04711, we have notes as Fang_2026), [4] RCAEval (WWW Companion 2025, arXiv 2412.17015), [5] BARO (FSE 2024). No appendix.

## Tables and figures explained

**Table 1 (p. 6). RE1 localization, Avg@5 with 95% bootstrap intervals at the fold level.**

| Method | In-distribution | Cross-system | Drop |
| --- | --- | --- | --- |
| Random | 0.137 [0.125, 0.148] | 0.146 [0.044, 0.260] | n/a |
| Culprit prior (no telemetry) | 0.488 [0.469, 0.504] | 0.192 [0.000, 0.560] | −0.296 |
| Max-deviation heuristic | 0.797 [0.781, 0.813] | 0.797 [0.627, 0.888] | +0.000 |
| MLP (no graph) | 0.864 [0.848, 0.880] | 0.671 [0.609, 0.706] | −0.193 |
| Same encoder, − neighbour term | 0.862 [0.847, 0.881] | 0.512 [0.308, 0.692] | −0.350 |
| Graph encoder (gnn) | 0.867 [0.852, 0.882] | 0.613 [0.459, 0.695] | −0.254 |

What it means:
- The prior is 3.6 times random in-distribution (0.488 vs 0.137) without reading any telemetry. Its interval [0.469, 0.504] is tight, so this is stable across folds.
- The three learned arms are within 0.005 of each other in-distribution, and their intervals overlap almost fully. The benchmark cannot separate them.
- A one-line heuristic (0.797) is only about 0.07 below the learned models in-distribution and beats all of them cross-system (0.797 vs 0.671 best learned). So "learning" on RE1 buys about 0.07 in-distribution and costs 0.13-0.29 under transfer.
- Cross-system intervals are very wide (prior: 0.000 to 0.560) because n = 3 systems. The cross-system mean 0.192 is driven by one system at 0.560; the other two are 0.016 and 0.000 (p. 7).
- The "Drop" column is the cleanest signal of memorised benchmark knowledge: prior −0.296, learned −0.19 to −0.35, heuristic 0.

**Contrast table (p. 6, unnumbered).** Message passing alone +0.005 (p = 0.313); depth and capacity alone −0.001 (p = 1.000); both +0.003 (p = 0.844). These are effects of a few thousandths on a 0-1 scale. Not different from zero.

**Table 2 (p. 9). PSC-GRCA ablations, Avg@5.**

| Arm | Stratified | Cross-system |
| --- | --- | --- |
| Full (p+e+r) | 0.915 | 0.747 |
| Prior-free (e+r) | 0.850 | 0.747 |
| Prior-only (p) | 0.488 | 0.079 |
| Evidence-only (e) | 0.853 | 0.673 |
| Graph-only (r) | 0.800 | 0.692 |

What it means:
- In-distribution, removing the prior at scoring time costs 0.065 (0.915 → 0.850). That is more than the whole lead over the MLP (0.915 − 0.864 = 0.051). So the model's advantage is the benchmark prior.
- Cross-system, the prior adds exactly nothing (0.747 = 0.747) because the service names are unseen and the prior is a constant.
- Prior-only cross-system 0.079 is below random (0.146 in Table 1). The author explains it is only the tie-break order (p. 10). It is not a meaningful score.
- Note the cross-system prior here (0.079) is not the same number as the Table 1 culprit prior (0.192). They are two different implementations of "prior" (a standalone ranker vs one head of PSC-GRCA with a tie convention). The paper says the 0.079 is "consistent with" the collapse, it does not reconcile the two values.
- No intervals or per-fold values are given in this table.

**Table 3 (p. 11). BARO vs max-deviation heuristic per system (Avg@5).** Online Boutique 0.880 vs 0.877 (51 columns, curated RED metrics); Sock Shop 0.557 vs 0.888 (438 columns, raw cAdvisor); Train Ticket 0.277 vs 0.627 (1242 columns, raw cAdvisor); overall 0.571 vs 0.797. Meaning: on the clean-schema system the two agree. On the raw-counter systems BARO loses 0.33-0.35, which the author attributes to the lack of per-service metric curation, not to BARO being a bad method. So a baseline's score on RE1 depends strongly on how columns are mapped to services.

**Figure 1 (p. 5).** Diagram of the isolation design. Content not recoverable from the text; caption only.

**Figure 2 (p. 7).** Sixteen matched contrasts on one axis; squares = graph vs same encoder minus neighbour term, diamonds = graph vs flat MLP. Caption says signs go in both directions and nothing survives as a structure effect. The bottom four rows are aggregate only. Plotted values not recoverable.

**Figure 3 (p. 13).** Panel A: transfer, heuristic loses nothing while learned models lose 0.193 and 0.254. Panel B: blind spot, ordering reverses; aggregate only, no significance claim. Plotted values not recoverable.

## Key findings to cite (with page numbers)

- RCAEval RE1 injects faults into five services per system, while 12, 23 and 70 services emit telemetry; RE2 injects into five of fifteen (p. 6).
- A ranker that reads no telemetry, only training-time injected service names, scores Avg@5 0.488 and AC@5 0.997 in-distribution on RE1; uniform random is 0.137 (pp. 6-7; Table 1).
- Measured against the prior, the best learned arm's margin is 0.379, not 0.730 (p. 7).
- The prior falls to Avg@5 0.192 cross-system (0.560 / 0.016 / 0.000 per held-out system) (p. 7).
- Transfer drops: prior −0.296, MLP −0.193, GNN −0.254, max-deviation heuristic 0.000 (p. 7; Table 1).
- A single literal column lookup silently returns nothing for 250 of 375 RE1 cases, giving zero-filled telemetry and empty graphs (p. 4).
- Service lists derived from column names on Sock Shop and Train Ticket include node-exporter targets (p. 8).
- Message passing alone moves Avg@5 by +0.005 (p = 0.313); GNN vs MLP +0.003 (p = 0.844, n = 6) (p. 6).
- A max-deviation heuristic scores 0.797 both in-distribution and cross-system, beating MLP (0.671) and GNN (0.613) cross-system (Table 1, p. 6).
- PSC-GRCA: full 0.915, prior-free 0.850, prior-only 0.488, evidence-only 0.853, graph-only 0.800 in-distribution (Table 2, p. 9).
- BARO overall 0.571 vs heuristic 0.797 on RE1; equal on Online Boutique (0.880 vs 0.877) (Table 3, p. 11).
- Overlapping resampled "folds" (32% shared test cases, 69% shared train cases) produced p = 0.031 for an effect that a true partition puts at p = 0.844 (pp. 4, 14).
- Recording a deterministic baseline once per seed inflated n from 3 to 9 and produced p = 0.0117 (p. 13).
- RE2 Sock Shop fully observed is near ceiling: AC@1 0.963-0.978 for all arms (p. 12).

## Quotable sentences

The extracted text has no spaces between words; spaces below are restored by hand. Check wording against the PDF before quoting.

> "a ranker reading no telemetry at all places the true culprit in the top five on 99.7% of held-out incidents, scoring Avg@5 0.488. That prior, not the uniform-random 0.137, is the honest in-distribution floor" (p. 1)

> "A single literal lookup silently returns nothing for 250 of 375 cases, yielding zero-filled telemetry and empty graphs while appearing to work. Any reimplementation meets this." (p. 4)

> "A fault-injection campaign has to choose targets, so this is a property of the benchmark rather than a bug in it, but it conditions every Avg@5 ever reported on RE1." (p. 7)

> "A significance test is only as strong as the partition beneath it." (p. 6)

> "Part of what they learn in-distribution may be which services this benchmark injects into, a component that largely stops paying on an unseen system." (p. 8)

> "None of these are facts about graph neural networks; all of them condition what a number on this benchmark means." (p. 15)

## Methodology weaknesses and things glossed over

- Single-author preprint, no venue, no peer review visible. The artifact is said to exist but "public artifact release is separate from this preprint" (p. 16). So the 0.488 and the 250/375 numbers cannot be checked from the paper alone.
- The prior ranker is not fully specified. It "knows only which service names were injected during training" (p. 6), but the paper does not say how it orders the five names (by frequency? what tie rule?). This matters: if the culprit were uniformly placed among five known names, Avg@5 would be 0.6 (my calculation: mean of 0.2, 0.4, 0.6, 0.8, 1.0). The reported 0.488 with AC@5 0.997 is lower than that, so the ordering is worse than uniform within the five. The paper does not explain this. The tie-order issue the author admits for PSC prior-only cross-system (p. 10) may also affect this number.
- AC@1 of the prior is not reported. AC@5 0.997 is the dramatic number, but AC@1 is what tells us how much the prior helps a top-1 answer. With five injected services it should be near 0.2, but this is not stated.
- The 250 of 375 zero-filled count is not broken down by system or fault type. The text suggests it is the cases not using the `{svc}_latency/_load` naming, but which cases exactly is not stated.
- The schema issue is a loader hazard, not proof that published RCAEval results are wrong. The paper shows no published work that fell into it. The author's own loader hit it.
- Only RE1 (375 cases) and RE2 Sock Shop (90 cases) are used. RE2 Online Boutique and Train Ticket and all of RE3 are not tested. The intro cites 735 RCAEval failures (p. 2), so about half of the benchmark is outside this audit. The "five of fifteen on RE2" is stated only for the Sock Shop subset used.
- Only metrics are used. RE2 also ships logs and traces (not stated here); the audit says nothing about them.
- "Four regimes" is never listed in one place. From the text they appear to be in-distribution, cross-system, RE2 fully observed and RE2 blind spot.
- Cross-system results rest on n = 3. The author says so, but the abstract still reports 0.747 vs 0.671 for PSC-GRCA.
- PSC-GRCA ablations are scoring-time selections of one trained model. They show which head the fitted model relies on, not what a model trained without the prior would do. The author admits this (p. 10).
- The PSC-GRCA p = 0.03125 is one test among many contrasts; no multiple-comparison correction is mentioned.
- The paper's own history weakens trust: sixty-two defects, a headline that reversed after a protocol fix (p. 13), a withdrawn RE2 result scored on the wrong folds (p. 11), a verification tool that was wrong twice (p. 14). Honest, but it means the remaining numbers also need independent checking.
- The graph on RE1 is induced from correlation because RE1 ships no dependency graph (p. 12). A null result for the graph on RE1 may partly reflect a poor graph. RE2 was meant to close this but is at ceiling.
- BARO was run without its change-point detection stage (p. 11), so this is not a full BARO reproduction.
- The memorisation explanation for the transfer gap is a hypothesis only (p. 8).
- Small inconsistency: the abstract says "within 0.004" for BARO vs heuristic on Online Boutique, while Table 3 shows 0.880 vs 0.877 (a 0.003 gap at three decimals) (pp. 1, 11).

## Open questions the paper leaves

- Does the prior shortcut hold on RE2 Online Boutique / Train Ticket and on RE3? — We can measure it in an afternoon: count distinct injected services per system and run a frequency ranker.
- What is the prior's AC@1 and AC@3? — Same script answers it.
- Does the shortcut carry over to methods that use memory or retrieval of past cases (not studied here at all)? — This is exactly our candidate framing (a). See "How we can use it".
- Do LLM-agent RCA methods on RCAEval also learn or get told the injected service set (through few-shot examples or prompts)? — Not studied. We could test with a name-shuffled variant.
- How much do published RCAEval numbers change when the candidate list is cleaned of node-exporter targets? — Not measured.
- Did any published RCAEval-based paper fall into the zero-fill schema trap? — Not checked by the author.
- Would a leave-one-service-out split (culprit service never seen in training) give a floor between the in-distribution and cross-system ones? — Not tried; the paper only has in-distribution and leave-one-system-out.
- Is the transfer gap really memorisation of the prior? — The author says n = 3 cannot decide. Needs more systems.

## How we can use it

- **Related-work sentence (draft):** "Buljić (2026) reports in a preprint that RCAEval RE1 injects faults into only five services per system, so a ranker that reads no telemetry reaches Avg@5 0.488 against 0.137 for random and places the culprit in the top five for 99.7% of incidents; the same prior falls to 0.192 when the test system is held out. We therefore report a telemetry-blind prior as the floor for every RCAEval result."
- **Method to borrow:**
  - Report a telemetry-blind "culprit prior" baseline next to random. Treat it as the real floor (p. 7).
  - Report both an in-distribution split and a leave-one-system-out split, and show the drop per method (Table 1, p. 6).
  - Use disjoint stratified folds by (system, fault type), never per-seed resamples; average repeated runs of a fold before testing; report per-fold values (pp. 4-5).
  - State the minimum reachable p at the fold count (p. 5).
  - Check that the loader returns non-zero telemetry for every case and every system before trusting any number (p. 4). Remove node-exporter targets from the candidate list (p. 8).
  - Print each baseline's set of distinct predictions to catch constant-output controls (p. 14, item 12).
  - The prior / evidence split idea: score "memory only" and "telemetry only" separately so the source of a gain is visible.
- **Does the shortcut affect a retrieval study where "past incidents" are other cases of the same benchmark? (our inference, the paper does not study retrieval.)** Yes, very likely, and more directly than for a learned model.
  - If memory holds other RE1 cases from the same system, the memory contains exactly the same five culprit services. Any retrieved case from the same system names the right culprit about one time in five by chance. The top-5 retrieved cases will together cover the true culprit most of the time even with a random retriever. A "most frequent culprit in memory" ranker is the same thing as this paper's prior, so it should score near 0.488 Avg@5 and near 0.997 AC@5 with no telemetry matching at all.
  - So "memory helps RCA" on RCAEval can be fully explained by the label prior that memory leaks, not by similarity of the incidents.
  - Controls we should add: (1) a random-retrieval baseline that returns random past cases from the same system; (2) a frequency-only baseline (the prior); (3) a leave-culprit-service-out memory, where all past cases with the same injected service are removed, to test whether memory still helps and to measure when it hurts; (4) a leave-one-system-out memory, where the prior is worth close to nothing (0.192, p. 7); (5) report AC@1, not only top-5 metrics, because with five candidates top-5 is saturated; (6) same-service-different-fault-type and same-fault-type-different-service memory conditions to separate what is retrieved. Items 3, 5 and 6 are our suggestions, not the paper's.
  - This also gives framing (a) a sharp result to aim for: memory "helps" in-distribution mostly through the prior, and may hurt when the true culprit is absent from memory.
- **Compare with our results:** Our Online Boutique and OTel Demo fault-injection datasets have the same design risk. We should count how many distinct services we inject into per app and compute the same prior floor for our own Hit@5 numbers. If our injected set is also small, our Hit@5 has the same inflated floor.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1: supports the benchmark-validity framing (b), and gives framing (a) a concrete control design. But a single-author preprint already found the RCAEval prior, so the prior itself is not our novelty; the retrieval-memory version of the shortcut would be.
  - R1.3, R2.8: evidence that synthetic fault-injection benchmarks carry shortcuts that real incidents may not have. Use it to justify extra controls, and to be honest that public benchmarks do not remove the synthetic-data concern.
  - R3.13: the checklist, disjoint folds, per-fold reporting and number-checker idea are replicability practices we can adopt and cite.
  - R3.1, R3.12 (side benefit): the rule "average repeated runs of one fold before testing" and the n-inflation example (p = 0.0117 from n = 3 counted as 9, p. 13) apply directly to how we treat repeated non-deterministic LLM runs.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- Indirect link. The paper is about metric-based root-cause service ranking on fault-injection benchmarks. It uses cAdvisor container counters and RED metrics (latency, load) (pp. 4, 11). No kernel tracing, no logs, no traces, no LLM agents.
- The useful lesson for trace/metric analysis with agents: a simple max-deviation z-score over four curated metric families (0.797) is as robust as anything learned and transfers across systems with no loss (Table 1, p. 6). Any agent that analyses metrics should be compared against such a heuristic.
- The Table 3 result says metric curation (mapping hundreds of raw cAdvisor counters to a few per-service families) is worth about 0.33 Avg@5 on Sock Shop and 0.35 on Train Ticket (p. 11). For our work this means the feature/column selection step can matter more than the model.
- The blind-spot regime (faulty pod stops exporting telemetry, p. 12) is a realistic failure of observability pipelines. It is simulated here; the author notes real telemetry loss correlates with the fault (p. 14).

## To verify

- arXiv id (hint from search metadata: 2609.27069) and Zenodo DOI (hint: 10.5281/zenodo.22832168). Neither appears in the extracted text. Not recorded in the citation block until checked.
- Year. No date is printed in the extracted text. 2026 is supported by reference [2] (2026) and the access date 2026-09-16 in reference [16] (pp. 16-17), but the exact date is not confirmed.
- Venue. None named. The layout (running heads, "Keywords", reference style) looks like Springer LNCS, which may mean a conference submission. Not confirmed.
- All quotes: the text extraction removed spaces between words, so spacing was restored by hand. Check exact wording, and the author's name spelling (Imad Buljić), in the PDF.
- Figures 1, 2 and 3: only captions were recovered. Plotted values and per-fold points are not available from the text.
- Table 1-3 values were readable, but the contrast table on p. 6 ran columns together (for example "+0.0050.313"). I split them as Avg@5 difference and p-value: +0.005 / 0.313, −0.001 / 1.000, +0.003 / 0.844. These match the prose on pp. 5-6 for the first and third rows. Check the middle row in the PDF.
- Table 3 values also ran together ("0.8800.877", "0.5570.888438columns", "0.2770.6271242columns"). I read them as 0.880 / 0.877 / 51 columns, 0.557 / 0.888 / 438 columns, 0.277 / 0.627 / 1242 columns. The first pair matches the prose (p. 11). Check the other two in the PDF.
- Which held-out system has prior Avg@5 0.560, 0.016 and 0.000 (p. 7): the paper gives the three values without system names.
- Which system has 12, 23 and 70 services (p. 6): the order is not tied to system names in the text.
- Which 250 RE1 cases hit the zero-fill trap (p. 4): no breakdown given.
- The "0.6 if uniform among five" comparison in the weaknesses section and all statements about retrieval memory are our own reasoning, not claims from the paper.
