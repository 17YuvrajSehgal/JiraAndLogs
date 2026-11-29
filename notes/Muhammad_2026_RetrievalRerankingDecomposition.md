# Where RCA fails: a retrieval-reranking decomposition (DecompRCA)

## Citation

- **APA:** Muhammad, H. M., Pham, L., Barrière, L., Shetty, S., Pulga, L., & Salim, F. D. (2026). Where root cause analysis fails: A retrieval-reranking decomposition. {venue to verify; see "To verify"}.
- **In-text:** (Muhammad et al., 2026)
- **PDF:** `referenced-research-papers/Muhammad_2026_RetrievalRerankingDecomposition.pdf`
- **Version:** Preprint. The page-1 footer reads "40th Conference on Neural Information Processing Systems (NeurIPS 2026). Track on Evaluations and Datasets." (p. 1). This is the NeurIPS style footer; it does not by itself prove acceptance. Page numbers below are from this 33-page PDF (10 pages main text, references pp. 11-14, appendices A-J pp. 15-25, NeurIPS checklist pp. 26-33) and may differ in a proceedings version.
- **Cite key:** muhammad2026decomprca

```bibtex
@misc{muhammad2026decomprca,
  author  = {Muhammad, Hada Melino and Pham, Luan and Barri{\`e}re, Laure and Shetty, Sachin and Pulga, Leonardo and Salim, Flora D.},
  title   = {Where Root Cause Analysis Fails: A Retrieval-Reranking Decomposition},
  year    = {2026},
  eprint  = {},
  note    = {Preprint. PDF footer says NeurIPS 2026 Track on Evaluations and Datasets; acceptance and arXiv id to verify},
  url     = {https://github.com/cruiseresearchgroup/DecompRCA}
}
```

Affiliations: University of New South Wales (Muhammad, Pham, Salim) and Baker Hughes (Barrière, Shetty, Pulga) (p. 1).

## Why it matters for our paper (2-4 lines)

- It is an evaluation paper that splits a top@k RCA score into "was the true cause in the candidate set" and "was it ranked high once there". The same split idea can be reused for our question "does Hit@k of retrieved past incidents explain downstream diagnosis accuracy".
- It does NOT study past-incident memory. "Retrieval" here means picking candidate sensors or services from telemetry. So it does not overlap with framing (a); it is a method neighbour and a related-work cite.
- Its domain-knowledge result (extra text context helps under controlled retrieval, hurts end to end on one dataset) is a close cousin of "context helps or hurts" and gives us a controlled-pool protocol to borrow.
- Use in: related work, method (decomposition + oracle-insertion control), threats.

## At a glance

| Item | Detail |
| --- | --- |
| Type | Empirical evaluation / measurement paper with a small validation pipeline |
| Data source | Four public benchmarks: WADI, SWaT, HVAC (LBNL FDD), RCAEval RE1 (three suites: OB, SS, TT) (p. 6) |
| Scope (country, system, domain) | Industrial cyber-physical systems (water distribution, water treatment, building HVAC) and microservices (Online Boutique, Sock Shop, Train Ticket) |
| Period | Not stated. Datasets are older public sets; web references accessed May 2026 (p. 11) |
| Sample size (N, unit) | Fault scenarios: WADI 14, SWaT 36, HVAC 48, RE1-OB 125, RE1-SS 125, RE1-TT 125 (p. 6). Total 473 |
| Main method | Define Retrieval@K and Rerank@k; audit 9 baselines; build a 3-signal retriever + one-call LLM listwise reranker (gpt-oss-120b) as a "validation instrument" |
| Evaluation (metric, baseline) | top@1/3/5, Avg@5, Retrieval@K (K = 5, 10, 15), Rerank@k. Baselines: BARO, RCD, epsilon-Diagnosis, and CIRCA / PageRank / RandomWalk on PC and FCI graphs (p. 7) |
| Main finding (one line, with number) | With magnitude-only retrieval at K=15 the true cause is in the candidate set 98-100% of the time on microservices but only 35-64% on CPS (p. 2, p. 7); on microservices the remaining error is almost all ranking |

## Section-by-section notes

### Abstract (p. 1)

- Claim: top@k accuracy mixes two different failures. Retrieval failure = the true cause is never in the considered set. Reranking failure = it is considered but ranked too low.
- They audit four benchmarks with this split.
- On CPS, the statistical baseline that scores every sensor "mis-ranks the true cause 79-100% of the time" (p. 1). Graph methods never clearly beat the best statistical baseline.
- On microservices retrieval is "nearly solved (98-100%)" (p. 1).
- Their two-stage pipeline (multi-signal retriever + LLM reranker), one fixed configuration, matches or beats the best baseline top@1 on all six suites, "by up to +12 points" (p. 1).
- With the true cause guaranteed in the pool, and a short system-description document added, the reranker leads the best baseline by +7 to +18 points (p. 1).
- Code: https://github.com/cruiseresearchgroup/DecompRCA (p. 1).

### 1. Introduction (pp. 1-2)

- Benchmarks "pre-package the diagnostic context": known injection time, fixed windows, preprocessing done for the method (p. 1). This quietly assumes the root cause shows itself in the window.
- Microservice fault injection (for example CPU overload) satisfies this by design: the faulty service's own metric jumps far above baseline (p. 1).
- In CPS a fault can act through actuators, setpoints and control loops. The cause can be faulty while its own signal does not rise. The system is detected through the effects (p. 2).
- Every RCA pipeline has two implicit stages: a retriever that makes candidate set C, and a reranker that orders C. Retrieval@K "is a hard ceiling on any downstream ranker, since no reranker can recover a candidate it was never shown" (p. 2).
- A method that never retrieves the cause and one that retrieves but mis-ranks it look the same under top@1, but need different fixes (p. 2).
- Four contributions (p. 2): (1) the decomposition and two metrics; (2) the retrieval gap: magnitude caps Retrieval@15 at 35-64% on CPS vs 98-100% on microservices; (3) separate remedies: multi-signal retriever lifts the ceiling to 63-67%, LLM reranker matches or beats best baseline top@1; (4) design message: anomaly detection and RCA must be designed together.
- They state the pipeline "is meant to validate the decomposition, not to serve as a proposed end system" (p. 2).

### 2. Related Work (pp. 2-4)

- Single-signal scorers (BARO, epsilon-Diagnosis, FaaSRCA, KPIRoot+, MicroHECL, TORAI, PRISM): none builds an explicit candidate set, so top@k merges the two stages (p. 2).
- Pham et al. [20]: most causal-inference RCA methods barely beat random at scale. TraceDiag [21] prunes a 500-node trace to about eleven candidates while keeping 92.9% of true causes, "in effect a Retrieval@11 of 0.929 reported without the matching Rerank@k" (p. 3).
- Causal graph methods (CIRCA, CausalRCA, RUN, CHASE, REASON, RCD, MicroCERCL, Cloud Atlas): the learned graph is itself a retriever. Its nodes are the candidate set (p. 3).
- LLM-based RCA (p. 3): agent systems (D-Bot, RCLAgent, AMER-RCL). "the agent's exploration policy defines a de facto candidate set, but its retrieval coverage is never measured" (p. 3). Logging what the agent looked at would give its Retrieval@K. Post-hoc LLM reasoners: KAT [32] (kernel-trace anomaly detector + fine-tuned 14B analyzer), RC-LLM [33], SpecRCA [34] (drafter + verifier). None reports the two stages separately.
- AMER-RCL [31] ("Agentic memory enhanced recursive reasoning") is cited only as a multi-agent system. The paper does not discuss memory or past incidents at all.
- Listwise LLM reranking from IR (RankGPT [35], FIRST, Rank-R1, Rank-K, AcuRank) is the model for stage 2 (pp. 3-4).
- Benchmarks: PetShop [45] reports that methods strong on one benchmark fail on another. LEMMA-RCA [14] sees worse results on OT data but blames "dataset complexity" (p. 4).

### 3. Problem Formulation (pp. 4-5)

- p metrics. Baseline window X_B (normal), fault window X_F (after detection time t_det). Optional domain-knowledge document D. Output: a ranking (permutation) of all p metrics (pp. 4-5).
- Point made: this setup assumes the window exposes the cause. "Current benchmarks thus evaluate how well a method ranks within a window prepared for it, not whether that window exposes the cause." (p. 5)

### 4. Decomposition of Root Cause Analysis (pp. 5-6)

- Ideal case: with a perfect detector, the root cause m* is the first sensor to turn abnormal. Eq. (1): m* = argmin over sensors of true onset time tau(s_i) (p. 5).
- Real case: we only see detection time t_det(s_i) = tau(s_i) + delta_i, with lag delta_i >= 0 that differs per sensor. Eq. (2): earlier detection does not imply earlier true onset (p. 5). The lag can be unbounded if the cause's own signal never rises (held actuator, loop-compensated sensor bias).
- Prior methods pick a scoring signal phi and implicitly C = top-K(phi) (p. 5).
  - Statistical methods score every sensor, so C = S; retrieval failure is zero by construction, but ranking can be wrong.
  - Graph methods: a missing edge can drop the cause from the graph. Eq. (3): (m*, a) not in E implies m* not in C (p. 5).
- Reranker, Eq. (4): pick argmax over candidates in C of a score F(s_i | X_F, X_B, D) (p. 5).
- Design rule: retrieval should maximize 1[m* in C]; reranking should maximize 1[predicted = m* | m* in C] (p. 6).

### 5. A Two-Stage Remedy (p. 6)

- Stage 1, three retrieval signals (p. 6; exact formulas p. 15):
  - Magnitude: max signed RobustScaler z-score in the fault window, scaler fit on baseline.
  - Earliest onset: first time the value crosses |z| >= 1.5 against baseline mean/std. Sensors that never cross are dropped. Ties keep the data's column order (p. 15).
  - Discrete state change: a discrete sensor (at most 5 unique values) whose mode differs from the baseline mode (p. 15).
  - Budget K split evenly (5+5+5 at K=15), union, deduplicated (p. 15).
- Stage 2: one LLM call per fault. Each candidate is one evidence line: name, z-score, onset offset, before/after means, absolute and relative shift (p. 6, example p. 15). The LLM returns a JSON with reasoning and a ranked list. Optional document D goes in the system prompt.
- Unsupervised, no labels, one configuration for all datasets (p. 6).

### 6. Experimental Setup (pp. 6-7)

- Datasets (p. 6): RCAEval RE1 three suites, n=125 each, scored at service level. WADI n=14, SWaT n=36, HVAC n=48, scored at metric level.
- Baselines (p. 7): BARO, RCD, epsilon-Diagnosis (statistical); CIRCA, PageRank, RandomWalk each on per-scenario PC and FCI graphs. Nine baselines in total.
- LLM: gpt-oss-120b, n=3 runs at T=1.0, mean ± std, same prompt everywhere, K=15 (p. 7).
- **Metrics and the decomposition formula (p. 7):**
  - top@k = 1 if any ground-truth cause is in the first k items, averaged over scenarios. Avg@5 = mean of top@1..top@5.
  - Retrieval@K = fraction of scenarios whose true cause is in candidate set C of size K.
  - Rerank@k = among those scenarios, the fraction where the cause is in the first k.
  - "By construction, top@k = Retrieval@K × Rerank@k, so 1 − Retrieval@K is the retrieval failure and Retrieval@K − top@k the reranking failure." (p. 7)
  - For any method that outputs one ranking: take C = its first K items. Then Retrieval@K = top@K and Rerank@k = top@k / top@K (p. 7).
  - So total error splits additively: 1 − top@k = (1 − Retrieval@K) + (Retrieval@K − top@k).

### 7. Results (pp. 7-10)

**7.1 Retrieval failure (pp. 7-8).**
- Microservices: magnitude alone gives Retrieval@15 of 0.98-1.00. CPS: 0.35-0.64 (p. 7). Meaning: on CPS the true cause is missing from a 15-item list in over a third of faults before any ranking happens.
- "in 43 of these 53 misses the cause's own signal does not rise above its baseline: it switches state, drops, or does not change" (p. 7).
- Extra signals help in a dataset-dependent way. HVAC onset lift 0.354 to 0.646 (+29 pp) "depends on the order of tied onsets and vanishes if they are ranked by deviation size (0.31)" (pp. 7-8). SWaT: state-change gives the biggest lift (0.44 to 0.61 at K=10) (p. 8). WADI: helps at K=5, 10 but not at K=15 (p. 8).
- On microservices, adding signals never helps and often lowers Retrieval@K (p. 8).
- Three regimes from Figure 2 (p. 8): amplitude-suppressed (HVAC, magnitude reaches only 0.60 even at K=50), rank-displaced (WADI, SWaT), magnitude-dominant (RCAEval).

**7.2 Reranking failure (p. 8).**
- Microservices: retrieval failure 0.00-0.09, Rerank@1 0.72-0.90. The bottleneck is ranking.
- CPS: retrieval failure 33-38% of scenarios, and Rerank@1 only 0.24-0.52. Both failures are active.
- BARO scores every sensor (Retrieval = 1 except two unobservable causes), yet top@1 on CPS is at most 0.214. So the cause is not ranked first 79-100% of the time (p. 8).

**7.3 Addressing each failure mode (pp. 8-9).**
- No-DK LLM matches or beats all baselines on top@1, by up to +12 pp on WADI and +9 pp on RE1-TT (p. 8). Margins are narrow on SWaT, HVAC and RE1-SS.
- Graph methods on CPS: top@1 <= 0.214 (p. 9). Graph construction drops the cause in 1/14 WADI, 2/36 SWaT, 12/48 HVAC scenarios (p. 9).
- Even graphs fit on <=15-node pools that contain the cause do not beat the best statistical baseline on CPS (p. 9).
- Global graphs from multi-day normal data: cause is in the graph in 71.4% (WADI) and 86.1% (SWaT) of scenarios but ranked first in at most 21.4% and 8.3% (p. 9).
- Domain knowledge (DK) end to end is "dataset-dependent and non-monotone" (p. 9): HVAC +12.5 pp (0.153 to 0.278); SWaT −6.5 pp; WADI −2.4 pp top@1 (within noise) but +9.5 and +11.9 pp on top@3 and top@5; RE1-OB +1.3, RE1-SS +7.2, RE1-TT +3.2 pp.

**7.4 Controlled comparisons and robustness (pp. 9-10).**
- Same-candidate controls: rank the LLM's exact 15 candidates by each single signal and by Borda fusion. No fixed rule wins everywhere. The rule that wins HVAC (state-change) scores 0.000 on RE1-TT (p. 9). LLM beats or ties every rule on five of six; on HVAC only with DK (0.326 vs 0.250).
- Retrieval-controlled pools: Retrieval@K pinned to 1 by reserving a slot for the true cause; all nine baselines re-run on the same pools. LLM is never worse, one tie (HVAC, 0.188 = RCD) (p. 9). With DK the lead is +6.7 to +18.1 pp (p. 10).
- Pool size effect: on WADI and SWaT the LLM gets worse with all candidates than with K=15 (0.410 to 0.385; 0.229 to 0.210). On HVAC and microservices bigger pools are neutral or helpful (HVAC 0.188 to 0.299, RE1-TT 0.688 to 0.795) (p. 10).
- DK under controlled retrieval raises top@1 on every benchmark (p. 10). On SWaT the benefit is on the 11 scenarios the retriever misses: ranked first 0/33 scenario-runs without DK, 6/33 with. End to end these score zero either way, so only DK's cost on "loud-evidence" scenarios shows (24/72 to 22/72) (p. 10).
- "A component's value can thus be invisible, or even appear negative, under top@k alone." (p. 10)
- Robustness (p. 10): Llama-3.3-70B still beats baselines on microservices, below best baseline on SWaT. De-identifying names shifts top@1 by a few points either way. Shifting t_det by ±1-2 min is fine on microservices; ±5 min costs SWaT retrieval 17-22 pp.

### 8. Conclusion and limitations (p. 10)

- Limitations they list: CPS benchmarks are small and only water and building systems; multi-cause attacks count as solved when any one cause is ranked; SWaT gains need t_det accurate to under 5 minutes; retriever settings were fixed on the same benchmarks; DK is not ingested adaptively; the LLM reranker is nondeterministic.
- Deployment advice: show a short ranked list with per-candidate evidence, keep a human in the loop.
- No separate future-work section.

### Appendix A. Reproducibility (pp. 15-16)

- Exact scorer formulas and thresholds (p. 15). The evidence line does not say which scorer selected the candidate (p. 15).
- Full prompts given (p. 15). The user prompt says candidates are "ranked by deviation from baseline behaviour", but they are actually in retrieval order (magnitude, then onset, then state-change) (p. 16). The prompt is slightly untrue.
- "The prompt was fixed before evaluation and was not iterated against test outcomes." (p. 16)
- Decoding: openai/gpt-oss-120b via Groq, T=1.0, max_tokens=4096, no seed, one call per scenario, n=3 runs. Names outside C are discarded; omitted candidates appended in retrieval order (p. 16).
- DK documents drafted from public system documentation; never name a scenario's root cause; not tuned on test outcomes (p. 16).

### Appendix B. Datasets (p. 16)

- t_det = labeled attack start (WADI, SWaT), injection time (RCAEval), first occupied row of the fault day (HVAC). On WADI, SWaT, RCAEval this means t_det = t_fault, "the best case for any detector" (p. 16).
- Two unobservable causes (WADI attack 13, SWaT attack 4) stay in end-to-end results as misses for everyone; excluded only from the retrieval-controlled analysis (so n = 13 and 35 there) (p. 16).
- WADI/SWaT: 1 Hz, 30-minute baseline before the attack. WADI keeps seven sensor types following LEMMA-RCA (p. 16).
- HVAC: 3 fault types, 4 seasons, 4 levels, 1-minute sampling. Baseline is a different fault-free day, so weather differs. Fault is active from 00:00 and t_det is 07:00, about 7 hours after onset (p. 16).
- RCAEval RE1: 1 s sampling, about 6 minutes each side of injection, service-level scoring per the RCAEval protocol, "which reproduces its reported BARO numbers" (p. 16).

### Appendix C. Baselines (pp. 16-17)

- BARO on the CPS data is "a local maximum-absolute RobustScaler score", not the RCAEval entry point (p. 16).
- RCD and epsilon-Diagnosis via PyRCA; seeded on HVAC, "single unseeded runs elsewhere" (p. 17).
- PC/FCI with causal-learn, alpha=0.05, Fisher-z; up to 10 minutes each side on WADI/SWaT, 5 on RCAEval, 120 on HVAC; constant and near-duplicate columns removed first (p. 17).
- PageRank and RandomWalk rank only graph nodes; a cause missing from the ranking counts as a miss (p. 17).

### Appendix D. Licenses (p. 17)

- WADI/SWaT on request from iTrust; HVAC CC-BY-4.0; RCAEval MIT. DK documents were drafted with Anthropic's Claude (p. 17).

### Appendix E. Full grids (pp. 17-18)

- Figure 2 (saturation curves) and Tables 5-6 (full top@1/3/5/Avg@5). See "Tables and figures explained" and "To verify"; Tables 5-6 are partly garbled in the text extraction.

### Appendix F. HVAC LLM scoring (p. 19)

- HVAC LLM runs were done on retrieval-controlled pools. The retriever finds the cause in 30 of 48 scenarios; in the other 18 it was inserted. End-to-end HVAC rows count those 18 as misses (p. 19).

### Appendix G. Controlled comparisons (pp. 19-20)

- Sanity checks: ordering the candidate lists by magnitude reproduces BARO's published top@1 on all three RCAEval suites (p. 19).
- Inserted cause "replaces the last candidate at a seeded random position" (p. 19).
- **Position bias:** on HVAC the inserted cause is ranked first in 5/27 (no-DK) and 7/27 (with-DK) scenario-runs when it lands in the top five slots, and 0/27 otherwise (p. 19). Counting such hits as misses lowers HVAC no-DK from 0.188 to 0.153 (below RCD's 0.188), HVAC with-DK 0.326 to 0.278, RE1-TT 0.688/0.741 to 0.675/0.725, SWaT with-DK 0.267 to 0.248 (p. 19).
- **Random-pool stress test** (K−1 random non-cause sensors plus the cause): a baseline beats the LLM in three cells: RE1-TT (BARO 0.912 vs 0.885), SWaT (CIRCA-FCI 0.400 vs 0.362), RE1-SS (BARO 0.928 vs 0.744) (p. 19). Reason given: the random pool keeps only one metric of the faulty service, so the LLM has little supporting evidence.

### Appendix H. Robustness: backbone, temperature, memorization, cost (pp. 21-22)

- Second backbone results in Table 12. Not run on HVAC (p. 21).
- Temperature on WADI: top@1 from 0.308 (T=2) to 0.410 (T=1). "Results vary across runs even at T=0" (p. 21).
- De-identification: sensors renamed with a structure-preserving map, DK documents rewritten. Top@1 changes by a few points either way (p. 21).
- Cost: one no-DK call at K=15 used about 0.8k input and 1.2k output tokens including reasoning tokens. Token usage was logged only for the WADI temperature runs (p. 21).

### Appendix I. Detection-timestamp sensitivity (pp. 23-24)

- Shift t_det, recompute Retrieval@15. SWaT loses 17-22 pp at ±5 min. HVAC and WADI changes depend on tie order (p. 23).

### Appendix J. Graph methods under other setups (pp. 24-25)

- Graphs on controlled pools and global graphs from long normal data both fail to help on CPS (p. 24). RE1-TT global graph was not run "to bound compute" (p. 24).
- Hypothesis (not tested): feedback loops, redundant sensors and coupled actuators conflict with DAG-based causal discovery (p. 24).

### NeurIPS checklist (pp. 26-33)

- Compute: everything except the LLM runs on one Apple Silicon MacBook, CPU only, minutes per dataset; FCI on RE1-TT takes about two minutes per fit (p. 29).
- No human subjects, no new datasets (pp. 31-32).
- Error bars are sample standard deviation over n=3 runs (p. 29). No significance tests are reported.

## Tables and figures explained

**Figure 1 (p. 4).** Pipeline diagram: stage 1 retrieves C with three signals, stage 2 LLM reranks with evidence and optional D. Image not recoverable from text; caption only.

**Table 1 (p. 7): Retrieval@K under a shared budget.** Values are fractions of scenarios whose true cause is in the candidate set. "mag" = K magnitude items; "+ons" = K split between magnitude and onset; "+stc" = split over all three. Digits were run together in the extraction; the split below is my reading and agrees with every value quoted in the text.

| Dataset | K=5 mag / +ons / +stc | K=10 mag / +ons / +stc | K=15 mag / +ons / +stc |
| --- | --- | --- | --- |
| WADI (14) | 0.36 / 0.36 / 0.50 | 0.43 / 0.50 / 0.57 | 0.64 / 0.57 / 0.64 |
| SWaT (36) | 0.33 / 0.25 / 0.31 | 0.44 / 0.44 / 0.61 | 0.53 / 0.61 / 0.67 |
| HVAC (48) | 0.21 / 0.06 / 0.25 | 0.27 / 0.56 / 0.54 | 0.35 / 0.65 / 0.63 |
| RE1-OB (125) | 0.98 / 0.95 / 0.94 | 1.00 / 0.98 / 0.96 | 1.00 / 0.99 / 0.98 |
| RE1-SS (125) | 1.00 / 0.99 / 0.96 | 1.00 / 1.00 / 0.99 | 1.00 / 1.00 / 1.00 |
| RE1-TT (125) | 0.91 / 0.83 / 0.74 | 0.98 / 0.91 / 0.90 | 0.98 / 0.98 / 0.91 |

What it means:
- On Online Boutique (one of our datasets) a plain "biggest z-score" list of 5 services already contains the faulty service 98% of the time. Candidate retrieval from telemetry is not the hard part there.
- On CPS even 15 candidates miss the cause in 36-65% of cases with magnitude only.
- The multi-signal retriever makes microservice retrieval slightly worse (RE1-TT at K=15: 0.98 to 0.91). The "one fixed configuration" pays a cost on microservices.
- WADI has 14 scenarios, so one scenario is 7.1 pp. 0.57 vs 0.64 is one scenario.

**Table 2 (p. 8): headroom decomposition, no-DK LLM, K=15.**

| Dataset | BARO top@1 | Retrieval@15 | LLM top@1 | Retrieval failure | Reranking failure | Rerank@1 |
| --- | --- | --- | --- | --- | --- | --- |
| WADI | 0.214 | 0.64 | 0.333 ± 0.082 | 0.36 | 0.31 | 0.52 |
| SWaT | 0.194 | 0.67 | 0.213 ± 0.016 | 0.33 | 0.45 | 0.32 |
| HVAC | 0.000 | 0.63 | 0.153 ± 0.043 | 0.38 | 0.47 | 0.24 |
| RE1-OB | 0.784 | 0.98 | 0.875 ± 0.009 | 0.02 | 0.10 | 0.90 |
| RE1-SS | 0.856 | 1.00 | 0.872 ± 0.024 | 0.00 | 0.13 | 0.87 |
| RE1-TT | 0.560 | 0.91 | 0.653 ± 0.024 | 0.09 | 0.26 | 0.72 |

What it means:
- The three columns on the right always satisfy: retrieval failure + reranking failure + top@1 = 1. For RE1-OB: 0.02 + 0.10 + 0.875 is about 1. So on Online Boutique, 10 of the 12.5 points of error are ranking error, and only 2 are retrieval error.
- On RE1-TT ranking error is 26 points and retrieval error 9. But note the 9 comes from their own multi-signal retriever; magnitude alone at K=15 would give only 2 points of retrieval failure (Table 1).
- On CPS both parts are large (33-38 points retrieval, 31-47 points ranking).
- Rerank@1 is a conditional rate. HVAC 0.24 means: even when the cause is among 15 candidates, the LLM puts it first only one time in four.

**Table 3 (p. 9): end-to-end top@1.**

| Method | WADI | SWaT | HVAC | RE1-OB | RE1-SS | RE1-TT |
| --- | --- | --- | --- | --- | --- | --- |
| BARO | 0.214 | 0.194 | 0.000 | 0.784 | 0.856 | 0.560 |
| RCD | 0.071 | 0.083 | 0.083 | 0.304 | 0.248 | 0.144 |
| epsilon-Diagnosis | 0.000 | 0.028 | 0.146 | 0.072 | 0.232 | 0.008 |
| CIRCA (PC) | 0.214 | 0.083 | 0.062 | 0.536 | 0.632 | 0.320 |
| CIRCA (FCI) | 0.214 | 0.111 | 0.104 | 0.576 | 0.624 | 0.328 |
| PageRank (PC) | 0.000 | 0.028 | 0.021 | 0.112 | 0.136 | 0.008 |
| PageRank (FCI) | 0.071 | 0.000 | 0.000 | 0.096 | 0.184 | 0.048 |
| RandomWalk (PC) | 0.071 | 0.000 | 0.000 | 0.080 | 0.112 | 0.064 |
| RandomWalk (FCI) | 0.000 | 0.000 | 0.000 | 0.112 | 0.144 | 0.072 |
| LLM (no DK) | 0.333 ± 0.082 | 0.213 ± 0.016 | 0.153 ± 0.043 | 0.875 ± 0.009 | 0.872 ± 0.024 | 0.653 ± 0.024 |
| LLM (with DK) | 0.310 ± 0.041 | 0.148 ± 0.016 | 0.278 ± 0.012 | 0.888 ± 0.008 | 0.944 ± 0.008 | 0.685 ± 0.009 |

What it means:
- The "+12 points" headline is WADI: 0.333 vs 0.214. With n=14 this is about 1.7 scenarios, and the LLM std is 0.082 (more than one scenario). This is not a reliable difference.
- SWaT: 0.213 vs 0.194 is under one scenario of 36. HVAC: 0.153 vs 0.146 is a third of a scenario. RE1-SS: 0.872 vs 0.856 is two scenarios of 125, inside the ±0.024 std. Honest reading: clear gains only on RE1-OB (+9 pp) and RE1-TT (+9 pp).
- DK on SWaT drops top@1 from 0.213 to 0.148, below BARO's 0.194. So "matches or exceeds" holds only for the no-DK row.
- HVAC LLM rows are computed from retrieval-controlled runs with the 18 inserted cases counted as misses (p. 9, p. 19).

**Table 4 (p. 10): retrieval-controlled top@1 (true cause in every pool).** BB = best of nine baselines on the same pool. Delta = best LLM column minus BB.

| Group | Retriever pool K=15: BB | LLM no DK | LLM with DK | Delta (pp) | All candidates: BB | LLM no DK | Delta (pp) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| WADI (13) | 0.308 | 0.410 ± 0.044 | 0.436 ± 0.089 | +12.8 | 0.231 | 0.385 ± 0.077 | +15.4 |
| SWaT (35) | 0.200 | 0.229 ± 0.029 | 0.267 ± 0.017 | +6.7 | 0.200 | 0.210 ± 0.017 | +1.0 |
| HVAC | 0.188 | 0.188 ± 0.055 | 0.326 ± 0.012 | +13.9 | 0.146 | 0.299 ± 0.032 | +15.3 |
| RE1-OB | 0.784 | 0.883 ± 0.005 | 0.891 ± 0.012 | +10.7 | 0.784 | 0.896 ± 0.014 | +11.2 |
| RE1-SS | 0.856 | 0.859 ± 0.009 | 0.928 ± 0.000 | +7.2 | 0.856 | 0.877 ± 0.005 | +2.1 |
| RE1-TT | 0.560 | 0.688 ± 0.024 | 0.741 ± 0.009 | +18.1 | 0.560 | 0.795 ± 0.020 | +23.5 |
| Mean | 0.483 | 0.543 | 0.598 | +11.6 | 0.463 | 0.577 | +11.4 |

What it means:
- This is the "oracle retrieval" experiment. Even with a perfect retriever, top@1 on CPS stays at 0.23-0.44. So fixing retrieval alone would not fix CPS RCA.
- Compare SWaT with DK: end to end it hurt (−6.5 pp, Table 3), but with retrieval controlled it helps (0.229 to 0.267). The same component looks harmful or helpful depending on what the retriever delivered. This is the paper's most relevant result for us.
- The Delta column compares LLM-with-DK to baselines that cannot read the DK document. It is not a like-for-like comparison, and the authors say so ("which no baseline can consume", p. 10).
- After the position-bias correction (p. 19) HVAC no-DK falls to 0.153, below RCD's 0.188. So "never worse than any baseline" depends on where the inserted cause lands.

**Tables 5-6 (p. 18): full top@1/3/5/Avg@5 grids.** The extraction merged both tables and the column groups switch order between rows. I recovered only rows that I could cross-check with Table 3 and the text:
- LLM no DK: WADI 0.333 / 0.381 / 0.381 / 0.362; SWaT 0.213 / 0.472 / 0.481 / 0.402; HVAC 0.153 / 0.243 / 0.292 / 0.239; RE1-OB 0.875 / 0.952 / 0.968 / 0.937; RE1-SS 0.872 / 0.989 / 1.000 / 0.964; RE1-TT 0.653 / 0.821 / 0.912 / 0.809 (p. 18).
- LLM with DK: WADI 0.310 / 0.476 / 0.500 / 0.424; SWaT 0.148 / 0.380 / 0.509 / 0.343; HVAC 0.278 / 0.354 / 0.382 / 0.340; RE1-OB 0.888 / 0.960 / 0.976 / 0.946; RE1-SS 0.944 / 0.995 / 1.000 / 0.979; RE1-TT 0.685 / 0.864 / 0.907 / 0.834 (p. 18).
- BARO: WADI 0.214 / 0.357 / 0.357 / 0.314; SWaT 0.194 / 0.306 / 0.417 / 0.306; HVAC 0.000 / 0.021 / 0.062 / 0.025; RE1-OB 0.784 / 0.936 / 0.976 / 0.912; RE1-SS 0.856 / 0.992 / 1.000 / 0.962; RE1-TT 0.560 / 0.856 / 0.952 / 0.810 (p. 18).
- What it means: on RE1-TT, BARO beats the no-DK LLM at top@3 (0.856 vs 0.821) and top@5 (0.952 vs 0.912). The LLM pipeline's top@5 is capped by its own Retrieval@15 of 0.91. On RE1-OB BARO top@5 (0.976) is also above the no-DK LLM (0.968). The "matches or exceeds" claim is a top@1 claim only. Other baseline rows: see "To verify".

**Tables 7-9 (p. 20): same-candidate controls.** Top@1 examples: RE1-OB mag 0.784, onset 0.240, state-change 0.552, Borda 0.464, LLM 0.875. RE1-TT mag 0.560, onset 0.176, state-change 0.000, Borda 0.224, LLM 0.653. HVAC mag 0.000, onset 0.104, state-change 0.250, Borda 0.104, LLM no-DK 0.188, with-DK 0.326. Meaning: a fixed fusion rule is worse than magnitude alone on microservices; the LLM's value is choosing which evidence to trust per case. On WADI, Borda beats the LLM at top@3 and top@5 (0.500 / 0.571 vs 0.381 / 0.381) (p. 20).

**Tables 10-11 (p. 20): all baselines on controlled pools.** Notable: shrinking the pool to 15 with the cause included lifts CIRCA on microservices (RE1-OB CIRCA-FCI 0.576 to 0.720; RE1-TT 0.328 to 0.520), but BARO does not change (0.784, 0.856, 0.560 in both). Meaning: graph methods on microservices are partly limited by pool noise; magnitude scoring is not.

**Table 12 (p. 22): backbone.** Llama-3.3-70B top@1 on controlled pools: WADI 0.308, SWaT 0.171, RE1-OB 0.856, RE1-SS 0.893, RE1-TT 0.597, vs gpt-oss-120b 0.410, 0.229, 0.883, 0.859, 0.688. Meaning: CPS gains depend on the model; microservice gains hold.

**Table 13 (p. 22): temperature on WADI.** top@1: T=0 0.359 ± 0.044; T=1 0.410 ± 0.044; T=2 0.308 ± 0.000. Non-zero std at T=0 means the provider is not deterministic even at zero temperature.

**Table 14 (p. 22): de-identification.** real/no-DK vs anon/no-DK: WADI 0.410 / 0.410; SWaT 0.229 / 0.286; HVAC 0.188 / 0.139; RE1-OB 0.883 / 0.848; RE1-SS 0.859 / 0.877; RE1-TT 0.688 / 0.645. real/with-DK vs anon/anon-DK: WADI 0.436 / 0.487; SWaT 0.267 / 0.286; HVAC 0.326 / 0.375; RE1-OB 0.891 / 0.880; RE1-SS 0.928 / 0.933; RE1-TT 0.741 / 0.731. Meaning: no clear sign that the LLM is recalling the public benchmarks by name. RE1-OB and RE1-TT drop 3.5-4.3 pp without real names, so service names carry some signal.

**Table 15 (p. 24): t_det shift, change in Retrieval@15.** WADI 0.0 / −12.5 pp; SWaT −22.2 / −16.7 pp; HVAC −27.1 / −12.5 pp (−5 min / +5 min). RCAEval <= 3.2 pp at ±1 and ±2 min. The +5 min column uses only 8 of 14 WADI and 12 of 36 SWaT scenarios.

**Table 16 (p. 25): global graphs.** Best is CIRCA: WADI 0.214, SWaT 0.083, HVAC 0.083, RE1-OB 0.632, RE1-SS 0.648. Still below BARO on microservices.

**Figure 2 (p. 18).** Retrieval saturation curves per signal. Curves not recoverable from text; only caption and the description on p. 8.

## Key findings to cite (with page numbers)

- top@k = Retrieval@K × Rerank@k; retrieval failure = 1 − Retrieval@K; reranking failure = Retrieval@K − top@k (p. 7).
- Magnitude-only Retrieval@15: 0.98-1.00 on RCAEval microservice suites, 0.35-0.64 on CPS (p. 7).
- Online Boutique (RE1-OB): Retrieval@5 by magnitude is already 0.98 (Table 1, p. 7); retrieval failure 0.02, reranking failure 0.10, Rerank@1 0.90 (Table 2, p. 8).
- CPS: retrieval failure 33-38% of scenarios; Rerank@1 0.24-0.52 (p. 8).
- BARO does not rank the true cause first 79-100% of the time on CPS (p. 8).
- In 43 of 53 magnitude-retrieval misses the cause's own signal does not rise above baseline (p. 7).
- No graph-based method beats the best statistical baseline on CPS, in three graph setups (p. 9, p. 24).
- Domain knowledge: +12.5 pp on HVAC, −6.5 pp on SWaT end to end (p. 9); positive on every benchmark once retrieval is controlled (p. 10).
- With retrieval pinned to 1, LLM + DK leads the best same-pool baseline by +6.7 to +18.1 pp (p. 10).
- Inserted-cause position bias: ranked first only when placed in the top five slots (5/27, 7/27) and 0/27 otherwise on HVAC (p. 19).
- Random-pool stress test: baselines beat the LLM in three cells (p. 19).
- ±5 minute detection-time error costs SWaT retrieval 17-22 pp (p. 10, p. 23).
- Cost: about 0.8k input and 1.2k output tokens per call at K=15 (p. 21).

## Quotable sentences

> "We show that this metric has a fundamental blind spot: it conflates two failure modes, retrieval failure, where the true cause is never considered, and reranking failure, where it is considered but ranked too low." (p. 1)

> "The result is a literature where a method that never retrieves the true cause and one that retrieves but mis-ranks it appear identical under top@1, yet require categorically different fixes." (p. 2)

> "In these systems, the agent's exploration policy defines a de facto candidate set, but its retrieval coverage is never measured" (p. 3)

> "Current benchmarks thus evaluate how well a method ranks within a window prepared for it, not whether that window exposes the cause." (p. 5)

> "By construction, top@k = Retrieval@K × Rerank@k, so 1 − Retrieval@K is the retrieval failure and Retrieval@K − top@k the reranking failure." (p. 7)

> "A component's value can thus be invisible, or even appear negative, under top@k alone." (p. 10)

> "The pipeline is meant to validate the decomposition, not to serve as a proposed end system" (p. 2)

(Spaces restored in quotes; the extracted text dropped many spaces. Check wording against the PDF before quoting in the paper.)

## Methodology weaknesses and things glossed over

- **The decomposition is an identity, not a discovery.** For a single-ranking method, Retrieval@K is just top@K and Rerank@k is top@k / top@K (p. 7). The split depends fully on the chosen K. K=15 is fixed with no justification, and the retrieval/reranking shares would change with K.
- **"Independent" failure modes is too strong.** The two stages interact: bigger pools change LLM accuracy in both directions (p. 10), the position of a candidate in the list changes its chance of being ranked first (p. 19), and DK benefit depends on what was retrieved (p. 10). The paper's own data show dependence.
- **Tiny CPS samples, no significance tests.** WADI n=14 (one scenario = 7.1 pp), SWaT n=36, HVAC n=48. The headline "+12 points" is about 1.7 WADI scenarios with std 0.082. Only mean ± std over 3 runs is given (p. 29). No confidence intervals over scenarios, no paired tests.
- **Only 3 LLM runs.** Std over 3 runs is a weak estimate. Results vary even at T=0 (p. 21).
- **Baselines are single runs, some unseeded** (RCD, epsilon-Diagnosis outside HVAC) (p. 17). Their cells differ between protocols (p. 19).
- **BARO on CPS is a re-implementation** ("local maximum-absolute RobustScaler score", p. 16), not the published BARO pipeline with change-point detection. The "best statistical baseline" on CPS may be weaker than the real method.
- **Headline claim is top@1 only.** At top@3 and top@5 BARO beats the no-DK LLM on RE1-TT, and at top@5 on RE1-OB (p. 18). The multi-signal retriever caps LLM top@5 at 0.91 on RE1-TT. This is not discussed in the main text.
- **HVAC onset gain is an artifact.** It depends on alphabetical column order of tied onsets and "vanishes" otherwise (pp. 7-8, p. 15). Yet the 63-67% "lifted ceiling" claim in the contributions includes HVAC 0.63.
- **HVAC setup is unusual.** Baseline is a different day with different weather; t_det is about 7 h after fault onset (p. 16); LLM rows come from controlled pools re-scored (p. 19). HVAC has only two distinct ground-truth sensors across 48 scenarios (p. 16), so a prior on those two names could score well.
- **Best-case detection time.** t_det equals the true fault time on WADI, SWaT and RCAEval (p. 16). Real detectors are late; the ±5 min test shows large losses (p. 23).
- **Retriever was designed on the test benchmarks.** The three signals each target "a regime we observed in our benchmarks" (p. 6), and the authors list this as a limitation (p. 10). No held-out system.
- **DK documents were written by an LLM (Claude) from public docs** (p. 17) and "with general operational heuristics" (p. 16). There is no ablation on what part of the document helps, and no check by a domain expert. The with-DK comparison to baselines is not like for like.
- **Prompt says candidates are "ranked by deviation" but they are in retrieval order** (p. 16). Given the measured position bias, this may matter.
- **Multi-cause scenarios count as solved if any one cause is ranked** (p. 10). This inflates top@k on WADI and SWaT.
- **Only RCAEval RE1, metrics only.** No logs, no traces, no RE2/RE3, no code-level faults. Service-level scoring on RCAEval vs metric-level on CPS makes the two families not directly comparable.
- **"Retrieval is nearly solved on microservices" is true only for these injected faults.** They say so themselves (p. 1), but the result should not be read as holding for real incidents.
- **Cost reported from one dataset only** (WADI temperature runs, p. 21). No latency, no dollar cost, no DK-prompt token count.
- **Venue status.** The footer is in camera-ready style, but the checklist is still attached (pp. 26-33), which is typical of a submission version.

## Open questions the paper leaves

- Does the split hold when the "candidate set" is not sensors but retrieved text (past incidents, runbooks)? Not studied. Our work could do this.
- What happens when the reranker can answer correctly without the retrieved item? Here a non-retrieved cause is always a miss. With incident memory an LLM can still diagnose from telemetry alone, so the product identity breaks. Our work would need the extended form (see below).
- How do retrieval and reranking shares change with K? Only K = 5, 10, 15 for retrieval and K = 15 for the headroom table.
- Does the pattern hold on real incidents, where the faulty service's own metric may not spike? Authors only use injected faults.
- How should domain knowledge be chosen per case ("not yet ingested adaptively", p. 10)? Retrieving case-specific knowledge (for example past incidents) is the obvious next step and they do not take it. This is the gap our framing (a) sits in.
- Why does DK hurt on "loud-evidence" SWaT scenarios (24/72 to 22/72, p. 10)? They call it "prior-conflict cost" without analysis. The difference is 2 scenario-runs, so it may be noise.
- Does agent-style RCA have a measurable Retrieval@K (log what the agent examined, p. 3)? Suggested, not done.
- Is the LLM position bias (p. 19) general? Only measured on HVAC inserted causes.

## How we can use it

- **Related-work sentence (draft):** "Muhammad et al. (2026) show that top@k accuracy in RCA mixes two failures, a candidate-retrieval failure and a ranking failure, and that on RCAEval microservice suites the faulty service is already among 15 magnitude-ranked candidates in 98-100% of cases. Their retrieval stage selects telemetry candidates, not past incidents; we apply the same kind of split to retrieved incident memory, where the retrieved item is evidence and not the answer itself."
- **Method to borrow:**
  - The two-part error accounting. For incident memory the analogue is: Acc = Hit@k × Acc(given a relevant past incident was retrieved) + (1 − Hit@k) × Acc(given none was retrieved). In their setting the second term is zero, which gives the simple product. In ours it is not zero, and its size is exactly the "does memory help or hurt" question. Report both conditional accuracies and compare each with the no-memory accuracy on the same instances.
  - Retrieval-controlled pools: pin Hit@k to 1 by inserting the gold past incident, and re-run every method on the same pools (p. 9, p. 19). This separates "retriever was bad" from "LLM could not use a good incident".
  - Random-pool / distractor stress test (p. 19) as the model for a "wrong incidents only" condition.
  - Their position-bias check (p. 19): when we insert a gold incident, randomize its slot and report accuracy by slot.
  - De-identification control (p. 21) for memorization of public benchmarks such as Online Boutique.
  - Same-candidate controls with simple fixed rules (Tables 7-9) as cheap baselines for an LLM step.
- **Compare with our results:** Their RE1-OB numbers (BARO top@1 0.784; LLM 0.875; Retrieval@5 0.98) are a reference point for fault-localization difficulty on Online Boutique. Not comparable with our Hit@5 for ticket retrieval; different task and different ground truth.
- **Weakness or reviewer comment of ours it helps fix:**
  - N.1 (novelty): it supports the claim that evaluation-decomposition papers are being written for RCA, and it leaves incident memory untouched. Framing (a) is not scooped by this paper. Framing (b) is closer; this paper is a direct neighbour there and must be cited and differentiated.
  - R1.1 (usefulness of retrieved incidents): gives a concrete protocol (controlled pools) to show usefulness as a downstream accuracy change, split by whether retrieval succeeded.
  - R3.13 (replicability): good model of what to release: prompts, DK documents, one command per table, pinned requirements, license list (pp. 15-17). Also a reminder to seed baselines and report runs.
  - Also touches R3.1/R3.12 (n=3 runs at T=1.0, variation even at T=0, p. 21) and R2.7 (token cost per call, p. 21).

**Overlap verdict:** No overlap with a study of "when does retrieved incident memory help or hurt RCA". The paper has no past incidents, no tickets, no logs or free text from operations, and no memory component. The only text input is one static system-description document per dataset. The nearest result is that this static document helps or hurts depending on retrieval coverage (pp. 9-10), which we should cite as motivation.

## Connection to: Performance analysis and optimization: kernel tracing, logs, metrics and traces analysis with LLM agents

- Metrics-only RCA: all evidence given to the LLM is per-metric summary statistics (z-score, onset offset, before/after means) (p. 15). This is a compact way to pass metric evidence to an LLM, about 0.8k input tokens for 15 candidates (p. 21). The same record format could carry per-syscall or per-tracepoint summaries from eBPF or LTTng.
- The point about agents (p. 3): an agent that picks which traces or metrics to look at has a hidden candidate set. Logging the tools and entities the agent examined gives a "Retrieval@K" for the agent. This is directly usable for a kernel-trace agent: measure whether the true cause was ever inspected, separately from whether the final answer was right.
- KAT [32] is cited as a kernel-trace anomaly detector paired with a fine-tuned LLM analyzer for distributed inference (p. 3). Worth fetching for the thesis; this paper gives no details on it.
- Detection-time sensitivity (p. 23): window placement changes what the analysis can see. Same concern applies when cutting trace windows around a detected regression.
- No logs, no traces, no kernel data are used in the experiments.

## To verify

- Venue: footer says NeurIPS 2026 Evaluations and Datasets track (p. 1), but the NeurIPS checklist is still attached. Confirm acceptance on the NeurIPS site or OpenReview before citing as published.
- arXiv id: the task hint says 2609.36686. The id does not appear in the extracted text. Confirm on arXiv before adding `eprint`.
- Author name order and spelling were read from p. 1 of the extracted text; check accents (Barrière) and the middle initial (Flora D. Salim) against the PDF.
- Table 1 (p. 7): digits ran together in the extraction. My split matches all values quoted in the running text, but check the full grid against the PDF. Bold marks are lost.
- Tables 5-6 (p. 18): merged and reordered in the extraction. Only the BARO and LLM rows were recovered with confidence. RCD, epsilon-Diagnosis, CIRCA, PageRank and RandomWalk rows at top@3/5/Avg@5 need the PDF.
- Table 4 (p. 10) and Table 12 (p. 22): bold marks lost; values read by position.
- Figures 1 and 2: images not available in text. The saturation-curve numbers (0.60 at K=50 on HVAC, 0.67 by K=10) come from the text on p. 8 only.
- Quotes: spacing was restored by hand; confirm exact wording in the PDF.
- The identity "retrieval failure + reranking failure + top@1 = 1" was checked by me on Table 2 rows; small rounding gaps exist (for example WADI 0.36 + 0.31 + 0.333 = 1.003).
- "53 misses" (p. 7): my count from Table 1 magnitude at K=15 gives about 5 (WADI) + 17 (SWaT) + 31 (HVAC) = 53, consistent with the text. The per-dataset split is my arithmetic, not stated in the paper.
