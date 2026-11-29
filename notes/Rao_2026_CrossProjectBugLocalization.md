# Cross-project bug localization: what works, what doesn't, and why (Rao & Chimalakonda)

## Citation

- **APA:** Rao, A. E., & Chimalakonda, S. ({year: to verify}). What works, what doesn't, and why: An empirical investigation of cross-project bug localization. {venue: to verify. The page footer says only "Preprint submitted to Elsevier"}.
- **In-text:** (Rao & Chimalakonda, {year to verify})
- **PDF:** `referenced-research-papers/Rao_2026_CrossProjectBugLocalization.pdf`
- **Version:** Preprint. Footer on every page: "Rao and Chimalakonda: Preprint submitted to Elsevier" (p. 1). Not peer reviewed as far as the text shows. Page numbers are the preprint's own (1-25) and will change if it is published.
- **Cite key:** rao2026crossproject

```bibtex
@misc{rao2026crossproject,
  author  = {Rao, A Eashaan and Chimalakonda, Sridhar},
  title   = {What Works, What Doesn't, and Why: An Empirical Investigation of Cross-Project Bug Localization},
  year    = {},
  note    = {Preprint submitted to Elsevier. arXiv id, year and target journal: to verify},
  doi     = {}
}
```

Notes on the citation fields:
- Title on page 1 is "What Works, What Doesn't, and Why: An Empirical Investigation of Cross-Project Bug Localization". The running header is "Cross-Project Bug Localization: What Works, What Doesn't, and Why". The search hint used the running-header form. Use the page-1 title.
- Only two authors (A Eashaan Rao, Sridhar Chimalakonda; IIT Tirupati) (p. 1). So in-text is "Rao & Chimalakonda", not "Rao et al.".
- The text contains no arXiv id, no year, no journal name. The arXiv id 2610.17578 and year 2026 from the search hint are not confirmed by the paper text.
- Replication package: https://doi.org/10.5281/zenodo.21560518 (p. 24). This is the data DOI, not the paper DOI.

## Why it matters for our paper (2-4 lines)

It is the closest study to our cold-start sub-question, but in a different mechanism. It asks whether a project with little history of its own is helped or harmed by another project's labelled bugs, and it measures a "negative transfer" rate per pair. The other project's bugs are used as **training data** (they change model weights). They are never **retrieved at inference time** as memory. So it gives us a design pattern (budget-matched baseline, neutral band, harm rate, clustering by target) and a prior that "borrowed history can hurt in 10-30% of pairs", but no direct evidence about retrieved incident memory. Use in related work and in method design.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical study (controlled comparison of three existing models) |
| Data source | SWE-bench (11 projects) and BeetleBox (2 projects: ansible, localstack) (p. 6) |
| Scope (country, system, domain) | 13 open-source Python projects in 4 domains (Data Science/ML, Developer Tools, Systems/Cloud, Applications) (p. 2, Table 3 p. 7) |
| Period | Not stated. No date range for the bug reports is given. |
| Sample size (N, unit) | 63 directed source→target pairs; 122 to 1,356 bug reports per project (p. 6, Table 3 p. 7). Summing Table 3 gives 7,507 bug reports (my sum, the paper does not print a total). 756 pair-level results from 606 training runs (p. 6) |
| Main method | Three rerankers (BLAZE, COOBA, TRANP-CNN) over one shared FAISS top-300 candidate pool, each trained in 4 scenarios (WP-small, WP-large, CP-cold-start, CP-transfer) (pp. 5, 8) |
| Evaluation (metric, baseline) | File-level MRR, MAP, Top-1/5/10 on a held-out 20% of target bugs. Primary baseline: WP-small (about 20% of target labels only) (pp. 8-9) |
| Main finding (one line, with number) | Adding a source project's bugs to 20% target labels helps on average but depends on the model: Cohen's d = 0.95 (TRANP-CNN), 0.49 (BLAZE), 0.27 (COOBA); negative transfer in 9.5% / 30.2% / 30.2% of pairs (Table 7 p. 12; p. 13-14) |

## Section-by-section notes

### Abstract (p. 1)

- Problem: bug localization models need a lot of within-project training data. New or small projects do not have it.
- Cross-project learning (CPL) reuses labelled bugs from mature projects. Earlier CPL papers each test one model, and compare with a within-project baseline that has plenty of data, which a data-poor project cannot reach.
- Design: three models, 63 source→target pairs, 13 Python projects, identical corpora, splits, candidates, baselines.
- Primary baseline is WP-small: about 20% of target labels, the same target-side share that CP-transfer gets.
- Headline numbers: TRANP-CNN d = 0.95, win rate 81.0%, p < 0.001, robust to clustering by target. BLAZE d = 0.49, win rate 60.3%, p = 0.002, **not significant once pairs are clustered by target**. COOBA d = 0.27, p = 0.027, does not survive multiple-comparison correction.
- Negative transfer: 9.5% of TRANP-CNN pairs, 30.2% of BLAZE's and COOBA's.
- Cross-model direction agreement only 44-54%. Gains are positively correlated (rho = 0.24-0.42).
- Conclusion: CPL outcomes depend on the architecture.

### 1. Introduction (pp. 1-2)

- Motivating example: pydata/xarray has only 122 verified bug-to-file mappings. A 20% split gives 24 labelled training examples (p. 1).
- Gap 1: prior CPL papers use within-project comparators trained on most of the target's history. So they show CPL beats "a standard they cannot reach, not whether it beats the limited training they can perform" (p. 1).
- Gap 2: every published CPL paper evaluates one model of its own design. So it is unknown whether the benefit belongs to the cross-project idea or to one model (p. 1).
- They point to cross-project defect prediction, where a 90-study survey found transfer helps in some conditions and hurts in others with no single reliable predictor (Hosseini et al., 2019) (p. 1).
- Contributions box (p. 2): C1 a controlled multi-model evaluation protocol; C2 first systematic comparison of CPL against limited within-project training; C3 negative-transfer rates for three architectures under identical conditions, "the first such rates reported for CPL bug localization" (p. 2).
- Three challenges they name: removing heterogeneity so outcomes can be attributed to architecture; choosing the right baseline; a pair-selection strategy because all pairs would be too costly (p. 2).
- They are careful: the shared protocol supports attributing differences to architecture, "though not by itself establishing the causal mechanism" (p. 2).

### 2. Background and Related Work (pp. 2-3)

- 2.1: IR-based localization (BM25, VSM), then deep models (DNNLOC, BERT-based changeset localization). All within-project approaches assume enough labelled bugs in the target (p. 2).
- 2.2: the four CPL seed papers are TRANP-CNN (Huo et al., 2021), COOBA (Zhu et al., 2020), BL-GAN (Zhu et al., 2023), BLAZE (Chakraborty et al., 2025). None uses several models, a limited baseline, or tests cross-model consistency (p. 3).
- LLM agents (SWE-agent, Agentless) are treated as a different task. Agents pick and patch a short list of files. This study ranks all files and reports Top-K/MRR/MAP. No agent comparison is made (p. 3).
- They admit the corpus overlaps agent benchmarks: 11 of 13 projects come from SWE-bench (p. 3).
- Their literature claim rests on a targeted search (snowballing from 4 seed papers plus keyword queries on ACM DL and IEEE Xplore), not a systematic review. "We may have missed work outside these venues" (p. 3).
- 2.3: transfer learning in SE, mainly cross-project defect prediction. COOBA's theory is domain-adversarial networks (Ganin et al., 2016) (p. 3).
- 2.4: BAAI/bge-code-v1 is the shared first-stage retrieval backbone. BLAZE also uses BGE for reranking. TRANP-CNN and COOBA rerank with their original input representations (learned token embeddings; GloVe-300 with AST graphs) (p. 3).

### 3. Study Design (pp. 4-10)

**3.1 Research questions (pp. 4-5)**
- RQ1: does CPL beat within-project training under label scarcity? Confirmatory, one-sided hypothesis H1: M_CPT > M_WPS for each of 5 metrics, Bonferroni-corrected together (pp. 4-5).
- RQ2: which project-level properties decide success or failure? Exploratory.
- RQ3: how consistent are outcomes across models? Exploratory.
- MRR is the single summary metric used for effect sizes in text, the negative-transfer definition, and RQ2/RQ3 (p. 5).

**3.2 Benchmarked models (pp. 5-6; Tables 1, 2)**
- BLAZE: dual encoder. BGE backbone frozen. Two residual adapters trained with NT-Xent loss. Scores a file by the maximum cosine similarity over its 512-token chunks (MaxSim) (p. 5).
- COOBA: GCN over AST graphs with GloVe-300 node features; BiLSTM for bug reports; gradient reversal layer with a project discriminator. This adversarial part is its CPL mechanism (p. 5).
- TRANP-CNN: CNN reranker on (bug report, candidate file) pairs, kernel sizes 3, 4, 5, margin ranking loss. Embeddings trained from scratch (p. 5).
- BLAZE is adapted from its published design. TRANP-CNN and COOBA had no original code available and were **re-implemented** (p. 5).
- Two deliberate departures from the originals: all three rerank the shared FAISS top-300 pool, and TRANP-CNN uses the BGE tokenizer vocabulary. So absolute scores are not comparable with the original papers (p. 5).
- "Architecture" means a bundle: input representation + ranking mechanism + adaptation mechanism. These co-vary with publication year and with whether the model was adapted or re-implemented. The authors say the attribution to architecture is "only as an interpretation, not a controlled causal claim" (p. 6).
- Training config fixed across all scenarios and pairs (Table 2, p. 6). No hyperparameter search (p. 22).

**3.3 Dataset selection and curation (pp. 6-7; Tables 3, 4)**
- Selection rule: at least 100 unique bug reports with verified ground-truth file mappings, after dropping reports with missing annotations, patches touching more than 10 files, or non-source patches (p. 6).
- This gives 13 projects, "the complete qualifying set" (p. 6).
- Range: 35K-572K LoC; 122-1,356 bug reports (p. 6, Table 3 p. 7).
- Compute: 63 pairs x 4 scenarios x 3 models = 756 pair-level results, from 606 training runs. About five to six months of wall-clock time on NVIDIA L40S GPUs. Python only because adding Java would more than triple the budget (p. 6).
- Domain labels: two annotators agreed on 11 of 13 projects (84.6% raw agreement). Disagreements resolved by the second author (p. 6).
- Pair selection (p. 7, Table 4): all pairs would be 156 directed pairs (1,872 runs). They pick 63:
  - Group A, 30 pairs: all directed pairs among the 6 Data Science/ML projects.
  - Group B, 14 pairs: both directions between jupyterlab and each of the 7 non-DS projects.
  - Group C, 19 pairs: hand-picked cross-domain pairs to fill gaps and to give every target at least three candidate sources.

**3.4 Data preprocessing (pp. 7-8)**
- Bug metadata: {bug_id, bug_text, ground_truth_files, commit_sha} (p. 7).
- **Source files are extracted at each bug report's filing-time commit** (p. 7). So the code snapshot respects time, even though the train/test split does not (see 5.4).
- Embedding: BAAI/bge-code-v1, 1536 dimensions. Files over 512 tokens are split into chunks (512 tokens, 50 overlap) and the chunk embeddings are **averaged** into one file vector (p. 7). All 13 projects take about 6 hours on one L40S (p. 7).

**3.5 Evaluation pipeline (p. 8)**
- Stage 1: FAISS IndexFlatIP, top-K = 300 candidates per bug report. Stage 2: each model reranks.
- If the ground-truth file is not in the top 300, it is lost for all three models.
- Raw FAISS ranking is weak: mean MRR = 0.029 (p. 8, Table 6 p. 11). They blame chunk averaging diluting long files, "an attribution this paper does not test" (p. 8).
- They did not use BM25 for candidates, and they do **not** report classical IR as a zero-label comparator. So the cold-start result is only relative to WP-small, "not the full set of zero-label options, including lexical IR" (p. 8).

**3.6 Training scenarios (pp. 8-9; Table 5)**
- Test set: 20% of target bugs, seed 42, same for all models and scenarios (p. 8).
- WP-small (WPS): about 20% of the target corpus, drawn from the same 80% pool as WP-large. Size ranges from 24 labelled bugs (xarray) to 271 (qiskit). Run once per (model, target), i.e. 13 targets x 3 models, shared by every pair with that target. Single run (p. 8).
- WP-large (WPL): 80% of the target corpus. A ceiling, not a CPL comparator (p. 8).
- CP-cold-start (CPC): 100% of source bugs, zero target labels (p. 8).
- CP-transfer (CPT): 100% of source bugs plus about 20% of target bugs, trained jointly in the same step, not pretrain-then-fine-tune (p. 8).
- BLAZE and TRANP-CNN hold out 20% of their training share for validation and early stopping. So the 24 xarray bugs are the assigned share, and fewer are actually used for weight updates. COOBA uses a fixed epoch budget (p. 8).

**3.7 Evaluation metrics (pp. 8-9)**
- Top-K (K = 1, 5, 10): share of bug reports with at least one ground-truth file in the top K.
- MRR uses the best-ranked ground-truth file. MAP uses the standard multi-relevant definition.
- A report whose ground truth is not retrieved scores 0 on every metric (p. 8).
- 45.6% of bug reports have more than one ground-truth file (p. 9).

**3.8 Domain gap measurement (p. 9)**
- A logistic regression is trained to tell source files from target files using BGE file embeddings. Held-out accuracy is the "domain gap". 0.5 = cannot tell apart, 1.0 = fully separable.
- Across the 63 pairs the scores are packed at the top: min 0.976, median 0.989, max 0.997, mean 0.988, SD 0.006 (p. 9).
- Meaning: the measure has almost no variance. Every pair looks maximally different. The authors say a null correlation with gain is "at least as consistent with too little variance to detect an effect as with domain distance genuinely not mattering" (p. 9).

**3.9 Statistical analysis (pp. 9-10)**
- RQ1: one-sided Wilcoxon signed-rank per metric on the 63 paired (CPT, WPS) values. Effect size is paired Cohen's d_z (mean difference / SD of differences) plus matched-pairs rank-biserial r_rb. They warn d_z is usually larger than an independent-samples d (p. 9).
- Bonferroni threshold alpha/5 = 0.010 within each model's 5 metrics (p. 9).
- Equivalence: TOST with margin delta = 0.05 MRR, sensitivity at 0.02 and 0.10. The margin is "motivated, not derived" (p. 10).
- RQ2: Spearman rho between eight project features and CPT − WPS gain, for three models = 24 tests, "exploratory and uncorrected" (p. 10).
- RQ3: Kendall tau between a heuristic's source ordering and the oracle ordering; Hit@1; % of oracle (p. 10).
- Power: n = 63 gives about 98% power for d = 0.5 at alpha = 0.05; less for d around 0.27 (p. 10).

### 4. Results (pp. 10-19)

**4.1 RQ1 (pp. 10-12)**
- Mean MRR, CPT vs WPS: BLAZE 0.298 vs 0.269 (+0.029, 10.7% relative). TRANP-CNN 0.214 vs 0.165 (+0.049, 29.8% relative). COOBA mean gain +0.018 (12.9% relative) (p. 10).
- Ordering WP-large > CP-transfer > WP-small > CP-cold-start holds for all three models on all five metrics, with one exception (TRANP-CNN Top-1, CPT 0.134 vs WPL 0.132) (p. 10).
- TRANP-CNN CP-transfer is statistically equivalent to WP-large (0.219): TOST within ±0.05 MRR, p < 0.001; also holds at delta = 0.02 (p. 10).
- Practical reading for BLAZE: correct file in top 5 in about 40% of queries (Top-5 = 0.395) vs 35% with WP-small (p. 10).
- Significance (Table 7, p. 12): BLAZE and TRANP-CNN significant on all five metrics after Bonferroni. COOBA: MRR p = 0.027 and MAP p = 0.029 only before correction; no Top-K metric significant (p = 0.07-0.13) (p. 10).
- "Practically beneficial" needs Bonferroni significance on MRR/MAP and d >= 0.5. This is a post hoc criterion, not pre-registered. Only TRANP-CNN meets both (pp. 10-11).
- Win/loss with a strict zero threshold (p. 11):
  - BLAZE: wins median +0.040 MRR (n = 38); losses median −0.017, worst −0.045 (n = 25). 39.7% of pairs below WP-small.
  - TRANP-CNN: wins median +0.057 (n = 51); losses median −0.010, worst −0.040 (n = 12). 19.0% below.
  - COOBA: wins median +0.040 (n = 35); losses median −0.019 (n = 28), worst −0.240. 44.4% below.
- Cold start (pp. 11-12):
  - BLAZE CPC 0.210 vs WPS 0.269, mean difference −0.060 MRR, two-sided Wilcoxon p < 0.001. Not equivalent at ±0.05 (TOST p = 0.86) or ±0.02 (p = 0.999). Only at ±0.10 (p = 0.003). It keeps about 78% of WP-small's MRR.
  - 46.0% of pairs (29/63) reach MRR >= 0.20 in BLAZE cold start (p. 12).
  - COOBA CPC 0.027, about the raw FAISS level of 0.029, only 20% of WP-small's 0.138 (p. 12).
  - TRANP-CNN CPC 0.038 vs WPS 0.165, 23% of WP-small, 1.3x FAISS (p. 12).
  - COOBA and TRANP-CNN reach MRR >= 0.20 in cold start in 0% and 1.6% of pairs (Figure 3 caption, p. 14).

**4.2 RQ2 (pp. 13-16)**
- Target codebase size (Table 8, p. 14): BLAZE gain +0.047 (small), +0.027 (medium), −0.001 (large). COOBA +0.034, +0.009, +0.003. TRANP-CNN +0.070, +0.030, +0.044 (not monotone).
- Caveat: FAISS recall@300 is below 50% for ansible (31.3%), wagtail (34.6%), meson (45.5%), jupyterlab (47.0%). So part of the "large target" drop is the shared retrieval ceiling (p. 13).
- **Negative transfer definition** (p. 13): CP-transfer MRR < WP-small MRR by more than 0.01. |delta| <= 0.01 is "no effect". The ±0.01 band is "a sensitivity threshold, not a noise-calibrated one".
- **Negative transfer rates** (pp. 13-14):
  - TRANP-CNN: 6 of 63 (9.5%). Worst: ansible→prefect (−0.040), numpy→prefect (−0.038), wagtail→docker/compose (−0.021). prefect is target in 3 of 6, docker/compose in 2.
  - BLAZE: 19 of 63 (30.2%). Worst: jupyterlab→localstack (−0.045), numpy→prefect (−0.044), ansible→lightning (−0.041). prefect is the most harmed target (4 of 19).
  - COOBA: 19 of 63 (30.2%). Worst: wagtail→docker/compose (−0.240, largest loss in the study), ipython→docker/compose (−0.086), numpy→lightning (−0.072). jupyterlab is most harmed (3 of 19).
- They warn that recurring targets among losses "should not be read as evidence of a specific mechanism, which we did not test" (p. 14).
- Predictors (Spearman, p. 14):
  - Target bug-report count vs gain: TRANP-CNN rho = −0.65 (p < 0.001); BLAZE rho = −0.56 (p < 0.001). These are the only two of 24 tests that survive Bonferroni.
  - BLAZE, nominal only: target LoC rho = −0.32 (p = 0.010); source→target LoC ratio rho = 0.34 (p = 0.007); target bug-report verbosity rho = 0.26 (p = 0.037).
  - TRANP-CNN: verbosity rho = 0.37 (p = 0.003). But verbosity correlates with target label volume (rho = −0.50), so it is not an independent signal.
  - Domain gap: not significant for any model (BLAZE rho = −0.06, p = 0.62; COOBA −0.10, p = 0.42; TRANP-CNN −0.14, p = 0.26).
  - COOBA: no feature significant. Largest are LoC ratio (rho = 0.22, p = 0.077) and target label volume (rho = −0.22, p = 0.088).
- Domain alignment (Table 9, p. 17; text p. 15): BLAZE within-domain +0.043 MRR, win rate 63.3%; cross-domain +0.016, 42.4%. Cross-domain negative transfer in 13 of 33 BLAZE pairs. COOBA 50.0% vs 42.4%. TRANP-CNN 73.3% vs 69.7%, mean gain +0.066 vs +0.034.
- All within-domain pairs are Data Science/ML, so this contrast "also reflects domain identity, not just alignment" (p. 15).
- Without jupyterlab's Group B pairs, cross-domain win rates become 26.3% (BLAZE), 42.1% (COOBA), 63.2% (TRANP-CNN) (p. 15).
- Direction (p. 16): in 28 symmetric pairs, the smaller-LoC target gains more in 53.6% (TRANP-CNN, p = 0.43), 60.7% (BLAZE, p = 0.17), 75.0% (COOBA, p = 0.006).

**4.3 RQ3 (pp. 16-18)**
- Direction agreement (Table 10, p. 17): BLAZE vs COOBA 44% (rho = 0.240, p = 0.058); BLAZE vs TRANP-CNN 54% (rho = 0.419, p < 0.001); COOBA vs TRANP-CNN 54% (rho = 0.286, p = 0.023).
- Example of disagreement: lightning→xarray gives BLAZE +0.219 MRR and COOBA −0.041 (p. 16).
- Source's own within-project quality (WP-large MRR) vs achieved CP-transfer MRR: BLAZE rho = −0.02 (p = 0.89); TRANP-CNN rho = −0.36 (p = 0.004); COOBA rho = −0.295 (p = 0.019). For TRANP-CNN and COOBA this does not extend to gain over WP-small (rho = −0.03, p = 0.83; rho = −0.14, p = 0.28) (pp. 16-17).
- Source selection heuristics (Table 11, p. 18): no heuristic ranks sources reliably (tau < 0.2 everywhere), yet any choice reaches 74-93% of the oracle, and random choice reaches 78-90%. n = 13 targets only.

**4.4 Illustrative cases (p. 19)**
- Case 1, lightning→xarray: BLAZE cold start 0.384 beats WP-small 0.326 (+0.058) with zero target labels. TRANP-CNN and COOBA cold start collapse (0.009, 0.028).
- Case 2, wagtail→docker/compose: BLAZE +0.016, COOBA −0.240, TRANP-CNN −0.021 on the same pair.
- Case 3, prefect→jupyterlab (target has 200 mappings, about 40 labelled bugs in WP-small): TRANP-CNN CPT 0.371 beats WP-large 0.287 (+0.084). BLAZE 0.203 vs 0.164 (+0.039). COOBA level with its ceiling (0.253 vs 0.257).

### 5. Discussion (pp. 19-23)

**5.1 Practical implications (pp. 19-20)**: six recommendations. Validate CPL per model; expect about 1 in 3 deployments negative for BLAZE and COOBA and 1 in 10 for TRANP-CNN; pick sources by domain, not by heuristics or source quality; a small target holdout is the safest guard; CP-transfer costs more compute than WP-small because it trains on the full source corpus.

**5.2 Architectural interpretation, the "why" (pp. 20-21)**
- Their account: a model that ranks by cosine similarity of pre-trained embeddings (BLAZE) carries cross-project meaning in the representation and needs no target calibration. A model that outputs a learned scalar score (TRANP-CNN, COOBA) is calibrated to the source project and needs target-side examples to recalibrate.
- This explains why BLAZE survives cold start and the other two do not.
- COOBA: the discriminator needs target representations during training. With zero target data it gets none, so features stay tied to the source AST vocabulary (p. 20-21).
- They list two rival explanations they cannot rule out: representation quality (BGE vs GloVe / from-scratch) and model age (p. 20).
- A third rival: BLAZE reranks with the same BGE signal that built the candidate pool, so it re-scores its own retrieval signal. "The two accounts are not separable in this study" (p. 20).
- The whole section is labelled interpretation, "not a controlled result" (p. 21).

**5.3 Implications for CPL research (p. 21)**: low cross-model agreement means a finding from one CPL model did not predict another's on the same pairs. Future CPL evaluations should use a limited baseline, match the target label budget, and report negative-transfer rates and cold-start viability.

**5.4 Threats to validity (pp. 21-23)**
- Shared FAISS ceiling: recall@300 from 31.3% to 100%, median about 70% (p. 21).
- **Single run per scenario.** Seed 42 fixes data splits only. Weight init, data order and GPU kernels are unseeded. Run-to-run variation is not quantified. The ±0.01 band is not calibrated to it (pp. 21-22).
- **Random, not chronological, splits.** "a test bug's training split may include later-filed bugs touching the same file, exposing a fix pattern that would not have existed at deployment time." They did not re-run chronologically (p. 22).
- Input-representation asymmetry between BLAZE and the other two (p. 22).
- Re-implementation fidelity: COOBA's weak profile may reflect their re-implementation or an untuned lambda_adv = 0.1 (p. 22).
- Pre-training leakage: bge-code-v1 very likely saw these popular repositories, which may inflate BLAZE cold start. Proxy check with GitHub stars: |rho| < 0.20 (p. 22).
- Domain labels: raw agreement only, no kappa (p. 22).
- A holdout for validation is itself a data requirement. Rough guide: about two dozen bugs (p. 22).
- External: 13 Python open-source projects only; no LLM-agent comparison (pp. 22-23).
- **Clustering (p. 23):** targets recur 3-12 times (median 3, mean 4.8; jupyterlab 12). Intraclass correlation about 0.39 (between-project variance 0.0013, residual 0.0020). With target as a random intercept, mean CPL gain is significant only for TRANP-CNN (+0.041, p = 0.001), not BLAZE (+0.017, p = 0.18) or COOBA (+0.009, p = 0.47). Wilcoxon on 13 per-target means: TRANP-CNN p = 0.007 (10/13 positive); BLAZE p = 0.27 (7/13); COOBA p = 0.32 (6/13).

### 6. Conclusion (pp. 23-24)

- Repeats the main numbers. Adds: "CPL gain correlates strongly with how few labels the target already has: the least-labeled targets ... benefit the most" (p. 23).
- Future work: an untrained BGE + MaxSim baseline; other languages (Java, Kotlin/Go, cross-language); model-specific source-selection criteria; function- or line-level localization (p. 23).

### Back matter (p. 24)

- Funding: IIT Tirupati. AI-assisted tools were used for wording only.
- Data: Zenodo package with curated bug metadata databases, result CSVs, pipeline, analysis scripts, and the COOBA and TRANP-CNN re-implementations (p. 24).
- No appendix.

## Tables and figures explained

- **Table 1 (p. 6):** the three models, their architecture and CPL mechanism. All use the FAISS top-300 pool.
- **Table 2 (p. 6):** training settings. Note the very different effective batch sizes (8, 16, 192) and stopping rules. Nothing was tuned.
- **Table 3 (p. 7):** the 13 projects with domain, LoC, bug-report count, size class, source benchmark and recall@300. The recall@300 column is the key one. It is the maximum share of test bugs any model can get right. For ansible (31.3%) and wagtail (34.6%) about two thirds of bugs are already lost before reranking. Absolute MRR values on those targets say more about stage 1 than about the models.
- **Table 4 (p. 7):** 30 + 14 + 19 = 63 pairs. The set is designed, not random. 30 of 63 pairs are Data Science to Data Science, and jupyterlab is in 24 of 63 pairs (10 in Group A + 14 in Group B; my count from the group definitions).
- **Table 5 (p. 9):** the four scenarios. WP-small is "1 per target", the other three are "1 per pair". Oddity: WP-large depends only on the target but is listed as run once per pair. This matches the 606-run count (3 x (63 x 3 + 13) = 606, p. 6). It means there are repeated WP-large runs for the same target that could have been used to measure run-to-run noise. The paper does not do this.
- **Table 6 (p. 11):** mean MRR/MAP/Top-K per model and scenario. All values are low in absolute terms: best CP-transfer MRR is 0.298 (BLAZE). WP-large for BLAZE is 0.344. So even the "ceiling" puts the right file near rank 3 on average only in reciprocal terms, and Top-1 is 0.258. The gap CP-transfer closes is small next to the gap that remains to a useful tool. FAISS alone is 0.029 MRR, Top-10 0.072.
- **Table 7 (p. 12):** the main test. Units are MRR points and unadjusted p-values. BLAZE mean gain +0.029 but median +0.016: the mean is pulled up by a few big wins (skew +1.09, Figure 2). COOBA median gain is +0.004, which is practically zero. TRANP-CNN median +0.045 is close to its mean, so its gain is typical, not driven by outliers. Win % here uses a zero threshold, and ties count as non-wins, so COOBA Top-1 shows 44.4% even though wins (28) outnumber losses (24) with 11 ties.
- **Figure 2 (p. 13):** histograms of CPT − WPS gain. Skew +1.09 (BLAZE), +0.67 with SD 0.052 (TRANP-CNN), −0.28 (COOBA, long left tail from the −0.240 case). The figure itself is not in the text extraction; only the caption.
- **Table 8 (p. 14):** gain by target size. TRANP-CNN's absolute MRR drops from 0.280 (small) to 0.049 (large) for WP-small. So on large targets the model is near useless in both conditions, and "+0.044" is a gain from very bad to bad.
- **Figure 3 (p. 14):** BLAZE cold-start MRR by target-LoC quartile and source-bug-count quartile. 9 of 15 filled cells are at or above 0.20. Three of the six failing cells are in the largest-target column. Cell values other than those in the caption cannot be recovered from the text.
- **Figures 4, 5, 6, 7, 8 (pp. 15-18):** violin, correlation, box and scatter plots. Only captions are available. Numbers come from the text and Tables 8-11.
- **Table 9 (p. 17):** gain by within vs cross domain, with the ±0.01 band. The win rate here is not comparable with Table 7's.
- **Table 10 (p. 17):** agreement of 44-54% is across three outcome classes (positive, neutral, negative). The paper does not give the agreement expected by chance. With three classes and unequal class shares, chance agreement could be near 40%, so 44-54% may be only a little above chance. This is my reading, not a number from the paper.
- **Table 11 (p. 18):** Hit@1 of 15-38% with n = 13 targets means 2-5 targets. Differences of one or two targets cannot be told apart, as the caption admits. The useful number is that random source choice gets 78-90% of oracle MRR: which source you pick matters much less than which model and which target you have.

## Key findings to cite (with page numbers)

- Setup: 3 models, 63 directed pairs, 13 Python projects, 4 scenarios, 756 pair-level results from 606 training runs, five to six months of GPU time (pp. 2, 6).
- CP-transfer vs budget-matched WP-small, MRR: TRANP-CNN d = 0.95, win rate 81.0%; BLAZE d = 0.49, 60.3%; COOBA d = 0.27, 55.6% (Table 7, p. 12).
- Negative transfer (CPT below WPS by more than 0.01 MRR): 9.5% (6/63) TRANP-CNN; 30.2% (19/63) BLAZE; 30.2% (19/63) COOBA (pp. 13-14).
- Size of harm: typical loss is small (median −0.010 to −0.019 MRR); worst −0.040 (TRANP-CNN), −0.045 (BLAZE), −0.240 (COOBA) (p. 11).
- Strongest predictor of gain is how few labels the target has: rho = −0.65 (TRANP-CNN), −0.56 (BLAZE). These are the only two of 24 correlations that survive Bonferroni (p. 14).
- Embedding-based domain gap does not predict gain for any model (rho −0.06 to −0.14, all n.s.), but it has almost no variance (SD 0.006) (pp. 9, 14).
- Zero-label cold start: BLAZE keeps about 78% of WP-small MRR (0.210 vs 0.269) and is not equivalent to it; COOBA and TRANP-CNN collapse to 0.027 and 0.038 (pp. 11-12).
- Same pair, different model: direction agreement 44-54% (Table 10, p. 17).
- After clustering by target, only TRANP-CNN's gain stays significant (+0.041, p = 0.001); BLAZE p = 0.18, COOBA p = 0.47; ICC about 0.39 (p. 23).
- Random source choice recovers 78-90% of oracle CP-transfer MRR (Table 11, p. 18).
- Splits are random, not chronological; every scenario is a single run (pp. 21-22).

## Quotable sentences

Note: the text extraction removed spaces between words. I restored the spaces. Check wording against the PDF before quoting.

> "these experiments show that CPL surpasses a standard they cannot reach, not whether it beats the limited training they can perform." (p. 1)

> "We define it as CP-transfer MRR < WP-small MRR by more than 0.01 (|Δ| ≤ 0.01 treated as no-effect). This ±0.01 band is a sensitivity threshold, not a noise-calibrated one" (p. 13)

> "The fewer labeled bugs a target already has, the more it stands to gain from CPL" (p. 14)

> "a practitioner should not assume one model's outcome predicts another's" (p. 16)

> "Splits are drawn at random (seed 42) rather than chronologically, which can leak future information: a test bug's training split may include later-filed bugs touching the same file, exposing a fix pattern that would not have existed at deployment time." (p. 22)

> "Every scenario is reported from a single run because repeating the design is computationally prohibitive" (p. 21)

> "BLAZE's and COOBA's pair-level significance in Table 7 therefore depends on treating pairs sharing a target as independent and should be read as suggestive" (p. 23)

## Methodology weaknesses and things glossed over

- **Single run, no noise estimate.** The negative-transfer label depends on a ±0.01 MRR band, but run-to-run noise is unknown. Test sets are small: 20% of 122 bugs is about 24 test reports for xarray, about 40 for jupyterlab. One test bug moving from rank 1 to rank 2 changes MRR by about 0.02 on xarray, which is already twice the band. So many "negative transfer" labels may be noise. The 9.5% and 30.2% rates have no confidence interval.
- **Evidence of noise inside their own tables.** In Case 2, TRANP-CNN WP-small (0.478) beats WP-large (0.452) on docker/compose (p. 19). Less data beating four times more data from the same pool is most likely run-to-run variation. The paper does not comment on this.
- **Random split, not time order.** Training bugs can be filed after test bugs. This inflates the within-project scenarios (same files fixed later) and may also change the CPT − WPS gap. The authors flag it but did not test it. For any claim about "history helping new bugs" this is a serious limit.
- **Headline claim weakens after clustering.** The abstract's BLAZE result (p = 0.002) is not significant once the 13 targets are treated as clusters (p = 0.18). The honest result is: one of three models shows a robust gain. The paper says this, but only in the threats section and one abstract clause.
- **WP-small reused across pairs.** One WP-small run per (model, target) is the baseline for 3 to 12 pairs. If that one run was lucky or unlucky, all pairs for that target shift together. This is part of why prefect or jupyterlab recur among the losses. The authors warn against reading a mechanism into it (p. 14).
- **"Architecture" is confounded.** Input representation, ranking mechanism, adaptation mechanism, publication year, and adapted-vs-re-implemented all change together. The "why" in Section 5.2 is an interpretation with no ablation.
- **Two of three models are re-implementations with no tuning,** in a pipeline they were not designed for (FAISS top-300 pool). COOBA's poor result may be an implementation or hyperparameter effect. No check against the original papers' numbers was run.
- **Weak shared first stage.** FAISS MRR 0.029 and recall@300 below 50% on four projects. All absolute numbers are capped by this. The cause (chunk averaging) is guessed, not tested. No BM25 comparison.
- **No zero-label baseline other than cross-project.** No BM25, no untrained BGE + MaxSim. So "BLAZE cold start is viable" may simply be "pre-trained BGE with MaxSim is fine", with the source project adding nothing. The authors name this as the most valuable follow-up (p. 22) but did not run it, though it needs no training.
- **Pre-training leakage.** BGE very likely saw these repositories. The star-count proxy is weak evidence.
- **Pair set is hand-designed.** 30 of 63 pairs are DS to DS; jupyterlab is the hub. Within-domain and "Data Science" are the same thing here. Rates such as 30.2% describe this pair set, not a random sample of project pairs.
- **RQ2 is 24 uncorrected correlations.** Only two survive correction. Both are about target label volume, which also defines the size of the WP-small training set. So "few labels predicts gain" partly says that WP-small is weak when it has 24-40 examples, not that the source is especially useful. No multivariate model separates label volume from LoC or verbosity.
- **Domain gap measure has a ceiling effect** (all values 0.976-0.997). It cannot test whether similarity matters.
- **No chance-corrected agreement** for Table 10 or for the domain labels.
- **Only file-level, Python, open source.** No time range for the data is given.
- **No analysis at the bug level.** Everything is per pair. The paper never asks which bug reports are helped or harmed, or why.

## Open questions the paper leaves

- Does the picture hold with chronological splits? — Yes, our study should be chronological by design, and can report the random-vs-chronological gap directly.
- How large is run-to-run noise compared with the ±0.01 band? — Retrieval-based memory with a fixed retriever is deterministic, so we can avoid this problem or measure it cheaply with a few seeds.
- Which individual bug reports are helped or misled by borrowed history, and what do they have in common? — This is exactly the per-query "help or mislead" analysis we plan; the paper has none.
- Does a source project add anything in cold start beyond the pre-trained encoder (untrained BGE + MaxSim baseline)? — We can include a "no memory" baseline and a "pre-trained only" baseline.
- Would retrieving the source project's resolved bugs at inference time (as memory) behave like training on them? — Not addressed at all. This is the gap our cold-start sub-question fills.
- How many own resolved issues does a project need before its own history beats borrowed history? The paper tests only two target budgets (about 20% and 80%) and zero. — A depth curve over own-history size answers this.
- Is there a similarity measure with real variance that predicts help vs harm? — We can test text-level similarity between the new report and the retrieved issue, which is per query, not per project pair.
- Does it hold for LLM-agent localizers? The paper excludes them (p. 3, p. 23). — Our consumers are LLM agents, so yes.

## How we can use it

- **Related-work sentence (draft):** Rao and Chimalakonda (year to verify) trained three bug localization models on another project's labelled bugs and found that this hurt the target, compared with a budget-matched within-project baseline, in 9.5% to 30.2% of 63 project pairs, with only one of three models showing a gain that survived clustering by target. Their borrowed history enters through training, with random splits and single runs. We study history that is retrieved at inference time, in time order, and we analyse help and harm per bug report.
- **Method to borrow:**
  - A budget-matched baseline: compare "with borrowed history" against "with the small own history the project really has", not against a data-rich ceiling.
  - Report a harm rate with a neutral band next to the mean gain and the win rate, and report the size of the worst loss.
  - Cluster by target project (mixed-effects model with target as random intercept, plus a test on per-target means). Their own result shows pair-level tests overstate significance (ICC about 0.39).
  - TOST for any "as good as" claim.
  - Compare any selection heuristic with random selection and with the oracle.
  - Improve on them: calibrate the neutral band to measured noise; use chronological splits; add a zero-memory baseline.
- **Compare with our results:** if we measure cold-start memory (retrieving another project's resolved issues), we can put our harm rate beside their 9.5-30.2% and our "few own issues, more gain" curve beside their rho = −0.65 / −0.56. State clearly that the mechanisms differ.
- **Weakness or reviewer comment of ours it helps fix:** N.1 (novelty). It shows that "when does borrowed history help or hurt" is a live question with a recent study, and that the retrieved-memory, time-ordered, per-query version is not covered. It also supports R3.1 / R3.12 as a cautionary example: a study that admits single runs and unseeded training cannot bound its own harm rate.

**Borrowed training data vs retrieved memory (the difference that matters for us):**
- In this paper the source project's bugs are used once, at training time, to update model weights. At inference the model sees only the new bug report and the target's candidate files. No past issue, from the source or the target, is shown to the model at inference.
- The word "retrieval" in the paper means retrieving candidate **source files** of the target project with FAISS. It does not mean retrieving past bug reports.
- Harm in their setting is a badly calibrated scoring function. It is diffuse: you cannot point to the source bug that caused a wrong ranking.
- Harm in a memory setting is a specific retrieved issue that points to the wrong file. It can be inspected, filtered, or abstained from per query. Their results say nothing about this kind of harm.
- Their target's own history also enters only as training labels (WP-small, WP-large). So there is no "same-project memory" baseline in our sense either. WP-small and WP-large are the within-project baselines, but they are trained models.

**Does any result bear on cold-start memory?** Only indirectly:
- The model that ranks by similarity in a pre-trained embedding space (BLAZE) is the only one that works with zero target labels (78% of WP-small MRR; MRR >= 0.20 in 46.0% of pairs) (pp. 11-12). A retrieval memory is also similarity-based, so this is a weak hint that cross-project similarity signals can carry over. But the untrained-BGE control is missing, so the source project's contribution is not isolated.
- Borrowed history helps most when the target has little of its own (p. 14). This supports asking the cold-start question, and suggests the benefit of borrowed memory should shrink as own history grows.
- Project-level similarity (domain gap) did not predict help or harm, and source choice was low-stakes (pp. 14, 18). If this carries over, choosing "which other project's memory to borrow" by project metadata may not work, and per-query similarity is the better lever. This is a hypothesis for us, not a finding of theirs.
- Their random-split warning (p. 22) describes the exact leak our study must avoid: later-filed issues touching the same file.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

No direct link. The paper uses only bug-report text and source files. It has no telemetry, logs, traces, metrics or performance data, and no LLM agents.

## To verify

- Year, arXiv id (hint: 2610.17578) and target journal. None appear in the extracted text. Only "Preprint submitted to Elsevier" (p. 1).
- Exact title form for the citation: page 1 title vs running header (see Citation notes).
- First author name format: printed as "A Eashaan Rao" (p. 1, p. 24). Check how the author writes it for the bibliography ("Rao, A. E.").
- All quotes: spaces were restored by hand because the extraction joined words. Check against the PDF.
- Figures 1-8 are not in the text. Only captions were read. Figure 3 cell values other than those in the caption, and all plots, are unverified.
- Table 5 lists WP-large as "1 per pair" although it depends only on the target. Check in the PDF and in the Zenodo result CSVs whether WP-large really has 63 runs per model. If yes, those repeats give a free run-to-run noise estimate.
- Table 9 was partly garbled (within and cross rows merged on one line). Values used: BLAZE 30 / +0.043 / 63.3% and 33 / +0.016 / 42.4%; COOBA +0.025 / 50.0% and +0.011 / 42.4%; TRANP-CNN +0.066 / 73.3% and +0.034 / 69.7%. They match the text on p. 15.
- Total bug reports = 7,507 is my own sum of Table 3, not a number in the paper.
- "jupyterlab is in 24 of 63 pairs" and "chance agreement near 40%" are my own estimates, not paper numbers.
- Relative gains printed as 10.7%, 29.8%, 12.9% (p. 10) differ slightly from what the rounded Table 6 means give (10.8%, 29.7%, 13.0%). Likely rounding; quote the paper's values.
- The time period of the bug reports is not stated anywhere.
